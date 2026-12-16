---
title: Design and experimental validation of an Ultrasound Doppler Velocimetry platform for flow measurements in the DRESDYN precession experiment
authors: L. Schierling, R. Kunz, A. Giesecke, C. Kupsch
doi: 10.1016/j.flowmeasinst.2026.103760
source_pdf: 1-s2.0-S0955598626005741-main.pdf
analysed: 2026-12-16
---

# IUP: Integrated Ultrasound Platform (Schierling et al., 2026)

Journal pre-proof, so details may change. **[ours]** marks our calculations and inferences;
everything else is the paper's.

## At a glance

- **Pulsed-wave Doppler**, one transducer, one channel. Not continuous wave.
- A battery-powered, Wi-Fi-controlled recorder that stores every raw echo on an SD card.
  Velocity is computed **offline**; on-device processing is future work.
- Main results: 17.6 MB/s sustained to SD, −2.2 % velocity deviation from optical
  measurement (PIV), first radial velocity profiles in a rotating, precessing water vessel.

## Medium, depth, speed

| | Required: water model | Required: full scale | Shown: water channel | Shown: water model |
|---|---|---|---|---|
| Medium | water, 20 °C | liquid sodium, 120 °C | water, 15 °C | water |
| Sound speed | 1480 m/s | 2500 m/s | 1465 m/s | 1470 m/s |
| Scatterers | – | sodium oxides | 100 µm particles | 50 and 80 µm polyamide |
| Depth | 0.16 m | 1.00 m | 0.61 m window **[ours]**; compared near 0.18 m **[ours]**, see Checks | about 0.3 m plotted |
| Speed | 1.94 m/s | 2.36 m/s | about 0.03–0.07 m/s | within about ±0.1 m/s |
| Max pulse rate | 4625 Hz | 1250 Hz | 727 Hz used | 769 Hz used |
| Speed limit at those settings **[ours]** | – | – | ±0.133 m/s | ±0.141 m/s |

Sources: Tables 1, 3, 4, 5; Figs. 9, 11, 13, 16.
**The required speeds and the sodium medium have not been demonstrated yet.**

## Requirements

| Requirement | Value | Reason |
|---|---|---|
| Emission frequency | up to 2 MHz | Lower raises the speed limit; higher narrows the beam (§2.3.1) |
| Sample rate | 16 MHz | 8× the highest emission frequency **[ours: ratio]** |
| Transducer diameter | ≤ 12 mm | Flange space |
| Storage rate | 32 MB/s | 16 bit × 16 MHz, for any transmit/receive pattern (Eq. 6) |
| Storage size | 460.8 GB | 4 h run at the full rate |
| Working memory | 1.28 M samples | 100-echo measurements at full depth (Eq. 5) |
| Electronics envelope | 45 × 120 mm, ≤ 100 mm high | Sensor flange, centrifugal load |
| Power and control | battery for ≥ 4 h, wireless | Vessel rotates on two axes |

Why existing systems were rejected (Table 2): the commercial profilers process on board but need a
host PC and are closed; un0rick fits and is open but lacks raw storage and memory; Wulpus and
TinyProbe are small and wireless but lack memory and bandwidth.

## Hardware

Three stacked boards: analog, control and storage, wireless and power.

| Function | Part | Notes |
|---|---|---|
| Pulser | MD1213 + TC6320 | 3-level bipolar, FPGA-timed |
| High voltage | LT8582 | ±32 V available; tests ran at 46 Vpp |
| Transmit/receive switch | MD0100 | Protects the receiver |
| Receive amplifier | AD8331 | Variable gain; 30 dB and 48 dB used |
| Gain control | MAX5184 DAC, parallel | Time-gain compensation, FPGA-driven |
| Filter | analog anti-aliasing | Order and cutoff not stated |
| ADC | LTC2203, 16 bit, run at 16 MHz | 16 bit chosen for dynamic range |
| FPGA | iCE40HX4K | Cycle-accurate timing; FIFO; 64 MB/s link to MCU |
| MCU | STM32H725 | SDRAM controller, SD interface, DMA |
| SDRAM | IS42VM16160K, 256 Mbit | 100 MT/s, 16 bit |
| Storage | SD card, speed class 3 | 30 MB/s minimum sustained write |
| Wireless | ESP32-S3-MINI-1U | Commands and status only, over a serial link |
| Power | one 18650 cell (up to 14.4 Wh) | 5.5 V converter, then linear regulators |

**Design logic.** The FPGA owns everything that needs exact timing. The MCU owns memory and
storage. SDRAM absorbs the SD card's uneven write speed.

Sample path: ADC (32 MB/s) → FPGA FIFO → MCU (64 MB/s) → SDRAM → SD card (30 MB/s).

## Transducer

| Property | Value |
|---|---|
| Model | TR0210LH, Signal Processing S.A., used in both experiments |
| Arrangement | One transducer, transmits and receives |
| Centre frequency | 2 MHz, 50 % bandwidth (about 1.5–2.5 MHz **[ours]**) |
| High-voltage source | LT8582 dual DC-DC converter, ±32 V rails, fed from a 5.5 V supply; MD1213 + TC6320 pulser |
| Drive | 46 Vpp, bursts of 4 or 10 periods |
| Beam | 15 mm average −6 dB width in the compared region |
| Element material, diameter, focus, impedance | Not stated. 12 mm is the *maximum* allowed in the sodium flange, not this part's size |

| Setup | Mounting | Coupling |
|---|---|---|
| Water channel | In the flow, pointing upstream; disturbs the first 7 cm | Direct to water **[ours: implied]** |
| Water model | Outside the acrylic side wall, pointing radially, 3D-printed fixture | Ultrasound gel held by a rubber seal, through the wall |
| Sodium (planned) | Inside a stainless steel adapter in the flange | Thermally stable grease to the adapter; steel surface specially treated |

**[ours]** This transducer's band does not reach the frequencies that the required speeds call for
at full depth (331 kHz in sodium, 882 kHz in the water model). Another transducer would be needed.

## Acquisition and processing

| Setting | Water channel | Water model |
|---|---|---|
| Transducer | TR0210LH, 2 MHz, 50 % bandwidth | same |
| Burst | 4 periods at 2 MHz | 10 periods at 2 MHz |
| Echoes per profile | 100 | 70 |
| Samples per echo | 13,312 (832 µs) | 8,192 (512 µs) |
| Profile interval | 150 ms | 120 ms |
| Gain | 30 dB | 48 dB |
| Range gates | 128 × 104 samples (4.8 mm) | 128 × 64 samples (2.94 mm) |

Offline steps (§4.1.1):
1. Subtract the average echo, which removes static reflections (clutter).
2. Bandpass filter, 200 kHz wide, 10th-order Butterworth.
3. Hilbert transform to get the complex signal.
4. Autocorrelation velocity estimate in each range gate.
5. For the comparison only: average the region, reject values beyond 3 standard deviations.

## Performance

| Measure | Result | Condition |
|---|---|---|
| Sustained storage | 17.6 MB/s, target 32 | Two DMA units compete for SDRAM and the FPGA FIFO overruns |
| Acquisition duty | 55 % | 100 × 13,312 samples per 150 ms |
| Velocity vs PIV | −2.2 % | Agreement between two methods, not absolute accuracy |
| Rotation rate vs encoder | within 0.6 % | Water model |
| Power | 2.96 W | Recording, with Wi-Fi status |
| Size and weight | 62 × 45 × 23 mm, 43.4 g | Board stack |
| Mechanical | works in a centrifuge | Load level not stated |

## Checks **[ours]**

- Table 1 recomputes correctly, as do the storage size, beam angles, gate depths and 55 % duty.
- Battery: 14.4 Wh / 2.96 W = 4.9 h, so about 20 % margin over a 4 h run before converter
  losses, ageing or temperature.
- Eq. 5 gives 1.28 M samples, which is **one** 100-echo measurement at full depth. The text says
  it covers two. Two would need 2.56 M samples (5.1 MB); the 32 MB SDRAM still has ample room.
- At 2 MHz and 1 m depth in sodium, the speed limit is 0.39 m/s against 2.36 m/s required.
  Reaching it without dealiasing needs about 331 kHz, where the beam angle is 50°. The paper
  states this tension but does not resolve it.
- The 30 MB/s SD class is below the 32 MB/s target. Continuous recording relies on idle time
  between shots and between profiles.
- The text puts the comparison region at 18–19 **mm**. The first 7 cm are disturbed by the
  transducer, so this is probably 18–19 **cm**.
- Not stated: receive noise, filter design, timing jitter, minimum detectable speed, cost.

## For pic0rick **[ours]**

| | IUP | pic0rick | Consequence |
|---|---|---|---|
| Pulser | MD1213 + TC6320 | same parts | Transfers |
| Drive | 46 Vpp in tests | ±24 V (48 Vpp) | Equivalent |
| Switch, amplifier | MD0100, AD8331 | same parts | Transfers; both gains are in range |
| Burst | 4–10 periods | one bipolar cycle per shot | Firmware change needed |
| ADC | 16 bit at 16 MHz | ADC10065, 10 bit, **20 MHz minimum** | Run at 20 MHz or more |
| Samples per shot | 13,312 | 8,000 maximum | Firmware limit |
| Pulse rate | 727 Hz | 100 Hz maximum for raw frames | Needs on-board batching |
| Memory | 32 MB | RP2040 264 kB, RP2350 520 kB | See below |

pic0rick facts come from its repo: `firmware/hw/u4rk.h`, `acquisition.c`, `pulser.pio`,
`hardware/psram/`, `hardware/adc/datasheets/adc10065.pdf`.

**Can it run 100 echoes × 13k samples?** Not with today's firmware. The hardware could, two ways.
At 20 MHz the same 832 µs window takes 16,640 samples per echo.

| Route | Data per 100 echoes | Assessment |
|---|---|---|
| Keep raw data in internal RAM | 3.33 MB | Impossible |
| A. Raw data to the PSRAM add-on (APS6404L, 8 MB) | 3.33 MB, or 2.08 MB packed | Fits. Needs 24 MB/s average at 727 Hz, or 15 MB/s packed. Quad bus at 75 MHz peaks at 37.5 MB/s before overhead. No driver in the firmware; signal quality over the header untested |
| B. Reduce each echo to 128 complex range gates on the RP2350 | 51 kB | Fits internal RAM. Budget is about 12 cycles per sample per core at 150 MHz: tight, unproven |

Route A keeps raw data for developing algorithms, but USB full speed (about 1 MB/s) needs over 3 s
to unload one set. Route B can run continuously. Suggested order: A to develop and validate, then B.

**Timing must be fixed first in either route.** Doppler compares echoes between shots, so each shot
must start at the same point of the sample clock. Today the pulser and ADC state machines are
enabled by separate software calls, and both use fractional clock dividers if the RP2350 runs at
its default 150 MHz (we found no override). See lesson L-07.
