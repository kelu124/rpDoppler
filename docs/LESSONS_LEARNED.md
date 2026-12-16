# Lessons learned

Formulas and reasoning for specifying the device. Every paper analysis adds to or extends this
list. **[paper]** is stated by the source; **[ours]** is our derivation and needs its own check.

Symbols: `c` sound speed, `d` depth, `v` speed along the beam, `fe` emission frequency,
`fPR` pulse repetition frequency, `fs` sample rate, `N` echoes per profile, `D` transducer
diameter, `B` bytes per sample.

## Choosing the measurement

### L-01 Depth limits the pulse rate [paper]
`fPR ≤ c / (2d)`: the last useful echo must return before the next pulse.
Example: 1 m of sodium (2500 m/s) allows 1250 Hz.
Source: `2026-schierling-iup.md`, Eq. 1.

### L-02 Pulse rate limits the speed [paper]
`vmax = c·fPR / (4·fe)`: beyond ±π phase shift between echoes, the speed reads wrong (aliasing).
Combined with L-01: `fe ≤ c² / (8·d·vmax)`.
**Fix medium, depth and speed first; they set the highest usable frequency.**
Example: water, 0.16 m, 1.94 m/s gives 882 kHz.
Source: `2026-schierling-iup.md`, Eqs. 2–3.

### L-03 Low frequency widens the beam [paper]
`β = arcsin(1.22·c / (fe·D))`. With D = 12 mm in sodium: 50° at 331 kHz, 7.3° at 2 MHz.
A wide beam costs signal, lateral resolution and angular accuracy. This pulls against L-02, so
frequency should be adjustable and the transducer as large as space allows.
Source: `2026-schierling-iup.md`, Eq. 4.

### L-04 Speed resolution comes from observation time [ours]
One Doppler spectrum bin is `Δv = c·fPR / (2·fe·N)`. With 100 echoes at 727 Hz and 2 MHz in water:
2.7 mm/s. Averaged estimators can do better with good signal. More echoes means finer resolution
but a slower profile rate.
Source: settings from `2026-schierling-iup.md`, Table 3.

### L-05 Range resolution: burst against gate [ours]
Burst of `n` periods: `c·n / (2·fe)`. Gate of `m` samples: `m·c / (2·fs)`.
A longer burst gives more signal and a cleaner frequency but blurs depth. At 2 MHz in water,
4 periods is 1.5 mm and 10 periods is 3.7 mm. A gate shorter than the burst adds little.
Source: settings from `2026-schierling-iup.md`, Tables 3–5.

### L-13 The transducer must cover the frequency that L-02 demands [ours]
Usable band is roughly `f0 ± f0·BW/2`. A 2 MHz, 50 % part covers about 1.5–2.5 MHz, so the IUP's
transducer cannot reach the 331 kHz its full-scale target implies. Choose the transducer together
with depth and speed, not afterwards; adjustable electronics do not widen its band.
Source: `2026-schierling-iup.md`, Tables 1 and 3.

### L-14 Coupling and mounting are part of the design [paper]
An intrusive probe disturbs the nearest flow (7 cm in the IUP's channel test). Mounting outside the
wall avoids that but needs a stable couplant: gel with a seal, or grease when hot.
Source: `2026-schierling-iup.md`, §3.4, §4.1.2, §4.2.1.

## Sizing the electronics

### L-06 Data volume, not the analog chain, drives the architecture [paper + ours]
- Samples per echo: `2·d·fs / c`. Per profile: multiply by `N`.
- Peak rate: `fs·B`. Average rate: `N · samples · B / profile interval`.
- The IUP peaks at 32 MB/s and averages 17.7 MB/s.

Buffer at the peak rate, store at the average rate, and check every link against the right one.
Give buses real margin: the IUP reached 55 % of its target because two DMA units shared one memory.
Source: `2026-schierling-iup.md`, Eqs. 5–6, §3.2.

### L-07 Shots must be phase-coherent [ours]
A timing shift `δt` between shots looks like motion: phase error `360°·fe·δt`, speed error
`c·δt·fPR / 2` per echo pair. At 2 MHz and 727 Hz in water, 10 ns is 7.2° or 5.3 mm/s. Random
jitter averages down; drift does not.
**Derive pulser and sample clock from one clock, start them from one hardware event, and use
integer dividers.** The IUP does its timing in an FPGA for this kind of determinism.
Source: `2026-schierling-iup.md`, §3.2 for the FPGA choice.

### L-08 Dynamic range is for clutter [ours]
Static reflections can dwarf particle echoes, and the filter that removes them runs after the ADC.
Both must fit in its range. The IUP chose 16 bit to maximise dynamic range. Whether 10 bit is
enough on pic0rick must be measured; averaging over samples and echoes recovers some noise margin,
but never a clipped signal.
Source: `2026-schierling-iup.md`, §3.1, §4.1.1.

### L-09 Process early to shrink data; keep raw to learn [paper + ours]
The IUP stores raw data because experiments are costly to repeat and algorithms improve. Reducing
each echo to complex range gates cuts a profile from 2.66 MB to 51 kB (128 gates, 100 echoes,
2 × 16 bit), which is what makes a microcontroller plausible. Support both: raw to develop,
reduced to run.
Source: `2026-schierling-iup.md`, §2.2, §2.3.2.

### L-10 Check the ADC's minimum clock [ours]
Pipeline ADCs have one. pic0rick's ADC10065 needs at least 20 MHz (datasheet, fCLK2), so the IUP's
16 MHz cannot be copied.
Source: comparison in `2026-schierling-iup.md`.

## Processing and validation

### L-11 Baseline pulsed Doppler chain [paper]
Subtract the mean echo → bandpass → complex signal (Hilbert) → autocorrelation per gate:
`v = c·fPR / (4π·fe) · arg Σ z[n+1]·z*[n]` (formula is the standard estimator, sign by convention).
Subtracting the mean also removes flow that is truly near zero.
Source: `2026-schierling-iup.md`, §4.1.1.

### L-12 Validate against an independent method, and say what it proves [paper]
Compare the same volume with both methods, over several speeds. The IUP's −2.2 % is agreement
with PIV, not accuracy: sound speed, alignment and beam width all contribute. Note the tested
range too: 0.03–0.07 m/s says little about 2 m/s.
Source: `2026-schierling-iup.md`, §4.1.3.
