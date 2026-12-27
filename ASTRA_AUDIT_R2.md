A · E2 · [PHYS]

# ASTRA_R2 FINAL | Independent verification of the multiwavelength crossover

25 December 2026 | [SkyDex hunt](https://skydex.org/hunts.txt?id=multiwavelength-galaxy-connections) | `bundle_p2_v2` | Internal P2 referee review

**Hold this seal.** At fixed LAT energy flux, variability and low-energy covariates, the fitted dependence of log soft X-ray flux on LAT photon index changes sign along the radio and mid-IR sequence. I recover the reversal in two samples with zero LAT IDs in common, even when I estimate separate slopes without fitting a sigmoid. The fitted midpoint generally moves up between the soft and hard endpoints of each instrument. That second finding is more sensitive to selection.

**The three main R1 defects in the measurement have been repaired.** The rank-aware fit, target-independent forecasts and common-loss comparison all survive independent tests. The verifier also returns the exact requested machine status `CERTIFIED_MEASUREMENT_CROSSOVER_LAW` with eight true flags. I withhold release certification for separately testable reasons.

| Finding | R2 result | Consequence |
|---|---|---|
| Whole-command memory | Both sequential outer jobs exceeded 419,430,400 bytes | The worker-only check can report success when the required limit fails |
| Interaction attribution | Six reported BIC differences omit the penalty and hold the transition fixed | Two flux-interaction claims change sign under the stated criterion |
| Search and preservation | Simulation and data searches differ, six refinements failed, BAT admits a better solution, fold predictions are absent | The R1 reproducibility conditions remain partly open |
| CLI and match receipts | Required negative cases pass, but an abbreviated flag can write and two controls remain unreconciled | Restrict the parser and make the controls reproducible |
| Figures and claims | R1 clipping repairs hold, but a correlation is assigned to the wrong sample and several labels misstate their statistics | Repair the numerical annotations before distribution |

I reviewed [R1](ASTRA_R1_HUNT_MULTIWAVE_AUDIT.md), [README](bundle_p2_v2/README.md), [REPORT](bundle_p2_v2/REPORT.md), [red team](bundle_p2_v2/RED_TEAM_AUDIT.md), [Gate V0](bundle_p2_v2/GATE_V0_REPORT.md), [verdict](bundle_p2_v2/VERDICT.json), [verifier](bundle_p2_v2/verify_offline.py), [reproducer](bundle_p2_v2/reproduce_all.py), [metrics](bundle_p2_v2/outputs/verified_metrics.json), underlying tables, receipts, plots and [Scale v1.0](../../../DISCOVERY_CLASSIFICATION_SCALE.md). Section numbers below track R1. The requested grade and fingerprints were visible. Independence here means a separate calculation and independent tests, with no external validation implied.

## 1. Custody, cold execution and CLI behavior

### Byte custody passes

Before executing bundle code I checked both manifest digests externally, parsed the entries, walked the trees including empty directories, rejected reparse points and compared payloads one by one. Final checks repeated the inventories, hashes, sizes and last-write timestamps against the starting snapshots. Both originals were unchanged. All bundle execution, interception and damage tests used disposable copies in `D:/tmp_astra_hunt_multiwave_r2/`. The only delivered file is this report.

| Original | SHA-256 of root SHA256SUMS.txt | Payloads | Payload bytes | Manifest bytes | Total bytes |
|---|---|---:|---:|---:|---:|
| [bundle_p2](bundle_p2/SHA256SUMS.txt) | `7802d4f173cc1951668a9bb2d8a6032f0d4c4d96e1cc637004d84229e0a88fd8` | 18/18 | 4,557,151 | 1,744 | 4,558,895 |
| [bundle_p2_v2](bundle_p2_v2/SHA256SUMS.txt) | `a0dfa8aa1d213967b990f704b58cb0a17a5060fa4dde8766d27fcec26e43e3da` | 20/20 | 4,608,075 | 1,928 | 4,610,003 |

The only excluded file is the root manifest. No missing, mismatched, duplicate, case-colliding or unlisted entry, cache directory or bytecode file. Only `data`, `figures` and `outputs` occur below each root. The compressed master has identical digest `db4c10b8eb1cf16f3e553f786c03bc50f0e6991a63de20fe8ce342356286ea5a`. V2 has zero U+2013 or U+2014 in all 15 plain UTF-8 files, the two decompressed CSVs and decoded JSON strings. Five of five JSON files parse under RFC 8259 with additional duplicate-key and nonfinite-number rejection. Both verdict files agree, with exact middle dots and `published_or_pushed = false`. Reconcile README's "Revision 2" with machine `revision = 3` or name the distinct counters.

### Sequential replay passes for output and fails for whole-job memory

On Windows AMD64 I used the project environment, CPython 3.12.0, NumPy 2.3.5, SciPy 1.18.0, pandas 3.1.2, scikit-learn 1.9.1 and Matplotlib 3.10.8. Each fresh copy had separate temp and Matplotlib directories, user site disabled, hash seed 0, OpenBLAS, OMP and MKL limited to one thread. The invocation in each copy was

```powershell
$env:OPENBLAS_NUM_THREADS='1'
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin a0dfa8aa1d213967b990f704b58cb0a17a5060fa4dde8766d27fcec26e43e3da
```

An inherited external Python audit hook blocked resolution, connections and network sends, with dead HTTP, HTTPS and ALL proxies on loopback port 9 and no bypass. Each negative DNS preflight raised PermissionError. Only the preflights triggered a denial. This is process-level isolation for the reviewed Python code. I did not alter the host firewall or assume a native-code sandbox. Live archive and literature queries ran separately.

I launched the environment's Python executable suspended, assigned it to a new Win32 Job Object, checked membership, then resumed it. That includes the launcher, verifier, workers and test descendants, with the measuring process outside. The peak comes from `QueryInformationJobObject` class 9, after the launcher exited. It measures [job memory](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information). [Process peak working sets](https://learn.microsoft.com/en-us/windows/win32/api/psapi/ns-psapi-process_memory_counters) are separate counters, and I did not add their maxima.

| Run | Seconds | Exit | stdout / stderr B | Worker job MiB | Worker / parent working set MiB | Whole job B | Whole job MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 447.99 | 0 | 968 / 0 | 373.39 | 340.95 / 36.50 | 420,036,608 | **400.578125** |
| B | 443.50 | 0 | 968 / 0 | 373.37 | 340.88 / 37.82 | 420,102,144 | **400.640625** |
| C, minimal hook | 431.31 | 0 | 968 / 0 | 373.53 | 341.20 / 37.86 | 419,844,096 | **400.394531** |

Each of A and B started 31 processes in its job and ran two internally wiped replays, taking 142.3/154.1 and 153.7/139.3 seconds respectively. I captured the four generated trees at worker exit, before internal cleanup. In every case the four figures, five output files and root verdict matched the sealed bytes **10/10**. The four input files and reproducer also matched. I overlaid these 15 files with the six static files (four documents, verifier and manifest) and directly compared every file. **Sealed = Cold 1 = Cold 2, 21/21** for both pairs, with identical paths and directories. The six static files were carried forward. The two complete CLI input trees also remained unchanged.

The overshoots were 606,208 and 671,744 bytes. A and B measured the peak upon launcher exit, when job accounting still listed one active process. For control C I removed the worker capture callback, retained only a minimal socket-denial hook and the proxy controls, and waited for the outer job to reach zero active processes. C also had 31 processes, two 10/10 internal replays (142.5 and 142.3 seconds), an unchanged input tree and a peak 413,696 bytes over the cap. This small miss is specific to the measured environment. It persists without the copies and cannot be rounded down to a pass. Lines 363-527 of the verifier improved the labels and moved heavy work out of the parent. They enforce only the worker limit. The child is started before assignment, and a failed acquisition can leave a zero peak that passes the upper-bound test. For a successor, use a measured outer job from suspended launch to job drain, reject unavailable measurements, leave margin for startup and repeat the two cold invocations. The whole-CLI claim in red team section 1.4 fails here.

### Required failures pass, wider CLI claim fails

I compared paths, contents and last-write times immediately before and after each invocation on its own copy. In **30/30** expected failures I obtained exit 2, zero stdout bytes and zero mutations, with diagnostics on stderr.

| Independent probes | Calls |
|---|---:|
| Each of empty root `__pycache__`, empty `data/empty`, flipped Figure 2 byte, missing PNG, rogue file, rogue .pyc, unlisted nested manifest, duplicated manifest entry, extra LF in root manifest and appended JSON whitespace, through both `--check-manifest` and pinned `--all` | 20 |
| Listed nested manifest through check, unpinned all and pinned all | 3 |
| Wrong 64-zero pin with all, malformed pin, seal + all, seal + check, check + all, seal + pin, unrecognized option | 7 |

Three additional parser tests qualify that result. At verifier lines 643-661, `--se` alone abbreviates `--seal`. It exited 0, printed 107 bytes, removed an empty cache and rewrote the manifest with the same digest. Two `--verify-pin` arguments, wrong then correct, with `--check-manifest` exited 0 with 93 stdout bytes. The last pin wins. `--all --help --seal` exited 0 with 659 help bytes and no writes. This last case is normal help precedence. I found no acceptance of a single wrong pin. Disable abbreviations, reject repeated pins before any write, and specify help precedence. Authenticate the external pin and inventory independently before executing code. The optional unpinned path cannot establish origin.

Bundled counterfactuals also ran in both invocations. Permuted and forced-linear worlds gave C · E1 · [NULL] (linear Δ31 about -32.3), corrupted East gave B · E1 · [PHYS], and negative flux raised ValueError. Section 5 strengthens the built-in leakage test.

## 2. Gate V0 and priority

**The two requested corrections check out.** On 25 December around 16:06 UTC, I retrieved the [hunt listing](https://skydex.org/hunts.txt?id=multiwavelength-galaxy-connections) and the seven submission texts. The [NEOWISE variability submission](https://skydex.org/multiepoch-xray-neowise-galaxy-coupling.md) has 15 occurrences of 2SXPS, nine of CSC, six of blazar and zero of 4FGL or 4LAC. It uses XRT, CSC 2.1 and blazar exclusions. There is real archive overlap. I found no matching conditional LAT-index analysis among the seven. The other six also have no 4FGL or 4LAC mentions. Remove the extra word `galaxy` from the HI/UV filename in the Gate report. Its cited path returned 404. The [listed submission](https://skydex.org/hi-uv-extended-disk-multiwavelength-couplings.md) resolves. The [index](https://skydex.org/llms.txt) header had 2,522 findings on this read, versus 2,423 in the original snapshot. It moves.

The exact [Zenodo query](https://zenodo.org/api/records?q=%2B4LAC%20%2BX-ray%20%2Bgamma-ray&size=25) returned 15 records. The set of IDs agreed exactly with the [14:55 UTC reconciliation](bundle_p2_v2/data/gate_v0_live_receipts.json) and the 15 IDs in the report. That receipt supersedes the older zero. This confirms the search result and scope. No exhaustive clearance of all attachments, PRs or catalogs follows.

[BlazEr1 v2, especially section 5.7.1](https://arxiv.org/html/2510.25589v2) is close. It treats class-dependent LAT and X-ray flux comparisons and spectral indices. Regressing LAT flux on X-ray flux and estimating a conditional index slope at fixed LAT flux are different statistical questions. [The blazar sequence](https://arxiv.org/abs/1702.02571), [XRT, Fermi and mid-IR work](https://arxiv.org/abs/2004.02968) and [hard synchrotron emission in Mrk 501](https://arxiv.org/abs/astro-ph/9710331) constrain any priority language. The defensible novelty target is the specific radio/IR-conditioned statistic, rival fits and paired endpoint comparison. I found no exact antecedent in the material inspected. Universal priority remains unproved.

## 3. Population and archive reconstruction

### Live matches and frozen accounting

From the [public DR4 v35 FITS table](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/14yr_catalog/gll_psc_v35.fit) I selected associated, position-defined records in the stated 11 classes above 10 degrees absolute Galactic latitude. All 3,602 parent names and class codes agree out of 7,195. Maximum relative Energy_Flux100 discrepancy was about 0.000048 and maximum absolute PL_Index discrepancy about 0.000050. I used the association positions, spherical distances and nearest match with the frozen counterpart coordinates checked to four decimal places.

I queried [HEASARC TAP](https://heasarc.gsfc.nasa.gov/xamin/vo/tap) separately from the replays. For the first four tables I generated candidates via `fermilpsc` counterpart positions with one extra arcsecond, then applied the final radii locally. For 2RXS and BAT I used full catalog positions with available coordinates. The [quality supplement](bundle_p2_v2/data/xray_quality_flags_supplement.csv.gz) has one row per master ID, identical shared IDs and source names. All six sets of names agree. The checked flags agree exactly and numeric fields agree at relative tolerance 0.00001 including the missingness comparison.

| Product | Radius in arcsec | Matched parents | Verified columns or association detail |
|---|---:|---:|---|
| [eRASS1 main](https://heasarc.gsfc.nasa.gov/W3Browse/erosita/erass1main.html) | 15 | 1,447 | B1 flux, P1 to P4 flux, P1 and P4 detection likelihood |
| [2SXPS](https://heasarc.gsfc.nasa.gov/W3Browse/swift/swift2sxps.html) | 10 | 1,643 | Pow_Flux_A, three band rates and detection and rate flags, three parents with multiple candidates |
| [5XMM DR15](https://heasarc.gsfc.nasa.gov/W3Browse/xmm-newton/xmmssc.html) | 7 | 278 | EP_Flux and SUM_FLAG |
| [CSC 2.2](https://heasarc.gsfc.nasa.gov/W3Browse/chandra/csc.html) | 5 | 261 | 356 candidate pairs, 58 parents with multiple matches, BB and PL aperture flux, extent, confusion and pileup |
| [2RXS](https://heasarc.gsfc.nasa.gov/W3Browse/rosat/rass2rxs.html) | 25 | 1,303 | Count_Rate, 135,118 archive rows searched |
| [BAT 157m](https://heasarc.gsfc.nasa.gov/W3Browse/swift/swbat157m.html) | 10 | 114 | Flux and spectral index at published counterpart, median and maximum centroid offsets 1.67 and 12.57 arcmin |

BAT matching reuses catalog identification work. A positional match does not uniquely establish the X-ray emitter, particularly among the 58 CSC multiples. I did not independently redownload all ancillary photometry, Gaia solutions or the dust map in R2. I used their frozen values. The six X-ray products span five spacecraft. The 17.225 decades refer to archive coverage from 144 MHz to the 100 GeV integration bound. The primary axis uses NVSS or SUMSS and WISE. LoTSS enters a sensitivity test. Count the six supporting match catalogs separately from LAT, 4LAC and SFD.

I recover 670 flagged LAT parents. Positive parallax S/N above five or total proper motion above 3 mas/yr with nominal S/N above five removes 18. Among 3,584 survivors, 375 lack a Gaia ID, 542 lack parallax, 666 have LAT flags and 8 SBG and 6 GAL labels remain. The veto establishes a selected association sample. It cannot certify every survivor as an AGN. Of 3,371 with state, 205 have W3 S/N below two and 500 use the 843 MHz fallback at nominal 1.4 GHz, implicitly assuming a flat conversion. The missing 213 matter for generalization. West (Galactic longitude at least 180 degrees) and East share zero LAT IDs in the headline fits. West shares 742 with all-sky XRT and 559 with ROSAT. All 805 East rows occur in all-sky XRT.

### Shifted positions

As an independent check, I widened the public candidate cones to the match radius plus 121 arcsec and recomputed separations locally before and after the shift. Across the 3,602 parent positions I count 8 shifted eRASS1, 7 XRT (9 candidate pairs), 3 XMM and 2 CSC matches. Literal RA displacement would give 17 in eRASS1. My [SUMSS](https://heasarc.gsfc.nasa.gov/W3Browse/radio-catalog/sumss.html) and [Milliquas](https://heasarc.gsfc.nasa.gov/W3Browse/all/milliquas.html) checks give 731/2 and 2,620/0 real/shifted parents at 15 and 5 arcsec respectively. The [NVSS](https://heasarc.gsfc.nasa.gov/W3Browse/radio-catalog/nvss.html) control at 15 arcsec gives 2,975 real and 6 shifted parents.

### Two R1 control discrepancies remain open

1. **2RXS.** Applying the [specified shift](bundle_p2_v2/data/xmatch_purity_receipts.json) ΔRA = +120 arcsec / cos(dec) to all 3,602 yields **one** parent, 4FGL J1606.4+1814 to 2RXS J160624.0+181522 at 23.309 arcsec. I get one with rounded and original FITS positions, versus two in the receipt. A literal +120 arcsec in RA gives 40. The geometry correction is useful but leaves the discrepancy. BAT gives zero shifted matches.
2. **AllWISE and Gaia.** I count 3,440, 3,439 and 3,386 real WISE pairs inside 5.1, 5 and 3 arcsec. One lies at 5.0367. The disclosed full WISE counts 426, 415 and 151 imply 151/3,386 = 4.460%. The reported subset sequence 121, 123, 40 cannot be nested counts for identical positions as the radius shrinks. The subset note gives 40/1,128 = 3.5461%, differing from 3.543%. The 1,201 IDs and the underlying real control denominators need to be recoverable. For Gaia, 124/3,227 = 3.843% for the full control. The quoted 45/1,201 is 3.747% per attempted shift and cannot by itself justify 4.183% per real match. These are arithmetic checks of sealed controls. Single shifts are contamination diagnostics with spatially variable source densities.

Supply executable acquisition queries or a complete field, radius, tie, epoch, multiplicity and control-ID recipe for all catalogs. Include the redshift provenance and the treatment of upper limits. The new flag table and full-sample disclosures materially improve reproducibility. The bundle still starts at the merged table.

## 4. Independent reconstruction of the fitted law

### State and rank

I rebuilt masks, dust corrections, the index and colors from the master and performed an eigendecomposition on standardized negative radio-to-W1 index, W2 minus W1 and W3 minus W2. Loadings are (0.566416, 0.573841, 0.591506), explaining 72.6913%. The 1,619-source West-only axis is (0.563465, 0.572396, 0.595710), applied also to 1,752 East sources. Maximum loading movement is 0.004204. The scores matched to about 2 × 10^-15. Permuting X-ray, LAT and 4LAC inputs changed neither axis's scores. The secondary Hz axis is a fitted population mapping with scatter. Interpreting it as a directly measured synchrotron peak per object would be incorrect.

I used log10 flux, or log10 rate for 2RXS and XRT sub-bands. M0 contains an intercept, nine low-energy columns and a seven-column cubic spline with six quantile knots. M1 adds centered log LAT energy flux, PL_Index and log variability, collectively G. B and Q allow linear and quadratic slope drift. M2 adds optical-class intercepts and interactions. M3 adds `p(s) G d`, where `p(s) = expit((s - sc)/w)`. For the photon index, `beta(s) = bL + (bH - bL) p(s)`. The common midpoint sc and actual zero `s0 = sc + w ln(-bL/bH)` differ. The latter requires opposite signs. Neither is an equality of radiative components.

Two colors, the radio/W1 index and the linear spline direction are redundant in the standard design. Lines 453-560 use one truncated SVD with cutoff `max(n,p) eps sv[0]` on X1 and apply the same complement to y and pG. In a separate instrumented pass I intercepted **all 5,257 returned fits** and used direct LAPACK GELSS least squares with the corresponding relative threshold. The 5,209 ordinary designs had 20 columns, rank 16 and augmented rank 19. The 42 luminosity designs had 19 columns, rank 17 and augmented rank 20. Six extended designs had starting ranks 17, 18, 20 or 26. The projector must be rank-adaptive.

Maximum absolute RSS disagreement was 7.96 × 10^-13 for M1, 4.55 × 10^-13 for final M3 and 6.54 × 10^-13 for independently checking the final projected residual against direct full-design OLS. These tests cover every returned fit in the unperturbed pipeline, including folds, simulated draws and bootstraps. They establish the linear algebra at the returned shapes. They do not prove nonlinear optimality or test every trial grid point.

### Magnitudes and rival fits

I independently built the splines, used pivoted rank-revealing QR, profiled out the linear coefficients and used bounded L-BFGS-B with analytic derivatives in center and log width, up to 12 starts for main fits. At the released shapes all 35 direct contrasts below agreed to within 10^-11 before display rounding. Positive Δ3j favors M3, using `BIC(j) - BIC(M3) = n ln(RSSj/RSS3) - (k3 - kj) ln n`. The five nominal parameter differences are 8, 5, 2, -1 and -3.

| Sample | n | bL to bH | sc / w | s0 | Δ30 | Δ31 | Δ3B | Δ3Q | Δ32 |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|
| eRASS1 West | 1,377 | +.518 to -1.437 | .347 / .182 | .161 | 325.02 | **217.69** | 75.46 | 93.93 | 71.15 |
| 2SXPS East | 805 | +.853 to -1.718 | .515 / .181 | .388 | 216.37 | **172.20** | 43.18 | 50.16 | 65.45 |
| 2SXPS all | 1,577 | +.848 to -1.658 | .447 / .199 | .313 | 391.46 | 309.26 | 77.61 | 93.68 | 99.38 |
| 5XMM | 262 | +1.135 to -1.681 | .861 / .195 | .784 | 69.21 | 52.26 | 19.45 | 28.41 | 12.79 |
| CSC BB | 231 | +.650 to -1.708 | 1.220 / .389 | .844 | 28.76 | 25.70 | 3.49 | 11.64 | 34.20 |
| 2RXS | 1,200 | +.341 to -.986 | .667 / .297 | .352 | 168.31 | 104.19 | 15.40 | 30.87 | 17.17 |
| BAT, released solution | 111 | +.959 to +.350 | -.270 / .193 | none | -5.87 | -14.60 | -4.56 | 6.72 | -6.33 |

The RSS1 fingerprints are **299.17792 West, 9.05679 BAT and 276.06793 P4**. P4 gives Δ31 = +71.28990. East has RSS1 = 189.01621. My independent optimization recovers both headline transitions. The East index change is -2.570494, differing from -2.568 in REPORT section 1. The high-redshift West row has sc = +0.84531 at the upper search boundary and Δ31 = +15.48696.

**A test without a transition shape.** I fixed the two R1 tail cuts and refit the linear controls and G separately, reporting HC3 errors. West gives +0.496 ± 0.068 below -0.1 (658) and -1.283 ± 0.126 above 0.8 (501). East gives +0.705 ± 0.111 (370) and -1.473 ± 0.142 (328). These are within-sample checks. They make it difficult to explain the sign by the particular sigmoid optimizer. They do not select a unique functional form.

The width reaches the 0.04 interpercentile-span floor in West, East, 5XMM and BAT. Lowering it to 0.005 allows East w = 0.0710, Δ31 = +175.94, s0 = 0.397. Center and width are unidentified under zero interaction. The HC1 calculation conditions on fitted shape and uses nominal columns in its finite-sample factor. Shared training folds also correlate losses. Treat BIC, conditional errors and reported z scores as descriptive. They cannot establish calibrated post-search Gaussian significance.

### Material correction to REPORT section 4.1

The two `dbic_drop_*` fields at reproducer lines 2044-2053 are `n ln(RSS_reduced/RSS_full)` at the full-model shape. Dropping one interaction saves one coefficient. Subtract ln n to use the stated nominal BIC convention, then refit the two shape parameters in the reduced model for a model comparison. My reduced fits retained the other two interactions, the same data and bounds, with the full-model solution included as a start.

| Dropped interaction | Sample | Published calculation | With penalty, shape fixed | With penalty and refit |
|---|---|---:|---:|---:|
| LAT index | West | 239.143 | 231.916 | **231.791** |
| LAT index | East | 189.676 | 182.985 | **180.504** |
| LAT index | XRT all | 324.292 | 316.929 | **313.598** |
| LAT flux | West | 17.774 | 10.547 | **10.505** |
| LAT flux | East | 3.578 | -3.113 | **-3.120** |
| LAT flux | XRT all | 5.947 | -1.416 | **-1.534** |

The dominant index interaction survives. In East and all-sky XRT the smaller model without the flux interaction wins this comparison. The error concerns the attribution table, independent of the 35 correctly scored contrasts. Relabel the current values as fixed-shape log-likelihood gains on the twice-log scale or compute and publish the refitted differences.

### Identical held-out targets and denominator verified

I reconstructed the five shuffled folds (seed 42) in each of seven observed and three luminosity samples. Every one of 8,502 sample-row instances was tested exactly once per applicable sample, with identical held-out IDs and outcomes for all seven estimators. There is overlap across samples. I rebuilt training-knot splines, refit every linear coefficient using GELSS at the recorded fold shapes and refit histogram boosting with depth 4, 150 iterations, learning rate 0.05, minimum leaf 20 and seed 42. Every model uses `1 - MSEj/MSE0` on exactly those rows with the same held-out spline MSE0 in dex squared. Maximum discrepancy against the full-precision rerun in RMS or relative R² was under 7.1 × 10^-14.

| Held-out RMS in dex | M0 | M1 | B | Q | M2 | M3 | M4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| eRASS1 West | .49268 | .47321 | .44995 | .45207 | .44343 | .43465 | **.40529** |
| 2SXPS East | .52588 | .51134 | .46456 | .46493 | .47276 | .45400 | **.44377** |
| 2SXPS all | .51684 | .50153 | .46223 | .46254 | .46535 | .44799 | **.42585** |
| 5XMM | .60065 | .57285 | .53577 | .52592 | **.50312** | .50714 | .55720 |
| CSC | .52852 | .51234 | .50252 | .49756 | .49660 | .49370 | **.45744** |
| 2RXS | .41390 | .40073 | .38233 | .38263 | .38045 | .37915 | **.37232** |
| BAT | .41942 | .42560 | .43099 | .45623 | .41799 | .43733 | **.37637** |
| Luminosity West | .52809 | .48577 | .45647 | .46028 | .44584 | .44034 | **.42215** |
| Luminosity East | .52792 | .50439 | .46130 | .47020 | .45793 | **.44352** | .47007 |
| Luminosity XRT all | .51825 | .49297 | .45474 | .46236 | .44689 | **.436194** | .436234 |

M4 wins four of five soft/medium instruments counting XRT once, plus BAT and luminosity West. M2 edges M3 on 5XMM, R² .298 versus .287. The final luminosity difference is negligible. West and East M3 R² are .22167 and .25470 with paired loss z31 of 6.2505 and 6.3599. Against B these z values fall to 4.71 and 1.33. CSC gives just 1.09 against M1. Paired z is the mean per-source squared-loss improvement divided by its estimated standard error. A positive in-sample BIC margin need not produce a decisive held-out gain.

I also replaced the fold shape search with my own profiler. West and East RMS were stable at displayed precision. 5XMM moved from .507139 to .507178 and BAT from .437326 to .444550. The main preprocessing uses unsupervised full-sample information. Fitting PCA inside the folds gives M3 RMS .4351, .4522 and .4472 for West, East and all XRT. This addresses sensitivity to covariate sharing. **R1 requested preservation of fold-level predictions.** The seal contains aggregate metrics and selected residuals only. My reconstructed fold arrays were temporary. Include ID, fold, target, every prediction and loss or a deterministic export with a pinned digest.

### Quality stress verified

I reselected and reprofiled the rows using the supplement. CSC has 231 usable BB rows, with 56 pileup, 94 extent and 16 confusion flags overlapping. Changing BB to PL gives +25.705 to +29.522. Removing pileup leaves 175 with Δ31 +4.036 / +5.906 and Δ3B -4.918 / -5.661. Clearing all three leaves 112 with Δ31 -2.487 / -1.365. 5XMM SUM_FLAG at most one leaves 258 with +49.314. Exactly zero leaves 109 with -4.903. The expanded disclosure is correct. The cuts also change support and precision. They weaken the case for uniform replication without identifying which flags caused it.

## 5. Held-out target corruption and G4

I executed the actual transfer blocks at lines 1489-1579 and 2250-2279 twice per direction on separate data frames. Before construction of the test sample I added **1,000,000** to the eligible held-out log outcome, checked that every scored target moved by that amount and compared M0, M1 and M3 coefficients, sc, w and prediction arrays. For **eight transfers plus the West-only PCA control**, the maximum change in any coefficient or shape was **0.0**, and the maximum change in any unadjusted prediction was **0.0**. Recentered predictions moved by 1,000,000 within 3.5 × 10^-10, as expected. Independently refitting both sky directions and the West-only control and forecasting from covariates without the outcome column recovered M3 predictions within 5.4 × 10^-7 dex.

The built-in forward probe reuses a test frame prepared before corruption and T6 checks summaries. This broader test directly exercises the actual prediction path. It verifies value independence conditional on membership. Eligibility still requires an observed outcome. Recentered scores fit a separate intercept using each test set and belong in a calibration diagnostic.

| Training to test | n | Raw M3 R² | Raw z31 | Recentered M3 R² | Recentered z31 |
|---|---:|---:|---:|---:|---:|
| West to East | 805 | .173720 | 4.01756 | .212922 | 5.34631 |
| East to West | 1,377 | .160751 | **2.76484** | .183758 | 3.74664 |
| West to East 5XMM | 141 | .240517 | 3.01044 | .295815 | 3.04302 |
| NVSS to SUMSS, West | 429 | .302025 | 4.48294 | .297225 | 4.47789 |
| BLL + FSRQ to BCU, West | 434 | .258669 | 2.59938 | .179024 | 2.12571 |
| BLL + FSRQ to BCU, XRT | 221 | .130671 | .92183 | .084706 | .53987 |
| West to East 2RXS | 639 | .009361 | 4.49521 | .144168 | 2.16585 |
| East to West 2RXS | 561 | .001354 | 2.63822 | .014510 | -1.04666 |
| West-only PCA to East | 805 | .173766 | 4.01906 | .213545 | 5.29470 |

M0, M1 and M3 offsets are +.50318, +.46596, +.46948 dex forward and -.49220, -.45659, -.45770 reverse. The large offsets caution against absolute flux prediction. Count-rate transfers differ in units by roughly 11 dex. Their raw loss comparisons are unsuitable as evidence of flux calibration. The "North" NVSS training set includes 601 of 948 sources south of declination zero. Name this split by radio availability.

**Pass under revised G4.** Forward requires R² at least .15 and z at least 3.5. Reverse requires .12 and 2.5 raw, plus .15 and 3.5 recentered. The two auxiliary raw R² values must reach .20 and both leakage differences must be zero. All pass. The reverse value 2.7648396 rounds to **2.76**, as in the machine rationale, versus 2.77 in the brief, README and REPORT. It remains below three. The flag `strict_unadjusted_bidirectional_z3_met` is correctly false. Thresholds revised after R1 describe the observed evidence and provide no prospective retest of the original rule.

I perturbed reverse z to 2.499999 in memory, then separately set the prediction-leakage difference to 10^-8. Each produced 7/8 and `PARTIAL_MEASUREMENT_CROSSOVER_LAW` while retaining `accepted_discovery = true` and A · E2. Exactly 2.50 restores G4 with all else fixed. Lines 824-830 permit partial acceptance with G1, G2, G7 and at least six passes. Consumers requiring certification must test exact status and all eight flags. A target-leakage failure should explicitly disqualify the affected forecast.

## 6. Energy, selection and the BAT counterexample

### Paired shifts

The [eRASS1 P1 band](https://heasarc.gsfc.nasa.gov/W3Browse/erosita/erass1main.html) has geometric midpoint √(0.2 × 0.5) = 0.31623 keV. The four individually populated bands give sc = .306, .303, .386, .632. The first step goes down slightly. XRT gives .342, .412, .599. On identical sources across all bands I get eRASS1 n = 977, .287, .291, .391, .648 and XRT n = 1,554, .337, .410, .586. The two-band eRASS1 set is larger. In the order P1 to P4, SB, MB, HB, the sample sizes are 1,243, 1,359, 1,354, 1,076, 1,570, 1,580, 1,565. The individual 60-draw SDs are .104, .083, .097, .157, .088, .083, .112. The corresponding Δ31 values are +163.04, +179.01, +152.49, +71.29, +279.51, +333.17 and +278.73. The geometric midpoint is a plotting convention. Response and spectrum affect effective energy.

I checked the resampled arrays and independently refit the endpoint pairs. The release resamples common row indices with replacement, holding the original spline basis, centering and PCA fixed. Intervals below are the release's empirical percentiles. The final count concerns the midpoint difference.

| Hard minus soft | n | Δsc | 95% interval | Δs0 | Draws Δsc ≤ 0 |
|---|---:|---:|---|---:|---:|
| XRT HB minus SB | 1,554 | +.24959 ± .07337 | [.091, .350] | +.23426 | 0/200 |
| XRT East | 790 | +.11924 | [.034, .358] | +.15113 | 0/200 |
| eRASS1 P4 minus P1 | 992 | +.36635 ± .14997 | [.122, .684] | +.40909 | 0/200 |
| eRASS1 P3 minus P1 | 1,222 | +.07752 | [-.034, .226] | +.07935 | 14/200 |
| XRT both detection flags zero | 1,159 | +.14442 | [.034, .355] | +.18545 | 0/200 |
| Same flags, East only | 595 | +.07176 | [-.109, .430] | +.13627 | 24/200 |
| Both eRASS1 likelihoods at least 6 | 483 | +.22829 | [-.014, 1.242] | +.25955 | 11/200 |

The principal intervals for changes in the slope zero, Δs0, are [.123, .332] and [.161, .689]. In the last row only **198/200** draws have both zeros defined. Its [.033, .735] interval for Δs0 conditions on those draws. Export that denominator. The bright-half changes are +.353 (776) and +.447 (496). Bright plus likelihood selection gives +.327 for 396 but hard-band Δ31 = -1.07. Requiring significant XRT mean rates in both bands gives 1,330 and +.238. These are different selections. [2SXPS](https://heasarc.gsfc.nasa.gov/W3Browse/all/swift2sxps.html) mean band rates do not ensure contemporaneous visits. The frozen parent includes 141 and 313 zero fluxes in P1 and P4. A log fit excludes them.

**Fresh bootstrap challenge.** I used NumPy default_rng seed 20261225, 200 paired resamples per row in the following order, relearned sample scalers, G centers and spline knots, retained the PCA axis, and profiled each band independently with five starts plus the observed fit. Equal-tailed 95% intervals follow. The counts are for nonpositive Δsc.

| Sample | Δsc interval | Count | Δs0 interval | Valid zeros |
|---|---|---:|---|---:|
| XRT | [.098, .387] | 0 | [.132, .363] | 200 |
| P4 minus P1 | [.091, .678] | 1 | [.155, .732] | 200 |
| XRT East, both flags zero | [-.042, .375] | 24 | [.041, .319] | 200 |
| P4 and P1 likelihood cut | [-.024, 1.746] | 10 | [.049, .797] | 199 |

The primary endpoint tendency survives. G5 requires both Δsc above .10 with nonpositive fractions at most .01 for XRT and .02 for eRASS1. Both the original and the fresh resamples clear those thresholds. The stricter East and eRASS1 midpoint intervals include zero. The long tail and occasional missing zero matter. Zero of 200 in a particular resampling run cannot establish a zero population probability, strict monotonicity, simultaneity or immunity to censoring.

### BAT 157m

**Only absence of BIC support for the interaction is established.** RSS itself decreases. The released BAT solution at sc = -.26953 and w = .19319 has RSS3 = 8.355356 and Δ31 = -14.59971. A concrete admissible counterexample is sc = q95 = 2.173531689 and w = .04(q95 - q05) = .193194207. Direct OLS there yields **RSS3 = 8.308839, Δ31 = -13.98000, bL = +.6895 and bH = +5.0239**. This improves the objective, with only six observations above the center. I do not claim a unique global optimum. Even the sign-preserving alternative radically changes the high-state coefficient. The narrow BAT conclusion survives.

Of 111 objects, 31 exceed s = .5 and 18 exceed 1.5. The restricted estimate -.136 ± .309 uses a smaller control set. Twenty-six of 28 HSPs have BAT index above two, with median 2.38 versus 1.70 in 72 LSPs. These spectral differences and limited high-s support make a physical switch-off inference especially weak.

I replayed 250 injections per condition on the actual BAT covariates, with fitted M0, .30 times centered log LAT flux, index slope `.80 + db p(s)`, w = .20 and Gaussian errors at the fitted M0 RMS. The joint event is negative fitted high-s slope and Δ31 > 10. The implementation tests the high sign only in the first part, so name that event explicitly.

| Injected center | db | High slope negative, sealed | Joint, sealed | Joint, observed-data search |
|---|---:|---:|---:|---:|
| .50 | -2.0 | 250 | 105/250 | 105/250 |
| .50 | -2.5 | 250 | 208/250 | 208/250 |
| 1.50 | -2.0 | 190 | **2/250** | 2/250 |
| 1.50 | -2.5 | 206 | **7/250** | 7/250 |
| Constant | 0 | 45 | 0/250 | 0/250 |

Thus 42.0% and 83.2% fall to **0.8% and 2.8%** under the shifted alternatives. These fractions apply to this noise model and selection. The constant case produces 18% negative high slopes. Repeating the fit with the observed-data search changes the last three sign counts to 195, 208 and 46. My separate multistart analysis also preserved every joint count and found 49 negative high slopes in the constant case.

For the 110 paired sources I regressed log BAT minus log XRT on the common design at (.50, .20). A pseudoinverse and leverage-adjusted HC3 covariance give **+1.436244 ± .889982**, nominal 95% [-.30812, 3.18061], maximum leverage .91155. HC1 alone gives .53557. Separate released free fits yield Δ31 -14.378 and -.540. The contrast includes zero and is highly leverage-sensitive. These data cannot demonstrate extinction or equality between bands.

## 7. Luminosity, catalog inclusion, search and controls

### Distances and selection

I recovered log luminosities to within 2.8 × 10^-13 dex using independent flat ΛCDM distances (H0 = 70, Ωm = .3). The primary X-ray proxy assumes photon index 2, the LAT proxy omits K correction and log(1+z) is controlled. For a power law and the same numerical band limits, the energy-flux correction factor is `(1+z)^(Gamma-2)`. An imposed X-ray index depending on s and a LAT correction depending on the predictor can mechanically alter correlations. These are model-dependent luminosity proxies.

The frozen redshift rule prefers positive 4LAC, then Milliquas, and uses .002 < z < 6. I count 2,359 in range, 574 fallback-only positive redshifts and 106 positive pairs differing by over .1. West, East and all XRT have n = 967, 680, 1,292 and Δ31 +159.03, +162.10, +297.51. The imposed-index and LAT K variant gives +163.26 and +163.87. The 4LAC-only variant gives +145.57 and +145.42 for 733 and 568. In the 4LAC-only West sample M2 beats M3 (Δ32 -18.23, RMS .41894 versus .43736). Survival versus M1 is the robust claim.

The redshift slices are **flux fits**. Below .3, from .3 up to but excluding .8 and at least .8, West gives +26.17, +26.52, +15.49 and all XRT gives +38.87, +48.16, +74.40. The final West slice has 336 objects, only 28 above s = .5, with fitted +.418 to -.948. Its boundary center +.845 cannot precisely locate a high-redshift break.

I independently rebuilt fivefold penalized logistic fits with training-fold center selection, fixed width .35, and the separate full-sample coefficient diagnostic at (.50, .35). Both sets of six plotted bin coefficients and errors match within 10^-10. The standard errors use a curvature approximation. The z values compare **log loss**.

| Catalog | Populated / eligible | AUC M1 to M3 | Gain in bits per row | z | Index slope limits |
|---|---:|---|---:|---:|---|
| West eRASS1 | 1,377 / 1,619 | .76860 to .79468 | .01862 | 3.19 | +1.43 to -4.59 |
| All 2RXS | 1,200 / 3,371 | .80825 to .83334 | .03782 | 6.24 | +1.55 to -4.89 |
| East 2SXPS | 806 / 1,752 | .82220 to .82592 | .00512 | 1.16 | -.65 to -3.57 |

The binary outcome is a populated field, including one XRT zero excluded by the log fit. East shows no sign flip. Pointing, coverage, exposure, catalog threshold and population enter this response. The exercise models availability and cannot recover latent fluxes or a censored-sample law without limits, sensitivity maps and an observation model.

### Null controls and numerical comparability

I preserved the exact simulated input arrays during the temporary trace. On the same 500 null/impostor draws, 100 smooth rivals and 1,250 BAT injections I reran the observed-data search and also used an independent pivoted-QR multistart search with explicit boundary checks. This tests the effect of the search without confounding a new random draw.

| World | Draws | Maximum Δ31 with observed-data search | Δ31 > 10 |
|---|---:|---:|---:|
| Joint G permutation in s deciles | 200 | -3.3243 | 0 |
| Flux selection and permutation | 100 | -17.9543 | 0 |
| Dust term and permutation | 100 | -17.7375 | 0 |
| Linear with t4 excursions | 100 | -6.5277 | 0 |
| Fitted M1_Bilinear plus noise | 100 | +199.5902 | 100 |

The alternate search preserved all counts and the pooled null maximum to four decimals. In the smooth rival **100/100** show a fitted reversal, **100/100** exceed ten versus M1 and **0/100** reach +25 versus B, maximum Δ3B -4.528. The observed +75.46 and +43.18 margins against B carry information that a sign flip alone lacks. G7 tests only the first four groups. Their 0/500 cannot be extrapolated to a global false-alarm probability for an entire hunt, the choice of axes or all eight gates. The dust simulation is a simple E(B-V) term, without a survey response or spatially resolved absorption model.

**R1's identical-search requirement remains open in the release.** The same projector and allowed parameter box do not ensure identical searches. At lines 473-511 the main grid is 35 × 14 and the fast grid 21 × 8, both starting widths at .06 of the span and ending at .55. One Nelder-Mead refinement allows .04 to 1.0, with center from q05 to q95. Main versus fast limits are 300 versus 180 iterations, x tolerances 10^-7 versus 10^-5 and objective tolerances 10^-9 versus 10^-7. Folds, bootstrap draws, nulls and injections use fast mode. I observed six unsuccessful solver returns consumed without a success check, four permutations and two dust draws. The largest absolute change in a simulated BAT Δ31 was 4.10 under matched search. The headline decisions proved robust in my reruns. Check convergence, compare boundary solutions, preserve failure and retry counts, and apply one documented selection rule to the quantities compared.

### Robustness masks

I independently reconstructed all 13 sensitivity rows. The order below groups related comparisons. Each cell gives n and Δ31.

| Cut or additional information | n | Δ31 |
|---|---:|---:|
| Absolute latitude at least 20 degrees | 1,144 | +180.89 |
| At least 30 degrees | 882 | +146.73 |
| WISE within 3 arcsec, clean flags, W3 S/N at least 2 | 1,147 | +192.01 |
| Point-like eRASS1 | 1,362 | +229.01 |
| LAT flags clear | 1,143 | +183.85 |
| Joint clean including latitude at least 20 degrees | 803 | +129.11 |
| BLL and FSRQ West | 921 | +148.09 |
| BCU West | 434 | +20.00 |
| BCU XRT | 221 | -.76 |
| Add 4LAC peak frequency and peak flux | 1,068 | +124.26 |
| Add LoTSS and radio slope, XRT | 804 | +160.65 |
| Negative radio/W1 index as state, West | 1,377 | +166.12 |
| Same state, East | 805 | +114.69 |

G8 selects four of these comparisons, joint clean, 4LAC, LoTSS and single-coordinate West. The single coordinate still retains other baseline covariates. The 10- and 16-knot alternatives give West/East +211.51/+175.59 and +212.03/+170.21. LAT PowerLaw-only gives +91.34/+72.65. BLL-only gives -2.38/+22.29, FSRQ-only -12.57/-14.18 with just 10/5 above s = .5. The population mixture and limited within-class overlap matter for interpretation.

## 8. Physical interpretation and downstream uses

**What this measures.** A larger PL_Index means a softer fitted LAT spectrum. At the same measured GeV energy flux, variability index and low-energy baseline, softer LAT sources tend to have higher measured soft X-ray output at low s and lower output at high s. In West the pooled M1 index slope is -.345, while the M3 log-flux coefficient stays positive, +.288 to +.698. The marginal X-ray versus LAT log-flux correlation is +.192. A pooled fit conceals heterogeneity. The opening assertion in REPORT that global regressions destructively cancel opposing behaviors goes beyond what those numbers establish. No decomposition of another study's flux regression was performed.

A changing mix of synchrotron and inverse-Compton contributions could yield this pattern. So could changing class mixture, Doppler factors, host contamination, curvature, flux-index error covariance and selection on noncontemporaneous states. The parent includes 2,229 power laws, 1,366 log parabolas and seven cutoff spectra. One LAT index and band-integrated X-ray products cannot decompose the components. The sign of a partial derivative across objects also does not tell how a particular jet moves in time. Keep sc, s0, the inferred population peak and a physical emission crossover distinct.

**Variability.** Among 742 matched objects, regressing log XRT on a constant, log eRASS1 and s leaves RMS .334724 dex. Dividing by √2 gives .236686 dex and the reported robust scale is .21407 dex. The reported 28.818% follows from `(.242730 - .188923) / (.242730 - .056020)`. This subtracts a proxy derived on the overlap from full-West out-of-fold variances. It requires equal independent noise, comparable bandpasses, negligible differential calibration and negligible other errors. Even the regression slope need not equal one. This arithmetic and the caveat pass. Intrinsic steady-state variance remains unidentified.

**BCUs.** Of 1,309 surviving BCUs, 1,167 have s. I reproduce the [score table](bundle_p2_v2/outputs/bcu_xray_mechanism_predictions.csv) and West sigmoid thresholds .30 and .70, yielding 706 low, 73 intermediate and 388 high. West training includes 434 BCUs. The XRT-only BCU Δ31 is -.76. The empirical rank labels are appropriate. The inherited filename and p-prefixed columns can still suggest mechanism probabilities. There are no independent mechanism labels, calibration curves or validated classification errors.

**Dual-observatory residuals.** Rebuilding the paired out-of-fold residuals and median/MAD scales gives 3/742 same-sign pairs at three units in each and 6/742 at 2.5. IDs and numeric residuals match the [six-row output](bundle_p2_v2/outputs/dual_obs_decoupled_outliers.csv) within rounding. The correlation is .688148 and the measured SD of `(z_er + z_2s)/sqrt(2)` is **1.4271**. Even with standardized marginals the variance of this sum is 1 + r. Replace the remaining "sigma" claims in REPORT section 4.5 with score units. No Gaussian tail probability or multiplicity-adjusted significance has been established.

| Source | Combined score | Observed properties worth checking |
|---|---:|---|
| 4FGL J0622.4-6433 | +6.439 | z .12889, FSRQ/LSP, WISE extent flag 4, BAT and XMM |
| 4FGL J0617.7-1715 | -5.655 | z .098, BLL/ISP, WISE hh00, extent flag 5 |
| 4FGL J1111.5+3455 | +5.653 | z .212, BLL/HSP, W3 S/N 1.6, LAT flags 16 |

The prior physical diagnoses have been removed from the reported tags. These properties motivate image, association and spectral checks. No object-specific radiation diagnosis follows.

## 9. Native 1:1 visual inspection

I reviewed all four PNGs at one image pixel per sampled pixel in 14 unscaled tiles spanning the canvases. I separately intercepted the final 300 dpi draw, checked text and legend boxes, marker extents, bar and curve geometry, and regenerated **4/4 byte-identical** PNGs. For each plate the clear outer margins to ink at RGB minimum below 250 were 12, 13, 11 and 13 pixels left, top, right and bottom. I found no remaining R1 edge clipping or data hidden by the relocated legends or key. Several numerical and labeling issues remain.

**[Figure 1](bundle_p2_v2/figures/fig1_sign_reversal_phase_transition.png), 3780 × 2760.** All seven bins per sky, medians, two coefficients and HC1 errors agree with independent fits within 10^-10. The diagnostic mapping is log10 ν = 14.00525 + .71093 s, r = .77404. The six survey curves and legends are clear. In D all 657 + 502 markers fit, with minimum clearance about 31 pixels and no marker under the legend. The three prior high-index points and two low residuals are visible. The +.37 / -1.29 lines are univariate residual trends at sc ± .45, explaining the slight count difference from the fixed cuts in section 4. Disclose the +.05 East bin displacement in A and B. The color boundary in A marks West sc = .347, while the West slope crosses zero at .161. Label the boundary. "Simultaneous" in B could be read as a timing claim. "Jointly fitted" is precise.

**[Figure 2](bundle_p2_v2/figures/fig2_energy_crossover_ladder.png), 4140 × 1440.** P1 is at .3162 keV on the geometric axis. The monotonic, simultaneous and BAT switch-off assertions are gone from this plate. A shows the corrected individual fits and paired contrasts. B contains both 200-draw histograms with positive minima .07812 and .02451. The legend crosses the upper part of a reference line without hiding histogram bars. C discloses the +.06 shift and labels log-loss z correctly. **Correct B's "mean/SD".** The plotted +3.4 and +2.4 divide the observed point estimates by the bootstrap SDs. The actual bootstrap means .22658 and .36494 divided by their SDs give 3.088 and 2.433. Label the displayed numbers as observed shift / bootstrap SD.

**[Figure 3](bundle_p2_v2/figures/fig3_zeroshot_transfers_and_models.png), 4200 × 1710.** All 30 bars in A use common MSE_0. B contains 16 recentered bars, six raw M3 diamonds for flux and no misleading count-rate diamonds. The labels clear the legend and right boundary. The post-veto slope is dynamic, .611955 for 852 positive pairs, versus .615456 on 823 state-complete and .579446 on 396 complete West pairs. **The attached ρ = +.30 is wrong for the named data.** Lines 1249-1255 combine the 852-pair flux-to-rate slope with the 561-row East XRT to West 2RXS transfer statistic, ρ = .304655 between the predicted increment and M0 residual. Direct Spearman correlation of log XRT flux and log 2RXS rate on the named 852 is **+.648671**. Print +.65 or omit ρ there. Move the note off the vertical zero line.

**[Figure 4](bundle_p2_v2/figures/fig4_adversarial_mocks_and_outliers.png), 3960 × 2760.** A and B now specify BIC(M1) - BIC(M3) with the correct sign. The null maximum rounds to -3.3 beside +217.7. B contains 13/13 keyed cuts, including the small negative final bar. The title now has about 258 pixels of right-side ink clearance. C identifies the equal-noise proxy and the 28.8% arithmetic. D has 739 other and three flagged points. The numbered margin key and legend cover zero markers, which clear the axes by at least 63 pixels. **The legend pairs n = 739 with r = .69 from all 742.** The 739 alone give .66946, rounding to .67. Label the full-sample value separately or recompute for the subset. Use score units in the key.

## 10. Scale v1.0 ruling and disposition

I checked the eight predicates against the reconstructed quantities and the decision branches at reproducer lines 769-837. For G1 and G2 each sky must have bL > .20, bH < -.80, Δ31 at least 100, Δ3B at least 25 and z31 at least 4.5. G3 uses the inclusive instrument samples. G6 uses the two primary luminosity fits, West eRASS1 and all-sky 2RXS availability. The hard A and E2 ceilings and the returned measurement status agree with the code.

| Gate | Independent finding |
|---|---|
| G1 | Pass. West sign, Δ31, bilinear margin and paired loss meet the rule. |
| G2 | Pass. The second sample is source-disjoint and meets the same thresholds. |
| G3 | Pass on the specified inclusive masks and fitted BAT signs. Clean subsets and BAT power limit generalization. |
| G4 | Pass as revised. Unadjusted reverse transfer fails the old three-unit criterion. |
| G5 | Pass on the specified endpoint samples. Stronger cuts expose sensitivity. |
| G6 | Pass for luminosity proxies and catalog availability. A latent-flux selection correction remains open. |
| G7 | Pass for four specified West controls. The matched-search rerun preserves this decision. |
| G8 | Pass for four named cuts out of thirteen. The BCU-only XRT test provides no BIC support. |

**A · E2 · [PHYS]** applies to the measured conditional index-slope reversal with a qualified endpoint trend in these samples. The scientific decision for other investigators is to include and test state-dependent index terms when modeling soft X-ray output of comparable LAT associations. Under [Scale v1.0](../../../DISCOVERY_CLASSIFICATION_SCALE.md), the quantified inversion in [#93](https://github.com/macrogrants/skydex/pull/93) is a useful A anchor. The [#800](https://github.com/macrogrants/skydex/pull/800) reference case identifies the spectral line in four distinct lensed images across eight exposures and two orientations. This study has yet to change such a reference. PHYS fits the spectral interaction under test. Separate instruments and skies, smooth and class competitors, matched-search controls, independent refits and sealed local replication support E2. The evidence for a specific radiation origin, physical BAT extinction or calibrated individual classifications reaches at most E1. The visible requested grade precludes a blinded second reading.

**What could overturn or raise the grade.** The release team should freeze transformations, masks, band conversions, coefficients, uncertainty predictions and tail cuts before examining a new exposure-matched population with independently checked counterparts. Precise same-sign partial slopes below -.1 and above .8 inconsistent with the fitted reversal would defeat the generalization. A flat or negative displacement in a response-matched test would separately challenge the energy trend. A material predictive gain over strong common-loss rivals on untouched data or a successful quantitative prediction of the energy-dependent zero that changes a reference could justify S. Discriminating emission components needs measured X-ray slopes, curvature and contemporaneous spectra with responses and selection modeled. E3 requires a qualifying independent external result on the same measurement or documented acceptance under the scale.

**Before a new seal**, the release team should bring the whole job under the cap, enforce unambiguous read-only verification, correct interaction attribution, use and document comparable converged searches, preserve the paired fold predictions, and reconcile the match controls and figure annotations. Retain the successful rank, leakage, common-loss, quality and BAT controls. Record an external digest for the corrected successor and repeat the cold and negative tests. The present seal reproduces the measurement and also reproduces the errors. Neither the eight flags nor the local success message tests every release requirement.

VERDICT: ASTRA_NEEDS_FIX
