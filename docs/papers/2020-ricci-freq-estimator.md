---
title: FPGA-Based Doppler Frequency Estimator for Real-Time Velocimetry
authors: S. Ricci, V. Meacci
doi: 10.3390/electronics9030456
source_pdf: 2020-ricci-freq-estimator.pdf
analysed: 2026-12-16
---

# Peak-guided centroid Doppler estimator (Ricci and Meacci, 2020)

**[ours]** marks our calculations and inferences; everything else is the paper's.

## At a glance

- **Pulsed-wave Doppler**. The paper covers one step: turning a Doppler spectrum into one frequency.
- Idea: find the spectrum's peak, then compute the centre of mass only in a narrow window around it.
- Main results: precision of a full centroid (3.2 % variability against 6.8 % for the peak), usable
  from −15 dB signal-to-noise ratio, at 46 % of the arithmetic cost; 232,000 estimates/s in an FPGA.
- Accuracy was tested in simulation only. The hardware test checks arithmetic, not true velocity.

## Medium, depth, speed

| | Required | Simulation (§3.2) | Pipe experiment (§5.4) |
|---|---|---|---|
| Medium | industrial fluids, blood | Newtonian fluid, parabolic profile | demineralised, degassed water with 10 µm plastic spheres |
| Sound speed | – | not stated | not stated |
| Depth | large pipes, thousands of depths | 45 mm pipe | 40 mm pipe, about 8–42 mm plotted |
| Speed | not stated | 0.5 m/s peak | 0.5 m/s (Fig. 8 caption) |
| Pulse interval | – | 0.2 ms (5 kHz) | 500 µs (2 kHz), see Checks |
| Speed limit along the beam **[ours, 1480 m/s]** | – | ±0.53 m/s | ±0.21 m/s at 3.5 MHz |

## Requirements

| Requirement | Value | Reason |
|---|---|---|
| Rate | hundreds of thousands of estimates/s | Many depths in real time (§1) |
| Precision | better than the peak method | Speckle changes each spectrum at random, so the peak jumps |
| Cost | close to the peak method | Must fit in an FPGA alongside the rest |
| Flexibility | method and window selectable at run time | Width should follow the spectrum's shape |

## Hardware

| Function | Part | Notes |
|---|---|---|
| Processing | Cyclone III FPGA, 100 MHz clock | Part of an existing industrial Doppler board |
| Control | Nios II soft processor | Sets registers; switches method without reconfiguring |
| FFT | 128 points, vendor block | 24 + 24 bit input; shared 6-bit exponent |
| Power | I² + Q² at 48 bit, cut to 32 bit | Stored in dual-port memory |
| Estimator | peak detector, numerator and denominator accumulators, divider | One spectrum bin per clock |
| Output | 32-bit floating point | Spectrum and frequency sent to the host |
| Transmit, protection, receive, ADC, supplies | Not stated | Described in the authors' 2017 system paper |

| Block | Logic elements | DSP blocks | Clock cycles for 128 bins | Max clock |
|---|---|---|---|---|
| FFT | 10,308 | 24 | 294 | 105 MHz |
| I² + Q² | 400 | 14 | 135 | 110 MHz |
| Peak detector | 70 | 0 | 130 | 150 MHz |
| Numerator / denominator | 600 each | 0 | 29 (window) or 131 (full) | 120 MHz |
| Divider | 230 | 0 | 16 | 110 MHz |

**Design logic.** The FFT dominates area and time, so the estimator only needs to be faster than it.
The narrow window achieves that; the full centroid does not and becomes the bottleneck.

## Transducer

| Property | Value |
|---|---|
| Model, element, size, impedance, bandwidth | Not stated |
| Arrangement | One piston; transmits and receives **[ours: implied]**; focused in the experiment |
| Centre frequency | Not stated. Bursts at 3.5 MHz in the text, 6 MHz in the Fig. 8 caption |
| High-voltage source | Not stated |
| Drive | Simulation: 5 cycles at 3.5 MHz. Experiment: "short bursts", voltage not stated |
| Mounting, angle, coupling | Not stated. Simulation angle is about 60° **[ours]** |

## Acquisition and processing

1. Demodulate to complex samples; low-pass to suit the transducer's bandwidth.
2. For each depth take `L = 128` successive pulses, with 50 % overlap between packets.
3. Remove at least the mean, window, FFT, and take the power (PSD).
4. Optional cheap clutter filter: ignore the bins nearest zero (Eq. 8). Weaker than a true filter.
5. Find the peak bin `n_p` (Eq. 6).
6. Centroid in the window (Eq. 9):
   `n_d = Σ l·PSD(l) / Σ PSD(l)`, for `l` from `n_p − B` to `n_p + B`.
7. Frequency = `n_d / (L · T_PRI)` **[ours: conversion]**; velocity from the Doppler equation (Eq. 1).

**Choosing B.** The window should just cover the visible spectrum. Performance stops improving at
B = 12 of 128 bins; 10–20 should suit most cases, and the exact value is not critical (§3.2, §6).
Autocorrelation (L-11) is the alternative when no spectrum is needed; the paper does not compare it.

## Performance

Simulated error / variability (Table 1):

| Signal-to-noise | Peak | Full centroid | Proposed, B = 12 |
|---|---|---|---|
| −20 dB | −8.74 / 51.1 % | −68.3 / 63.3 % | −8.8 / 50.7 % |
| −15 dB | −0.38 / 7.3 % | −29.67 / 31.9 % | −0.11 / 4.4 % |
| −10 dB | −0.21 / 6.9 % | −2.38 / 6.7 % | −0.15 / 3.2 % |
| 0 dB | −0.13 / 6.8 % | −0.04 / 3.2 % | −0.06 / 3.2 % |
| 20 dB | −0.13 / 6.7 % | −0.04 / 3.2 % | −0.04 / 3.2 % |

| Measure | Peak | Full centroid | Proposed |
|---|---|---|---|
| Weighted operations (Table 2) | 127 | 524 | 239 |
| Clock cycles per estimate | 429 | 531 | 429 |
| Estimates per second | 232 k | 189 k | 232 k |

Arithmetic noise against 64-bit Matlab: more than 130 dB below the signal for spectra, 150 dB for
the estimator.

## Checks **[ours]**

- Table 2 totals, cycle counts and throughput recompute (233 k and 188 k at 100 MHz).
- From 0 dB upwards the method equals the full centroid; it is better only in poor signal. Its
  advantages are robustness at −15 to −10 dB and cost.
- The signal-to-noise figures apply to the raw echo, before the filters and the 128-point FFT.
  The FFT alone gives about 21 dB.
- The pipe settings do not fit together. Fig. 8 peaks at about 0.24 of the pulse rate. With 500 µs and
  3.5 MHz that is 0.10 m/s along the beam, so 0.5 m/s needs a 78° angle (83° at 6 MHz). The
  simulation's 0.2 ms fits 0.24 at the same angle of about 60°. The real settings are unclear.
- Eq. 11 subtracts the true frequency from the standard deviation; probably a typing error.
- Not covered: a window that crosses ±0.5 must wrap around, and clutter left near zero can be taken
  for the peak. No measured velocity is compared with a reference.

## For pic0rick **[ours]**

- **The algorithm transfers; the FPGA does not need to.** With 128 gates, 727 Hz, 128-pulse packets
  and 50 % overlap we need 128 × 727 / 64 = **1454 estimates/s**, 160 times fewer than here. At
  150 MHz that leaves about 103,000 cycles per estimate on one RP2350 core, before other work.
- Memory: 128 gates × 128 pulses × 2 × 16 bit = 66 kB, so it fits both microcontrollers. This
  builds on route B of the IUP note: reduce each echo to range gates first. That step stays the tight one.
- Use 24- to 32-bit integers, or floating point if the chip has it. 130 dB is far beyond a 10-bit ADC.
- Suggested order: autocorrelation first, as it needs no FFT. Add this estimator where the signal is
  weak or the full spectrum is useful. Compare both on the same raw recordings.
- Keep the peak's height above the background as a quality flag: below about −15 dB raw
  signal-to-noise every method fails, and it fails silently.
