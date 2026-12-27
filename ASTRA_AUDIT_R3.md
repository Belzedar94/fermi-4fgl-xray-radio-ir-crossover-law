A · E2 · [PHYS]

# ASTRA_R3 FINAL | Multiwavelength galaxy connections

**Hold revision 4 for correction.** I recover a sign change in the partial slope of log soft X-ray flux with respect to the LAT photon index at fixed LAT energy flux, variability and low-energy covariates. It appears in two disjoint sky samples, persists in separate tail regressions without a sigmoid and survives a matched-search rerun. The soft-to-hard displacement is credible on the primary paired masks and less secure under stronger detection cuts. This is a between-source measurement on selected catalog associations. An emission mechanism, temporal transition and universal energy law remain open.

The [machine verdict](bundle_p2_v3/VERDICT.json) is reproducible in full, including `revision=4`, `accepted_discovery=true`, `CERTIFIED_MEASUREMENT_CROSSOVER_LAW`, 8/8 true gates and `published_or_pushed=false`. Two [Round 2](ASTRA_R2_HUNT_MULTIWAVE_AUDIT.md) requirements fall outside those gates. Both have concrete counterexamples in this seal.

| R2 item | R3 disposition | Decisive observation |
|---|---|---|
| Outer memory, custody and cold identity | Closed | 308.09 and 308.85 MiB, zero active at final query, 22/22 identical in both jobs |
| CLI abbreviations, duplicates, mixtures, directory closure and leakage | Closed for the specified tests | Read-only rejection in real subprocesses. Nonzero measured leakage disqualifies |
| Reduced-model BIC and hard-band boundary | Closed in computation | Six penalized shape refits. BAT minimum recovered on the upper center and lower width bounds |
| Common grid, convergence and identical search | **Partial** | 0/5,480 final solver failures. Observations receive three local starts, most comparison draws one. Matching the starts changes fitted values |
| Fold export, valid-zero counts, labeling, URL and four figures | Closed with minor precision notes | All 8,502 rows checked, one undefined paired zero isolated, all four rasters inspected at native scale |
| Shifted catalog controls and acquisition provenance | **Open** | One east-shifted 2RXS match versus two recorded. Impossible nested AllWISE subset counts. Missing subset IDs and unexplained denominators |

I read the [README](bundle_p2_v3/README.md), [science report](bundle_p2_v3/REPORT.md), [remediation claims](bundle_p2_v3/RED_TEAM_AUDIT.md), [Gate V0](bundle_p2_v3/GATE_V0_REPORT.md), verdict, [verifier](bundle_p2_v3/verify_offline.py), [analysis code](bundle_p2_v3/reproduce_all.py), R2 and [Scale v1.0](../../../DISCOVERY_CLASSIFICATION_SCALE.md). This review used independent calculations as well as replay and instrumentation. The proposed grade was visible in the brief, so the review was unblinded. The audit date was 2026-12-27 UTC. All execution, downloads, mutation tests and intermediate products were confined to `D:/tmp_astra_hunt_multiwave_r3/`. The sole deliverable is this report outside all three bundles.

## 1. Custody and full command execution

I hashed the original manifest bytes against the three external pins, parsed the paths separately, recomputed every payload hash and compared the enumerated trees in both directions. Each manifest used LF and a final newline. The only subdirectories were `data`, `figures` and `outputs`. I found zero extra or missing paths, duplicate names, case collisions, reparse points or cache directories.

| Bundle | SHA-256 of SHA256SUMS.txt | Payloads | Bytes including manifest |
|---|---|---:|---:|
| `bundle_p2` | `7802d4f173cc1951668a9bb2d8a6032f0d4c4d96e1cc637004d84229e0a88fd8` | 18/18 | 4,558,895 |
| `bundle_p2_v2` | `a0dfa8aa1d213967b990f704b58cb0a17a5060fa4dde8766d27fcec26e43e3da` | 20/20 | 4,610,003 |
| [bundle_p2_v3](bundle_p2_v3/SHA256SUMS.txt) | `87a392e58dc2c804c4b15f18d9ecb305140591397ae8eca0861b028fef609ed7` | 21/21 | 5,488,017 |

V3 contains 5,485,981 payload bytes plus the 2,036-byte manifest. I decoded all 15 plain UTF-8 files including the manifest and all three inflated CSV streams. Zero U+2013 or U+2014 characters, including decoded JSON strings. All five JSON files pass strict RFC 8259 parsing with additional duplicate-key and nonfinite-number rejection. The other four files are PNGs. Both verdict copies are identical. All four frozen data files are identical to v2. I compared the original bundles' hashes, sizes and last-write times again at close.

### Independent outer job accounting

I used 64-bit Windows build 19045, CPython 3.12.0 from the project environment, NumPy 2.3.5, SciPy 1.18.0, pandas 3.1.2, scikit-learn 1.9.1 and Matplotlib 3.10.8. Each fresh copy ran the following command with `OPENBLAS_NUM_THREADS=1`, OMP and MKL also set to one, hash seed zero, no user site and fresh temporary and Matplotlib directories.

```text
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin 87a392e58dc2c804c4b15f18d9ecb305140591397ae8eca0861b028fef609ed7
```

Each invocation had dead HTTP, HTTPS and ALL proxies on loopback port 9 with no bypass. An inherited external Python audit hook blocked resolution, connections and network sends. The negative DNS preflight was the sole denial per environment. This tests Python process isolation. It makes no claim about native-code firewall enforcement or a flushed OS page cache. Public archive checks ran separately.

For each command I created a new outer Win32 job and started the interpreter suspended. I assigned it, checked membership and exactly one active process, then resumed it with prior suspend count one. I recorded separate output streams, waited for process exit, polled basic job accounting until `ActiveProcesses == 0`, then read [PeakJobMemoryUsed](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information) from extended accounting before closing the job. The limit was 419,430,400 bytes. Both jobs still showed one active process at launcher exit. I started the second only after the first drained.

| Sequential outer job | Seconds | Total processes | Final active | Peak bytes | Peak MiB | rc | stdout / stderr bytes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cold 1 | 507.450 | 45 | 0 | 323,055,616 | 308.0898 | 0 | 1,017 / 0 |
| Cold 2 | 505.664 | 45 | 0 | 323,850,240 | 308.8477 | 0 | 1,017 / 0 |

**Pass with at least 91.15 MiB spare.** Each command performed two internal full-wipe runs, taking 167.8 / 172.4 and 173.1 / 171.4 seconds. The verifier's child peaks were 278.78 and 279.67 MiB. The outer values above include the launcher, verifier, workers and other descendants. Working sets were never added to estimate commit.

I captured both internal trees in each job before cleanup. Each regenerated 11 files from scratch, comprising the root verdict, six output files and four figures. The analysis script and four data inputs were carried in. I added the six static files omitted from the worker directory, comprising four documents, verifier and manifest, from the independently checked command copy. **Sealed == Cold 1 == Cold 2, 22/22 files byte for byte**, for both internal runs of each command. All four assembled trees also passed the external pin. Neither command copy changed. This distinguishes regeneration of 11 products from validation of all 22 files.

### CLI and verification contracts

On separate disposable copies I ran 54 external probes plus three clean-tree repeats. I snapshotted paths, bytes, sizes and modification times immediately before and after each command. All 57 snapshots were unchanged. Of these, 52 exited 2 with zero stdout and a diagnostic on stderr, three printed help and two were successful pin checks.

- `--se`, `--ch`, `--a`, `--ver`, unknown flags, missing, malformed and wrong pins, repeated modes and duplicate `--verify-pin` with spaces or equals signs all failed. I tested both orders of good and bad pins, two good pins and incompatible seal, check, all and pin combinations.
- Both manifest checking and pinned full verification rejected empty root and nested `__pycache__`, an unrelated empty directory, altered PNG or JSON bytes, rogue files, bytecode, a missing figure, a nested manifest, a listed nested manifest, a duplicate entry and an extra blank line. Unpinned full verification also rejected the listed nested manifest.
- Help is order dependent. `--all --help --seal` printed help and exited 0. `--all --seal --help` failed before reaching help. Both were read-only. The README's precedence statement merits this qualification.
- The built-in permutation and linear controls returned C · E1 · [NULL], East corruption returned B · E1 · [PHYS], and negative flux raised `ValueError`. Target leakage is tested separately in section 5.

**Limits of the software claim.** The actual eight values are JSON booleans. In a direct isolated unit test of [the hygiene routine](bundle_p2_v3/verify_offline.py#L329), replacing a true gate with integer 1 in both test verdicts still passed. Truthiness and Python equality permit that substitution. Empty, missing and string-valued gate mutations failed at the subsequent parity assertion. Partial and disqualified status failed the explicit status check. External pinning protects these bytes. For a strict schema compare the exact key set, require `is True` for every flag and use an explicit parity error independent of optimized Python.

On Windows the inner wrapper checks suspended assignment and drains its child job. Its [error paths](bundle_p2_v3/verify_offline.py#L602) merit hardening. Declare `ResumeThread` with unsigned DWORD return before testing `0xFFFFFFFF`, handle `WAIT_FAILED` separately from timeout, and check `GetExitCodeProcess` success. These are source-review findings about exceptional paths. Both measured outer runs succeeded.

## 2. Priority, parent sample and archive controls

### What the hunt can support

The corrected [HI/UV link](https://skydex.org/hi-uv-extended-disk-multiwavelength-couplings.md) returned HTTP 200 and 15,161 bytes. The [live official hunt](https://skydex.org/hunts.txt?id=multiwavelength-galaxy-connections) listed nine submissions on this check. The sealed seven are a dated December 25 snapshot. [ALFALFA pair centroids](https://skydex.org/alfalfa-pair-centroids.md) and [xCOLD GASS redshifts](https://skydex.org/xcoldgass-co21-redshift-audit.md) are the two additional entries. I fetched all nine texts. None contained 4FGL or 4LAC. The [X-ray and NEOWISE study](https://skydex.org/multiepoch-xray-neowise-galaxy-coupling.md) does share 2SXPS and Chandra data. I recovered the same 15 record IDs for the [specified Zenodo query](https://zenodo.org/api/records?q=%2B4LAC%20%2BX-ray%20%2Bgamma-ray&size=25).

[BlazEr1 v2, section 5.7.1](https://arxiv.org/html/2510.25589v2) already considers class-dependent gamma-ray and X-ray fluxes and indices. The [blazar sequence literature](https://arxiv.org/abs/1702.02571) also bears directly on the interpretation. The narrow contribution here is a particular conditional derivative along a radio/IR axis, tested against continuous rivals and paired band endpoints. A reversed regression or class-wise correlation answers a different question. I found no exact antecedent in this comparison. Text searches, a finite set of records and a dated receipt cannot establish universal priority or official acceptance.

### Independent reconstruction

I selected associated, position-defined objects with absolute Galactic latitude above 10 degrees in the eleven specified classes in the [public DR4 v35 FITS file](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/14yr_catalog/gll_psc_v35.fit), SHA-256 `e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6`. Of 7,195 entries the same 3,602 names and class codes survived. The maximum discrepancies were 4.761e-5 relative in Energy_Flux100 and 5.000e-5 absolute in PL_Index. Four-decimal counterpart coordinates reproduce the [master](bundle_p2_v3/data/fermi_17decade_master_raw.csv.gz). Its SHA-256 is `db4c10b8eb1cf16f3e553f786c03bc50f0e6991a63de20fe8ce342356286ea5a`. The [quality supplement](bundle_p2_v3/data/xray_quality_flags_supplement.csv.gz) joins 1:1 on all 3,602 IDs with agreement on shared columns.

I reproduce 670 nonzero LAT flags before the Gaia veto. Positive parallax significance above five or proper motion above 3 mas/yr with nominal significance above five removes 18. Of 3,584 survivors, 375 lack Gaia IDs, 542 lack parallax, 666 have LAT flags, eight are labeled SBG and six GAL. Among 3,371 with state, 205 have W3 S/N below two and 500 use 843 MHz in the nominal 1.4 GHz index. Missing photometry removes 213. The frequency span of 17.225 decades is archive coverage. The primary state uses NVSS or SUMSS and WISE. LoTSS is a sensitivity covariate and 100 GeV an integration limit.

I used public HEASARC TAP positions from `fermilpsc` to retrieve candidates out to the nominal radius plus 121 arcsec for the first four tables. I searched full 2RXS and BAT counterpart lists. After restricting to the DR4 parent IDs I computed real and shifted separations locally and selected the nearest per parent. All six sets of unshifted IDs and names matched. The numeric checks in the last column gave zero mismatches at relative tolerance 1e-5 with zero absolute tolerance. I treated blank flags as missing, including three CSC blanks each for confusion and pileup.

| Public table | Radius in arcsec | Real parents / pairs | East parents / pairs | Frozen fields checked against archive |
|---|---:|---:|---:|---|
| `erass1main` | 15 | 1,447 / 1,447 | 8 / 8 | B1 flux, P1 through P4 flux, P1 and P4 detection likelihood |
| `swift2sxps` | 10 | 1,643 / 1,654 | 7 / 9 | Pow_Flux_A, SB, MB and HB rates, SB and HB detection and rate flags, Detect_Flag |
| `xmmssc` | 7 | 278 / 278 | 3 / 3 | EP_Flux, SUM_FLAG |
| `csc` | 5 | 261 / 356 | 2 / 2 | BB and power-law aperture flux, extent, confusion, pileup |
| `rass2rxs` | 25 | 1,303 / 1,304 | 1 / 1 | Count_Rate |
| `swbat157m` | 10 | 114 / 115 | 0 / 0 | Counterpart position, Flux and Spectral_Index |

Three XRT and 58 CSC parents have multiple candidates. BAT uses the catalog's assigned counterpart, inheriting its identification. Agreement with a nearest-neighbor table alone cannot establish the true emitter. I used the sealed radio fluxes, photometry, Gaia astrometry, dust, 4LAC and redshift data in fitting. I did not independently reacquire every ancillary measurement.

### A reproducible failure of R2 closure

The [match receipt](bundle_p2_v3/data/xmatch_purity_receipts.json) still has SHA-256 `df44221aff47288c3d10032edd32c40bac4b2f33f6722bd6b2a8d6301794334b`, byte-identical to v2. [REPORT line 38](bundle_p2_v3/REPORT.md#L38) repeats the subset counts. The remediation audit leaves out R2's explicit control objections.

**2RXS.** I retrieved `name, ra, dec, count_rate` from [HEASARC rass2rxs](https://heasarc.gsfc.nasa.gov/W3Browse/rosat/rass2rxs.html) via [TAP](https://heasarc.gsfc.nasa.gov/xamin/vo/tap), in disjoint `dec >= 0` and `dec < 0` queries to avoid row truncation. I used 74,539 + 60,579 = 135,118 unique objects, nearest unit-vector chord converted to spherical separation, radius 25 arcsec. The real sample yields 1,303 parents, 1,304 pairs, zero nearest-name disagreements and zero rate discrepancies.

At fixed declination, adding `120 / (3600 cos(dec))` degrees in RA yields **one parent and one pair**. ID 2246, 4FGL J1606.4+1814, matches 2RXS J160624.0+181522 at 23.308775 arcsec. The next closest is 38.277014 arcsec. This gives 1/1,303 = 0.07675% against the receipt's 2/1,303 = 0.153%. Literal RA +120 arcsec yields 40. Reversing the direction gives two with the master coordinates. That coincidence cannot establish what generated the receipt.

Unrounded DR4 positions also give one east match at 23.469788 arcsec. For the real sample two near-edge associations cross the radius, J0258.1+2030 from 24.890 to 25.094 arcsec and J1407.1+5312 from 24.988 to 25.111 arcsec. This explains why coordinate precision matters for the real count and fails to explain two east matches.

**AllWISE and Gaia.** I independently queried [IRSA TAP](https://irsa.ipac.caltech.edu/docs/program_interface/TAP.html) with the public counterpart positions rounded to four decimals and the two parallel shifts. I collected candidates within 0.0017 degrees from `allwise_p3as_psd` and `gaia_dr3_source`, evaluated great-circle distances locally and counted distinct parent IDs per radius. The full controls agree exactly.

| Table and radius in arcsec | Real parents | East parents | East pairs | West parents | East / real |
|---|---:|---:|---:|---:|---:|
| AllWISE 5.1 | 3,440 | 426 | 428 | 363 | 12.384% |
| AllWISE 5.0 | 3,439 | 415 | 416 | 349 | 12.067% |
| AllWISE 3.0 | 3,386 | 151 | 151 | 135 | 4.460% |
| Gaia DR3 3.0 | 3,227 | 124 | 145 | 104 | 3.843% |

The outermost frozen AllWISE match is 5.036723 arcsec. For a fixed 1,201-row subset, 121, 123, 40 shifted matches in decreasing radii violate set inclusion. The receipt's `40/1128` gives 3.54610%. A different calculation, `(40/1201)/(3386/3602)`, gives 3.54302%. Gaia `45/1201` gives 3.74688% per attempted shift. Multiplying 45 by three and dividing by 3,227 gives 4.18345%. Similarly `3*121/3440` gives 10.55233%. These are possible reconstructions, with different denominators. No subset list or rule selects them. Even the simple zero-based every-third-row subset returns 126, 123, 40 and 46 Gaia east matches.

Use the verified full-parent diagnostics or supply exact control IDs, one common selection, real and shifted matches at each radius and executable denominators. Record coordinate precision, epoch, catalog versions, field names, radii, ties, multiplicities, nondetections, upper limits and redshift precedence in a rebuild recipe. The sealed pipeline starts at merged tables. A single offset probes local coincidences with variable depth and density. Calling its complement a calibrated posterior purity overstates the test. The receipt fractions never enter the fitted likelihood, and tighter photometric cuts below retain the reversal.

## 3. Independent physical and numerical reconstruction

I derived the veto, dereddened colors, radio-to-W1 index, log variables and masks separately from the tables. An eigendecomposition of the standardized negative index and two negative colors gives the positive-oriented PC1 loadings (0.566416, 0.573841, 0.591506), explaining 72.6913%. Using only the 1,619 West objects gives (0.563465, 0.572396, 0.595710), maximum change 0.004204. The axis has an empirical relation to 4LAC log peak frequency, `14.00525 + 0.71093 s` with r = 0.77404. Scatter and the radio-frequency fallback preclude an exact frequency conversion.

I independently built the cubic spline with six quantile knots and linear extrapolation. M0 contains the intercept, nine low-energy columns and seven spline columns in flux space. M1 adds centered log LAT energy flux, PL_Index and log variability, collectively G. B and Q add linear and quadratic slope drift. M2 adds class terms and interactions. M3 adds `p(s) G d` where `p(s) = expit((s - sc)/w)`. The photon-index slope is `bL + (bH - bL) p(s)` in dex per index unit. The common midpoint sc differs from `s0 = sc + w ln(-bL/bH)`, which requires opposite signs. Neither parameter locates equality of emission components.

For my independent fit I used pivoted QR to residualize, least squares for the interaction coefficients, analytic profile gradients and bounded L-BFGS-B from 11 centers crossed with three widths (0.04, 0.14 and 0.50 of the q05 to q95 span). I solved the full matrices again by LAPACK GELSS. This provides an independent check on the release search. I computed `Delta3j = BIC(j) - BIC(M3) = n ln(RSSj/RSS3) - (k3-kj) ln(n)`, using parameter differences 8, 5, 2, -1 and -3 against M0, M1, B, Q and M2 respectively.

| Flux or rate sample | n | bL to bH | sc / w | s0 | Delta31 | Delta3B | Delta3Q | Delta32 |
|---|---:|---|---|---:|---:|---:|---:|---:|
| West eRASS1 | 1,377 | +0.518 to -1.437 | 0.347 / 0.182 | 0.161 | +217.69 | +75.46 | +93.93 | +71.15 |
| East 2SXPS | 805 | +0.853 to -1.718 | 0.515 / 0.181 | 0.388 | +172.20 | +43.18 | +50.16 | +65.45 |
| All 2SXPS | 1,577 | +0.848 to -1.658 | 0.447 / 0.199 | 0.313 | +309.26 | +77.61 | +93.68 | +99.38 |
| 5XMM DR15 | 262 | +1.135 to -1.681 | 0.861 / 0.195 | 0.784 | +52.26 | +19.45 | +28.41 | +12.79 |
| CSC 2.2 | 231 | +0.650 to -1.708 | 1.220 / 0.389 | 0.844 | +25.70 | +3.49 | +11.64 | +34.20 |
| 2RXS rate | 1,200 | +0.341 to -0.986 | 0.667 / 0.297 | 0.352 | +104.19 | +15.40 | +30.87 | +17.17 |
| BAT 157m | 111 | +0.689 to +5.024 | 2.174 / 0.193 | undefined | -13.98 | -3.94 | +7.34 | -5.71 |

West RSS1 / RSS3 = 299.177921 / 248.813102 and East = 189.016212 / 146.402368. East bH minus bL is -2.57049, consistent with the corrected -2.570 at the displayed precision. With no interaction, sc and w are unidentified. West, East, XMM and BAT hit the width floor. In the release's relaxed-floor East test, w moves from 0.1815 to 0.0710 and Delta31 to +175.94. Treat transition sharpness, asymptotic slopes, nominal information penalties and post-fit standard errors accordingly.

**Shape-independent check.** I refitted all linear controls with spline knots recomputed separately below s = -0.1 and above s = 0.8. West yields +0.498 ± 0.068 (658) and -1.280 ± 0.129 (501). East gives +0.693 ± 0.113 (370) and -1.434 ± 0.144 (328). These are HC3 errors. One low-tail East leverage reaches 0.9991, so that error estimate deserves caution. Both signs survive a different model of the transition.

**Quality and selection.** I independently reselected and refitted the flag cuts. For CSC, 56 pileup, 94 extent and 16 confusion flags overlap. Replacing BB flux with power-law flux gives +29.52. Removing pileup leaves 175 and Delta31 +4.04 / +5.91, Delta3B -4.92 / -5.66. Clearing all three leaves 112 and Delta31 -2.49 / -1.37. XMM SUM_FLAG at most one leaves 258 with +49.31. Exactly zero leaves 109 with -4.90. These smaller samples provide weak evidence for the selected form and have changed support.

Requiring West absolute latitude at least 20 degrees, clean LAT flags, zero eROSITA extent, WISE `cc_flags=0000` and W3 S/N at least two gives Delta31 +129.11, +118.51 and +107.99 as the match radius decreases from 3 to 1 to 0.5 arcsec (803, 774, 745). In a separate two-sky test with a 1 arcsec match, W3 S/N at least three, clean contamination and LAT flags and WISE `ext_flg=0`, West gives +101.28 (673) and East +65.66 (409), both with reversal. These tests reduce concern that loose WISE matches alone manufacture the effect. The BLL-only West / East results of -2.38 / +22.29 and FSRQ-only -12.57 / -14.18 leave population mixture and restricted state coverage live alternatives.

### Interaction attribution

[Lines 2409 to 2419](bundle_p2_v3/reproduce_all.py#L2409) retain all three main effects, remove only one interaction and reoptimize both shape coordinates. The reduced fit has one fewer coefficient. I independently calculated `n ln(RSS_reduced/RSS_full) - ln(n)`.

| Sample | Omitted interaction | Reduced sc / w | Reduced RSS | BIC difference |
|---|---|---|---:|---:|
| West | LAT index | 0.239831 / 0.181709 | 295.976866 | +231.791003 |
| East | LAT index | 0.125978 / 0.181465 | 184.730694 | +180.504080 |
| All XRT | LAT index | 0.044397 / 0.178588 | 369.371751 | +313.597519 |
| West | LAT flux | 0.333557 / 0.181709 | 252.037958 | +10.504907 |
| East | LAT flux | 0.521239 / 0.181465 | 147.053298 | -3.119611 |
| All XRT | LAT flux | 0.431246 / 0.182914 | 302.467512 | -1.533949 |

The three index claims pass. The flux signs and reduced fits pass. The West decimal is a minor reporting defect. Direct rounding of +10.504906652 to hundredths gives **+10.50**. The requested +10.51 is consistent with rounding through +10.505. Use +10.505 or +10.504907 to avoid ambiguity. East and all-sky XRT favor dropping the flux interaction. These are conditional model comparisons and provide no causal decomposition.

### BAT boundary, leverage and power

I recovered RSS1 = 9.0567909, q05 = -2.6563235, q95 = 2.1735317 and minimum width 0.1931942. The best solution I found sits at q95 and the width floor, RSS3 = **8.3088386**, Delta31 = **-13.980005**, bL = +0.6895 and bH = +5.0239. Only six observations lie above the midpoint. The second solution at sc = -0.269528 has the same width, RSS3 = **8.3553561**, Delta31 = **-14.599711**, bL = +0.9588 and bH = +0.3501. Its center is interior and its width is on the boundary. The release isolates it with a q90 center cap. My broader search also found it. Finite searches provide no proof of global optimality.

Both RSS values improve on M1. Replace "no fitted improvement" and equivalent wording in the report, README and rationale with **no BIC support for M3 over M1**. On 110 paired BAT and XRT objects I obtain a +1.436 ± 0.890 change contrast at (0.50, 0.20), HC3, approximate 95% interval [-0.31, +3.18], maximum leverage 0.912.

With 250 injections per condition the counts meeting bH < 0 and Delta31 > 10 are 105 and 208 for changes -2.0 and -2.5 centered at 0.50, falling to 2 and 7 at 1.50. In the constant +0.80 control 50/250 yield negative bH and zero pass jointly. The code counts a negative high endpoint and a BIC gain. All joint successes in these runs also had positive bL. The hard band has little power against a shifted transition. A physical switch-off remains unestablished.

## 4. Convergence, matched search and null calibration

### What the counter measures

I instrumented the analysis in a separate process, retaining the inputs' byte digests, call sites, start counts, bounds, solver returns and selected shapes. The ordinary instrumented run reproduced all six output files. For all **5,264** fitted problems I independently solved the full matrices at the returned shapes with GELSS, relative cutoff `max(n,p) times machine epsilon`. Maximum absolute residual-sum discrepancies were 8.53e-13 for M1 and 5.69e-13 for M3. The ranks (M1, augmented) were (16,19) for 5,210, (16,18) for six reduced fits, (17,20) for 43, (18,21) for one, (20,23) for two and (26,29) for two. Rank 16 describes the ordinary 20-column design with redundant color, radio and spline directions. The SVD correctly adapts to other designs.

The common 35 by 14 grid includes the 0.04 span width floor and the center bounds q05 and q95. Its widths end at 0.55 span. The refinement permits widths up to one span. The fast normal-equation grid is followed by direct least-squares reevaluation of its five leaders. The reduced comparisons also include the full shape as a candidate. The explicit narrow-width and center-capped diagnostics change the box by design.

| Stage | Entered | Successful | Unsuccessful |
|---|---:|---:|---:|
| Nelder-Mead, 300 iterations, x tolerance 1e-7, objective tolerance 1e-9 | 5,480 | 5,415 | 65 |
| Nelder-Mead retry, 800 | 65 | 3 | 62 |
| Bounded Powell, 500 | 62 | 62 | 0 |

I confirm **0/5,480 final convergence failures** in the sealed search. This is 5,480 start sequences and 5,607 solver returns. No final start in that run returned the out-of-box penalty. The reported convergence count is valid evidence about termination.

### Why identical search remains open

[REPORT line 46](bundle_p2_v3/REPORT.md#L46) claims one search across observations, folds, bootstraps, nulls and injections. [The starting rule](bundle_p2_v3/reproduce_all.py#L623) always takes the best checked grid point. Only `multistart=True` adds two separated candidates. I observed **108 fits with three starts and 5,156 with one**, exactly accounting for 5,480.

- The main [observed fit](bundle_p2_v3/reproduce_all.py#L781) and observed [paired endpoints](bundle_p2_v3/reproduce_all.py#L2019) use three. The corresponding [fold fit](bundle_p2_v3/reproduce_all.py#L819) and [paired draws](bundle_p2_v3/reproduce_all.py#L2025) use one.
- The [permutations and mocks](bundle_p2_v3/reproduce_all.py#L2244), including the bilinear rival, and [BAT injections](bundle_p2_v3/reproduce_all.py#L2593) use one. The observed comparison therefore has more opportunities to escape a local minimum. A common grid and tolerance alone cannot ensure the same search.

I reran the pipeline in scratch changing only the in-memory call argument to `multistart=True` for every fit. All 5,264 input digests matched in sequence across X0, G, s, y and the interaction columns. This controlled for random draws, fold assignment and conditioning. There were 15,792 starts, 108 retries, 88 Powell calls and 15,988 solver returns. The matched run produced a byte-identical verdict and BCU table. The metrics, model comparison, fold predictions and dual-survey table changed.

| Family | Fits improving Delta31 by more than 1e-6 | Largest increase | Maximum Delta31, sealed to matched |
|---|---:|---:|---:|
| State-decile permutations | 28/200 | 0.250180 | -3.324267 to -3.324267 |
| Flux selection | 13/100 | 0.060786 | -17.954288 to -17.954288 |
| Galactic dust proxy | 11/100 | 0.052998 | -17.758619 to -17.737418 |
| Linear plus t4 flares | 15/100 | 0.006013 | -6.527732 to -6.527730 |
| Smooth bilinear rival | 6/100 | 0.003581 | +199.590244 to +199.590244 |
| BAT injections | 130/1,250 | 0.583230 | +70.540800 to +70.540800 |
| Individual fits in paired draws | 460/2,800 | 1.039724 | +437.107118 to +437.107118 |
| Single-band bootstrap | 53/420 | 0.177927 | +416.620701 to +416.620701 |
| Main and variant fits at the standard fold call site | 8/70 | 0.004301 | +265.528059 to +265.528059 |

All four null families together still produced zero of 500 above +10 and the same negative maximum to six places. In both runs all 100 smooth bilinear worlds produced a sigmoid reversal and exceeded +10 against M1, while zero beat the generating bilinear form by at least 25. This gives the West and East margins against B particular weight. Zero of 500 is conditional on four generators, shared inputs and selected thresholds. It is inadequate as a universal false-positive probability or a trials correction for the hunt. The selection and dust simulations do not jointly model the LAT flux-index error covariance, spatial sensitivity, targeting or source variability.

Four individual BAT high-end signs changed while the five aggregate joint counts stayed fixed. The eRASS1 P4 minus P1 midpoint interval's lower endpoint changed from 0.099544 to 0.121846. P3 minus P1 changed from 15 to 14 nonpositive draws. East and XMM M3 fold RMS changed from 0.453996 to 0.453999 and 0.507116 to 0.507178. Across the export 826 M3 predictions changed by more than 1e-6, maximum 0.00858176 dex.

**Additional boundary test.** Three extra starts in the matched run returned `success=True` at objective `1e18` in the flux-selection family, zero-based full fit indices 3529, 3548 and 3613. Each began on a center boundary with `exp(log(w_lo)) - w_lo = -2.77556e-17`. The [objective](bundle_p2_v3/reproduce_all.py#L631) treated that width as infeasible. The initial grid and clamped direct residual comparison protected the selected results. These three cases occurred only in the extended experiment. Validate the returned objective and bounds explicitly, compare in log width or handle roundoff at the boundary, and record failed or penalized starts separately from selected fits.

One reproducible starting rule throughout the comparison, enforced at the call sites, would close this issue. My matched run establishes the stability of the central decision under that repair. It cannot change which searches produced the sealed draws.

## 5. Fold export, leakage and transfer

The [compressed prediction table](bundle_p2_v3/outputs/oof_predictions_all_models.csv.gz) has SHA-256 `d367e0625710edfb278370be6b2a16db1acb2f9c7a3b5ff0e3a8cf202927f119`, matching the manifest and [metrics](bundle_p2_v3/outputs/verified_metrics.json). I verified 8,502 complete rows, 19 columns, 10 samples, 2,490 distinct IDs and names, no duplicate sample-ID keys and one test fold per row. West and East share zero LAT IDs. West shares 742 with all-sky XRT and 559 with 2RXS. All 805 East IDs occur in all-sky XRT.

I rebuilt the log targets, shuffled fivefold splits with seed 42, spline knots from each training fold, all linear predictions and the histogram gradient booster (150 rounds, depth four, learning rate 0.05, minimum leaf 20, seed 42). For M3 I used the instrumented full-precision training shapes and independently refit the coefficients. The default transformations use sample-wide predictor scaling, centering and state. The fold-specific PCA sensitivity fits give M3 RMS 0.4351 West, 0.4522 East and 0.4472 all XRT.

Maximum absolute discrepancies for 59,514 predictions and 59,514 squared losses were each below 5.001e-9, and below 5.000e-9 for targets. Squaring differences between already rounded fields gives discrepancies up to 3.921e-8, consistent with propagated decimal precision. All 150 comparisons of RMS, relative R squared and paired scores agreed to within 4.97e-7. I used `1 - MSEj/MSE0` on the same held-out targets and `z31 = mean(loss1 - loss3) / SE(loss1 - loss3)`. Shared training sets and model selection limit a formal significance interpretation.

| Sample | n | RMS M0 | M1 | B | Q | M2 | M3 | M4 | M3 relative R squared | z31 | z3B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| West eRASS1 | 1,377 | .49268 | .47321 | .44995 | .45207 | .44343 | .43465 | .40529 | .2217 | 6.25 | 4.71 |
| East XRT | 805 | .52588 | .51134 | .46456 | .46493 | .47276 | .45400 | .44377 | .2547 | 6.36 | 1.33 |
| All XRT | 1,577 | .51684 | .50153 | .46223 | .46254 | .46535 | .44799 | .42585 | .2487 | 8.42 | 4.17 |
| 5XMM | 262 | .60065 | .57285 | .53577 | .52592 | .50312 | .50712 | .55720 | .2872 | 3.32 | 2.70 |
| CSC | 231 | .52852 | .51234 | .50252 | .49756 | .49660 | .49370 | .45744 | .1274 | 1.09 | 0.76 |
| 2RXS | 1,200 | .41390 | .40073 | .38233 | .38263 | .38045 | .37915 | .37232 | .1609 | 5.37 | 1.94 |
| BAT | 111 | .41942 | .42560 | .43099 | .45623 | .41799 | .44455 | .37637 | -.1234 | -1.17 | -1.09 |
| Luminosity West | 967 | .52809 | .48577 | .45647 | .46028 | .44584 | .44034 | .42215 | .3047 | 5.49 | 2.53 |
| Luminosity East | 680 | .52792 | .50439 | .46130 | .47020 | .45793 | .44352 | .47007 | .2942 | 6.51 | 1.98 |
| Luminosity all XRT | 1,292 | .51825 | .49297 | .45474 | .46236 | .44689 | .43619 | .43623 | .2916 | 8.27 | 1.93 |

M4 wins both primary flux samples, all-sky XRT, CSC, 2RXS, BAT and West luminosity. M2 wins XMM. M3 wins the other two luminosity samples, by only 0.00004 dex for all XRT. East z3B = 1.33 gives weaker held-out discrimination against a smooth drift than its in-sample BIC margin suggests. A useful interpretable interaction can coexist with a better predictor.

### Intervention on held-out outcomes

I ran the actual [transfer block](bundle_p2_v3/reproduce_all.py#L1859) and [West-only PCA control](bundle_p2_v3/reproduce_all.py#L2656) on independent data frames before and after adding **1,000,000** to eligible held-out log targets, before constructing the test frames. I checked the disjoint masks and that every scored target moved. Across eight transfers plus the PCA control, the largest change in the M0, M1 and M3 training coefficients including sc and w was **0.0**. The largest change in any unadjusted prediction was **0.0**. Offset-adjusted predictions moved by 1,000,000 to within 3.5e-10. This tests value independence conditional on membership. Availability and positivity of the target still condition the scoring population.

| Direction | Test n | Raw M3 relative R squared | Raw z31 | Fitted M3 offset, dex | Recentered relative R squared | Recentered z31 |
|---|---:|---:|---:|---:|---:|---:|
| West eRASS1 to East XRT | 805 | .173720 | +4.017563 | +.469483 | .212922 | +5.346312 |
| East XRT to West eRASS1 | 1,377 | .160751 | **+2.764839** | -.457700 | .183758 | +3.746641 |
| West eRASS1 to East XMM | 141 | .240517 | +3.010438 | +.400896 | .295815 | +3.043021 |
| West NVSS to SUMSS-only | 429 | .302025 | +4.482944 | -.028745 | .297225 | +4.477893 |

Reverse rounds to **+2.76** and remains below three. `strict_unadjusted_bidirectional_z3_met=false` is correct. The revised, retrospective G4 passes. Recentered scores consume test outcomes for the intercept and serve as calibration diagnostics. The radio split concerns survey availability, with 601/948 NVSS training sources at negative declination. Transfers to 2RXS count rates involve an approximately 11 dex unit offset. The East-to-West recentered 2RXS z31 is -1.05. Its residual rank correlation cannot substitute for an absolute cross-band flux prediction.

I separately changed each leakage metric to 1e-8 and to the smallest positive binary64 value, about 5e-324. All four trials gave G4 false, 7/8, `accepted_discovery=false`, C · E1 · [NULL] and **`DISQUALIFIED_TARGET_LEAKAGE`**. With leakage zero and reverse z31 set to 2.499999, the classifier returned `PARTIAL_MEASUREMENT_CROSSOVER_LAW` with seven passes and acceptance true. At 2.50 it restored certification. Consumers must check exact status and every gate. The supplied metrics reproduce the entire original verdict dictionary.

## 6. Energy, distance and selection

I rebuilt the paired summaries from the returned shapes for all seven sets. Each resample uses the same source indices in both bands and holds the original PCA, scaling and spline basis fixed. The following intervals are empirical percentiles across 200 draws. The last two columns concern different quantities.

| Harder minus softer band | Paired n | Observed change in sc | Bootstrap SD | 95% interval for change in sc | Nonpositive sc shifts | Valid s0 pairs |
|---|---:|---:|---:|---|---:|---:|
| XRT HB minus SB | 1,554 | +.249586 | .073762 | [.090199, .349377] | 0/200 | 200/200 |
| East XRT | 790 | +.119237 | .078738 | [.034284, .357588] | 0/200 | 200/200 |
| eRASS1 P4 minus P1 | 992 | +.366353 | .150181 | [.099544, .683635] | 0/200 | 200/200 |
| eRASS1 P3 minus P1 | 1,222 | +.077430 | .066013 | [-.034016, .226205] | 15/200 | 200/200 |
| XRT zero detection flag | 1,159 | +.144414 | .091175 | [.033778, .365452] | 0/200 | 200/200 |
| East XRT zero detection flag | 595 | +.071764 | .165511 | [-.144327, .333841] | 24/200 | 200/200 |
| eRASS1 both likelihoods at least six | 483 | +.228289 | .387283 | [-.007445, 1.242496] | 9/200 | **199/200** |

In the last row, zero-based draw 138 has P4 slopes -0.04903 and -1.14331. Its zero is undefined. The midpoint remains defined. `boot_n_valid_s0=199` correctly limits the zero-shift interval [.043962, .734942]. Both matched and sealed runs identify the same invalid draw. The primary observed s0 displacements are +.234258 [.118433, .332257] and +.409091 [.159727, .688584]. Observed midpoint shifts divided by bootstrap SD are 3.3837 and 2.4394.

For the all-band common sets the midpoint sequences are .337, .410, .586 for XRT (1,554) and .287, .291, .391, .648 for eRASS1 (977). With separate masks eRASS1 P2 lies slightly below P1. The bright plus likelihood-cut eRASS1 intersection has 396 objects and P4 Delta31 -1.07. Band response, absorption, detection thresholds, sparse hard-band support and the lack of per-visit alignment in the merged XRT means all matter. The evidence supports a tendency between endpoints. Per-step monotonicity and contemporaneous source evolution require other data.

**Distance.** I rebuilt flat Lambda-CDM distances with H0 = 70 and matter density .3, using positive 4LAC redshift first, then Milliquas, with 0.002 < z < 6. There are 2,359 usable redshifts, 574 Milliquas-only cases and 106 catalog disagreements above 0.1. The baseline uses X-ray index 2, no GeV index-dependent K correction and a log(1+z) control. I obtain Delta31 +159.03, +162.10 and +297.51 for West, East and all XRT. The replayed varying-index and GeV K variant gives +163.26 and +163.87 and the 4LAC-only variant +145.57 and +145.42 in the primaries. All six redshift-shell contrasts are positive. High-redshift West has only 28/336 above s = 0.5. Luminosity proxies remain vulnerable to common distance factors and redshift selection.

**Catalog availability.** I independently refit the fivefold penalized logistic models, choosing centers on training log loss from 0 to 1.2 in steps of 0.1 at width .35. The full-sample coefficient diagnostic fixes (.50, .35). West eRASS1 gives 1,377/1,619, AUC .7686 to .7947, gain .018624 bits and log-loss z = 3.190. All-sky 2RXS gives 1,200/3,371, .8082 to .8333, .037817 bits and z = 6.238. East XRT gives 806/1,752, .8222 to .8259, .005122 bits and z = 1.162. ID 3149, 4FGL J1456.0+5051, has a populated zero XRT flux and contributes only to availability. The latter diagnostic uses field presence. Exposure, targeting and depth enter that event. A censored flux likelihood with source-specific limits would address a stronger question.

## 7. Residuals, score interpretation and native visual QA

On the 742-object overlap, regressing log XRT on a constant, log eRASS1 and s gives an eRASS1 coefficient of 0.82583 and RMS 0.334724 dex. RMS divided by sqrt(2) is 0.236686 dex. The code's 1.4826 times median absolute residual about zero divided by sqrt(2) gives 0.214070. Centering first on the residual median would give 0.215859. The 28.818% calculation follows from `(0.242730 - 0.188923)/(0.242730 - 0.056020)`. It applies an overlap estimate to full-West variances. Independent equal noise, equivalent bandpasses and negligible calibration and model errors are unverified. Intrinsic variability and steady emission remain unidentified.

I standardized the West and all-XRT M3 fold residuals separately by the respective median and 1.4826 times median absolute deviation before matching. The [dual-survey table](bundle_p2_v3/outputs/dual_obs_decoupled_outliers.csv) reproduces six same-sign objects at 2.5 score units and three at 3.0. Their combined scores are +6.43872 (ID 166, WISE extension flag 4), -5.65458 (1183, hh00 and extension 5) and +5.65298 (2722, W3 S/N 1.6 and LAT flag 16). The combined score `(z_er + z_2s)/sqrt(2)` has empirical SD **1.427078**. The components are correlated and MAD scaling does not impose unit variance. These values support triage without Gaussian tail or multiple-testing claims.

Of 1,309 surviving BCUs, 1,167 have state. Recomputing both sigmoid coordinates reproduces the [BCU scores](bundle_p2_v3/outputs/bcu_xray_mechanism_predictions.csv) within 5e-7, with 706 low, 73 intermediate and 388 high using the West 0.30 and 0.70 cutoffs. The field `p_prefixed_score_type` identifies `uncalibrated_empirical_rank`. This is a monotone state score. The West fit contains 434 BCUs, XRT BCU-only Delta31 is -0.76, and the archive provides no independent mechanism labels for calibration.

### Native image inspection

I inspected all pixels at native 1:1 across 17 unscaled tiles, verified the tiles against the decoded PNG arrays, and instrumented a separate render to check plot geometry. All four rerenders matched the originals byte for byte. With a visible-ink threshold of any RGB channel below 250, the outer left, top, right and bottom margins were 12, 13, 11 and 13 pixels on every figure.

| Figure | Native dimensions | Inspection result |
|---|---|---|
| [1. Sign reversal](bundle_p2_v3/figures/fig1_sign_reversal_phase_transition.png) | 3,780 by 2,760 | **Pass.** A and B label the East display offset `x+0.05`. A distinguishes the West color boundary `s_c = 0.347` from `s0 = 0.161`. B reads "Jointly Fitted". C plots the BAT center-interior solution and explicitly identifies the q95 boundary result. D has 657 and 502 markers at sc ± 0.45, at least 29.2 px clear of the axes with zero legend hits. |
| [2. Energy ladder](bundle_p2_v3/figures/fig2_energy_crossover_ladder.png) | 4,140 by 1,440 | **Pass.** B labels "obs shift / boot SD", +3.4 and +2.4. The histogram densities peak at 6.4102 and 3.2108 inside 0 to 7.8. The legend clears the tallest bar by 51.5 px. Only reference lines continue behind it. |
| [3. Transfers](bundle_p2_v3/figures/fig3_zeroshot_transfers_and_models.png) | 4,200 by 1,740 | **Pass.** B separates post-veto direct `N=852 rho=+0.65` from East-to-West 2RXS transfer `N=561 rho=+0.30`. The note starts 23.6 px right of x=0, with 202 px right and 22 px bottom clearance. The raw and recentered series are distinguishable. |
| [4. Controls and outliers](bundle_p2_v3/figures/fig4_adversarial_mocks_and_outliers.png) | 3,960 by 2,760 | **Pass.** D labels `n=739 r=0.67` and full `N=742 r=0.69` and uses "score units" in the legend and key. I recover r = .669461 and .688148. No marker intersects the legend or key. Minimum axes clearance exceeds 63 px. |

The fourteen Figure 1 binned slope and HC1 calculations agree within 1.1e-14. The fixed tail cuts in section 3 differ slightly from the plotted, rounded, midpoint-relative cuts. The twelve Figure 2 logistic bin coefficients and curvature errors agree within 3.3e-12. For Figure 3 the direct slope and Spearman rho are .611955 and .648671 for 852, .615456 and .651084 for 823 state-complete, and .579446 and .631137 for 396 West pairs. The 561-object transfer rho = .304655 compares the predicted increment over M0 with the observed residual against M0.

## 8. Scale v1.0 decision and release conditions

I evaluated the [eight predicates](bundle_p2_v3/reproduce_all.py#L986) against the reconstructed quantities and replayed sensitivity results. The primary evidence is the interaction and its reproducibility on specified masks.

| Gate | Independent decision | Scope of pass |
|---|---|---|
| G1 | Pass | West satisfies bL > .20, bH < -.80, Delta31 at least 100, Delta3B at least 25 and z31 at least 4.5 |
| G2 | Pass | East satisfies the same criteria on disjoint LAT IDs |
| G3 | Pass | Inclusive XMM, CSC and 2RXS satisfy both slope bounds and Delta31 minima 25, 15 and 50. BAT has negative Delta31 and positive endpoints. Stricter flags weaken this evidence |
| G4 | Pass | Raw forward clears .15 and 3.5, reverse .12 and 2.5, reverse recentered .15 and 3.5. Both auxiliary raw values exceed .20. Both leakage changes are exactly zero |
| G5 | Pass | Both primary midpoint shifts exceed .10 and nonpositive fractions satisfy the .01 and .02 limits |
| G6 | Pass | Both primary luminosity fits exceed 80 and .20. West and 2RXS exceed the required .01 / .02 bits and 2.5 / 4.0 log-loss scores |
| G7 | Pass | All four null families give zero above +10 and a negative pooled maximum, including under matched search |
| G8 | Pass | Joint clean, 4LAC-conditioned, LoTSS-conditioned and West single-index Delta31 are +129.11, +124.26, +160.65 and +166.12 against thresholds 80, 80, 80 and 100 |

**Independent grade A · E2 · [PHYS].** The result changes how one should model the LAT index in a soft X-ray regression on these associations. An additive coefficient obscures opposite conditional trends. The scale's #93 optical/IR reversal is a useful A anchor for a measured sign pattern whose mechanism remains open. The reference-level consequence of #800, a specific shared spectroscopic identification, has no demonstrated counterpart here. Stronger predictive rivals, modest East separation from B, selection sensitivity and the absence of a successful prospective prediction keep this below S.

The complementary instruments, disjoint primary IDs, byte-identical reproduction, adversarial refits and matched null experiment support E2 for this empirical measurement. They are one investigation. I found no external analysis recovering this same derivative or qualifying acceptance for E3. Interpreting the two regimes as inverse-Compton and synchrotron dominance remains at most E1. LAT flux and index share a spectral fit. Peak position, Doppler boosting, redshift, host contamination, absorption, population mixture and nonsimultaneous variability can all change the partial association. No within-source evolution follows from a cross-sectional gradient.

**Falsification and promotion.** The science lead should freeze the state transformation, coefficients, band responses, counterpart cuts and selection model before a fresh exposure-matched test. Precise same-sign partial slopes in the two fixed tails incompatible with the measured reversal would defeat generalization. A precise flat or negative response-matched endpoint shift would separately challenge the energy trend. To claim the mechanism, obtain contemporaneous spectra with measured curvature and X-ray slopes and test quantitative competing spectral models. A predictive improvement over strong common-loss rivals on untouched data that changes a reference analysis could justify S. Independent external recovery or documented qualifying acceptance of the same claim would support E3.

**Release disposition.** As R3 referee I withhold final certification of revision 4. The release maintainer should preserve all three seals, reconcile the 2RXS and subset controls with a reproducible acquisition record, apply one documented start and boundary rule to the quantities compared, regenerate affected products and update the precision and BAT wording. Retain the successful fold, leakage, figure and outer-memory controls. Pin the successor externally and repeat the two cold jobs and negative tests. The two open issues affect reproducibility of stated controls and numerical comparisons. The matched rerun and independent tail fits give no basis for discarding the measured reversal.

VERDICT: ASTRA_NEEDS_FIX
