---
title: Open-Source FPGA Coprocessor for the Doppler Emulation of Moving Fluids
authors: S. Ricci
doi: 10.3390/mi12121549
source_pdf: 2021-ricci-emulator.pdf
analysed: 2026-12-16
---

# Electronic Doppler flow emulator (Ricci, 2021)

**[ours]** marks our calculations and inferences; everything else is the paper's.

## At a glance

- **A test instrument, not a Doppler front end.** It synthesises the echoes a moving fluid would
  return, for testing **pulsed-wave** Doppler systems.
- It replaces a flow rig, whose true velocity is never exactly known, with a signal whose velocity
  profile is set by the user.
- Novelty: the velocity can vary across the pipe. The FPGA source is published with the paper.
- Main result: a research scanner read about 0.36 m/s for an emulated 0.35 m/s peak (one test).

## Medium, depth, speed

No fluid is involved; these are emulated values.

| | Design range | Demonstrated (§4.2) |
|---|---|---|
| Medium | any, set by sound speed | Newtonian fluid with a parabolic profile; real path is about 1 cm of gel |
| Sound speed | 300–2000 m/s used as extremes | 1480 m/s in the velocity calculation |
| Depth | up to 1024 fast-time samples per scatterer | 5.5 mm vessel, at about 4.5–10 mm on screen |
| Speed | 10 mm/s–10 m/s used as extremes | 0.35 m/s peak, carotid-like pulse at 60 per minute |
| Pulse rate | 100 Hz–10 kHz used as extremes | 6 kHz |
| Scanner's speed limit **[ours]** | – | ±0.32 m/s at 7 MHz and 6 kHz, see Checks |

## Requirements

| Requirement | Value | Reason |
|---|---|---|
| Known ground truth | programmable profile | Rigs have mechanical and fluid uncertainty |
| Realistic statistics | about 10 scatterers per sample volume | Enough for a signal that behaves like real echoes (§2) |
| Real time | several M matrix samples/s | Continuous play-out; a PC managed 0.4 M/s |
| Velocity resolution | 1/1000 | Better than the 5–10 % accuracy typical of Doppler |

## Hardware

| Function | Part | Notes |
|---|---|---|
| Scatterer generator | FPGA block, 77 logic modules, 15,872 memory bits, 8 multipliers | One sample per clock at up to 150 MHz; 7-cycle latency |
| FPGA | Cyclone V SoC 5CSXFC6C6U23C7 | On a Critical Link MitySOM-5CSX module |
| Processor | dual ARM, 800 MHz, in the same chip | Draws random positions, programs the block and DMA |
| Memory | 256 MB for the FPGA, 1 GB for the ARM | Holds the echo matrix |
| Output | DAC and transducer driver on a custom board | Parts not stated; described in the author's companion paper |
| Trigger | electrical pulse-interval signal from the tested scanner | Echoes must be aligned with its pulses |

**Design logic.** Each scatterer is a small tapered sine patch added to a depth × pulse matrix. The
FPGA does the repetitive sine, window and add. The processor does the random placement. Tables
store half a window and a quarter sine to save memory. The memory bus limits it to 3–4 generators.

## Transducer

| Property | Emulator side | Tested scanner side |
|---|---|---|
| Model | Not stated | Esaote LA533 linear array, on the ULA-OP scanner |
| Arrangement | one piston, transmits only | 192 elements, receives only (its transmitter was disabled) |
| Bandwidth | 70 % | Not stated |
| Material, size, focus | Not stated | Not stated |
| Coupling | face to face, about 1 cm apart, ultrasound gel | same |

| Property | Value |
|---|---|
| Centre frequency | 7 MHz (emulator's piston); scanner set to 7 MHz |
| High-voltage source | Not stated; none mentioned. The piston is driven by the board's DAC and front end |

## Acquisition and processing

Signal model (Eqs. 1–4), for scatterer `n`, depth sample `k`, pulse `l`:

`S = A · W(k,l) · sin[2π·Ft·(k·Tc + l·v·T_PRI / c)]`, then sum all scatterers at random positions.

| Parameter | Sets | Formula |
|---|---|---|
| `K` | patch length in depth | `2·SV / (c·Tc·α)`, SV = sample volume length (Eq. 2) |
| `L` | patch length in pulses | `BW / (v·T_PRI·α)`, BW = beam width (Eq. 3) |
| `A` | echo strength | per scatterer |
| `α` | taper correction | 0.8 for a Blackman window, see Checks |

`L` is the transit time in pulses: a scatterer is only seen while it crosses the beam. This sets the
width of the Doppler spectrum. For a parabolic profile, scale `v` with distance from the centre.

The tested scanner processed the signal as usual: demodulation, filter, 128-point FFT.

## Performance

| Measure | Result | Condition |
|---|---|---|
| Peak generator rate | 150 M samples/s; 15 M matrix samples/s | 10 scatterers per volume |
| Achieved in the full system | 50/D = 5 M matrix samples/s | D = 10, companion paper |
| Arithmetic signal-to-noise ratio | 61.4 ± 0.8 dB | 40 matrices against 64-bit Matlab |
| End-to-end | 3400 Hz measured, 0.36 m/s | 0.35 m/s emulated |

No repeatability, velocity sweep, low-speed or clutter test is reported.

## Checks **[ours]**

- **Missing factor 2.** Eqs. 1 and 6 use `v/c`, but a round trip needs `2v/c`, as in the paper's own
  final calculation. Taken literally, the model gives half the intended Doppler shift. Anyone
  reusing it should check, or enter `2v`.
- 0.35 m/s at 7 MHz gives 3311 Hz; the measured 3400 Hz is 2.7 % high. Both exceed half of the 6 kHz
  pulse rate, so this works only with a one-directional (shifted) display.
- Fig. 5 peaks at about 0.3–0.37 on its normalised axis. If that axis is a fraction of the pulse rate,
  this is about 1.8–2.2 kHz, not 3400 Hz. We cannot reconcile them.
- `α = 0.8`: a Blackman window is above −6 dB over 41 % of its length, not 80 %. With 0.8, sample volume
  and beam come out about half the intended size.
- The `Cn` number format (10 integer, 14 fractional bits) holds neither extreme the paper quotes:
  5000 is above its 1024 maximum, 5·10⁻⁵ is below its 6.1·10⁻⁵ step. Normal settings fit (0.28 here).
- "30-fold faster than the PC" fits the 15 M/s peak (37×). At the achieved 5 M/s it is 12.5×.
- 61 dB exceeds a 10-bit ADC's ideal range, but limits tests with strong clutter. At 100 times
  (40 dB) weaker than the clutter, flow sits only about 21 dB above the emulator's noise.

## For pic0rick **[ours]**

**What it can validate**

| Test | How |
|---|---|
| Velocity accuracy and linearity | Sweep `v` from near zero to beyond the limit of L-02, and look for aliasing |
| Depth mapping and gate leakage | Step or parabolic profile at known depths |
| Estimator quality | Same data with added noise; compare methods |
| Clutter handling | Add a strong `v = 0` patch; the model allows it, the paper does not show it |
| Shot-to-shot coherence (L-07) | Emulate `v = 0`: any speed read is timing drift in either box |

**What it cannot validate:** transmit power, pulser, high voltage, receiver recovery after the pulse,
the real beam and angle, attenuation, or supply noise related to transmitting. The transmitter is
off. These still need a string phantom, moving target or flow rig (L-12).

**Cheaper route, in order**

1. **Software first.** Generate the matrix in Python with the factor 2 corrected, and feed it to our
   processing. For 100 echoes × 16,640 samples this is 1.7 M matrix samples: about 4 s at the
   paper's PC rate. It tests the algorithm with exact ground truth and no hardware.
2. **Electrical injection.** Play the matrix from a waveform generator through an attenuator into the
   receive input, triggered by pic0rick's pulse, with the pulser off. This adds amplifier, ADC and timing.
3. **Acoustic injection** through a second transducer, as in the paper, to add our own transducer.

In steps 2 and 3 the generator's trigger jitter counts as false motion. Lock it to our clock, or
measure `v = 0` first to find the floor. The FPGA source needs a processor, DMA and memory around
it, so it is not a ready instrument. We have not downloaded it, nor checked its licence.
