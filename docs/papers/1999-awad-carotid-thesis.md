---
title: Design of a Wearable Ultrasound Doppler Sensor to Monitor Blood Flow in the Common Carotid Artery
authors: Elie Awad (supervisor H. H. Asada)
doi: none (MIT Master of Science thesis, Mechanical Engineering, June 1999)
source_pdf: 1999-mit-carotid-thesis.pdf
analysed: 2026-12-16
---

# Doppler Necklace: carotid CW array (Awad, MIT, 1999)

**[ours]** marks our calculations and inferences; everything else is the thesis's. Values marked
"read from" a figure are our readings. Page numbers are the same in print and in the PDF.

**This is a thesis on acoustics and signal processing, not on electronics.** It has no schematic,
component values, part numbers or drive voltage. The electronics are a modified commercial unit.

## At a glance

- **Continuous-wave Doppler** at 8.1 MHz. Pulsed was considered and rejected (§4.2).
- Idea: five small crystals across the neck. Try each in turn, keep the one that reads the highest
  speed: it is the one aimed at the centre of the artery. No operator, no beam steering.
- Useful for: how to size the crystals, how far apart to put them, and which flow estimates CW can give.
- Main results: a clear carotid trace on a person, and wider coverage with two emitters than one in
  a water test. The velocity profile method works in simulation and **fails on real data**.
- The complete necklace is never shown: the five-crystal array exists only as a field simulation.

## Medium, depth, speed

| | Intended | Limit at the settings used **[ours]** | Shown: water slit | Shown: tube | Shown: person |
|---|---|---|---|---|---|
| Medium | neck tissue, blood | – | water | not stated | neck, common carotid |
| Sound speed | 1560 m/s in blood (§4.1) | – | not stated | not stated | 1560 m/s assumed |
| Scatterers | red blood cells | – | not stated | not stated | blood |
| Depth | 10 mm to the artery, about 17 mm to its far wall | CW has no depth gate | not stated | not stated | not measured |
| Speed | 1.0 m/s peak (Table 3.1) | 0.027 to 1.36 m/s | not stated | not stated | about 0.65 m/s peak, 0.16–0.25 m/s between beats **[ours]** |
| Shift at 45° **[ours]** | 7.3 kHz | 0.2 to 10 kHz | – | – | 4.6–4.8 kHz peak, read from Fig. 6.9 |

The lower limit is the 200 Hz high-pass filter (2.7 cm/s, §6.3). The upper one is half the 20 kHz
sample rate, assuming one real channel **[ours]**. No reading was compared with a known speed.

## Requirements

| Requirement | Value | Reason |
|---|---|---|
| Works without an operator | automatic aiming | A clinician normally searches for the highest pitch by ear (§4.5) |
| Width covered | 14 mm | Artery diameter, about 7 mm, plus position uncertainty |
| Far edge of the target | about 17 mm deep | 10 mm of tissue plus a 6.7 mm artery (§4.5.3.1) |
| Frequency resolution | 3 % | Sets the crystal height (Eq. 4.11) |
| Error from separate receiver | ≤ 3 % | Sets the maximum spacing of emitter and receiver (§4.5.4) |
| Complexity, power, cost | low | Home use. Rules out pulsed operation, phased arrays and one large crystal |

Why the carotid: shallow, straight, reflects the heart's output, no other major artery close by. The
jugular vein is also in the beam, but flows the other way, so direction sensing separates it (§4.5).

## Hardware

```
Parks 909: oscillator 8.1 MHz ─┬→ amplifier → emitting crystal(s)
                               └→ mixer ← amplifier ← receiving crystal
mixer → broadband audio (tapped here) → 20 kHz sampling, LabVIEW 5.0 → Matlab
      └→ directional filters → zero-crossing detector
```

Reconstructed **[ours]** from §6.1 and Fig. 2.2, which is a generic textbook diagram.

| Function | What is given |
|---|---|
| Electronics | Parks Medical Electronics Model 909 Directional Doppler; 4 MHz (deep) and 8.1 MHz (shallow) |
| Transmit | Continuous sine. Voltage, power, amplifier: not stated |
| Protection | None mentioned; separate emitter and receiver make a switch unnecessary **[ours]** |
| Demodulation | Received signal multiplied by the outgoing one; separate outputs for each flow direction |
| ADC | 20 kHz. Resolution, card, anti-alias filter, number of channels: not stated |
| Crystal switching, control, storage, power | Not described |

### Why continuous wave and no steering

- **CW**: the added hardware of pulsed operation and depth tracking was judged not worth it. Depth
  uncertainty stops mattering, because CW hears the whole path (§4.2, §4.5).
- **One large crystal** (15 mm, used by others): simplest, but wastes power around the artery.
- **Diverging lens**: covering 14 mm from a 5 mm crystal needs a 2.8 mm radius in polystyrene, almost
  a half cylinder. Aluminium allows 6 mm but reflected too much to give any signal (§4.5.2.1).
- **Phased array**: in CW a delay beyond one period means nothing, so steering is limited to
  `sin φ < λ/s` (Eq. 4.8). Even 10° needs a spacing `s` under 1.1 mm. Switching does the job without delays.

## Transducer

| Property | Value |
|---|---|
| Model | Crystals identical to those in the Parks 909 probes |
| Element | Rectangular, **2 mm wide × 5 mm high × 0.23 mm thick** (§4.7, §6.1). Material not stated |
| Arrangement | Proposed: 5 in a row, 1 mm gaps, 14 mm overall. Tested: 1 or 2 emitters in phase, 1 receiver |
| Centre frequency | 8.1 MHz, at resonance; bandwidth not stated |
| High-voltage source | Not stated. Supply is inside the Parks 909; the thesis gives no drive voltage |
| Thickness, backing, matching | Odd number of half wavelengths; air-backed, so the rear wave reflects and adds to the front one (§4.6); no matching layer described |
| Focus and beam | Flat. Simulated beam still about 2 mm wide near 15 mm (Fig. 6.1) |
| Mounting | 45° to the artery; crystals held by a connecting substrate (Fig. 4.5). How the angle is made on flat skin is not shown |
| Coupling | Proposed adhesive: skin-safe, residue-free, acoustically matched and **stiff**, since crystal movement is itself a Doppler signal (§4.7). Not selected or tested |

**Height, 5 mm (along the flow).** Two conditions, the larger wins:
1. Blood crosses the beam in a short time, which blurs the frequency by
   `Δf/f = c·tan θ / (2·D·f0)` (Eq. 4.11), whatever the speed. For 3 % at 45°: D ≥ 3.2 mm.
2. The beam should stay parallel to the far wall of the artery: `D²/(4λ) ≥ 17 mm` (Eq. 4.12) gives D ≥ 3.6 mm.

The 5 mm crystal meets both, and its blur is 1.9 % **[ours]**.

**Width, 2 mm, and gap, 1 mm.** No formula; chosen by simulation. Narrower crystals give a finer
pattern, but it does not last deep enough; wide gaps leave dark strips between beams (§6.2.3).

**Emitter to receiver, at most 5 mm between centres.** `Δf = f0·v·(cos α + cos β)/c` (Eq. 4.13): an
offset receiver sees a different angle. At a 3 mm pitch only the neighbouring crystal qualifies **[ours]**.

## Acquisition and processing

Everything runs offline in Matlab; nothing runs on the device.

| Step | Setting |
|---|---|
| High-pass | 200 Hz (§6.3). Removes wall motion, 10–100 times stronger than blood (§5.3) |
| Spectrum | FFT of 512 points (25.6 ms), overlap 496 points (a step of 0.8 ms **[ours]**) |
| Maximum frequency | The one below which 98 % of the energy above 250 Hz lies |
| Mean frequency | Spectrum centroid, `Σf·P / ΣP` (Eq. 5.2) |
| Profile index `p`, whole vessel lit | `p = 2·Vmean / (Vmax − Vmean)` (Eq. 5.5) |
| Profile index `p`, thin slice lit | `p = Vmean / (Vmax − Vmean)` (§6.4) |
| Wall motion | Separated by its large amplitude; then `dp/dt = E·h·vw / a²` (Eq. 5.29) |

`p` describes the profile `v = V0·(1 − (r/R)^p)`: 2 is parabolic, larger is flatter. In `dp/dt`, `E` is
wall stiffness, `h` wall thickness, `a` artery radius, `vw` wall speed.

**Which estimate to trust.**
- *Maximum* frequency barely depends on how evenly the artery is lit, only on reaching its centre.
  That is why it is used for aiming (§5.1).
- *Mean* frequency is correct only if the whole artery is lit evenly (§5.2).
- *Zero-crossing* rate gives the RMS frequency, not the mean (Eq. 5.3), and is sensitive to noise. For
  parabolic flow it reads 15 % high **[ours]**.

**Correction for uneven lighting (§5.2.3.3).** Assume parabolic flow between heartbeats; any deviation
of the spectrum from flat is then the beam's fault. Fit it with a fifth-order polynomial and divide it out at
other times. This needs no beam measurement.

## Performance

| Test | Result | Condition |
|---|---|---|
| Carotid trace | Five clear beats in 4.5 s, with fixed horizontal noise lines | One recording, one emitter, hand-placed **[ours: implied]** (Fig. 6.9) |
| Two emitters against one | Wider coverage. Above 80 % of peak: about 3.9 mm against 1.7 mm **[ours]**, read from Fig. 6.8 | 1 mm water slit, emitter moved by micrometer |
| Two receivers in parallel | No gain, sometimes worse: echoes arrive out of phase | Same type of bench (§6.2.5) |
| Receiver position | Echo **not** equal in all directions, against the theory used in §4.5.4 | May come from the channel walls |
| Profile, simple method | Mean speed up to 30 % too high for parabolic flow | Simulation (§6.4) |
| Profile, corrected | Error in `p` about −6 to +4 %, against −22 to −27 % uncorrected | Simulation only, read from Fig. 6.11 |
| Profile, corrected, real tube flow | **Failed**: gave `p` < 2 where it should exceed 2 | Blamed on spectral blur |
| Wall speed | Peak about 19 mm/s against 7 mm/s estimated | One reading; the estimate uses literature values (Fig. 6.14) |

## Checks **[ours]**

- These recompute correctly: crystal heights (3.2 and 3.6 mm), steering spacing, lens radii, 14 mm array
  width, 200 Hz = 2.7 cm/s, optimum frequency 90/14 = 6.4 MHz, and 5 mm offset = 2.9 % error.
- The 3.6 mm height uses the **vertical** depth. Along a 45° beam the far wall is at 24 mm, which needs
  4.3 mm. The 5 mm crystal (33 mm parallel zone) still passes.
- The 30 % error has a simple cause: a narrow beam through the centre sees a slice, whose mean is 2/3
  of the peak instead of 1/2 for the whole tube. That alone is +33 %, and +12 % at `p` = 7.
- FFT window against blur: above about 0.28 m/s, crossing the beam (5 mm) takes less time than the
  25.6 ms window, so a longer window does not sharpen systole.
- Two emitters gain little at half height (about 7 mm against 6 mm), and the plot shows a *frequency*
  output, not signal strength.
- **Safety: do not reuse the 310 W/cm² figure (§4.5.2.3).** To our knowledge it is the old FDA limit
  for the *peak of a pulse*. For CW the time-averaged limit applies, 0.72 W/cm² for peripheral
  vessels. The quoted 0.4 W/cm² probe is then close to the limit, not far below it. Check the
  current FDA guidance before any use on people.
- Carotid pulse propagation of 0.6–1.1 m/s (§3.1.2) looks about ten times too low: wall data of
  Table 3.1, with stiffness read as 10⁵ N/m², give about 6 m/s. Its 10⁶ heading also looks wrong.
- Fig. 6.10 shows three pulses in 0.25 s; the same data in Fig. 6.9 has beats about 0.9 s apart.
- Not stated: drive, acoustic output, noise, leakage, crystal material, subjects, tube test details,
  who or what switches the crystals.

## For pic0rick **[ours]**

| Design choice | Consequence |
|---|---|
| CW, separate crystals | Needs an add-on: own oscillator, mixers and audio ADC. pic0rick's pulser and switch do not help (L-20, L-21). Two mixers, to reject the jugular vein (L-22) |
| Crystal sizing rules | Transfer fully, also to pulsed. Eq. 4.11 shows blur a longer record cannot remove, which limits L-04 |
| Several crystals, pick the best | Transfers well to a pulsed design with a low-cost selector: scan, keep the highest speed. One crystal then also receives, so the 5 mm rule disappears |
| 8.1 MHz | Pulsed at 20 MHz sampling leaves only 2.5 samples per cycle. Shot timing is twice as strict as at 4 MHz: 2.9° per ns (L-07) |
| Pulsed at this target | 1 m/s at 45° needs at least 14.7 kHz pulse rate. Depth allows 31 kHz for a 25 mm path, but today's firmware gives 100 Hz |

**Takeaway.** Copy the sizing method and the "highest speed wins" aiming. Trust maximum speed first;
treat mean flow and profile from CW as unproven. For a circuit to copy, see `2022-water-velocity-cw.md`
or `1991-jaffe-diy.md`.
