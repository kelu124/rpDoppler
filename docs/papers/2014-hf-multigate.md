---
title: A Digital Multigate Doppler Method for High Frequency Ultrasound
authors: W. Qiu, Z. Ye, Y. Yu, Y. Chen, L. Chi, P. Mu, G. Li, C. Wang, Y. Xiao, J. Dai, L. Sun, H. Zheng
doi: 10.3390/s140813348
source_pdf: 2014-hf-multigate.pdf
analysed: 2026-12-16
---

# Digital multigate Doppler at 35 MHz (Qiu et al., 2014)

**[ours]** marks our calculations and inferences; everything else is the paper's.
Where we needed a sound speed we took 1540 m/s, which reproduces the paper's velocity axes.

## At a glance

- **Pulsed-wave Doppler**, one focused single-element transducer, one channel. Not continuous wave.
- The echo is digitised directly and all demodulation is digital (Hilbert transform), so Doppler and
  ordinary imaging share one receive path. No analog mixer or sample-and-hold.
- Main result: a parabolic flow profile across a 4.5 mm channel at 12 depths, on a single board.
- Thin on numbers: no noise, accuracy, resource use or data-rate figures.

## Medium, depth, speed

| | Intended use | Limit at the settings used **[ours]** | Shown: moving reflector | Shown: flow phantom |
|---|---|---|---|---|
| Medium | Blood in small vessels; small animals | – | Tissue-mimicking block in water | Blood-mimicking fluid in a 4.5 mm channel |
| Sound speed | Not stated | 1540 m/s assumed | Not stated | Not stated |
| Scatterers | Blood cells **[ours]** | – | Not stated | Not stated; recipe by reference |
| Depth | Not stated | 77 mm at 10 kHz | Not stated | 3.2–7.7 mm |
| Speed | "Slow" flow, not quantified | 0.11 m/s along the beam, 0.425 m/s at 75° (10 kHz) | 20 mm/s | About 0.29 m/s peak, read from Fig. 8 **[ours]** |

At 35 MHz pulse rate is set by speed, not depth: the last gate returns after 10 µs of a 100 µs interval
**[ours]**. This is the opposite of the IUP's case (L-01).

## Requirements

Stated as aims, without figures.

| Requirement | Value | Reason |
|---|---|---|
| Centre frequency | above 20 MHz | Detail of tens of microns, small vessels, slow flow (§1) |
| Digital demodulation | Not quantified | Analog mixers add noise and tie the design to one frequency range (§1) |
| Shared path with imaging | One ADC path | Compact, flexible, cheaper (§2.1) |
| Several gates at once | 12 shown | Flow profile and gradient (§2.2) |
| Sample rate | up to 250 MS/s | "Sufficiently large" for high frequency (§2.3) |

## Hardware

One 12-layer board, about 168 × 106 mm.

| Function | Part | Notes |
|---|---|---|
| Pulse driver | 2 × EL7158 | Level shift and current to switch fast |
| Output stage | TC6320 MOSFET pair | Bipolar; chosen for above 140 Vpp and 2 A |
| Transmit/receive switch | In Fig. 4, part not stated | |
| First amplifier | SMA231 | Low-noise gain block **[ours: description]** |
| Second amplifier | THS4509 | Differential, drives the ADC **[ours: role]** |
| Filter | Dedicated anti-aliasing filter | Order and cut-off not stated |
| ADC | AD9230, 12 bit, up to 250 MS/s | 7 samples per period at 35 MHz if run at full rate **[ours]** |
| FPGA | Cyclone V 5CGXFC7D7F31C8N | 149.5 K logic elements, 156 DSP blocks; timing, pulse shape and processing |
| Memory | MT41J128M16HA, 2 Gbit DDR3 | Temporary buffer |
| Link | USB 3.0 | Image data or raw echoes to the PC |

**Design logic.** Put one fast ADC behind a simple analog chain and make everything else programmable.
Changing transducer then means changing pulse timing and filter coefficients, not hardware.
No time-gain control is mentioned.

## Transducer

| Property | Value |
|---|---|
| Model | Laboratory-made type, after a published design (ref. 33) **[ours: no maker named]** |
| Arrangement | One element, transmits and receives |
| Element material | Lithium niobate (LiNbO3) |
| Centre frequency | 35 MHz, 55 % bandwidth (about 25–45 MHz **[ours]**) |
| Focus | 7.3 mm |
| Element size, matching, backing, impedance, beam width | Not stated |
| High-voltage source | Not stated. Output stage TC6320 driven by EL7158; supply and rails not described |
| Drive | 48 Vpp, seven cycles, described as sinusoidal; frequency and cycle count set by the FPGA |
| Mounting and coupling | Held above the phantom in a water bath |
| Angle to the flow | About 75° |

## Acquisition and processing

| Setting | Moving reflector | Flow phantom |
|---|---|---|
| Burst | 7 cycles, 48 Vpp | same |
| Pulse rate | 3 kHz | 10 kHz |
| Gates | One spectrum shown | 12, about 0.41 mm apart **[ours]** |
| Display dynamic range | 50 dB | 50 dB |
| Sample rate used, samples per echo, FFT length | Not stated | Not stated |

Chain (Figs. 2, 3):
1. Band-pass filter the echo.
2. Hilbert transform and low-pass filters give the complex signal.
3. **Pick one complex sample per gate.** There is no decimation filter and no sum over the gate described.
4. Per gate: Hamming window, complex FFT, magnitude.
5. Envelope of the spectrum gives the peak speed.

All of this is drawn in a "digital processor". The FPGA is described as able to run the filters and the Hilbert
transform, but **the paper never says which steps ran there and which on the PC**. No wall filter is
mentioned; Fig. 7 shows a strong line near zero frequency.

| Data rate | Value **[ours]** |
|---|---|
| ADC peak, 250 MS/s × 12 bit | 375 MB/s |
| Raw, 8 mm window at 10 kHz | 39 MB/s |
| 12 complex gates at 10 kHz, 2 × 16 bit | 0.48 MB/s |

## Performance

| Measure | Result | Condition |
|---|---|---|
| Speed check | "Agreed well", no error figure | 20 mm/s motor stage, 75° |
| Flow profile | Parabolic, peak at 0.19 s | 12 gates, pulsed pump |
| Wall motion | Both walls tracked; displacement around ±0.1 mm **[ours, read from Fig. 9]** | Simultaneous gates |
| Noise, sensitivity, smallest vessel or speed | Not reported | |

## Checks **[ours]**

- Velocity axis recomputes: 5 kHz at 35 MHz and 75° is 425 mm/s. The wall-motion axis (1 kHz = 22 mm/s) uses
  no angle correction, reasonable since walls move across the vessel.
- **The speed check does not support "agreed well".** 20 mm/s at 75° should give 235 Hz. Fig. 6 shows
  plateaus near 350–400 Hz, which is 30–34 mm/s at 75°, or 20 mm/s at about 64–67°. The angle
  was only known as "about 75°", so this may be setup rather than processing.
- Angle matters greatly at 75°: 1° of error changes the speed by about 6.5 % (`tan θ · δθ`).
- Seven cycles at 35 MHz is 0.15 mm in depth; gates 0.41 mm apart are therefore independent (L-05).
- The channel centre (about 5.3 mm) sits 2 mm short of the 7.3 mm focus.
- "Sinusoidal" drive from a MOSFET pair is presumably a bipolar square wave smoothed by the transducer.
- One sample per gate throws away signal: summing over the burst length would gain sensitivity at no
  cost in depth resolution.

## For pic0rick **[ours]**

| | This paper | pic0rick | Consequence |
|---|---|---|---|
| Output stage | TC6320, 48 Vpp | same part, 48 Vpp | Transfers: enough for 35 MHz at 8 mm depth |
| Burst | 7 cycles | one bipolar cycle per shot | Firmware change, as for the IUP |
| Centre frequency | 35 MHz | – | Its band reaches 45 MHz, so plain sampling needs above 90 MS/s. Not a target for us |
| Processing | Large FPGA | RP2040 or RP2350 | The method transfers, the rate does not |

- **Gating before spectra is the saving**: about 80 times less data leaves the gate stage (39 to 0.48 MB/s),
  and everything after it runs at the pulse rate.
- A Hilbert transform needs a long filter on every sample. If only gates are wanted, multiplying by a
  reference and summing (`2016-tcd-system.md`) gives the same complex gate for far fewer operations.
  Prefer that on a microcontroller; keep Hilbert for offline work on raw data.
- If the processor cannot keep up with the full echo, a short window around a few gates is a valid
  first product: this paper demonstrates a useful profile with 12.
- The paper is **no evidence** that a microcontroller can do the job.
