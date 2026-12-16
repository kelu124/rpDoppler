---
title: A Novel Ultrasonic Doppler Fetal Heart Rate Detection System Using Windowed Digital Demodulation
authors: M. Dai, K. Zhan, R. Peng, J. Xu, H. Luo, Y. Liu, L. Luo, H. Wen, S. Chen
doi: 10.1109/ACCESS.2021.3083476
source_pdf: 2021-fetal-windowed-demod.pdf
analysed: 2026-12-16
---

# Low-cost fetal heart-rate detector, demodulated in a CPLD (Dai et al., 2021)

**[ours]** marks our calculations and inferences; everything else is the paper's.

## At a glance

- **Pulsed-wave Doppler**: 1 MHz bursts of 40 cycles, repeated at 2 kHz, with depth selection.
  Transmit and receive share one transducer.
- Novelty: window, mixer, low-pass filter and sum are merged into **one table of weights**. Each echo
  then needs one multiplier and two accumulators, small enough for a CPLD.
- It transmits from a **5.5 V rail through logic buffers**: no high-voltage supply or pulser.
- Main result: 99 % average heart-rate agreement on a simulator, without the rate doubling seen in a
  commercial single-channel detector.
- For our open question (L-16): the reduction runs **in the CPLD, not in a microcontroller**. The
  microcontroller receives one I/Q pair per shot.

## Medium, depth, speed

| | Intended | Limit at the settings used **[ours]** | Shown: simulator | Shown: person |
|---|---|---|---|---|
| Medium | maternal abdomen | – | water column with absorbing walls (Fig. 14) | one woman, 30 weeks pregnant |
| Sound speed | Not stated | 1540 m/s assumed | Not stated | Not stated |
| Target | fetal heart wall and valves | – | moving steel ball | fetal heart |
| Depth | selectable, range not stated | 385 mm before ambiguity | Not stated | Not stated |
| Speed | Not stated | ±0.77 m/s | plotted without a scale in m/s (Fig. 16b) | Not stated |
| Heart rate | about 110–170 beats/min | – | 60–200 beats/min | 130–135 beats/min for 5 min |

**The speed itself was never calibrated.** Only its sign and its repetition rate were tested.

## Requirements

| Requirement | Value | Reason |
|---|---|---|
| Direction of motion | Both I and Q | One channel can count the valve's opening and closing as two beats (§IV.B) |
| Heart-rate error | ≤ ±2 beats/min | Chinese standard YY/T 0749-2009 / IEC 61266 (§V) |
| Logic | Fits a CPLD | A larger FPGA costs too much money and power for a handheld (§II.B) |
| Power | Battery, wireless | Handheld and home use |
| Wide beam | Nine elements | The position of the fetal heart is hard to find (§III.A.3) |
| Host | Up to 32 detectors | One station watches several patients |

## Hardware

Component values are not printed in the schematics, so the circuits cannot be copied directly.

| Function | Part | Notes |
|---|---|---|
| Transmit driver | 2 × SN74LVC1G125 buffers at 5.5 V | Driven in antiphase by the CPLD; shared enable pin (Fig. 7a) |
| Matching | L3, L5, C26, C28–C30 | Between buffers and winding, for maximum emitted power |
| Combiner | L4, called a common-mode inductor | Turns two single-sided drives into one bipolar drive on `RF_OUT` |
| Transmit/receive switch | None | Buffers can be disabled after the burst **[ours: that is what the enable allows]** |
| Receiver protection | Series C and L in each leg, then BAV23S diodes across the pair | Limits the differential voltage at the amplifier |
| First amplifier | SGM8652XS, two followers | Gain 1 as drawn **[ours]** |
| Differential to single, filter | SGM8654XS, four op-amps | Difference stage, one high-pass and two low-pass sections **[ours: read from Fig. 7b]**; stated band 980–1020 kHz |
| Gain control | None shown | No time-gain compensation mentioned |
| ADC | ADS825E, 10 bit, run at 20 MS/s | Signal limited to 3.3 Vpp around 1.65 V, for a single supply |
| ADC supply | SGM2019 regulator | Dedicated (Fig. 8) |
| Logic | EPM570T100C5N CPLD | Transmit timing, digital high-pass, demodulation |
| Microcontroller | STM32F103RCT6 | Control, SPI from the CPLD, display, flash; DAC output for the velocity curve |
| Wireless | ESP8266, Wi-Fi | Chosen for bandwidth, range and number of paired devices |
| Power | 3.7 V, 2500 mAh lithium cell, USB charging | More than 10 h of use |

**Design logic.** Narrow everything around 1 MHz: a long burst, a narrow analog filter and a matched
digital window. That buys sensitivity at 5.5 V and gives up depth resolution **[ours]**.

## Transducer

| Property | Value |
|---|---|
| Maker and model | Not stated; described as the authors' design |
| Arrangement | Nine single piezoceramic discs in a "plum blossom" layout, **wired in parallel**, transmit and receive together |
| Layout | One disc in the middle and eight around it **[ours: from the photo, Fig. 11a]** |
| Centre frequency | 1 MHz, all nine |
| High-voltage source | None. 5.5 V logic rail, two antiphase buffers (about 11 Vpp differential before matching **[ours]**). Voltage at the transducer not stated |
| Drive | 40 cycles at 1 MHz, 2 kHz repetition, through an LC matching network |
| Bandwidth, disc size, focus, matching layer, backing, beam width | Not stated |
| Coupling and angle | Gel on skin or on the simulator window; angle not stated |

Nine small discs cover more area than one, so placement matters less.

## Acquisition and processing

| Step | Where | Detail |
|---|---|---|
| 1. Sample | ADC | 20 MS/s, 10 bit: 20 samples per carrier cycle **[ours]** |
| 2. High-pass, against supply noise | CPLD | `y[n] = 57/64 · (x[n] − x[n−1] + y[n−1])` (Eq. 11) |
| 3. Select depth | CPLD | Window length `n` and position not stated |
| 4. Multiply by the weights, accumulate | CPLD | One multiplier, used for I then Q on each sample (Fig. 4) |
| 5. One I/Q pair per shot | CPLD → MCU | SPI. 2000 pairs per second **[ours]** |
| 6. Speed, autocorrelation over shots | Contradictory, see Checks | Eq. 10, the standard estimator of L-11 |
| 7. Envelope, autocorrelation, heart rate | MCU | Flowchart, Fig. 10 |

**The high-pass uses no multiplier.** 57 = 32 + 16 + 8 + 1, so it is three left shifts, additions and a
right shift by 6 (Fig. 9).

**The merged demodulator.** The usual chain is linear: window `G`, carrier `C`, low-pass `F`, sum `E`.
All are known beforehand, so `I = X·(G·C·F·E) = X·Z` (Eqs. 2–6). In plain terms:

`I = Σ x[i]·zI[i]`, `Q = Σ x[i]·zQ[i]`

The low-pass filter disappears into the table. This works because only **one value per gate** is
kept; filter outputs between gates would be thrown away anyway **[ours]**.

| Cost | Value |
|---|---|
| Per sample | 2 multiplications, 2 additions, sharing one multiplier (§III.B) |
| Peak multiplier rate at 20 MS/s | 40 million/s **[ours]** |
| Logic | 4 % **of the conventional version's** logic, from the Quartus report (§IV.B) |
| Logic elements, percentage of the chip, CPLD clock | Not stated |

## Performance

| Measure | Result | Condition |
|---|---|---|
| Heart-rate error | within ±1, about ±0.9 beats/min | Simulator, rate sweeping over 90–160, 20 min |
| Agreement at 8 fixed rates | 99.25 % average (Table 1) | Simulator, 60–200 beats/min, 10 min each |
| Commercial FM-3A | 81.42 % average | Reads 127, 151 and 176 at true rates of 60, 80 and 100 |
| Direction | Rise and fall have opposite signs | Simulator at 75 beats/min (Fig. 16b) |
| In a person | 130–135 beats/min, 5 min | One subject, **no reference measurement** |
| Battery life | more than 10 h | At most 0.93 W average if fully discharged **[ours]** |

The device has a Chinese medical registration (§V).

## Checks **[ours]**

- The merged table gives exactly the same result as window, mix, filter and sum: checked numerically
  on random data. The saving is real in principle.
- **The 4 % is relative to the authors' own unoptimised code**, not a share of the chip. They also
  say it was "not verified by real data" (§VI).
- The high-pass formula has its −1 dB point at 721 kHz relative to its passband; the paper says
  750 kHz. Close enough. It costs about 0.5 dB at 1 MHz.
- Table 1's averages recompute. "Accuracy" there is the smaller rate divided by the larger. The
  abstract says 98 %, the table 99.25 %.
- **Who computes the speed is unclear**: §III.A.1 implies the CPLD, §III.B says I/Q goes to the MCU for
  further processing. Division and arctangent do not suit this CPLD, so the MCU is more likely.
- Eq. 10 uses a plain arctangent, which covers only half the phase range. With it the limit is
  ±0.385 m/s; a four-quadrant `atan2` is needed for ±0.77 m/s.
- The burst is 40 µs, or 31 mm of depth. Depth selection is therefore coarse, and nothing closer than
  about 31 mm can be received before the transmitter stops.
- A 40 kHz band at 1 MHz needs a quality factor near 25. One high-pass and two low-pass op-amp sections
  would be very sensitive to part tolerances. No measured response is shown.
- As drawn, the dots and connections of L4 appear to **add** the two antiphase drives, which would cancel.
  Probably a drawing error; check the winding sense before reuse.
- The weight lists skip index 2, probably a typo.
- Not stated: window shape and length, weight resolution, gain, noise, acoustic output, total power.

## For pic0rick **[ours]**

| | This design | pic0rick | Consequence |
|---|---|---|---|
| ADC | 10 bit, 20 MS/s | ADC10065, 10 bit, 20 MHz minimum | **Same resolution and rate**: direct precedent for strong, moving reflectors, not for blood |
| Drive | 5.5 V, 40 cycles | ±24 V, one bipolar cycle | More voltage, far less energy per shot until the firmware sends bursts |
| Switch | None, diode clamp | MD0100 | Keep the MD0100 |
| Pulse rate | 2 kHz | 100 Hz maximum for raw frames | Needs the on-board route |
| Demodulation | CPLD | None | The method transfers, see below |

**Use merged weights for route B of the model note.** Precompute, per gate, the window times sine and
cosine as 16-bit integers. Each sample then costs two multiply-accumulates, with no filter stage.

| Case | Load | Budget at 150 MHz, one core |
|---|---|---|
| One gate of 800 samples (one burst), 2 kHz | 3.2 million multiply-accumulates/s | 94 cycles per captured sample |
| 16,640 samples, 727 Hz, all depths in touching gates | 24 million/s | 12 cycles per sample |

The RP2350's Cortex-M33 can do two 16-bit multiply-accumulates in one instruction. We estimate 3 to 5
cycles per sample including loads, inside both budgets. **This is arithmetic, not a test**: capture,
unpacking and memory contention must be measured. Overlapping gates by half doubles the work.

Two cautions. Every shot must start on the same carrier phase (L-07), because the table is fixed. And
this paper does not settle L-16: it shows that the reduction is small, not that a microcontroller does it.
