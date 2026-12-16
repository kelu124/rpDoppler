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

### L-15 Beam angle: formula and sensitivity [paper + ours]
When the beam is at angle `θ` to the flow: `v = c·fD / (2·fe·cos θ)`. An angle error costs
`δv/v = tan θ · δθ`: about 3 % per degree at 60° and 6.5 % at 75°. Fix the angle mechanically, and
stay well below 75°. If only relative change matters, a constant angle error cancels.
Sources: `2022-water-velocity-cw.md`, Eq. 2; `2021-kenny-flopatch-cw.md` (5° off at 60° is about
15 %); `2014-hf-multigate.md` (75° design).

## Reducing data on the device

### L-16 Demodulate, then sum over the gate [paper + ours]
Multiply by sine and cosine at `fe`, then sum over each gate: one complex value per gate and shot.
Make the gate a whole number of half carrier periods so the unwanted product cancels: `2·fe·R/fs`
an integer, with `R` samples per gate. At 20 MHz and 2 MHz, 40 samples is 1.5 mm in water.
The transcranial system does this for 100 gates in an FPGA; the neckband sums a single weighted
gate. **No paper so far shows a microcontroller doing it**; that remains ours to prove.
Sources: `2016-tcd-system.md`, §3.1; `2019-carotid-neckband.md`, §2.1.

### L-17 Capture only the depth you need [ours]
Samples scale with the window, not the maximum depth. A 10–30 mm window at 20 MHz is about 520
samples, so 128 shots take 133 kB and fit in the RP2350's 520 kB without PSRAM. At 4 kHz that
leaves about 72 cycles per sample per core, against 12 for the 0.6 m IUP case.
**A shallow target is a far easier first demonstration.**
Source: example window from `2019-carotid-neckband.md`.

### L-18 Estimating speed from the spectrum [paper]
Find the spectrum peak, then take the centroid over ±12 of 128 bins around it: 3.2 % variability
against 6.8 % for the peak alone, usable down to −15 dB signal-to-noise (simulation). An
alternative to the autocorrelation of L-11, at the cost of an FFT per gate.
Source: `2020-ricci-freq-estimator.md`, Eq. 9, Table 1.

### L-25 Run the shot sequence on the board, not the host [paper + ours]
TinyProbe switches between Doppler and imaging in 3.08 ± 0.02 ms when its own microcontroller does
it, against 11.62 ± 7.32 ms from the PC. The variation matters as much as the delay. Load settings
in advance and write only the registers that change. Interleaving other shots also interrupts the
Doppler series: 75-shot blocks keep it active about 84 % of the time, 25-shot blocks 63 % [ours].
Source: `2026-tinyprobe-live.md`, Table I, §II.

## Power supplies

### L-19 Lock switching converters to the pulse rate [paper + ours]
A supply harmonic `f` inside the receive band shows up as false flow at `f mod fPR`, at every depth.
Example: 4 MHz with a 142.86 µs pulse interval appears at 3080 Hz.
Cure: an exact whole number of switching periods per pulse interval, `Fsw = K·fPR`. The noise then
lands at zero Doppler, where the clutter filter removes it.
**Spread spectrum alone does not cure it**; it also needs its modulation locked to the pulses.
The converter must share the pulse clock: free-running parts drift too much [ours].
The paper tested low-voltage regulators; applying this to the high-voltage source is ours.
Source: `2019-ricci-smps-noise.md`, §5.1, Eqs. 18 and 21.

## Continuous wave

### L-20 Continuous or pulsed [ours]
| | Continuous | Pulsed |
|---|---|---|
| Depth | None | Yes, by gate |
| Speed limit | Audio sample rate only | L-02 |
| High voltage | Not needed in the two designs that state it | 40–48 Vpp typical |
| Elements | Two, isolated | One |
| Data rate | Kilohertz | Megahertz before reduction |
| Hard part | Leakage | Shot timing, memory |

Sources: `2022-water-velocity-cw.md`, `2021-kenny-flopatch-cw.md`, `1991-jaffe-diy.md`,
`2026-schierling-iup.md`.

### L-21 One oscillator for transmitter and mixer [paper + ours]
Leakage and still echoes then land at zero frequency and can be filtered out. High-pass
**before** the main gain, so they do not use up the ADC's range.
Sources: `2022-water-velocity-cw.md`, §2.1.1; `2021-kenny-flopatch-cw.md`, Fig. 3a.

### L-22 Direction needs two channels [paper]
A single mixer or envelope detector cannot tell towards from away. Two mixers fed 90° apart can.
Sources: `2022-water-velocity-cw.md`, §2.1.1; seen as a limitation in `1991-jaffe-diy.md`.

## Testing

### L-23 Validation ladder [ours]
Synthetic data in software → electrical injection into the receiver → acoustic injection → string
phantom → flow phantom → real use. Injecting zero speed measures the timing floor of L-07. About
10 scatterers per sample volume make a realistic synthetic echo [paper]. Injection does not test
the pulser, the high voltage or recovery after the pulse.
Sources: `2021-ricci-emulator.md`; string phantoms in `2021-kenny-flopatch-cw.md`,
`2019-carotid-neckband.md`.

### L-24 Building a transducer [paper + ours]
Air behind the crystal sends energy forwards; a thin front layer of intermediate impedance
improves transfer, ideally `√(Z1·Z2)`, about 6.7 MRayl from PZT to tissue. Air backing suits CW;
pulsed work needs damping to keep the pulse short.
Source: `1991-jaffe-diy.md`.
