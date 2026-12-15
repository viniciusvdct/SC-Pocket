# GTA6 FUZZ — análise e v2 no estilo Tame Impala

Original: [`originais/GTA6_FUZZ.json`](originais/GTA6_FUZZ.json) · Sugestão: [`GTA6_FUZZ_v2.json`](GTA6_FUZZ_v2.json)

Referência: "Flower in a Hurricane" (Justice com Tame Impala, SZA e King Gizzard), a música do trailer de
lançamento do GTA 6. A v2 segue o equipamento conhecido do Kevin Parker (Tame Impala): Fuzz Face, Vox AC30,
compressor tipo Dyna Comp, phaser Small Stone, reverb Holy Grail. Não é uma cópia da guitarra da faixa.

## Problemas no original
| Onde | O que há | Efeito |
|---|---|---|
| DLY `Trail` | 39 | É uma chave 0/1; o app corta para 1. Na v2: `Trails` 1 |
| EQ GT EQ 1 | −3, +3, +5, −4 | Cada passo vale ≈ 0,24 dB: +5 ≈ +1,2 dB, −4 ≈ −1 dB. Quase não se ouve |
| COMP 2 → Grey Fuzz 95 → Dark Twin | | Tone Bender no talo num amp limpo: fuzz agressivo e “fino” |
| RVB | Mix 8, Decay 20 | Pouca ambiência para psicodelia |

## v2
| Bloco | Ajuste | Ideia |
|---|---|---|
| FX1 COMP 1 | Sustain 45 | Compressão estilo Dyna Comp, antes do fuzz |
| DRV **Red Fuzz** | Fuzz 75, Vol 55 | É o Fuzz Face, o fuzz do Kevin Parker; abaixe o volume da guitarra para limpar |
| AMP **Voks 30TB** | Gain 40, Tone Cut 45, Bass 45, Treble 55, Char Cool | AC30 Top Boost no limite da saturação |
| IR **Voks 1x12** | — | Cab Vox (o app indica o par com o Voks 30TB) |
| EQ **Studio EQ** | Low Cut 87 Hz, Bass −1,5 dB, +2,5 dB em 1,2 kHz (Q 0,55), Treble −1,5 dB, High Cut 7 kHz | A sua ideia de EQ (menos grave, médios na frente, menos agudo) em dB de verdade |
| FX2 **BBD Phaser** | Depth 65, Rate 0,5 | O Small Stone (modelo do Smart Box trazido pelo CFW) |
| DLY **Tape Echo** | Mix 22, 375 ms, F.Back 35, Age 45, Wow 35, Tone −10, Duck 25, Trail on | Eco de fita com wow; 375 ms = 1/8 pontuada a 120 BPM |
| RVB Plate 2 | Mix 15, Decay 45, Low Cut 183 Hz, Trail on | Mais espaço sem embolar |

## Cenas (encoder + ◀ no pedal)
| Cena | O que muda |
|---|---|
| **BASE** | Fuzz + AC30, phaser e delay desligados |
| **SC1 — psicodélico** | Phaser e Tape Echo ligados, reverb Mix 25 / Decay 60, AMP Vol 60 |
| **SC2 — limpo** | Fuzz desligado, AMP Gain 30, phaser e delay ligados (Mix 18), reverb Mix 22 |

Ajuste fino: se o fuzz ficar escuro demais, suba `Treble` do amp ou troque para **Char Hot**; se ficar
arranhado, troque o Red Fuzz pelo seu Grey Fuzz original com Fuzz 70.
