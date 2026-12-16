![GitHub last commit](https://img.shields.io/github/last-commit/kelu124/rpDoppler)

[![Website: un0rick.cc](https://img.shields.io/badge/website-un0rick.cc-green.svg)](https://un0rick.cc)
[![pic0rick documentation](https://img.shields.io/badge/documentation-pic0rick-green.svg)](https://un0rick.cc/pic0rick)
[![Email: kelu@un0rick.cc](https://img.shields.io/badge/email-kelu%40un0rick.cc-informational.svg)](mailto:kelu@un0rick.cc)
[![un0rick.cc Matrix](https://img.shields.io/badge/un0rick.cc-Matrix-black.svg?logo=matrix)](https://matrix.to/#/!dEbJSiragnEvzVBdUa:matrix.org?via=matrix.org)
[![OSII Matrix](https://img.shields.io/badge/OSII-Matrix-black.svg?logo=matrix)](https://matrix.to/#/#osii-ultrasound:matrix.org)
[![Tindie store](https://img.shields.io/badge/Tindie-store-17aeb9.svg)](https://www.tindie.com/stores/kelu124/)

# rpDoppler

An open-hardware ultrasound Doppler design to complement the
[pic0rick](https://github.com/kelu124/pic0rick).

**Status:** literature review, 17 sources analysed. No hardware yet, and the target medium, depth and speed are still open.

## Contents
- [Paper analyses](docs/papers/README.md): how published devices were specified and built
- [Lessons learned](docs/LESSONS_LEARNED.md): formulas and design rationale
- [Transducers](docs/TRANSDUCERS.md): piezos, centre frequency, drive and high-voltage source in each paper
- [Literature log](docs/LITERATURE.md): papers analysed, and papers still to obtain

## Findings so far
- **pic0rick's front end suits pulsed Doppler.** Its pulser, protection switch and receive amplifier
  are the same parts as in a [2026 pulsed recorder](docs/papers/2026-schierling-iup.md), and its
  ±24 V drive is above most of these designs. The closest published match to our aim is an
  [industrial pipe-flow profiler](docs/papers/2017-ricci-industrial-pipe.md), which shares the
  receive amplifier and computes profiles on board, in an FPGA.
- **What it lacks** is multi-cycle bursts, phase-coherent repeated shots, and a way to handle many
  echoes.
- **Three ways to handle the echoes:** store them in PSRAM; reduce them to depth cells on the RP2350;
  or [demodulate in analog](docs/papers/2023-garcia-psoc-pw.md) and digitise only audio, one depth at
  a time.
- **On-chip reduction looks affordable but is unproven:** a merged lookup table needs two
  multiply-accumulates per sample. The papers run it on a CPLD or FPGA, never on a microcontroller.
- **A shallow target (10–30 mm) is the easier first step.** 128 shots should fit in the RP2350's own
  memory.
- **Continuous wave is the simpler alternative** if depth is not needed: low voltage and audio-rate
  data, but two transducers and a separate receive path.
- **Switching supplies can look like flow.** Converters should be locked to the pulse rate.
- **Medium, depth and speed come first**, because together they cap the usable frequency.

These are conclusions from reading and calculation; nothing has been measured on hardware yet.

Source PDFs are copyrighted and not included; each note gives the DOI.
