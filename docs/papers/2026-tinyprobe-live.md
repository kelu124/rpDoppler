---
title: Open-Source Live-Reconfigurable Multi-Mode Wearable Ultrasound
authors: C. Hirschi, F. Villani, L. Benini, A. Cossettini
doi: arXiv:2610.01602v1
source_pdf: 2026-tinyprobe-live.pdf
analysed: 2026-12-16
---

# TinyProbe live reconfiguration (Hirschi et al., 2026)

arXiv preprint, four pages. It covers the control software; the hardware is described in two earlier
papers (its refs. 10 and 11) that we have not read. **[ours]** marks our calculations and inferences;
everything else is the paper's. Where we needed a sound speed we took 1540 m/s.

## At a glance

- **Pulsed-wave Doppler** alternated with wall-echo (A-mode) shots on a 32-channel wearable probe.
  Not continuous wave.
- Novelty: switching between modes quickly. Only changed registers are written, and the switching loop
  runs on the probe's microcontroller instead of the host PC.
- Main result: switching time falls from 30.2 ms to 3.1 ms, so 75-pulse Doppler blocks repeat at 16.0 Hz.
- **No Doppler processing runs on the device.** Raw echoes go over Wi-Fi and are processed offline.

## Medium, depth, speed

| | Intended use | Limit at the settings used **[ours]** | Shown: artery phantom |
|---|---|---|---|
| Medium | Blood in arteries, worn on the body | – | Blood-mimicking fluid (GAMPT VK-50140) in silicone (EcoFlex 30) |
| Sound speed | Not stated | 1540 m/s assumed | "Assumed", value not stated |
| Scatterers | Blood cells **[ours]** | – | Not stated |
| Depth | "Deep tissue", no figure | 0.54 m from the pulse rate; the data link limits it first | 6 mm channel, 12 mm below the surface |
| Speed | Arterial, no figure | 0.24 m/s along the beam; 1.41 m/s along the flow at 80° | 0.7 m/s set peak at 60 beats/min |

Demonstrated on a phantom only. The measured speed is not compared numerically with the pump.

## Requirements

| Requirement | Value | Reason |
|---|---|---|
| Doppler pulse rate | kHz range; 1430 Hz used | Arterial flow speeds (§I) |
| Receive channels in Doppler | Few; 2 used | Wireless throughput at that pulse rate (§I) |
| Receive channels for structure | 16 | Vessel geometry; can run at a lower rate (§I) |
| Switching time | As short as possible | Each switch is a gap in the flow signal (§I) |
| Switching jitter | Low | Network exchanges vary (§III-A) |

## Hardware

| Function | Part | Notes |
|---|---|---|
| Pulser | TX7332 | 32 channels; stores delay and pattern profiles that can be pre-loaded |
| High voltage | Not stated | |
| Receive front end and ADC | AFE5832LP | Output over LVDS. Sample rate, bits and gain not stated |
| FPGA | Part not stated | Owns shot timing, capture and buffering; routes the SPI control bus |
| Microcontroller | SiWG917, Wi-Fi 6 | Configures parts over SPI, relays data from FPGA to Wi-Fi |
| Data link | UDP, up to 35.7 Mbit/s | Figure quoted from ref. 11 |
| Control link | TCP, separate from data | Remote calls with a status for each |
| Power, size, battery | Not stated | |

**Design logic.** Three levels, each with its own timing: the FPGA times shots, the microcontroller
times blocks of shots, the PC only plans. The slow, irregular link stays out of both loops.

Sample path: front end → FPGA buffer → SPI → microcontroller → Wi-Fi → PC.

## Transducer

| Property | Value |
|---|---|
| Model | LA-2.25-32, Vermon; two used |
| Arrangement | Linear arrays, 32 elements each; the central 16 of each are wired to separate probe channels |
| Centre frequency | 2.25 MHz; bandwidth not stated |
| High-voltage source | Not stated. Pulser is TX7332 |
| Drive | Voltage and number of cycles not stated |
| Element size, pitch, material, focus, matching | Not stated |
| Doppler array | Along the vessel. 16 elements transmit a plane wave steered 10°; 2 central elements receive |
| Structure array | Across the vessel. 16 transmit straight down, 16 receive |
| Angle to the flow | About 80° **[ours: 90° − 10° steering, vessel parallel to the surface]** |
| Coupling | On the phantom surface; couplant not stated |

## Acquisition and processing

| Setting | Doppler | Structure |
|---|---|---|
| Pulse rate | 1430 Hz | One shot, 4 ms slot |
| Shots per block | 25, 50, 75 or 100 | 1 |
| Receive channels | 2 | 16 |
| Samples per shot, sample rate | Not stated | Not stated |

Doppler chain, offline on the PC (§II-E):
1. Hilbert transform, then demodulate at the transmit frequency.
2. Remove clutter per channel: subtract the mean, then remove the strongest singular component.
3. Rank channel-and-depth gates by directional Doppler energy against near-zero clutter; keep the best.
4. Average the samples in that gate into one complex value per shot.
5. High-pass at 20 Hz; spectra over 64 shots, Hann window, 75 % overlap.
6. `v = fd·c / (2·f0·cos θ)`.

No decimation takes place before the link.

Switching method (§II-B to II-D):
- The host keeps a copy of every register and sends only those that change, grouped by chip.
- Pulser profiles for all modes are loaded at setup; a switch just selects one.
- The sequence is computed once, then looped by the microcontroller.

| Data budget at 35.7 Mbit/s and 1430 Hz **[ours]** | Value |
|---|---|
| Bytes available per shot, continuous | 3.1 kB |
| Samples per shot and channel, 2 channels, 16 bit | at most 780 |
| For comparison: 128 complex gates, 2 × 16 bit | 512 bytes per shot, 5.9 Mbit/s |

## Performance

| Backend (75-shot blocks) | Time per switch | Cycle rate |
|---|---|---|
| Full reconfiguration | 30.20 ± 8.54 ms | 8.55 Hz |
| Host runs the loop | 11.62 ± 7.32 ms | 12.54 Hz |
| Microcontroller runs the loop | 3.08 ± 0.02 ms | 15.96 Hz |
| No switching time | 0 | 17.7 Hz |

Doppler spectrum and vessel diameter were recorded together for about 5 s (Fig. 4). Shortfall: no
accuracy figure for speed or diameter. The authors say what remains of the switching time is mostly
on the device.

## Checks **[ours]**

- Cycle rates, switching times and percentages all recompute from `T = N/fPR + 4 ms + 2 × switch`.
- With the fastest backend Doppler is active 84 % of the time at 75 shots, 63 % at 25 shots.
- "Without visible gaps" refers to the plot. Each cycle still has about 10 ms without Doppler shots, and a
  64-shot window fits only once in a 75-shot block. How spectra cross the gaps is not stated.
- At 80° a 64-shot bin is 44 mm/s, and the 20 Hz high-pass hides flow slower than about 39 mm/s.
- At 80° each degree of angle error changes the speed by about 10 %.
- Table I calls the ± column "variance"; its unit (ms) says standard deviation. Only 7 cycles were used.
- The diameter trace reads about 6.3–6.7 mm against a nominal 6 mm; the paper does not comment.
- Not stated: sample rate, samples per shot, high voltage, burst length, gain, power.

## For pic0rick **[ours]**

| | TinyProbe | pic0rick | Consequence |
|---|---|---|---|
| Channels | 32, integrated front end | one | Array steering does not transfer; a single tilted transducer replaces it |
| Timing | FPGA | PIO state machines | Same role; must be one hardware-timed chain (L-07) |
| Link | 35.7 Mbit/s Wi-Fi | USB full speed, about 1 MB/s | Raw streaming needs over 4 times more than we have |
| Pulse rate | 1430 Hz | 100 Hz maximum for raw frames | On-board batching or reduction needed |

- **Reduce on board and the link problem disappears.** 128 complex gates at 1430 Hz is 0.73 MB/s, which is
  near the USB limit; at 727 Hz it is 0.37 MB/s, comfortable. Send fewer gates at higher pulse rates.
- **Run the shot and block loop on the board, never from the PC.** Host scheduling spread switching by
  ±7.32 ms; on-device by ±0.02 ms. Doppler needs far better still between shots, hence hardware timing.
- Pre-load all settings (burst, gain curve, gate table) and switch by selecting one.
- Doppler bursts can be mixed with occasional full raw echoes to locate walls and check the gates.
- The paper is **no evidence** for on-device processing: its microcontroller only moves data and settings.
