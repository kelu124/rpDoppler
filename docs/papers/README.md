# Papers

One note per paper, written with the `paper-analysis` skill. PDFs stay in `articles/`, untracked.
Papers still to obtain are in [LITERATURE.md](../LITERATURE.md).

"Shown" is what was actually measured, not what the authors designed for.

## Pulsed wave

| Paper | Medium | Depth | Speed | Device |
|---|---|---|---|---|
| [Schierling 2026, IUP](2026-schierling-iup.md) | Water shown; liquid sodium intended | 0.61 m window shown; 1.00 m required | 0.03–0.07 m/s validated; 2.36 m/s required | FPGA + MCU raw recorder, 2 MHz |
| [TinyProbe live modes 2026](2026-tinyprobe-live.md) | Flow phantom | 12 mm | 0.7 m/s set peak | 32-channel wearable, raw data over Wi-Fi, 2.25 MHz |
| [Ricci 2020, frequency estimator](2020-ricci-freq-estimator.md) | Water with 10 µm spheres | 40 mm pipe | 0.5 m/s | Velocity estimate inside an FPGA, 3.5 MHz |
| [Ricci 2019, supply noise](2019-ricci-smps-noise.md) | Water with plastic particles | 25.4 mm pipe | 0.4 m/s | Switching regulator synchronised to the pulses, 3.8 MHz |
| [Carotid neckband 2019](2019-carotid-neckband.md) | String phantom; one volunteer's neck | Not stated (10–30 mm given as example) | 1.3–1.4 m/s peak | FPGA + phone, 2.5 MHz, 40 Vpp |
| [Transcranial Doppler 2016](2016-tcd-system.md) | Flow phantom; brain arteries intended | about 66 mm | 0.67 m/s average, 1.13 m/s peak | 100 gates in an FPGA, 2 MHz |
| [HF multigate 2014](2014-hf-multigate.md) | Blood-mimicking fluid | 3.2–7.7 mm | about 0.29 m/s peak | 12 gates, 35 MHz |

## Continuous wave

Continuous wave gives no depth: "depth" is only where the target was.

| Paper | Medium | Depth | Speed | Device |
|---|---|---|---|---|
| [Water velocity sensor 2022](2022-water-velocity-cw.md) | Creek water | 0.3–2.8 m deep creek | 0–1.2 m/s, best above 0.4 | ATmega328P, one mixer, 1 MHz, under $50 |
| [Kenny 2021, carotid patch](2021-kenny-flopatch-cw.md) | String and flow phantoms; neck | 15 mm channel | 0.3–1.1 m/s | Wearable with quadrature demodulation, 4 MHz |
| [Jaffe 1991, DIY stethoscope](1991-jaffe-diy.md) | Heart, neck and arm | Not stated | Not stated | Four transistors and headphones, 2.25 MHz, 9 V |

## Test equipment

| Paper | Use |
|---|---|
| [Ricci 2021, flow emulator](2021-ricci-emulator.md) | Feeds a pulsed Doppler receiver with a synthetic flow of known speed |
