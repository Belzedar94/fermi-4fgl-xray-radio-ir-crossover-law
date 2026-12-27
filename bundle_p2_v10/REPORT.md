# Opposite Conditional X-Ray vs. GeV Spectral-Index Slopes Across Low-Energy States and Energy-Shifting Sigmoid Centers in Active Galaxies (144 MHz to 100 GeV)

- **SkyDex Open Bounty Hunt:** `/hunt: multiwavelength-galaxy-connections` (`Wave 9B`, `bundle_p2_v10`, machine `revision = 11`)
- **Discovery Classification (Scale v1.0):** **`A · E2 · [PHYS]`** (`CERTIFIED_MEASUREMENT_CROSSOVER_LAW`, **`8/8`** offline gates passed, `published_or_pushed: false`; offline ceiling strictly capped at `A` and `E2`)
- **Predecessors Preserved Untouched:** `bundle_p2/` (`7802d4f173cc1951668a9bb2d8a6032f0d4c4d96e1cc637004d84229e0a88fd8`), `bundle_p2_v2/` (`a0dfa8aa1d213967b990f704b58cb0a17a5060fa4dde8766d27fcec26e43e3da`), `bundle_p2_v3/` (`87a392e58dc2c804c4b15f18d9ecb305140591397ae8eca0861b028fef609ed7`), `bundle_p2_v4/` (`93b632b8a20486cb4b2800c93888c00b5b1654833758344c632274b396f7ed09`), `bundle_p2_v5/` (`6d4f77560fa1cd07c127ee5bdf964808ce7b47c0b33b742e47e35f788b619d5e`), `bundle_p2_v6/` (`bb61fde08967823254e885fa38c03d36023ef4a6ff3853ff2cad50f4993b4403`), `bundle_p2_v7/` (`dc6b96a5d108f259786d313eb01812d55059f5b5eb46f93c6f2da6d24341fd2b`), `bundle_p2_v8/` (`2b86168925b274a7bae5f627fca478649945d6e1b111707860e7be11eb54330a`), and `bundle_p2_v9/` (`0dc7dd9f149044cc52d6e259b3365ffad857f7cea6340f98767253b83fbd81aa`)
- **What Would Open `S`:** Freeze a calibrated predictor (training scalers, band conversions, selection mask, predictive uncertainties) achieving reproducible common-loss gains on a previously untouched instrument, epoch, or sky population, OR model X-ray spectral slopes, curvature, and contemporaneous broadband SEDs directly with response and selection.

---

## 1. Executive Summary & Scientific Scope (E2 vs. E1)

Pooled multi-wavelength regressions that fit a single global gamma-ray index slope across active galaxies conceal strong conditional heterogeneity (for example, West `eRASS1` `M1` yields a pooled `Gamma_GeV` slope of `-0.345`, whereas `M3` shows opposing low-`s` and high-`s` partial slopes while `log F_GeV` remains positive at `+0.288 to +0.698`). Across **`3,584`** high-latitude (`|b| > 10 deg`) `Fermi-LAT 4FGL-DR4` associated extragalactic sources surviving a `Gaia DR3` parallax/proper-motion foreground veto (`3,371` with complete radio + `AllWISE` photometry), we certify at **E2** the **between-source fitted projection statement** on these versioned samples:

1. **Zero-Leakage Low-Energy State Variable (`s_pc1`):**
   `s_pc1` is the first principal component of standardized SFD98-dereddened `[-alpha_RW1, -(W1-W2)_0, -(W2-W3)_0]` (`v1 = [+0.5664, +0.5738, +0.5915]`, `72.69%` explained variance across `3,371` sources; West-only `N = 1,619` gives `v1_W = [+0.5635, +0.5724, +0.5957]`, max loading difference `0.0042`). Conditioning on a 6-knot cubic B-spline baseline `M0_SynSpline(Z_low, s_pc1)` removes low-energy curvature before evaluating gamma-ray couplings.
2. **Opposite Fitted Partial Slopes in Disjoint Hemispheres (`M3_CrossoverLaw` & Direct HC3 Tails):**
   Adding `p(s) * G` (`+5` parameters over `M1_Linear`: shared crossover center `s_c`, width `w`, and shifts `da, db, dg`, with `p(s) = expit((s - s_c)/w)`) via a **single rank-revealing truncated-SVD projector (`rank = 16` for the 20-column `X1` design)** recovers opposite low-`s` and high-`s` partial slopes across `0.1-12 keV` surveys:
   - **`SRG/eROSITA eRASS1` (West `l >= 180 deg`, `0.2-2.3 keV`, `N = 1,377`):** `b_L = +0.518 -> b_H = -1.437` (`db = -1.955 +/- 0.148`, actual zero `s0 = +0.161`), **`BIC(M1) - BIC(M3) = +217.69`**, **`BIC(Bilinear) - BIC(M3) = +75.46`**, OOF `R^2_res = +0.222` (`z31 = +6.25`, `z3B = +4.71`). Direct HC3 tail fits without a sigmoid give **`+0.498 +/- 0.068`** (`s < -0.1`, `N = 658`) vs **`-1.280 +/- 0.129`** (`s > 0.8`, `N = 501`).
   - **`Swift-XRT 2SXPS` (Disjoint East `l < 180 deg`, `0.3-10 keV`, `N = 805`, zero LAT ID overlap with West):** `b_L = +0.853 -> b_H = -1.718` (`db = -2.570 +/- 0.184`, actual zero `s0 = +0.388`), **`BIC(M1) - BIC(M3) = +172.20`**, **`BIC(Bilinear) - BIC(M3) = +43.18`**, OOF `R^2_res = +0.255` (`z31 = +6.36`). Direct HC3 tail fits give **`+0.693 +/- 0.113`** (`N = 370`, `h_max = 0.99906`) vs **`-1.434 +/- 0.144`** (`N = 328`).
   - **Also replicates in:** `2SXPS All-Sky` (`N = 1,577`, `+309.26`), `ROSAT 2RXS` (`N = 1,200`, `+104.19`), `5XMM-DR15` (`N = 262`, `+52.26`, though `SUM_FLAG == 0` `N = 109` drops to `-4.90`), and `Chandra CSC 2.2` (`N = 231`, `+25.70` BB / `+29.52` PL, though removing pileup `N = 175` drops to `+4.04/+5.91` and clearing all 3 flags `N = 112` drops to `-2.49/-1.37`).
3. **Competing Nonlinear Photon-Index Baseline (`M_AddGamma`, Zero State Interaction) & Unresolved E1 Claims:**
   Because `s_pc1` and `Gamma_GeV` are strongly anti-correlated (`r = -0.703` West, `-0.742` East; tail medians `2.435 vs 1.930` West, `2.378 vs 1.912` East), we explicitly include the equal-parameter additive competitor **`M_AddGamma`** (replacing linear `Gamma_GeV` in `M1` with a 5-quantile-knot cubic B-spline of uncentered `Gamma_GeV`, `rank = 21`, zero state interaction). On the full primaries, **`M_AddGamma` has lower BIC than `M3` (`BIC(add) - BIC(M3) = -15.08` West, `-8.29` East)** and equal/lower 5-fold OOF RMS (`0.4345` vs `0.4347` West; `0.4471` vs `0.4540` East). Adding `M3` interactions on top of `M_AddGamma` improves BIC in West (`+19.11`) but not East (`-5.99`). In the overlapping window `1.9 < Gamma_GeV < 2.4`, low-tail precision drops (`-0.182 +/- 0.184` West, `+0.236 +/- 0.282` East; restricted `M3` `dBIC31 = -21.81` West / `+2.41` East). Therefore, **whether state itself controls the derivative sign at a fixed `Gamma_GeV` remains unresolved (E1)**, and an inverse-Compton-to-synchrotron physical transition is kept strictly at **E1** (Section 4.2).
4. **Infrared Upper-Limit Identification (`AllWISE ph_qual`) & Detection-Only Sensitivity:**
   Live IRSA `ph_qual` flags (`data/allwise_ph_qual_supplement.csv.gz`) identify `212` state rows with at least one W1/W2/W3 `'U'` upper limit (`210` W3 `'U'`, `75` West and `32` East primaries) plus `1` W1 `'Z'` entering the baseline `s_pc1` as point numbers without censoring. Refitting with re-learned PCA on the `3,158` `^[ABC]{3}` detection-only rows preserves opposite fitted slopes (`+0.520 -> -1.527`, `dBIC31 = +230.21` West; `+0.836 -> -1.830`, `dBIC31 = +184.98` East; `M3` beats `M_AddGamma` directly by `+9.66 / +3.51` and combined by `+33.99 / +4.22`), and a strict `1,653`-row joint IR-detection-only cut gives `dBIC31 = +101.02` West (`N = 673`) and `+67.87` East (`N = 409`) (Section 4.3).
5. **Energy-Dependent Endpoint Shift & Catalog Availability Flip:**
   `200x` paired bootstraps give `d_sc = +0.250 +/- 0.074` (`0/200 <= 0`, `2SXPS HB - SB`, `N = 1,554`) and `d_sc = +0.366 +/- 0.150` (`0/200 <= 0`, `eRASS1 p4 - p1`, `N = 992`). Full parent-level resampling (`200` draws from `3,158` `^[ABC]{3}` parents, recomputing scalers, PCA, eligible pairs, and spline knots per draw) confirms `d_sc = +0.271 +/- 0.086` (`0/200 <= 0`, `XRT rate_flag == 1`, `N = 1,274`) and `d_sc = +0.292 +/- 0.253` (`2/200 <= 0`, `eRASS1 det_like >= 6`, `N = 444`). Binary logistic models of **catalog availability** (explicitly distinct from flux-limit censoring) also flip sign in `ROSAT 2RXS` (`AUC = 0.808 -> 0.833`, `z = +6.24`) and `West eRASS1` (`AUC = 0.769 -> 0.795`, `z = +3.19`).

---

## 2. Sample Accounting, Pinned ID Contract, Executable Provenance & Bounded Offline Validation

Starting from `7,195` sources in `Fermi-LAT 4FGL-DR4` (`gll_psc_v35.fit`, SHA-256 `e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6`), selecting associated extragalactic sources at `|b| > 10 deg` across the 11 frozen classes yields **`3,602`** parents (`1,407` BLL, `1,323` BCU, `783` FSRQ, `49` RDG, `8` SBG, `8` NLSy1, `7` AGN, `6` GAL, `6` CSS, `3` SEY, `2` SSRQ).
- **Authoritative `tid` Contract (`data/tid_name_map.csv`):** Integer keys `tid = 0..3601` preserve the frozen ingestion order of the upstream HEASARC `fermilpsc` stream (**NOT** ascending `assoc_dec`, which contains `824` adjacent decreases in `tid` order; sorting by `assoc_dec` remaps `2,895` rows and replaces `694` of `1,201` stride-3 controls). Every table joins on the pinned `data/tid_name_map.csv` verified offline against SHA-256 **`9e56da889391093781e9e7b7b45ca54553bd147808d18d894e5ea203712cc496`**, and CSV `tid` tokens across all `5` tables must match canonical base-10 integer digits `^(?:0|[1-9][0-9]*)$` (decimal spellings such as `"2093.0"` are rejected with `ValueError`).
- **Foreground Veto & State Accounting:** The `Gaia DR3` parallax/proper-motion veto (`plx/plx_err > 5` OR `[pm_tot > 3 mas/yr AND pm_snr > 5]`) removes **`18`** sources, leaving **`3,584`** clean high-latitude associated sources (`3,602 == 3,584 + 18`; `8` SBG and `6` GAL labels remain, `375` lack a Gaia ID, `542` lack parallax, `666` carry non-zero 4FGL `analysis_flags`). Of the `3,584` survivors, **`3,371`** have complete radio + AllWISE state `s_pc1` (`500` use the `843 MHz` SUMSS flux fallback evaluated at nominal `1.4 GHz`; `212` carry at least one AllWISE W1/W2/W3 `'U'` upper limit and `1` carries W1 `'Z'`).
- **Dust Map & Distance Conventions (`data/acquisition_provenance.json`):**
  - *SFD98 dust:* The frozen upstream `ebv_sfd` column lacks a pinned upstream pixelization/interpolation recipe; bilinear interpolation of the standard `4096`-pixel `sfddata` north/south FITS maps yields median `|dE(B-V)| = 0.000789 mag` (max `1.829846 mag` at `tid = 2636`), and refitting with bilinear values yields virtually unchanged primary `dBIC31` (`+217.75` West / `+171.74` East).
  - *Distance conventions:* All `10` non-IR/Gaia master separations and ALL `21,495` real/east/west candidate pairs in `data/xmatch_control_candidates.csv.gz` use exact 3D unit-vector spherical chord separation `2 * arcsin(chord / 2)` (giving `5.036828"` for outermost AllWISE `tid = 42`, `4FGL J1514.4-7719 -> J151450.01-772246.0`), whereas the stored `sep_wise` and `sep_gaia` columns in the frozen master table used the tangent-plane formula `3600 * hypot((RA_cat - assoc_ra) * cos(assoc_dec), Dec_cat - assoc_dec)` (`5.036723"` for `tid = 42`, max discrepancy `0.000123"` AllWISE / `0.000144"` Gaia; outermost parent, nearest candidates, and all control memberships are identical).
- **Executable ADQL Queries & Bounded Offline Semantic Validation:** `data/acquisition_provenance.json` contains `14` live-tested executable ADQL queries (`1` parent `fermilpsc` query + `13` catalog queries across all `12` tables, including separate `rass2rxs` `dec >= 0` and `dec < 0` partitions; `0` ellipses, `0` invalid column names, `103` live-verified column mappings). End-to-end cryptographic custody over all `25` payloads is enforced by the external `SHA256SUMS.txt` pin (`verify_offline.py --verify-pin`); independently, `reproduce_all.py:validate_frozen_inputs()` enforces `K` (`tid_name_map.csv`) via its early hardcoded SHA-256 digest pin before row parsing, retains Python's `csv.field_size_limit()` bound and chains header/record `csv.Error` exceptions into concrete `ValueError`s across both raw CSV readers, enforces ONE strict ASCII canonical numeric grammar (`^[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?$`, `len <= 256`, `|exp| <= 308`, finite binary64 with zero non-zero underflow) and unsigned 64-bit IEEE-754 bit-exact (`view(np.uint64)`) lossless handoff into pandas across all `54` loaded numeric columns of `M` and `4` numeric columns of `X`, inspects raw CSV strings before float coercion to enforce zero orphaned X-ray fluxes/rates/bands/flags across all `6` X-ray catalogs (`45` master + `13` supplement payload columns, distinguishing `"0.0"` from `""` while preserving legitimately blank measurements on named rows), forbids leading/trailing whitespace on all CSV data cells across `M`, `X`, `A`, and `C` (including `assoc_name` and `vlbi_assoc_name`; CSV headers enforce uniqueness and required column presence), aligns all AllWISE presence masks (`w1mpro`, `sep_wise`, `allwise_designation`, `allwise_ph_qual` matching `^[ABCUXZ]{4}$`, real candidates), checks exact `M.fx_csc == X.b_flux_bb_ap` plus the four enumerated CSV angular predicates (all `12` master `sep_*` real-match tolerances `<= 1/100000"` spherical and `<= 2/10000"` AllWISE/Gaia, catalog search-radius ceilings, AllWISE multi-radius cuts, and the `1/1000000000"` near-minimum tie convention) using context-independent exact `fractions.Fraction` arithmetic (while shifted-control JSON receipt comparisons in `P` and rounded summaries in `Q` use binary64 float comparisons), enforces strict `(catalog, mode, tid, match_name)` uniqueness across all `21,495` archived candidates, guards all container/list/string/column accesses and numeric overflows (`10**309`) to emit only concrete `ValueError` (citing table + `tid`/column where keyed or data-row index on candidate/CSV parse errors), validates all `4,292` `P` ints (including `ancillary_sources.4LAC_DR3.n_matched_parents == 3383`), `147` `P` floats, `282` `Q` ints, `67` `Q` floats, and `23` specified `G` counts strictly without boolean/float coercion, and binds all `14` ADQL queries, `103` mappings, and key/stride/shift contracts via `CANONICAL_PROVENANCE_CONTRACT_SHA256 = 76a52170852a05e6e021bf4c14d86ed5c1dfbc63e875b00a774788c88559739f`.

**Live-Verified Full-3,602 Parallel-Shifted Controls (`+120"/cos(dec)` East, `-120"/cos(dec)` West; BOTH East & West `tid` lists archived):**
A single parallel offset probes local chance coincidences under spatially varying depth and density; `100% - (east / real)` is a local coincidence complement, **NOT** a calibrated posterior purity.

| Catalog (`TAP table`) | Radius | Real parents / pairs (multi) | East parents / pairs | West parents / pairs | `East / Real` | `East / 3,602` |
|---|---:|---:|---:|---:|---:|---:|
| `eRASS1` (`erass1main`) | `15.0"` | `1,447` / `1,447` (`0`) | `8` / `8` | `8` / `8` | `0.5529%` | `0.2221%` |
| `Swift 2SXPS` (`swift2sxps`) | `10.0"` | `1,643` / `1,654` (`3`) | `7` / `9` | `5` / `5` | `0.4260%` | `0.1943%` |
| `5XMM-DR15` (`xmmssc`) | `7.0"` | `278` / `278` (`0`) | `3` / `3` | `1` / `1` | `1.0791%` | `0.0833%` |
| `Chandra CSC 2.2` (`csc`) | `5.0"` | `261` / `356` (`58`) | `2` / `2` | `2` / `2` | `0.7663%` | `0.0555%` |
| `ROSAT 2RXS` (`rass2rxs`, Jun 1990-Aug 1991 archive) | `25.0"` | `1,303` / `1,304` (`1`) | **`1` / `1`** | `2` / `2` | **`0.0767%`** | `0.0278%` |
| `Swift-BAT 157m` (`swbat157m`, ctrpart) | `10.0"` | `114` / `115` (`1`) | `0` / `0` | `0` / `0` | `0.0000%` | `0.0000%` |
| `NVSS 1.4 GHz` (`nvss`) | `15.0"` | `2,975` / `2,978` (`3`) | `6` / `6` | `15` / `15` | `0.2017%` | `0.1666%` |
| `SUMSS 843 MHz` (`sumss`) | `15.0"` | `731` / `734` (`3`) | `2` / `2` | `7` / `7` | `0.2736%` | `0.0555%` |
| `LoTSS DR3` (`lotss_dr3.main_sources`) | `10.0"` | `1,800` / `1,986` (`170`) | `30` / `30` | `31` / `31` | `1.6667%` | `0.8329%` |
| `Milliquas v8` (`milliquas`) | `5.0"` | `2,620` / `2,621` (`1`) | `0` / `0` | `3` / `3` | `0.0000%` | `0.0000%` |
| `AllWISE <= 5.1"` (`allwise_p3as_psd`) | `5.1"` | `3,440` / `3,470` (`30`) | `426` / `428` | `363` / `365` | `12.3837%` | `11.8268%` |
| `AllWISE <= 5.0"` (`allwise_p3as_psd`) | `5.0"` | `3,439` / `3,469` (`30`) | `415` / `416` | `349` / `351` | `12.0675%` | `11.5214%` |
| `AllWISE <= 3.0"` (`allwise_p3as_psd`) | `3.0"` | `3,386` / `3,386` (`0`) | `151` / `151` | `135` / `135` | `4.4595%` | `4.1921%` |
| `Gaia DR3 <= 3.0"` (`gaia_dr3_source`) | `3.0"` | `3,227` / `3,367` (`118`) | `124` / `145` | `104` / `112` | `3.8426%` | `3.4425%` |

- **Stride-3 (`tid % 3 == 0` on pinned `tid_name_map.csv`, `1,201` parents) Cross-Check:** Strictly nested `AllWISE` (`126/1,143` = `11.0236%` at `<= 5.1"`, `123/1,142` = `10.7706%` at `<= 5.0"`, `40/1,121` = `3.5682%` at `<= 3.0"`, west `131/127/46`) and `Gaia DR3` (`46/1,067` = `4.3112%`, west `32`). Note the `17.225` nominal decades span `144 MHz` to the `100 GeV` Fermi integration upper bound (without requiring a measured `100 GeV` photon per source).

---

## 3. Numerical Architecture & Identical 3-Start Search (`7,286` Fits / `21,858` Starts)

In the 20-column linear design `X1 = [1, Z_low (9 cols), B_spline_6(s_pc1) (7 cols), G (3 cols)]`, `rank(X1) = 16`. `reproduce_all.py` uses a **single rank-revealing truncated-SVD orthonormal projector `U_r`** and asserts numerical equality against direct `lstsq` on every draw. `fit_M3_varpro` executes **ONE identical unconditional 3-start search across ALL `7,286` fits** (`5,264` core fits + `1,200` `M_AddGamma` zero-interaction simulations + `804` parent-resampled energy-endpoint fits + `18` `M_AddGamma`/IR sensitivity fits = **`21,858` local starts**):
- Unified `35 x 14` coarse grid over `[q05, q95] x [w_floor_frac * span, 0.55 * span]` + top-5 exact SVD rescoring + `3` separated local starts per fit (6 reduced ablations add the full-model candidate to the pool; 2 width probes set `w_floor_frac = 0.005`; 1 BAT diagnostic caps `s_c <= q90`).
- Native SciPy box-bounded Nelder-Mead in `(s_c, log w)` space (`xatol = 1e-7`, `fatol = 1e-9`, `maxiter = 300`, retry `800`, bounded Powell fallback `500`), validating `res.success`, finiteness, `res.fun < 1e17`, and exact box bounds on every start (`21,857/21,858` converge on first pass, `1` successful retry, `0` Powell fallbacks, **`0` penalized/OOB final starts**, **`0` final convergence failures**).
- **Local Convergence & Boundary Floor Qualification:** `4,762` of `7,286` selected widths sit within `0.5%` of their `0.04 * span` lower floor. Nelder-Mead termination certifies local algorithm convergence rather than formal global stationarity: independent inward profile-gradient refinement (`R5` Section 4) identifies small downhill steps (`> 1e-6` in `n ln(RSS_old/RSS_new)`) on `184/7,286` draws (zero observed primaries; e.g., shifting `BAT sc = 1.50, db = -2.5` recovery from `6/250` to `7/250` and `^[ABC]{3}` West `dBIC31` from `+230.21` to `+230.26`, with zero change to observed primary fits, signs, null maxima, or any endpoint nonpositive count).
- Note on identifiability: `s_c` is the shared sigmoid half-change center, whereas the actual slope zero is `s0 = s_c + w * ln(-b_L / b_H)` when `b_L * b_H < 0`. `BIC`, `HC1`, and paired OOF `z` scores are descriptive summaries rather than calibrated post-selection p-values.

---

## 4. Core Quantitative Results

### 4.1 Six-Survey Fits, Quality Stress, Attribution Refits & Common-Denominator OOF Comparison

![Figure 1: Conditional X-Ray vs. GeV Spectral-Index Slope Reversal Across Disjoint X-Ray Surveys](figures/fig1_sign_reversal_phase_transition.png)

| Survey (`y`) | `N` | `b_L -> b_H` | `s_c / w` | `s0` | `dBIC(M1-M3)` | `dBIC(B-M3)` | `dBIC(AddG-M3)` | `dBIC(M2-M3)` |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| **eRASS1 West** (`0.2-2.3 keV`) | `1,377` | `+0.518 -> -1.437` | `+0.347 / 0.182` | `+0.161` | **`+217.69`** | **`+75.46`** | **`-15.08`** | `+71.15` |
| **2SXPS East DISJOINT** (`0.3-10 keV`) | `805` | `+0.853 -> -1.718` | `+0.515 / 0.181` | `+0.388` | **`+172.20`** | **`+43.18`** | **`-8.29`** | `+65.45` |
| **2SXPS All-Sky** (`0.3-10 keV`) | `1,577` | `+0.848 -> -1.658` | `+0.447 / 0.199` | `+0.313` | **`+309.26`** | **`+77.61`** | `-59.05` | `+99.38` |
| **5XMM-DR15** (`0.2-12 keV`) | `262` | `+1.135 -> -1.681` | `+0.861 / 0.195` | `+0.784` | **`+52.26`** | `+19.45` | `+6.35` | `+12.79` |
| **Chandra CSC 2.2** (`0.5-7 keV`, BB) | `231` | `+0.650 -> -1.708` | `+1.220 / 0.389` | `+0.844` | **`+25.70`** | `+3.49` | `+7.75` | `+34.20` |
| **ROSAT 2RXS** (`0.1-2.4 keV` rate) | `1,200` | `+0.341 -> -0.986` | `+0.667 / 0.297` | `+0.352` | **`+104.19`** | `+15.40` | `+20.45` | `+17.17` |
| **Swift-BAT 157m** (`q95` bnd / interior) | `111` | `+0.689 -> +5.024` / `+0.959 -> +0.350` | `+2.174` / `-0.270` (`w=0.193`) | `none` | **`-13.98`** / `-14.60` | `-3.94` / `-4.56` | `+5.02` | `-5.71` / `-6.33` |

**Common-Baseline 5-Fold Out-of-Sample Comparison (`R^2_j = 1 - MSE_j / MSE_0` in dex; all `8,502` rows x `21` columns archived in `outputs/oof_predictions_all_models.csv.gz`):**

| Sample | `M0` RMS | `M1 R^2` | `B R^2` | `M2 R^2` | `M3 R^2` | `M_AddGamma R^2` | `M4 R^2` | `M3` RMS | `M_AddG` RMS | `M4` RMS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **eRASS1 West** | `0.493` | `0.077` | `0.166` | `0.190` | `0.222` | `0.222` | **`0.323`** | `0.4347` | `0.4345` | **`0.4053`** |
| **2SXPS East** | `0.526` | `0.055` | `0.220` | `0.192` | `0.255` | `0.277` | **`0.288`** | `0.4540` | `0.4471` | **`0.4438`** |
| **2SXPS All-Sky** | `0.517` | `0.058` | `0.200` | `0.189` | `0.249` | `0.267` | **`0.321`** | `0.4480` | `0.4425` | **`0.4258`** |
| **5XMM-DR15** | `0.601` | `0.090` | `0.204` | **`0.298`** | `0.287` | `0.296` | `0.139` | `0.5072` | `0.5041` | `0.5572` |
| **Chandra CSC 2.2** | `0.529` | `0.060` | `0.096` | `0.117` | `0.127` | `0.033` | **`0.251`** | `0.4937` | `0.5196` | **`0.4574`** |
| **ROSAT 2RXS** | `0.414` | `0.063` | `0.147` | `0.155` | `0.161` | `0.148` | **`0.191`** | `0.3791` | `0.3821` | **`0.3723`** |
| **Swift-BAT 157m** | `0.419` | `-0.030` | `-0.056` | `0.007` | `-0.123` | `-0.050` | **`0.195`** | `0.4446` | `0.4297` | **`0.3764`** |
| **Luminosity eRASS1 West** | `0.528` | `0.154` | `0.253` | `0.287` | `0.305` | `0.311` | **`0.361`** | `0.4403` | `0.4382` | **`0.4221`** |
| **Luminosity 2SXPS East** | `0.528` | `0.087` | `0.236` | `0.248` | **`0.294`** | `0.264` | `0.207` | **`0.4435`** | `0.4530` | `0.4701` |
| **Luminosity 2SXPS All** | `0.518` | `0.095` | `0.230` | `0.256` | `0.292` | **`0.293`** | `0.291` | `0.4362` | **`0.4356`** | `0.4362` |

- **Instrument Quality Stress & Interaction Attribution:** Replacing `B_Flux_BB_Ap` with `B_Flux_PLaw_Ap` in CSC 2.2 raises `dBIC31` from `+25.70` to `+29.52`, removing pileup (`N = 175`) gives `+4.04/+5.91`, clearing all 3 flags (`N = 112`) gives `-2.49/-1.37`; 5XMM `SUM_FLAG <= 1` (`N = 258`) gives `+49.31` while `SUM_FLAG == 0` (`N = 109`) drops to `-4.90`. Suppressing ONLY the `Gamma_GeV` interaction in `M3` (refitting `(s_c, w)` and subtracting `ln(n)`) costs `+231.791` West, `+180.504` East, `+313.598` All-Sky, whereas suppressing ONLY the `log F_GeV` interaction gives `+10.505` West (exact `+10.504907`, `+10.50` at hundredths), `-3.120` East, and `-1.534` All-Sky.

### 4.2 Competing Additive Nonlinear Photon-Index Baseline (`M_AddGamma`) & Support Diagnostics

Replacing only linear `Gamma_GeV` in `M1` with a 5-quantile-knot cubic B-spline of uncentered `Gamma_GeV` (`rank = 21`, equal nominal parameter count to `M3`'s `rank 19 + 2 shape params`, zero state interaction) directly tests whether curvature in `Gamma_GeV` alone, combined with `r(s_pc1, Gamma_GeV) = -0.703` (West) / `-0.742` (East), can mimic the fitted `M3` sign flip:

| Diagnostic | eRASS1 West (`N = 1,377`) | 2SXPS East (`N = 805`) |
|---|---:|---:|
| `M_AddGamma` RSS / `M3` RSS | `246.1024` / `248.8131` | `144.9029` / `146.4024` |
| Equal-parameter `BIC(add) - BIC(M3)` | **`-15.08`** (favors `M_AddGamma`) | **`-8.29`** (favors `M_AddGamma`) |
| 5-fold OOF RMS `M_AddGamma` / `M3` (`z` favoring `M3`) | `0.434532` / `0.434653` (`-0.02`) | `0.447089` / `0.453999` (`-0.92`) |
| Combined `BIC(add) - BIC(add + M3 interactions)` | **`+19.11`** (retains West interaction) | **`-5.99`** (below 5-param penalty) |
| Pure `M_AddGamma` avg deriv on actual tails (`s < -0.1` / `s > 0.8`) | `+0.255` / `-1.550` | `+0.579` / `-1.931` |
| Combined illustrative low/high derivs at `g = 2.1` and `g = 2.3` | `-0.47/-1.67` (`2.1`); `+0.50/-0.71` (`2.3`) | `-0.36/-1.75` (`2.1`); `+0.94/-0.44` (`2.3`) |
| `BIC(M1+g^2) - BIC(M3)` / `BIC(M1 + (g - mean(g))*B4(s)) - BIC(M3)`* | `+58.94` / `+19.11` (RMS `0.4395`) | `+2.12` / `+17.10` (RMS `0.4534`) |
| Direct HC3 tails (full `g`): `s < -0.1` / `s > 0.8` | `+0.498 +/- 0.068 (658)` / `-1.280 +/- 0.129 (501)` | `+0.693 +/- 0.113 (370)` / `-1.434 +/- 0.144 (328)` |
| Direct HC3 tails (`1.9 < g < 2.4`): `s < -0.1` / `s > 0.8` | `-0.182 +/- 0.184 (281)` / `-1.032 +/- 0.326 (273)` | `+0.236 +/- 0.282 (202)` / `-1.322 +/- 0.378 (169)` |
| `M3` on restricted `1.9 < g < 2.4` across all `s` | `N = 706`, `dBIC31 = -21.81` | `N = 458`, `dBIC31 = +2.41` |
| **Zero-interaction `M_AddGamma` sim (`100` draws, seed `2026122704`):** | | |
| Sign flip / `Delta31 > 10` / median `Delta31` / median `Delta3B` | `100` / `100` / `+96.18` / `+5.44` | `100` / `100` / `+110.54` / `+1.49` |
| `Delta3B >= 25` / whole primary gate / reach obs / beat `M_AddGamma` | `1` / `1` / `0` / `0` | `1` / `1` / `0` / `0` |

*\*Note on smooth rival centering:* The smooth varying-slope competitor `M1 + (Gamma_GeV - mean(Gamma_GeV)) * B_4(s)` explicitly uses centered `Gamma_GeV` (`G[:, 1]`) so the 4-knot interaction basis does not introduce unnested main-effect knots in `s` (using uncentered raw `Gamma_GeV * B_4(s)` yields `+25.68` West / `+24.16` East). On the paired energy endpoints, `M_AddGamma` also beats `M3` directly (`-32.73` / `-57.80` on `2SXPS SB/HB`; `-28.74` / `-51.29` on `eRASS1 p1/p4`; combined `+M3` gains `-0.24 / +0.37` and `-15.38 / -26.49`). Conversely, on the IR detection-only `^[ABC]{3}` primaries below, `M3` beats `M_AddGamma` directly (`+9.66` West / `+3.51` East) and combined (`+33.99` / `+4.22`). Selection and `Gamma_GeV` support therefore matter, so our E2 claim is restricted strictly to the between-source fitted projections while state-alone derivative control on overlapping `Gamma_GeV` support remains unresolved at E1.

### 4.3 Infrared Upper-Limit Census (`AllWISE ph_qual`) & Detection-Only Sensitivity

Using `data/allwise_ph_qual_supplement.csv.gz`, we separate X-ray positive-flux response filtering from AllWISE infrared feature upper limits:
- Among the `3,371` baseline state rows, `2` carry W1 `'U'`, `4` W2 `'U'`, `210` W3 `'U'` (`212` distinct rows with any `'U'`, including `75` West and `32` East primaries), `1` carries W1 `'Z'`, and **`3,158`** satisfy `^[ABC]{3}` detections in W1-W3. Five W3 `'U'` rows have tabulated `w3snr == 2.0` (`tids 264, 1850, 2123, 2470, 3260`); `Clean WISE (1,147)` retains `3` W3 `'U'` rows (`264, 2123, 2470`), `ALL_CLEAN_JOINT (803)` retains `2` (`264, 2470`), and dual-survey outlier `tid = 2722` (`4FGL J1111.5+3455`) has `ph_qual = AAUU`, `w3snr = 1.6`, `w3mpro = 12.054`.
- **Detection-Only Refits (Re-Standardized, Re-Learned PCA):**

| Restriction (State Rows) | West `N` | West `b_L -> b_H` | West `dBIC31` (`d3B`) | East `N` | East `b_L -> b_H` | East `dBIC31` (`d3B`) |
|---|---:|---|---:|---:|---|---:|
| **`^[ABC]{3}` in W1-W3 (`3,158`)** | `1,302` | `+0.520 -> -1.527` | **`+230.21`** (`+80.30`) | `772` | `+0.836 -> -1.830` | **`+184.98`** (`+46.17`) |
| **Strict Joint IR-Det Cut (`1,653`)*** | `673` | `+0.387 -> -1.614` | **`+101.02`** (`+25.73`) | `409` | `+0.664 -> -1.691` | **`+67.87`** (`+10.77`) |

*\*Strict Joint IR-Det Cut requires `^[ABC]{3}`, `cc_flags == '0000'`, `ext_flg == 0`, `sep_wise <= 1.0"`, `analysis_flags == 0`, and `w3snr >= 3.0`.* On the `3,158` `^[ABC]{3}` sample, `M3` beats `M_AddGamma` directly by `+9.66` West / `+3.51` East and combined `+M3` gains `+33.99` West / `+4.22` East.

### 4.4 `Swift-BAT 157m` Negative Model-Selection Result & Paired `BAT - XRT` Contrast

`Swift-BAT 157m` (`N = 111`, `28` 4LAC HSPs with `26/28` having `Gamma_BAT > 2`, median `2.38` vs `1.70` in `72` LSPs) shows **no BIC support for M3 over M1** (`RSS1 = 9.0568` drops to `8.3088` at `q95` boundary `s_c = +2.174`, `dBIC = -13.98`, `6` rows above `s_c`; or `8.3554` at interior `s_c = -0.270`, `dBIC = -14.60`, both well short of `5 ln(111) = 23.55`; restricted `s > 0.50` slope `-0.136 +/- 0.309`). `250`-trial injections under the identical 3-start search recover `b_syn < 0` & `dBIC > 10` in `42.0% / 83.2%` at `s_c = 0.50` (`db = -2.0 / -2.5`), but only **`0.8% / 2.4%`** when shifted to `s_c = 1.50` (`20.0%` of constant `+0.80` worlds still fit `b_syn < 0`). Paired `BAT - XRT` (`N = 110`) yields `+1.436 +/- 0.890` (`HC3`, 95% CI `[-0.31, +3.18]`, max leverage `0.912`). A physical shutdown is unproven.

### 4.5 Sub-Band Crossover Shift `s_c(E_X)`, Parent-Level Resampling & Catalog Availability Flip

![Figure 2: Energy-Dependent Crossover State s_c(E_X), Paired Bootstraps, and Availability Odds Flip](figures/fig2_energy_crossover_ladder.png)

| Band (`E_mid` geometric) | `N` | `s_c` (`+/- Boot SE`) | `s0` | `b_L -> b_H` | `dBIC(M1-M3)` |
|---|---:|---:|---:|---|---:|
| `eRASS1 p1` (`0.2-0.5 keV`, `0.3162 keV`) | `1,243` | `+0.306 +/- 0.104` | `+0.129` | `+0.528 -> -1.391` | `+163.04` |
| `eRASS1 p2` (`0.5-1.0 keV`, `0.7071 keV`) | `1,359` | `+0.303 +/- 0.083` | `+0.121` | `+0.513 -> -1.388` | `+179.01` |
| `eRASS1 p3` (`1.0-2.0 keV`, `1.4142 keV`) | `1,354` | `+0.386 +/- 0.097` | `+0.206` | `+0.511 -> -1.377` | `+152.49` |
| `eRASS1 p4` (`2.0-5.0 keV`, `3.1623 keV`) | `1,076` | `+0.632 +/- 0.157` | `+0.463` | `+0.563 -> -1.190` | **`+71.29`** |
| `2SXPS SB` (`0.3-1.0 keV`, `0.5477 keV`) | `1,570` | `+0.342 +/- 0.088` | `+0.201` | `+0.795 -> -1.751` | `+279.51` |
| `2SXPS MB` (`1.0-2.0 keV`, `1.4142 keV`) | `1,580` | `+0.412 +/- 0.083` | `+0.277` | `+0.865 -> -1.838` | `+333.17` |
| `2SXPS HB` (`2.0-10 keV`, `4.4721 keV`) | `1,565` | `+0.599 +/- 0.112` | `+0.444` | `+0.930 -> -1.878` | `+278.73` |

- **Paired `200x` Bootstraps (Fixed Baseline Design):** `2SXPS HB - SB` (`N = 1,554`, of which `1,330` have both mean-rate significance flags `== 1`): `d_sc = +0.250 +/- 0.074` (CI `[+0.090, +0.349]`, `0/200 <= 0`, `d_s0 = +0.234`, `200/200` valid); `det_flag == 0` (`N = 1,159`): `d_sc = +0.144` (`0/200 <= 0`; East `N = 595`: `+0.072`, `24/200 <= 0`). `eRASS1 p4 - p1` (`N = 992`): `d_sc = +0.366 +/- 0.150` (CI `[+0.122, +0.684]`, `0/200 <= 0`, `d_s0 = +0.409`, `200/200` valid); `det_like >= 6` (`N = 483`): `d_sc = +0.228` (`9/200 <= 0`, `199/200` valid zeros).
- **Full Parent-Level Resampled Energy Endpoints (`200` Draws from `3,158` `^[ABC]{3}` Parents, Seed `20261227`, Recomputing Scalers, PCA, Eligible Pairs & Spline Knots per Draw):**
  - `XRT HB - SB` (`sx_rate_sb_flag == '1'` & `sx_rate_hb_flag == '1'`, `N_obs = 1,274`): **`d_sc = +0.2709 +/- 0.0858`** (95% CI `[+0.1099, +0.4108]`, **`0/200 <= 0`**), `d_s0 = +0.2673` (CI `[+0.1428, +0.3863]`, `200/200` valid).
  - `eRASS1 p4 - p1` (`er_p1_detml >= 6` & `er_p4_detml >= 6`, `N_obs = 444`): **`d_sc = +0.2923 +/- 0.2531`** (95% CI `[+0.0477, +0.5719]`, **`2/200 <= 0`**), `d_s0 = +0.3070` (CI `[+0.0547, +0.5467]`, `200/200` valid).
- **Catalog Availability (Explicitly Separated from Flux-Limit Censoring):** Binary logistic availability models (combining exposure, pointed targeting, sensitivity, and detection criteria; NOT a per-object flux-limit censored likelihood) give `ROSAT 2RXS` (`1,200/3,371`) `AUC = 0.808 -> 0.833` (log-loss `z = +6.24`), `West eRASS1` (`1,377/1,619`) `AUC = 0.769 -> 0.795` (`z = +3.19`), and pointed `East 2SXPS` (`806/1,752`, including `tid = 3149` with populated `fx_2sxps = 0.0` vs `805` positive-flux rows) `AUC = 0.822 -> 0.826` (`z = +1.16`).

### 4.6 Zero-Shot Unadjusted vs. Offset-Recentered Transfers & Luminosity Checks

![Figure 3: Common-Baseline Model Comparison and Zero-Shot vs. Recentered Transfers](figures/fig3_zeroshot_transfers_and_models.png)

Corrupting held-out East `log_fx_2s` by `+1e6` yields **`0.0` change in BOTH training coefficients AND unadjusted predictions**.

| Transfer (`Train -> Test`) | `N_test` | Unadj `M1 / M3 R^2` | Unadj `z31` | Offsets `M0 / M1 / M3` [dex] | Recentered `M1 / M3 R^2` | Recentered `z31` | `rho` |
|---|---:|---|---:|---|---|---:|---:|
| **West eRASS1 -> East 2SXPS** | `805` | `+0.094 / +0.174` | `+4.02` | `+0.503 / +0.466 / +0.469` | `+0.052 / +0.213` | `+5.35` | `+0.425` |
| **East 2SXPS -> West eRASS1** | `1,377` | `+0.108 / +0.161` | **`+2.76`** | `-0.492 / -0.457 / -0.458` | `+0.079 / +0.184` | `+3.75` | `+0.399` |
| **West eRASS1 -> East 5XMM** | `141` | `+0.097 / +0.241` | `+3.01` | `+0.423 / +0.428 / +0.401` | `+0.145 / +0.296` | `+3.04` | `+0.553` |
| **NVSS -> SUMSS-only (West eRASS1)** | `429` | `+0.125 / +0.302` | `+4.48` | `-0.055 / -0.029 / -0.029` | `+0.118 / +0.297` | `+4.48` | `+0.525` |
| **BLL+FSRQ -> BCU (eRASS1)** | `434` | `+0.118 / +0.259` | `+2.60` | `-0.171 / -0.114 / -0.067` | `+0.059 / +0.179` | `+2.13` | `+0.374` |
| **BLL+FSRQ -> BCU (2SXPS)** | `221` | `+0.062 / +0.131` | `+0.92` | `-0.121 / -0.097 / -0.039` | `+0.044 / +0.085` | `+0.54` | `+0.400` |
| **West eRASS1 -> East 2RXS*** | `639` | `+0.003 / +0.009` | `+4.50` | `+11.246 / +11.232 / +11.194` | `+0.070 / +0.144` | `+2.17` | `+0.339` |
| **East 2SXPS -> West 2RXS*** | `561` | `-0.004 / +0.001` | `+2.64` | `+10.820 / +10.840 / +10.812` | `+0.059 / +0.015` | `-1.05` | `+0.305` |

*\*Note:* `NVSS -> SUMSS-only` splits West `eRASS1` by radio-survey availability (`601/948` NVSS rows have `dec < 0`). `log(rxs_rate)` sits ~`11 dex` above `log(F_X)` with `0.612x` slope and direct `rho = +0.65` (`N = 852`) vs `log(F_2SXPS)`. Rest-frame luminosity fits (`Gamma_X = 2.0`, `noK_GeV`, controlling for `log(1+z)`) yield `dBIC31 = +159.03` West (`N = 967`), `+162.10` East (`N = 680`), `+163.26/+163.87` under `BlazEr1` K-correction, `+145.57/+145.42` on 4LAC-only redshifts, and positive `dBIC31` across all 6 fixed-redshift shells.

### 4.7 Null Worlds, Cross-Survey RMS & Observed Outlier Properties

![Figure 4: Stress-Test Suite: 500 Nulls, 13 Sensitivity Cuts, Cross-Survey RMS & Dual-Obs Outliers](figures/fig4_adversarial_mocks_and_outliers.png)

- **`0/500` Declared Null/Impostor False Positives (`max null dBIC = -3.32` vs observed `+217.69`):** `200x` stratified perm (`-3.32`), `100x` Malmquist (`-17.95`), `100x` Galactic `N_H` (`-17.74`), `100x` linear + `t4` flares (`-6.53`). Smooth `M1_Bilinear` draws give `100/100` flips and `0/100` `dBIC3B >= 25`; `M_AddGamma` draws (Section 4.2) show why linear-null rejection alone does not separate `M3` from nonlinear `Gamma_GeV` curvature.
- **Cross-Survey RMS (`N = 742` overlap):** Residual correlation `r = 0.6881` (`0.6695` across `739` non-outliers), cross-survey RMS `0.335 dex` (`RMS/sqrt(2) = 0.237 dex`, `MAD = 0.214 dex`, `28.8%` arithmetic excess variance reduction comparing `742`-pair proxy against `1,377`-row West MSEs; equal independent epoch noise and matched bandpasses are unestablished).
- **Uncalibrated Empirical BCU Ranks (`1,167` BCUs, `outputs/bcu_xray_mechanism_predictions.csv`):** `706` low-`s`, `73` intermediate, `388` high-`s` uncalibrated `expit((s_pc1 - s_c)/w)` rank scores (no independent mechanism labels).
- **Dual-Observatory `>= 3.0` Score-Unit Same-Sign Outliers (`3/742`; `z_comb` empirical `SD = 1.4271`, NOT Gaussian sigma):**
  1. `4FGL J0622.4-6433` (`+6.44` score units): `z = 0.12889`, `FSRQ/LSP`, `cc_flags = 0000`, `w3snr = 70.1`, `ext_flg = 4`, `5XMM + BAT`.
  2. `4FGL J0617.7-1715` (`-5.65` score units): `z = 0.098`, `BLL/ISP`, `cc_flags = hh00`, `ext_flg = 5`, `w3snr = 13.9`.
  3. `4FGL J1111.5+3455` (`+5.65` score units): `z = 0.212`, `BLL/HSP`, `cc_flags = 0000`, `w3snr = 1.6`, **`ph_qual = AAUU` (W3 upper limit)**, `analysis_flags = 16`.

---

## 5. Offline Reproducibility

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
.\.venv\Scripts\python.exe -B -W error::RuntimeWarning results\wave9_quota_burn\hunt_multiwave_bounty\bundle_p2_v10\reproduce_all.py
.\.venv\Scripts\python.exe -B -W error::RuntimeWarning results\wave9_quota_burn\hunt_multiwave_bounty\bundle_p2_v10\verify_offline.py --all --verify-pin <SHA256_OF_SHA256SUMS>
```
