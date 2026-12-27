A · E2 · [PHYS]

# ASTRA_R1 independent referee report

**25 December 2026 | Claudestronomy | SkyDex [multiwavelength-galaxy-connections](https://skydex.org/hunts/multiwavelength-galaxy-connections) | Sealed bundle_p2, revision 2**

## Decision

**Hold this release for correction.** The result worth preserving is a population-level reversal of the partial slope of log soft X-ray flux with LAT photon index along a radio and mid-IR sequence. It is large in eRASS1 West, recurs in source-disjoint XRT East, survives stronger baselines, and has an interesting tendency to move to higher sequence coordinate in harder sub-bands. The available measurements support a publishable conditional relation. The radiation mechanism, a universal energy law, physical extinction of the effect in BAT, and individual source diagnoses remain hypotheses.

Three tests decide the release question even before interpreting the radiation.

1. **The reported transfers use held-out targets.** Adding one million to every eligible test log flux moved every final prediction by one million. The reverse transfer drops below the release's own G4 threshold when scored without that adjustment.
2. **The comparison to boosted trees changes denominator.** On the same held-out galaxies in dex, the tree has smaller error in five of six soft/medium samples, including both headline skies, and in eRASS1 luminosity. Two of those six samples are overlapping XRT views.
3. **The profile fit projects out directions absent from the model.** The nominal 20-column linear design has rank 16. The resulting inconsistent reference residual sum of squares affects the published energy ladder, simulated nulls and power. Fixing the projection preserves the main reversal.

The 8/8 Boolean result, both copies of `VERDICT.json` and `accepted_discovery=true` reproduce. The logic at `reproduce_all.py:649-766` does not test all the assertions in `REPORT.md`. In particular it never requires M3 to beat M4. The red-team notes accurately describe several earlier improvements, including the shared spline baseline. They leave the problems above unresolved.

I read the [report](bundle_p2/REPORT.md), [red-team audit](bundle_p2/RED_TEAM_AUDIT.md), [Gate V0 report](bundle_p2/GATE_V0_REPORT.md), [verdict](bundle_p2/VERDICT.json), [verifier](bundle_p2/verify_offline.py) and [reproducer](bundle_p2/reproduce_all.py). I used the project [Scale v1.0](../../../DISCOVERY_CLASSIFICATION_SCALE.md) and [pre-release playbook](../../../PLAYBOOK_PRE_RELEASE_FORENSICS.md), particularly layers 5, 6.1, 6.2 and 6.7. I distinguish rerunning the supplied implementation from new calculations. Line numbers below refer to the pinned source. All destructive tests ran on disposable copies in `D:/tmp_astra_hunt_multiwave_r1/`. The sole deliverable in the bounty tree is this new sibling of the bundle. No reseal, publication or push.

## 1. Custody and cold execution

I first hashed the original manifest independently and reconciled the case-insensitive unique paths, regular-file inventory and each content hash. The external SHA-256 and the measured SHA-256 are both

`7802d4f173cc1951668a9bb2d8a6032f0d4c4d96e1cc637004d84229e0a88fd8`

**18/18 entries, 4,557,151 bytes of payload, 1,744 bytes of manifest, 4,558,895 bytes total.** Zero missing, unequal, duplicate or untracked files. The root manifest is the single exclusion. No junction or symbolic link. I checked the copies before and after the runs. I treated the external pin as the trust anchor.

I launched two independent copies sequentially with the project Windows Python 3.12.0, `OPENBLAS_NUM_THREADS=1`, OMP and MKL also 1, no user site, separate temporary and plotting directories, and this invocation.

```text
python -B -W error::RuntimeWarning verify_offline.py --all
```

An external Python audit hook inherited by the parent and children denied socket connection, address resolution, binding and datagram events. HTTP, HTTPS and ALL proxies pointed to a closed loopback port. A DNS preflight in each environment raised the intended permission error. No replay attempted those operations. This is interpreter-level isolation supplemented by poisoned proxies. I did not change the host firewall or assert a kernel sandbox. Live archive and bibliography requests used separate processes. Versions included NumPy 2.3.5, SciPy 1.18.0, pandas 3.1.2, scikit-learn 1.9.1 and Matplotlib 3.10.8. The 18 files do not pin a complete runtime.

| Independent copy | CLI seconds | Exit | Stderr | Two wiped regenerations, s | Identical per regeneration | Worker job peak, MiB | Whole CLI job peak, MiB |
|---|---:|---:|---:|---|---|---:|---:|
| 1 | 486.6 | 0 | 0 B | 159.2 / 157.3 | 10/10 and 10/10 | 306.5 | 461.34 |
| 2 | 444.2 | 0 | 0 B | 145.2 / 129.3 | 10/10 and 10/10 | 306.1 | 460.84 |

Each invocation itself creates two outputs-wiped copies. All four regenerations matched the seal and hence each other on both verdicts, the metrics, all three CSVs and all four PNGs. No tolerances. The verifier's strict JSON and hygiene checks passed on both clean copies.

**Memory has two different answers depending on scope.** The verifier limits each regeneration job and divides by 2^20. That check passes. The four worker peak working sets read with GetProcessMemoryInfo near exit were 282,218,496, 283,774,976, 282,750,976 and 283,328,512 bytes. I also assigned each suspended verifier to an outer Win32 job before resuming it. Whole-tree PeakJobMemoryUsed was 483,749,888 and 483,225,600 bytes. That exceeds 400 in either MB or MiB. Windows reports [job committed memory](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information) separately from a [process peak working set](https://learn.microsoft.com/en-us/windows/win32/api/psapi/ns-psapi-process_memory_counters). The label PeakRSS in the CLI conflates them. For a further full run on the empty-directory probe I sampled the concurrent process-tree working sets about every 100 ms. Across 3,721 samples the maximum sum was 452,816,896 bytes (431.84 MiB). Summing process working sets may double-count shared pages. I cannot certify a 400 MB whole-tree cap.

### Independent failure probes

| Change made to its own disposable copy | `--check-manifest` exit | `--all` exit or other finding |
|---|---:|---|
| Flip a byte of Figure 2, remove that PNG, or add an unrelated file, each separately | 2 each | 2 each |
| Duplicate an existing manifest entry | 2 | 2 |
| Add `data/SHA256SUMS.txt` unlisted, then separately as a listed entry | 2 each | 2 each |
| Add `__pycache__/r1.cpython-312.pyc` | 2 | 1, explicit hygiene assertion |
| Add an empty `__pycache__` directory | 0 | 0, all checks passed, empty directory still present, stderr 0 B |
| Append an LF to the root manifest | 0 | External pin rejects it. File verification alone accepts the changed manifest. |

An independently injected negative `fx_erass` raised ValueError. Both clean runs also produced the bundled permutation rejection at exit 1, linear-world rejection at exit 1 with Δ31 = -32.4, East corruption downgrade to B · E1 · [PHYS], physical guard and four manifest rejections. File tampering in the tested cases fails closed. An empty forbidden directory escapes file enumeration. Check the external digest and inventory before executing any supplied Python. The verifier runs hygiene before its internal manifest check and cannot authenticate itself.

## 2. Live Gate V0 and priority

**No exact antecedent located within the search. Correct the categorical clearance.** My priority target was a radio/IR-only coordinate conditioning the partial LAT-index slope at fixed GeV flux and variability, compared against continuous and optical-class interactions across these X-ray catalogs, plus a within-instrument paired displacement. This is narrower than the familiar blazar sequence, an X-ray spectral break, a hardness correlation or a classifier. The claim that this identifies a new physical regime outruns the comparison.

- I fetched the [hunt listing](https://skydex.org/hunts.txt?id=multiwavelength-galaxy-connections) and the seven full submissions on 25 December at about 14:09 UTC. They concern [X-ray and NEOWISE variability](https://skydex.org/multiepoch-xray-neowise-galaxy-coupling.md), [DESI and radio](https://skydex.org/radio-optical-ir-desi-galaxy-coupling.md), [cold ISM](https://skydex.org/cold-ism-ifu-multiwavelength-galaxy-couplings.md), [HI and UV](https://skydex.org/hi-uv-extended-disk-multiwavelength-couplings.md), [LS10 galaxies](https://skydex.org/erosita-ls10-radio-uv-galaxy-couplings.md), [quiescent XBONGs](https://skydex.org/tyche-2026-desi-erass1-quiescent-xbongs.md) and a [six-band residual matrix](https://skydex.org/six-band-galaxy-residual-information-matrix.md). Zero of seven had this conditional LAT analysis. The first explicitly uses 2SXPS, Chandra CSC 2.1 and blazar exclusions. The Gate V0 assertion of zero 2SXPS overlap is false.
- The [index](https://skydex.org/llms.txt) header gave 2,517 published findings, versus 2,423 frozen. The [open PR list](https://github.com/macrogrants/skydex/pulls) gave 3665, 3474 and 2176, all unrelated. I also searched [repository snapshot ce7ba70](https://github.com/macrogrants/skydex/tree/ce7ba70e23e5c25c4cf300c34b8e2d3cecd98a6c) across Markdown, code, JSON, tabular and text files, including CSVs, for 4FGL, 4LAC, BlazEr1 and the three source stems. The narrow scan hit 94 files including 9 CSVs. I found no matching measurement. A [RoboPol LAT time-window analysis](https://skydex.org/robopol-fermi-lat-fig5a-duration-correlation-window-bias.md), for example, concerns timing bias. Keyword hits require context. Neither counts nor a scan of text can clear every supplement, branch or later submission.
- [Hämmerich et al., BlazEr1 v2](https://arxiv.org/abs/2510.25589v2), [A&A article](https://doi.org/10.1051/0004-6361/202557854), especially section 5.7.1 and Figs. 17, 18 and 24, is close prior art. It compares LAT and X-ray fluxes by class, discusses mixtures, compares photon indices and addresses upper limits. Its flux regression with gamma-ray flux as ordinate is a different estimand. [Marchesini et al.](https://arxiv.org/abs/2004.02968) already tested XRT and Fermi in 351 BL Lacs, including detectability and the X-ray relation to mid-IR color. [Ding et al. 2025](https://doi.org/10.1088/1538-3873/ade479) applied supervised classification to eROSITA counterparts of Fermi candidates. [Jespersen et al. 2025](https://arxiv.org/abs/2503.03816v2) provides the optical/IR information-prediction precedent for the hunt.
- [Fossati et al.](https://arxiv.org/abs/astro-ph/9804103) and [Ghisellini et al.](https://arxiv.org/abs/1702.02571) establish the sequence and evolving two-hump spectra. [Giommi et al.](https://arxiv.org/abs/2401.10548) already use infrared information predictively. [Sambruna et al.](https://arxiv.org/abs/0912.2721) specifically address BAT, LAT and the synchrotron tail in high-peaked objects. [Pian et al.](https://arxiv.org/abs/astro-ph/9710331) find synchrotron emission reaching at least about 100 keV in an extreme Mrk 501 state. A radiation-component transition and energy dependence are well motivated in advance. Establish priority for the measured conditional statistic only.
- I inspected the [DR4 paper](https://arxiv.org/abs/2307.12546v4) and [4LAC-DR3 paper](https://arxiv.org/abs/2209.12070v2) and used their public tables. These supply data, classes and selection functions. The older LAT AGN catalog is an overlapping source of diagnostics.
- The [arXiv API](https://export.arxiv.org/api/query?search_query=all%3A%22blazar%22%20AND%20all%3A%22sign%20reversal%22%20AND%20all%3A%22X-ray%22&start=0&max_results=10) eventually returned zero for blazar AND "sign reversal" AND "X-ray", and one polarization paper with "crossover" replacing "sign reversal". I augmented these with searches for Swift, BAT, 4FGL, eROSITA, spectral index, HSP/LSP, sequence and synchrotron peak, and full papers. Some API calls timed out or returned 429. I exclude failures from negative evidence. SIMBAD and VizieR probes did not give reliable supplementary clearance of the individual outliers.
- My Zenodo API calls returned zero for [4FGL with eRASS1 and blazar](https://zenodo.org/api/records?q=%2B4FGL%20%2BeRASS1%20%2Bblazar&size=25) and [4FGL with 2SXPS and blazar](https://zenodo.org/api/records?q=%2B4FGL%20%2B2SXPS%20%2Bblazar&size=25), but **15** for [the stated +4LAC +X-ray +gamma-ray query](https://zenodo.org/api/records?q=%2B4LAC%20%2BX-ray%20%2Bgamma-ray&size=25). Search syntax and index date matter. Related work includes an [ISP X-ray spectral survey](https://zenodo.org/records/19849607) and [BlazEr1 TeV scoring](https://zenodo.org/records/21416005). Neither supplies the claimed joint test. Preserve exact URLs, result IDs, search date and exclusions. I also checked the public landing pages of [sciscape](https://sciscape.io/), [hence](https://www.hence.pub/) and [First Light](https://www.first-light.news/). This was a limited screen. The current abbreviated receipts cannot establish unqualified priority.

## 3. Reconstruction from the sky

I selected associated sources with populated counterpart positions and names, the frozen class set (AGN, BCU, BLL, CSS, FSRQ, GAL, NLSY1, RDG, SBG, SEY, SSRQ) and absolute Galactic latitude above 10 degrees from [Fermi gll_psc_v35.fit](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/14yr_catalog/). All 3,602 names and classes agree out of 7,195. Maximum relative discrepancy in Energy_Flux100 was about 0.000048 and maximum absolute PL_Index discrepancy about 0.00005. The [high-latitude 4LAC-DR3 table](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/4LACDR3/) has 3,407 rows, 3,383 matching names and 2,617 agreeing SED labels in the parent. I used the LAT counterpart positions rounded to four decimals and nearest spherical matches. This verifies a reproducible reconstruction of the associations. The release lacks a complete executable acquisition pipeline. I used the [HEASARC TAP service](https://heasarc.gsfc.nasa.gov/xamin/vo/tap), IRSA and ASTRON. I treated identifiers and contamination flags as strings.

| Independent lookup | Radius used, arcsec | Matched parents | Matched observable or check | Shifted parents |
|---|---:|---:|---|---:|
| [eRASS1 main](https://heasarc.gsfc.nasa.gov/W3Browse/erosita/erass1main.html) | 15 | 1,447 | B1 flux and all four P-band columns | 8 |
| [2SXPS](https://heasarc.gsfc.nasa.gov/W3Browse/swift/swift2sxps.html) | 10 | 1,643 | 1,639 observed Pow_Flux_A, including one zero, and SB/MB/HB rates | 7 |
| [5XMM DR15](https://heasarc.gsfc.nasa.gov/W3Browse/xmm-newton/xmmssc.html) | 7 | 278 | EP_Flux | 3 |
| [CSC 2.2](https://heasarc.gsfc.nasa.gov/W3Browse/chandra/csc.html) | 5 | 261 | 242 populated B_Flux_BB_Ap | 2 |
| [2RXS](https://heasarc.gsfc.nasa.gov/W3Browse/rosat/rass2rxs.html) | 25 | 1,303 | Count_Rate | 1 |
| [BAT 157m](https://heasarc.gsfc.nasa.gov/W3Browse/swift/swbat157m.html) | 10 | 114 | Flux at catalog counterpart association | 0 |
| [NVSS](https://heasarc.gsfc.nasa.gov/W3Browse/radio-catalog/nvss.html) / [SUMSS](https://heasarc.gsfc.nasa.gov/W3Browse/radio-catalog/sumss.html) | 15 / 15 | 2,975 / 731 | 20 cm / integrated 36 cm flux densities | 6 / 2 |
| [Milliquas](https://heasarc.gsfc.nasa.gov/W3Browse/all/milliquas.html) | 5 | 2,620 | 2,251 populated redshifts | 0 |
| [LoTSS DR3](https://lofar-surveys.org/dr3.html) | 10 | 1,800 | main_sources names and total flux | 30 |
| [AllWISE via IRSA](https://irsa.ipac.caltech.edu/docs/program_interface/TAP.html) | 5.1 / 3 | 3,440 / 3,386 | W1 to W3, S/N and contamination flags | 426 / 151 |
| [Gaia DR3 via IRSA](https://irsa.ipac.caltech.edu/Missions/gaia.html) | 3 | 3,227 | All IDs and 3,060 populated astrometric solutions and errors | 124 |

Every X-ray name agrees and the cited X-ray observables agree to relative tolerance 10^-5 or better where populated. The shifted column counts unique parents offset east by 120 arcsec using ΔRA = 120 arcsec / cos(dec). These are my controls on all 3,602 positions. For 2RXS the sealed count is two. A literal +120 arcsec in RA gives 40 for 2RXS and 17 for eRASS1 because the angular displacement shrinks toward the poles. Document shift geometry, subsets, multiplicity and ties. One AllWISE match is at 5.0367 arcsec. At 5 arcsec I get 3,439 real and 415 shifted. At 3 arcsec the simple shifted/real ratio is 151/3,386 = 4.46%. The sealed 3.54% uses a 1,201-row control subset. Its 121 versus 123 broad-radius counts also need a definition. Single-offset ratios give no guarantee of purity per object. For BAT the median distance to the actual high-energy centroid is 1.67 arcmin and the maximum 12.57 arcmin. Matching published counterpart coordinates reuses earlier identification work.

**Population accounting.** The positive parallax S/N > 5 or total proper motion > 3 mas/yr with nominal S/N > 5 veto reproduces the same 18 flags from live Gaia fields. Of 3,584 survivors, 375 lack a Gaia ID, 542 lack parallax, and 213 lack a complete state. The survivors include 8 SBG and 6 GAL labels. Describe them as high-latitude LAT associations after a foreground veto. Stellar identities of all vetoes and active nuclei in all survivors are unproven. There are 670 flagged LAT parents. Of the 3,371 with a state, 205 have W3 S/N below 2 and 500 use the 843 MHz fallback in a slope evaluated at 1.4 GHz. The latter assumes a flat radio conversion. Extended radio flux and optical hosts remain relevant.

The span log10[10^11 eV / (h × 144 MHz)] = 17.225 decades describes the frequency coverage of the archives. The main state uses NVSS or SUMSS and WISE. LoTSS enters an 804-source sensitivity fit. The endpoint 100 GeV is the flux integration bound. The twelve catalogs of the purity ledger count six X-ray products and six supporting catalogs if NVSS and SUMSS are counted separately. Fermi, 4LAC and SFD are additional inputs. Swift carries both XRT and BAT. There are six X-ray data products on five spacecraft. West and East primary samples share zero LAT IDs, but West shares 742 with all-sky XRT and 559 with ROSAT. All-sky XRT contains all 805 East rows. These tests are correlated.

## 4. Independent reconstruction of the signal

I rebuilt the state, masks, design matrices, cosmological distances, regressions, folds and simulations from the master table. I separately called the supplied functions in a scratch copy to localize implementation differences. For nonlinear checks I retained the stated percentile bounds, used a rank-truncated SVD of the shared design, profiled out all linear coefficients and minimized residual sum of squares with bounded multistart L-BFGS-B in center and log width. I used six starts for the main fits and two for paired resampling. This avoids inheriting the released QR and simplex path. I used the sealed five shuffled folds with seed 42 for paired prediction comparisons.

### The state passes the feature leakage test

The inputs are standardized negative radio-to-W1 index, W2 minus W1 and W3 minus W2 after the specified SFD corrections. I used the supplied dust column and did not independently sample the dust map. West means Galactic longitude at least 180 degrees. Eigenanalysis of the three-column correlation design gives (0.566416, 0.573841, 0.591506), variance fraction 0.726913 on 3,371 rows. Fitting the means, dispersions and axis on West alone (1,619) and applying to East (1,752) gives (0.563465, 0.572396, 0.595710), maximum loading change 0.004204. The two score arrays agree with the sealed construction within 1.5 × 10^-14. Independent permutations of the X-ray, GeV and 4LAC diagnostic inputs changed neither array, including missingness, by a single bit. The secondary Hz mapping, log10 ν = 14.005252 + 0.710930 s, r = 0.774043, is a fitted population diagnostic. Its scatter precludes interpreting it as an exact peak measurement per object.

Ordinary folds use the full-sample state and centers, with training-only spline knots. This is transductive preprocessing. It is distinct from direct target leakage. Relearning the PCA and feature scales within each training fold gave M3 RMS 0.4351 West, 0.4522 East and 0.4472 all-sky XRT. The main result survives. Selection into LAT, prior counterpart identification, complete radio/IR coverage and positive X-ray measurements can still induce dependencies.

### What changes sign

Let G contain centered log10 LAT energy flux, LAT PL_Index and log10 variability index. M0 is an intercept, low-energy controls and a six-knot cubic spline in s. The spline is flexible in one dimension. It does not remove every possible spectral curvature or interaction among controls. M1 adds G. B and Q additionally allow linear and quadratic slope drift. M2 adds BLL and FSRQ intercepts and interactions to M1, using catalog class codes. M3 predicts

`E[y | Z,G] = M0(Z,s) + G b + p(s) G d`, with `p(s) = expit((s - s_c)/w)`.

Here y is log10 observed flux or, for 2RXS and the three XRT sub-bands, log10 count rate. The index slope is β(s) = b_L + (b_H - b_L)p(s). L and H refer to low and high s. Its zero is **s0 = s_c + w ln(-b_L/b_H)** when the limits have opposite signs. The reported s_c is the common half-change location for three coefficients. It generally differs from the zero of the index slope. Neither quantity measures equality of radiative components.

Positive Δ below favors M3. I use Δ3j = BIC(j) minus BIC(3) = n ln(RSS_j/RSS_3) minus (k3 - kj) ln n, with nominal differences 8, 5, 2, -1, -3 in table order. I independently recovered all five contrasts at the released centers and widths to the displayed precision.

| Sample | n | b_L to b_H | s_c / w | s0 | Δ30 | Δ31 | Δ3B | Δ3Q | Δ32 |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|
| eRASS1 West | 1,377 | +0.518 to -1.437 | .347 / .182 | .161 | 325.0 | 217.7 | 75.5 | 93.9 | 71.2 |
| 2SXPS East | 805 | +0.856 to -1.712 | .506 / .181 | .380 | 216.4 | 172.2 | 43.2 | 50.1 | 65.4 |
| 2SXPS all | 1,577 | +0.849 to -1.662 | .448 / .202 | .312 | 391.5 | 309.3 | 77.6 | 93.7 | 99.4 |
| 5XMM DR15 | 262 | +1.141 to -1.666 | .846 / .195 | .772 | 69.2 | 52.2 | 19.4 | 28.4 | 12.8 |
| CSC 2.2 | 231 | +0.651 to -1.693 | 1.206 / .381 | .842 | 28.8 | 25.7 | 3.5 | 11.6 | 34.2 |
| 2RXS | 1,200 | +0.346 to -0.985 | .654 / .301 | .339 | 168.3 | 104.2 | 15.4 | 30.9 | 17.2 |
| BAT 157m | 111 | +0.960 to +0.348 | -.265 / .193 | none | -5.9 | -14.6 | -4.6 | 6.7 | -6.3 |

Independent rank-aware reoptimization gave Δ31 = 217.693, 172.202, 309.258, 52.259, 25.705, 104.186 and -14.600 in that order. All slope signs survive. Refitting after suppressing **only** the index interaction while retaining moving flux and variability slopes costs 231.8, 180.5 and 313.6 BIC units in the first three samples. The corresponding costs for suppressing only the flux interaction are 10.5, -3.1 and -1.5. The strongest common result concerns photon index. The report also understates the spread in slope change by quoting a lower magnitude near 2.0. ROSAT gives 1.33.

Seven-bin partial slopes independently recovered from the data are (+.37, +.38, +.55, +.01, -.98, -1.38, -1.15) in West and (+.84, +.42, +.56, +.59, -1.41, -1.52, -1.38) in East. Ten and sixteen spline knots still give Δ31 = 211.5 and 212.0 West, 175.6 and 170.2 East. Restricting to catalog power laws gives 91.3 and 72.7. Within BLL alone the values are -2.4 (577) and +22.3 (425). Within FSRQ they are -12.6 (344) and -14.2 (252), both slopes positive, with only 10 and 5 objects above s = 0.5. This is a population contrast with limited common support. A within-source transition would require repeated measurements of the same jets.

### Why the numerical defect matters

At lines 387-471 the unpivoted reduced QR of X1 keeps all 20 columns of Q. Two colors and the radio/IR index are algebraically redundant with the magnitudes, log radio flux and intercept. The linear part of the spline spans the PCA combination. Rank is 16. The four completion vectors project away extra response components and the nonlinear search optimizes a different objective from the final least-squares fit.

On the exact supplied arrays I measured internal versus actual M1 RSS of 298.88115 versus 299.17792 West, 8.45138 versus 9.05679 BAT and 274.46765 versus 276.06793 for eRASS1 p4. The main tables recompute M1 by least squares. The ladder, nulls and injections use the internal `rss1` at lines 1402, 1593-1628 and 1745. With the identical p4 M3 fit the correct comparison is +71.29 instead of +65.03. Use a single rank-revealing projector and assert equality to direct least squares on every draw.

West, East, XMM and BAT hit the imposed minimum width of 0.04 times the 5th-to-95th percentile span. Reducing the floor to 0.005 of the span moved East from w = .1815 to .0710, Δ31 = 175.94. Sharpness is weakly determined. Under d = 0 the location and width are unidentified. BIC is a descriptive score here. The HC1 calculation conditions on a selected shape and counts redundant columns. Paired loss z values reuse overlapping training sets. Neither gives a calibrated discovery significance after search.

### Prediction on common targets

I reproduced the tree with the same folds, depth 4, 150 iterations, learning rate .05 and leaf minimum 20, and independently fitted the quadratic comparator omitted from the OOF table. Every residual R² below uses the same held-out spline errors for its sample, R²_j = 1 - MSE_j/MSE_0. The RMS columns are dex. M3 uses the sealed fold predictions for this comparison.

| Sample | M0 RMS | M1 R² | B R² | Q R² | M2 R² | M3 R² | M4 R² | M3 RMS | M4 RMS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| West | .493 | .077 | .166 | .158 | .190 | .221 | .323 | .4347 | .4053 |
| East | .526 | .055 | .220 | .218 | .192 | .254 | .288 | .4541 | .4438 |
| XRT all | .517 | .058 | .200 | .199 | .189 | .249 | .321 | .4480 | .4258 |
| XMM | .601 | .090 | .204 | .233 | .298 | .286 | .139 | .5075 | .5572 |
| CSC | .529 | .060 | .096 | .114 | .117 | .127 | .251 | .4938 | .4574 |
| ROSAT | .414 | .063 | .147 | .145 | .155 | .161 | .191 | .3792 | .3723 |
| BAT | .419 | -.030 | -.056 | -.183 | .007 | -.118 | .195 | .4434 | .3764 |

The released M4 compares to a low-energy tree at lines 546-612. Its incremental R² answers a useful within-tree question but cannot rank predictions against M3. M4 wins on RMS in four of five soft instruments and in BAT. M2 edges M3 on XMM. CSC's +3.49 against B, with OOF loss z = 0.74 against B and 1.07 against M1, is modest. East z against B is 1.30. An independent simplified sigmoid varying only the index coefficient gave RMS .4367, .4508 and .4493 in the three primary samples. There is no unique winning functional form.

**Instrument quality stress.** All 242 CSC fluxes are the blackbody-based aperture conversion. Replacing it by the power-law aperture conversion on the 231 analysis rows shifts Δ31 from +25.70 to +29.52. There are 56 pileup, 94 extent and 16 confusion flags with overlaps. Removing pileup leaves 175 and Δ31 = +4.04 / +5.91, Δ3B = -4.92 / -5.66, respectively. Requiring all three flags clear leaves 112 and Δ31 = -2.49 / -1.37. XMM SUM_FLAG at most 1 retains 258 and +49.31. Restricting to zero retains 109 and -4.90. These diagnostics change sample size and support too. They prevent calling the smaller replications uniformly decisive.

## 5. Transfer and the held-out target test

At `reproduce_all.py:1336-1354` the corruption check sets East targets to 10^6, retrains West, compares **coefficients only** and restores East. The subsequent predictions apply `p_j += mean(y_test - p_j)` separately to each model. The comment calls this a single intercept. I measured three unequal intercepts. The West-only PCA check repeats the target adjustment at lines 1778-1779.

I held membership fixed, added 10^6 to each valid test y, and compared the arrays both before and after the adjustment. Maximum coefficient and unadjusted prediction differences were both 0.0. All adjusted predictions shifted by 10^6 within floating-point precision, in both directions and with West-only PCA. The adjusted statistic measures how well the prediction transfers **up to a fitted offset**. Centered errors and rank correlation can remain invariant to the corruption even while the final flux predictions change.

| Train to test | Offsets for M0 / M1 / M3, dex | Recentered R² M1 / M3 | Recentered z31 | Untouched R² M1 / M3 | Untouched z31 |
|---|---|---|---:|---|---:|
| West to East | +.50318 / +.46596 / +.46949 | .05193 / .21290 | 5.346 | .09444 / .17370 | 4.017 |
| East to West | -.49220 / -.45659 / -.45770 | .07893 / .18431 | 3.768 | .10764 / .16104 | **2.782** |
| West PCA to East | +.50330 / +.46607 / +.46985 | .05152 / .21318 | 5.283 | .09419 / .17346 | 4.004 |

I supplied the M1 check in the last row. The rank-aware reverse refit gives z31 = 2.765 unadjusted. G4 requires at least 3.0 in that direction. This is a material gate failure. Raw R² can itself reward a smaller band offset. Train an instrument conversion on disjoint calibration data or freeze a response-based prediction before opening test targets. Show centered skill separately. Test the final prediction function with test outcomes missing and perturbed. The NVSS/SUMSS holdout is a coverage and radio-availability split within West. It does not impose a north/south sky cut.

## 6. Photon energy, selection and the BAT counterexample

**The soft-to-hard endpoint tendency is real in the selected samples.** Replaying the exact resamples and inspecting the arrays gives zero non-positive shifts in each of two sets of 200. I independently resampled paired source rows, relearned sample centers and spline knots, and used the rank-aware optimizer. The intervals below are empirical 2.5% and 97.5% quantiles, conditional on the fitted low-energy axis. They are exploratory intervals for a bounded, sometimes multimodal fit.

| Contrast | Paired n | Released Δs_c ± bootstrap SD | R1 Δs_c | R1 interval | R1 ≤ 0 | Bright half n, released / R1 |
|---|---:|---|---:|---|---:|---|
| XRT HB minus SB | 1,554 | .2467 ± .0740 | .2496 | [.089, .350] | 0/200 | 776, .346 / .353 |
| eRASS1 p4 minus p1 | 992 | .3462 ± .1483 | .3664 | [.121, .675] | 0/200 | 496, .436 / .447 |
| XRT East HB minus SB | 790 | .1219 ± .0780 | .1192 | [.039, .382] | 0/200 | 395, R1 .029 |

For the first two pairs the independently fitted **actual zero** shifts are +.234 and +.409. The nominal 0/400 is the sum of two bootstrap counts across distinct contrasts. It supplies neither 400 independent experiments nor a tail probability for a physical null. The omitted shorter eRASS1 p3 minus p1 comparison is +.079 with 13/200 non-positive. The drawn eRASS1 ladder is .2987, .2972, .3889, .6338 on 1,243, 1,359, 1,354, 1,076 objects. The first step decreases. XRT gives .3492, .4136, .6026 on 1,570, 1,580, 1,565. On a common set across every plotted band I obtain (.287, .291, .391, .648) for 977 eRASS1 sources and (.337, .410, .586) for 1,554 XRT sources. A strictly monotonic law with calibrated energy scale has yet to be demonstrated.

P1 and P4 contain 141 and 313 zero fluxes in the parent. Logging positives conditions on both measured bands. Broadband brightness also depends on those bands. I used additional public quality fields and 200 paired resamples per check, RNG seed 1281 in the order below.

| Additional requirement | n | R1 Δs_c | Bootstrap interval | ≤ 0 |
|---|---:|---:|---|---:|
| XRT SB and HB detection flags both 0 | 1,159 | .144 | [.033, .357] | 0/200 |
| Same, East only | 595 | .072 | [-.117, .396] | 26/200 |
| eRASS1 P1 and P4 detection likelihoods both at least 6 | 483 | .228 | [-.027, 1.863] | 12/200 |

The corresponding intervals for the change in the actual slope zero, Δs0, were [.084, .355], [.036, .368] and [.030, .731]. The slope zero is worth following up. Requiring both XRT mean rates significant at 3 sigma yields .238 on 1,330. Intersecting the eRASS1 likelihood cut with the bright sample gives +.327 on 396 but hard-band Δ31 = -1.07. Quality cuts also change the population. These sensitivity checks leave censoring unresolved. The [2SXPS definitions](https://heasarc.gsfc.nasa.gov/W3Browse/swift/swift2sxps.html) describe mean rates across available observations. The master has no visit windows to verify strict simultaneity. Paired bands from an instrument are much more defensible than a simultaneous radio-to-GeV spectral energy distribution. Different broad response functions at the same nominal midpoint need not probe identical spectra.

### BAT measures an absence of fitted improvement

The BAT fit and its sign pattern reproduce. There are 111 usable objects, 28 labeled HSP, 31 above s = .5, with 27 in both and just 18 above 1.5. The restricted slope on the 31 is -.136 ± .309 with the released reduced controls. The data allow a range of high-state slopes. A 14 to 195 keV integral samples a broad range around the nominal 52 keV midpoint.

I reproduced the injection design in lines 1723-1758 with M0 fitted values, +.30 times centered log LAT flux, a baseline index slope +.80, a sigmoid change at .50 of width .20, and independent Gaussian scatter .31663 dex. The two released recovery statistics answer different questions. For reproducibility, my R1 simulation stream used NumPy default_rng(42) in the released order through the seven 60-draw ladders, four 200-draw pairs, West nulls and two 100-draw injections. I then ran 250 each for constant slope, both shifted injections and both original injections, followed by the smooth control in section 7.

| Injected change | Released negative high slope | Released Δ31 > 10 | R1 negative slope | R1 Δ31 > 10 |
|---|---:|---:|---:|---:|
| -2.0 | 98/100 | **25/100** | 99/100 | 38/100 |
| -2.5 | 100/100 | **70/100** | 100/100 | 83/100 |

The corrected projector and search change recovery. With another 250 trials per case, requiring both a reversal and Δ31 > 10 gave 40.0% and 82.4% at .50. Moving the transition to **1.50**, a stress test directly motivated by the proposed energy drift, gave **0.4% and 3.2%**. With a constant +.80 slope and no change, 18.4% still fitted a negative high slope. Thus the 98% to 100% figures concern sign recovery under a particular large, unshifted injection. They cannot establish high power against plausible shifted alternatives.

I also matched the same 110 objects in BAT and XRT. Free refits gave Δ31 = -14.38 in BAT and -0.54 in XRT, even though XRT slopes were +1.09 and -2.63. For a direct paired test I regressed log BAT minus log XRT on the common design with the injected .50/.20 shape fixed. The difference in index slope changes was +1.436 ± .890 (HC3), approximate 95% interval [-.31, +3.18], maximum leverage .912. This is suggestive and imprecise. A significance split between two fits cannot substitute for that contrast.

Among the 28 HSPs, 26 have BAT photon index above 2, median 2.38, versus 1.70 in 72 LSPs. Declining νFν at BAT energies is compatible with a steep synchrotron tail, with curvature or with other mixtures. The BAT literature above explicitly allows synchrotron emission there. Keep the negative model-selection result. Withdraw the claim of a proven physical switch-off.

## 7. Luminosity, redshift, detection and impostors

### Conditional K corrections

For a single unabsorbed power law N(E) proportional to E^-Γ and the same numerical energy endpoints in the two frames, integrating E N(E) gives L = 4π D_L² F (1+z)^(Γ-2), with the logarithmic integral at Γ = 2. The exponent in revision 2 is correct. I independently integrated distances with flat ΛCDM, H0 = 70 and Ωm = .3 via Astropy. Log luminosities agree within 2.8 × 10^-13 dex. The main fit assumes Γ_X = 2 and drops the LAT K term to remove mechanical Γ_GeV times log(1+z) coupling. The flat-core radio term subtracts log(1+z). These are explicit proxies. The master contains 2,229 power laws, 1,366 log parabolas and 7 cutoff spectra. A PL_Index for a curved LAT source, observed absorbed X-ray flux and assumed neutral indices do not yield exact individual rest-band luminosities.

| Sample | n | Primary Δ31 / R1 | Δ3B | M3 residual R² | M3 / M4 RMS | BlazEr1-style plus LAT K, Δ31 |
|---|---:|---|---:|---:|---|---:|
| eRASS1 West | 967 | 159.0 / 159.03 | 43.5 | .3050 | .440254 / .422149 | 163.3 |
| XRT East | 680 | 162.1 / 162.10 | 23.5 | .2943 | .443481 / .470073 | 163.9 |
| XRT all | 1,292 | 297.5 / 297.51 | 54.3 | .2916 | .436190 / .436234 | no sealed run |

I obtain +163.26 and +163.87 for the two variant fits. BlazEr1 gives class medians near 1.75, 2.32 and 2.28 for LSP, ISP and HSP. The assumed Γ_X(s) = 1.75 + .55 expit((s - .35)/.25) is imposed on the same state. Those medians do not calibrate its location or width. The variant also restores the LAT index in a predictor. It is a useful stress test with mathematical coupling.

There are 2,359 usable redshifts, 574 positive Milliquas entries without positive 4LAC z, and 106 pairs of positive estimates disagreeing by more than .1. Redshift type, reliability and incompleteness matter. Using 4LAC redshifts alone gave Δ31 = 145.57 for West (733) and 145.42 for East (568).

All six redshift slices have opposite fitted signs. Lines 1704-1721 fit **flux** within broad redshift intervals, using all-sky XRT. For .002 < z < .3, .3 ≤ z < .8 and .8 ≤ z < 6 the West counts are 250/381/336 with Δ31 = 25.9/26.5/8.7. All-sky XRT has 352/477/463 with 38.9/48.2/74.4. The highest-z West fit has high-side slope only -.113 and just 28 sources above s = .5. Reoptimization gives Δ31 = 15.49 and s_c = .845 versus sealed -.160. This is a material instability. These are neither six independent replications nor a complete removal of distance or evolution.

### Detection probabilities

I independently reproduced the fivefold logistic calculation, including C = 10, the training search over centers and width .35. The displayed full-sample limiting slopes separately fix s_c = .5. The z column compares paired log losses. It gives no AUC uncertainty.

| Sample | Events / eligible | M0 / M1 / M3 AUC | Logit β low to high | Bits per object over M1 | z |
|---|---|---|---|---:|---:|
| eRASS1 West | 1,377 / 1,619 | .75595 / .76860 / .79468 | +1.433 to -4.592 | .01862 | 3.19 |
| 2RXS all | 1,200 / 3,371 | .80459 / .80825 / .83334 | +1.548 to -4.892 | .03782 | 6.24 |
| XRT East | 806 / 1,752 | .76405 / .82220 / .82592 | -.649 to -3.569 | .00512 | 1.16 |

The ROSAT and eRASS1 reversals are credible catalog-inclusion effects. East shows no such reversal. A populated zero XRT flux counts as an event here and drops out of log flux fitting. The 3,371 are complete-state associations. There are no per-source flux limits, exposure maps, survey masks or pointed-target selection functions in this likelihood. An unmatched source can be unobserved, undetected, confused or missed by the cone. This binary prediction leaves the censored distribution of latent flux unestimated.

### Adversarial nulls

I reran the random schedule starting at seed 42 and independently profiled the simulated West fits. The release uses a faster search for the simulated worlds and its internal QR reference. Each family below has zero trials with Δ31 > 10 by either implementation.

| West null | Draws | Maximum sealed Δ31 | Maximum R1 Δ31 |
|---|---:|---:|---:|
| Joint permutation of G inside s deciles | 200 | -4.59 | -3.32 |
| M0 scatter, soft flux limit, shuffled G | 100 | -18.59 | -17.95 |
| M0, dust attenuation, shuffled G | 100 | -22.44 | -17.74 |
| M1 plus Gaussian scatter and t4 flares | 100 | -14.74 | -6.53 |

Thus **0/500** is reproducible for this statistic. A global false-alarm probability remains unknown. The worlds do not replay all eight gates, sample discovery, class mixing, catalog association or adaptive cut selection. Permuting G inside deciles breaks its relation to other covariates. Dust alone cannot simulate the energy response or the LAT selection surface.

As a competing smooth world I generated 100 West responses from the fitted bilinear model with independent Gaussian errors at its residual RMS. All 100 yielded a sigmoid sign flip and Δ31 > 10. **Zero** beat the generating bilinear rival by the G1 threshold of 25. This illustrates both the weakness of the null statistic alone and the value of the actual West interaction comparison. Retain the latter.

## 8. Physical interpretation and downstream claims

A higher synchrotron peak can move a declining synchrotron tail through a given X-ray band. A lower peak can leave that band dominated by a rising inverse-Compton component. A higher-energy crossing at larger s is plausible. However, the physical flux is a sum, F_X = F_syn + F_IC + other components. Its logarithmic derivative weights component derivatives by their actual flux fractions. M3 interpolates slopes of a conditional mean in log space and estimates no such fractions. It measures neither Lorentz factors nor seed fields, Doppler factors, Compton dominance or intrinsic spectral breaks. Varying electron distributions, redshift, absorption, host dilution and correlated LAT flux/index errors can produce population gradients. The code has no response-folded two-component comparison.

In particular, global West β = -.345 is an index coefficient. The fitted West flux coefficient remains positive from +.288 to +.698. A marginal X-ray versus gamma-ray flux regression depends on covariance with the state, index, variability and sample selection. Opposite index coefficients alone do not prove cancellation of that marginal correlation. Reproduce the BlazEr1 selection, response variable and upper limits and decompose its covariance before claiming an explanation.

- **BCUs.** Of 1,309 surviving BCUs, 1,167 have s. The .30 and .70 thresholds of the West sigmoid reproduce 706 low, 73 intermediate and 388 high scores. The West fit itself used 434 BCUs. The XRT-only BCU Δ31 is -.76. These are empirical ranks without independently labeled mechanisms, probability calibration or a validated classification error.
- **Variability.** For 742 common objects the cross-survey regression of log XRT on a constant, log eRASS1 and s leaves RMS .334724 dex. Dividing by √2 gives .236686 dex, with the reported robust scale .21407. The 28.80% calculation follows from (.242730 - .188965)/(.242730 - .056020). Equal independent epoch noise, comparable bands and negligible calibration and measurement errors are not established. The number cannot isolate intrinsic steady-state variance.
- **Outliers.** I recover three same-sign dual excursions at 3 MAD-scaled units and six at 2.5. The residual correlation is .6881. The sum divided by √2 lacks unit variance even for standardized Gaussian marginals with this correlation. These are ranking scores. J0622.4-6433 has z = .12889, FSRQ/LSP labels, strong X-rays, BAT and XMM counterparts and WISE ext_flg = 4. Lines 1837-1846 infer a corona/hybrid tag from BAT availability and positive score after preceding flag checks. No spectral decomposition validates that tag. J0617.7-1715 has hh00 and ext_flg = 5. J1111.5+3455 has W3 S/N = 1.6 and LAT flags = 16. The flags warrant image and spectral review. They do not prove a halo origin or an extreme jet state.

## 9. Native-resolution figure audit

I inspected all four native PNGs, regenerated them at 300 dpi while recording the drawn data and bounding boxes, and checked byte equality again, 4/4. I compared the actual panels to the tables, including labels, bin counts, confidence bars, fitted curves and annotations. **Numerical reproduction passes for the principal plotted statistics. Zero clipping and overlap fails.** Some labels change the meaning of the underlying statistic.

**[Figure 1](bundle_p2/figures/fig1_sign_reversal_phase_transition.png), 3660 × 2640.** The two seven-bin sets, N, medians, α, β and HC1 errors agree within 0.0000005 of the stored data. The diagnostic top axis uses the stated 4LAC mapping. A gives +.52 to -1.44 and +.86 to -1.71, Δ31 +217.7/+172.2, global -.35. B gives +.29 to +.70 and +.28 to +.50. C's six Δ31 values agree with section 4. Three West curve vertices fall under the legend. D gives s below -.10 and above .80 after rounding, n = 656/502, direct residual slopes +.37/-1.29. These are univariate residual trends. Three index values 3.1284, 3.1042, 3.2696 exceed the 3.10 limit, and two residuals -1.687, -1.790 fall below -1.65. Four other point centers fall under the legend. Expand the limits and move both legends outside the data.

**[Figure 2](bundle_p2/figures/fig2_energy_crossover_ladder.png), 4080 × 1410.** The plotted centers follow section 6, with 60-draw SDs (.105, .083, .098, .156) and (.089, .083, .112). A/B show +.247 ± .074 and +.346 ± .148, n = 1,554 and 992, ratios 3.3 and 2.3. Histogram minima are .08036 and .02644. Both zero counts verify. The labels overstate monotonicity and simultaneity. P1 uses .35 keV on a geometric-midpoint axis. For [0.2 to 0.5 keV](https://heasarc.gsfc.nasa.gov/W3Browse/erosita/erass1main.html) the geometric midpoint is .3162. The title asserts a 52 keV switch-off without a BAT point or a BAT test in this figure. The two sets of six binned logistic coefficients in C and their plotted errors reproduce to within 10^-10 of the drawing arrays. Its annotations .808 to .833 and .769 to .795, +6.2 and +3.2, match the calculation. Label z as a log-loss comparison and disclose the +.06 plotting displacement of the eRASS1 bins. No additional visible clipping found here.

**[Figure 3](bundle_p2/figures/fig3_zeroshot_transfers_and_models.png), 3960 × 1620.** Panel A's 30 bar heights match their source fields, including M1 +3, B +6, M2 +11 and M3 +8 nominal parameters over M0. The M4 legend discloses a different baseline while the vertical axis claims one spline baseline. Redraw with common loss. In panel B the eight test sizes and rounded ρ, in the specified plotting order, are 141/.55, 429/.52, 805/.43, 1,377/.40, 434/.37, 639/.34, 221/.40 and 561/.30. Bars reproduce the recentered scores. The 0.61x footnote is a literal constant. I can reconstruct .61196 from 852 positive post-veto XRT/ROSAT pairs, versus .61546 on 823 state-complete pairs and .57945 on 396 complete West pairs. Name the sample and compute the number in the pipeline. No visible edge clipping found.

**[Figure 4](bundle_p2/figures/fig4_adversarial_mocks_and_outliers.png), 3780 × 2640.** Panel A's 200 + 100 + 100 + 100 draws, +217.7, -4.6 maximum and zero count match the sealed calculation. Write the plotted difference as BIC(M1) minus BIC(M3) in A and B. The reversed subtraction in the labels misleads. B contains **13/13** keyed bars and the correct Δβ and n labels. I independently rebuilt every mask. The last bar is slightly negative and easily missed. The right edge of the title reaches the last pixel column in the final word "Cuts" with visible ink at rows 96-102 and 108-117. Shorten it or add padding.

| Panel 4B, top to bottom | n | Displayed Δβ | Sealed Δ31 | R1 refit Δ31 |
|---|---:|---:|---:|---:|
| Point X-ray | 1,362 | -2.00 | 229.01 | 229.01 |
| Clean WISE | 1,147 | -2.05 | 192.01 | 192.01 |
| Clean LAT | 1,143 | -2.13 | 183.85 | 183.85 |
| Latitude at least 20 degrees | 1,144 | -1.94 | 180.89 | 180.89 |
| Radio/W1 only as state, West | 1,377 | -1.88 | 166.08 | 166.12 |
| LoTSS covariates, XRT | 804 | -2.49 | 160.65 | 160.65 |
| BLL and FSRQ | 921 | -2.19 | 148.09 | 148.09 |
| Latitude at least 30 degrees | 882 | -2.01 | 146.64 | 146.73 |
| Joint clean | 803 | -2.18 | 129.11 | 129.11 |
| 4LAC peak covariates | 1,068 | -1.69 | 124.25 | 124.26 |
| Radio/W1 only as state, East | 805 | -2.32 | 114.69 | 114.69 |
| BCU West | 434 | -1.40 | 20.00 | 20.00 |
| BCU XRT all | 221 | -1.69 | -.76 | -.76 |

The single-variable cuts change the state and retain the other low-energy controls. C's RMS .493, .473, .435, .237, 28.8% and 742 agree arithmetically. D shows 739 ordinary and 3 flagged rows, scores +6.4, -5.7 and +5.7 for the sources in section 8. The J0617 and J1111 annotation boxes cover 3 and 7 other point centers respectively. Move the labels into a keyed margin and replace the mechanism assertions with observed properties.

## 10. Scale v1.0 ruling and requirements for a new seal

| Gate | Referee finding |
|---|---|
| G1 West | Pass for the conditional empirical signal and main rivals. |
| G2 East | Pass for a disjoint replication of the association. |
| G3 other instruments and BAT | Arithmetic passes. CSC sensitivity and BAT power preclude the stated physical conclusion. |
| G4 transfer | **Fail** for zero-shot prediction. The unadjusted reverse test also misses its numerical threshold. |
| G5 energy | Pass for the two specified paired contrasts in the released selection. Monotonicity and censoring immunity remain open. |
| G6 luminosities and detections | Pass under the stated proxy and binary outcomes. Exact individual rest spectra and censoring correction remain open. |
| G7 mocks | Pass for the four specified West simulations only. Correct the internal RSS and rerun. |
| G8 robustness | Pass for the selected cuts. The gate uses four of the thirteen. |

**A · E2 · [PHYS] applies to the measured conditional reversal and its qualified endpoint trend.** The primary scientific question is a spectral interaction across active galaxies. PHYS fits the measured precursor. The evidence includes a separate sky and instrument, strong smooth rivals, explicit null controls, adversarial refits and sealed reproduction. These meet E2 for the restricted claim. One collaboration reanalyzing multiple public instruments remains internal evidence. The specific mechanism, BAT extinction and calibrated source classification are at most E1. No independent external validation of these claims is established.

Rule 2.2 assigns the lower class at a boundary and requires stating what would justify the higher one. The work quantifies a useful relation within a known sequence. Its current tests have not established a change to a shared reference, a demonstrated new predictive capability or a benchmark that supersedes existing practice. The weakest indispensable steps for that stronger claim are the invalid transfer test and missing physical discrimination. Even the bundled classifier falls to A if only G4 is set false. The grade follows the scale independently of that branch. The closest scale anchor is the quantified optical/IR reversal in [#93](https://github.com/macrogrants/skydex/pull/93). Both justify physical follow-up of a measured inversion while leaving its cause open. The S anchor [#800](https://github.com/macrogrants/skydex/pull/800) changes what can be asserted about the spectra of four lensed images. Here the immediate decision for other investigators is to include a state-dependent LAT-index term when predicting soft X-ray flux in comparable samples. Replacing a reference SED or assigning a mechanism to a particular jet would go beyond the evidence. The sealed verdict's period separators should also be reconciled with the scale's middle-dot notation.

**What would open S.** Freeze an implementable predictor with training transformations, coefficients, band conversions, selection mask and predictive uncertainties. On a previously untouched instrument, epoch or sky population, show a material reproducible improvement over strong common-loss alternatives or a successful quantitative prediction of the energy-dependent zero that changes an existing reference. If claiming radiation physics, directly distinguish competing component mixtures using measured X-ray slopes, curvature and contemporaneous broad-band spectra with response and selection modeled.

**Falsification test for the release team.** On a frozen disjoint sample with matched exposure and independently checked associations, estimate partial slopes below s = -0.1 and above .8 before choosing a transition family. Persistent same-sign slopes with intervals excluding the measured reversal would defeat the generalization. A response-matched sample with a flat or negative energy displacement would specifically challenge the energy claim. The [current code](bundle_p2/reproduce_all.py) and [sealed metrics](bundle_p2/outputs/verified_metrics.json) identify the original comparison. This audit was independent in calculation but the requested S grade was visible in the brief.

**Before any renewed P2 claim**, correct the rank projection everywhere, separate unadjusted transfer from calibration, rerun paired losses, nulls and power with identical search rules, and preserve fold-level predictions. Release match recipes, field names, flags, redshift provenance and limits. Show the common-source, quality and shifted-BAT controls. Reconcile Gate V0 receipts, masks, graphics and memory scope. Treat BCU scores and residual tags as follow-up priorities. Regenerate a new bundle with a new external digest and repeat cold and corruption tests. The present empirical result merits repair, while revision 2 cannot be certified as submitted.

VERDICT: ASTRA_NEEDS_FIX
