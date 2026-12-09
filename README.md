# Tschudi's 7.35-day Earth-sized transit candidate on the M dwarf TOI-6284 (TIC 286763141): an independent six-sector TESS re-analysis (AS-003)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Brand:** Space Dealer · Slop Dealer Research Institute  
**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Paper ID:** `AS-003` (`https://slopdealer.com/research/papers/as-003/`)  
**Version:** `1.0.0` (2026-12-06)

---

## Prior Discovery Credit (Explicit Attribution)

This archive is an **independent clean-room statistical validation audit**, NOT an original discovery claim. The `7.349 d` Earth-sized transit signal around the nearby M2V thin-disk dwarf `TOI-6284` (`TIC 286763141`, `d = 21.07 pc`, `Tmag = 9.723`, `V = 11.813`) was previously reported by:

- **Tschudi (2026, arXiv:2607.23781)** as `TOI-6284.03` (`7.35 d`, alongside `TOI-6284.02` at `5.24 d`),
- **David H. Brown (2026, Zenodo doi:10.5281/zenodo.23285521)**, and
- **Zafer Kaya (2026, Zenodo doi:10.5281/zenodo.24803724 / 24823015; ExoFOP-TESS community reports uploaded 2026-12-04 and 2026-12-05)**.

## What This Independent Audit Adds

| Check / Channel | Verified Result | Notes |
| --- | --- | --- |
| TESS SPOC 2-Min Coverage | `6` sectors (`S9, S62, S63, S89, S90, S99`), `22` transits | Adds `S62` and `S90` alongside `S9, S63, S89, S99` |
| Refined Ephemeris | `P = 7.3493240 d`, `T0 = 2458551.860362 BJD_TDB` | Vetted `P = 7.349284 d`, trapezoid `T14 = 2.97 h` |
| Depth & Reconciled Radius | `456.0 +/- 34.4 ppm` (`SNR 13.26`) -> `1.09 +/- 0.05 R_Earth` | Trapezoid `540.9 ppm` -> `1.19 R_Earth` |
| Raw SAP Flux Parity | `454.7 +/- 39.0 ppm` (`SNR 11.66`, `SAP/PDCSAP = 0.997`) | Rules out PDCSAP cotrending artifact |
| Multi-Sector Stationarity | `chi2 = 0.69` (`dof = 5, p = 0.984`), `min LOTO SNR = 11.75` | Scrambled null `p = 0.00025` (`z = 13.13`, 4,000 trials) |
| 6-Sector 2D TPF Pixel Odds | `+23.70 nats` (**`1.96e+10:1`** target host 0) | `5/6` sectors target-best, `0/6` dipoles, `max |POS_CORR z| = 0.364` |
| Live Gemini-South 8m Zorro | `562 nm` (`5.51 @ 0.5"`) & `832 nm` (`6.91 @ 0.5"`) | `0` companions (`2024-03-15`, C. Clark), integrated into SMC |
| Adaptive Tempered-SMC | **`FPP_raw = 0.0342%`** (`95%` UB `0.0401%`), **`NFPP = 4.06e-16`** | Prior sensitivity `[0.0086%, 0.1368%]`; `FPP_mult = 0.00285%` |
| Automated Quality Checks | **`7/7` applicable checks PASS (`2` N/A)** | N/A: Gaia epoch timing, RV exposure dedup |
| 2-Planet Stability & RV Status | Stable `10^5` orbits (`944 yr`) for `e = 0.00..0.15`; **RV OPEN** | Predicted `K = 0.90-0.99 m/s` (ESPRESSO / MAROON-X / NIRPS) |

## Quick Verification

```bash
python verify_toi6284_bundle.py
```

Expected output: `OVERALL_PASS: True | Errors: 0`.
