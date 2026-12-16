# Transducers

Piezos, centre frequency, drive and high-voltage source in the analysed papers. Mounting and other
details are in each note's "Transducer" section. "–" means the paper does not say.

| Centre frequency | Transducer | Arrangement | Drive | High-voltage source | Coupling or mounting | Paper |
|---|---|---|---|---|---|---|
| 1 MHz | Two SMFM21F1000 elements, 12.95 mm diameter | CW, one transmits, one receives | 4 Vpp, OPA2830 | None: 5 V supply | In water, 30° up, facing upstream | [2022-water-velocity-cw.md](papers/2022-water-velocity-cw.md) |
| 1 MHz | Nine piezoceramic discs in parallel, maker and size – | Pulsed, shared transmit and receive | Antiphase logic buffers (SN74LVC1G125) into an LC network, 40 periods | None: 5.5 V supply | Abdomen; gate depth – | [2021-dai-fetal-demod.md](papers/2021-dai-fetal-demod.md) |
| 2 MHz and 5 MHz | – | Pulsed, single | Unnamed power amplifier | – | Head (2 MHz), neck (5 MHz) | [2008-ricci-embedded.md](papers/2008-ricci-embedded.md) |
| 2 MHz, 50 % bandwidth | TR0210LH, Signal Processing S.A. | Pulsed, single | 46 Vpp, 4 or 10 periods; MD1213 + TC6320 | LT8582 DC-DC, ±32 V | Immersed, or gel through acrylic wall | [2026-schierling-iup.md](papers/2026-schierling-iup.md) |
| 2 MHz (from screenshots) | – | Pulsed | DAC5652A into an undescribed amplifier | – | – | [2016-tcd-system.md](papers/2016-tcd-system.md) |
| 2.25 MHz | Two Vermon LA-2.25-32 arrays, 32 elements each | Pulsed, 16 transmit, 2 receive, steered 10° | TX7332 | – | Phantom | [2026-tinyprobe-live.md](papers/2026-tinyprobe-live.md) |
| 2.25 MHz | Two PZT-5A plates, 12.7 × 6.4 × 0.8 mm, air-backed | CW, one transmits, one receives | 2N3904 tuned amplifier | None: 9 V battery | Gel, through 1/16 inch plastic | [1991-jaffe-diy.md](papers/1991-jaffe-diy.md) |
| 2.5 MHz | Two unnamed single elements, one per side of the neck | Pulsed, each transmits and receives | 40 Vpp bipolar, 20 periods | In-house module from a 7.4 V battery; rails – | Neckband | [2019-carotid-neckband.md](papers/2019-carotid-neckband.md) |
| – (2.5 MHz bursts) | Single element, clamped on | Pulsed, single or separate pair | 10–80 Vpp, linear H-bridge (LT1210) | No HV rail: step-up transformer from 30 Vpp | Outside a steel pipe | [2017-ricci-industrial-pipe.md](papers/2017-ricci-industrial-pipe.md) |
| – (3.5 MHz bursts; 6 MHz in one caption) | Focused piston | Pulsed, single | – | – | Pipe | [2020-ricci-freq-estimator.md](papers/2020-ricci-freq-estimator.md) |
| – (3.8 MHz bursts) | – | Pulsed, single | – | – | 30° to the pipe axis | [2019-ricci-smps-noise.md](papers/2019-ricci-smps-noise.md) |
| 4 MHz | Two unnamed long elements, about 23 mm, unfocused | CW, one transmits, one receives | "Transmit amplifier" | – | Wedge, about 60° | [2021-kenny-flopatch-cw.md](papers/2021-kenny-flopatch-cw.md) |
| 7 MHz, 70 % bandwidth | Piston, emulating echoes | Test signal source | DAC and front end | – | 1 cm of gel, facing a scanner probe | [2021-ricci-emulator.md](papers/2021-ricci-emulator.md) |
| 8 MHz | Koven VRP-08, one element | Pulsed, single | 10 Vpp, 2–6 µs bursts | None: tuned driver from 5 V | – | [2023-garcia-psoc-pw.md](papers/2023-garcia-psoc-pw.md) |
| 8.1 MHz | Flat crystals from a Parks 909 probe, 2 × 5 × 0.23 mm, air-backed | CW, one or two transmit, one receives; five in a row proposed | – | – (inside the commercial unit) | 45° to the flow | [1999-awad-carotid-thesis.md](papers/1999-awad-carotid-thesis.md) |
| 30 MHz, 50 % bandwidth | PMN-PT single-crystal needle | Pulsed, single | 30 Vpp, 10 periods | – | 45° to the flow | [2008-hu-hf-pw-fpga.md](papers/2008-hu-hf-pw-fpga.md) |
| 35 MHz, 55 % bandwidth | LiNbO3 single element, 7.3 mm focus | Pulsed, single | 48 Vpp, 7 periods; TC6320 | – | About 75° to the flow | [2014-hf-multigate.md](papers/2014-hf-multigate.md) |

## Patterns

- **Frequency:** most designs work at 1–5 MHz. Shallow vessels use about 8 MHz, very small ones 30 MHz
  and above.
- **Pulsed drive varies widely:** up to 80 Vpp in one design, 40–48 Vpp in three, 30 Vpp in one, 10 Vpp in one, and
  logic buffers on 5.5 V in another. Low drive comes with long bursts or shallow targets.
  pic0rick's ±24 V (48 Vpp) is
  above most of these.
- **CW:** the two designs that state their supply need no high voltage (5 V and 9 V). All four use
  separate transmit and receive elements.
- **High-voltage source is poorly documented:** only the IUP names its converter. The
  industrial profiler avoids one with a step-up transformer.

## Papers without one

None so far.
