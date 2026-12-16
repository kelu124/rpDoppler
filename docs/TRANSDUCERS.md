# Transducers

Piezos, centre frequency, drive and high-voltage source in the analysed papers. Mounting and other
details are in each note's "Transducer" section. "–" means the paper does not say.

| Centre frequency | Transducer | Arrangement | Drive | High-voltage source | Coupling or mounting | Paper |
|---|---|---|---|---|---|---|
| 1 MHz | Two SMFM21F1000 elements, 12.95 mm diameter | CW, one transmits, one receives | 4 Vpp, OPA2830 | None: 5 V supply | In water, 30° up, facing upstream | [2022-water-velocity-cw.md](papers/2022-water-velocity-cw.md) |
| 2 MHz, 50 % bandwidth | TR0210LH, Signal Processing S.A. | Pulsed, single | 46 Vpp, 4 or 10 periods; MD1213 + TC6320 | LT8582 DC-DC, ±32 V | Immersed, or gel through acrylic wall | [2026-schierling-iup.md](papers/2026-schierling-iup.md) |
| 2 MHz (from screenshots) | – | Pulsed | DAC5652A into an undescribed amplifier | – | – | [2016-tcd-system.md](papers/2016-tcd-system.md) |
| 2.25 MHz | Two Vermon LA-2.25-32 arrays, 32 elements each | Pulsed, 16 transmit, 2 receive, steered 10° | TX7332 | – | Phantom | [2026-tinyprobe-live.md](papers/2026-tinyprobe-live.md) |
| 2.25 MHz | Two PZT-5A plates, 12.7 × 6.4 × 0.8 mm, air-backed | CW, one transmits, one receives | 2N3904 tuned amplifier | None: 9 V battery | Gel, through 1/16 inch plastic | [1991-jaffe-diy.md](papers/1991-jaffe-diy.md) |
| 2.5 MHz | Two unnamed single elements, one per side of the neck | Pulsed, each transmits and receives | 40 Vpp bipolar, 20 periods | In-house module from a 7.4 V battery; rails – | Neckband | [2019-carotid-neckband.md](papers/2019-carotid-neckband.md) |
| – (3.5 MHz bursts; 6 MHz in one caption) | Focused piston | Pulsed, single | – | – | Pipe | [2020-ricci-freq-estimator.md](papers/2020-ricci-freq-estimator.md) |
| – (3.8 MHz bursts) | – | Pulsed, single | – | – | 30° to the pipe axis | [2019-ricci-smps-noise.md](papers/2019-ricci-smps-noise.md) |
| 4 MHz | Two unnamed long elements, about 23 mm, unfocused | CW, one transmits, one receives | "Transmit amplifier" | – | Wedge, about 60° | [2021-kenny-flopatch-cw.md](papers/2021-kenny-flopatch-cw.md) |
| 7 MHz, 70 % bandwidth | Piston, emulating echoes | Test signal source | DAC and front end | – | 1 cm of gel, facing a scanner probe | [2021-ricci-emulator.md](papers/2021-ricci-emulator.md) |
| 35 MHz, 55 % bandwidth | LiNbO3 single element, 7.3 mm focus | Pulsed, single | 48 Vpp, 7 periods; TC6320 | – | About 75° to the flow | [2014-hf-multigate.md](papers/2014-hf-multigate.md) |

## Patterns

- **Frequency:** 9 of these 11 entries work at 1–4 MHz, counting burst frequency where the centre is not stated.
- **High voltage:** where a pulsed design states its drive, it is 40–48 Vpp. pic0rick's ±24 V
  (48 Vpp) is in that range. The two CW designs that state their supply need none (5 V and 9 V).
- **High-voltage source is poorly documented:** only one paper names its converter.
- **CW always uses two elements.**

## Papers without one

None so far.
