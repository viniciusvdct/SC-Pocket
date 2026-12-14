# SC-Pocket

Presets e referência para o **Sonicake Pocket Master** com o firmware da comunidade **CFW 1.5.1**
(V1.3.3-CFW1.5.1).

## Conteúdo

| Caminho | O que é |
|---|---|
| [`docs/GUIA-CFW-1.5.1.md`](docs/GUIA-CFW-1.5.1.md) | Guia em português: o que o CFW muda, formato do JSON, cenas, STOMP, EXP, conversões (dB/Hz/tempo), DSP, receita de montagem |
| [`docs/catalogo-efeitos.md`](docs/catalogo-efeitos.md) | Todos os 166 modelos por bloco, com parâmetros, faixas e padrões |
| [`docs/amps-e-cabs.md`](docs/amps-e-cabs.md) | Ficha de cada amp e cab: em que se baseia, *sweet spot*, cab que combina |
| [`data/catalogo-cfw-1.5.1.json`](data/catalogo-cfw-1.5.1.json) | O mesmo catálogo em JSON (usado pela ferramenta) |
| [`tools/pmpreset.py`](tools/pmpreset.py) | Ferramenta para ler, validar e completar presets |
| [`presets/`](presets/) | Presets (`originais/` = como saíram do pedal) |

## Ferramenta

Só precisa de Python 3, sem dependências.

```bash
python3 tools/pmpreset.py describe presets/ROCK_BASE_v2.json   # preset legível (dB, Hz, figura do delay, cenas, STOMP)
python3 tools/pmpreset.py check    presets/ROCK_BASE_v2.json   # valida nomes, faixas e modelos por bloco
python3 tools/pmpreset.py normalize entrada.json saida.json    # completa parâmetros faltando com o padrão
python3 tools/pmpreset.py models DLY                           # lista os modelos de um bloco
```

## Levar um preset para o pedal

1. Abra o app **Sonicake CFW** (web, Windows ou Android) e conecte o pedal (USB é o mais confiável).
2. Use o ícone de **upload** na barra do topo para importar o `.json`.
3. Ouça, ajuste e **salve** num slot de usuário (P01–P50).

Para exportar um timbre seu: ícone de **download** na barra do topo. O JSON leva cenas, STOMP e EXP A–D
(o `.prst` do Sonicake Manager não leva).

> O CFW é um firmware não oficial, sem relação com a Sonicake. Use por sua conta e risco.
