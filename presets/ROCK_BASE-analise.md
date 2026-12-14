# ROCK BASE — análise e versão 2

Original: [`originais/ROCK_BASE.json`](originais/ROCK_BASE.json) · Sugestão: [`ROCK_BASE_v2.json`](ROCK_BASE_v2.json)

## Como está o original

```
NR Gate (THRE 14) > [FX1 Boost off] > DRV Scream (Gain 0, Tone 55, Vol 40)
> AMP Bog XT V (Gain 40, Pres 55, Vol 50, Bass 34, Mid 50, Treble 50) > IR BritGN 4x12
> EQ GT EQ 1 (400 Hz −2,4 dB, 800 Hz −1 dB, 4 kHz +1,9 dB) > [FX2 A-Chorus off]
> DLY Analog (Mix 13, 400 ms, F.Back 30) > RVB Plate 2 (Mix 25, Decay 50, Damp 50)
Volume 65 · 120 BPM · sem STOMP · sem cenas
```

Uma base de rock boa: Scream com Gain 0 como “aperto” na frente de um Bogner Ecstasy (canal vermelho, modo
vintage), com gabinete de Greenbacks, um corte de lama em 400 Hz e um pouco de brilho em 4 kHz.

## O que mudei na v2 (e por quê)

| Bloco | Original | v2 | Motivo |
|---|---|---|---|
| DRV Scream `Vol` | 40 | 50 | Com Gain 0 o TS é só um “empurrão”. Em 40 ele empurra pouco; teste entre 50 e 65 para mais ataque e grave mais firme. |
| DLY `Time` | 400 ms | **375 ms** | 400 ms fica 25 ms fora do tempo a 120 BPM. 375 ms = colcheia pontuada; o CFW já liga o Sync sozinho nessa nota e ela segue o tap. |
| DLY `Tone` | 0 (Flat) | −10 | Repetições um pouco mais escuras ficam atrás da guitarra. |
| DLY `Duck` | 0 | 30 | O delay abaixa enquanto você toca e volta nas pausas. |
| DLY/RVB `Trail(s)` | Off | On | Ao desligar o bloco, a cauda termina naturalmente. |
| RVB `Mix` | 25 | 18 | Para base de rock com drive, 25 tende a embolar; 15–20 deixa mais na cara. |
| RVB `Low Cut` | Stock | 55 (≈ 152 Hz) | Tira o grave da cauda do reverb (a dica do manual é 150–300 Hz). |
| FX2 A-Chorus | Depth 50, Rate 0,5 | Depth 40, Rate 0,8 | Usado só na cena SC2 (limpo). Lembre: no CFW o A-Chorus é um chorus de verdade, não mais o som de flanger de fábrica. |
| STOMP | nenhum | **FS1 = FX1 Boost** | Boost no pé, em qualquer cena. |
| Nome | ROCK BASE | ROCK BASE2 | Até 10 caracteres. |

### Cenas

| Parte | O que muda |
|---|---|
| **BASE** — base | o som acima |
| **SC1** — solo | AMP Gain 40→50, Middle 50→60; EQ 800 Hz −4→+6 (≈ +1,4 dB); DLY Mix 13→22, F.Back 30→35; RVB Mix 18→22 |
| **SC2** — limpo/crunch | DRV desligado; AMP Gain 40→20; FX2 (A-Chorus) ligado; DLY Mix 18; RVB Mix 25 |
| **FS1 (STOMP)** | Boost do FX1 liga/desliga em qualquer cena |

No pedal: **encoder + ◀** entra no modo SCENE (◀ = SC1, ▶ = SC2, mesmo botão = volta ao BASE);
**encoder + ▶** entra no modo STOMP (◀ = FS1).

## Outras ideias para testar

* A ficha do app indica *sweet spot* do **Bog XT V** em Gain 55–70 e Middle 55, e o cab **Bog 4x12** como par.
  Com o Scream na frente, Gain 40–50 já dá conta; experimente o Bog 4x12 para comparar com o BritGN 4x12.
* Se sobrar chiado no agudo com mais ganho: troque o EQ por **Studio EQ** com High Cut ≈ 65–70 (7–8 kHz) e
  Low Cut ≈ 40–45 (90–105 Hz).
* Se o Gate cortar o final das notas no solo, reduza o THRE na cena SC1 (ex.: 8).

> Os ajustes de volume (`Vol` do drive, mix de efeitos) são ponto de partida: confira no seu equipamento
> (fone, amp ou PA) e me diga como soou para eu ajustar.
