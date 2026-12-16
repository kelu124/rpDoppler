---
title: Design of A Pulsed-Wave Doppler Ultrasound Blood Flow Detector Based on A Programmable System-On-Chip (PSoC)
authors: D. F. Garcia Nocetti, P. J. Acevedo Contla, M. Fuentes Cruz, A. J. Duran Ortega
doi: 10.1145/3638569.3638579
source_pdf: 2023-psoc-pw.pdf
analysed: 2026-12-16
---

# Pulsed Doppler on a PSoC (Garcia Nocetti et al., 2023)

Conference paper. **[ours]** marks our calculations and inferences; the rest is the paper's.

## At a glance

- **Pulsed wave, one gate**, one element, with flow direction. 8 MHz, 5 V supply, no high voltage.
- A microcontroller-class chip generates every timing signal and digitises only **audio-band**
  Doppler. Demodulation and depth gating are analog, outside the chip.
- Main result: a Doppler spectrogram from an arm artery. No speed or depth is verified.

## Medium, depth, speed

| | Intended | Shown |
|---|---|---|
| Medium | Blood in vessels; coronary bypass surgery checks | Humeral artery, left arm |
| Sound speed | 1540–1600 m/s | 1540 m/s assumed below **[ours]** |
| Depth | Set by gate delay, no figure | Not stated |
| Speed | 20–750 mm/s blood flow | No calibrated speed given |
| Pulse rate | Programmable | 125 kHz |

Limits at the shown settings **[ours]**:
- 125 kHz leaves 8 µs per shot, so the unambiguous depth is only **6.2 mm**.
- The pulse rate would allow 6 m/s along the beam. The 10 kHz audio bandwidth limits it first, to
  about 0.96 m/s.

## Requirements

| Requirement | Value | Reason |
|---|---|---|
| Frequency | 8 MHz, reprogrammable | Superficial vessels use 8–12 MHz, deep ones 2–5 MHz (§1) |
| Gate delay and width | Programmable | Select vessel depth and sample volume (§5) |
| Direction | Required | Quadrature demodulation |
| Doppler bandwidth | 10 kHz | Expected blood signal at 8 MHz (§3.2.2) |
| Synchronism | All signals from one clock | §3.2.1 |

## Hardware

| Function | Part | Notes |
|---|---|---|
| Controller | PSoC-5LP, CY8CKIT-059 kit | Programmable logic, amplifiers and filters on chip |
| Transmit driver | One transistor with tuned collector | 10 Vpp from 5 V: the resonant load doubles the swing **[ours]** |
| Receive amplifier | One transistor, transformer input, tuned load | A second transistor shorts the input while the gate is closed |
| Mixers | Two single-transistor mixers | Fed by gated cosine and sine |
| Mixer filter | One RC per channel | Removes carrier and the 125 kHz pulse rate |
| Audio gain, low-pass | PSoC internal blocks | Two channels |
| ADC | PSoC internal, 12 bit, 2 channels | 22 kHz record shown |
| Output | USB to PC | Spectrogram on the PC |
| Supply | 5 V, 1 A | No high-voltage rail |
| Board | 2.2 × 3.5 inch | |

Transistor types and component values are not given, so this is not directly buildable.

**The timing chain is the part to copy** (Fig. 7): main clock → 2·f0 → divide into sine and cosine
→ pulse-rate counter → AND gates. The gated cosine makes the transmit burst; gated sine and cosine
drive the mixers only while the receive gate is open. Everything is phase-locked by construction
(L-07), and the gate doubles as noise reduction.

## Transducer

| Property | Value |
|---|---|
| Model | Koven VRP-08, one element, transmits and receives |
| Centre frequency | 8 MHz; bandwidth not stated |
| High-voltage source | None. 10 Vpp at the transducer from a 5 V supply, via the tuned driver |
| Burst | 2–6 µs, which is 1.5–4.6 mm of depth **[ours]** |
| Element material, size, focus | Not stated |
| Angle to the flow, coupling | Not stated |

The paper notes typical drives of 2–5 Vpp for CW and 20–100 Vpp for pulsed (§5); this design uses
less than the usual pulsed range.

## Acquisition and processing

On board: analog quadrature mixing within the gate → RC filter → gain → low-pass → 12-bit ADC → USB.
On the PC: 512-sample FFT spectrogram, −40 dB threshold, 15 dB displayed range. No wall filter is
described.

## Performance

Oscilloscope traces show correct timing and echoes inside the gate (Figs. 12–14). I and Q are in
quadrature (Fig. 15). Three heartbeats are visible in the spectrogram (Fig. 16). There is no
phantom test, accuracy, noise or power figure.

## Checks **[ours]**

- Paper: Doppler spans 200 Hz to 20 kHz for 20–750 mm/s at 2–20 MHz. The top end checks (19.5 kHz);
  the bottom is 52 Hz, not 200. At 8 MHz, 750 mm/s gives 7.8 kHz, inside the 10 kHz band.
- Bursts of 2–6 µs inside an 8 µs period leave little listening time. Strong echoes from beyond
  6.2 mm fold into the next shot. The paper does not discuss this.
- "Operates at 8 MHz" refers to the ultrasound, not the processor clock.

## For pic0rick **[ours]**

- **A third route** beside PSRAM and on-chip reduction: mix and gate in analog, then digitise two
  audio channels. No fast ADC, no large memory. The cost is one depth at a time and extra parts.
- The Fig. 7 timing logic maps naturally onto PIO state machines from one clock.
- pic0rick's 20 MHz-minimum ADC is not needed in this route; a slow two-channel ADC is.
- It does **not** show a microcontroller reducing digitised echoes to many gates (L-16 stays open).
