# KILLING — Killing in the Name (Rage Against the Machine)

Arquivo: [`KILLING.json`](KILLING.json)

## Referência
Tom Morello: Marshall JCM800 2205 (50 W, só o canal de ganho), gabinete 4x12, quase sem efeitos além do
DigiTech Whammy no solo (oitavas acima). Música em **Drop D** (6ª corda em Ré): afine a guitarra, o pedal não faz isso.

## Cadeia
| Bloco | Ajuste | Por quê |
|---|---|---|
| NR Gate | THRE 35 | O riff tem paradas secas; o gate limpa o chiado do alto ganho |
| DRV Scream | Gain 10, Tone 50, Vol 60 | O Brit 800 é o JCM800 2203; o TS empurrando dá o ganho e o aperto extra do 2205 (é a própria dica do app para esse amp) |
| AMP Brit 800 | Gain 62, Bass 50, Middle 70, Treble 60, Pres 55 | Médios na frente, como o JCM800 do Morello |
| IR Halen 4x12 | — | Cab fechado 4x12, punch e grave grande para o Drop D |
| EQ Studio EQ | Low Cut 60 Hz, Bass +1 dB, Mid +1,5 dB em 800 Hz, High Cut 8,1 kHz | Grave firme sem embolar o Ré grave (73 Hz), corta o chiado |
| FX2 Wham | +2OCT, CLASSIC, Pedal 100 | Whammy do solo; CLASSIC = menos latência em notas soltas |
| DLY | desligado | A gravação é seca |
| RVB Room | Mix 8, Low Cut 152 Hz | Só uma sala bem curta |

## No palco
* **Riff/base**: BASE.
* **Solo**: modo SCENE (encoder + ◀) → **SC1**: Gain 68, Vol do amp 58 (sobe o volume), Mid +3 dB.
* **Whammy**: modo STOMP (encoder + ▶) → **▶ (FS2)** liga/desliga o Wham.
  * **Com pedal de expressão MIDI** (EXP A = CC 16 no mapa Stock): ele move o treadle; vá e volte calcanhar↔ponta como no disco.
  * **Sem pedal de expressão**: Pedal fica em 100 (sempre 2 oitavas acima); pisar liga/desliga em ritmo imita o efeito.
* Prefere o Whammy uma oitava acima? Troque `Effect` para 1 (+OCT).

Os valores são ponto de partida: confira no seu fone/amp e ajuste o `Gain` do amp (55–70) e o `THRE` do gate ao seu captador.
