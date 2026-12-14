# Guia de presets — Sonicake Pocket Master com CFW 1.5.1

Resumo do que importa para montar timbres no Pocket Master com o firmware da comunidade
(**V1.3.3-CFW1.5.1**). Fontes: o manual oficial do CFW (pocketmaster-cfw.guitar-training-generator.com),
os arquivos de dados do app *Sonicake CFW* 1.5 e os repositórios da comunidade no GitHub (lista no fim).

> O CFW é **não oficial**: um firmware fechado, feito sobre o código da Sonicake V1.3.3, sem relação
> com a Sonicake. Use por sua conta e risco.

---

## 1. O que o CFW 1.5.1 muda em relação ao firmware de fábrica

| Área | De fábrica (1.3.3) | Com o CFW 1.5.1 |
|---|---|---|
| Amps | 22 | **38** (os 22 + 16 do Smart Box, como *Brit 900*, *Dizzy VH+*, *Calif IIC+*) |
| Gabinetes | 15 de fábrica + 5 User IR | 16 (+ *Bass 4x10*) + **10 User IR** |
| Clone (NAM) | 5 slots, o Clone substitui o cab | **10 slots**; o **IR toca depois do Clone** se o bloco IR estiver ligado |
| EQ | GT EQ 1, GT EQ 2, Bass EQ | + **Studio EQ, Cut 24, Parametric 3, Tilt EQ** (em dB/Hz de verdade) |
| FX1/FX2 | modulações do PM | + C-Wah e 11 modulações do Smart Box; **chorus reconstruído** (A/B-Chorus de verdade, estéreo no FX2) |
| Pitch (FX2) | Octave, Pitch, Detune | + **Drop, Wham, Rico, Harmony, Sub Oct, Range Oct, Pog** (novos no 1.5) |
| Delay | 9 modelos | **24**: + Studio, Tape Echo, Dual, Shimmer, Swell, Lo-Fi (CFW) + 9 do Smart Box. Os de fábrica ganham **Tone, Duck, Trail** |
| Reverb | 10 modelos | **15**: + Studio Verb, Ambient, Freeze, Duck Verb, Gated. Os de fábrica ganham **High Cut, Low Cut, Trail** |
| Ao vivo | — | **Cenas** (BASE/SC1/SC2), **modo STOMP** (FS1/FS2), Sync por bloco, tap tempo, **Global EQ** com 4 slots |
| MIDI | mapa fixo | mapas Stock/Generic/Chocolate/Custom, **EXP A–D** por preset, canal MIDI, BT de baixa latência |

O 1.5.1 só corrige um travamento ao dar OK e depois CANCEL na tela de salvar (página de VOL do preset).

**Atenção ao voltar para o firmware de fábrica:** cenas, STOMP, EXP A–D e todos os modelos exclusivos do CFW
são perdidos/substituídos (ex.: EQ do CFW vira GT EQ 1, delay do CFW vira Pure, pitch do CFW vira COMP 1).

---

## 2. Estrutura de um preset

Nove blocos, sempre presentes, em uma ordem que você pode mudar (`signalChain`):

```
NR > FX1 > DRV > AMP > IR > EQ > FX2 > DLY > RVB      (ordem padrão)
```

| Bloco | Função | Observação |
|---|---|---|
| NR | Noise gate (*Gate*, THRE 0–100) | |
| FX1 | Comp, wah, boost, modulação, AC G | **Boost e AC G só existem no FX1** |
| DRV | Overdrive/distorção/fuzz (8 modelos) | sem modelos extras do CFW |
| AMP | Amp (38) ou Clone (10 slots) | `ampMode`: `Normal` ou `Clone` |
| IR | Gabinete de fábrica ou User IR 1–10 | com Clone: ligue só se o Clone for “só amp” |
| EQ | EQ do preset | |
| FX2 | Mesma lista do FX1 (sem Boost/AC G) + Octave, Pitch, Detune e os 7 pitch do CFW | chorus no FX2 é **estéreo** |
| DLY | Delay (24) | |
| RVB | Reverb (15) | |

Catálogo completo de modelos, parâmetros, faixas e padrões: [`catalogo-efeitos.md`](catalogo-efeitos.md).
Dicas por amp e cab (*sweet spot*, cab que combina): [`amps-e-cabs.md`](amps-e-cabs.md).

---

## 3. O arquivo JSON do app (exportar / importar)

No app CFW (web, Windows ou Android) os ícones de **download/upload na barra do topo** exportam e importam
**um preset** em JSON. Diferente do `.prst` do Sonicake Manager, o JSON **leva as cenas, o STOMP e os EXP A–D**.

```jsonc
{
  "version": "1.0",               // obrigatório, exatamente "1.0"
  "presetName": "ROCK BASE",      // o pedal mostra até 10 caracteres
  "ampMode": "Normal",            // ou "Clone" (aí o módulo se chama "Clone")
  "presetVolume": 65,             // 0–100
  "presetBpm": 120,               // 40–260
  "modules": {
    "AMP": { "enabled": true, "effect": "Bog XT V",
             "parameters": { "Gain": 40, "Pres": 55, "Vol": 50, "Bass": 34, "Middle": 50, "Treble": 50 } }
    // ... um por bloco
  },
  "signalChain": ["NR","FX1","DRV","AMP","IR","EQ","FX2","DLY","RVB"],
  "footswitch": { "fs1": 0, "fs2": 0 },  // máscara de bits dos blocos no grupo STOMP
  "scenes": {},                          // ver abaixo
  "midiPedals": {},                      // ver abaixo
  "record": "…base64…"                   // cópia binária do preset (opcional)
}
```

Como o app importa (lido no código do app 1.5):

* O modelo é achado **pelo nome** (`effect`) e os parâmetros **pelo nome** (maiúsculas/minúsculas tanto faz).
* Parâmetro faltando → usa o padrão do modelo. Valor fora da faixa → é cortado. Nome desconhecido → ignorado.
* `record` é **opcional**: só serve para completar campos escondidos. Presets feitos à mão podem omitir.
* Nos delays/reverbs de fábrica o *Trail* extra do CFW aparece como **`Trails`** (o delay de fábrica já tem
  um `Trail` próprio; os dois podem ficar iguais).
* No FX2, A-Chorus/B-Chorus ganham `Stereo`: **0 = On**, **-1 = Off**.

### Footswitch (STOMP)

`fs1`/`fs2` são somas de bits, um por bloco:

| NR | FX1 | DRV | AMP | IR | EQ | FX2 | DLY | RVB |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 |

Ex.: FS1 = Boost (FX1) → `"fs1": 2`; FS2 = DLY + RVB → `"fs2": 384`.

### Cenas (SC1/SC2)

```json
"scenes": {
  "AMP": { "enabled": true, "SC1": { "Gain": 50 }, "SC2": { "Gain": 20 } },
  "DRV": { "enabled": true, "SC1": {}, "SC2": {}, "onOff": { "SC2": false } }
}
```

* Só entram **knobs** (não chaves como Sync/Trail nem seletores). O que não está na cena segue o BASE.
* `onOff` liga/desliga o bloco naquela cena.
* O **modelo** é o mesmo em todas as cenas.
* Blocos que estão num grupo STOMP **não são ligados/desligados por cena** (o pé manda neles).
* No pedal: **encoder + ◀** entra no modo SCENE; ◀ = SC1, ▶ = SC2, mesmo botão de novo = BASE.
  MIDI: CC 82 = SC1, CC 83 = SC2, CC 85 = BASE.

### EXP A–D (pedais de expressão MIDI por preset)

```json
"midiPedals": { "A": { "module": "FX2", "param": "Pedal", "mode": "continuous", "min": 0, "max": 100 } }
```

`mode`: `continuous` (pedal de expressão), `toggle` ou `momentary` (footswitch). No mapa Stock: EXP A–D = CC 16–19.

---

## 4. Escalas e conversões úteis

| Controle | Escala no JSON | Valor real |
|---|---|---|
| Bandas do GT EQ 1/2 e Bass EQ | −50 … +50 | ≈ 0,24 dB por passo (+10 ≈ +2,4 dB; +25 ≈ +6 dB; ±50 = ±12 dB) |
| Studio/Parametric/Tilt EQ (ganhos) | −12 … +12, passo 0,5 | dB direto |
| Low Cut (EQs e delays do CFW) | 0 … 100 | 0 = Off; 40 ≈ 87 Hz; 45 ≈ 105 Hz; 50 ≈ 126 Hz; 55 ≈ 152 Hz; 65 ≈ 220 Hz; 100 = 800 Hz |
| High Cut (EQs do CFW) | 0 … 100 | 0 = 1 kHz; 60 ≈ 6 kHz; 65 ≈ 7 kHz; 70 ≈ 8,1 kHz; 75 ≈ 9,5 kHz; 100 = Off |
| Mid Freq (Studio EQ / Parametric 3) | −50 … +50 | −20 ≈ 350 Hz; 0 = 800 Hz; +10 ≈ 1,2 kHz; +15 ≈ 1,5 kHz |
| Q | −50 … +50 | 0 = 0,71; −50 = 0,30 (largo); +50 = 8,0 (estreito) |
| Reverb de fábrica: High Cut | 0 … 100 | 0 = **Stock** (cor original); 50 ≈ 1,36 kHz; 100 ≈ 3,7 kHz |
| Reverb de fábrica: Low Cut | 0 … 100 | 0 = **Stock**; 50 ≈ 126 Hz; 55 ≈ 152 Hz; 65 ≈ 220 Hz; 70 ≈ 265 Hz |
| Tone dos delays | −50 … +50 | negativo = repetições mais escuras, positivo = mais finas, 0 = Flat |
| Duck | 0 … 100 | 0 = Off; 40–60 é bom para solo |

As tabelas completas valor→Hz estão em `data/catalogo-cfw-1.5.1.json` (campo `texts`) e a ferramenta
`tools/pmpreset.py describe` já converte tudo.

### Tempo e delay

| Nota | Fórmula | a 120 BPM |
|---|---|---|
| 1/4 | 60000 / BPM | 500 ms |
| 1/8 pontuada (1/8D) | 0,75 × 1/4 | **375 ms** |
| 1/8 | 0,5 × 1/4 | 250 ms |
| 1/4 pontuada | 1,5 × 1/4 | 750 ms |

Com **Sync ON** o delay toca uma figura musical e segue o tap tempo. Ao carregar um preset sem Sync, se o
`Time` bater com uma figura no BPM do preset (ex.: 375 ms a 120 BPM), o CFW **liga o Sync sozinho** naquela figura.

---

## 5. Carga de DSP (evitar estalos)

O app e o pedal mostram a carga de DSP. Acima de ~95 % pode estalar. Custos aproximados com o CFW 1.5:

* A-Chorus ≈ 3 pontos (era 13 de fábrica); B-Chorus ≈ 3; estéreo no FX2 ≈ 4.
* Modulações do Smart Box: ≈ 14 no FX1, ≈ 19,5 no FX2; C-Wah ≈ 17.
* Delays do Smart Box ≈ 9 ligados (quase zero desligados com Trail off).
* IR depois de Clone ≈ 13.
* Reverbs ≈ 4,8 pontos a menos que no firmware de fábrica.
* Pesados: Pog, Sub Oct e Range Oct em POLY + Clone + IR + reverb + delay. Desligue um bloco se estalar.
* Amps do Smart Box usam mais o co-processador que a maioria dos amps do PM.

---

## 6. Receita de montagem (ordem de trabalho)

1. **Ganho primeiro** (DRV + AMP). Drive na frente de amp com ganho (ex.: *Scream* com Gain baixo) aperta
   o grave e empurra os médios. Ajuste o `Vol` do drive para controlar quanto ele “empurra”.
2. **Cab** (IR): escolha o cab antes de mexer no EQ; troque o cab antes de compensar com EQ.
3. **EQ**: corte antes de reforçar. Lama em 300–500 Hz; *fizz* acima de 6–8 kHz (High Cut no Studio EQ ou Cut 24);
   grave embolado: Low Cut 80–120 Hz. ±3 dB já é bem audível.
4. **Ambiência**: delay em tempo (1/8D ou 1/4), `Tone` negativo para as repetições ficarem atrás da guitarra,
   `Duck` para o solo ficar limpo; reverb com `Low Cut` 150–300 Hz para não embolar.
5. **Volume**: equilibre os presets pelo `presetVolume` / `Vol` do AMP.
6. **Ao vivo**: cenas para partes da música (base/refrão/solo), STOMP para o que você liga “no pé” (boost, delay extra).

---

## 7. Repositórios da comunidade estudados

| Repositório | O que é |
|---|---|
| philmillman/altstrument | índice de firmwares alternativos; ficha do Pocket Master CFW (versões 1.0 → 1.5.1) |
| viniciusacgit/Pocketmaster-CFW-firmware-BACKUP | backup do site, firmware, app web/Windows/Android do CFW |
| Skyggedans/SonicMaster | editor de presets, NAM e IR para Pocket Master/Smart Box (base do app CFW) |
| Gchapolin/SonicMaster | fork do SonicMaster para iOS/iPad com recursos do CFW |
| suckyble/PocketEdit | editor de presets no navegador |
| sadurni/PocketMasterStudio | app HTML que gera/edita presets |
| fgbona/OpenSonicX | editor aberto (web/desktop) com IA via MCP para Pocket Master, Matribox II Pro e Smart Box |
| aisk/PocketCake | editor nativo para Windows |
| klotznick/pocket-master-interoperability-guide | MIDI, SysEx e formato de preset testados no hardware |
| MarcoIro/Sonicake-Pocket-Master-USB-Midi-Host… | controlador MIDI ESP32-P4 que lê o estado do preset (inclui cenas/BPM do CFW) |
| solispensa/Chocotone | controlador BLE MIDI com ESP32 |
| privatefound/pocketmaster-presets | coleção de presets `.prst` inspirados em artistas |
| MigueLesPaul/sonicake-pocket-master-linux-flash | atualizar firmware pelo Linux |
| nzimas/molecular | firmware experimental (gerador FM) para o Pocket Master |
