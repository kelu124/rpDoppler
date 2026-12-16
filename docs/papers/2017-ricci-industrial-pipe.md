---
title: FPGA-Based System for In-Line Measurement of Velocity Profiles of Fluids in Industrial Pipe Flow
authors: S. Ricci, V. Meacci, B. Birkhofer, J. Wiklund
doi: 10.1109/TIE.2016.2645503
source_pdf: 2017-ricci-industrial-pipe.pdf
analysed: 2026-12-16
---

# Industrial pipe-flow profiler (Ricci et al., 2017)

Read from the accepted manuscript. **[ours]** marks our calculations and inferences; the rest is the
paper's.

## At a glance

- **Pulsed wave, multigate**, two multiplexed channels. The full velocity profile is computed on the
  board, in an FPGA, in real time.
- Purpose: viscosity of opaque, non-Newtonian fluids in a pipe, from velocity profile plus pressure drop.
- Main results: 512-point profiles at 45 Hz, 5 W maximum, 10 × 12 cm, and viscosity within ±5 % of a
  laboratory instrument. Part of the Flow-Viz commercial instrument.

## Medium, depth, speed

| | Design range | Simulated test | Real test |
|---|---|---|---|
| Medium | Industrial suspensions, opaque | Field II scatterers | Sludge, 26 % particles by weight |
| Sound speed | – | 1540 m/s | Not stated |
| Attenuation | High | 8 dB/cm | about 5 dB/cm |
| Depth | Full pipe diameter | 50 mm pipe | 48 mm steel pipe |
| Speed | Not stated | 0.5 m/s peak | about 3.6 m/s plateau, read from Fig. 10 |
| Pulse rate | – | 6 kHz | 12.5 kHz (80 µs interval) |

The plateau is consistent with 360 L/min, which is 3.3 m/s on average **[ours]**.

## Requirements

| Requirement | Reason |
|---|---|
| Profile computed on the board | Existing instruments only acquire and need a host PC (§I) |
| Very low receive noise | Echoes are tens of µV to 100 µV; noise sets usable depth and fluids (§III.B, §VI) |
| No contact with the fluid | Hygiene and cleaning in food and pharmaceutical plants (§VI) |
| Programmable frequency and filters | Fluids differ widely |

## Hardware

Two stacked boards: analog front end and digital processing.

| Function | Part | Notes |
|---|---|---|
| Waveform | AD9102 DAC | Any frequency, cycle count and envelope |
| Transmit amplifier | Two LT1210 in an H-bridge | 30 Vpp, linear, enabled only during bursts |
| Step-up | Transformer | Up to 80 Vpp, also matches impedance |
| Receive input | Transformer | Matches impedance to the amplifier |
| Transmit/receive protection | Not described | |
| Receive amplifier | AD8331 | Same as pic0rick **[ours]**; 7–55 dB |
| Gain control | AD9707 DAC | |
| Channel switch | ADG1636 | |
| ADC | AD9265, 16 bit, 100 MHz | 12.7 effective bits stated |
| FPGA | Cyclone III EP3C25 | 71 % logic, 33 % multipliers, 16 % memory |
| Memory | 64 MB SDRAM, 200 MB/s | Holds complex samples |
| Host link | 1 Mb/s serial, 10 MB/s parallel | Results only |
| Supply | 12–30 V | Converters synchronised to the pulses |

**Design logic.** Noise drives the analog board: shielding, 8-layer PCB, local linear regulators, and
everything unneeded switched off while receiving. Two interchangeable front-end boards cover
0.2–3 and 1.5–7 MHz.

## Transducer

| Property | Value |
|---|---|
| Type | Single-element, non-invasive, clamped outside the steel pipe; model in the paper's ref. 22 |
| Centre frequency | Not stated; driven at 2.5 MHz in the real test. System range 0.2–7 MHz |
| High-voltage source | No high-voltage rail: 30 Vpp linear H-bridge into a step-up transformer, 10–80 Vpp at the transducer |
| Arrangement | One transducer, or a separate transmit and receive pair |
| Element size, bandwidth, focus | Not stated |
| Angle to the flow | Not stated for the real test; 60° in simulation |
| Coupling | Special technique through steel, in ref. 22 |

## Acquisition and processing

1. Multiply by synthesised sine and cosine (16 bit).
2. Four-stage CIC filter and decimation, each stage programmable, 38-bit accumulators.
3. Store in SDRAM, one column per shot; read back one row per depth.
4. Hann window, then 128- or 256-point FFT, power.
5. Average spectra (optional), remove values below a threshold.
6. Power-weighted mean frequency gives the speed at each depth.

Time per depth: 9 µs FFT, 4 µs estimate, 42 µs overall.

## Performance

| Measure | Result | Condition |
|---|---|---|
| Profile rate | 45 Hz at 512 depths; over 20 Hz at 1024 | |
| Arithmetic error | below −100 dB | Against double precision, simulated data |
| Lowest usable signal-to-noise | −5 dB, or −8 dB with 8 averages | ±1 %, simulated |
| Input noise | 1.5 nV/√Hz; 3 mV rms at the ADC at 55 dB gain | 50 Ω load |
| Yield stress | 8.0 against 8.1 Pa | One fluid, laboratory reference |
| Viscosity curve | within ±5 % | Same test |
| Supply noise | lines 12 dB above the floor, removed by synchronising | 100 µs interval |

Velocity itself was not compared with a reference in the real test.

## Checks **[ours]**

- 42 µs per depth gives 46 Hz at 512 depths and 23 Hz at 1024, as stated.
- The 47 dB signal-to-noise ratio at full gain recomputes from 2 Vpp and 3 mV.
- The abstract says 600 L/min; the test section and Fig. 10 say 360. Fig. 10's speeds fit 360.
- 8192 samples at 100 MHz take 81.9 µs, longer than the stated 80 µs interval. One figure is rounded
  or wrong.
- At 2.5 MHz and 12.5 kHz the normal limit is ±1.9 m/s along the beam. Fig. 10's axis runs only
  from 0 to about 4.7 m/s, so the system appears to use the whole range for one direction, which
  doubles the limit. The paper does not say so.
- Noise "2 dB above thermal" does not recompute simply: 50 Ω alone gives about 1.6 mV at the ADC,
  and 3 mV is 5 dB above it. Transformer gain, not stated, may explain part.
- Fig. 10 does not reach zero speed at one wall; the paper blames wall echoes 30–40 dB above the
  fluid's.

## For pic0rick **[ours]**

- **The closest published match to our aim**, and it shares the AD8331.
- **A transformer is an alternative to high-voltage converters**: no HV rail and one less switching
  noise source. It needs a linear driver instead of the MD1213 + TC6320 pulser.
- The CIC filter is additions only and suits hardware. On a microcontroller the merged table of L-16
  is likely cheaper.
- Memory is modest once reduced: 512 depths × 128 shots at 2 × 16 bit is 262 kB, which would fit the
  RP2350's 520 kB. The raw data would not.
- Wall echoes 30–40 dB above the fluid, in steel, leave 10 bits little margin (L-08). Plastic pipe
  would be a kinder first test.
