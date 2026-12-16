# Literature log

Papers found on building Doppler hardware. Searched 2026-12-16 (web search and OpenAlex).
Descriptions of papers not yet analysed come from titles, abstracts and search excerpts only.
To add one: save the PDF in `articles/` (any name) and the hook asks for its analysis.

## Analysed

| Paper | Type | Access |
|---|---|---|
| [Schierling 2026](papers/2026-schierling-iup.md), raw pulsed recorder for liquid metal | Pulsed | [DOI](https://doi.org/10.1016/j.flowmeasinst.2026.103760) |
| [Water velocity sensor 2022](papers/2022-water-velocity-cw.md), low cost, open hardware | CW | [DOI](https://doi.org/10.3390/s22197451), open |
| [Kenny 2021](papers/2021-kenny-flopatch-cw.md), carotid patch | CW | [DOI](https://doi.org/10.1038/s41598-021-87116-y), open |
| [Carotid neckband 2019](papers/2019-carotid-neckband.md), wireless wearable | Pulsed | [DOI](https://doi.org/10.3390/app9112202), open |
| [Ricci 2020](papers/2020-ricci-freq-estimator.md), Doppler frequency estimator in FPGA | Pulsed | [DOI](https://doi.org/10.3390/electronics9030456), open |
| [Ricci 2019](papers/2019-ricci-smps-noise.md), switching-supply noise in Doppler | Pulsed | [DOI](https://doi.org/10.3390/electronics8040421), open |
| [Ricci 2021](papers/2021-ricci-emulator.md), open-source Doppler signal emulator | Test tool | [DOI](https://doi.org/10.3390/mi12121549), open |
| [Transcranial Doppler 2016](papers/2016-tcd-system.md) | Pulsed | [DOI](https://doi.org/10.1515/aoa-2016-0074), open |
| [HF multigate 2014](papers/2014-hf-multigate.md) | Pulsed | [DOI](https://doi.org/10.3390/s140813348), open |
| [TinyProbe live modes 2026](papers/2026-tinyprobe-live.md), open-source wearable | Pulsed | [arXiv](https://arxiv.org/abs/2610.01602), open |
| [Jaffe 1991](papers/1991-jaffe-diy.md), DIY Doppler stethoscope, *Radio-Electronics* | CW | Magazine scan supplied by Luc |

## To download: free, but the site blocks automated access

Opening the link in a normal browser should work. In order of usefulness here.

| # | Paper | Why | Link |
|---|---|---|---|
| 1 | Ricci et al. 2017, FPGA-based system for in-line velocity profiles in industrial pipe flow | Complete pulsed Doppler board for fluids, closest to our aim | [repository copy](https://flore.unifi.it/bitstream/2158/1069370/1/ALL_16_TIE-2133.pdf) |
| 2 | 2023, Pulsed-wave blood flow detector on a PSoC | Microcontroller-class pulsed Doppler, 8 MHz, external mixers | [ACM](https://dl.acm.org/doi/10.1145/3638569.3638579) |
| 3 | Ricci et al. 2008, Embedded system for real-time processing of medical Doppler | FPGA demodulator plus DSP, multigate | [EURASIP](https://doi.org/10.1155/2008/418235) |
| 4 | Hu et al. 2008, High-frequency pulsed-wave Doppler using FPGA | Fully digital demodulation chain | [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2753517/) |
| 5 | 2021, Fetal heart rate detection with windowed digital demodulation | Low-cost CPLD design with schematics | [IEEE Access](https://doi.org/10.1109/access.2021.3083476) |
| 6 | 1999, Wearable Doppler sensor for the carotid (MIT thesis) | Theses usually give full schematics | [MIT](https://dspace.mit.edu/handle/1721.1/50070) (not tried automatically) |
| 7 | 2025, Stretchable wearable Doppler patch (preprint) | 5 MHz pulsed, transducer-focused | [bioRxiv](https://www.biorxiv.org/content/10.1101/2025.11.23.690069v1) |

## To download: no free copy found

| # | Paper | Why | Link |
|---|---|---|---|
| 8 | 2012, Smartphone-based portable pulsed-wave Doppler device | Compact, complete pulsed design; 84 citations | [DOI](https://doi.org/10.1109/tuffc.2012.2171) |
| 9 | 2006, Continuous-wave bidirectional blood flow system | Low-cost CW with quadrature demodulation and direction | [DOI](https://doi.org/10.1016/j.ultras.2006.06.057) |
| 10 | 2020, FPGA clock phase alignment for frame jitter reduction | Directly addresses L-07, shot timing | [DOI](https://doi.org/10.1007/978-3-030-37277-4_23) |
| 11 | 2024, TinyProbe 32-channel wearable probe | Hardware behind the analysed TinyProbe paper; [design files are open](https://github.com/pulp-bio/TinyProbe) | [DOI](https://doi.org/10.1109/TUFFC.2024.3496474) |
| 12 | 2024, Open-source programmable flow phantom for Doppler | For validating our device | [DOI](https://doi.org/10.1109/uffc-js60046.2024.10794004) |
| 13 | Hirschi et al. 2025, IEEE IUS | Reference 11 of the analysed TinyProbe paper; details its data link. Access not checked | title and DOI in that paper |

## Lower priority

| Paper | Why not now | Link |
|---|---|---|
| 2005, Pulsed Doppler signal processing for mice | Signal processing more than hardware; no free copy | [DOI](https://doi.org/10.1109/tbme.2005.855710) |
| 2012, FPGA open platform for biomicroscopy | Imaging first, Doppler second; no free copy | [DOI](https://doi.org/10.1109/tuffc.2012.2344) |
| 2021, Low-cost velocimetry in rotating opaque fluids | Time of flight, not Doppler; open | [DOI](https://doi.org/10.1007/s40799-021-00469-x) |
| 2021, 128-channel transceiver hardware | Array imaging; has CW and pulsed modes; open | [DOI](https://doi.org/10.1049/cds2.12087) |
