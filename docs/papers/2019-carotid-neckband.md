---
title: "Design and Implementation of a New Wireless Carotid Neckband Doppler System with Wearable Ultrasound Sensors: Preliminary Results"
authors: I. Song, J. Yoon, J. Kang, M. Kim, W. S. Jang, N.-Y. Shin, Y. Yoo
doi: 10.3390/app9112202
source_pdf: 2019-carotid-neckband.pdf
analysed: 2026-12-16
---

# Wireless carotid neckband (Song et al., 2019)

**[ours]** marks our calculations and inferences; everything else is the paper's.

## At a glance

- **Pulsed-wave Doppler**, despite being a "continuous monitoring" device. It sends 20-cycle bursts
  at a 4 kHz pulse rate and selects one depth window (sample volume).
- Two transducers, one per carotid. The FPGA processes **one at a time**, through a multiplexer.
- Novelty: the FPGA reduces each echo to one complex number, so cheap Bluetooth can carry the
  result to a phone, which computes the spectrum.
- Main result: peak speed on a string phantom within 0.5 cm/s of a commercial scanner.

## Medium, depth, speed

| | Intended | Limit at the settings used **[ours]** | Shown: string phantom | Shown: one volunteer |
|---|---|---|---|---|
| Medium | neck tissue and blood | – | CIRS 043 string in fluid | neck |
| Scatterers | blood | – | moving filament | blood |
| Depth | 10–30 mm scan (example, §3.4) | 19 cm at 4 kHz | not stated | not stated |
| Speed at 4 kHz | 150 cm/s stated (§3.2) | ±61.6 cm/s **along the beam** | 131 cm/s peak | 137–138 cm/s peak |
| Speed at 6 kHz | 225 cm/s stated (§3.2) | ±92.4 cm/s along the beam | about 130 cm/s peak (Fig. 7) | – |

Sound speed is not stated; we use 1540 m/s. The beam-to-flow angle is also not stated, so the
stated speed limits cannot be confirmed (see Checks).

## Requirements

The paper gives goals, not a numbered specification.

| Requirement | Value | Reason |
|---|---|---|
| Wearable, hands-free | neckband, battery, wireless | Cart-based scanners cannot monitor continuously |
| Both carotids | two transducers | Clinical comparison |
| Outputs | spectrum, peak systolic speed, resistive index | Markers of narrowing and vessel resistance |
| Speed range | 150 cm/s, or 225 cm/s | Set by pulse rate |

## Hardware

Two boards (70 × 50 mm processing, 80 × 50 mm power) joined by a 26-pin flat cable. The
transducers connect by coaxial cable, so only the link to the phone is wireless.

| Function | Part | Notes |
|---|---|---|
| Pulser | Multi-channel chip with built-in transmit/receive switch; part not stated | Bipolar; 40 Vpp at the transducer |
| High voltage | "HV power" block of an in-house power board | Converter and rails not stated |
| Receive | Multi-channel analog front-end chip: amplifier, time-gain control, programmable gain, ADC; part not stated | Gains not stated |
| ADC | 14 bit, 40 MHz, LVDS output, inside the front end | 16 samples per period **[ours]** |
| FPGA | Spartan-6 LX150 | Pulse timing and all processing down to baseband |
| Wireless | HC-06, Bluetooth 2.0 | Carries complex baseband only |
| Display and spectrum | Galaxy S7, Java with OpenGL ES 3.0 | FFT, threshold, log compression, measurements |
| Power | two 3.7 V, 750 mAh cells in series | About 1.5 h |

**Design logic [ours].** One FPGA makes the transmit burst and the demodulation reference, the simplest
way to keep shots phase-coherent (L-07). The heavy reduction happens there too:

| Stage | Rate **[ours]** |
|---|---|
| ADC, one channel | 40 M × 14 bit = 560 Mb/s |
| One complex sample per pulse at 4 kHz, 2 × 16 bit assumed | 128 kb/s |
| Reduction | about 4400 × |

## Transducer

| Property | Value |
|---|---|
| Model | Not stated; two identical single-element parts |
| Arrangement | One per side of the neck; each transmits and receives |
| Centre frequency | 2.5 MHz; bandwidth not stated |
| High-voltage source | In-house power module ("HV power" block) fed by a 7.4 V battery; converter and rails not stated. Unnamed pulser chip, 40 Vpp bipolar |
| Drive | 20-cycle bursts (8 µs) |
| Mounting | On a neckband; position adjusted by hand to find the artery |
| Coupling | Acoustic gel |
| Angle to the flow | Not stated |
| Diameter, focus, material, matching, beam width | Not stated |

## Acquisition and processing

| Setting | Value |
|---|---|
| Burst | 20 cycles at 2.5 MHz, 6.2 mm long in range **[ours]** |
| Pulse rate | 4 kHz; 6 kHz also shown |
| Sample volume | User-set depth and size; 5 mm used as an example |
| Spectrum | FFT, for example 128 points: 32 ms, 31 Hz bins **[ours]** |

On the FPGA, in this order (§2.1, Fig. 2):
1. High-pass filter, 128 taps, on the raw samples: removes DC.
2. Digital oscillator, mixer and low-pass filter: gives I and Q (so direction is kept).
3. Sum I and Q over the depth window with a Hanning weight: **one complex value per pulse**.
4. Wall filter, 128 taps, across pulses: removes slow vessel and tissue motion.

On the phone: complex FFT, magnitude, threshold, log compression, then peak speed and resistive
index, `RI = (PSV − EDV) / PSV` (Eq. 1).

Proposed, not built: choose the depth window automatically by testing seven 5 mm windows, 50 %
overlapped, from 10 to 30 mm, and keeping the most pulsatile (§3.4).

## Performance

| Measure | Neckband | Accuvix V10 scanner | Condition |
|---|---|---|---|
| Peak systolic speed | 131 ± 2.06 cm/s | 131.49 ± 3.97 cm/s | String phantom, n = 10 |
| Resistive index | 0.74 ± 0.02 | 0.75 ± 0.02 | same |
| Peak speed, left / right | 137.09 ± 4.82 / 138.21 ± 6.73 cm/s | – | One volunteer, n = 10 |
| Resistive index, left / right | 0.83 ± 0.01 / 0.81 ± 0.02 | – | same |

The spectrum is noisier and coarser than the scanner's. The authors blame electrical noise and
untuned settings (§3.4).

## Checks **[ours]**

- **The stated speed limits depend on an angle that is not given.** L-02 gives ±61.6 cm/s along the
  beam at 4 kHz. A symmetric ±150 cm/s needs 66°. The plots run from −50 to +150 cm/s; if that span
  is the full range with a shifted zero, the angle is 52°. The ratio 225/150 = 6/4 is right.
- The example window (5 mm) is shorter than the burst (6.2 mm), so the burst sets the depth
  resolution (L-05). Seven windows recomputes.
- Battery: 5.55 Wh over 1.5 h is about 3.7 W, high for a wearable. The wide FPGA and 40 MHz front
  end are likely causes, but no power breakdown is given.
- The abstract and text give 131.89 cm/s and p = 0.66; Table 1 gives 131 and 0.64.
- "No significant difference" from a scanner does not prove accuracy (L-12). The string's true
  speed was not reported, and n = 10 is repeats on one phantom.
- Simultaneous left and right measurement is not shown; the block diagram selects one side.
- Not stated: filter cutoffs, gains, Bluetooth data rate and format, acoustic output, cost, weight.

## For pic0rick **[ours]**

| | Neckband | pic0rick | Consequence |
|---|---|---|---|
| Drive | 40 Vpp bipolar | ±24 V (48 Vpp) | Sufficient |
| Burst | 20 cycles | one cycle per shot | Firmware change. 4–8 cycles would sharpen depth but cost signal |
| ADC | 14 bit, 40 MHz | 10 bit, 20 MHz minimum | 8 samples per period at 20 MHz is enough. Dynamic range must be tested (L-08) |
| Pulse rate | 4 kHz | 100 Hz maximum for raw frames | Needs on-board batching |
| Processing | large FPGA | RP2040 or RP2350 | Feasible because the window is small, see below |

**This target is much lighter than the IUP's.** Capturing only 10–30 mm takes about 520 samples per
pulse at 20 MHz:

- 128 pulses of raw data are 133 kB. That fits the RP2350's 520 kB and, less comfortably, the
  RP2040's 264 kB. No PSRAM needed.
- At 4 kHz this is 2.1 M samples/s, or 72 cycles per sample per core at 150 MHz. Demodulating to one
  or a few windows looks realistic, though untested.
- The result is 16 kB/s per window, trivial for USB.

A superficial carotid at 2–2.5 MHz and 4 kHz is therefore a good first pulsed-Doppler target. Start
with one transducer, a known angle and a string phantom whose speed is measured.
