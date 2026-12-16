---
title: A Low-Cost, Low-Power Water Velocity Sensor Utilizing Acoustic Doppler Measurement
authors: S. Catsamas, B. Shi, B. Deletic, M. Wang, D. T. McCarthy
doi: 10.3390/s22197451
source_pdf: 2022-water-velocity-cw.pdf
analysed: 2026-12-16
---

# BoSL velocity sensor: 1 MHz CW Doppler for drains and creeks (Catsamas et al., 2022)

**[ours]** marks our calculations and inferences; everything else is the paper's. Component values
come from the circuit diagram (Fig. 3).

## At a glance

- **Continuous-wave Doppler**: one element transmits all the time, a second one listens.
- Five active chips, 5 V only, no high voltage, under 50 USD. Design files and firmware are open.
- One mixer, so **no flow direction**. One velocity per reading, with no depth information.
- Main result: eight weeks in a creek beside a commercial probe. RMS error 17–29 % from 400 to
  1200 mm/s; not useful below 250 mm/s.

## Medium, depth, speed

| | Intended | Limit at the settings used | Shown (creek trial) |
|---|---|---|---|
| Medium | stormwater, wastewater, surface water | – | Dandenong Creek, Australia |
| Sound speed | 1480 m/s at 20 °C | no temperature correction | not measured |
| Scatterers | particles and impurities in the water | – | natural, not characterised |
| Depth | mean over the flow depth | CW cannot resolve depth | water about 0.3 to 2.8 m deep (Fig. 9) |
| Speed | no numeric target; storm drains and sewers | 1200 mm/s (§2.1.2); 250 mm/s useful minimum (§3.2) | about 0–1200 mm/s |

The sensed range along the beam is not stated. A flume test at 100–400 mm/s guided the design, but
its results are not reported.

## Requirements

| Requirement | Value | Reason |
|---|---|---|
| Cost | low; reached < 50 USD | Many sites; commercial sensors cost thousands |
| Supply | 5 V | Works with ordinary 5 V microcontroller loggers (§2.1.1) |
| Power | battery life of months | Remote sites without maintenance |
| Moving parts | none | Pinwheels clog with debris |
| Direction sensing | not needed | Target flows go one way, so the second mixer channel was dropped |
| Build | common parts, Arduino-compatible | Users should be able to modify it. CW was chosen for the same simplicity (§2.1) |

## Hardware

```
MAX7375 1 MHz square → RC → RC ─┬→ OPA2830 buffer → OPA2830 ×13 → transmit element
                                └→ SA612AD oscillator input
receive element → 2 × 100 nF → SA612AD mixer → 11 kHz RC → MAX11613 ADC → ATmega328P
```

| Function | Part and values | Notes |
|---|---|---|
| Oscillator | MAX7375, 1 MHz, 5 Vpp square wave | Cheaper than a sine generator. **Feeds both transmitter and mixer** |
| Sine shaping | 3.3 kΩ/330 pF then 1 kΩ/330 pF: 150 and 480 kHz | Removes harmonics and cuts the level for the mixer; 6 % distortion |
| Transmit amplifier | OPA2830 dual op amp: buffer, then gain 1 + 12 k/1 k | 4 Vpp, 5 % distortion, AC-coupled, biased at mid-supply |
| Protection | none | Separate elements, so no transmit/receive switch |
| Receive amplifier | **none** | The element goes to the mixer through 100 nF on each leg |
| Mixer | SA612AD, Gilbert cell, balanced input and output | 6 dB gain claimed, see Checks |
| Audio filter | 330 Ω + 330 Ω with 22 nF across: 11 kHz | Removes the 2 MHz product |
| ADC | MAX11613, 12 bit, differential, 11 kHz, I2C | No bias network needed. The paper credits it with 3 dB more signal |
| ADC reference | 5 V divided by 10 k/1 k = 0.45 V **[ours]** | Acts as gain: about 0.11 mV per count **[ours]** |
| Control and processing | ATmega328P at 8 MHz | STM32L412 suggested for lower power and more speed |
| Power switching | Oscillator, mixer, amplifier and reference fed from MCU pins (VCLOCK, VMIX, VAMP, VREF) | Analog part is off in sleep |
| Link | serial, 9600 baud, plus wake and reset lines | Works over 20 m of CAT5 |
| Housing | 3D-printed PET-G, potted | 75 × 44 × 25 mm |

**How it demodulates.** Echo at `f + Δf` times the oscillator at `f` gives `Δf` and about `2f`. The
RC filter keeps `Δf`, an audio tone. A real mixer output only gives `|Δf|`, so the sign is lost.
Two mixers with oscillators 90° apart (quadrature) would recover it, at the cost of a second channel.

**Leakage [ours].** The paper does not discuss direct coupling from transmitter to receiver. At
exactly `f` it mixes to DC, as do still echoes. Since mixer and ADC are DC-coupled, it uses up ADC
range: the sample trace (Fig. 7a) sits several hundred counts below zero. Software removes the
offset. Sharing one oscillator is what keeps the leakage at DC.

## Transducer

| Property | Value |
|---|---|
| Model | SMFM21F1000, two pieces (maker not stated) |
| Arrangement | One transmits, one receives, side by side in the sensor face |
| Centre frequency | 1 MHz resonance, chosen with the oscillator; bandwidth not stated |
| High-voltage source | None needed: 4 Vpp from an OPA2830 on 5 V. Commercial units use 12 V or more; acoustic power goes as voltage squared (§2.1.1) |
| Diameter | 12.95 mm |
| Beam | Not stated. L-03 gives about 8° to the first null **[ours]** |
| Angle | 30° above horizontal, facing upstream: samples more of the depth than a horizontal beam |
| Coupling | Direct to water, element faces exposed |
| Material, matching, backing, focus, impedance | Not stated |

## Acquisition and processing

| Setting | Value |
|---|---|
| Block | 256 samples at 11 kHz |
| Averaging | 8 power spectra per reading |
| Frequency bin **[ours]** | 43 Hz, or 37 mm/s of flow |
| Calibration | ≥ 2000 blocks in still water, **for each sensor** |
| Reading time | 4 s, of which 3.5 s is computing |

Steps, all written for the ATmega328P (§2.1.6):
1. Subtract the mean (removes DC and leakage).
2. FFT, keep 128 bins; sum power over 8 blocks; square root; natural logarithm.
3. Subtract the still-water spectrum ("whitening").
4. Convolve with a Gaussian derivative, sigma 2 bins. Discard bins 0–2 and above 64.
5. Take the highest-frequency strong **falling edge**. Its mean frequency gives the speed (Eq. 2),
   its height the signal strength.

The edge worked better than the usual mean frequency in flume tests. For the creek trial, spectra
were logged and the algorithm was run **externally**, while it was still being tuned (§2.2.3).

## Performance

| HACH probe speed (mm/s) | RMS error | Mean error |
|---|---|---|
| 0–200 | 65 % | +30 % |
| 200–400 | 43 % | −23 % |
| 400–600 | 29 % | −3 % |
| 600–800 | 23 % | +10 % |
| 800–1000 | 17 % | +1 % |
| 1000–1200 | 20 % | −11 % (70 points only) |

- Fit against the probe: slope 0.94, offset 22 mm/s, R² 0.78. 17 % of points read far too low.
- Weak readings above 250 mm/s were removed first. The reference itself is uncertain: under 3 %
  claimed, but ±100 mm/s in field studies.
- Power: 27 mA measuring, 12.8 mA active, 100 µA asleep. Ten readings an hour average 2 mW, or
  3.5 Ah a year. 0.6 J per reading.

## Checks **[ours]**

- Filter corners, drive level (4.2 Vpp computed) and the yearly charge (3.5 Ah) recompute.
- **The speed ceiling does not follow from the stated settings.** 1200 mm/s is a shift of 1404 Hz.
  Bin 64 at 11 kHz is 2750 Hz, or 2350 mm/s: twice as much. The plotted floor (about 70 mm/s) also
  lies below bin 3 (110 mm/s). Both fit a real sample rate near 5.5 kHz. Check the firmware.
- The 11 kHz filter is only 1 dB down at the 5.5 kHz Nyquist limit. It removes the 2 MHz product
  (−45 dB) but lets noise between 5.5 and 11 kHz fold back.
- To verify in datasheets (not done): SA612 output resistance, which would lower the 11 kHz corner;
  its gain, which we recall as well above 6 dB; whether MAX11613 accepts a 0.45 V reference.
- The text says "high SNR" twice where it seems to mean low. Differential sensing doubles amplitude
  (6 dB); 3 dB is the signal-to-noise gain.
- Not stated: noise floor, leakage level, sensing range, cost breakdown.

## For pic0rick **[ours]**

| Item | Consequence |
|---|---|
| Two elements, no switch | pic0rick's single pulse-echo channel is not a CW transmitter. Add a second element and a small driver |
| 4 Vpp drive | No ±24 V needed. An op amp or logic buffer is enough for short range |
| Mixer before ADC | Turns a 1 MHz problem into an 11 kS/s one, which any RP2040 can handle. Add-on board: oscillator, mixer, filter, slow ADC |
| Direct sampling instead | At 20 MHz (L-10) the RP2350 has 7.5 cycles per sample per core. Unproven, and leakage must fit in 10 bits (L-08) |
| One mixer | Build two in quadrature if direction matters |
| What to improve | Low-noise amplifier before the mixer, AC coupling after it, a filter corner well below half the sample rate |

L-01 and L-02 do not limit CW: the speed ceiling is set by the audio sample rate. The price is no
depth selection.
