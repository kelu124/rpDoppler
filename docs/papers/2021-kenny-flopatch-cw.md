---
title: A novel, hands-free ultrasound patch for continuous monitoring of quantitative Doppler in the carotid artery
authors: J-É. S. Kenny, C. E. Munding, J. K. Eibl, A. M. Eibl, B. F. Long, A. Boyes, J. Yin, P. Verrecchia, M. Parrotta, R. Gatzke, P. A. Magnin, P. N. Burns, F. S. Foster, C. E. M. Demore
doi: 10.1038/s41598-021-87116-y
source_pdf: 2021-kenny-flopatch-cw.pdf
analysed: 2026-12-16
---

# Carotid CW Doppler patch (Kenny et al., 2021)

**[ours]** marks our calculations and inferences; everything else is the paper's. This is a medical
validation paper: it gives the block diagram and acoustic design, but **no part numbers**. Most
authors are affiliated with the manufacturer, Flosonics Medical.

## At a glance

- **Continuous-wave Doppler** at 4 MHz: one element transmits, one receives.
- Novelty: a beam much wider than the artery, so the patch works without careful aiming, and an
  adhesive that keeps its angle fixed.
- Main result: mean speed error 3.9 % on a moving string and 6.7 % on a flow phantom, falling to
  1.3 % and 1.1 % after fitting the angle. All 22 first-time users found the signal.

## Medium, depth, speed

| | Intended | Shown: string | Shown: flow phantom | Shown: people |
|---|---|---|---|---|
| Medium | neck tissue and blood | water tank | tissue-mimicking phantom | one volunteer, one patient |
| Scatterers | red blood cells **[ours]** | nylon string | blood-mimicking fluid | blood |
| Depth | superficial carotid, drawn at 2 cm (Fig. 3b) | not stated | 1.5 cm above a 6 mm channel | not stated |
| Speed | carotid flow, no limit stated | 30–110 cm/s | 30–110 cm/s maximum flow speed | peaks near 100 cm/s (Fig. 5) |
| Shift at 60° **[ours]** | 3.9 kHz at 150 cm/s | 0.8–2.9 kHz | same | about 2.6 kHz |

Sound speed is not stated; we use 1540 m/s. CW has no depth gate: all that moves where the two
beams overlap contributes. There is no pulse rate, hence no aliasing from one (L-02).

## Requirements

| Requirement | Value | Reason |
|---|---|---|
| Placement without training | beam 3–4 × artery width | Conventional Doppler needs a skilled operator |
| Even illumination of the vessel | ±0.7 dB over the active width | Uneven beams bias the speed spectrum |
| Constant angle | about 60°, fixed by wedge and adhesive | 5° error at 60° gives about 15 % speed error |
| Continuous recording | many heartbeats | 1–3 beats are confused by breathing |
| Accuracy that matters | **change** in speed, not absolute | A fixed angle error cancels in a ratio |

## Hardware

Signal path (Fig. 3a):

```
clock ─┬→ transmit amplifier → transmit element
       └→ quadrature demodulator ← low-noise receiver ← receive element
                 └→ high-pass filter → audio amplifier → speaker / capture
```

| Function | What is given |
|---|---|
| Clock | One generator feeds both transmitter and demodulator |
| Transmit | Amplifier; part, power and voltage not stated |
| Protection | No switch shown: separate elements make it unnecessary **[ours]** |
| Receive | Low-noise receiver, then quadrature demodulator. Gain and noise not stated |
| High-pass filter | After the demodulator. Cutoff not stated |
| Audio amplifier | Drives a speaker and an external capture output |
| ADC | Not stated |
| Wireless, battery | Links to a tablet, protocol not stated; more than 180 min of continuous use |
| Mechanics | Angled wedge, gasket, board, battery, case, silicone sleeve (Fig. 3d) |

**Why this order [ours].** Leakage from the neighbouring transmitter and echoes from still tissue
arrive at the transmit frequency, so the demodulator moves them to DC. Moving artery walls land
just above DC. The high-pass filter removes both *before* the audio gain, so amplifier and converter
only need to handle the weak blood signal. The paper gives the diagram but not this reasoning.

**Direction.** A quadrature demodulator can separate flow towards and away from the probe. The paper
shows one output line and positive speeds only, and never reports direction.

## Transducer

| Property | Value |
|---|---|
| Model | Custom or unnamed, Flosonics Medical |
| Arrangement | Two long elements side by side: one transmits, one receives |
| Centre frequency | 4 MHz; bandwidth not stated |
| High-voltage source | Not stated; the diagram shows only a "transmit amplifier" and a battery |
| Aperture | About 23 mm along the long side; short side not stated |
| Beam | Unfocused. About 23 mm wide, ±0.7 dB over the active region at 1 cm; stays wide to 4 cm (Fig. 3b) |
| Mounting | In a wedge setting about 60° to the flow |
| Coupling | Ultrasound gel under the wedge; 3M medical adhesive straps, wearable over 24 h |
| Element material, matching, backing, impedance | Not stated |

**Why wide and unfocused.** It is easy to place, lights the vessel evenly and spreads the energy, so
heating is lower. The cost is signal-to-noise: the receiver hears the whole field, and only a small
part of it is blood. The paper accepts this because the carotid is shallow.

**[ours]** The beam stays parallel because the target is deep inside the near field, which for a
23 mm aperture extends to about `D²·f / (4c)` = 340 mm. Under that condition beam width is simply
aperture width.

## Acquisition and processing

| Setting | Value |
|---|---|
| Spectrum interval | 12.8 ms (78 per second **[ours]**) |
| Speed | Eq. 1, `v = c·Δf / (2·f0·cos θ)`, assuming 60° |
| Maximum-speed trace | Automatic, based on Steinman et al.; run after recording, not live |
| Output | Area under the trace per beat ("velocity time integral"), pulse rate |
| Where | Tablet application; the Doppler sound helps placement |
| String tests | 2 s averaged spectrum, Gaussian fit, peak taken |

Audio sample rate, FFT length and window are not stated.

## Performance

| Measure | String | Flow phantom |
|---|---|---|
| Absolute error at 60°, maximum / mean | 5.1 % / 3.9 % | 10 % / 6.7 % |
| After angle fit, maximum / mean | 2.9 % / 1.3 % (61°) | 3.3 % / 1.1 % (62°) |
| Relative change, mean error | 4.1 % | 6.0 % |
| Relative change, worst case | 6.4 % | 28.8 % (small 18 % change) |

- Leg-raise test: carotid and aortic readings both rose 30–40 %. One healthy person, hand-traced,
  with a version cabled to external electronics.
- Automatic tracing on the heart-failure patient was judged visually.
- Usability: 22 of 22 users got a clear signal, on three volunteers.

## Checks **[ours]**

- Angle sensitivity recomputes: 55° or 65° instead of 60° changes speed by 15–18 %. One degree is
  3.1 %, two degrees 6.5 %. So a 1–2° fit explains nearly all of the mean error.
- That fit used the same data it then improved. The corrected figures are therefore not
  independent; quote 3.9 % and 6.7 %.
- The worst relative errors divide by the *measured* change: 14.3 against 18.4 gives 28.8 % that way
  and 22 % the usual way.
- The text places the largest string error at 110 cm/s. In Fig. 4a that point is only about 1 % off,
  and the 30 cm/s point about 5 %. The speeds may be swapped.
- Not stated: acoustic output, noise, leakage, filter cutoffs, size, weight, cost, lowest
  measurable speed.

## For pic0rick **[ours]**

| Design choice | Consequence |
|---|---|
| CW with two elements | Needs an add-on with its own transmitter; pic0rick's pulser and switch do not help |
| Demodulate, high-pass, then gain | Best order for a low-resolution ADC: 10 bits would otherwise hold leakage plus blood (L-08) |
| Audio output | Shift stays below 4 kHz at 150 cm/s. Two 10–16 kS/s channels carry I and Q; an RP2040 can do the FFT |
| Wide aperture, fixed wedge | Transfers directly, also to a pulsed design |
| Speaker output | Cheap and useful for finding the vessel; worth having on a first prototype |

Copy the architecture and acoustics, not the circuit: nothing here is detailed enough to rebuild.
The component-level CW example is `2022-water-velocity-cw.md`.
