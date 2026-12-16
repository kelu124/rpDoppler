# rpDoppler

An open-hardware ultrasound Doppler design to complement the
[pic0rick](https://github.com/kelu124/pic0rick).

**Status:** literature review. No hardware yet, and the target medium, depth and speed are still open.

## Contents
- [Paper analyses](docs/papers/README.md): how published devices were specified and built
- [Lessons learned](docs/LESSONS_LEARNED.md): formulas and design rationale
- [Transducers](docs/TRANSDUCERS.md): piezos and transducers used in each paper

## Findings so far
From [Schierling et al. 2026](docs/papers/2026-schierling-iup.md), a pulsed-wave Doppler recorder:
- Its pulser, protection switch and receive amplifier are the same parts as pic0rick's.
- What pic0rick lacks is multi-cycle bursts, phase-coherent repeated shots, and somewhere to put
  100 echoes: either PSRAM, or on-chip reduction to range gates.
- Medium, depth and speed must be fixed first, because together they cap the usable frequency.

Source PDFs are copyrighted and not included; each note gives the DOI.
