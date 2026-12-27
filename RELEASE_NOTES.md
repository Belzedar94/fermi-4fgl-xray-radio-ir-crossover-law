# Opposite Conditional X-Ray vs. GeV Spectral-Index Slopes Across Low-Energy States and Energy-Shifting Sigmoid Centers in Active Galaxies (144 MHz to 100 GeV, v1.0.0)

**Author:** David Jimenez Alba (`@noemascope`, ORCID: `0009-0007-2264-3540`)  
**SkyDex Bounty Hunt:** `/hunt: multiwavelength-galaxy-connections`  
**Calibrated Classification (`DISCOVERY_CLASSIFICATION_SCALE.md` v1.0; independently audited across 10 rounds & certified by `GPT-6.3 Astra max` R10, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`):**
- **Certified Grade:** **`A · E2 · [PHYS]`** *(Restricted between-source conditional projection across 3,584 Fermi-LAT 4FGL-DR4 extragalactic sources and 6 X-ray surveys; jet mechanism / fixed-Gamma state derivative explicitly kept at E1)*

## Key Certified Results (100% Offline-Reproducible Across 144 MHz to 100 GeV)
1. **Opposite Conditional GeV-Index Slopes Across Disjoint Hemispheres (`M3_CrossoverLaw` & Direct HC3 Tails):**
   - Across `3,584` high-latitude (`|b| > 10 deg`) Fermi-LAT 4FGL-DR4 associated extragalactic sources surviving a Gaia DR3 foreground veto (`3,371` with complete radio + AllWISE state `s_pc1`, `72.69%` explained variance):
   - **`SRG/eROSITA eRASS1` (West `l >= 180 deg`, `0.2-2.3 keV`, `N = 1,377`):** partial GeV photon-index slope reverses from **`b_L = +0.518`** to **`b_H = -1.437`** (`s_c = +0.347`, `s_0 = +0.161`, `dBIC(M1-M3) = +217.69`, `dBIC(Bilinear-M3) = +75.46`, OOF `R^2_res = +0.222`, `z31 = +6.25`; direct HC3 tails `+0.498 +/- 0.068` vs `-1.280 +/- 0.129`).
   - **`Swift-XRT 2SXPS` (Disjoint East `l < 180 deg`, `0.3-10 keV`, `N = 805`, zero LAT ID overlap with West):** reverses from **`b_L = +0.853`** to **`b_H = -1.718`** (`s_c = +0.515`, `s_0 = +0.388`, `dBIC(M1-M3) = +172.20`, `dBIC(Bilinear-M3) = +43.18`, OOF `R^2_res = +0.255`, `z31 = +6.36`; direct HC3 tails `+0.693 +/- 0.113` vs `-1.434 +/- 0.144`).
   - Replicates across `2SXPS All-Sky` (`N = 1,577`, `+309.26`), `ROSAT 2RXS` (`N = 1,200`, `+104.19`), `5XMM-DR15` (`N = 262`, `+52.26`), and `Chandra CSC 2.2` (`N = 231`, `+25.70`), while hard-X `Swift-BAT 157m` (`N = 111`) gives negative `dBIC = -13.98`.
   - Zero-shot cross-hemisphere transfer (unadjusted): West->East `R^2_res = +0.174 (z = +4.02)`, East->West `+0.161 (z = +2.76)`, West->East `5XMM` `+0.241`, `NVSS->SUMSS` `+0.302` (zero leakage verified).
2. **Paired Energy-Dependent Sigmoid Center Shifts:**
   - Full paired endpoint contrasts shift upward from soft to hard X-rays: **`2SXPS HB - SB`** (`N = 1,554`, `d_sc = +0.250 +/- 0.074`, `0/200 <= 0`) and **`eRASS1 p4 - p1`** (`N = 992`, `d_sc = +0.366 +/- 0.150`, `0/200 <= 0`), surviving full parent-level resampling on `3,158` AllWISE `^[ABC]3` detection-only parents (`+0.271 +/- 0.086`, `0/200 <= 0` for Swift `rate_flag == 1`; `+0.292 +/- 0.253`, `2/200 <= 0` for eRASS1 `det_like >= 6`). Note the two full paired samples share `589` sources (disclosed transparently).
3. **Explicit E1 Restraint & Competing Models (Curved-Index `M_AddGamma`):**
   - Because `s_pc1` and `Gamma_GeV` correlate strongly (`r = -0.703 / -0.742`), the equal-parameter curved-index additive rival `M_AddGamma` (zero state interaction) beats `M3` on full-sample BIC (`-15.08` West / `-8.29` East) and can mimic opposite slopes and paired shifts in diagnostic simulations (`52/500` joint shifts). Accordingly, a distinct physical radiation-mechanism switch or fixed-`Gamma` state derivative is explicitly kept at **E1**, while the reproducible between-source projection, source-level rival predictions (`8,502` OOF rows), BCU ranks (`1,167` sources), and dual-observatory outlier table (`6` sources) are certified at **A · E2 · [PHYS]**.
4. **Controls & Prior-Art Attribution:**
   - `0/500` declared adversarial null mocks exceed `dBIC = 10` (`max = -3.324`); full-3,602 East/West shifted-sky controls archived across all 12 catalogs. Credits Ghisellini et al. (2017), Marchesini et al. (2020), BlazEr1 (2025), and the Fermi-LAT, eROSITA, Swift, XMM, Chandra, ROSAT, NVSS, SUMSS, LoTSS, Milliquas, AllWISE, and Gaia DR3 teams.

**Complete Offline Archive (Zenodo Permanent DOI):** [10.5281/zenodo.25698738](https://doi.org/10.5281/zenodo.25698738)  
**Sealed `bundle_p2_v10/SHA256SUMS.txt` SHA-256 (`25` payloads, `26` files, `6,351,971` bytes):** `141e0492b9243c7e8f844b1954ddeb4a281f11e59e56dd38ad62d9e8b2f234e6`

## Verbatim Referee Trail (`GPT-6.3 Astra max`, 10 Rounds)
- `ASTRA_AUDIT_R1.md` - `ASTRA_AUDIT_R10.md`: Independently reconstructed all 10 primary/auxiliary survey fits, `8,502` OOF rows, `200x` paired & parent bootstraps, `500` declared null mocks + `800` additional bilinear/additive challenges, `13/13` positive controls + `107/107` concrete-`ValueError` negative probes, `10/10` external pins (`v1..v10`), `16/16` byte-exact data/figure/export parity across `v5..v10`, and `2/2` consecutive drained outer Win32 Job Object cold replays (`333.18 / 333.80 MiB`, `0 B` stderr, `26/26` byte-identical Sealed == Cold 1 == Cold 2) -> **`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`**.

## Quick Offline Reproduction
```bash
cd bundle_p2_v10
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin 141e0492b9243c7e8f844b1954ddeb4a281f11e59e56dd38ad62d9e8b2f234e6
```
