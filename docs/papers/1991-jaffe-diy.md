---
title: Build This Doppler-Ultrasound Heart Monitor
authors: Joe Jaffe
doi: none (Radio-Electronics, November 1991, pp. 49 onwards)
source_pdf: DIY-doppler.pdf
analysed: 2026-12-16
---

# DIY Doppler stethoscope (Jaffe, 1991)

Hobby magazine construction article, not peer reviewed; the authors call it educational and not a
medical device. **[ours]** marks our calculations and inferences; the rest is the article's.

## At a glance

- **Continuous wave**, two crystals: one always transmits, one always receives.
- Output is sound in headphones. No direction, no depth, no speed reading.
- Worth studying because it is close to the minimum possible Doppler: four transistors, one diode,
  one audio amplifier, a 9 V battery, under $150 (1991).

## Medium, depth, speed

| | Value |
|---|---|
| Medium | Human body: heart wall, valves, blood in neck and arm arteries |
| Sound speed | Not stated; 1540 m/s assumed below **[ours]** |
| Depth | Not stated. CW gives no depth: everything in the beam overlap is heard together |
| Speed | Not stated. The 50–2000 Hz audio band is 0.017–0.68 m/s along the beam **[ours]** |

## Requirements

Implied rather than listed: safe low power, cheap parts, no special test gear, battery operation.

## Hardware

| Function | Part | Notes |
|---|---|---|
| Oscillator | Q1, 2N3904, tuned transformer T1 | About 2.25 MHz, adjustable, not crystal controlled |
| Power amplifier | Q2, 2N3904, tuned transformer T2 | Low-impedance tap drives the crystal |
| Receive amplifier | Q3 and Q4, 2N3904, tuned T3 and T4 | Two identical narrowband stages, total gain 1000–2000 |
| Detector | D1, 1N4148 | Amplitude (envelope) detector |
| Audio | LM386N | Gain 100 with bass boost, one or two headsets |
| Transmit/receive switch | None | Separate crystals make it unnecessary |
| ADC, processor | None | The ear does the spectral analysis |
| Power | 9 V battery | Transmit section tunes to 1–2 mA |

**How it detects Doppler.** The receiver gets the moving echo plus a steady signal at the transmit
frequency. The two beat together, and the diode recovers the beat, which is the Doppler shift.
The schematic shows no wire feeding the oscillator to the receiver, so the steady signal must come
from leakage and static echoes **[ours]**. In this design leakage is the local oscillator, not a fault.

**What that costs [ours].** An envelope has no sign, so flow towards and away sound the same.
Sensitivity depends on uncontrolled leakage. Direction needs two mixers fed 90° apart.

## Transducer

| Property | Value |
|---|---|
| Elements | Two PZT-5A rectangles (Vernitron or Channel Industries), 1/2 × 1/4 inch, about 1/32 inch thick (12.7 × 6.4 × 0.8 mm) |
| Arrangement | Side by side on one plastic sheet: one transmits, one receives |
| Centre frequency | 2.25 MHz nominal; tuning procedure aims for 2.3 MHz. Bandwidth not stated |
| High-voltage source | None. The transmitter runs directly from the 9 V battery |
| Output | Below 15 mW/cm² at the transducer face |
| Backing | Air, so most energy leaves from the front |
| Front layer | Epoxied to about 1/16 inch acrylic, fibreglass or vinyl, with impedance between crystal and body |
| Focus, beam width | Not stated |
| Angle to the flow | Not fixed; the user aims by ear |
| Coupling | Ultrasound gel, or water or mineral oil |
| Wiring | 36 AWG or finer, silver-bearing solder, as little as possible |

## Acquisition and processing

None digital. Tune T1 and T2 for minimum transmit current, then T3 and T4 for maximum detector
voltage (1–2 V) or, by ear, for loud sound and little hiss.

## Performance

No measurements. The article reports hearing the heart, the carotid and the brachial artery.

## Checks **[ours]**

- Impedances 30, 1.5 and under 0.0005 MRayl (crystal, body, air): the crystal-to-body interface
  reflects about 82 % of the energy; the crystal-to-air one essentially all. This supports the air
  backing and the intermediate front layer. An ideal single layer would be √(30 × 1.5) = 6.7 MRayl.
- 1/32 inch of PZT-5A resonates in thickness near 2.4–2.5 MHz, using a typical 1900–2000 Hz·m
  frequency constant, consistent with 2.25 MHz nominal once loaded.
- The text gives an RF gain of about 2000, the Fig. 2 caption 1000. The text says C3 sets the
  frequency, the Fig. 1 caption C4; C4 sits across the T1 winding, so C4 is the credible one.
- The output figure was not backed by a method. It must not be used as a safety case.

## For pic0rick **[ours]**

- **CW avoids the hardest pulsed problems**: no high voltage, no T/R switch, no shot timing, and
  kilohertz data rates. It gives up depth.
- pic0rick cannot do this unmodified: CW needs a separate receive element, isolated from transmit.
- A modern version: a clock-derived carrier at low voltage, the receive element into a low-noise
  amplifier, a quadrature mixer for direction, and audio-rate sampling of I and Q.
- The two-crystal probe is cheap to build and could serve as a first CW experiment.
- Air-backed, undamped crystals suit CW. They ring too long for good pulsed depth resolution.
