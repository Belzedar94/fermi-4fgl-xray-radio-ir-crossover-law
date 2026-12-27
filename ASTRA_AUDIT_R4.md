A · E2 · [PHYS]

# ASTRA_R4 FINAL | Multiwavelength galaxy connections

**Hold machine revision 5.** I recover opposite partial regression slopes in the two state tails in disjoint West eRASS1 and East 2SXPS samples. The fitted sigmoid moves toward higher state in harder sub-bands on the specified paired masks. My grade applies to these between-source measurements with the specified estimators in `bundle_p2_v4` for SkyDex `/hunt: multiwavelength-galaxy-connections`. Whether state itself changes the derivative at a common LAT photon index remains unresolved.

Two findings determine the decision.

1. **The archive counts pass and the advertised rebuild fails.** Applying the published ID rule replaces 694 of 1,201 control sources. A public query contains an ellipsis and prose. Eleven listed column names fail the live schema check. All published shifted counts can be recovered using the frozen name-to-ID mapping and corrected queries. Limits also enter the infrared state as point values.
2. **A curved relation with photon index alone can mimic the flip.** With the same nominal parameter count as M3, a model allowing curvature in the LAT photon index without any state interaction has lower BIC in both primaries. Its fivefold errors are comparable or smaller. There is evidence for additional structure in the West. The evidence cannot uniquely assign the reversal to a change with state. Section 2 gives the competing fit, a matched simulation and a test that can distinguish the claims.

The [machine verdict](bundle_p2_v4/VERDICT.json) reproduces exactly, including `revision=5`, `CERTIFIED_MEASUREMENT_CROSSOVER_LAW`, `accepted_discovery=true`, `published_or_pushed=false` and eight true gates. Those predicates do not test either finding. No model result or input was repaired inside the seal.

| [R3 requirement](ASTRA_R3_HUNT_MULTIWAVE_AUDIT.md) | R4 disposition | Decisive evidence |
|---|---|---|
| Custody, whole-job memory, two pinned offline commands | Closed | Both outer trees drained, peaks 308.42 and 307.66 MiB, 23/23 files byte-identical per reconstruction |
| CLI precedence, strict booleans, optimized parity, Win32 errors, leakage | Closed for the specified tests | 60 CLI probes, direct schema and API interventions, two zero leakage maxima |
| Blocking item 1, shifted controls | Counts closed | Requeried all 12 catalogs, recovered the unique 2RXS east pair and all nested sets with frozen IDs |
| Blocking item 1, executable provenance | **Open** | Wrong ID assignment, invalid projections, unspecified transformations and limit handling |
| Blocking item 2, same search and feasible solutions | Closed | 5,264 fits, 15,792 local starts, one successful retry and zero failed final starts |
| Fold export, attribution precision, BAT language, V0 dates, native figures | Closed with qualifications below | 8,502 rows reconstructed, +10.504907, dated 7 and 9 snapshots distinguished from a later 10 |

I reviewed [R3](ASTRA_R3_HUNT_MULTIWAVE_AUDIT.md), the [README](bundle_p2_v4/README.md), [REPORT](bundle_p2_v4/REPORT.md), [RED_TEAM_AUDIT](bundle_p2_v4/RED_TEAM_AUDIT.md), [GATE_V0_REPORT](bundle_p2_v4/GATE_V0_REPORT.md), both verdicts, the [match receipts](bundle_p2_v4/data/xmatch_purity_receipts.json), [acquisition record](bundle_p2_v4/data/acquisition_provenance.json), [verifier](bundle_p2_v4/verify_offline.py), [pipeline](bundle_p2_v4/reproduce_all.py), metrics, tables and [Scale v1.0](../../../DISCOVERY_CLASSIFICATION_SCALE.md). This is an independent, unblinded internal review on 2026-12-27 UTC. The proposed grade and prior results were visible. I had no new reserved sky or epoch. I ran the tests, downloads, scratch copies and interventions in `D:/tmp_astra_hunt_multiwave_r4/`. This report is the only requested addition, outside every bundle.

## 1. Chain of custody and software tests

### 1.1 Independent inventory

I recomputed each SHA-256 from the raw manifest, checked exact relative file sets and then hashed every payload independently. I checked for ambiguous names, duplicate entries and reparse points. At close I compared the complete original paths, lengths, last-write timestamps and hashes to the initial snapshot.

| Tree | Payloads | Bytes including manifest | SHA-256 of SHA256SUMS.txt |
|---|---:|---:|---|
| bundle_p2 | 18 | 4,558,895 | `7802d4f173cc1951668a9bb2d8a6032f0d4c4d96e1cc637004d84229e0a88fd8` |
| bundle_p2_v2 | 20 | 4,610,003 | `a0dfa8aa1d213967b990f704b58cb0a17a5060fa4dde8766d27fcec26e43e3da` |
| bundle_p2_v3 | 21 | 5,488,017 | `87a392e58dc2c804c4b15f18d9ecb305140591397ae8eca0861b028fef609ed7` |
| bundle_p2_v4 | 22 | 5,589,881 | `93b632b8a20486cb4b2800c93888c00b5b1654833758344c632274b396f7ed09` |

All four external pins match. The [v4 manifest](bundle_p2_v4/SHA256SUMS.txt) is 2,135 bytes. Its tree contains only `data`, `figures` and `outputs` as subdirectories. I found zero cache directories, missing or extra files. All 16 plain texts and three inflated CSV gzip streams decode as UTF-8. U+2013 and U+2014 counts are both zero, including decoded JSON strings. All six JSONs parse strictly with duplicate-key and nonfinite-number rejection. The two verdicts have identical bytes. The two source CSV gzip files are unchanged from v3.

### 1.2 Outer jobs and cold reconstruction

I ran the following command twice in order, each time in a separate newly copied, pin-checked working tree. I used Windows build 19045, 64-bit CPython 3.12.0, pywin32 312, NumPy 2.3.5, SciPy 1.18.0, pandas 3.1.2, scikit-learn 1.9.1, Matplotlib 3.10.8 and Astropy 8.0.3.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin 93b632b8a20486cb4b2800c93888c00b5b1654833758344c632274b396f7ed09
```

Each outer job had fresh TEMP, TMP, TMPDIR and Matplotlib directories, user site disabled, hash seed zero and poisoned HTTP, HTTPS and ALL proxies. A Python audit hook denied name resolution, connect and datagram events. One deliberate DNS preflight per environment failed before job launch. There were no further hook hits. Live archive work ran separately. Cold here means regenerated files and fresh process state. The Windows disk cache remained in place. The network test covers Python audit events and configured proxies.

An external pywin32 controller created an empty job and launched the interpreter with `CREATE_SUSPENDED`, Unicode environment and no console. It assigned the process, checked job membership and one active process, then required a previous suspend count of one from `ResumeThread`. I captured stdout and stderr through separate inheritable handles. I polled the process handle, read its exit code and kept querying job accounting through `ActiveProcesses == 0` before reading [extended limit information](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information), class 9. The test is `0 < PeakJobMemoryUsed <= 419430400` bytes. This is measured whole-job peak commit, including the verifier, launcher and descendants. The external observer and separate research programs are outside the measured job.

| Job | Time (s) | Processes | Active at root exit / final | Peak bytes | MiB | rc | stdout / stderr (B) | Internal cold runs (s) | Internal child peak (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 1 | 1038.179 | 49 | 1 / 0 | 323,403,776 | 308.421875 | 0 | 1020 / 0 | 384.7 / 373.5 | 279.20 |
| 2 | 853.081 | 49 | 1 / 0 | 322,600,960 | 307.656250 | 0 | 1020 / 0 | 284.6 / 295.4 | 279.46 |

**Pass.** Minimum headroom was 91.578125 MiB. Each job still reported one active process at root exit, illustrating the importance of the drain. Both commands ended with `ALL_OFFLINE_CHECKS_PASSED!`. Each ran two full rebuilds plus the tamper suite. I independently observed the temporary worker trees before teardown. For each of the four workers I captured all 17 matching files, including all 11 newly produced artifacts, five copied inputs and the analysis script. The other six files are static package material, the four Markdown files, the verifier and the manifest. I took them from that job's independently checked sealed copy. Thus 11/11 were regenerated and 23/23 matched by path and literal bytes in each completed package. Sealed = cold 1 = cold 2 in both jobs, including gzip headers and PNG bytes. None of the 12 static files is being counted as an independently generated output.

### 1.3 Failure paths

- **CLI.** In 60 external subprocess probes I obtained 53 rejections with rc 2, empty stdout and diagnostics, two successful positive manifest checks and five successful help calls. Both `--all --help --seal` and `--all --seal --help` returned rc 0, the same 864 bytes of help and empty stderr. I compared paths, contents, sizes and modification times before and after each probe. Rejections included abbreviated switches, duplicate and mixed actions, duplicate pins in either order, wrong or malformed pins, nested manifests, extra files and directories, cache paths, missing entries, JSON and PNG bit changes. All were read-only.
- **Type and parity.** I changed each gate separately to integer `1` in both scratch verdicts and called [check_ast_and_hygiene](bundle_p2_v4/verify_offline.py#L278) directly. Each failed the exact-key and `is True` test. Missing and extra gates, revision 5.0, count 8.0 and numeric acceptance/publication flags failed too. With `PYTHONOPTIMIZE=1` inherited by the parity subprocess, changing only the hunt ID or rationale in both copies raised the explicit [RuntimeError](bundle_p2_v4/verify_offline.py#L398). No removable assertion is needed for that decision.
- **Windows.** I checked the [ctypes declarations](bundle_p2_v4/verify_offline.py#L572) and [error branches](bundle_p2_v4/verify_offline.py#L637). In separate processes I injected `0xffffffff` for DWORD ResumeThread and WaitForSingleObject, then FALSE for GetExitCodeProcess, one API at a time around a real disposable Python child. All three raised the named error. Both latter tests reported injected error 87. The positive control returned 0 with a positive job peak. These are exercised paths. They provide no general proof of liveness for arbitrary descendant or pipe failures.
- **Held-out corruption.** I reran the transfer calculations on fresh frames, adding `1e6` to each held-out log target before constructing its transfer matrices. All eight disjoint train/test splits plus the West-only PCA check changed the held-out response by exactly `1e6`. Max absolute change in training coefficients including shape was **0.0**, and in unadjusted predictions **0.0**. The target-recentered predictions moved by `1e6` to within 3.50e-10. This positive control detects an ineffective intervention. Setting either leakage maximum separately to 1e-8, 5e-324 or -1e-9 forced `DISQUALIFIED_TARGET_LEAKAGE`, G4 false, 7/8, acceptance false and `C · E1 · [NULL]`. The ordinary reverse-score boundary gives partial status with acceptance still true at 2.499999 and certification at 2.5. Acceptance alone is insufficient to infer certification.

## 2. A competing explanation for the physical signal

**The distinction is between a fitted partial slope and a derivative identified at a fixed photon index.** Let `y = log10 F_X`, `g = Gamma_GeV` (the catalog PL_Index), `G` contain centered log LAT energy flux, g and log variability, and `X0` contain the low-energy controls and spline in state s. M1 adds G. M3 also adds `expit((s - s_c)/w) G`. M3 constrains the response to be linear in g at each s. In that family the partial slope is `b_L + (b_H - b_L) expit((s - s_c)/w)`. The same center and width apply to the other two coefficients. The slope zero is `s0 = s_c + w ln(-b_L/b_H)` only for opposite signs. The half-change and the zero generally differ.

### 2.1 Direct tail fits and common support

I refit the linear controls and six-knot spline separately on the fixed R3 tails without fitting a sigmoid. Errors below use HC3. The last two columns repeat the fits in the exploratory common index window `1.9 < g < 2.4`, using the original decimal values for the cut.

| Sample | Low s below -0.1 | High s above 0.8 | Low, restricted g | High, restricted g |
|---|---:|---:|---:|---:|
| West | +0.498 ± 0.068 (658) | -1.280 ± 0.129 (501) | -0.182 ± 0.184 (281) | -1.032 ± 0.326 (273) |
| East | +0.693 ± 0.113 (370) | -1.434 ± 0.144 (328) | +0.236 ± 0.282 (202) | -1.322 ± 0.378 (169) |

The unrestricted signs survive every single-row deletion with the tail design held fixed. The low East maximum leverage is 0.99906, so its reported precision warrants caution. The state-index correlations are -0.703 and -0.742. Median g in the two tails is 2.435 and 1.930 West, 2.378 and 1.912 East. The low-tail positive slope loses precision in the common window. Refitting M3 across all s within that window gives Delta31 of -21.81 (706) and +2.41 (458). This post hoc restriction reduces both range and power. It exposes a dependence on support that a regression on the two original tails cannot diagnose.

### 2.2 An additive competitor with the same parameter count

I replaced just the linear g term in M1 with a cubic spline of g. I kept X0, log LAT flux and log variability. Five training quantile knots, no bias column and linear extrapolation give six index columns, hence five extra dimensions over M1. The resulting design has rank 21, the same nominal parameter count as rank 19 plus two shape parameters in M3. Its partial derivative is a function of g alone. The following recipe uses the same rows, splits and low-energy baseline as the release. Here `g` is the uncentered PL index, `G` has the three columns in the order above, and `tr` and `te` are training and test indices.

```python
# Use all rows as tr for full-sample RSS. For OOF, recompute both knot sets per training fold.
kn = np.quantile(g[tr], np.linspace(0, 1, 5))
f = SplineTransformer(knots=kn[:, None], degree=3, include_bias=False,
                      extrapolation="linear").fit(g[tr, None])
XA = np.column_stack((X0, G[:, 0], G[:, 2], f.transform(g[:, None])))
c = scipy.linalg.lstsq(XA[tr], y[tr], cond=max(XA[tr].shape)*np.finfo(float).eps,
                       lapack_driver="gelss")[0]
pred[te] = XA[te] @ c
```

| Sample | Additive RSS / M3 RSS | BIC(additive) - BIC(M3) | Additive / M3 OOF RMS | Paired score favoring M3 | BIC(additive) - BIC(additive plus M3 interactions) |
|---|---:|---:|---:|---:|---:|
| West | 246.1024 / 248.8131 | **-15.08** | .434532 / .434653 | -0.02 | +19.11 |
| East | 144.9029 / 146.4024 | **-8.29** | .447089 / .453999 | -0.92 | -5.99 |

The BIC contrast at equal count is simply `n ln(RSS_additive/RSS3)`. The last column refits the three interactions and two shape parameters on top of the curved baseline, retaining g in the interaction design. West retains evidence for a conditional interaction, East does not clear the five-parameter penalty. For example, the combined fit's low/high limiting derivatives at g = 2.1 are -0.47/-1.67 West and -0.36/-1.75 East. At g = 2.3 they are +0.50/-0.71 and +0.94/-0.44. These are fitted illustrations, subject to uneven support. There need not be a single zero independent of g.

Even the **pure additive fit** averages to derivatives of +0.255 and -1.550 over the actual West tails and +0.579 and -1.931 over the East tails. A shift in the distribution of g suffices. A quadratic in g alone added to M1 is less competitive, with BIC margins +58.94 and +2.12 against M3. The release's quadratic competitor instead varies the G coefficients quadratically in **s**. It leaves out this index curvature.

I also tried a smooth varying index slope using M1 plus g times a four-knot cubic spline of s, five extra columns. M3 wins BIC by 19.11 and 17.10, with held-out RMS .43947 and .45342 for that rival. Thus neither the necessity of a logistic shape nor its uniqueness follows from comparison with the bilinear model.

### 2.3 A test with a known zero state interaction

I generated 100 West and then 100 East responses from the fitted additive spline, fixed the observed covariates and used independent Gaussian errors with SD `sqrt(RSS_additive/n)`, .42276 and .42427 dex. I used a single `np.random.default_rng(2026122704)` stream in that order. For every response I refit the full sample and the five training folds with the sealed three-start solver, recalculated M1 and bilinear RSS, refitted the additive model and scored the original G1 or G2 predicate. Replacing the simulated responses by the actual ones recovered both observed predicates and their scores. These checks are additional to the 5,264 release fits.

| Statistic per 100 draws | West | East |
|---|---:|---:|
| Positive low and negative high M3 slope | 100 | 100 |
| Delta31 above +10 | 100 | 100 |
| Median Delta31 / median Delta3B | 96.18 / 5.44 | 110.54 / 1.49 |
| Delta3B at least +25 | 1 | 1 |
| Whole primary gate passed | 1 | 1 |
| Delta31 reaching the actual observation | 0 | 0 |
| Delta3B reaching the actual observation | 0 | 0 |
| M3 beating generating additive family by BIC | 0 | 0 |

This is a fixed-design challenge chosen after seeing the results. It supplies neither a global false-positive rate nor a simulation of all eight gates. The actual margins over the simple baselines are unusually large in these worlds. The experiment shows why the sign and the gain over a linear baseline alone do not identify a state-driven crossover. The successful predictor of the signs in this test has zero mixed derivative with respect to s and g.

The same rival wins the equal-count BIC comparison on both paired XRT endpoints by 32.73 and 57.80 and on both eRASS1 endpoints by 28.74 and 51.29. The corresponding gains for adding the M3 interactions on top of it are -0.24, +0.37, -15.38 and -26.49. Conversely, on the infrared detection-only samples in section 4, the direct comparison favors M3 by 9.66 and 3.51, and adding interactions gains 33.99 and 4.22. Selection matters. I retain the measured shifts of the M3 projection and withhold a model-independent energy law.

## 3. Live archive reconstruction and the open R3 blocker

### 3.1 Parent set and independent matching

I downloaded the [Fermi DR4 v35 FITS](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/14yr_catalog/gll_psc_v35.fit). Its SHA-256 is `e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6`. Of 7,195 rows, finite counterpart coordinates, absolute Galactic latitude above 10 degrees and the eleven lowercased classes recover exactly 3,602 distinct names. I get 1,407 BLL, 1,323 BCU, 783 FSRQ, 49 RDG, 8 SBG, 8 NLSy1, 7 AGN, 6 GAL, 6 CSS, 3 SEY and 2 SSRQ. Some catalog classifications are tentative or non-blazar. Restrict conclusions to the selected associations.

The frozen master is 3,602 by 141, the supplement 3,602 by 18. Both have unique consecutive IDs and agree in every shared column. The hashes are `db4c10b8eb1cf16f3e553f786c03bc50f0e6991a63de20fe8ce342356286ea5a` and `e0eb167fb29ca9ad69ebc3b37730e157696b72d7171a778839069033e5a45a9a`. I joined by name under the **frozen** ID convention for the primary test. DR4 counterpart coordinates rounded to four decimal degrees agree exactly. Maximum FITS differences in energy flux (relative), PL index and variability index (absolute) are 4.77e-5, 5.00e-5 and 5.01e-7 or smaller. An independent [HEASARC TAP](https://heasarc.gsfc.nasa.gov/xamin/vo/tap) extract of the first 30 master columns from [fermilpsc](https://heasarc.gsfc.nasa.gov/W3Browse/fermi/fermilpsc.html) returned 3,788 rows before the name cut. All 30 fields agree across the retained 3,602, including numeric values at the service precision.

For each rounded position I used longitude `(RA + k/(30 cos Dec)) mod 360` degrees with k = 0, +1, -1, Dec fixed and cosine evaluated in radians. I computed three-dimensional unit vectors and `2 asin(chord/2)` locally, cut inclusively by radius and selected the nearest candidate. I split the full 2RXS query to avoid truncation. BAT uses 1,702 assigned counterpart rows, a different experiment from searching hard X-ray error regions. For seven other HEASARC tables I took broad joined neighborhoods, filtered by parent name and recut locally. For [IRSA](https://irsa.ipac.caltech.edu/docs/program_interface/TAP.html) and [ASTRON](https://vo.astron.nl/tap) I uploaded the three sets of public rounded or shifted coordinates with the integer key as VOTables. Search radii were .001700, .001000 and .003056 degrees for AllWISE, Gaia and LoTSS. I added the real-source projections needed to test the frozen values. The live checks used corrected queries as detailed below.

Each count cell gives **distinct parents / all candidate pairs**. Multi counts real parents with more than one candidate. The last column uses distinct parents in numerator and denominator.

| Catalog | Radius in arcsec | Real | Multi | East | West | East / real |
|---|---:|---:|---:|---:|---:|---:|
| eRASS1 | 15 | 1447/1447 | 0 | 8/8 | 8/8 | 0.5529% |
| 2SXPS | 10 | 1643/1654 | 3 | 7/9 | 5/5 | 0.4260% |
| 5XMM | 7 | 278/278 | 0 | 3/3 | 1/1 | 1.0791% |
| CSC | 5 | 261/356 | 58 | 2/2 | 2/2 | 0.7663% |
| 2RXS | 25 | 1303/1304 | 1 | **1/1** | 2/2 | **0.0767%** |
| BAT | 10 | 114/115 | 1 | 0/0 | 0/0 | 0.0000% |
| NVSS | 15 | 2975/2978 | 3 | 6/6 | 15/15 | 0.2017% |
| SUMSS | 15 | 731/734 | 3 | 2/2 | 7/7 | 0.2736% |
| LoTSS DR3 | 10 | 1800/1986 | 170 | 30/30 | 31/31 | 1.6667% |
| Milliquas | 5 | 2620/2621 | 1 | 0/0 | 3/3 | 0.0000% |
| AllWISE | 5.1 | 3440/3470 | 30 | 426/428 | 363/365 | 12.3837% |
| AllWISE | 5.0 | 3439/3469 | 30 | 415/416 | 349/351 | 12.0675% |
| AllWISE | 3.0 | 3386/3386 | 0 | 151/151 | 135/135 | 4.4595% |
| Gaia DR3 | 3.0 | 3227/3367 | 118 | 124/145 | 104/112 | 3.8426% |

I obtained zero symmetric differences against the real parent sets and all supplied east ID lists. For the ten tables with individual east match records, names, candidate counts and nearest distances agree to recorded precision. All 101 mapped catalog-to-table field comparisons passed, including identifiers, flags, fluxes, errors and rates, with trimmed strings, nulls aligned and numeric relative tolerance 1e-5. This includes two uses of CSC BB flux. I checked separations separately. To exclude rounding errors in large integer identifiers, I compared all Gaia ID strings directly and got zero discrepancies.

**2RXS.** The two [rass2rxs](https://heasarc.gsfc.nasa.gov/W3Browse/rosat/rass2rxs.html) partitions gave 74,539 + 60,579 = 135,118 unique objects. A spherical KD-tree found only **tid 2246, 4FGL J1606.4+1814 to 2RXS J160624.0+181522, 23.308774985 arcsec**. The second closest shifted parent is at 38.277014 arcsec. The ratio is 1/1,303, or 1/3,602 = 0.0278% of all queried positions. West hits IDs 1103 and 2547. Unrounded FITS coordinates yield 1,301 real and one east at 23.469788 arcsec. J0258.1+2030 and J1407.1+5312 cross 25 arcsec as described. A literal 120 arcsec RA increment without the cosine gives 40 east matches. The direction and units matter.

**Stride and nesting.** I verified the exact list `range(0,3602,3)`, intersected the live sets with those 1,201 IDs and compared each stored subset east list. AllWISE at 3.0 is a proper subset of 5.0, itself a proper subset of 5.1, for real, east and west, both full and stride. Gaia has a single radius. Every quoted percentage checked against its own denominator agrees within rounding.

| Stride catalog | Real parents / pairs | East parents / pairs | West parents / pairs | East / real | East / 1,201 |
|---|---:|---:|---:|---:|---:|
| AllWISE 5.1 | 1143/1153 | 126/126 | 131/131 | 11.0236% | 10.4913% |
| AllWISE 5.0 | 1142/1152 | 123/123 | 127/127 | 10.7706% | 10.2415% |
| AllWISE 3.0 | 1121/1121 | 40/40 | 46/46 | 3.5682% | 3.3306% |
| Gaia 3.0 | 1067/1118 | 46/57 | 32/33 | 4.3112% | 3.8301% |

The [scope statement](bundle_p2_v4/REPORT.md#L40) is appropriate. These offsets measure local coincidences in the presence of spatially varying depth, clustering and density. Neither their complement nor zero BAT offsets estimates calibrated posterior purity for an individual association. Gaia positions are at the catalog epoch without propagation. The asymmetry of 426 east versus 363 west AllWISE hits at 5.1 arcsec is another reason to avoid treating the east ratio as an exact contamination correction.

### 3.2 A direct counterexample to the ID recipe

The [parent rule](bundle_p2_v4/data/acquisition_provenance.json#L3480) and [sample accounting](bundle_p2_v4/REPORT.md#L34) specify increasing rounded `assoc_dec`. There are **824 adjacent decreases**. The declinations of IDs 8 and 9 are -83.6858 and -83.8246 degrees. Stable sorting changes 2,895 ID assignments. The only tied declination, -37.8162, cannot explain the difference. J1606.4+1814 becomes 2241, while position 2246 becomes J2156.0+1818. Only 507 of the 1,201 stride names survive.

```python
import hashlib
import pandas as pd
m = pd.read_csv("data/fermi_17decade_master_raw.csv.gz").sort_values("tid")
ids = m.tid.to_numpy()
ordered = m.sort_values("assoc_dec", kind="stable").tid.to_numpy()
print((m.assoc_dec.diff() < 0).sum(), (ordered != ids).sum(),
      len(set(ordered[::3]) & set(ids[::3])))   # 824 2895 507
raw = m[["tid", "name"]].to_csv(index=False, lineterminator="\n").encode("utf-8")
print(hashlib.sha256(raw).hexdigest())
```

| East / real on 1,201 sources | AllWISE 5.1 | AllWISE 5.0 | AllWISE 3.0 | Gaia 3.0 |
|---|---:|---:|---:|---:|
| Frozen IDs | 126/1143 | 123/1142 | 40/1121 | 46/1067 |
| Published coordinate ordering | 139/1147 | 134/1147 | 46/1132 | 35/1084 |

My live `fermilpsc` stream after name filtering happened to reproduce the frozen order exactly. SQL without an ordering guarantee cannot supply a stable ID contract. Preserve the existing key. Make the authoritative name map explicit and check the UTF-8, LF, header-included projection above against `9e56da889391093781e9e7b7b45ca54553bd147808d18d894e5ea203712cc496`. Reject duplicate names, missing IDs and remaps. A silent reorder would also affect row-driven folds and pseudorandom resampling.

### 3.3 Literal query and column failures

The [2RXS template](bundle_p2_v4/data/acquisition_provenance.json#L1629) contains `UNION SELECT ...` and a prose parenthesis. Sending it verbatim to HEASARC returned HTTP 200 with VOTable `QUERY_STATUS=ERROR` for invalid syntax. I checked 1,840 column records for the nine HEASARC tables via `TAP_SCHEMA.columns`. Separate projection probes failed on `flux`, `det_flag_sb` and `pos_err`. HTTP success alone does not establish a successful query.

| Table | Recorded field or gap | Live field or required transformation |
|---|---|---|
| [rass2rxs](bundle_p2_v4/data/acquisition_provenance.json#L1648) | `flux` | `bb_flux` recovers `fx_rxs`. `plaw_flux` differs on 1,268 of 1,303, counting paired nulls as equal. The regression uses `count_rate` |
| [swift2sxps](bundle_p2_v4/data/acquisition_provenance.json#L1766) | `det_flag_sb`, `det_flag_hb`, `rate_flag_sb`, `rate_flag_hb` | `det_sb_flag`, `det_hb_flag`, `rate_sb_flag`, `rate_hb_flag`. Also map `pow_flux_a_pos_err` to `efx_2sxps` |
| [erass1main](bundle_p2_v4/data/acquisition_provenance.json#L1880) | `pos_err`, `ext`, `ext_like`, `det_like_0`, `p1_det_like`, `p4_det_like` | `error_radius`, `source_extent`, `extent_likelihood`, `b0_detect_likelihood`, `p1_detect_likelihood`, `p4_detect_likelihood` |
| xmmssc | Missing output mappings | Include `ep_hr2`, `ep_hr3`, `ep_det_ml` and `extent` |

For example, the following are two separate ADQL requests. I used the VOTable response with `MAXREC=100000` and checked the service status and partition counts before concatenation. The three synchronous endpoints used were `https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync`, `https://irsa.ipac.caltech.edu/TAP/sync` and `https://vo.astron.nl/tap/sync`.

```sql
SELECT name,ra,dec,count_rate,count_rate_error,plaw_flux,bb_flux,mekal_flux,nh_gal
FROM rass2rxs WHERE dec >= 0
```

```sql
SELECT name,ra,dec,count_rate,count_rate_error,plaw_flux,bb_flux,mekal_flux,nh_gal
FROM rass2rxs WHERE dec < 0
```

The other positional templates make useful candidate queries. They do not specify all projections, aliases, serialization and join transformations needed to regenerate both tables. Use [Swift](https://heasarc.gsfc.nasa.gov/W3Browse/swift/swift2sxps.html) and [eRASS1](https://heasarc.gsfc.nasa.gov/W3Browse/erosita/erass1main.html) column semantics explicitly. The [claim of every shifted ID](bundle_p2_v4/REPORT.md#L38) exceeds the record. West counts are present, west ID lists are absent. Real infrared and Gaia multiplicities are computable from candidates. Epoch notes reside in the match receipts and vary in specificity. The current service descriptions identify [CSC 2.2](https://heasarc.gsfc.nasa.gov/W3Browse/chandra/csc.html) and [5XMM-DR15](https://heasarc.gsfc.nasa.gov/W3Browse/xmm-newton/xmmssc.html). Qualify the 2RXS interval ending February 1991 against the archive's stated June 1990 through August 1991 coverage.

**Distance convention.** All other ten tables agree within 1.76e-9 arcsec. For AllWISE and Gaia I recover the stored separations using `3600 hypot((RA_cat - RA) cos Dec, Dec_cat - Dec)` in degrees. The spherical discrepancies reach .00012311 and .00014425 arcsec. For ID 42, J1514.4-7719, IRSA returns J151450.01-772246.0 at 228.7084115, -77.3794572 in CSV, VOTable and FITS. The stored 5.036722865 arcsec becomes 5.036828281 on the sphere. The outermost parent, candidates selected and all control memberships are unchanged. Distinguish the stored distance formula from the spherical control recut.

**Executable validation.** In separate unpinned test copies I replaced the ID recipe with an invalid string, emptied `allwise_le_3p0_east_tids`, set the stride 3 arcsec AllWISE real denominator to one, or replaced eRASS1 ADQL with invalid text. Each separately passed [validate_frozen_inputs](bundle_p2_v4/reproduce_all.py#L229). It checks several sizes, inclusions and intersections. It does not derive all listed subsets and denominators from raw candidates. These are semantic tests of that routine in isolation. The external pin still detects changed bytes.

## 4. Selection, censoring and state construction

The Gaia veto removes 18 and leaves 3,584. Of these, 375 lack a Gaia ID, 542 lack parallax and 666 have nonzero LAT analysis flags. I required positive NVSS or fallback SUMSS flux and populated W1, W2 and W3. This leaves 3,371 rows, of which 500 use 843 MHz in the nominal 1.4 GHz proxy. The low-energy state does not use any X-ray, LAT spectral or 4LAC values. I rebuilt the standardized three-column matrix of negative radio-to-W1 index and negative dereddened colors, then diagonalized its Gram matrix. My leading eigenvector is (.566416, .573841, .591506) with 72.6913% variance. On 1,619 West objects it is (.563465, .572396, .595710). The population regression on available peaks gives `log10 nu_syn = 14.0053 + .71093 s` with r = .774. This axis is a proxy. The nominal 17.225 decades run from 144 MHz to the upper integration boundary of 100 GeV. There is no requirement of a measured 100 GeV photon per source.

### 4.1 Infrared limits have quantitative consequences

The [upper-limit statement](bundle_p2_v4/data/acquisition_provenance.json#L3460) needs an explicit scope. The 205 state rows with W3 S/N below two are acknowledged. The [AllWISE data dictionary](https://irsa.ipac.caltech.edu/data/WISE/docs/release/AllWISE/expsup/sec2_1a.html) specifies that a low-S/N `w3mpro` can encode a 95% upper limit on brightness. I retrieved `ph_qual` for the very same nearest sources. In 3,371 state rows I count **210 W3 U flags**, all with blank W3 magnitude errors. Five have tabulated S/N exactly 2.0, IDs 264, 1850, 2123, 2470 and 3260. W1 and W2 contain two and four U flags. In total 212 distinct rows have at least one U in those bands, including 75 West and 32 East primary rows. One more has W1 quality Z.

All these populated catalog values enter the state as numbers, with no censoring term. Even the 1,147-row clean WISE mask admits three W3 limits, and the 803-row joint mask retains IDs 264 and 2470. ID 2722, J1111.5+3455, has `AAUU`, W3 S/N 1.6 and `w3mpro=12.054`. Its position on the state axis inherits the limit. The limit on flux implies a lower bound on magnitude. It propagates into W2-W3, the PCA and its spline. Clarify that the positive X-ray response filter and infrared feature treatment are distinct.

I restandardized and relearned PCA on 3,158 sources with `ph_qual` matching `^[ABC]{3}`. My additional joint cut required `cc_flags=0000`, `ext_flg=0`, separation at most 1 arcsec, LAT flags zero and W3 S/N at least 3. I refit on the resulting 1,653-source state. This is a separate stress test from the sealed 803-row mask.

| Restriction | West N | West low / high | West Delta31 | East N | East low / high | East Delta31 |
|---|---:|---|---:|---:|---|---:|
| ABC in W1 to W3 | 1302 | +.522 / -1.538 | +230.26 | 772 | +.836 / -1.830 | +184.98 |
| Additional joint cut | 673 | +.387 / -1.614 | +101.02 | 409 | +.664 / -1.691 | +67.87 |

The signs survive. Under the additional cut East Delta3B is +10.77. Cut-dependent margins preclude transferring an eight-gate result automatically to another selection.

### 4.2 Ancillary data

I joined the [4LAC-DR3 high-latitude table](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/4LACDR3/) by name, recovering 3,383 matches out of 3,407 catalog entries, with none added by the low-latitude file. The high-table SHA-256 is `01ea965408db20baa007894b5710466d66bca6fbc794653710d6840d16381306`. With nonpositive numerical sentinels blanked I recover 1,799 redshifts, 2,617 synchrotron peak frequencies and peak energy fluxes, 2,865 high-energy peaks and 2,115 highest-photon entries. SED classes and VLBI names agree. The numeric checks used 5e-5 relative precision with allowance for redshift rounding of 5.1e-6.

The dust recipe specifies a position and extinction coefficients but lacks a pinned map product, pixel transform and interpolation. I tried the north and south [SFD 4096 maps](https://github.com/kbarbary/sfddata) with Astropy ICRS-to-Galactic coordinates, zero-based WCS and bilinear interpolation at the rounded counterparts. Map SHA-256 values were `50b6aaad0b880762d0fd081177802dcc17c39d7044a410dd5649e2dfd0503e97` and `84891a59054adab44a7be54051e4dcf0e66e3f13eee0d845ce3739242f553b83`. The median absolute E(B-V) difference is .000789 mag, maximum 1.829846 at ID 2636 (7.679271 versus 9.509117). Nearest pixel, cubic interpolation and raw FITS counterpart positions also fail to reproduce the column. This demonstrates under-specification. It does not adjudicate which dust estimate is correct. Using the bilinear values throughout and refitting gives Delta31 +217.75 and +171.74.

## 5. Numerical verification and model comparisons

### 5.1 Full trace of the matched search

I wrapped [fit_M3_varpro](bundle_p2_v4/reproduce_all.py#L544) and SciPy minimize in a separate full, non-fast computation. I checked caller, grid and bounds, top-five direct rescoring, start coordinates and separation, objective at each initial point, return status, objective finiteness and exact returned coordinates. I recomputed residuals from the original designs with LAPACK GELSS. This test bypassed the summary counters as evidence. Alternate models in this audit were accounted for separately.

| Fit family | Calls |
|---|---:|
| Observed flux, luminosity and variants / their folds / within-fold PCA | 14 + 70 + 15 |
| Transfer / corruption / West-only PCA | 8 + 1 + 1 |
| Bands / 60 draws per band / common masks | 7 + 420 + 7 |
| Paired observations / 200 draws per pair / bright subsets | 14 + 2800 + 6 |
| Four null families / smooth bilinear competitor | 500 + 100 |
| Sensitivity / observatory flags / full and reduced interaction fits | 13 + 8 + 9 |
| Width / spline knots / spectral or optical cuts / redshift shells | 2 + 4 + 6 + 6 |
| BAT center restriction / injections / matched free fits | 1 + 1250 + 2 |
| **Total** | **5264** |

All 5,264 fits used three local starts. The 35 by 14 grid runs over the 5th to 95th state percentiles and widths from .04 to .55 times the percentile span by default. Local bounds use **log width up to log of the full span**, wider than the grid. Starts use the best directly rescored candidate and separated alternatives exceeding .20 span in center or .12 span in width against earlier starts. Nelder-Mead used xatol 1e-7, fatol 1e-9 and 300 iterations, with retry budget 800 and a bounded Powell fallback. There is no draw-specific switch to one start.

Two deliberate width probes use .005, one BAT diagnostic caps the center at q90, and six reduced models add the full-model candidate to the grid. I observed 5,258 pools of 490 and six of 491, always three local starts. Removing the extra candidate in six separate reruns changes RSS by at most 1.71e-13. Thus the local rule is common and the recorded special diagnostics are real. Literal identity of every candidate pool would be inaccurate.

| Independent trace test | Result |
|---|---|
| Starts / first successes / retries / Powell | 15,792 / 15,791 / 1 / 0 |
| Optimizer calls including retry | 15,793 |
| Penalized or out-of-box final starts / final failures | **0 / 0** |
| Final objectives, min to max | 4.374488 to 608.853248 |
| Initial log-width round trips below the real-space floor | 591, all feasible in native log coordinates |
| Selected widths within 1e-10 of their floor | 3,957 |
| Maximum absolute RSS difference versus GELSS, M1 / M3 | 9.10e-13 / 4.55e-13 |
| Maximum difference from best converged local objective | 5.03e-11 |

The sole retry was the third start of zero-based fit 1762, the high member of an eRASS1 p3 versus p1 bootstrap. R3's problematic 3529, 3548 and 3613 now have finite feasible endpoints on every start. I used strict native bounds even though the result validator permits 1e-12 tolerance. The code clips the exponential after the log-space bounds check. I saw no final 1e18 penalty. Solver success is local. These tests give no theorem of global optimality.

The nominal 20-column X1 has rank 16 in the standard design because colors, the radio slope and a linear component of the spline are redundant. My independent M1/M3 rank counts were 16/19 (5,210), 16/18 (6), 17/20 (43), 18/21 (1), 20/23 (2) and 26/29 (2). Varying the covariates or spline changes the rank. I separately profiled the primary and secondary data with pivoted QR, analytic profile gradients, bounded L-BFGS-B from nine centers by three widths and direct SVD residual checks. It recovered the principal solutions. The [verified metrics](bundle_p2_v4/outputs/verified_metrics.json) agree with the trace for the counts and contrasts reported here.

### 5.2 Physical regression results

Delta31 denotes `BIC(M1) - BIC(M3) = n ln(RSS1/RSS3) - 5 ln n`. Delta3B uses the bilinear competitor and two extra parameters. BIC, conditional linear errors and rowwise paired scores are descriptive. Under zero interactions the shape parameters are unidentified. Many selected solutions lie on a boundary, and losses across folds share training data.

| Sample | N | Low / high slopes | Center / width | Actual zero | Delta31 | Delta3B |
|---|---:|---|---|---:|---:|---:|
| eRASS1 West | 1377 | +.518 / -1.437 | .347 / .182 | .161 | +217.69 | +75.46 |
| 2SXPS East | 805 | +.853 / -1.718 | .515 / .181 | .388 | +172.20 | +43.18 |
| 2SXPS all | 1577 | +.848 / -1.658 | .447 / .199 | .313 | +309.26 | +77.61 |
| 5XMM | 262 | +1.135 / -1.681 | .861 / .195 | .784 | +52.26 | +19.45 |
| CSC BB | 231 | +.650 / -1.708 | 1.220 / .389 | .844 | +25.70 | +3.49 |
| 2RXS rate | 1200 | +.341 / -.986 | .667 / .297 | .352 | +104.19 | +15.40 |
| BAT | 111 | +.689 / +5.024 | 2.174 / .193 | none | -13.98 | -3.94 |

West M1 has slope -.34539. The quadratic-in-state and class margins against M3 are +93.93 and +71.15 West, +50.16 and +65.45 East. With the relaxed width floor East moves to .0710, Delta31 +175.94 and zero .397. West moves to .1632 with +217.80. Resolution of a physical transition width is weak.

**Attribution.** I profiled each reduced shape again and subtracted one `ln n`. Omitting the index interaction costs +231.791, +180.504 and +313.598 BIC units in West, East and all XRT. Omitting the flux interaction costs **+10.504906652**, -3.119611 and -1.533949. The revised West text is correct at +10.504907, +10.505 and +10.50 at the stated precisions. The XRT flux interaction is disfavored in this family.

**Support checks.** XMM with SUM_FLAG at most 1 gives +49.31 (258), whereas zero gives -4.90 (109). CSC with a power-law aperture flux gives +29.52. Removing pileup leaves +4.04/+5.91 (175), and clearing pileup, extent and confusion leaves -2.49/-1.37 (112). These smaller tests depend on their flags and state range. LAT PowerLaw-only gives +91.34/+72.65. BLL-only gives -2.38/+22.29 and FSRQ-only -12.57/-14.18. Only 10/344 and 5/252 FSRQs lie above state .5. The evidence supports a result for the specified mixture. It does not establish one common within-class relationship.

## 6. Prediction, energy and negative controls

### 6.1 Fold reconstruction and transfer

The [OOF file](bundle_p2_v4/outputs/oof_predictions_all_models.csv.gz) SHA-256 is `477891e5a28ae11d49de4251bd540a834c2a53f6fe05c98f00269477ec15cf87`. There are 8,502 rows, 19 columns, ten samples, 2,490 distinct IDs, zero missing cells and zero duplicated sample-ID keys. West and East primary sets are disjoint. West shares 742 with all XRT and 559 with ROSAT. East is contained in all XRT. The row count is therefore much larger than the independent object count.

I rebuilt the masks, targets, names, shuffled fivefold splits (seed 42), training knots, centered gamma block, class indicators and all seven predictors. For M3 I used the traced training-fold shapes and independently solved the linear systems. I refit the trees using the specified depth 4, 150 iterations, learning rate .05, seed 42 and minimum leaf size 20. The 8,502 targets, 59,514 predictions and 59,514 squared losses agree within 5.001e-9 of the exports. Re-squaring rounded predictions and targets instead produces differences up to 3.93e-8. All 170 compared summary values match within 5e-7. Relative to v3 only the M3 columns changed, 3,699 predictions and 2,977 losses, with 937 predictions changing by over 1e-6 and maximum change .00858212 dex.

RMS values are in log units. All relative scores use `1 - MSE_j/MSE_0` on exactly the same outcomes. The paired score `z31` uses the mean loss improvement over M1 divided by its empirical standard error.

| Sample | N | M0 | M1 | Bilinear | Quadratic | M2 | M3 | M4 | M3 relative score | z31 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| eRASS1 West | 1377 | .49268 | .47321 | .44995 | .45207 | .44343 | .43465 | .40529 | .22167 | 6.25 |
| 2SXPS East | 805 | .52588 | .51134 | .46456 | .46493 | .47276 | .45400 | .44377 | .25470 | 6.36 |
| 2SXPS all | 1577 | .51684 | .50153 | .46223 | .46254 | .46535 | .44799 | .42585 | .24869 | 8.42 |
| 5XMM | 262 | .60065 | .57285 | .53577 | .52592 | .50312 | .50718 | .55720 | .28702 | 3.32 |
| CSC | 231 | .52852 | .51234 | .50252 | .49756 | .49660 | .49370 | .45744 | .12743 | 1.09 |
| 2RXS | 1200 | .41390 | .40073 | .38233 | .38263 | .38045 | .37915 | .37232 | .16088 | 5.37 |
| BAT | 111 | .41942 | .42560 | .43099 | .45623 | .41799 | .44455 | .37637 | -.12340 | -1.17 |
| Luminosity West | 967 | .52809 | .48577 | .45647 | .46028 | .44584 | .44034 | .42215 | .30473 | 5.49 |
| Luminosity East | 680 | .52792 | .50440 | .46130 | .47020 | .45793 | .44352 | .47007 | .29421 | 6.51 |
| Luminosity all XRT | 1292 | .51825 | .49297 | .45474 | .46236 | .44689 | .43619 | .43623 | .29159 | 8.27 |

M4 wins both primary comparisons by RMS. Against the bilinear fit M3 gives paired scores +4.71 West and only +1.33 East. M2 edges M3 in XMM. The luminosity all-XRT difference of .00004 dex between M3 and M4 is negligible. The main state transform and sample scalers use unlabeled covariates across folds. Relearning the PCA inside training folds gives .4351, .4522 and .4472 for West, East and all XRT. These results agree with the target intervention. A prospective predictor would require frozen transforms.

| Train to test | N | Raw M3 relative score / z31 | Target offset (dex) | Recentered score / z31 |
|---|---:|---:|---:|---:|
| West eRASS1 to East XRT | 805 | .17372 / 4.018 | +.469 | .21292 / 5.346 |
| East XRT to West eRASS1 | 1377 | .16075 / 2.765 | -.458 | .18376 / 3.747 |
| West eRASS1 to East XMM | 141 | .24052 / 3.010 | +.401 | .29582 / 3.043 |
| NVSS to SUMSS-only in West | 429 | .30203 / 4.483 | -.029 | .29723 / 4.478 |
| Confirmed classes to West BCU | 434 | .25867 / 2.599 | -.067 | .17902 / 2.126 |
| Confirmed classes to XRT BCU | 221 | .13067 / .922 | -.039 | .08471 / .540 |
| West to East 2RXS | 639 | .00936 / 4.495 | +11.194 | .14417 / 2.166 |
| East to West 2RXS | 561 | .00135 / 2.638 | +10.812 | .01451 / -1.047 |

The raw reverse score is 2.764839. A bilateral threshold of 3 fails. The frozen G4 threshold is 2.5 in reverse. With West-only PCA the forward raw score is .17377 at z = 4.019. Offsets require held-out targets. The radio split is by survey availability, and the 2RXS outcome is a count rate. Its raw relative score is dominated by the unit offset.

### 6.2 Paired sub-bands and sensitivity to detection

I reconstructed the paired contrasts from the individual solutions, checking identical design and state hashes for low and high members of each draw. Each row uses 200 paired resamples, sample SD and percentile intervals. The release holds the low-energy transformation and original spline design fixed within each bootstrap family. The nonpositive column counts center changes at or below zero. The final column counts draws with both slope zeros defined.

| Pair and selection | N | Change in center ± SD | 95% interval | Nonpositive | Change in zero | 95% interval | Valid zeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| XRT HB - SB | 1554 | .2496 ± .0737 | [.0902, .3494] | 0 | .2343 | [.1188, .3323] | 200 |
| XRT East | 790 | .1192 ± .0795 | [.0342, .3576] | 0 | .1511 | [.0663, .2765] | 200 |
| XRT both det flags zero | 1159 | .1444 ± .0912 | [.0338, .3655] | 0 | .1854 | [.0853, .3603] | 200 |
| XRT East, same flags | 595 | .0718 ± .1640 | [-.1238, .3234] | 24 | .1363 | [.0248, .3221] | 200 |
| eRASS1 p4 - p1 | 992 | .3664 ± .1501 | [.1218, .6836] | 0 | .4091 | [.1614, .6853] | 200 |
| eRASS1 p3 - p1 | 1222 | .0774 ± .0655 | [-.0340, .2262] | 14 | .0793 | [-.0214, .2113] | 200 |
| eRASS1 p4 - p1, both likelihoods at least 6 | 483 | .2283 ± .3879 | [-.0134, 1.2425] | 9 | .2595 | [.0440, .7349] | 199 |

In the last row, zero-based draw 138 has p4 slopes -.0490 and -1.1433. Both are negative and no zero exists. All 200 centers remain valid. Bright halves give center changes +.353 XRT and +.447 eRASS1. The bright eRASS1 likelihood intersection gives +.327 (396), with p4 Delta31 -1.07. Across individual bands, the 60-draw center SDs are .10368, .08306, .09728, .15711 for eRASS1 and .08809, .08346, .11175 for XRT. With every plotted band required, I get .287, .291, .391, .648 on 977 and .337, .410, .586 on 1,554. There is no requirement of strict monotonicity on all masks.

**Independent resampling challenge.** Of the 1,554 XRT pairs with two positive rates, only 1,330 have both [mean-rate significance flags](https://heasarc.gsfc.nasa.gov/W3Browse/swift/swift2sxps.html) equal to one. I required these flags for XRT and likelihood at least 6 in p1 and p4 for eRASS1, plus the 3,158-row infrared ABC parent selection in both. I resampled that entire parent set with replacement 200 times per survey, XRT first, using a single NumPy default RNG seeded 20261227. On each draw I recomputed scalers, PCA, eligible pairs and spline knots, then fit both responses with the same three-start routine. These 804 fits include the observed pairs.

| Sample | Observed N | Center change | Resampled SD | 95% interval | Nonpositive | Zero change and 95% interval |
|---|---:|---:|---:|---:|---:|---|
| XRT | 1274 | +.2709 | .0858 | [.1099, .4108] | 0/200 | +.2673 [.1428, .3863] |
| eRASS1 | 444 | +.2923 | .2531 | [.0477, .5719] | 2/200 | +.3070 [.0547, .5467] |

All 400 paired zero differences were defined. The result strengthens the empirical endpoint observation under a different selection. Band-dependent sensitivity, archive averaging, correlated errors, absorption, response conversion and selection on positive measurements remain. These are geometric band midpoints in the observer frame. They cannot establish a universal energy dependence for individual jets.

### 6.3 BAT and the sealed null families

The [README](bundle_p2_v4/README.md), [REPORT](bundle_p2_v4/REPORT.md) and [verdict rationale](bundle_p2_v4/VERDICT.json) all say **no BIC support for M3 over M1**. I confirm the correction. On 111 BAT objects RSS1 = 9.056791. The best recovered q95 center is 2.173532, width .193194, RSS3 = 8.308839 and Delta31 = -13.9800. Only six lie above it. The center-interior solution has center -.269528, the same lower width bound, RSS3 = 8.355356, slopes +.959 and +.350 and Delta31 = -14.5997. Both RSS improvements fall short of the penalty `5 ln(111) = 23.55`. The restricted high-state slope is -.136 ± .309.

| Injected center / slope change | Negative high slope / 250 | Negative and Delta31 above 10 / 250 |
|---|---:|---:|
| .50 / -2.0 | 250 | 105 (42.0%) |
| .50 / -2.5 | 250 | 208 (83.2%) |
| 1.50 / -2.0 | 190 | 2 (0.8%) |
| 1.50 / -2.5 | 210 | 6 (2.4%) |
| Constant +.80 | 50 | 0 |

These are [conditional injections](bundle_p2_v4/reproduce_all.py#L2656) of width .20 with the BAT covariates and Gaussian noise calibrated to M0. On 110 matched BAT and XRT rows I independently get +1.43624 ± .88998 (HC3), interval [-.3081, 3.1806], maximum leverage .91155, at fixed center .50 and width .20. Free-fit Delta31 values are -14.01 and -.54. The data have little power against a shifted transition. A physical shutdown is unproven.

| Sealed West challenge | Draws | Maximum Delta31 | Above +10 |
|---|---:|---:|---:|
| Shuffle G jointly within state deciles | 200 | -3.3243 | 0 |
| Flux selection | 100 | -17.9543 | 0 |
| Galactic attenuation proxy | 100 | -17.7374 | 0 |
| Linear plus t4 flares | 100 | -6.5277 | 0 |
| Smooth bilinear signal | 100 | +199.5902 | 100 |

The first 500 are the G7 set. The last 100 yield 100 sign flips, zero Delta3B at least 25 and a largest Delta3B of -4.5280. These reproduce the [specified tests](bundle_p2_v4/reproduce_all.py#L2312). Their common search fixes the R3 asymmetry. The flux selection mock changes the retained mask by design. An attenuation in E(B-V) represents only a proxy for a spectral response. No simulation here calibrates the error rate of an entire multi-instrument search. Zero successes in a finite ensemble cannot establish probability zero.

### 6.4 Distance, availability and residuals

I integrated flat Lambda-CDM distances with H0 = 70 and matter density .3, positive 4LAC redshift preferred to Milliquas, .002 < z < 6. There are 2,359 usable redshifts, 574 Milliquas-only cases and 106 disagreements over .1. With X-ray index 2, no GeV index-dependent K term and a log(1+z) control I obtain Delta31 +159.03, +162.10 and +297.51 West, East and all XRT. The varying-index and GeV K variant gives +163.26/+163.87 and 4LAC-only gives +145.57/+145.42. In ascending redshift shells the XRT values are +38.87, +48.16, +74.40 and eRASS1 gives +26.17, +26.52, +15.49. Only 28 of the 336 high-redshift West objects exceed state .5. Common distance factors and redshift selection remain.

I refit the fivefold logistic availability models with training log-loss center selection from 0 to 1.2 in steps of .1 at width .35. West eRASS1 gives 1,377/1,619, AUC .76860 to .79468, gain .01862 bits, z = 3.190. ROSAT gives 1,200/3,371, .80825 to .83334, .03782 bits, z = 6.238. Pointed East XRT gives 806/1,752, .82220 to .82592, .00512 bits, z = 1.162. ID 3149, J1456.0+5051, has populated zero XRT flux, hence the 806 versus 805. Availability combines exposure, targeting, depth and detectability. A censored response likelihood would need object-specific limits.

For 742 pairs the regression of log XRT on a constant, log eRASS1 and state yields coefficients (-1.682412, .825833, -.054842). Residual RMS is .3347245 dex, RMS divided by sqrt(2) is .236686 and the scaled median absolute residual divided by sqrt(2) is .214070. Subtracting .056020 from both **full West** M0 and M3 held-out mean squared errors (.242730 and .188923) gives 28.8185% relative reduction. The denominator for those two errors is 1,377. The proxy uses 742. The fitted slope differs from unity, bandpasses differ and independence and equal epoch noise are assumptions. This arithmetic cannot isolate intrinsic steady-state variance.

I recomputed the two median-centered, MAD-scaled M3 residuals. Their correlation is .688148 in 742 pairs, .669461 after removing the three extremes. The [combined score](bundle_p2_v4/outputs/dual_obs_decoupled_outliers.csv) has SD 1.427078. Same-sign exceedances on both axes number six at 2.5 and three at 3.0. IDs 166, 1183 and 2722 have combined scores +6.4387, -5.6546 and +5.6530. Extension, infrared artifacts and a W3 limit with LAT flag 16 deserve checking before any physical inference. The scores provide neither Gaussian significance nor a multiplicity-corrected tail probability. Both [empirical BCU score](bundle_p2_v4/outputs/bcu_xray_mechanism_predictions.csv) columns reproduce within 5e-7, with West-score classes 706 low, 73 intermediate and 388 high among 1,167. There are no independent mechanism labels here.

## 7. Native visual and provenance checks

I inspected all four PNGs at 1:1 in 14 unscaled, lossless tiles. I reassembled the decoded arrays exactly and separately rerendered from the instrumented run, obtaining the same four PNG hashes. Geometry checks used the actual 300 dpi renderer. All pixels are opaque. The outer ink margins are 12, 13, 11 and 13 pixels left, top, right and bottom when any RGB channel below 250 counts as ink. No material clipping or annotation obstruction was found.

| Figure and native pixels | Inspection |
|---|---|
| [1. Sign reversal](bundle_p2_v4/figures/fig1_sign_reversal_phase_transition.png), 3780 x 2760 | East x offset +.05 is declared. The West center .347 and zero .161 are distinct. BAT's center-interior curve is identified separately from q95 and its six upper objects. In D the 657 and 502 markers use center ± .45, slightly different from the fixed tails. Marker edges clear the axes by at least 29 px and none hit the legend. The residual trend lines in D are descriptive. |
| [2. Energy ladder](bundle_p2_v4/figures/fig2_energy_crossover_ladder.png), 4140 x 1440 | The bands at 1.414 keV share an abscissa and partly overplot. Both colors and caps are discernible. Panel B labels 3.4 and 2.4 as observed shift divided by bootstrap SD. The maximum density 6.4173 lies below 7.8 and the legend clears the tallest bar by 50.5 px. C declares the +.06 offset. |
| [3. Transfers](bundle_p2_v4/figures/fig3_zeroshot_transfers_and_models.png), 4200 x 1740 | The plotted subset is intelligible. Diamonds mark the six unadjusted flux transfers. Both count-rate rows are labeled as recentered only. The note starts 23.6 px right of zero, with 202 px right and 22 px bottom clearance. No text intersects the legend. |
| [4. Stress tests](bundle_p2_v4/figures/fig4_adversarial_mocks_and_outliers.png), 3960 x 2760 | A depicts the specified 500 draws. Read its 0% as a sample fraction. B shows all 13 cuts, including the near-zero negative XRT BCU result. The trailing asterisk on that row lacks a local explanation. C names the noise proxy. D separates 739 from 742, uses score units and keys all three labeled points. No point touches the key or legend. Minimum marker-edge clearance exceeds 63 px. |

I reconstructed the 14 linear bins and their reported HC1 bars to 1.1e-14 and the 12 logistic bins and curvature errors to 7.8e-12. The linear HC1 expression uses the nominal column count even in a rank-deficient design. The logistic curvature bars omit the penalty in the information matrix. Neither bar set accounts for model selection. Direct XRT to 2RXS log-log slopes and Spearman correlations are .611955/.648671 (852), .615456/.651084 (823) and .579446/.631137 (396). The .304655 correlation for 561 East-to-West transfer targets uses the predicted increment and target residual against M0.

### 7.1 Dated hunt check

The [V0 receipts](bundle_p2_v4/data/gate_v0_live_receipts.json#L523) distinguish the seven submissions on 2026-12-25 from nine at 2026-12-27 02:51:34 UTC. The additions were [ALFALFA pair centroids](https://skydex.org/alfalfa-pair-centroids.md) and [xCOLD GASS redshifts](https://skydex.org/xcoldgass-co21-redshift-audit.md). I fetched the [SkyDex hunt](https://skydex.org/hunts.txt?id=multiwavelength-galaxy-connections) at 04:42:12 UTC on December 27. The HTTP 200 response had 4,277 bytes, SHA-256 `10863663b2c3cc31caa75a46639fb0055ea5cd3ecf51ecc489a914923cd8decd` and **ten** entries, adding [hydrogen gas and supernova hosts](https://skydex.org/hydrogen-gas-core-collapse-supernova-hosts.md).

I read the ten submission texts for the specified strings. All nine previously listed bodies matched their recorded lengths, with zero case-insensitive 4FGL or 4LAC hits. The tenth also has neither. The [NEOWISE analysis](https://skydex.org/multiepoch-xray-neowise-galaxy-coupling.md) shares 2SXPS (15 mentions), CSC (9) and discusses blazar exclusions (6 mentions of blazar). It studies a different outcome. The dated reconciliation passes. The later count supersedes nine for my observation time only. Lengths cannot prove identity of historical bodies without hashes.

The [explicit Zenodo query](https://zenodo.org/api/records?q=%2B4LAC%20%2BX-ray%20%2Bgamma-ray&size=25) returned the same 15 record IDs. [BlazEr1, section 5.7.1](https://arxiv.org/html/2510.25589v2) provides related X-ray and gamma-ray comparisons. The [first author](https://arxiv.org/abs/2510.25589v2) is Haemmerich. Correct the spelling in V0. My check supports a narrow distinction in estimand. It cannot grant universal priority or external validation.

## 8. Scale v1.0 decision and conditions for release

I evaluated the [eight frozen gates](bundle_p2_v4/reproduce_all.py#L1058) on the reconstructed results.

| Gate | Decision and scope |
|---|---|
| G1 | Pass. West satisfies both slope bounds, Delta31 at least 100, Delta3B at least 25 and z31 at least 4.5 |
| G2 | Pass. East satisfies the same limits with zero common LAT IDs |
| G3 | Pass. Inclusive XMM, CSC and 2RXS clear their slope and BIC thresholds. Both BAT endpoints are positive and Delta31 is negative |
| G4 | Pass. Raw forward and reverse, recentered reverse and both auxiliary scores clear their own limits. Leakage maxima are exactly zero |
| G5 | Pass. Both primary center changes exceed .10 and both observed nonpositive fractions are zero |
| G6 | Pass. Both luminosity contrasts exceed 80 and relative scores exceed .20. West and ROSAT availability gains and log-loss scores clear their thresholds |
| G7 | Pass for the four declared families. Every Delta31 is negative. The index-curvature challenge in section 2 is outside this predicate |
| G8 | Pass. Joint clean, 4LAC, LoTSS and single-index West give +129.11, +124.26, +160.65 and +166.12 against 80, 80, 80 and 100 |

**Independent grade A · E2 · [PHYS].** My falsifiable claim is that in these versioned samples the low and high state tails have opposite fitted LAT-index slopes under the stated controls, and the M3 endpoint centers shift upward in the two primary paired comparisons. A pooled linear slope obscures this structure. The result changes the choice of baseline for an X-ray spectral association analysis and merits a dedicated treatment, comparable to the optical/IR reversals in [Scale v1.0](../../../DISCOVERY_CLASSIFICATION_SCALE.md) case #93. The domain is the measured spectral relation. The reusable identification in #800 is an S anchor. A comparably consequential reference result or prospective prediction is missing here.

The complementary observations, adversarial refits, explicit rivals, matched solver, hashes and independent local reconstructions support E2 for that restricted statement. This remains one investigation. I assign E1 to the stronger claim of an index derivative whose sign is controlled by state alone across the common range of g. I found no qualifying external recovery of this estimand for E3. An inverse-Compton to synchrotron transition is also a hypothesis at E1. LAT index and flux share a spectral fit. Peak placement, beaming, population mixture, host contribution, absorption and asynchronous variability can alter this cross-sectional gradient. No individual temporal transition has been established.

**Required before release**

1. The release maintainer should preserve all four seals. In a successor, pin the name map, correct the ID description, supply executable query parts and complete column mappings, document the dust pixels and the distance conventions, and reconcile coverage and shifted ID claims. Validate the candidate sets, denominators, proper nesting, multiplicities and exact IDs against those inputs. An offline verifier can use archived candidate tables without requiring live services.
2. The science lead should explicitly identify infrared limits, publish the detection-only sensitivity and separate catalog availability from flux censoring. Restrict the headline to fitted projections or demonstrate the interaction against a flexible additive index baseline on overlapping support. Keep the matched three-start rule and repeat the two outer jobs on the successor.
3. For a stronger physical claim, freeze support, band response, selection, training transformations and competing predictions before a new exposure-matched sample. Compare fitted derivatives at the same g and low-energy covariates with flux-index covariance and source-specific limits. Precise same-sign tail slopes would defeat generalization. A precise zero or negative response-matched endpoint contrast would defeat the energy extension. Contemporaneous X-ray slopes and curvature can test the emission interpretation. A consequential common-loss prediction on untouched data could reopen S.

**Disposition.** R3's numerical blocker is closed. The archive blocker persists through a reproducibly incorrect key rule and incomplete acquisition contract. The competing model further limits the scientific wording. The surviving empirical results justify correction and another pinned review.

VERDICT: ASTRA_NEEDS_FIX
