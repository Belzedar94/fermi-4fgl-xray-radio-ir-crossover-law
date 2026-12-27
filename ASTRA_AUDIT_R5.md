A · E2 · [PHYS]

# ASTRA_R5 FINAL independent verification of the multiwavelength galaxy hunt

27 December 2026 UTC | SkyDex `/hunt: multiwavelength-galaxy-connections` | [bundle_p2_v5](bundle_p2_v5/README.md) | machine revision 6

**The restricted measurement survives. R4 item 1 remains open.** I recovered the two sign reversals, the two positive paired center shifts, the advantage of the additive rival over M3 on the full primaries and the exact machine decision. All five seals hold. The live acquisitions reproduce all 21,495 candidate keys. The unresolved issue is specific to what the offline validator guarantees. It accepts contradictory denominators and multiplicities, even a duplicated candidate replacing a distinct one, and can accept incomplete or invalid archive recipes. Section 3 gives minimal counterexamples. I found no corresponding contradiction in the sealed inputs themselves.

My grade applies to the following testable statement. In the specified radio and infrared state tails, conditional **between-source linear projections** of log X-ray flux on the LAT power-law photon index have opposite signs in the West eRASS1 (0.2 to 2.3 keV) and disjoint East 2SXPS (0.3 to 10 keV) samples, at fixed low-energy controls, LAT energy flux and variability. The fitted M3 half-change centers are higher for the harder band on the two specified paired masks. This statement depends on selection, controls, estimator and band definitions. It says nothing decisive about the sign at a common index, an individual jet changing state, or an emission mechanism.

| [R4 section 8](ASTRA_R4_HUNT_MULTIWAVE_AUDIT.md#8-scale-v10-decision-and-conditions-for-release) obligation | R5 finding |
|---|---|
| Preserve custody, recheck executable acquisition, map, coverage and counterpart accounting | Pass for the five trees and the actual live and archived data |
| Derive and validate candidate sets, denominators, multiplicities and exact IDs offline | Partial. The published aggregates reproduce. The universal validation claim fails independent semantic tests |
| Identify infrared limits, release detection-only tests and separate availability | Pass with the selection limitations in sections 5 and 6 |
| Restrict inference or establish the stronger interaction | Pass by explicit restriction. The additive challenge is substantive |
| Maintain the matched search and repeat both external jobs | Pass for the stated algorithm and resource limit. Solver success has a narrower meaning than stationarity |
| Stronger physical claim | A prospective test remains appropriate. It is outside this E2 decision |

I used the supplied pins as external trust anchors, read the [R4 audit](ASTRA_R4_HUNT_MULTIWAVE_AUDIT.md), [scale](../../../DISCOVERY_CLASSIFICATION_SCALE.md), release documents, receipts, code and machine products. The proposed grade was visible. This is an independent computational review within one investigation. It supplies neither a blinded second rating nor proof of an external team's or a named model's participation. All executions, altered copies, downloads and intermediate evidence used `D:/tmp_astra_hunt_multiwave_r5/`. I treated the explicitly requested new report as the sole exception to the instruction to leave the bounty directory untouched.

## 1. Custody and full process-tree replay

I hashed each manifest as raw bytes, parsed its path and digest pairs, enumerated actual files and directories separately, and checked unique names including case folding, regular files, reparse points, membership and every payload. The master and X-ray quality supplement are also byte-identical to their v4 counterparts. The opening and closing inventories agree by path, size, last-write time and SHA-256. Totals include each manifest in the byte column.

| Tree | Payloads | Bytes | Verified manifest SHA-256 |
|---|---:|---:|---|
| bundle_p2 | 18 | 4,558,895 | `7802d4f173cc1951668a9bb2d8a6032f0d4c4d96e1cc637004d84229e0a88fd8` |
| bundle_p2_v2 | 20 | 4,610,003 | `a0dfa8aa1d213967b990f704b58cb0a17a5060fa4dde8766d27fcec26e43e3da` |
| bundle_p2_v3 | 21 | 5,488,017 | `87a392e58dc2c804c4b15f18d9ecb305140591397ae8eca0861b028fef609ed7` |
| bundle_p2_v4 | 22 | 5,589,881 | `93b632b8a20486cb4b2800c93888c00b5b1654833758344c632274b396f7ed09` |
| bundle_p2_v5 | 25 | 6,255,936 | `6d4f77560fa1cd07c127ee5bdf964808ce7b47c0b33b742e47e35f788b619d5e` |

V5 has 26 files. The only subdirectories are `data`, `figures` and `outputs`. Zero cache directories, missing, duplicate or unlisted files. I decoded 17 plain files including the 2,432-byte manifest and five inflated CSV streams as strict UTF-8. There were zero U+2013 or U+2014 characters. The four binaries are PNGs. All six JSONs passed strict parsing with duplicate keys, nonfinite constants, numeric overflow and malformed Unicode rejected. I also scanned their decoded strings. Both [verdict copies](bundle_p2_v5/VERDICT.json) are identical, SHA-256 `a36d7ab1fdb0f4d899c2585f96ed638037acdfba16ff965ce73e7e488c0e1cae`. The [metrics](bundle_p2_v5/outputs/verified_metrics.json) hash is `dcbf42b9a91652d1a9cad9d0c2637bb3d30e58bc0659128c9f7ec6209253aba9`.

### Two sequential outer jobs

Windows build 19045, project CPython 3.12.0, pywin32 312, NumPy 2.3.5, SciPy 1.18.0, pandas 3.1.2, scikit-learn 1.9.1, Matplotlib 3.10.8 and Astropy 8.0.3. In each fresh byte-checked tree I used the following invocation, with `python` resolved to the project interpreter.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin 6d4f77560fa1cd07c127ee5bdf964808ce7b47c0b33b742e47e35f788b619d5e
```

I set OMP and MKL threads to one, hash seed zero, user site off, separate empty TEMP, TMP, TMPDIR and MPLCONFIGDIR, unusable HTTP proxies and a Python audit hook rejecting resolver, connect and datagram events. One deliberate preflight DNS call per environment failed as intended. No further events were logged. Cold refers to clean inputs and regenerated products. This procedure does not flush Windows' disk cache or impose a kernel network firewall. The live archive work ran separately.

An external pywin32 controller created an empty job per run. It created the root suspended with flags `0x08000404`, assigned it, checked membership and exactly one active process, then required `ResumeThread == 1`. I waited for the process handle, read its exit code, and kept the job handle open until `BasicAccountingInformation.ActiveProcesses == 0`. Only then did I read class 9 [PeakJobMemoryUsed](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information). The limit was 419,430,400 bytes. This includes the verifier tree and its nested jobs. The observer sits outside it.

| Run and UTC start | Seconds to drain | Total processes | Active at root exit to final | Peak bytes | Peak MiB | rc | stdout / stderr bytes |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 at 06:31:17.367 | 920.906 | 49 | 1 to 0 | 335,761,408 | 320.207031 | 0 | 1,045 / 0 |
| 2 at 06:46:38.593 | 1201.594 | 49 | 1 to 0 | 336,654,336 | 321.058594 | 0 | 1,045 / 0 |

For comparison, inside the verifier run 1 took 322.0 and 341.3 s with a reported maximum child peak of 291.69 MiB, and run 2 took 406.7 and 466.4 s with a reported maximum child peak of 292.66 MiB.

I compared each outer tree literally to the seal before and after the runs. In each internal wipe directory I observed the nine inputs (reproducer and eight data files) and the eleven produced files at sealed size and byte equality. The complete comparison includes the six static files in the enclosing copy (four Markdown files, verifier, manifest). This separates **26/26 identical files** from **11/11 regenerated products**. Neither docs nor trust anchor are generated from the science code. Both commands reported `ALL_OFFLINE_CHECKS_PASSED!`. The external peaks above control the resource decision.

### Adversarial verifier tests

I exercised [verify_offline.py](bundle_p2_v5/verify_offline.py) in disposable copies, including tests isolated from its outer hash check.

- **CLI**. Of 85 independent invocations, 69 malformed, mixed, duplicate, abbreviated, pin, payload or tree probes failed with rc 2 and empty stdout. Fourteen help permutations including `-h` and `--help` before and after other modes gave the same 864 bytes, rc 0, empty stderr. Two valid controls passed. No unintended seal or tree rewrite occurred.
- **Types and parity**. I replaced each gate separately by integer 1 in both copies. All eight failed. Missing and extra gates, numeric acceptance or publication booleans, floating revision and floating counts also failed, 16 negatives in total. With `PYTHONOPTIMIZE=1` in the parity child, changing only the hunt ID or only the rationale in both copies raised explicit `RuntimeError`. This path survives removal of assertions.
- **Gate semantics**. Reverse raw z of 2.499999 yields 7/8 and partial status with acceptance still true. Exactly 2.5 gives 8/8. Each leakage metric separately at +1e-8, -1e-9 and 5e-324 trips G4 and `DISQUALIFIED_TARGET_LEAKAGE` with acceptance false. Acceptance alone is insufficient to identify certification.
- **Win32 failures**. In isolated subprocesses I injected errors at job creation, process creation, assignment, resume, wait, exit-code retrieval, basic accounting and extended-limit query. All eight produced the corresponding error. The DWORD failure values for resume and wait, FALSE exit-code return and query failures were detected. Wait and exit-code errors preserved 87. The positive child returned 0 and 12.5625 MiB. This checks executed branches, with no general proof of liveness under arbitrary pipe or process failure.
- **Built-in controls**. The sealed suite demoted the GeV permutation and forced-linear cases to C / E1 / NULL, with forced-linear West Delta31 of -32.3. East corruption failed G2 and G4 and yielded B / E1 / PHYS. Negative flux and target leakage triggered rejection and disqualification respectively. All five T4c probes passed. T5 and T6 passed. The independent semantic and target-corruption tests below are stronger than those controls.

## 2. Live reconstruction and archived controls

### Parent identity and executable ADQL

I ran the literal [acquisition queries and mappings](bundle_p2_v5/data/acquisition_provenance.json) from 06:32:40 to 06:41:55 UTC against [HEASARC](https://heasarc.gsfc.nasa.gov/xamin/vo/tap), [IRSA](https://irsa.ipac.caltech.edu/docs/program_interface/TAP.html) and [ASTRON](https://vo.astron.nl/tap). All **14 distinct queries** ran, one `fermilpsc` and 13 for 12 target tables. There were 20 science requests because each of three upload templates ran at real, east and west positions. I used TAP sync, `MAXREC=100000`, HEASARC VOTable with status and table checks, and parsed CSV on the upload services. All returned HTTP 200 and usable rows. No ellipses, placeholder columns, overflow or missing field. Separate `TAP_SCHEMA.columns` lookups returned 1,915, 455 and 28 rows. I checked 168 projected source-column occurrences across the 14 statements, excluding joined parent and upload aliases. The full executions also exercise the join columns.

`fermilpsc` returned 3,788 rows with an association and absolute Galactic latitude above 10 degrees. The 11-class selection gave 3,602, including 1,407 BLL, 1,323 BCU and 783 FSRQ. All 30 parent columns matched the master after string trimming, null handling and relative tolerance 1e-12. I independently filtered [4FGL-DR4 v35](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/14yr_catalog/gll_psc_v35.fit) (7,819,200 bytes, SHA-256 `e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6`). Of 7,195 entries the same 3,602 names survive, with zero deviations after rounding counterpart coordinates to four decimals. FITS versus table differences reach about 0.000050 in PL index and 0.00004761 relative in energy flux. I recovered 3,383 matches among 3,407 [4LAC-DR3 high-latitude entries](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/4LACDR3/), checking eight fields with nonpositive numeric placeholders set missing, relative tolerance 5e-5 and redshift absolute allowance 5.1e-6.

The authoritative [map](bundle_p2_v5/data/tid_name_map.csv) is 81,765 bytes with SHA-256 `9e56da889391093781e9e7b7b45ca54553bd147808d18d894e5ea203712cc496`. Exporting master `tid,name` with LF gives the identical bytes. Each key 0 through 3601 occurs once in order, names are unique, and both supplements align. I observed zero differences from the filtered live ingestion order. SQL supplies no general order guarantee here. A stable ascending counterpart-declination sort changes 2,895 positions and replaces 694 of 1,201 control parents. There are 824 adjacent decreases. Join by name to the pinned map before applying the stride.

| Queried table | Raw rows returned before final cuts | Checked destination columns |
|---|---:|---:|
| `erass1main` | 2,075 | 14 |
| `swift2sxps` | 2,999 | 12 |
| `xmmssc` | 2,058 | 13 |
| `csc` | 3,325 | 7 |
| `rass2rxs` | 74,539 + 60,579 | 5 |
| `swbat157m` | 1,702 | 7 |
| `nvss` | 3,860 | 4 |
| `sumss` | 912 | 3 |
| `milliquas` | 3,171 | 4 |
| `lotss_dr3.main_sources` | 2,009 / 34 / 37 | 7 |
| `allwise_p3as_psd` | 3,518 / 599 / 530 | 16 |
| `gaia_dr3_source` | 3,451 / 215 / 174 | 11 |

The last three rows give real / east / west upload results. Upload `u` was a VOTable of integer tid and degree ra, dec from the live public parent data. I interpreted HEASARC's joined `c_` aliases, retained source IDs and flags as strings where needed, resolved the nearest real counterpart, and tested all 103 destination comparisons, including both destinations for CSC blackbody flux. Zero mismatches at relative tolerance 1e-5, absolute zero, equal nulls and trimmed strings. Four checks address the earlier failures.

- [2RXS](https://heasarc.gsfc.nasa.gov/W3Browse/rosat/rass2rxs.html) partitions `dec >= 0` and `dec < 0` give 135,118 unique objects together. `bb_flux` recovers `fx_rxs`. Substitution of `plaw_flux` changes 1,268 of 1,303 matches. The science response is `count_rate`, with `count_rate_error` and `nh_gal` mapped separately. The [receipt](bundle_p2_v5/data/xmatch_purity_receipts.json) now covers June 1990 through August 1991, distinguishing the main survey through February and completion observations.
- [Swift 2SXPS](https://heasarc.gsfc.nasa.gov/W3Browse/swift/swift2sxps.html) uses `pow_flux_a` and the positive error `pow_flux_a_pos_err`, four count-rate fields, `detect_flag`, `det_sb_flag`, `det_hb_flag`, `rate_sb_flag` and `rate_hb_flag`. Source and mean-rate flags have different meanings.
- [eRASS1](https://heasarc.gsfc.nasa.gov/W3Browse/erosita/erass1main.html) uses `error_radius` for `er_poserr`, `source_extent`, `extent_likelihood`, `b0_detect_likelihood`, `b1_flux` and its error, p1 through p5 fluxes and the p1 and p4 detection likelihoods.
- [5XMM](https://heasarc.gsfc.nasa.gov/W3Browse/xmm-newton/xmmssc.html) uses `ep_hr2`, `ep_hr3`, `ep_det_ml`, `extent`, `ep_flux` and its error, five band fluxes and `sum_flag`. [CSC](https://heasarc.gsfc.nasa.gov/W3Browse/chandra/csc.html) includes both spectral flux conventions and the three quality flags.

### Geometry and exact set comparison

I used the four-decimal association coordinates and shifted RA by ±1/(30 cos Dec) degrees, wrapping at 360 and holding Dec fixed. I computed unit vectors and angular separation `2 asin(norm(u-v)/2)`, then applied the designated cut locally. I compared keyed sets in both directions on (catalog, mode, tid, match_name), independent of row order, including all secondary candidates. The [frozen table](bundle_p2_v5/data/xmatch_control_candidates.csv.gz) hash is `9e928c20e55658229be2612bfa8c76c17d59535d16381080daf0cbf2fdd879e3`.

**21,495 pairs = 20,310 real + 634 east + 551 west** at the archive radii. Zero duplicated keys, out-of-range keys, missing labels, negative or out-of-cut separations. Zero live versus archived symmetric difference in all 36 catalog-direction cells. All separations agree to within 5.0001e-7 arcsec. The real parent sets match the master at all 12 radii of record and the additional AllWISE cuts. My independent offline reduction also checked 36 directional ID lists counting each catalog/radius/subset/direction once, 133 detailed nearest shifted records including multiplicity, and 50 percentages to four decimal places.

Each cell in the next three count columns gives **parents / pairs / parents with multiple candidates**. Percent columns use east parents divided by real parents and by queried parents respectively. The denominator for the second percentage is 3,602, or 1,201 on rows labeled stride. The repeated radii and subsets must not be added.

| Catalog and radius in arcsec | Real | East | West | E/R % | E/Q % |
|---|---:|---:|---:|---:|---:|
| eRASS1 15 | 1447/1447/0 | 8/8/0 | 8/8/0 | 0.5529 | 0.2221 |
| 2SXPS 10 | 1643/1654/3 | 7/9/2 | 5/5/0 | 0.4260 | 0.1943 |
| 5XMM 7 | 278/278/0 | 3/3/0 | 1/1/0 | 1.0791 | 0.0833 |
| CSC 5 | 261/356/58 | 2/2/0 | 2/2/0 | 0.7663 | 0.0555 |
| 2RXS 25 | 1303/1304/1 | 1/1/0 | 2/2/0 | 0.0767 | 0.0278 |
| BAT 10 | 114/115/1 | 0/0/0 | 0/0/0 | 0 | 0 |
| NVSS 15 | 2975/2978/3 | 6/6/0 | 15/15/0 | 0.2017 | 0.1666 |
| SUMSS 15 | 731/734/3 | 2/2/0 | 7/7/0 | 0.2736 | 0.0555 |
| LoTSS 10 | 1800/1986/170 | 30/30/0 | 31/31/0 | 1.6667 | 0.8329 |
| Milliquas 5 | 2620/2621/1 | 0/0/0 | 3/3/0 | 0 | 0 |
| AllWISE 3 | 3386/3386/0 | 151/151/0 | 135/135/0 | 4.4595 | 4.1921 |
| AllWISE 5 | 3439/3469/30 | 415/416/1 | 349/351/2 | 12.0675 | 11.5214 |
| AllWISE 5.1 | 3440/3470/30 | 426/428/2 | 363/365/2 | 12.3837 | 11.8268 |
| Gaia 3 | 3227/3367/118 | 124/145/15 | 104/112/7 | 3.8426 | 3.4425 |
| AllWISE 3 stride | 1121/1121/0 | 40/40/0 | 46/46/0 | 3.5682 | 3.3306 |
| AllWISE 5 stride | 1142/1152/10 | 123/123/0 | 127/127/0 | 10.7706 | 10.2415 |
| AllWISE 5.1 stride | 1143/1153/10 | 126/126/0 | 131/131/0 | 11.0236 | 10.4913 |
| Gaia 3 stride | 1067/1118/45 | 46/57/7 | 32/33/1 | 4.3112 | 3.8301 |

I intersected each set with `range(0,3602,3)`. For real, east and west, both before and after the intersection, AllWISE 3.0 is a **proper** subset of 5.0, itself a proper subset of 5.1. Gaia has one cut. East and west differ substantially in places. Shift fractions are local chance-alignment diagnostics. They cannot establish a calibrated per-source association probability, especially with clustered catalogs, target selection and structured exposure.

**Two coordinate stress tests.** The only 2RXS east hit is tid 2246 at 23.308775 arcsec, next closest 38.277014. West gives 1103 and 2547. Simply adding 120 arcsec of coordinate RA gives 40 east hits. Using unrounded FITS counterpart positions drops real tids 2304 and 3189, leaves east 2246 at 23.469788, and adds **west tid 475**, 4FGL J1227.1-4437 against 2RXS J122715.5-443613, from 25.129213 to 24.956511 arcsec. The fixed precision matters at a hard boundary.

For the ten catalogs apart from AllWISE and Gaia, the largest spherical discrepancy is 1.76e-9 arcsec. The stored WISE and Gaia values reproduce with the disclosed tangent-plane expression. Their maximum spherical discrepancies are 0.00012311 and 0.00014425 arcsec. At tid 42 I get 5.036722865 versus 5.036828281 arcsec. The nearest selections and tested radius memberships survive.

**Dust.** I matched the two [sfddata](https://github.com/kbarbary/sfddata) map hashes and repeated the alternate 4096-pixel bilinear extraction with ICRS to Galactic coordinates and zero-origin WCS. Median absolute discrepancy is 0.00078928 mag, maximum 1.829846 at tid 2636 (7.679271 versus 9.509117). Recomputing state and fits gives Delta31 +217.7452 and +171.7417. The release correctly discloses the unrecovered original interpolation. Exact offline reproduction starts with the frozen column.

### Gate V0

At 06:32:50 UTC the [live hunt](https://skydex.org/hunts.txt?id=multiwavelength-galaxy-connections) was HTTP 200, 4,277 bytes, SHA-256 `10863663b2c3cc31caa75a46639fb0055ea5cd3ecf51ecc489a914923cd8decd`. The listing and **10/10** full submission lengths and hashes matched the [05:20:03 receipts](bundle_p2_v5/data/gate_v0_live_receipts.json). The dated counts 7, 9 and 10 describe successive snapshots. The last addition was `hydrogen-gas-core-collapse-supernova-hosts.md`. Zero full texts contained 4FGL or 4LAC. The NEOWISE submission has 15 references to 2SXPS, nine to CSC and six to blazars, with a different variability question. I also recovered the same 15 record IDs from the [specified Zenodo search](https://zenodo.org/api/records?q=%2B4LAC%20%2BX-ray%20%2Bgamma-ray&size=25).

[Haemmerich et al., BlazEr1 v2](https://arxiv.org/abs/2510.25589v2) is spelled correctly in both the [Gate V0 report](bundle_p2_v5/GATE_V0_REPORT.md) and receipt. The [flux and index comparisons](https://arxiv.org/html/2510.25589v2) matter for interpretation. The general connection between blazar SEDs, X-rays and gamma rays is established background. The candidate contribution is the particular controlled projection and paired center measurement. These checks support a bounded overlap statement. They cannot establish universal priority.

## 3. Blocking finding R5-1. The offline checks do not enforce the stated provenance contract

The [README](bundle_p2_v5/README.md), [report section 2](bundle_p2_v5/REPORT.md#L38) and [red-team assessment](bundle_p2_v5/RED_TEAM_AUDIT.md) claim comprehensive recomputation and validation. I tested two distinct properties.

1. **External custody passed 35/35.** In each independent altered tree `verify_offline.py --verify-pin <external-v5-digest> --check-manifest` failed with rc 2, empty stdout and a manifest diagnostic. I never changed the external pin. There is no demonstrated way for one of these changed bundles to pass the requested pinned command.
2. **Semantic validation rejected 17 and accepted 18 of the 35 alterations.** I called the original [validate_frozen_inputs](bundle_p2_v5/reproduce_all.py#L168) directly on each copied data directory, as in [R4](ASTRA_R4_HUNT_MULTIWAVE_AUDIT.md#L223). The untouched control passed. For a test of a changed candidate stream I rewrote only its two local cross-references unless explicitly testing a stale hash. For a receipt-only edit no candidate hash needed updating. These cases test contradictions a future build could seal.

**Positive evidence.** The five T4c edits all raised `ValueError` independently. They were a bad ID-map SHA in provenance, the emptied AllWISE stride 3 arcsec east list, its real-parent denominator set to one, an eRASS1 placeholder query and a swapped pair of map rows. T4c itself does not edit the compressed candidate stream. Another eight rejects covered the corresponding WISE west list, Gaia west, 2RXS west in each receipt, a Swift ratio, Gaia real multi count, the subset IDs and removal of `source_extent`. Four more rejects came from removing the sole 2RXS east row with a stale hash and then deleting, duplicating or retargeting it with refreshed internal hashes.

**Counterexamples.** Each entry below describes an independent accepted edit or a group of separately executed edits. The count column totals 18.

| Count | Accepted change in disposable copy | Broken invariant |
|---:|---|---|
| 4 | Set `n_parents_queried` or `deterministic_stride3_1201_check.n_subset_queried` to 1 in the purity receipt, separately for AllWISE and Gaia | Full and stride denominator fields disagree with 3,602 and 1,201 |
| 1 | Set `deterministic_control_subset_1201.n_subset` to 1 | Subset length contradicts the intact list |
| 2 | Change AllWISE `full3602_n_real_le_5p1.multi` to 0 or Gaia `full3602_n_real_le_3p0.parents` to 1 in provenance | Mirrored totals disagree with 30 and 3,227 |
| 1 | Set `Swift_2SXPS.east_matches[0].n_candidates` to 999 | Tid 182 has one match |
| 2 | Replace the sole 2RXS east separation 23.308775 by 250.000000 arcsec, or its counterpart name by `bad` | A 25 arcsec cut and the nearest-match receipt are violated |
| 2 | Transfer the farther Swift east candidate of 2093 to 182, or replace it with an exact copy of the nearer candidate | Per-parent multiplicity or key uniqueness changes while the ordered parent list and pair total survive |
| 2 | Change `origin_and_warning` to ascending declination, or the stride rule to `tid % 3 == 2` | The text contradicts the pinned keys or subset |
| 4 | Replace `c.error_radius` by `c.error_radius_wrong`, drop southern 2RXS, map `bb_flux` to `rxs_rate`, or use `SELECT bad FROM fermilpsc WHERE 1=0` | Invalid projection, incomplete partitions or wrong target mapping |

The smallest decisive counterexample needs only one JSON scalar. In a scratch copy set `xmatch_purity_receipts.json / AllWISE / deterministic_stride3_1201_check / n_subset_queried` to 1. Leave the 40 east parents and 3.3306% at 3 arcsec unchanged. The validator returns normally. The T4c edit exercises a **different** denominator, `n_real_parents`. This is a material gap in the specific R4 obligation to validate denominators.

For a reproducible candidate test, take this row from the decompressed CSV.

```csv
Swift_2SXPS,east,2093,2SXPS J123058.0+122335,9.485943
```

Replace only its tid by 182, recompress, and assign the resulting compressed SHA-256 to `archived_candidate_table_sha256` in the purity receipt and `parent_catalog.frozen_control_candidates_sha256` in provenance. Keep the two detailed match records fixed. Tid 2093 now has one neighbor and 182 has two. Both nearest names stay the same. The routine accepts seven parents and nine pairs. The alternative duplicate test replaces that same row by `Swift_2SXPS,east,2093,2SXPS J123057.9+122322,7.248923`, already present. Both cases should fail even in a locally consistent rebuild.

**Why it happens.** The [query checks](bundle_p2_v5/reproduce_all.py#L260) use string shape and substring membership. They do not bind target destinations, the parent projection or both partitions. The [candidate code](bundle_p2_v5/reproduce_all.py#L291) compares the set of parent IDs with master presence. Its group sizes count rows, including duplicates. The ten single-cut catalogs and Gaia are treated as already in radius. The ten detailed lists are reduced to tids. The [WISE and Gaia branches](bundle_p2_v5/reproduce_all.py#L362) correctly recompute ratios with 3,602 and 1,201 and check many summary counts, but leave the corresponding declared sizes, some mirrored fields and detailed multiplicities unchecked. The proper-subset test is explicit on the three full WISE sets. The stride branch evaluates each cut without a separate strict-subset predicate. The real stride sets are strictly nested here. The archive stores separations and labels, so recalculating astrometry independently still requires the live coordinates.

**Minimal closure for the release maintainer.** Preserve this seal. In a successor, derive the two population sizes from the pinned key universe and exact stride, compare every published copy, require unique nonempty candidate keys and finite in-range separations, and compare the actual nearest tuples and counts per parent. Check proper nesting on full and stride sets. Bind the exact versioned query projections, partition predicates and source-to-destination mappings, for example by canonical recipe equality, and derive descriptive key rules from the same contract. A general ADQL interpreter is unnecessary. Include the one-scalar, equal-total, out-of-radius and missing-partition cases in the isolated regression suite. Repeat the two pinned outer jobs on changed bytes. The scientific measurements need no replacement to remedy this defect.

## 4. Numerical and statistical verification

### Independent routes

I instrumented the sealed [reproducer](bundle_p2_v5/reproduce_all.py) in a separate process, observed actual fit calls, starts, local bounds, trial results, designs and resampling indices, and re-solved the linear problems directly. The six files in `outputs` from the completed instrumented run were byte-identical. This establishes what executed. For a second route I rebuilt masks, features, state and matrix designs from the CSVs without importing the estimator. I used an eigensystem for PCA, pivoted QR projection, analytic derivatives of profiled RSS, a bounded L-BFGS-B search from seven centers and three widths, and direct GELSD fits. I checked the important full-sample contrasts this way. For the exhaustive simulations and fold ledger I distinguish independently re-solved linear fits at observed shapes from fresh nonlinear searches.

**Sample.** I removed 18 of 3,602 on parallax or proper-motion significance. Of 3,584 survivors, 375 lack a Gaia ID, 542 lack parallax and 666 have nonzero LAT analysis flags. The surviving population includes galaxy labels and remains susceptible to foreground contamination. Requiring radio and the three numeric WISE entries leaves 3,371, including 500 SUMSS fallbacks treated at nominal 1.4 GHz. I computed state from standardized negatives of radio-to-W1 index, corrected W1 minus W2 and W2 minus W3. The first direction is (0.566416, 0.573841, 0.591506), variance fraction 0.726913. No high-energy response or 4LAC feature enters it. Among 2,540 positive synchrotron peak frequencies the correlation with log peak frequency is 0.7740. State is an imperfect proxy. West means Galactic longitude at least 180 degrees. The nominal frequency span of 17.225 decades uses 144 MHz and the 100 GeV integration bound. It does not imply a detected 100 GeV photon for each parent.

**Estimand.** M0 has the intercept, nine low-energy columns and a six-quantile-knot cubic spline of state. M1 adds centered log LAT energy flux, PL index g and log variability, collectively G. M3 adds `expit((s-sc)/w) G`. The limiting g coefficients are bL and bH. The actual slope zero, when the signs oppose, is `s0 = sc + w ln(-bL/bH)`. Center sc is the half-change point shared across the three coefficients. Delta31 means `n ln(RSS1/RSS3) - 5 ln(n)`. Delta3B uses bilinear RSS and a two-parameter penalty. Positive favors M3. These are descriptive contrasts. At zero interaction the shape is unidentified, both primary widths touch a bound, and neither nominal BIC nor a paired loss score supplies a calibrated post-search significance.

### Matched optimizer

I observed **7,286 fits, 21,858 initial starts, 21,859 optimizer calls**. The decomposition is 5,264 core, 1,200 additive-null, 804 parent-endpoint and 18 other rival or infrared sensitivity fits. Each fit used the 35 by 14 grid, direct rescoring of the top five, the best rescored candidate and two starts separated from previous starts by more than 0.20 of the span in center or 0.12 in width. Default center limits are q05 and q95. Grid widths span 0.04 to 0.55 times that range, with local log-width search allowed up to the whole span. I checked the starting coordinates and bounds. Six nested ablations add a candidate, two width probes lower the floor to 0.005, and one BAT diagnostic caps the center at q90. The three-start rule is invariant across these intentional changes of domain.

Bounded Nelder-Mead used xatol 1e-7, fatol 1e-9 and 300 iterations. The sole retry was the third start of zero-based fit 1762, the high endpoint of a 1,222-row eRASS1 p3 versus p1 resample. It recovered in 41 iterations with the 800 limit. Zero Powell fallbacks, zero failed final statuses and zero penalized, nonfinite or out-of-box final results. The counts agree with the stored tracker.

Independent direct GELSS design solves at every returned shape differ by at most 7.96e-13 in baseline RSS and 5.69e-13 in final RSS. The 20-column primary X1 has rank 16. The observed before/after linear rank pairs and counts were 16/19 (7,224), 17/20 (43), 21/24 (8), 16/18 (6), 20/23 (2), 26/29 (2) and 18/21 (1). A full-rank normal-equation inverse would be unsuitable.

**Numerical qualification.** 4,762 selected widths are within 0.5% of their floor. Solver status alone cannot establish a constrained minimum. In a second complete instrumented run I tested all 7,286 returned solutions for a feasible downhill step. This run recovered the same fit records and all six output files. With e the direct residual, A the interacting columns, b their coefficient vector, t = (s - sc)/w, p = expit(t), and D the q95 minus q05 span, define v = 2 e (A b) p (1 - p) elementwise. At fixed rank the profiled RSS gradient in (sc/D, log w) is (D sum(v)/w, dot(v,t)). I projected away blocked directions within 1e-7 of the bounds. For projected maximum norm above 1e-4 I normalized by that norm, stepped downhill by 1e-5, 1e-4, .001, .01, .03 and .06, clipped to bounds and directly re-solved at unchanged rank.

**184 selected solutions admit an improvement** above 1e-6 in `n ln(RSS_old/RSS_trial)`. Of these, 180 are near the floor and 49 improve by over .1. Counts by family are 125 BAT power simulations, 26 band bootstraps, 23 of the four original null families, six parent endpoint fits, three additive simulations or folds and one observed ABC-only fit. Neither observed primary was among them. The largest gain was .523725 in BAT simulation fit 4785. The local steps leave the four null maxima and all nine tabulated endpoint nonpositive counts unchanged.

The effect is measurable at a threshold. I regenerated the BAT responses and checked all 1,250 baseline and selected RSS pairs. For center 1.5, injected change -2.5, zero-based trial 80 (fit 4841), RSS 8.07635063 yields Delta31 9.99920. An allowed step to center 1.49030879, width .20514067 gives RSS 8.07334047, high slope -4.29945 and Delta31 10.04058. Further refinement gives 10.04805. That one recovery changes the 6/250 count to 7/250 under the sensitivity search. Constant-slope negative high coefficients change from 50 to 51 of 250, still zero passing both criteria. Keep the original algorithm-specific rates distinct from these sensitivity results.

One reproducible example is the 1,302-row West infrared detection-only fit, zero-based 6476. All three local searches ended near (0.451750064, 0.188353921), RSS 226.172797836. My independent fit at (0.456895, 0.199105) gives 226.163972. Delta31 goes from 230.2096 to 230.2604, the additive margin from 9.6639 to 9.7148, and the slopes from +0.5196/-1.5266 to +0.5224/-1.5382. This changes neither sign nor the strength category. I count success under the declared algorithm. I would test an inward profile step and re-seed from any descent before interpreting a width physically.

### Held-out prediction audit

I checked the seven rows of the [model comparison](bundle_p2_v5/outputs/observatory_model_comparison.csv) against the metrics, including additive rank, RSS, BIC, RMS and paired scores. I rebuilt the [OOF export](bundle_p2_v5/outputs/oof_predictions_all_models.csv.gz), SHA-256 `a1a943c0242937cfcd81c7c3baa728f796bc47c81dd8321f4e27972916c81d39`. **8,502 rows by 21 columns**, ten samples, 2,490 distinct tids, no duplicate sample-tid keys, no missing numeric values and zero common LAT IDs between the primaries. Five identifying and target columns accompany eight predictions and eight squared losses, including `pred_m_add_gamma` and `loss_m_add_gamma`. West shares 742 IDs with all-sky 2SXPS and 559 with 2RXS. East is contained in all-sky 2SXPS. The total row count includes repeated objects across samples.

I regenerated names, targets, five shuffled folds (seed 42), both training knot sets, class terms, state interactions and the histogram gradient booster. At the traced M3 shapes I solved the regression coefficients separately. All 68,016 predictions and 68,016 losses agree within 5.001e-9, including the additive columns. The three luminosity samples use the same redshift rule and flat cosmology. I recovered 2,286 usable redshifts in the state parent. The following RMS values are in log units. Paired z divides the mean per-row squared-loss improvement by its empirical standard error, using M3 as the proposed improvement. I used the common residual score 1 minus MSE(model) divided by MSE(M0). Shared training folds limit a literal independent-draw interpretation.

| Sample | N | M1 | M3 | AddGamma | M4 | z31 | z3 vs add |
|---|---:|---:|---:|---:|---:|---:|---:|
| eRASS1 West | 1377 | .473209 | .434653 | .434532 | .405292 | 6.25 | -0.02 |
| 2SXPS East | 805 | .511341 | .453999 | .447089 | .443774 | 6.36 | -0.92 |
| 2SXPS all | 1577 | .501529 | .447985 | .442480 | .425846 | 8.42 | -1.14 |
| 5XMM | 262 | .572854 | .507178 | .504055 | .557197 | 3.32 | -0.21 |
| CSC | 231 | .512338 | .493695 | .519644 | .457438 | 1.09 | +0.94 |
| 2RXS rate | 1200 | .400734 | .379149 | .382053 | .372323 | 5.37 | +1.00 |
| BAT | 111 | .425601 | .444550 | .429737 | .376374 | -1.17 | -1.20 |
| Luminosity West | 967 | .485766 | .440340 | .438220 | .422149 | 5.49 | -0.31 |
| Luminosity East | 680 | .504395 | .443517 | .452953 | .470073 | 6.51 | +1.03 |
| Luminosity 2SXPS all | 1292 | .492973 | .436194 | .435621 | .436234 | 8.27 | -0.11 |

**Extra predictive stress.** The baseline release uses an all-parent unsupervised state and some full-sample covariate transforms. This is a transductive choice. I repeated the primary folds with PCA, centering, scaling and knots estimated solely in each training fold, recomputing nonlinear fits with the independent solver. West M1/add/M3 RMS became .473588/.434795/.435065 and East .509426/.446086/.452169. The independently searched M3 values match the release's inside-fold PCA diagnostics at six decimals. Corresponding z31 were 6.24 and 6.34. The distinction between linear and additive rivals survives. M4 has the lowest primary RMS in the published comparison. There is no claim to predictive supremacy here.

## 5. Photon-index curvature, tail slopes and infrared limits

### Direct reconstruction of the R4 challenge

| Quantity | West eRASS1 | East 2SXPS |
|---|---:|---:|
| M1 pooled g slope | -0.34539 | -0.18153 |
| Correlation of s and g | -0.70262 | -0.74175 |
| Median g, low / high state | 2.4348 / 1.9300 | 2.3782 / 1.9117 |
| M3 bL / bH | +0.51770 / -1.43730 | +0.85268 / -1.71781 |
| M3 sc / w / s0 | .34700 / .18171 / .16146 | .51522 / .18146 / .38812 |
| Delta31 / Delta3B | +217.693 / +75.464 | +172.202 / +43.176 |
| AddGamma / M3 RSS | 246.1024 / 248.8131 | 144.9029 / 146.4024 |
| BIC(add) minus BIC(M3) | **-15.084** | **-8.287** |
| BIC(add) minus BIC(add plus M3 terms) | +19.108 | -5.989 |
| BIC(M1 plus g squared) minus BIC(M3) | +58.943 | +2.120 |
| BIC(M1 plus centered g times B4) minus BIC(M3) | +19.107 | +17.097 |
| Smooth varying-slope OOF RMS | .439473 | .453422 |

I reproduced [the nonlinear comparisons](bundle_p2_v5/reproduce_all.py#L3060). M_AddGamma replaces the one linear g column with six cubic basis columns from five quantile knots in raw g, linear extrapolation, no bias. Rank 21 equals M3's nominal 19 plus two. For the combined model the extra three interactions include g and the shape is reoptimized. I get RSS 236.4240 and 140.0424 with a five-parameter penalty over the additive fit. The West gain does not carry to East. A quadratic in g is distinct from the OOF model quadratic in state. The [smooth rival](bundle_p2_v5/reproduce_all.py#L3089) uses **centered** g. With literal raw g I get +25.680 and +24.157. The four-knot and six-knot state bases need not be nested. Write the centering explicitly when reusing the shorthand.

I differentiated the additive spline directly. Its mean derivatives over actual low/high tails are +0.255/-1.550 West and +0.579/-1.931 East, with zero state interaction by construction. In the combined fit at fixed g = 2.1 the limiting pairs are -0.467/-1.673 and -0.361/-1.750. At 2.3 they become +0.499/-0.708 and +0.945/-0.444. A shift in the distribution of g alone can create opposite tail averages. Even the combined illustration has no universal zero determined by state.

For each tail separately I rebuilt the spline and fitted the controlled linear slope without the sigmoid. HC3 uses the pseudoinverse coefficient row times residuals divided by one minus the leverage. Each entry is slope ± HC3 SE (N).

| Index support and state | West | East |
|---|---:|---:|
| Full, s below -0.1 | +0.498 ± 0.068 (658) | +0.693 ± 0.113 (370) |
| Full, s above 0.8 | -1.280 ± 0.129 (501) | -1.434 ± 0.144 (328) |
| 1.9 < g < 2.4, low | -0.182 ± 0.184 (281) | +0.236 ± 0.282 (202) |
| 1.9 < g < 2.4, high | -1.032 ± 0.326 (273) | -1.322 ± 0.378 (169) |

The full tail signs survive fixed-design, single-row deletion. East low has maximum leverage 0.999057. Interpret its precision cautiously. In the common window, all-state M3 Delta31 is -21.807 (706) and +2.409 (458). This restriction also costs power and cannot enforce joint covariate overlap. It removes the basis for confidently asserting a positive low-state derivative throughout common support.

**Class and shape stress.** In the reproduced model-form checks, BLL-only Delta31 is -2.38 West and +22.29 East. FSRQ-only values are -12.57 and -14.18 with positive limiting slopes on both ends. The pooled result should not be attributed to every subtype. Restricting to LAT power-law sources gives +91.34 and +72.65. Dropping only the g interaction after refitting shapes costs +231.79 and +180.50 against the linear-index specification. Dropping only the flux interaction costs +10.50 and -3.12. This is strong evidence for how M3 represents the projection. It leaves curvature in g as a rival explanation. With the relaxed width floor, East changes from (sc, w) = (.515, .181) to (.444, .071), yet s0 moves by only .009. Identifying a physical transition width is much harder than detecting the tail contrast.

### Zero-interaction simulation

With `default_rng(2026122704)`, West then East, I reconstructed 100 responses per primary from fitted AddGamma at fixed covariates plus independent Gaussian noise with SD sqrt(RSS/n), 0.422757 and 0.424268. Reconstructed responses agreed within 9e-14. I checked the full fit and all five training-fold fits per response, 1,200 M3 calls, re-solving the regressions and recomputing bilinear, additive and paired primary scores.

| Outcome per 100 | West | East |
|---|---:|---:|
| Opposite signs / Delta31 above 10 | 100 / 100 | 100 / 100 |
| Median Delta31 / Delta3B | 96.179 / 5.437 | 110.544 / 1.491 |
| Maximum Delta31 / Delta3B | 150.858 / 33.015 | 156.796 / 26.653 |
| Delta3B at least 25 / whole primary gate | 1 / 1 | 1 / 1 |
| Reach observed Delta31 or Delta3B / beat additive by BIC | 0 / 0 | 0 / 0 |

Only zero-based draws 4 West and 12 East met their respective full gates. A simple flip is ubiquitous in this null, while the observed bilinear margins are extreme in this particular finite experiment. The separate smooth bilinear simulation also gives 100/100 flips and 0/100 reaching Delta3B of 25. These conditional simulations omit survey selection and correlated spectral errors. They give no calibrated probability for a physical transition.

### AllWISE flags are consequential

The [ph_qual supplement](bundle_p2_v5/data/allwise_ph_qual_supplement.csv.gz) SHA-256 is `5630b27c45a53a7dcbadf9ebdbd903244b189bb21133ee09afa9569abafdc67e`. It has 3,602 keys and 3,440 filled designations and quality strings, all consistent with my live nearest matches. Under the [AllWISE definitions](https://irsa.ipac.caltech.edu/data/WISE/docs/release/AllWISE/expsup/sec2_1a.html), U signifies an upper limit. The released baseline includes these numeric magnitudes as points. Of the 3,371 state rows, W1/W2/W3 U counts are **2/4/210**, with **212** distinct affected rows and one further W1 Z. Exactly **3,158** satisfy `^[ABC]{3}`. W4 is outside this test.

- There are 75 any-U West primary rows and 32 East. In East tid 2025 is `UUBB`, so only 31 have W3 U. Tid 3089 with `ZAAB` accounts for the remaining exclusion from 805 to 772. The 75/32 figures refer to **any** of the first three bands, as in the detailed census.
- All 210 W3 U entries lack a W3 magnitude error. Tids 264, 1850, 2123, 2470 and 3260 have rounded W3 SNR 2.0. The earlier WISE clean cut retains 264, 2123 and 2470, and the 803-object joint clean test retains 264 and 2470. A threshold of 2.0 is inadequate to identify detections.
- For tid 2722, 4FGL J1111.5+3455, the designation is J111130.89+345203.4, `AAUU`, W3 SNR 1.6 and W3 magnitude field 12.054. The state and outlier interpretation inherit that limit.

I re-standardized and learned the PCA separately on each parent set, then formed the positive X-ray samples. The strict 1,653-parent cut adds `cc_flags == '0000'`, zero extension and LAT analysis flags, WISE separation at most 1 arcsec and W3 SNR at least 3. Values below follow the sealed three-start rule.

| Parent and sample | N | bL / bH | Delta31 | Delta3B | BIC(add) minus BIC(M3) |
|---|---:|---:|---:|---:|---:|
| 3,158 West | 1302 | +.520 / -1.527 | 230.210 | 80.296 | +9.664 |
| 3,158 East | 772 | +.836 / -1.830 | 184.977 | 46.174 | +3.514 |
| 1,653 West | 673 | +.387 / -1.614 | 101.017 | 25.731 | -8.638 |
| 1,653 East | 409 | +.664 / -1.691 | 67.870 | 10.766 | +11.233 |

The last column for the strict cut is my extra comparison. The combined-model gains over additive on the 3,158 subset are +33.989 and +4.222. The signs are stable. Relative model preference is selection-dependent. The strict East sample would miss the original primary BIC thresholds. These are sensitivity analyses with different source mixtures, without a likelihood for censored infrared features.

## 6. Energy, availability and transfer

### Pairing and endpoint resampling

I checked identical row designs within each hard/soft pair and recomputed contrasts, sample SDs, 2.5 and 97.5 percentiles and nonpositive counts from the traced fits. For the new [parent resampling](bundle_p2_v5/reproduce_all.py#L3388), I independently generated the exact index stream with `default_rng(20261227)`, XRT then eRASS1. Each of 200 draws per comparison took 3,158 parents with replacement. I retained the same repeated parents on both sides, relearned PCA on the draw, applied the eligible mask, then rebuilt scaling, centering and knots. The sampled parent and eligible indices agreed exactly, state differences were below 1e-12 and log responses agreed exactly. Two observed fits and 400 resampled fits per comparison give 804 fits.

| Hard minus soft | N | Center change ± SD | Percentile interval | Nonpositive / 200 | Change in s0 |
|---|---:|---:|---:|---:|---:|
| XRT HB minus SB, baseline | 1554 | +.24959 ± .07373 | [.09020, .34938] | 0 | +.23426 |
| XRT East only | 790 | +.11924 ± .07947 | [.03416, .35759] | 0 | +.15113 |
| eRASS1 p4 minus p1, baseline | 992 | +.36635 ± .15011 | [.12185, .68364] | 0 | +.40909 |
| eRASS1 p3 minus p1 | 1222 | +.07743 ± .06552 | [-.03402, .22621] | 14 | +.07929 |
| XRT both det flags zero | 1159 | +.14442 ± .09119 | [.03378, .36552] | 0 | +.18545 |
| XRT East, same flags | 595 | +.07176 ± .16395 | [-.12377, .32343] | 24 | +.13627 |
| eRASS1 both likelihoods at least 6 | 483 | +.22829 ± .38793 | [-.01342, 1.24250] | 9 | +.25955 |
| **Parent XRT, both rate flags 1** | **1274** | **+.27092 ± .08577** | **[.10987, .41079]** | **0** | **+.26728** |
| **Parent West eRASS1, both likelihoods at least 6** | **444** | **+.29230 ± .25308** | **[.04767, .57191]** | **2** | **+.30696** |

The last column refers to the slope-zero location s0. All parent draws yielded both zeros. Their difference intervals are [.14283, .38626] and [.05473, .54673]. The fixed 483 sample has 199 valid draws for that statistic. Among the 1,554 original XRT pairs, 1,330 have both mean-rate flags equal to one. The 1,274 row test further requires ABC detections. Eligibility counts across parent draws span 1,197 to 1,355 and 389 to 496. The eRASS1 center differences range from -2.109 to +2.122. Two hundred draws resolve the extreme tails poorly. A positive percentile interval can coexist with large SD and rare jumps.

I independently searched all 804 parent endpoint fits with 15 analytic-gradient starts. Keeping the better solution whenever RSS improved by more than 1e-8 changed five XRT fits and one eRASS1 fit. The largest BIC-equivalent improvement was 0.1992. The XRT SD changes to .08567, with no change in either observed center contrast or either nonpositive count.

| Paired endpoint | BIC(add) minus BIC(M3) | BIC(add) minus BIC(combined) |
|---|---:|---:|
| XRT SB | -32.734 | -0.240 |
| XRT HB | -57.800 | +0.366 |
| eRASS1 p1 | -28.739 | -15.375 |
| eRASS1 p4 | -51.287 | -26.495 |

The primary center differences are reproducible features of M3. The four direct comparisons favor the alternative with no center at all. The XRT measurement uses count rates and eRASS1 uses catalog fluxes. Absorption, instrument response, spectral assumptions and band-dependent selection can move these fitted centers. A universal monotonic energy law or a common physical transition energy would go beyond the experiment.

### Availability

I independently fitted the binary models using populated fields, five folds, the training loss choice among 13 centers and width .35. The displayed limiting log-odds slopes use the separate illustrative center .5.

| Availability | Present / parent | M1 to M3 AUC | Gain in bits / z | Low / high logit slope |
|---|---:|---:|---:|---:|
| 2RXS | 1200 / 3371 | .80825 to .83334 | .03782 / 6.24 | +1.548 / -4.892 |
| eRASS1 West | 1377 / 1619 | .76860 to .79468 | .01862 / 3.19 | +1.433 / -4.592 |
| 2SXPS East | 806 / 1752 | .82220 to .82592 | .00512 / 1.16 | -.649 / -3.569 |

East includes tid 3149 with a populated zero flux. It drops out of the 805 log-flux rows. Availability combines exposure, targeting, sensitivity and detection. A per-source censored likelihood would require additional limit information. The README, report, figure and `availability_scope_note` make the distinction explicit. Legacy names `censoring_detection` and `G6_rest_frame_luminosity_and_censoring` remain in the schema. They should be read with that note. East has no fitted sign flip in this diagnostic.

### Transfer, influence and secondary checks

I perturbed held-out log targets by **+1,000,000** before rebuilding train and test arrays in fresh frames. I exercised both primary directions, 5XMM, both 2RXS transfers, both BCU splits, NVSS to SUMSS-only and the West-only PCA check. Training and test IDs were disjoint in each. Across all nine comparisons the maximum change in fitted parameters was **0.0**, and the maximum change in raw predictions was **0.0**. Offset-recentered values moved with the imposed shift to within 2.68e-9, a useful positive control. This tests response leakage conditional on the masks. It does not remove selection effects.

- Forward West to East raw residual R squared and paired z are .173720 and 4.01756, reverse .160751 and 2.76484. Recentered they are .212922 and 5.34631, reverse .183758 and 3.74664. A two-way raw z threshold of 3 fails. The frozen G4 uses 2.5 in reverse. The recentered scores consume target information.
- West to East 5XMM and NVSS to SUMSS-only raw scores are .240517 and .302025. Forward West-only PCA gives .173766 and 4.01906. For East 2SXPS to West 2RXS the recentered score is only .01451 with z -1.047. The rate scale precludes a direct absolute flux interpretation.
- Independent inclusive 5XMM, CSC and 2RXS Delta31 values are +52.259, +25.705 and +104.186. The strongest quality cuts give -4.90 for 109 XMM rows and -2.49/-1.37 for 112 CSC rows under the two spectral conversions. Sample size, selection and quality change together. Inclusive auxiliary results carry less weight than the primaries.
- BAT gives -13.980 at q95 and -14.60 under the interior diagnostic. The boundary fit has only six objects above its center. The paired BAT minus XRT estimate +1.436 ± .890 (110, maximum leverage .912) includes zero at conventional 95% limits. I counted 105/250 and 208/250 successful injections at center .5, versus 2/250 and 6/250 at 1.5. Fifty of 250 constant-slope trials give a negative high coefficient. The result is a lack of BIC support for M3 in this selection. A hard-X-ray shutdown is unproven.
- The [BCU scores](bundle_p2_v5/outputs/bcu_xray_mechanism_predictions.csv) match the two empirical sigmoids within 5e-7 across 1,167 IDs. I find 706 low, 73 intermediate and 388 high on the West calibration. They have no independently calibrated mechanism interpretation. From the OOF residuals I recover six same-sign pairs beyond 2.5 and three beyond 3 on both axes. The [three extremes](bundle_p2_v5/outputs/dual_obs_decoupled_outliers.csv) are 166, 1183 and 2722, combined scores +6.439, -5.655 and +5.653. The combined SD is 1.427. Treating these as Gaussian significances would ignore correlated residuals, search and measurement quality.

## 7. Native visual review

**4/4 inspected at one image pixel per source pixel.** I read the four sealed PNGs in 14 contiguous, unscaled views, checked the full titles and legends across tile boundaries and verified that reassembling the arrays reproduces every RGB pixel. All pixels are opaque. I found no cut-off outer labels. Pixel equality through replay was assessed separately from interpretation.

| Figure | Native pixels | Findings |
|---|---:|---|
| [1. Slopes](bundle_p2_v5/figures/fig1_sign_reversal_phase_transition.png) | 3780 x 2760 | A and B label the East +.05 position offset. The West center near .347 differs from the slope zero near .161. C shows the BAT interior curve and discloses the boundary result. D uses the fitted West center ± .45, rounded in the legend. Its 657/502 counts differ by one on each side from the fixed HC3 tails, 658/501. Its M0-residual trends answer a different regression question. |
| [2. Energy and availability](bundle_p2_v5/figures/fig2_energy_crossover_ladder.png) | 4140 x 1440 | The two series share a nominal energy near 1.414 keV in A. B shows observed shift divided by bootstrap SD. It supplies no calibrated significance. C reads `C. Catalog Availability Log-Odds Slope Flip`. The y axis reads `Log-Odds Slope d(logit P_avail) / d(Gamma_GeV)`. The legend identifies ROSAT 2RXS availability, all-sky N=3,371, and eRASS1 availability, West N=1,619 with x+0.06 offset. All three corrections are visible. |
| [3. Models and transfers](bundle_p2_v5/figures/fig3_zeroshot_transfers_and_models.png) | 4200 x 1740 | The bars use a common denominator. The plot is selective. AddGamma and the quadratic are available in the table and OOF export. I would include AddGamma in a publication plot. Diamonds distinguish unadjusted flux transfers. Both 2RXS stars have an explanatory rate footnote. |
| [4. Stress tests](bundle_p2_v5/figures/fig4_adversarial_mocks_and_outliers.png) | 3960 x 2760 | A's 500 worlds cover the specified four families. B reads `Unclassified BCU (2SXPS all)` with **no unexplained asterisk**. The 221-row Delta31 is slightly negative (-.763). C compares a 742-pair noise proxy with full-West errors. D distinguishes the three extremes. |

I obtain cross-survey RMS .334724 dex, or .236686 divided by sqrt(2). The residual correlation is .688148 for 742 and .669461 after removing the three extremes. The reported 28.8% follows arithmetically by subtracting .056020 from the 1,377-row West M0 and M3 MSEs. The pair fit has a slope of .82583. Different bandpasses, calibration, non-simultaneity and unknown error covariance prevent isolation of the intrinsic steady component.

## 8. Decision on the measurement and the release

I evaluated the [frozen gate definitions](bundle_p2_v5/reproduce_all.py#L1284) separately from R4 closure. The science gates do not test receipt consistency. Both machine verdicts give `revision=6`, `CERTIFIED_MEASUREMENT_CROSSOVER_LAW`, `accepted_discovery=true`, `published_or_pushed=false` and exactly eight JSON true values.

| Gate | Independent decision |
|---|---|
| G1 | Pass. West clears +.20 and -.80 slope bounds, 100 and 25 BIC thresholds and 4.5 paired score |
| G2 | Pass. East clears the same limits. I verified the empty primary intersection independently of the gate name |
| G3 | Pass on the specified inclusive XMM, CSC and 2RXS fits. BAT has positive limiting coefficients and negative Delta31 |
| G4 | Pass at the specified asymmetric raw, reverse recentered and auxiliary thresholds, with both leakage maxima exactly zero |
| G5 | Pass. Both baseline center changes exceed .10 and both empirical nonpositive fractions are zero |
| G6 | Pass. West and East luminosity Delta31 are +159.026 and +162.098, relative scores .30473 and .29421. The two specified availability gains and log-loss scores pass |
| G7 | Pass within its four families. Maxima across 200 stratified, 100 selection, 100 Galactic and 100 heavy-flare trials are -3.324, -17.954, -17.737 and -6.528. The separate bilinear and additive challenges are outside this predicate |
| G8 | Pass. Joint clean, 4LAC, LoTSS and single-index checks yield +129.110, +124.256, +160.646 and +166.121 against 80, 80, 80 and 100 |

**Independent Scale v1.0 grade for the restricted claim is A · E2 · [PHYS].** The phenomenon merits its own quantitative study because a single index slope hides a sign reversal on two disjoint samples and materially affects the baseline one should fit. I place that consequence with the optical/infrared reversals of case #93 on the [impact scale](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L25). Its domain is the measured spectral relation. The reusable identification in the four-image spectroscopic case #800 illustrates the additional reference value needed for S. Here there is no comparable demonstrated change to a shared reference or prediction on a new sample.

The complementary observations, rank checks, matched challenges, direct tail fits, executable acquisition, independently reconstructed data and pinned replays justify [internal E2](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L39) at this scope. The headline, scope paragraphs, [red-team document](bundle_p2_v5/RED_TEAM_AUDIT.md) and verdict rationale restrict the claim as requested in R4. In isolation, the machine word `LAW` would be too strong. A shared LAT fit couples index and flux errors. The state correlates strongly with index, and source mixture, peak placement, host contamination, beaming, absorption, selection and asynchronous variability can alter this cross-section. **State-alone control at common g and an inverse-Compton to synchrotron transition remain E1 hypotheses.** The current evidence supports neither an external E3 recovery of this estimand nor physical confirmation.

For a stronger claim the science lead should freeze common covariate support, selection, response conversions, training transforms, competing predictions and loss before new observations. Propagate index-flux covariance and exposure-dependent limits. Precise same-sign tail slopes on an appropriately powered matched sample would refute generalization. A precise zero or reversed paired change would refute the energy extension. Contemporaneous spectral slopes and curvature could test the mechanism. Those steps are independent of the present software correction.

**Release disposition.** The actual R5 archive and numerical evidence survive. The verifier's external trust anchor works. The current release still fails the explicit R4 requirement for semantic validation of the candidate records and denominators, as demonstrated in section 3. That can be repaired in a successor. The measurement warrants retention. Clearance requires the semantic checks to reject those contradictory inputs.

VERDICT: ASTRA_NEEDS_FIX
