---
title: Switching Power Suppliers Noise Reduction in Ultrasound Doppler Fluid Measurements
authors: S. Ricci
doi: 10.3390/electronics8040421
source_pdf: 2019-ricci-smps-noise.pdf
analysed: 2026-12-16
---

# Switching supply noise in pulsed Doppler (Ricci, 2019)

**[ours]** marks our calculations and inferences; everything else is the paper's.

## At a glance

- **Pulsed-wave Doppler**, one transducer. The paper is about the power supply, not a new front end.
- Problem: a switching regulator works in the same band as the echoes (hundreds of kHz to some MHz).
  Its harmonics fold into the Doppler spectrum as a false, constant speed at every depth.
- Idea: do not only filter the noise; **make it repeat identically at every pulse**. It then looks
  like a static echo, and the clutter filter removes it.
- Main result: the false line disappears, with fixed-frequency and spread-spectrum switching.
- **Scope limit:** only the low-voltage step-down regulator (5.5, 3.3, 1.8 V) is treated. The
  high-voltage supply is never mentioned. Applying the rule to it is **[ours]**.

## Medium, depth, speed

| | Required | Limit at the settings used | Demonstrated |
|---|---|---|---|
| Medium | fluids in pipes or vessels | – | demineralised water with micrometre-size plastic particles |
| Sound speed | – | – | not stated; we use 1480 m/s **[ours]** |
| Depth | not stated | 106 mm at a 143 µs pulse interval **[ours]** | 25.4 mm pipe; about 8–32 mm plotted (Fig. 9) |
| Speed | not stated | ±0.79 m/s along the pipe, or 0–1.57 m/s if direction is known **[ours]** | 0.4 m/s pumped |

The transducer is at 30° to the pipe axis (§5.3).

## Requirements

| Requirement | Value | Reason |
|---|---|---|
| Receive band | 0.1–10 MHz | Typical for ultrasound in fluids (§4.1) |
| Receive gain | up to 55 dB | Weak echoes; also makes the input pick up supply noise |
| Switching range | 1.6–2.0 MHz, 1.8 MHz nominal | Inductors, capacitors and filters are sized for ±10 % |
| Modulation rate | 10–20 kHz | Chosen range for the spread spectrum (§4.2) |
| Pulse rate | 100 Hz–20 kHz | Range used by the application |
| Emissions | spread spectrum preferred | Fixed frequency is worst for EMI certification (§3.1) |

## Hardware

| Function | Part | Notes |
|---|---|---|
| Main input | external 12–24 V | EMI filter at the input |
| Step-down regulator | LT3507, three outputs | Can be synchronised from 250 kHz to 2.5 MHz |
| Analog supply | 5.5 V → EMI filter → linear regulator → 5.0 V | Feeds the low-noise amplifier, gain amplifier and ADC |
| Digital supplies | 3.3 V, 1.8 V, and 1.2 V by linear regulator (Fig. 1) | EMI filter on each output |
| Control | Cyclone III FPGA, 100 MHz clock | Makes pulse timing, acquisition **and** the regulator's sync signal |
| Sync generator | ramp generator + phase accumulator (modulo 100 M) | Only 97 look-up tables and 34 registers |
| Pulser, switch, amplifier and ADC parts | Not stated | See the author's earlier system papers |

**Design logic.** EMI filters and linear regulators are still there, but they were not enough.
One master clock then makes the remaining noise harmless.

## Transducer

| Property | Value |
|---|---|
| Model, element, size, focus, bandwidth, beam width | Not stated |
| Arrangement | One transducer, transmits and receives **[ours: implied]** |
| Centre frequency | Not stated; driven with 3.8 MHz bursts |
| High-voltage source | Not stated; absent from the paper and its power tree |
| Drive | Voltage and burst length not stated; power lowered on purpose to expose noise |
| Mounting | On a 25.4 mm pipe, 30° to its axis; coupling not stated |

## Acquisition and processing

Chain: sample → demodulate at 3.8 MHz → low-pass 300 kHz → 100 Hz high-pass across pulses
(clutter filter) → FFT across pulses → power spectrum for each depth.

**Where the noise lands.** A harmonic at `f` inside the demodulated band (3.5–4.1 MHz here) appears
at `f mod PRF` in the Doppler spectrum. A low-pass filter cannot remove it there.

| Rule | Formula | Source |
|---|---|---|
| Fixed switching frequency | `F_sw = K / T_PRI`, K integer | Eq. 18 |
| Spread spectrum, 1 | `F_mod = N / T_PRI`: whole modulation periods per pulse interval | Eq. 21a |
| Spread spectrum, 2 | `(N / F_mod) · (F_max + F_min) / 2 = K`: whole switching cycles per pulse interval | Eq. 21b |
| Implementation | round `F_min` and `F_max` to multiples of `2·F_mod` | Eq. 23 |

**[ours]** In plain words: the *average* switching frequency must be an exact multiple of the pulse
rate, and the modulation must restart identically at each pulse. Generally, *anything* periodic in
the pulse interval becomes a static echo: converters, processor loops, display refresh.

| Setting | Noise visible (Table 2) | Noise removed (Table 3) |
|---|---|---|
| Pulse interval | 142.86 µs (14,286 clocks) | 143 µs (14,300 clocks) |
| Fixed case | 2.0 MHz: 285.72 cycles per interval | 2.0 MHz: exactly 286 cycles |
| Modulated case | 1.6–2.0 MHz at 14.0003 kHz | 1.5944–2.014 MHz at 13.9860 kHz, K = 258 |

## Performance

| Measure | Result | Condition |
|---|---|---|
| Spread spectrum alone, RF | harmonics about 20 dB lower | Simulation, 3–4 MHz group |
| Spread spectrum alone, RF | only 2–3 dB above the noise floor | Measured, 55 dB gain, open input |
| Spread spectrum alone, **Doppler** | peak **not reduced** | Simulated; measured peak about 12–13 dB in both cases (read from Fig. 7) |
| Rule applied | no visible line | Measured, fixed and modulated (Fig. 8) |
| Flow test | line removed, parabolic profile kept | 25.4 mm pipe, modulated case (Fig. 9) |

Residual noise after correction is not quantified beyond "not visible".

## Checks **[ours]**

- 4.0 MHz mod PRF = 3079.9 Hz, as stated. At 3.8 MHz this mimics 0.60 m/s along the beam.
- Our own simulation of Eqs. 7 and 21 gives lines at about 3090 and 2080 Hz for the two bad cases,
  as in Figs. 3 and 4, and moves both to 0 Hz with Table 3. Meeting only Eq. 21a is not enough.
- The modulated line is at 2080 Hz in simulation but near 2900 Hz in the measurements
  (Figs. 7F, 9A). The paper does not comment. A small offset in the real average frequency could
  explain it, but we cannot confirm that.
- Frequency tolerance: a 4 MHz harmonic stays inside a 100 Hz clutter filter only if it is within
  100 Hz, or **25 ppm**. A free-running converter cannot do that; it must share the clock.
- The ramp formula `step = 2(F_max − F_min)/N_PRI` fits only N = 1. For N periods it needs a factor N.
- Table 1's "1/N_PRI" ranges should read 1/T_PRI. The Doppler formula in §2.2 lost its factor 2.
  Captions say 1.8 MHz for the fixed case; the tables say 2.0 MHz.
- A 0.4 m/s peak would give 1.78 kHz, but Fig. 9 peaks near 3.5–4 kHz. This fits 0.4 m/s as the
  *mean* of a parabolic profile (peak 0.8 m/s, 3.56 kHz).
- Cost of the method: flow below the clutter cut-off is lost: 19 mm/s along the beam here.

## For pic0rick **[ours]**

| Action | Why |
|---|---|
| List every converter on the stack, including the ±24 V source and the microcontroller's own supply | Any one of them can draw a false speed line. Their frequencies are not in our notes yet |
| Record with transmit off, input terminated, full gain; take the spectrum across pulses | Vertical line at all depths = supply or clock noise. Repeat with each converter off |
| Change the pulse rate slightly and watch the line | Noise moves as `f mod PRF`; flow scales smoothly |
| Choose converters with a sync input, or a high-voltage source that can be paused while receiving | Pausing is not from the paper; check output droop and restart noise |
| Make pulse interval, ADC clock and sync from one clock, with integer dividers | Extends L-07: coherence is needed for the supply too |
| Start with the fixed-frequency rule | One counter with an integer number of periods per pulse interval; spread spectrum only if EMI tests need it |

A low-ripple figure on a datasheet is not enough: here noise almost invisible in the RF spectrum
still gave a 12–13 dB Doppler line. Converters that skip pulses at light load break the rule even
when synchronised; force continuous switching.
