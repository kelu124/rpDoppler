---
title: Research and Medical Transcranial Doppler System
authors: M. Lewandowski, M. Walczak, P. Karwat, B. Witek, P. Karłowicz
doi: 10.1515/aoa-2016-0074
source_pdf: 2016-tcd-system.pdf
analysed: 2026-12-16
---

# digiTDS: transcranial Doppler system (Lewandowski et al., 2016)

**[ours]** marks our calculations and inferences; everything else is the paper's.
Where we needed a sound speed we took 1540 m/s.

## At a glance

- **Pulsed-wave Doppler**, two independent channels, up to 100 range gates. Not continuous wave.
- Novelty is the split of work: an FPGA demodulates, decimates and does a first wall filter on every
  gate; a low-power PC does the final filtering, velocity estimation, spectra and display.
- Main result: 64 million samples/s become 0.5 million complex samples/s before leaving the FPGA,
  and the result matches a commercial scanner on a flow phantom by visual comparison.
- **This is the clearest example so far of reducing echoes to range gates on the fly**, though in
  an FPGA, not a microcontroller.

## Medium, depth, speed

| | Intended use | Limit at the settings used **[ours]** | Shown: flow phantom |
|---|---|---|---|
| Medium | Blood in brain arteries, through the skull | – | Doppler phantom, Dansk Fantom Service model 453 |
| Sound speed | Not stated | 1540 m/s assumed | Not stated for digiTDS; the reference scanner shows 1540 m/s |
| Scatterers | Blood cells **[ours]** | – | Not stated |
| Depth | Not stated | 123 mm at 6.25 kHz; 193 mm at 4 kHz | Display 78 mm deep, gate near 66 mm (Fig. 13) |
| Speed | Not stated | 1.20 m/s along the beam; 1.70 m/s at 45° (2 MHz, 6.25 kHz) | −1.13 m/s maximum, −0.67 m/s average |

A spectrum that appears to be from a patient is shown (Fig. 12: 2 MHz, 4 kHz, 100 mm), but no depth,
speed or subject is discussed. See Checks for a problem with its speed axis.

## Requirements

The paper gives few numbers; most requirements are qualitative.

| Requirement | Value | Reason |
|---|---|---|
| Sensitivity | Not quantified | The skull window is poor; penetration fails in 5–10 % of cases (§4.1) |
| Gates processed together | 100 | Find a vessel on a depth-time map, then inspect one gate (§3.1–3.2) |
| PC load | Low enough for an Intel Atom board | Cost and battery time (§3) |
| Wall filter in the FPGA | Unconditionally stable | Large clutter can drive a recursive (IIR) filter unstable (§3.1) |
| Display delay | Short, not quantified | Live image and audio (§3.4) |
| Two probes at once | 2 channels | Both sides of the head (§2) |

## Hardware

Two boards of 130 × 82 mm (mixed-signal and digital) plus a PC.

| Function | Part | Notes |
|---|---|---|
| Transmit waveform | DAC5652A, 10 bit, 64 MS/s | Arbitrary waveform, not a switching pulser |
| Transmit amplifier, high voltage, protection | Not stated | Only "TX circuit" in Fig. 3 |
| Receive amplifier | AD8331 | With time-gain compensation from a DAC |
| Anti-alias filter | Not stated | |
| ADC | AD9640, dual, 14 bit, 64 MHz | 32 samples per period at 2 MHz **[ours]** |
| Clock | "Low jitter" generator into the FPGA | Value not stated |
| FPGA | Cyclone III EP3C25 | Closes timing at 64 MHz. 43 % logic, 79 % block RAM, 12 % multipliers |
| DSP | Blackfin BF537 | Control; can run without the PC |
| Memory | 128 MB SDRAM, 4 MB flash, SD card | Fig. 3 |
| Links | USB 2.0 (NET2272), Ethernet, RS-232 | USB used for the PC |
| Supply | +5 V, +12 V | Fig. 3; power draw not stated |

**Design logic.** Anything at the ADC rate belongs in fixed logic, because the useful signal is only a
few kHz wide. Anything at the pulse rate can move between FPGA, DSP and PC. **Memory, not arithmetic, was
the scarce resource [ours]**: filter history for 200 filters took most of the block RAM.

## Transducer

The paper does not describe the probe.

| Property | Value |
|---|---|
| Model, element, size, focus, bandwidth | Not stated |
| Arrangement | One probe per channel, up to two probes; same probe transmits and receives **[ours: implied]** |
| Centre frequency | 2 MHz on both user-interface screens (Figs. 12, 13); one of three demodulation frequencies can be selected, values not stated |
| High-voltage source | Not stated |
| Drive | Not stated. Screen shows power 10 %, mechanical index 0.2 (Fig. 13) |
| Angle to the flow | Field reads 45° on the phantom screen (Fig. 13) |

## Acquisition and processing

| Step | Where | Setting |
|---|---|---|
| 1. Multiply by sine and cosine | FPGA, 64 MHz | 14 bit × 14 bit → 28 bit. Tables hold **one period** of the reference |
| 2. CIC filter and decimate | FPGA | Typically by 128, programmable; 28 → 35 bit |
| 3. Pick 16 of 35 bits, with saturation | FPGA | Gain selection after the sum |
| 4. First wall filter, per gate | FPGA | 64-tap FIR high-pass, programmable; 200 filters (100 gates × I and Q) |
| 5. Pick 16 of 38 bits, send | FPGA → DSP → USB | |
| 6. Map: final wall filter | PC | Linear regression, 59 pulses at 4 kHz; cut-off 27–110 Hz |
| 7. Map: mean frequency | PC | Autocorrelation; gates below an automatic threshold set to zero |
| 8. Spectrum | PC | FFT, background rejection, envelope, stereo audio by direction |

- Decimation sets the gate: 128 samples = 2 µs = 1.5 mm (§3.1).
- The wall filter works serially: one multiply-accumulate per clock, 64 clocks per gate. That is 1 µs
  per gate against a new gate every 2 µs, so one unit keeps up **[ours]**.
- Background threshold: the histogram of autocorrelation magnitude has a tissue peak and a blood peak.
  The minimum between them is the threshold, after a median filter. They found this works better
  than thresholding on power.

| Data rate per channel | Value **[ours]** |
|---|---|
| Raw ADC | 112 MB/s |
| Within an echo, after decimation (2 × 16 bit) | 2 MB/s |
| Average, 100 gates at 4 kHz | 1.6 MB/s |
| Average, 100 gates at 6.25 kHz | 2.5 MB/s |

## Performance

| Measure | Result | Condition |
|---|---|---|
| Agreement with SonixTouch Q+ | "Consistent", no error figure | Phantom; spectra compared by eye (Fig. 13) |
| First wall filter | About −40 dB or better below 50 Hz, flat from about 150 Hz | Read from Fig. 7 **[ours]**, 4 kHz pulse rate |
| Sensitivity, noise, power, delay, cost | Not reported | |

## Checks **[ours]**

- Gate size, data-rate reduction and filter memory (25 × 256 × 32 bit = 200 × 64 × 16 bit) recompute.
- **CIC order is contradictory.** Fig. 5 draws four stages. The 7-bit growth (28 → 35) and the Fig. 6
  curve (42 dB at zero, first side lobe 13 dB lower) both match **one** stage, which is a plain sum
  over 128 samples. Four stages would need 28 bits of growth. We believe one stage is what ran.
- At 2 MHz the gate holds exactly 4 periods, so the unwanted 4 MHz mixing product falls on a filter null.
- Fig. 12's axis spans 4 m/s at 4 kHz and 2 MHz with angle 0. Only 1.54 m/s can be shown without
  aliasing. The screen is inconsistent or the labels are stale; do not use it as evidence.
- Phantom settings were not identical: 2 MHz, 6.25 kHz, 45° against 2.5 MHz, 6.7 kHz, 0°.
- The text says "average sound velocity" for −67 cm/s; it means flow velocity.
- Fig. 4 shows the spectrum path with its own gate sum and band-pass in the FPGA; the text does not
  explain how this coexists with the 100-gate path.

## For pic0rick **[ours]**

| | digiTDS | pic0rick | Consequence |
|---|---|---|---|
| Receive amplifier | AD8331 | same part | Transfers |
| ADC | 14 bit, 64 MHz | 10 bit, 20 MHz or more | 10 samples per period at 2 MHz is enough to demodulate; less dynamic range (L-08) |
| Per-sample work | 2 multiplies, 2 adds | same, in software | About 12 cycles per sample per core available for the model note's 16,640-sample case |
| Transmit | DAC waveform | one bipolar cycle per shot | Not needed; a longer burst still is |

**Can a microcontroller do this reduction?** The paper does not show it, but makes it more plausible:

- The working filter is only "multiply by a reference, sum over the gate", with no long filter.
- At 20 MHz and 2 MHz, a 40-sample gate is 1.48 mm in water and 4 whole periods, so the same null applies.
  **Make the gate a whole number of half periods** and the mixing product vanishes.
- Cheaper still: add samples that share a phase into 10 bins per gate, then multiply only the 10 bins.
  That is one add per sample instead of two multiplies.
- A 10-bit sample, 14-bit reference and 128-sample sum need 31 bits: fits a 32-bit register.
- The per-gate wall filter is light: 128 gates × 2 × 64 taps × 727 Hz = 12 million operations/s.

Unproven: moving ADC data into memory at 20 MHz while computing, and cycle counts on the real chip.
Restart the reference at the same sample each shot, or its phase will look like motion (L-07).
