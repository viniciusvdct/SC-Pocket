#!/usr/bin/env python3
"""Ferramenta de presets para Sonicake Pocket Master com CFW 1.5.1.

Uso:
  python3 tools/pmpreset.py describe  PRESET.json   # mostra o preset de forma legível (Hz, dB, notas)
  python3 tools/pmpreset.py check     PRESET.json   # valida contra o catálogo (sai com erro se houver problema)
  python3 tools/pmpreset.py normalize IN.json OUT.json  # completa parâmetros com padrão, remove "record"
  python3 tools/pmpreset.py models    [BLOCO]       # lista modelos disponíveis (ex.: AMP, DLY, FX2)
  python3 tools/pmpreset.py catalog-md OUT.md       # gera a tabela de efeitos em Markdown

O formato é o JSON exportado pelo app Sonicake CFW (ícone de download na barra do topo):
version "1.0", modules{BLOCO:{enabled,effect,parameters}}, signalChain, footswitch, scenes, midiPedals.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = json.load(open(os.path.join(ROOT, "data", "catalogo-cfw-1.5.1.json"), encoding="utf-8"))
BLOCKS = ["NR", "FX1", "DRV", "AMP", "IR", "EQ", "FX2", "DLY", "RVB"]
BY_NAME = {}
for _id, _m in CAT["models"].items():
    BY_NAME.setdefault(_m["name"].upper(), []).append(int(_id))

NOTES = [("1/1", 4), ("1/2", 2), ("1/2.", 3), ("1/4", 1), ("1/4.", 1.5), ("1/4T", 2 / 3),
         ("1/8", 0.5), ("1/8.", 0.75), ("1/8T", 1 / 3), ("1/16", 0.25), ("1/16.", 0.375)]


def model_for(block, effect):
    blk = "AMP" if block == "Clone" else block
    allowed = CAT["blocks"]["Clone" if block == "Clone" else blk]["models"]
    for i in BY_NAME.get(str(effect).upper(), []):
        if i in allowed:
            return i, CAT["models"][str(i)]
    return None, None


def params_for(block, mid, model):
    ps = list(model["params"])
    if block == "FX2" and model.get("fx2Extras"):
        ps += model["fx2Extras"]
    return ps


def fmt_num(v):
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v)


def value_text(p, v, block, model_name, bpm):
    t = p.get("texts")
    if t:
        key = fmt_num(v)
        if key in t:
            txt = t[key]
            if p.get("kind") in ("lcut_s", "rhcut_s") and key == "0":
                txt = "Stock"
            return txt
    if p.get("kind") == "off" and v == 0:
        return "Off"
    if block == "EQ" and model_name in ("GT EQ 1", "GT EQ 2", "Bass EQ") and p["name"] != "Vol":
        return f"{v * 0.24:+.1f} dB"
    if p["name"] == "Time" and block == "DLY" and bpm:
        q = 60000.0 / bpm
        best = min(NOTES, key=lambda n: abs(n[1] * q - v))
        diff = v - best[1] * q
        tag = "em tempo" if abs(diff) <= 5 else f"{diff:+.0f} ms"
        return f"{v} ms (~{best[0]} a {bpm} BPM, {tag})"
    return None


def load(path):
    return json.load(open(path, encoding="utf-8"))


def analyse(pr, verbose=True):
    """Return (lines, errors, warnings)."""
    out, err, warn = [], [], []
    if pr.get("version") != "1.0":
        err.append('"version" precisa ser "1.0"')
    bpm = pr.get("presetBpm", 120)
    clone = pr.get("ampMode") == "Clone"
    out.append(f'Preset: {pr.get("presetName", "?")}   Volume: {pr.get("presetVolume")}   BPM: {bpm}   '
               f'Modo AMP: {pr.get("ampMode", "Normal")}   FW: {pr.get("fw", "-")}')
    name = pr.get("presetName", "")
    if len(name) > 10:
        warn.append(f'Nome "{name}" tem {len(name)} caracteres; o pedal mostra até 10.')
    chain = pr.get("signalChain") or BLOCKS
    out.append("Cadeia: " + " > ".join(chain))
    if sorted(chain) != sorted(BLOCKS):
        err.append("signalChain precisa conter os 9 blocos (NR FX1 DRV AMP IR EQ FX2 DLY RVB) uma vez cada")
    mods = pr.get("modules", {})
    for b in chain:
        key = "Clone" if (b == "AMP" and clone and "Clone" in mods) else b
        m = mods.get(key)
        if m is None:
            warn.append(f"{b}: bloco ausente em modules (o app usa o padrão)")
            continue
        mid, model = model_for(key, m.get("effect"))
        state = "ON " if m.get("enabled") else "off"
        if model is None:
            err.append(f'{key}: efeito "{m.get("effect")}" não existe nesse bloco no CFW 1.5.1')
            out.append(f"[{state}] {key:5} {m.get('effect')}  (DESCONHECIDO)")
            continue
        badge = {"PM": "", "SB": " [SB]", "CFW": " [CFW]"}[model["origin"]]
        out.append(f"[{state}] {key:5} {model['name']}{badge}")
        given = {k.upper(): (k, v) for k, v in (m.get("parameters") or {}).items()}
        known = set()
        for p in params_for(key, mid, model):
            known.add(p["name"].upper())
            if p["name"].upper() not in given:
                warn.append(f'{key}.{p["name"]}: ausente, o app usa o padrão {fmt_num(p["default"])}')
                continue
            _, v = given[p["name"].upper()]
            if not isinstance(v, (int, float)):
                err.append(f'{key}.{p["name"]}: valor não numérico {v!r}')
                continue
            if v < p["min"] or v > p["max"]:
                err.append(f'{key}.{p["name"]} = {fmt_num(v)} fora da faixa {fmt_num(p["min"])}..{fmt_num(p["max"])} (o app corta)')
            txt = value_text(p, v, key, model["name"], bpm)
            if verbose:
                out.append(f"        {p['name']:10} {fmt_num(v):>6}" + (f"   = {txt}" if txt else ""))
        for k in given:
            if k not in known:
                warn.append(f'{key}.{given[k][0]}: parâmetro desconhecido para {model["name"]} (ignorado na importação)')
    fs = pr.get("footswitch") or {}
    for f in ("fs1", "fs2"):
        mask = int(fs.get(f, 0) or 0)
        names = [b for i, b in enumerate(BLOCKS) if mask & (1 << i)]
        out.append(f"STOMP {f.upper()}: " + (", ".join(names) if names else "(nenhum bloco)"))
    sc = pr.get("scenes") or {}
    stomp = set(b for f in ("fs1", "fs2") for i, b in enumerate(BLOCKS) if int(fs.get(f, 0) or 0) & (1 << i))
    if sc:
        out.append("Cenas:")
        for b, s in sc.items():
            mm = mods.get(b, {})
            mid, model = model_for(b, mm.get("effect"))
            for scn in ("SC1", "SC2"):
                vals = s.get(scn) or {}
                onoff = (s.get("onOff") or {}).get(scn)
                bits = [f"{k}={fmt_num(v)}" for k, v in vals.items()]
                if onoff is not None:
                    bits.insert(0, "ON" if onoff else "OFF")
                    if b in stomp:
                        warn.append(f"cenas: {b} está num grupo STOMP; a cena não liga/desliga esse bloco")
                if bits:
                    out.append(f"   {scn} {b:4}: " + ", ".join(bits))
                if model:
                    pn = {p["name"].upper(): p for p in params_for(b, mid, model)}
                    for k, v in vals.items():
                        p = pn.get(k.upper())
                        if p is None:
                            warn.append(f"cenas: {b}.{k} não existe em {model['name']}")
                        elif p.get("type") != "knob":
                            warn.append(f"cenas: {b}.{k} é chave/seletor; cenas só guardam knobs")
                        elif v < p["min"] or v > p["max"]:
                            err.append(f"cenas: {b}.{k}={v} fora da faixa")
    mp = pr.get("midiPedals") or {}
    for pedal, a in mp.items():
        out.append(f"EXP {pedal}: {a.get('module')}.{a.get('param')} ({a.get('mode')}, {a.get('min')}..{a.get('max')})")
    return out, err, warn


def cmd_describe(path, strict=False):
    pr = load(path)
    out, err, warn = analyse(pr)
    print("\n".join(out))
    if warn:
        print("\nAvisos:")
        for w in warn:
            print("  -", w)
    if err:
        print("\nERROS:")
        for e in err:
            print("  -", e)
    if strict:
        print("\nOK" if not err else f"\n{len(err)} erro(s)")
        sys.exit(1 if err else 0)


def cmd_normalize(src, dst):
    pr = load(src)
    clone = pr.get("ampMode") == "Clone"
    for key, m in pr.get("modules", {}).items():
        mid, model = model_for(key, m.get("effect"))
        if model is None:
            continue
        given = {k.upper(): v for k, v in (m.get("parameters") or {}).items()}
        new = {}
        for p in params_for(key, mid, model):
            v = given.get(p["name"].upper(), p["default"])
            v = min(max(v, p["min"]), p["max"])
            new[p["name"]] = v
        m["effect"] = model["name"]
        m["parameters"] = new
    pr.pop("record", None)
    pr.setdefault("version", "1.0")
    pr.setdefault("signalChain", BLOCKS)
    pr.setdefault("ampMode", "Clone" if clone else "Normal")
    json.dump(pr, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("gravado", dst)


def cmd_models(block=None):
    for b, info in CAT["blocks"].items():
        if block and b.upper() != block.upper():
            continue
        print(f"== {b}")
        for i in info["models"]:
            m = CAT["models"][str(i)]
            badge = {"PM": "  ", "SB": "SB", "CFW": "CF"}[m["origin"]]
            ps = ", ".join(p["name"] for p in m["params"])
            print(f"  {i:4} {badge} {m['name']:15} {ps}")


def cmd_catalog_md(dst):
    L = ["# Catálogo de efeitos — Pocket Master CFW 1.5.1", "",
         "Gerado por `tools/pmpreset.py catalog-md` a partir de `data/catalogo-cfw-1.5.1.json`.",
         "Origem: **PM** = modelo original do Pocket Master, **SB** = modelo do Smart Box trazido pelo CFW, "
         "**CFW** = motor próprio do CFW. Os nomes de efeito e de parâmetro abaixo são exatamente os usados no JSON.", ""]
    for b, info in CAT["blocks"].items():
        L += [f"## {b}", "", "| ID | Modelo | Origem | Parâmetros (faixa, padrão) | Baseado em / descrição |", "|---|---|---|---|---|"]
        for i in info["models"]:
            m = CAT["models"][str(i)]
            ps = list(m["params"]) + (m.get("fx2Extras", []) if b == "FX2" else [])
            cells = []
            for p in ps:
                if p.get("type") in ("switch", "select") and p.get("texts") and len(p["texts"]) <= 25:
                    opts = "/".join(f"{k}={v}" for k, v in p["texts"].items())
                    cells.append(f"{p['name']} ({opts}; pad. {fmt_num(p['default'])})")
                else:
                    extra = ""
                    t = p.get("texts")
                    if t:
                        ks = list(t.keys())
                        extra = f" → {t[ks[0]]} … {t[ks[-1]]}"
                    cells.append(f"{p['name']} {fmt_num(p['min'])}..{fmt_num(p['max'])}{extra} (pad. {fmt_num(p['default'])})")
            desc = m["desc"].replace("|", "/")
            L.append(f"| {i} | {m['name']} | {m['origin']} | {'<br>'.join(cells)} | {desc} |")
        L.append("")
    open(dst, "w", encoding="utf-8").write("\n".join(L))
    print("gravado", dst)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        sys.exit(0)
    c = a[0]
    if c == "describe":
        cmd_describe(a[1])
    elif c == "check":
        cmd_describe(a[1], strict=True)
    elif c == "normalize":
        cmd_normalize(a[1], a[2])
    elif c == "models":
        cmd_models(a[1] if len(a) > 1 else None)
    elif c == "catalog-md":
        cmd_catalog_md(a[1])
    else:
        print(__doc__)
        sys.exit(2)
