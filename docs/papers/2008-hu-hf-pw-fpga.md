---
title: Design and Implementation of High Frequency Ultrasound Pulsed-Wave Doppler Using FPGA
authors: C.-H. Hu, Q. Zhou, K. K. Shung
doi: 10.1109/TUFFC.904
source_pdf: 2008-hu-hf-pw-fpga.pdf
analysed: 2026-12-16
---

# 30 MHz digital pulsed Doppler (Hu et al., 2008)

Short letter (3 journal pages), read from the NIH author manuscript. **[ours]** marks our
calculations and inferences; the rest is the paper's.

## At a glance

- **Pulsed wave**, one element, one adjustable gate, with flow direction.
- Everything after the ADC runs in one FPGA: demodulation, gating and spectrum. No analog mixers or
  sample-and-hold.
- Main result: live spectrogram of an artery in a hand, about 19.5 cm/s peak.

## Medium, depth, speed

| | Intended | Shown |
|---|---|---|
| Medium | Small vessels, slow flow | Artery in a human hand; simulated femoral artery |
| Sound speed | Not stated | 1540 m/s assumed below **[ours]** |
| Depth | Gate anywhere within 13 mm | Not stated |
| Speed | No figure | 19.5 cm/s peak |
| Pulse rate | – | 20 kHz |
| Speed limit **[ours]** | – | 0.26 m/s along the beam, 0.36 m/s at 45° |

## Requirements

| Requirement | Reason |
|---|---|
| Frequency above 20 MHz | Finer resolution, smaller vessels, slower flow (§I) |
| All-digital processing | Better I/Q matching, stability, small size (§III) |
| Same FPGA as the imaging beamformer | Future combined imaging and Doppler (§I) |

## Hardware

| Function | Part | Notes |
|---|---|---|
| Transmit | 10-cycle sine burst, 30 Vpp | Amplifier not described |
| Receive/transmit protection | Not stated | |
| Receive amplifier | AD8332 | Variable gain; dual version of pic0rick's AD8331 **[ours]** |
| ADC | AD9433, 12 bit, 120 MHz | 4 samples per carrier cycle **[ours]** |
| Processing | Virtex-II Pro FPGA | 29 % of slices, 22 % of block RAM |

## Transducer

| Property | Value |
|---|---|
| Type | Angled PMN-PT single-crystal needle |
| Centre frequency | 30 MHz, 50 % bandwidth |
| High-voltage source | Not stated. Drive is a 30 Vpp, 10-cycle sine burst |
| Angle to the flow | 45° |
| Element size, focus, coupling | Not stated |

## Acquisition and processing

1. Digital down-conversion: multiply by a synthesised sine and cosine, low-pass, decimate.
2. Range gate: window of 1–2048 samples, up to 13 mm.
3. Hamming window, then complex FFT, then I² + Q². Overlap between spectra is adjustable.

FFT length, filter design and decimation factor are not stated.

## Performance

- FPGA and Matlab spectrograms from the same simulated data differ by a mean square of 0.42 (units
  not stated).
- The only measured flow has no reference, so accuracy is unknown.
- No noise, power or sensitivity figures.

## Checks **[ours]**

- 2048 samples at 120 MHz is 13.1 mm, matching the stated range.
- 0.36 m/s at 45° exceeds the 19.5 cm/s peak, so there is no aliasing. Fig. 5's axis spans roughly
  63 cm/s, close to the 73 cm/s that 20 kHz gives.
- The 10-cycle burst is 0.26 mm long; a gate shorter than about 40 samples adds little (L-05).
- Raw data inside the window is 180 MB/s packed at 12 bit, which is why it stays in the FPGA.

## For pic0rick **[ours]**

- 30 MHz is out of reach: the ADC tops out at 65 MHz and the design choice of 4 samples per cycle
  needs 120.
- **Four samples per carrier cycle transfers well.** The sine and cosine become 0, 1, 0, −1, so
  demodulation needs no multiplication. At the ADC's 20 MHz minimum, that means a 5 MHz carrier.
- The paper warns that digital demodulation relies on the ADC's dynamic range and recommends more
  than 12 bits. pic0rick has 10, which strengthens the concern in L-08.
- 30 Vpp was enough for a shallow vessel, below pic0rick's 48 Vpp.
