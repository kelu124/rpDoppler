# rpDoppler

An open-hardware ultrasound Doppler design to complement the
[pic0rick](https://github.com/kelu124/pic0rick).

**Status:** literature review, 11 sources analysed. No hardware yet, and the target medium, depth and speed are still open.

## Contents
- [Paper analyses](docs/papers/README.md): how published devices were specified and built
- [Lessons learned](docs/LESSONS_LEARNED.md): formulas and design rationale
- [Transducers](docs/TRANSDUCERS.md): piezos, centre frequency, drive and high-voltage source in each paper
- [Literature log](docs/LITERATURE.md): papers analysed, and papers still to obtain

## Findings so far
- **pic0rick's front end suits pulsed Doppler.** Its pulser, protection switch and receive amplifier
  are the same parts as in a [2026 pulsed recorder](docs/papers/2026-schierling-iup.md), and its
  ±24 V drive is in the range other designs use.
- **What it lacks** is multi-cycle bursts, phase-coherent repeated shots, and a way to handle many
  echoes: either PSRAM, or on-chip reduction to range gates. No paper so far shows that reduction on
  a microcontroller.
- **A shallow target (10–30 mm) is the easier first step.** 128 shots should fit in the RP2350's own
  memory.
- **Continuous wave is the simpler alternative** if depth is not needed: no high voltage and
  audio-rate data, but two transducers and a separate receive path.
- **Switching supplies can look like flow.** Converters should be locked to the pulse rate.
- **Medium, depth and speed come first**, because together they cap the usable frequency.

These are conclusions from reading and calculation; nothing has been measured on hardware yet.

Source PDFs are copyrighted and not included; each note gives the DOI.
