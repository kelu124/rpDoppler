# TODO

Finished items move to `DONE.md`. **[Luc]** needs a decision or measurement; **[Claude]** can be done from the repo.

## Specification
- [ ] **[Luc]** Choose licences for this repo (pic0rick: TAPR OHL 1.0, GPL v3+, CC BY-SA 3.0), then add their badges.
- [ ] **[Luc]** Choose target medium, depth and speed range (drives L-01 to L-03).
- [ ] **[Luc]** Choose pulsed or continuous wave. Trade-offs in L-20.
- [ ] **[Luc]** Download the remaining papers listed in `docs/LITERATURE.md`.
- [ ] **[Claude]** Look up the TR0210LH datasheet: element diameter, focus, impedance.

## pic0rick feasibility
- [ ] **[Claude]** Design coherent timing: one start event, integer clock dividers (L-07).
- [ ] **[Claude]** Design multi-cycle bursts (4–10 periods) in the pulser PIO program.
- [ ] **[Claude]** Prototype the per-echo reduction to range gates with a merged Hann table (L-16) and count cycles on RP2350.
- [ ] **[Claude]** List pic0rick's switching converters, including the ±24 V source, and their frequencies (L-19).
- [ ] **[Luc]** Measure shot-to-shot jitter on a static reflector.
- [ ] **[Luc]** Test the PSRAM add-on: achievable clock and write rate over the header.
- [ ] **[Luc]** Check whether 10 bit leaves particle echoes visible under wall clutter (L-08).
