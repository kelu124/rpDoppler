---
title: Embedded System for Real-Time Digital Processing of Medical Ultrasound Doppler Signals
authors: S. Ricci, A. Dallai, E. Boni, L. Bassi, F. Guidi, A. Cellai, P. Tortoli
doi: 10.1155/2008/418235
source_pdf: 2008-ricci-embedded.pdf
analysed: 2026-12-16
---

# MCMG: multichannel multigate Doppler board (Ricci et al., 2008)

**[ours]** marks our calculations and inferences; everything else is the paper's.

## At a glance

- **Pulsed-wave Doppler**, many range gates per shot. Not continuous wave.
- A single-board, programmable research system: an FPGA demodulates every echo, and a DSP reorders,
  analyses and plays the result. A PC configures and displays.
- Novelty: an arbitrary waveform transmitter and **four demodulators in one FPGA**, made affordable
  by low-pass filters that use no multipliers.
- Main results: real-time monitoring of four depths in the brain at 250 spectra/s, and artery wall
  motion in two volunteers.
- The paper covers the **digital** part well. The analog circuits and transducers are barely described.

## Medium, depth, speed

| | General target | Shown: brain arteries | Shown: carotid wall |
|---|---|---|---|
| Medium | blood and tissue | blood, through the temporal bone | artery wall |
| Sound speed | Not stated | Not stated | Not stated |
| Scatterers | red blood cells | red blood cells; emboli echo more strongly | wall-blood boundary |
| Depth | Not stated | gates at 30, 44, 51 and 56 mm | Not stated |
| Speed | under 1 m/s in healthy peripheral arteries, a few m/s in narrowed ones | no values given | displacement 10 % and 6 % of about 7 and 7.5 mm |
| Pulse interval | 100 µs typical | 200 µs to 1 ms | 200 µs |
| Depth before ambiguity **[ours, 1540 m/s]** | 77 mm | 154 to 770 mm | 154 mm |
| Speed limit **[ours, 1540 m/s]** | – | ±0.96 to ±0.19 m/s at 2 MHz | ±0.39 m/s at 5 MHz |

Sources: §1, §3.1, §3.2, Figs. 7 and 8. Measured speeds are not tabulated anywhere.

## Requirements

| Requirement | Value | Reason |
|---|---|---|
| Transmit frequency | 2–10 MHz | Range used by most medical Doppler (§1) |
| Direction of flow | I/Q demodulation | The sign of the shift (§1) |
| Dynamic range | Clutter up to 60 dB above blood | Still tissue could saturate the receiver (§1) |
| Arbitrary transmit | Different bursts within and between shots | Coded excitation, contrast agents, elastography |
| Several demodulation frequencies at once | 4 | Fundamental and harmonic from the same echo (§2.2) |
| Display rate | about 50 frames/s | Looks fluid (§2) |
| Audio | 100 Hz to 10 kHz, stereo | Clinicians diagnose by ear; one side per direction (§2.4) |

## Hardware

| Function | Part | Notes |
|---|---|---|
| Transmit DAC | Part not stated, 64 MS/s | Fed by the FPGA waveform sequencer |
| Power amplifier | Not stated | See Transducer for the voltage |
| Transmit/receive switch | Not stated | |
| Receive amplifier | Not stated | Gain programmable from 20 to 60 dB, to fit the ADC range |
| ADC | Part not stated, 14 bit, 64 MS/s | Samples the echo directly, no analog mixer |
| FPGA | Altera Stratix; figures given for the EP1S10 | Transmit, demodulate, buffer |
| DSP | TI TMS320C67 family (the C6713 data sheet is cited) | Floating point; bus master |
| Memory | 64 MB SDRAM | One large circular buffer |
| Main bus | 32 bit | 360 MB/s DSP to SDRAM; **90 MB/s** to the FPGA buffers |
| Host link | USB 2.0 | Results, settings, stored data |
| Power, size, cost, noise | Not stated | |

**Design logic: split by deadline.** Work that must finish within every pulse interval (transmit, sample,
demodulate, move) goes to the FPGA and the DMA engines. Work that only has to keep up with the display
(spectra, audio) goes to the DSP core. The two run independently (§2).

**Waveform sequencer.** A small state machine reads one word per 64 MHz clock: either a sample for the
DAC or a command (loop, wait, control the demodulator). It takes 256 logic cells and one large memory
block. Because the same program drives transmitter and demodulator, they stay in step **[ours]**.

## Transducer

| Property | Brain arteries | Carotid wall |
|---|---|---|
| Maker, model, element, focus, backing | Not stated | Not stated |
| Centre frequency | 2 MHz transmitted | 5 MHz |
| High-voltage source | Not stated; only a "power amplifier" | Not stated |
| Drive | bursts of more than 10 cycles | Not stated |
| Mounting | on the temple | Not stated |
| Bandwidth, beam width, angle, coupling | Not stated | Not stated |

One oscilloscope picture (Fig. 3) shows the amplifier output: about 100 Vpp for an 8–2 MHz chirp, and
about 48 Vpp for a 0.5 MHz burst **[ours: read from a 20 V/division trace]**. It is a demonstration
sequence, not the drive used on patients.

Why 2 MHz and long bursts for the brain: the skull attenuates strongly, so low frequency and more
energy per shot keep the signal above the noise (§3.1).

## Acquisition and processing

### In the FPGA, at 64 MHz

| Step | Detail |
|---|---|
| 1. Reference sine and cosine | Direct digital synthesis from a 512-word table |
| 2. Multiply | Two 16-bit multipliers, 32-bit results |
| 3. Low-pass and decimate, I and Q | Four cascaded moving sums, each followed by a decimator |
| 4. Convert to floating point | Ready for the DSP |
| 5. Buffer | 2 kB per channel |

Each moving sum is recursive: `acc += x[n] − x[n−N]` (Eq. 2). Its cost does not depend on the length
`N`. It needs a 64-word FIFO and a 37-bit accumulator. `N` and the decimation `K` are set separately for each
stage by the DSP.

**Using the lengths as a design tool.** A sum over `N` samples has zeros at multiples of `fs/N` (at the
input rate). Mixing creates an unwanted copy at twice the transmit frequency. The authors use slightly
adjusted lengths to spread the four zeros around it: more than 100 dB rejection over 500 kHz around 4 MHz,
for a 2 MHz signal (Fig. 5).

| Cost (Tables 1 and 2) | One demodulator | Four **[ours]** |
|---|---|---|
| Multiplications per input sample | 2 | 8 |
| Additions per input sample, no decimation | 24 | 96 |
| Multiplications per second **[ours]** | 128 million | 512 million |
| Additions per second, no decimation **[ours]** | 1.5 billion | 6.1 billion |
| Logic cells | 1688 (16 %) | 64 % |
| Multiplier elements, 9 bit | 4 (8.3 %) | 33 % |
| Memory bits | 38,512 (4.2 %) | 17 % |

### In the DSP

1. DMA moves demodulated or raw data from FPGA to SDRAM after each shot. At a 100 µs interval this takes
   about 30 % of the bus.
2. DMA **transposes** the data ("corner turning"): stored by shot, needed by depth. Example: 256 depths ×
   128 shots. The processor core does none of this.
3. An interrupt starts the core when one depth's series is ready.
4. High-pass filter, against wall and probe motion.
5. Application: 128-point spectra every 4 ms for four gates (brain), or speed by correlation between
   shots, summed over time into displacement (wall).
6. Audio: 127-tap Hilbert filters separate towards and away, at least 50 dB over 95 % of the band.

The processor load, filter orders before the spectrum, and spare capacity are not stated.

## Performance

| Measure | Result | Condition |
|---|---|---|
| Image rejection | over 100 dB, 500 kHz wide | Calculated response |
| Brain monitoring | 4 gates, 250 spectra/s, 128 shots each | One patient |
| Emboli | one candidate near 50 mm, seen in two gates on the same vessel | Not confirmed in this paper |
| Event recording | 2 s around each trigger, hours of monitoring | Final sorting is offline, by neural network |
| Wall motion | 10 % at age 31, 6 % at age 65 | Two volunteers, about 5 beats; validated in another paper |

**No measured sensitivity, noise floor, speed accuracy or timing jitter is given.**

## Checks **[ours]**

- FPGA percentages recompute from the EP1S10's capacity. The text points to the right column of "Table
  1" for them; it means Table 2.
- Sum lengths of 30, 31, 33 and 34 at 64 MHz, undecimated, reproduce Fig. 5: −108 dB around 4 MHz, first
  side lobe −54 dB. Four equal lengths of 32 miss the target, with −95 dB. The authors do not give theirs.
- That filter spans 125 samples, 1.95 µs, or about 1.5 mm of depth: clean rejection costs range resolution.
- Bus check: 2 kB holds 256 complex floating-point values. Moving it over the 90 MB/s port and then to SDRAM
  takes 28 µs, matching the stated 30 % of 100 µs. Four such buffers would need 114 µs and **would not
  fit**, so four demodulators imply fewer gates or slower pulses. The paper does not mention this.
- The raw stream is 128 MB/s in 16-bit words, above the 90 MB/s port. Raw capture must be windowed.
- 64 MB holds about 3.2 s at 2 kB per 100 µs.
- Eq. 3 sums `N + 1` terms; Eq. 2 sums `N`. Eq. 2 is the one that matches Eq. 4.
- Table 1 counts 3 additions per stage; Eq. 2 shows two. The third is not explained.
- §3.1 gives a receive bandwidth of "hundreds of Hz". A 10-cycle burst at 2 MHz is about 200 **kHz** wide, so
  this is probably a unit error.
- Spectra overlap: 128 shots take 25.6 to 128 ms, so 250 spectra/s are 84 to 97 % overlapped. The
  update is fast, but each spectrum still averages the full observation time (L-04).

## For pic0rick **[ours]**

| | MCMG | pic0rick | Consequence |
|---|---|---|---|
| ADC | 14 bit, 64 MS/s | 10 bit, 20 MHz minimum | Less clutter margin (L-08); 3.2 times fewer samples to process |
| Demodulation | FPGA | Processor cores only | Copy the mathematics, not the structure |
| Reference | 512-word table, any frequency | – | At 20 MHz and 2 MHz, a 10-entry table is enough |
| Transmit | Arbitrary, tens of volts | One bipolar cycle, ±24 V | Multi-cycle bursts are the first step |
| Memory | 64 MB | 264 or 520 kB internal | Keep gates, not echoes (L-09) |

**What transfers**
- **Split by deadline.** Give capture and reduction one core plus DMA, and spectra, audio and USB the other.
- **Transpose while storing.** Write gate `g` of shot `n` to `buffer[g][n]`. For 128 gates at 727 Hz
  that is 93,000 writes/s, so it needs no special DMA.
- **Place filter zeros on the image.** At 20 MHz and 2 MHz, a plain 40-sample gate (L-16) is zero at exactly
  4 MHz, but only −27 dB at the edges of 4 ± 0.25 MHz. A smooth (Hann) weighting over the same
  40 samples gives −62 dB, for no extra multiplication once merged into the sine and cosine table
  (see `2021-dai-fetal-demod.md`).

**What does not transfer.** The four-stage filter suits an FPGA, where additions run in parallel. Copied
literally to a processor it costs 26 operations per sample before decimation. The budget in
the model note is about 12 cycles per sample per core. Two weighted multiply-accumulates are the better form.

This paper does not answer L-16 either: the reduction is in an FPGA, and the authors chose that because it
must finish within every pulse interval.
