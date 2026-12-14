# Catálogo de efeitos — Pocket Master CFW 1.5.1

Gerado por `tools/pmpreset.py catalog-md` a partir de `data/catalogo-cfw-1.5.1.json`.
Origem: **PM** = modelo original do Pocket Master, **SB** = modelo do Smart Box trazido pelo CFW, **CFW** = motor próprio do CFW. Os nomes de efeito e de parâmetro abaixo são exatamente os usados no JSON.

## NR

| ID | Modelo | Origem | Parâmetros (faixa, padrão) | Baseado em / descrição |
|---|---|---|---|---|
| 1 | Gate | PM | THRE 0..100 (pad. 50) | Based on the ISP® Decimator™* noise gate. |

## FX1

| ID | Modelo | Origem | Parâmetros (faixa, padrão) | Baseado em / descrição |
|---|---|---|---|---|
| 101 | COMP 1 | PM | Sustain 0..100 (pad. 20)<br>Vol 0..100 (pad. 50) | Based on the Ross® Compressor*. |
| 102 | COMP 2 | PM | Sustain 0..100 (pad. 20)<br>Attack 0..100 (pad. 60)<br>Vol 0..100 (pad. 50)<br>Clip 0..100 (pad. 10) | Based on the Keeley® Compressor* (4-knob). |
| 103 | Touch Wah | PM | Sense 0..100 (pad. 50)<br>Range 0..100 (pad. 50)<br>Q 0..100 (pad. 50)<br>Mix 0..100 (pad. 50)<br>Mode (0=Guitar/1=Bass; pad. 0) | Wide-range envelope filter (touch wah) that follows your picking. |
| 104 | Auto Wah | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Vol 0..100 (pad. 50)<br>Low 0..100 (pad. 25)<br>Q 0..100 (pad. 70)<br>High 0..100 (pad. 60)<br>Sync (0=Off/1=On; pad. 0) | Auto-wah with a continuous sweep, for guitar or bass. |
| 105 | Boost | PM | Gain 0..100 (pad. 20)<br>+3dB (0=Off/1=On; pad. 1)<br>Bright (0=Off/1=On; pad. 1) | Based on the Xotic® EP Booster*. |
| 106 | A-Chorus | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Tone 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0) | Based on the Arion® SCH-1 Stereo Chorus*. |
| 107 | B-Chorus | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Vol 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0) | Vintage ensemble chorus voiced for bass. |
| 108 | Flanger | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>P.Delay 0..100 (pad. 50)<br>F.Back 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0) | Classic flanger with a rich, swirling sweep. |
| 109 | Phaser | PM | Rate 0.1..10 (pad. 0.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the MXR® Phase 90* (M101). |
| 110 | Vibe | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the Voodoo Lab® Micro Vibe*. |
| 111 | Vibrato | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® VB-2 Vibrato*. |
| 112 | Tremolo | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the Demeter® TRM-1 Tremulator*. |
| 113 | Sine Trem | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Vol 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0) | Sine-wave tremolo with a wide rate and depth range. |
| 114 | Bias Trem | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Vol 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0)<br>Bias 0..100 (pad. 50) | Bias-modulated tremolo with a wide rate and depth range. |
| 115 | AC G | PM | Body 0..100 (pad. 50)<br>Top 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Mode (0=Standard/1=Jumbo/2=Enhanced/3=Piezo; pad. 2) | Electric-to-acoustic guitar simulator. |
| 122 | C-Wah | SB | Range 0..100 (pad. 50)<br>Q 0..100 (pad. 50)<br>Vol 0..100 (pad. 50) | Based on the Dunlop® Cry Baby®* wah. |
| 121 | Crystal Chorus | SB | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 3.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® CH-1 Super Chorus*. |
| 123 | Whirlcho | SB | Depth 0..100 (pad. 25)<br>Rate 0.1..10 (pad. 2.8)<br>Sync (0=Off/1=On; pad. 0) | Based on a rotary speaker / Leslie®* simulation. |
| 119 | Fullchor | SB | Depth 0..100 (pad. 45)<br>Rate 0.1..10 (pad. 7)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® CE-1 Chorus Ensemble*. |
| 124 | Jet | SB | Depth 0..100 (pad. 30)<br>Rate 0.1..10 (pad. 0.5)<br>F.Back 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0) | Based on the A/DA® Flanger* (jet sweep). |
| 603 | Flanger ST | SB | Depth 0..100 (pad. 30)<br>Rate 0.1..10 (pad. 1)<br>P.Delay 0..100 (pad. 50)<br>F.Back 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® BF-2 Flanger* (stereo). |
| 125 | Flanser | SB | Rate 0.1..10 (pad. 5)<br>F-Depth 0..100 (pad. 40)<br>P-Depth 0..100 (pad. 40)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® BF-2 Flanger*. |
| 126 | Phaser M | SB | Depth 0..100 (pad. 72)<br>Rate 0.1..10 (pad. 2)<br>F.Back 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0) | Based on the MXR® Phase 45*. |
| 601 | BBD Phaser | SB | Depth 0..100 (pad. 70)<br>Rate 0.1..10 (pad. 2)<br>Sync (0=Off/1=On; pad. 0) | Based on the Electro-Harmonix® Small Stone®* phaser. |
| 120 | Phaser ST | SB | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 1.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the MXR® Phase 90* (stereo). |
| 602 | Lofi Vibrato | SB | Depth 0..100 (pad. 40)<br>Rate 0.1..10 (pad. 5)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® VB-2 Vibrato* (lo-fi). |
| 127 | Vibrato ST | SB | Depth 0..100 (pad. 70)<br>Rate 0.1..10 (pad. 2.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® VB-2 Vibrato* (stereo). |

## DRV

| ID | Modelo | Origem | Parâmetros (faixa, padrão) | Baseado em / descrição |
|---|---|---|---|---|
| 201 | Scream | PM | Gain 0..100 (pad. 40)<br>Tone 0..100 (pad. 70)<br>Vol 0..100 (pad. 50) | Based on the Ibanez® TS-808 Tube Screamer®*. |
| 202 | Butter OD | PM | Gain 0..100 (pad. 40)<br>Vol 0..100 (pad. 50) | Smooth 2-knob 'yellow box' overdrive. |
| 203 | JP Dist | PM | Gain 0..100 (pad. 50)<br>Tone 0..100 (pad. 50)<br>Vol 0..100 (pad. 50) | Punchy orange-box 3-knob distortion. |
| 204 | Shark | PM | Gain 0..100 (pad. 50)<br>Tone 0..100 (pad. 50)<br>Vol 0..100 (pad. 50) | Based on the MI Audio® Crunch Box®*. |
| 205 | Dark Mouse | PM | Gain 0..100 (pad. 50)<br>Filter 0..100 (pad. 50)<br>Vol 0..100 (pad. 50) | Based on the ProCo® RAT™* distortion. |
| 206 | Grey Fuzz | PM | Fuzz 0..100 (pad. 50)<br>Vol 0..100 (pad. 50) | Based on the Sola Sound® Tone Bender Mk II®* fuzz. |
| 207 | Red Fuzz | PM | Fuzz 0..100 (pad. 50)<br>Vol 0..100 (pad. 50) | Based on the Dallas-Arbiter® Fuzz Face®* fuzz. |
| 208 | Bass Drive | PM | Gain 0..100 (pad. 50)<br>Blend 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Overdrive voiced for bass. |

## AMP

| ID | Modelo | Origem | Parâmetros (faixa, padrão) | Baseado em / descrição |
|---|---|---|---|---|
| 301 | TWD Deluxe | PM | Gain 0..100 (pad. 30)<br>Tone 0..100 (pad. 50)<br>Vol 0..100 (pad. 50) | Based on Fender® Tweed Deluxe*. |
| 302 | B-Man N | PM | Gain 0..100 (pad. 30)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Fender® '59 Bassman®* (normal channel). |
| 303 | Dark Twin | PM | Gain 0..100 (pad. 35)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 40)<br>Treble 0..100 (pad. 60)<br>Bright (0=Off/1=On; pad. 1) | Based on Fender® '65 Twin Reverb®*. |
| 304 | Voks 30N | PM | Gain 0..100 (pad. 30)<br>Tone Cut 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bright (0=Off/1=On; pad. 0) | Based on VOX® AC30HW* (normal channel). |
| 305 | Jazz 120 | PM | Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50)<br>Bright (0=Off/1=On; pad. 0) | Based on Roland® Jazz Chorus* (JC-120). |
| 306 | Brit 45 | PM | Gain 0..100 (pad. 25)<br>Pres 0..100 (pad. 65)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 45)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 65) | Based on Marshall® JTM45* (normal channel). |
| 307 | Brit 50JP | PM | Gain 1 0..100 (pad. 40)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50)<br>Gain 2 0..100 (pad. 50) | Based on Marshall® JTM50* (jumped channels). |
| 308 | Brit 800 | PM | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Marshall® JCM800*. |
| 309 | B-Man B | PM | Gain 0..100 (pad. 35)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Fender® '59 Bassman®* (bright channel). |
| 310 | Voks 30TB | PM | Gain 0..100 (pad. 30)<br>Tone Cut 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Treble 0..100 (pad. 50)<br>Char (0=Cool/1=Hot; pad. 0) | Based on VOX® AC30HW* (Top Boost channel). |
| 311 | Sol 100 OD | PM | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Soldano® SLO-100* (crunch tone). |
| 312 | Dizzy VH | PM | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Diezel® VH4* (channel 3). |
| 313 | Eng 120 | PM | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on ENGL® Savage 120*. |
| 314 | Halen 51 | PM | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50)<br>Pres 0..100 (pad. 50) | Based on Peavey® 5150®* (lead channel). |
| 315 | Sol 100 LD | PM | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Soldano® SLO-100* (overdrive channel). |
| 316 | Calif DualV | PM | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Mesa/Boogie® Dual Rectifier®* (vintage mode). |
| 317 | Calif DualM | PM | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Mesa/Boogie® Dual Rectifier®* (modern mode). |
| 318 | Eng Power | PM | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on ENGL® Powerball II* (lead channel). |
| 319 | Flyman B1+ | PM | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Friedman® BE-100* ('Brown Eye', HBE channel). |
| 320 | Bog XT V | PM | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Bogner® Ecstasy* (red channel, vintage mode). |
| 321 | A BassVT | PM | Gain 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>MidFreq (0=220Hz/1=450Hz/2=800Hz/3=1.6kHz/4=3kHz; pad. 1)<br>Treble 0..100 (pad. 50)<br>Vol 0..100 (pad. 50) | Based on Ampeg® SVT* bass amp. |
| 322 | Voks Bass | PM | Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on VOX® AC100* bass amp. |
| 331 | Calif Star CL | SB | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Mesa/Boogie® Lone Star* (clean channel). |
| 329 | Superb CL | SB | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on the Matchless™ Chieftain 212 combo* (clean tone). |
| 327 | Bog SV CL | SB | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Bogner® Shiva* (clean channel). |
| 323 | Doctor CL | SB | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on the Dr. Z® Maz 38 Sr.* combo (clean sound). |
| 336 | Brit 50 | SB | Gain 0..100 (pad. 40)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Marshall® JTM50*. |
| 326 | Supero 2 OD | SB | Gain1 0..100 (pad. 50)<br>Tone1 0..100 (pad. 50)<br>Gain2 0..100 (pad. 50)<br>Tone2 0..100 (pad. 50)<br>Vol 0..100 (pad. 50) | Based on the Supro® Dual-Tone 1624T* (CH1+2, dirty tone). Two linked channels, each with its own gain and tone control. |
| 325 | Calif IIC+ | SB | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Mesa/Boogie® Mark IIC+*. |
| 337 | Superb OD | SB | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on the Matchless™ Chieftain 212 combo* (overdrive tone). |
| 338 | Doctor OD | SB | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on the Dr. Z® Maz 38 Sr.* combo (drive sound). |
| 324 | Flyman B1 | SB | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Friedman® BE-100* ('Brown Eye', BE channel). |
| 330 | Brit 900 | SB | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Marshall® JCM900*. |
| 332 | Dizzy VH+ | SB | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Diezel® VH4* (channel 4, high-gain lead). |
| 334 | Calif IV LD | SB | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Mesa/Boogie® Mark IV* (lead channel). |
| 328 | Bog XT M | SB | Gain 0..100 (pad. 50)<br>Pres 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Bogner® Ecstasy* (red channel, modern mode). |
| 335 | Tanger R100 | SB | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Orange® Rockerverb 100* (dirty channel). |
| 333 | Calif Bass | SB | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Based on Mesa/Boogie® Bass 400+* bass amp. |

## IR

| ID | Modelo | Origem | Parâmetros (faixa, padrão) | Baseado em / descrição |
|---|---|---|---|---|
| 401 | TWD 1x8 | PM | Vol 0..100 (pad. 50) | 1x8" cabinet voiced after the Fender® Champ*. |
| 402 | TWD-P 1x10 | PM | Vol 0..100 (pad. 50) | 1x10" cabinet voiced after the Fender® Princeton*. |
| 403 | Viblux 1x12 | PM | Vol 0..100 (pad. 50) | 1x12" cabinet voiced after the Fender® Vibrolux*. |
| 404 | Voks 1x12 | PM | Vol 0..100 (pad. 50) | 1x12" cabinet voiced after the VOX® AC15*. |
| 405 | TWD 2x12 | PM | Vol 0..100 (pad. 50) | 2x12" cabinet voiced after a custom Fender® Tweed*. |
| 406 | Double 2x12 | PM | Vol 0..100 (pad. 50) | 2x12" cabinet voiced after the Fender® '65 Twin Reverb*. |
| 407 | Star 2x12 | PM | Vol 0..100 (pad. 50) | 2x12" cabinet voiced after the Mesa/Boogie® Lone Star*. |
| 408 | Jazz 2x12 | PM | Vol 0..100 (pad. 50) | 2x12" cabinet voiced after the Roland® Jazz Chorus*. |
| 409 | BritGN 2x12 | PM | Vol 0..100 (pad. 50) | 2x12" Marshall®-style cabinet with Celestion® Greenback®* speakers. |
| 410 | BritGN 4x12 | PM | Vol 0..100 (pad. 50) | 4x12" Marshall®-style cabinet with Celestion® Greenback®* speakers. |
| 411 | Bog 4x12 | PM | Vol 0..100 (pad. 50) | 4x12" cabinet voiced after a Bogner®* cab. |
| 412 | Dizzy 4x12 | PM | Vol 0..100 (pad. 50) | 4x12" cabinet voiced after a Diezel®* cab. |
| 413 | Halen 4x12 | PM | Vol 0..100 (pad. 50) | 4x12" cabinet voiced after the Peavey® 6505*. |
| 414 | Sol 4x12 | PM | Vol 0..100 (pad. 50) | 4x12" cabinet voiced after a Soldano®* cab. |
| 415 | Dual 4x12 | PM | Vol 0..100 (pad. 50) | 4x12" cabinet voiced after the Mesa/Boogie® Rectifier®*. |
| 421 | Bass 4x10 | PM | Vol 0..100 (pad. 50) | Based on an Ampeg® SVT-410* 4x10" bass cabinet. |
| 416 | User IR 1 | PM | Vol 0..100 (pad. 50) | User-loaded cabinet impulse response. |
| 417 | User IR 2 | PM | Vol 0..100 (pad. 50) | User-loaded cabinet impulse response. |
| 418 | User IR 3 | PM | Vol 0..100 (pad. 50) | User-loaded cabinet impulse response. |
| 419 | User IR 4 | PM | Vol 0..100 (pad. 50) | User-loaded cabinet impulse response. |
| 420 | User IR 5 | PM | Vol 0..100 (pad. 50) | User-loaded cabinet impulse response. |
| 422 | User IR 6 | PM | Vol 0..100 (pad. 50) | User-loaded cabinet impulse response. |
| 423 | User IR 7 | PM | Vol 0..100 (pad. 50) | User-loaded cabinet impulse response. |
| 424 | User IR 8 | PM | Vol 0..100 (pad. 50) | User-loaded cabinet impulse response. |
| 425 | User IR 9 | PM | Vol 0..100 (pad. 50) | User-loaded cabinet impulse response. |
| 426 | User IR 10 | PM | Vol 0..100 (pad. 50) | User-loaded cabinet impulse response. |

## EQ

| ID | Modelo | Origem | Parâmetros (faixa, padrão) | Baseado em / descrição |
|---|---|---|---|---|
| 501 | GT EQ 1 | PM | 125Hz -50..50 (pad. 0)<br>400Hz -50..50 (pad. 0)<br>800Hz -50..50 (pad. 0)<br>1.6kHz -50..50 (pad. 0)<br>4kHz -50..50 (pad. 0)<br>Vol 0..100 (pad. 50) | 5-band graphic EQ for guitar. |
| 502 | GT EQ 2 | PM | 100Hz -50..50 (pad. 0)<br>500Hz -50..50 (pad. 0)<br>1kHz -50..50 (pad. 0)<br>3kHz -50..50 (pad. 0)<br>6kHz -50..50 (pad. 0)<br>Vol 0..100 (pad. 50) | 5-band graphic EQ for guitar. |
| 503 | Bass EQ | PM | 50Hz -50..50 (pad. 0)<br>120Hz -50..50 (pad. 0)<br>400Hz -50..50 (pad. 0)<br>800Hz -50..50 (pad. 0)<br>4.5kHz -50..50 (pad. 0)<br>Vol 0..100 (pad. 50) | 5-band graphic EQ for bass. |
| 504 | Studio EQ | CFW | Low Cut 0..100 → Off … 800Hz (pad. 0)<br>Bass -12..12 → -12.0dB … +12.0dB (pad. 0)<br>Mid Freq -50..50 → 100Hz … 6.40kHz (pad. 0)<br>Mid -12..12 → -12.0dB … +12.0dB (pad. 0)<br>Q -50..50 → 0.30 … 8.00 (pad. 0)<br>Treble -12..12 → -12.0dB … +12.0dB (pad. 0)<br>High Cut 0..100 → 1.00kHz … Off (pad. 100)<br>VOL 0..100 (pad. 50) | Studio EQ: low cut, bass shelf (100 Hz), sweepable mid with Q, treble shelf (4 kHz), high cut. |
| 505 | Cut 24 | CFW | Low Cut 0..100 → Off … 800Hz (pad. 38)<br>High Cut 0..100 → 1.00kHz … Off (pad. 69)<br>24dB (0=Off/1=On; pad. 1)<br>VOL 0..100 (pad. 50) | Low cut and high cut, 24 dB/oct (or 12 dB/oct with 24dB off). |
| 506 | Parametric 3 | CFW | Low F 0..100 → 40Hz … 640Hz (pad. 33)<br>Low -12..12 → -12.0dB … +12.0dB (pad. 0)<br>Mid F -50..50 → 100Hz … 6.40kHz (pad. 0)<br>Mid -12..12 → -12.0dB … +12.0dB (pad. 0)<br>High F 0..100 → 1.00kHz … 16.0kHz (pad. 40)<br>High -12..12 → -12.0dB … +12.0dB (pad. 0)<br>Q -50..50 → 0.30 … 8.00 (pad. 0)<br>VOL 0..100 (pad. 50) | Three sweepable bands with one shared Q. |
| 507 | Tilt EQ | CFW | Tilt -12..12 → -12.0dB … +12.0dB (pad. 0)<br>Pivot -50..50 → 200Hz … 3.20kHz (pad. 0)<br>Low Cut 0..100 → Off … 800Hz (pad. 0)<br>High Cut 0..100 → 1.00kHz … Off (pad. 100)<br>VOL 0..100 (pad. 50) | Tilts the tone darker or brighter around the pivot, with low and high cut. |

## FX2

| ID | Modelo | Origem | Parâmetros (faixa, padrão) | Baseado em / descrição |
|---|---|---|---|---|
| 101 | COMP 1 | PM | Sustain 0..100 (pad. 20)<br>Vol 0..100 (pad. 50) | Based on the Ross® Compressor*. |
| 102 | COMP 2 | PM | Sustain 0..100 (pad. 20)<br>Attack 0..100 (pad. 60)<br>Vol 0..100 (pad. 50)<br>Clip 0..100 (pad. 10) | Based on the Keeley® Compressor* (4-knob). |
| 103 | Touch Wah | PM | Sense 0..100 (pad. 50)<br>Range 0..100 (pad. 50)<br>Q 0..100 (pad. 50)<br>Mix 0..100 (pad. 50)<br>Mode (0=Guitar/1=Bass; pad. 0) | Wide-range envelope filter (touch wah) that follows your picking. |
| 104 | Auto Wah | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Vol 0..100 (pad. 50)<br>Low 0..100 (pad. 25)<br>Q 0..100 (pad. 70)<br>High 0..100 (pad. 60)<br>Sync (0=Off/1=On; pad. 0) | Auto-wah with a continuous sweep, for guitar or bass. |
| 105 | Boost | PM | Gain 0..100 (pad. 20)<br>+3dB (0=Off/1=On; pad. 1)<br>Bright (0=Off/1=On; pad. 1) | Based on the Xotic® EP Booster*. |
| 106 | A-Chorus | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Tone 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0)<br>Stereo (-1=Off/0=On; pad. 0) | Based on the Arion® SCH-1 Stereo Chorus*. |
| 107 | B-Chorus | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Vol 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0)<br>Stereo (-1=Off/0=On; pad. 0) | Vintage ensemble chorus voiced for bass. |
| 108 | Flanger | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>P.Delay 0..100 (pad. 50)<br>F.Back 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0) | Classic flanger with a rich, swirling sweep. |
| 109 | Phaser | PM | Rate 0.1..10 (pad. 0.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the MXR® Phase 90* (M101). |
| 110 | Vibe | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the Voodoo Lab® Micro Vibe*. |
| 111 | Vibrato | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® VB-2 Vibrato*. |
| 112 | Tremolo | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the Demeter® TRM-1 Tremulator*. |
| 113 | Sine Trem | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Vol 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0) | Sine-wave tremolo with a wide rate and depth range. |
| 114 | Bias Trem | PM | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 0.5)<br>Vol 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0)<br>Bias 0..100 (pad. 50) | Bias-modulated tremolo with a wide rate and depth range. |
| 116 | Octave | PM | Low 0..100 (pad. 50)<br>High 0..100 (pad. 50)<br>Dry 0..100 (pad. 50) | Polyphonic octave with sub and upper voices. |
| 117 | Pitch | PM | High 0..24 (pad. 12)<br>Low Pitch -24..0 (pad. -12)<br>Dry 0..100 (pad. 50)<br>H-Vol 0..100 (pad. 50)<br>L-Vol 0..100 (pad. 50) | Polyphonic pitch-shifter and harmonizer. |
| 118 | Detune | PM | Detune -50..50 (pad. -25)<br>Wet 0..100 (pad. 50)<br>Dry 0..100 (pad. 50) | Light detune that thickens the tone like a chorus. |
| 122 | C-Wah | SB | Range 0..100 (pad. 50)<br>Q 0..100 (pad. 50)<br>Vol 0..100 (pad. 50) | Based on the Dunlop® Cry Baby®* wah. |
| 121 | Crystal Chorus | SB | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 3.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® CH-1 Super Chorus*. |
| 123 | Whirlcho | SB | Depth 0..100 (pad. 25)<br>Rate 0.1..10 (pad. 2.8)<br>Sync (0=Off/1=On; pad. 0) | Based on a rotary speaker / Leslie®* simulation. |
| 119 | Fullchor | SB | Depth 0..100 (pad. 45)<br>Rate 0.1..10 (pad. 7)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® CE-1 Chorus Ensemble*. |
| 124 | Jet | SB | Depth 0..100 (pad. 30)<br>Rate 0.1..10 (pad. 0.5)<br>F.Back 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0) | Based on the A/DA® Flanger* (jet sweep). |
| 603 | Flanger ST | SB | Depth 0..100 (pad. 30)<br>Rate 0.1..10 (pad. 1)<br>P.Delay 0..100 (pad. 50)<br>F.Back 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® BF-2 Flanger* (stereo). |
| 125 | Flanser | SB | Rate 0.1..10 (pad. 5)<br>F-Depth 0..100 (pad. 40)<br>P-Depth 0..100 (pad. 40)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® BF-2 Flanger*. |
| 126 | Phaser M | SB | Depth 0..100 (pad. 72)<br>Rate 0.1..10 (pad. 2)<br>F.Back 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0) | Based on the MXR® Phase 45*. |
| 601 | BBD Phaser | SB | Depth 0..100 (pad. 70)<br>Rate 0.1..10 (pad. 2)<br>Sync (0=Off/1=On; pad. 0) | Based on the Electro-Harmonix® Small Stone®* phaser. |
| 120 | Phaser ST | SB | Depth 0..100 (pad. 50)<br>Rate 0.1..10 (pad. 1.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the MXR® Phase 90* (stereo). |
| 602 | Lofi Vibrato | SB | Depth 0..100 (pad. 40)<br>Rate 0.1..10 (pad. 5)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® VB-2 Vibrato* (lo-fi). |
| 127 | Vibrato ST | SB | Depth 0..100 (pad. 70)<br>Rate 0.1..10 (pad. 2.5)<br>Sync (0=Off/1=On; pad. 0) | Based on the Boss® VB-2 Vibrato* (stereo). |
| 651 | Drop | CFW | Drop (0=-1/1=-2/2=-3/3=-4/4=-5/5=-6/6=-7/7=OCT/8=OCT+DRY; pad. 1)<br>Moment (0=Off/1=On; pad. 0) | The Drop: a fixed drop of 1 to 7 semitones or an octave (OCT, OCT+DRY with the dry), polyphonic, tracks down to the low B. Best for drop / down tuning, chords and riffs. MOMENT: the footswitch acts only while held. |
| 652 | Wham | CFW | Effect (0=+2OCT/1=+OCT/2=+5TH/3=+4TH/4=-2ND/5=-4TH/6=-5TH/7=-OCT/8=-2OCT/9=DIVE/10=-8v+8v/11=-5-4/12=-4-m3/13=+5+7/14=+5+6/15=+4+5/16=+3+4/17=+m3+3/18=+2+3/19=SHALLOW/20=DEEP; pad. 1)<br>Chords (0=CLASSIC/1=CHORDS; pad. 1)<br>Pedal 0..100 (pad. 0) | Whammy 5: the 21 settings of the selector (Whammy bends up / down, Harmony intervals, Detune); the treadle = PEDAL: put it on the EXP pedal or a pedal A–D. CLASSIC for single notes (tighter, less latency), CHORDS for chords. |
| 653 | Rico | CFW | Pitch (0=2ND/1=4TH/2=5TH/3=7TH/4=OCT/5=2OCT/6=OCT+DRY; pad. 4)<br>Range (0=UP/1=DOWN; pad. 0)<br>Shift 0..8000 (pad. 50)<br>Return 0..8000 (pad. 300)<br>Moment (0=Off/1=On; pad. 0) | Ricochet: on the footswitch the pitch jumps to the interval in the SHIFT time and comes back in the RETURN time when you release it (OFF). RANGE: up or down. MOMENT: the footswitch acts only while held. |
| 654 | Harmony | CFW | Whammy (0=+2OCT/1=+OCT/2=+5TH/3=+4TH/4=-2ND/5=-4TH/6=-5TH/7=-OCT/8=-2OCT/9=DIVE/10=-8v+8v/11=-5-4/12=-4-m3/13=+5+7/14=+5+6/15=+4+5/16=+3+4/17=+m3+3/18=+2+3/19=SHALLOW/20=DEEP; pad. 1)<br>Drop (0=+1/1=+2/2=+3/3=+4/4=+5/5=+6/6=+7/7=+OCT/8=+OCT+D/9=-1/10=-2/11=-3/12=-4/13=-5/14=-6/15=-7/16=-OCT/17=-OCT+D; pad. 10)<br>Drop On (0=Off/1=On; pad. 0)<br>Pedal 0..100 (pad. 0) | Whammy DT: the Whammy selector and treadle plus DROP TUNE (+1..+7, ±OCT) under it: the whole signal retuned, the Whammy on top. DROP ON switches the drop tune. |
| 655 | Sub Oct | CFW | Direct 0..100 (pad. 100)<br>+1 Oct 0..100 (pad. 0)<br>-1 Oct 0..100 (pad. 100)<br>-2/Range 0..100 (pad. 0)<br>Mode (0=VINTAGE/1=POLY; pad. 1)<br>Input (0=GUITAR/1=BASS; pad. 0) | OC-5: -1 and -2 octaves (VINTAGE, mono like the original) or -1 polyphonic with RANGE (POLY: only the band below the RANGE knob gets the octave), +1 octave; GUITAR / BASS input. |
| 656 | Range Oct | CFW | Direct 0..100 (pad. 100)<br>Oct 1 0..100 (pad. 100)<br>Control 0..100 (pad. 50)<br>Mode (0=DRIVE/1=OCT 2/2=POLY; pad. 2) | OC-3: one octave down plus CONTROL: POLY = the RANGE of the octave, OCT 2 = the -2 octave level, DRIVE = a drive on direct + octave (DIRECT = the volume). |
| 657 | Pog | CFW | Dry 0..100 (pad. 100)<br>-2 Oct 0..100 (pad. 0)<br>-1 Oct 0..100 (pad. 60)<br>+1 Oct 0..100 (pad. 80)<br>+2 Oct 0..100 (pad. 0)<br>Attack 0..100 (pad. 0)<br>LP Filt 0..100 (pad. 100)<br>Detune 0..100 (pad. 0) | POG2: dry, -2 / -1 / +1 / +2 octave sliders (only the two highest play; tie: -1, then +2, then the lower), ATTACK swell, LP FILTER, DETUNE. Best for organ / 12-string sounds. |

## DLY

| ID | Modelo | Origem | Parâmetros (faixa, padrão) | Baseado em / descrição |
|---|---|---|---|---|
| 701 | Pure | PM | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Clean digital delay with clear, uncolored repeats. |
| 702 | Slap | PM | Mix 0..100 (pad. 20)<br>Time 20..300 (pad. 150)<br>F.Back 0..100 (pad. 30)<br>Trail (0=Off/1=On; pad. 0)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Short slapback echo for vintage bounce. |
| 703 | Warm | PM | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Warm analog-voiced delay with darkening repeats. |
| 704 | Mag | PM | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Solid-state tape-echo emulation. |
| 705 | Tube | PM | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Tube tape-echo emulation with saturated repeats. |
| 706 | Reverse | PM | Mix 0..100 (pad. 20)<br>Time 20..500 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Reverse delay for backwards, swelling trails. |
| 707 | Analog | PM | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Reproduces the sound of a vintage 1980's rack-mount delay machine. Based on the Roland® SDE-3000*. |
| 708 | Sweep | PM | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>S-Depth 0..100 (pad. 50)<br>S-Rate 0..100 (pad. 50)<br>S-Sync (0=Off/1=On; pad. 0)<br>D-Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0) | Delay with a filter sweeping across the repeats. |
| 709 | Ping Pong | PM | Mix 0..100 (pad. 20)<br>Time 20..500 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Stereo delay that bounces repeats left to right. |
| 751 | Studio Delay | CFW | Mix 0..100 (pad. 30)<br>Time 20..1000 (pad. 400)<br>F.Back 0..100 (pad. 35)<br>Low Cut 0..100 → Off … 800Hz (pad. 0)<br>High Cut 0..100 → 1.00kHz … Off (pad. 100)<br>Mod 0..100 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Clean digital delay with low / high cut on the repeats, modulation, ducking and trails. |
| 752 | Tape Echo | CFW | Mix 0..100 (pad. 30)<br>Time 20..1000 (pad. 350)<br>F.Back 0..100 (pad. 40)<br>Age 0..100 (pad. 40)<br>Wow 0..100 (pad. 30)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Tape echo: every repeat darker and a little saturated, with wow and flutter. |
| 753 | Dual Delay | CFW | Mix 0..100 (pad. 30)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Tap 2 (0=1/4/1=1/3/2=1/2/3=2/3/4=3/4; pad. 4)<br>Balance 0..100 (pad. 50)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Two taps: Time (follows the tap tempo) and a second tap at 1/4 .. 3/4 of it, for rhythmic patterns. |
| 754 | Shimmer Delay | CFW | Mix 0..100 (pad. 35)<br>Time 20..1000 (pad. 450)<br>F.Back 0..100 (pad. 45)<br>Shimmer 0..100 (pad. 60)<br>Mod 0..100 (pad. 20)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Every repeat an octave higher: shimmering trails (try it before a long reverb). |
| 755 | Swell Delay | CFW | Mix 0..100 (pad. 40)<br>Time 20..1000 (pad. 400)<br>F.Back 0..100 (pad. 40)<br>Swell 0..100 → 50ms … 1000ms (pad. 50)<br>Mod 0..100 (pad. 25)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Each note fades in (volume swell), then repeats: ambient pads from single notes. |
| 756 | Lo-Fi Delay | CFW | Mix 0..100 (pad. 35)<br>Time 20..2000 (pad. 600)<br>F.Back 0..100 (pad. 40)<br>Crush 0..100 (pad. 40)<br>Mod 0..100 (pad. 20)<br>Tone -50..50 → Dark 50 … Thin 50 (pad. 0)<br>Duck 0..100 (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Dirty, filtered repeats up to 2 seconds (half sample rate, bit crush). |
| 716 | Echo | SB | Mix 0..100 (pad. 35)<br>Time 20..1000 (pad. 72)<br>F.Back 0..100 (pad. 50)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0) | Based on the Maestro® Echoplex® EP-3* tape echo. |
| 715 | Shiny | SB | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0) | Bright, shimmering delay voicing. |
| 714 | Dark | SB | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0) | Dark, filtered delay voicing. |
| 717 | Float | SB | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0) | Smart Box delay voicing (firmware V1.0.6 model "Float"). |
| 711 | Damage | SB | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0) | Lo-fi, broken-up delay voicing. |
| 710 | Flash | SB | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0) | Fast, bright delay voicing. |
| 718 | Shake | SB | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0) | Smart Box delay voicing (firmware V1.0.6 model "Shake"). |
| 713 | Glost | SB | Mix 0..100 (pad. 20)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 30)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0) | Ghostly ambient delay voicing. |
| 712 | Flutter | SB | Mix 0..100 (pad. 26)<br>Time 20..1000 (pad. 500)<br>F.Back 0..100 (pad. 35)<br>Sync (0=Off/1=On; pad. 0)<br>Trail (0=Off/1=On; pad. 0) | Wobbly tape-flutter delay voicing. |

## RVB

| ID | Modelo | Origem | Parâmetros (faixa, padrão) | Baseado em / descrição |
|---|---|---|---|---|
| 801 | Air | PM | Mix 0..100 (pad. 30)<br>Decay 0..100 (pad. 50)<br>Damp 0..100 (pad. 0)<br>High Cut 0..100 → Stock … 3.67kHz (pad. 0)<br>Low Cut 0..100 → Stock … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Airy ambience with an open, natural tail. |
| 802 | Room | PM | Mix 0..100 (pad. 30)<br>Decay 0..100 (pad. 50)<br>High Cut 0..100 → Stock … 3.67kHz (pad. 0)<br>Low Cut 0..100 → Stock … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Tight room reverb with a short decay. |
| 803 | Hall | PM | Mix 0..100 (pad. 30)<br>Decay 0..100 (pad. 50)<br>High Cut 0..100 → Stock … 3.67kHz (pad. 0)<br>Low Cut 0..100 → Stock … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Concert-hall reverb with a long, smooth tail. |
| 804 | Church | PM | Mix 0..100 (pad. 30)<br>Decay 0..100 (pad. 50)<br>High Cut 0..100 → Stock … 3.67kHz (pad. 0)<br>Low Cut 0..100 → Stock … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Cathedral reverb with a long, resonant decay. |
| 805 | Plate 1 | PM | Mix 0..100 (pad. 30)<br>Decay 0..100 (pad. 50)<br>High Cut 0..100 → Stock … 3.67kHz (pad. 0)<br>Low Cut 0..100 → Stock … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Dense, bright studio plate reverb. |
| 806 | Plate 2 | PM | Mix 0..100 (pad. 30)<br>Decay 0..100 (pad. 50)<br>Damp 0..100 (pad. 50)<br>High Cut 0..100 → Stock … 3.67kHz (pad. 0)<br>Low Cut 0..100 → Stock … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Warmer, grainier vintage plate reverb. |
| 807 | Spring | PM | Mix 0..100 (pad. 30)<br>Decay 0..100 (pad. 50)<br>High Cut 0..100 → Stock … 3.67kHz (pad. 0)<br>Low Cut 0..100 → Stock … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Amp-style spring reverb with a lively drip. |
| 808 | Light | PM | Mix 0..100 (pad. 30)<br>Decay 0..100 (pad. 50)<br>High Cut 0..100 → Stock … 3.67kHz (pad. 0)<br>Low Cut 0..100 → Stock … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Bright, lush reverb with a shimmering top. |
| 809 | Ocean | PM | Mix 0..100 (pad. 30)<br>Decay 0..100 (pad. 50)<br>High Cut 0..100 → Stock … 3.67kHz (pad. 0)<br>Low Cut 0..100 → Stock … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Huge, deep reverb with a cavernous decay. |
| 810 | Dream | PM | Mix 0..100 (pad. 30)<br>Decay 0..100 (pad. 50)<br>Damp 0..100 (pad. 0)<br>Mod 0..100 (pad. 50)<br>High Cut 0..100 → Stock … 3.67kHz (pad. 0)<br>Low Cut 0..100 → Stock … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Modulated reverb with a lush, swirling tail. |
| 851 | Studio Verb | CFW | Mix 0..100 (pad. 30)<br>Mod 0..100 (pad. 10)<br>Decay 0..100 → 0.30s … 20s (pad. 45)<br>High Cut 0..100 → 500Hz … 3.67kHz (pad. 100)<br>Damp 0..100 (pad. 30)<br>Low Cut 0..100 → Off … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Every control of the reverb engine: decay up to 20 s, damping, low / high cut, modulation, trails. |
| 852 | Ambient | CFW | Mix 0..100 (pad. 40)<br>Mod 0..100 (pad. 50)<br>Decay 0..100 → 2.0s … 30s (pad. 50)<br>Tone 0..100 → 500Hz … 3.67kHz (pad. 70)<br>Damp 0..100 (pad. 40)<br>Low Cut 0..100 → Off … 800Hz (pad. 25)<br>Trails (0=Off/1=On; pad. 0) | Long, modulated washes: decay 2 to 30 seconds. |
| 853 | Freeze | CFW | Mix 0..100 (pad. 50)<br>Freeze (0=Off/1=On; pad. 0)<br>Decay 0..100 → 2.0s … 30s (pad. 60)<br>Tone 0..100 → 500Hz … 3.67kHz (pad. 70)<br>Damp 0..100 (pad. 30)<br>Low Cut 0..100 → Off … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | Freeze On holds the tail for a long time, like a pad you play over (it fades slowly); Off = a long reverb. |
| 854 | Duck Verb | CFW | Mix 0..100 (pad. 40)<br>Duck 0..100 (pad. 50)<br>Decay 0..100 → 0.30s … 20s (pad. 55)<br>High Cut 0..100 → 500Hz … 3.67kHz (pad. 100)<br>Damp 0..100 (pad. 30)<br>Sens 0..100 (pad. 50)<br>Release 0..100 → 50ms … 2000ms (pad. 50)<br>Trails (0=Off/1=On; pad. 0) | The reverb steps back while you play and blooms in the pauses. |
| 855 | Gated | CFW | Mix 0..100 (pad. 50)<br>Sens 0..100 (pad. 50)<br>Decay 0..100 → 0.30s … 20s (pad. 40)<br>High Cut 0..100 → 500Hz … 3.67kHz (pad. 100)<br>Damp 0..100 (pad. 20)<br>Gate 0..100 → 50ms … 500ms (pad. 50)<br>Low Cut 0..100 → Off … 800Hz (pad. 0)<br>Trails (0=Off/1=On; pad. 0) | 80s gated reverb: open while you play, cut after the Gate time. |

## Clone

| ID | Modelo | Origem | Parâmetros (faixa, padrão) | Baseado em / descrição |
|---|---|---|---|---|
| 901 | User Profile 1 | PM | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Your own captured amp profile with a 3-band EQ. |
| 902 | User Profile 2 | PM | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Your own captured amp profile with a 3-band EQ. |
| 903 | User Profile 3 | PM | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Your own captured amp profile with a 3-band EQ. |
| 904 | User Profile 4 | PM | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Your own captured amp profile with a 3-band EQ. |
| 905 | User Profile 5 | PM | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Your own captured amp profile with a 3-band EQ. |
| 906 | User Profile 6 | PM | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Your own captured amp profile with a 3-band EQ. |
| 907 | User Profile 7 | PM | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Your own captured amp profile with a 3-band EQ. |
| 908 | User Profile 8 | PM | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Your own captured amp profile with a 3-band EQ. |
| 909 | User Profile 9 | PM | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Your own captured amp profile with a 3-band EQ. |
| 910 | User Profile 10 | PM | Gain 0..100 (pad. 50)<br>Vol 0..100 (pad. 50)<br>Bass 0..100 (pad. 50)<br>Middle 0..100 (pad. 50)<br>Treble 0..100 (pad. 50) | Your own captured amp profile with a 3-band EQ. |
