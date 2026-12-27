A · E2 · [PHYS]

# ASTRA_R6 FINAL | Independent referee audit of bundle_p2_v6

**Decision for revision 7.** Withhold release certification. V6 closes **all 18 named R5-1 cases**, and I confirmed execution of all 23 bundled semantic probes. The broader rejection requirement fails. On 120 additional edits, the direct validator raised 94 `ValueError` exceptions, returned normally 25 times and raised one `TypeError`. One accepted edit moves XRT quality flags between actual counterparts and changes the analysis sample. The external pin rejected every altered bundle tested against it. I found no such mismatch in the sealed inputs.

**What earns the grade.** Among different 4FGL-DR4 sources on the frozen masks, conditional on the specified radio, infrared, sky and LAT controls, the fitted partial slope of log10 X-ray flux against LAT photon index is positive at low `s_pc1` and negative at high `s_pc1` in West eRASS1 and disjoint East 2SXPS. The fitted sigmoid centers move upward from soft to hard on paired samples in both instruments. I recovered these measurements independently. The E2 statement ends there. Whether state controls the derivative at fixed photon index and whether the radiative component changes both remain E1.

| Question | R6 determination |
|---|---|
| Six externally pinned releases and V5 inheritance | Pass. 131 payloads plus six manifests, 16/16 required V5 files byte-identical |
| V6 hygiene and dual outer jobs | Pass. 6/6 strict JSON, zero prohibited dashes, maximum outer peak 334.546875 MiB, 26/26 files identical |
| Named R5-1 defects and T4c | Pass. 18/18 independent rejections, 23/23 actual probe exceptions |
| Adjacent tamper resistance | **Fail, R6-1.** Missing counterpart checks and inconsistent type and finiteness checks |
| Minor R5 qualifications and Scale v1.0 machine gates | Pass. Both notes present, eight strict booleans true, `published_or_pushed=false` |

I read the [R5 audit](ASTRA_R5_HUNT_MULTIWAVE_AUDIT.md#L143), [README](bundle_p2_v6/README.md), [science report](bundle_p2_v6/REPORT.md), [red-team assessment](bundle_p2_v6/RED_TEAM_AUDIT.md), [Gate V0](bundle_p2_v6/GATE_V0_REPORT.md), [verdict](bundle_p2_v6/VERDICT.json), [pipeline](bundle_p2_v6/reproduce_all.py), [verifier](bundle_p2_v6/verify_offline.py) and [Scale v1.0](../../../DISCOVERY_CLASSIFICATION_SCALE.md). The proposed grade was visible. I used separate archive reductions, fits, adversarial inputs and Win32 accounting. All execution and mutation took place in disposable trees under `D:/tmp_astra_hunt_multiwave_r6/`. I used the six releases only as read-only sources. The only delivered file is this report. Times below are UTC on 2026-12-27.

## 1. Custody and scope of byte equality

I checked each raw manifest against its external pin and independently tested its entries. I checked regular files, path safety, duplicate and case-colliding names, reparse points, inventory in both directions and each payload digest. All six directory sets consist of `data`, `figures` and `outputs`. No cache directories or undeclared files were present.

| Release | Payloads verified | Bytes including manifest | Observed manifest SHA-256, equal to external pin |
|---|---:|---:|---|
| V1 `bundle_p2` | 18/18 | 4,558,895 | `7802d4f173cc1951668a9bb2d8a6032f0d4c4d96e1cc637004d84229e0a88fd8` |
| V2 | 20/20 | 4,610,003 | `a0dfa8aa1d213967b990f704b58cb0a17a5060fa4dde8766d27fcec26e43e3da` |
| V3 | 21/21 | 5,488,017 | `87a392e58dc2c804c4b15f18d9ecb305140591397ae8eca0861b028fef609ed7` |
| V4 | 22/22 | 5,589,881 | `93b632b8a20486cb4b2800c93888c00b5b1654833758344c632274b396f7ed09` |
| V5 | 25/25 | 6,255,936 | `6d4f77560fa1cd07c127ee5bdf964808ce7b47c0b33b742e47e35f788b619d5e` |
| V6 | 25/25 | 6,276,856 | `bb61fde08967823254e885fa38c03d36023ef4a6ff3853ff2cad50f4993b4403` |

The opening and closing snapshots agreed on path, size, last-write time and SHA-256 for all 137 sealed files plus R5 and the scale. V6 has 25 payloads and one manifest. Direct byte comparisons against V5, including gzip headers and PNG metadata, gave these results.

* **8/8 inputs.** The raw master, X-ray flags, AllWISE quality supplement, candidate archive, tid map, acquisition provenance, purity receipts and Gate V0 receipts are identical.
* **4/4 plates.** Figures 1 through 4 verified and decoded at 3780 x 2760, 4140 x 1440, 4200 x 1740 and 3960 x 2760. The embedded V5 title is deliberate [at line 45](bundle_p2_v6/reproduce_all.py#L45).
* **4/4 numerical exports.** `observatory_model_comparison.csv`, `dual_obs_decoupled_outliers.csv`, `bcu_xray_mechanism_predictions.csv` and `oof_predictions_all_models.csv.gz` are identical.
* **Ten changed files.** Four Markdown files, two Python scripts, the manifest, two copies of `VERDICT.json` and `outputs/verified_metrics.json`. The verdict copies match each other and differ from V5 only by integer revision 6 to 7. In metrics the only byte change is `bundle_p2_v5.0` to `bundle_p2_v6.0`. I compared the predecessor explicitly. The standalone verifier checks V6 without opening a V5 sibling.

All eight input hashes inside the sealed metrics also agree. I compared the 31 top-level pipeline function syntax trees. Outside `validate_frozen_inputs`, the other 30 agree after normalizing only the classifier revision, pipeline version, CLI version strings and temporary prefix. In particular the fit, masks and decision thresholds were preserved.

Strict UTF-8 decoding of 17 plain files and five inflated CSV streams covered 7,445,262 bytes. Both U+2013 and U+2014 counts were zero, including decoded JSON strings. The three data JSONs, two verdicts and metrics all parse under [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html#section-3). I also rejected repeated keys, nonfinite constants or overflow and unpaired surrogates in the audit parser. JSON syntax and field-level types are separate tests.

## 2. Two sequential, suspended-start outer Win32 jobs

I resolved `python` to the workspace virtual environment on Windows build 19045. The run used CPython 3.12.0, pywin32 312, NumPy 2.3.5, SciPy 1.18.0, pandas 3.1.2, scikit-learn 1.9.1 and Matplotlib 3.10.8. In each working copy I ran the equivalent of

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin bb61fde08967823254e885fa38c03d36023ef4a6ff3853ff2cad50f4993b4403
```

Each job started from a separate byte-checked tree with fresh temp, plotting and cache paths. MKL and OpenMP also had one thread, user site and bytecode were disabled, hash seed was zero, and proxy variables pointed at `127.0.0.1:9` with no bypass. Cold means fresh work trees and full output wipes. I did not flush the Windows disk cache or claim firewall isolation.

An external controller created an empty job and started the interpreter with `CREATE_SUSPENDED`, `CREATE_NO_WINDOW` and `CREATE_UNICODE_ENVIRONMENT`, with stdout and stderr routed to distinct files. I assigned the suspended process, confirmed membership and one active process out of one, then required `ResumeThread` to return 1. After waiting for the root and reading its exit code, I polled [basic accounting](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_accounting_information) until `ActiveProcesses == 0`. Only then did I read [PeakJobMemoryUsed](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information) from the still-open job. The controller stayed outside. The comparison uses the OS high-water mark for the entire job against the 400.0 MiB ceiling (419,430,400 bytes). A separate smoke test exercised a child outliving its launcher.

| Outer job | PID | Resume to drained UTC | Seconds | Total processes | Active at root exit / drained | Peak bytes | MiB | rc | stdout / stderr B | Files |
|---|---:|---|---:|---:|---|---:|---:|---:|---:|---|
| 1 | 20828 | 08:54:43.345 to 09:11:28.094 | 1004.7454 | 49 | 1 / 0 | 350,797,824 | 334.546875 | 0 | 1046 / 0 | 26/26 |
| 2 | 13428 | 09:11:28.331 to 09:33:15.597 | 1307.2614 | 49 | 1 / 0 | 348,778,496 | 332.621094 | 0 | 1046 / 0 | 26/26 |

Both runs ended with `ALL_OFFLINE_CHECKS_PASSED!` and zero limit terminations. The second started only after the first drained. I compared the complete outer trees again after both jobs. **Sealed == Cold 1 == Cold 2 for 26/26 paths and byte strings.** The smallest headroom was 65.453125 MiB.

Each [`--all`](bundle_p2_v6/verify_offline.py#L746) itself does two full-wipe regenerations. Their elapsed times were 385.4 s / 359.4 s and 605.3 s / 428.5 s. The internal child peaks were 302.26 and 301.82 MiB. An external observer also read the actual temporary files during each of the four builds and matched 20/20 against the seal each time. Nine were copied inputs (eight data files and the pipeline), and eleven were regenerated (four PNGs, four tables, metrics and two verdicts). I verified the four Markdown documents, verifier and manifest as static outer files. This distinction matters when interpreting the 26-file result.

## 3. Reconstruction of the clean archive

I parsed the CSVs independently of pandas and the validator, grouped by catalog, mode and integer tid, sorted each group by separation then name, and derived all denominators from the key map. The LF serialization of the master keys reproduces `tid_name_map.csv` exactly, SHA-256 `9e56da889391093781e9e7b7b45ca54553bd147808d18d894e5ea203712cc496`. There are 3,602 unique names and consecutive IDs, and 1,201 IDs in `0,3,...,3600`. Adjacent declination decreases 824 times. Resorting on declination changes 2,895 positions and replaces 694 stride members.

All 21,495 candidate keys are unique and have trimmed labels, valid IDs and finite separations within their catalog ceilings. The split is 20,310 real, 634 east and 551 west. I reconciled 133 detailed control records, 36 ordered control ID lists, 50 percentages, full and subset pair and parent counts, multiplicities and mirrored real summaries. All 13,513 stored real identifiers from the nine ID-bearing catalogs match a nearest candidate. The four repeated X-ray columns match the master at all positions, including blanks, with 3,629 populated cells. All 3,440 WISE designations have the expected membership.

| Catalog and radius in arcsec | Full real / east / west parents | Stride real / east / west parents |
|---|---:|---:|
| AllWISE 3.0 | 3386 / 151 / 135 | 1121 / 40 / 46 |
| AllWISE 5.0 | 3439 / 415 / 349 | 1142 / 123 / 127 |
| AllWISE 5.1 | 3440 / 426 / 363 | 1143 / 126 / 131 |
| Gaia DR3 3.0 | 3227 / 124 / 104 | 1067 / 46 / 32 |

The AllWISE **sets** strictly nest at both steps in all six sequences. These offset matches diagnose contamination under the chosen shifts. They do not measure the posterior probability that a particular match is genuine.

I separately rebuilt the canonical recipe using sorted compact UTF-8 JSON. Its SHA-256 is `76a52170852a05e6e021bf4c14d86ed5c1dfbc63e875b00a774788c88559739f`, matching the [bound contract](bundle_p2_v6/reproduce_all.py#L347). There are 14 distinct queries (one parent and 13 across 12 catalogs, including both 2RXS partitions), 102 source mapping entries and 103 destinations because a CSC source maps twice. I checked projected tokens and destination headers. In a separate sweep, appending ` AND 1=0` to each query or `_wrong` to each mapping value singly produced **116/116 ValueError** at line 370. This verifies version binding. The offline candidate table lacks the sky coordinates needed for an independent positional requery.

## 4. R5-1 regression and actual T4c execution

I imported byte-checked copies of both released pipelines and called `validate_frozen_inputs(data_dir)` on fresh eight-file directories. I made the mutations independently of the bundled probe code. For a changed candidate stream I refreshed only the two local references to its compressed SHA-256, `archived_candidate_table_sha256` in the purity receipt and `parent_catalog.frozen_control_candidates_sha256` in acquisition provenance. For a changed master or supplement I refreshed its matching `parent_catalog.frozen_*_sha256`. Receipt-only changes need no refresh. I never changed a manifest or external pin.

Both functions accepted the untouched input, an identical candidate CSV recompressed with its local references updated, and a whitespace-only JSON reserialization. The external V6 manifest check accepted only the untouched control. This distinguishes a substantive consistency check from merely recognizing old bytes.

In the table, **P** means `acquisition_provenance.json`, **Q** means `xmatch_purity_receipts.json`, and **C** means `xmatch_control_candidates.csv.gz`. Catalog paths in P start at `catalog_recipes_and_verified_controls`. Stride fields in Q are under `deterministic_stride3_1201_check`. Each row is a separate direct test. **All 18 returned normally under V5. Every V6 result was ValueError.** The line is the actual raise site in [V6](bundle_p2_v6/reproduce_all.py#L184).

| # | T4c probe | Independent change | Line |
|---:|---|---|---:|
| 1 | `aw_n_parents_1` | Q AllWISE `n_parents_queried=1` | 546 |
| 2 | `aw_stride_n_subset_1` | Q AllWISE stride `n_subset_queried=1` | 546 |
| 3 | `ga_n_parents_1` | Q Gaia_DR3 `n_parents_queried=1` | 614 |
| 4 | `ga_stride_n_subset_1` | Q Gaia_DR3 stride `n_subset_queried=1` | 627 |
| 5 | `prov_n_subset_1` | P `deterministic_control_subset_1201.n_subset=1` | 423 |
| 6 | `prov_aw51_multi_0` | P AllWISE `full3602_n_real_le_5p1.multi` from 30 to 0 | 570 |
| 7 | `prov_ga_parents_1` | P Gaia `full3602_n_real_le_3p0.parents` from 3227 to 1 | 614 |
| 8 | `sx_east_ncand_999` | P Swift_2SXPS `east_matches[0].n_candidates=999` for tid 182 | 468 |
| 9 | `rxs_sep_250` | C sole 2RXS east tid 2246, 23.308775 to 250.000000 arcsec | 478 |
| 10 | `rxs_name_bad` | C same row, `match_name='bad'` | 468 |
| 11 | `sx_transfer_2093_182` | C farther Swift east candidate of 2093 moved to 182 | 468 |
| 12 | `sx_dup_2093` | C farther entry replaced by an exact copy of the nearer 2093 entry | 401 |
| 13 | `bad_origin_dec` | P `origin_and_warning` claims ascending `assoc_dec` | 305 |
| 14 | `bad_stride_rule_2` | P subset rule `tid % 3 == 2` | 315 |
| 15 | `bad_er_col_wrong` | P eRASS1 `c.error_radius_wrong` | 370 |
| 16 | `drop_rxs_south` | P remove 2RXS `dec < 0` partition | 331 |
| 17 | `bad_rxs_map` | P 2RXS `bb_flux -> rxs_rate` | 370 |
| 18 | `bad_parent_sql` | P `SELECT bad FROM fermilpsc WHERE 1=0` | 301 |

Case 11 moves `2SXPS J123058.0+122335` at 9.485943 arcsec. Both nearest names, seven parents and nine pairs survive. Only the two per-parent counts change. Case 12 duplicates `2SXPS J123057.9+122322` at 7.248923 arcsec with no change in pair total. These are discriminating tests of multiplicity and key uniqueness.

The inherited five probes also raised `ValueError` under both versions. V6 raised at 214 for `bad_id_sha`, 586 for `empty_aw30_tids`, 583 for `bad_stride3_denom`, 336 for `bad_erass1_adql` and 210 for `swap_tid_map`.

**Execution evidence.** The [success string](bundle_p2_v6/verify_offline.py#L1015) contains a literal count. I extracted the actual embedded `tf_script` by AST, checked its UTF-8 SHA-256 (`3e540bb5f6ddb3c1cce56a99b8b451a6ddc1d3b4ebe98e574b0cb72bbaae7bc9`) and executed it separately with a recording wrapper around the original function. The wrapper inspected the changed files, compared typed JSON and parsed CSV deltas against my own mutations, checked both candidate hashes where applicable, delegated and re-raised. I recorded 23 distinct calls in order, 23 correct edits and 23 `ValueError` exits at the same lines. Isolation means separate data directories within a shared test child. Both uninstrumented runs completed the same unconditional [loop](bundle_p2_v6/verify_offline.py#L885), which [requires a caught ValueError for every iteration](bundle_p2_v6/verify_offline.py#L993). Independently, a 70 ms directory poll saw 23/23 folders in job 1 and 21/23 in job 2, plus the negative-flux control in each. The poll missed the short-lived `bad_id_sha` and `swap_tid_map` folders in job 2. The separate function trace recorded both. I base the 23/23 execution finding on that trace and the checked loop, with no inference of complete coverage from polling.

The counterfactuals demoted permuted LAT data and forced linear behavior to C · E1 · [NULL], corrupted East to B · E1 · [PHYS], and injected leakage to `DISQUALIFIED_TARGET_LEAKAGE`. The negative-flux, eleven invalid CLI, two help-order, strict gate and zero-leakage checks all passed.

## 5. R6-1 | The adjacent rejection guarantee fails

The [README](bundle_p2_v6/README.md#L28) and [red-team assessment](bundle_p2_v6/RED_TEAM_AUDIT.md#L16) claim comprehensive checks of mirrored counts, nearest identities and separation summaries. I tested the implication that **a normal return requires those invariants**. One contradictory normal return suffices to refute it. The tests below involve neither arbitrary code changes nor any attempt to change the external trust anchor.

| Adjacent challenge, separate from the 23 and the 116 recipe tests | Trials | ValueError | Returned | TypeError |
|---|---:|---:|---:|---:|
| Radius ceilings including simultaneous edits | 15 | 15 | 0 | 0 |
| Real candidate and stored primary identifiers | 19 | 19 | 0 | 0 |
| Keys, separations, labels and nearest ordering | 9 | 9 | 0 | 0 |
| Strict AllWISE nesting | 12 | 12 | 0 | 0 |
| Contract text, filter, service and mapping edits | 7 | 7 | 0 | 0 |
| Declared denominator, detailed record and type challenges | 28 | 28 | 0 | 0 |
| Mirrored counts and ID element types | 13 | 0 | 13 | 0 |
| Missing WISE designation and X-ray supplement identity | 7 | 0 | 7 | 0 |
| In-cut real separation, CSV ID spelling and WISE numeric summaries | 7 | 1 | 5 | 1 |
| Appended 2093 duplicate and two 2RXS JSON-only edits | 3 | 3 | 0 | 0 |
| **Total** | **120** | **94** | **25** | **1** |

For all 120, all 23, and the two changed encodings, the actual `--verify-pin <external-v6-digest> --check-manifest` command failed with rc 2, empty stdout and a manifest diagnostic. This is **145/145 external rejections** in those sets. The 116 recipe probes used just the data directory and are excluded. The defect matters when validating inputs before sealing a successor or invoking the advertised semantic guard directly. No altered tree passed pinned custody.

### 5.1 What resisted attack

* I put one real candidate per catalog 0.000001 arcsec above its ceiling. I also set the 2RXS east separation in both C and the corresponding P detail to 250.000000 and, separately, 25.000001. All 14 hit line 478. Raising both declared radii as well hit the canonical digest at 370.
* I corrupted one nearest real candidate label per ID-bearing catalog and, separately, each of the eight master names or IDs and the populated WISE designation. All 18 hit 500. Emptying a master Swift name hit 484. Appending a duplicate Swift row hit 401. Changing only the 2RXS detail name or distance hit 468.
* Duplicate keys with differing distances, negative, infinite or missing distances, padded or blank labels, tid 3602, fractional tid 2093.2 and moving the second Swift neighbor closer than the first all failed. The fractional ID failed in CSV conversion.
* I collapsed one radius gap at a time for real, east and west, on both full and stride populations. I recomputed affected pairs, counts, percentages, lists, mirrors and the spherical maximum. For example, pushing stride east tids 903, 2820 and 3384 just inside 5 arcsec erases the last stride increment. For the analogous real case I preserved the full increment with a non-stride parent. All six full cases reached line 589 and all six stride-only cases reached 591. These rejections establish the proper-set test beyond monotonic counts.
* Writing `3602.0` into any of the twelve queried-parent fields, `1201.0` into either stride denominator or P subset size, or floats into the three catalog population fields failed. Swift detail booleans and floating IDs or multiplicities, bad 2RXS west details and string, boolean or null denominator controls also failed. Appended contradictory origin or stride text, an empty-result parent filter, changed shift, wrong service, dropped mapping and a wrong WISE stride predicate failed.

### 5.2 The most consequential counterexample changes the analysis sample

[Lines 232 to 255](bundle_p2_v6/reproduce_all.py#L232) check the order of the supplement tids. [Lines 408 to 418](bundle_p2_v6/reproduce_all.py#L408) bind the four X-ray counterpart names in the master only. [Feature construction](bundle_p2_v6/reproduce_all.py#L660) copies the quality fields positionally. The [paired XRT cut](bundle_p2_v6/reproduce_all.py#L3547) consumes those flags.

In a copy of `data/xray_quality_flags_supplement.csv.gz` exchange the six fields `sx_name`, `sx_det_sb_flag`, `sx_det_hb_flag`, `sx_rate_sb_flag`, `sx_rate_hb_flag` and `sx_detect_flag` between tids 2 and 7. Leave their tids, the master, candidate rows and all other columns alone. Recompress and update only P `parent_catalog.frozen_xray_supplement_sha256`. The validator returns normally. The two real counterparts are `2SXPS J211007.9-861847` and `2SXPS J103012.6-840314`, with rate flags 1/1 and 0/0. The flags now refer to the wrong sources even though the marginal frequencies are intact.

I repeated the experiment with 2 and 666 (`2SXPS J225941.6-354846`) as a separate impact check outside the 120. That supplement had SHA-256 `652c2c36ead7f79df6aeb0363c3c880e2b8e983c4176a0637dfc8858a80130fc`. It also passed the function and failed external custody. Tid 666 has zero hard-band rate. I rebuilt the detection-only W1 to W3 state, applied the release cuts and refitted the observed XRT pair, checking the result again with my own solver.

| Input | Eligible membership change | N | Soft center | Hard center | Hard minus soft |
|---|---|---:|---:|---:|---:|
| Sealed | none | 1274 | 0.430868 | 0.701790 | +0.270923 |
| 2 exchanged with 7 | remove 2, add 7 | 1274 | 0.430845 | 0.697723 | +0.266877 |
| 2 exchanged with 666 | remove 2 | 1273 | 0.432028 | 0.701306 | +0.269277 |

The direction survives both swaps. The first swap shows why equal sample sizes cannot certify an identical mask. I refitted the affected point estimates, without attributing the sealed bootstrap to either mutation.

Four separate `bad` values in populated supplement `er_name`, `sx_name`, `xmm_name` or `csc_name` and a name-only exchange between 2 and 7 also passed. For WISE, clearing tid 1 designation `J135303.49-875108.1` while retaining `ph_qual` passed. Presence there is inferred from `w1mpro` and quality. The [nearest-name loop](bundle_p2_v6/reproduce_all.py#L486) visits only nonmissing designations. A missing required name never reaches the comparison.

### 5.3 Minimal receipt witnesses and failure mechanism

I repeated four accepted cases as **single literal substitutions** in original JSON bytes, without reformatting, recompression or local hash changes. Each returned normally and failed the pinned manifest check. The hashes identify the resulting single changed file.

| File and path | Token change | SHA-256 after substitution |
|---|---|---|
| P `deterministic_control_subset_1201.subset_tids[0]` | `0` to `false` | `22d6e72a45d3be685bf376fda87fb48fa35d0c058a342f8734feb90bfb4f8d84` |
| Q `ROSAT_2RXS.n_east_120arcsec_parents` | `1` to `true` | `34de99e30ea7f82c9c5a631103cb28f9505670d5141fe8af09b5fb3161d3bb02` |
| Q `AllWISE.max_real_sep_arcsec_spherical` | `5.036828` to `"NaN"` | `d325b7bf22db39e3d1584babc84fa3389c6120ad236ecee11017e8f8a207974f` |
| P AllWISE `full3602_n_real_le_5p1.multi` | `30` to `30.0` | `44b43c6040102c38ed596fb9e9bdb95134759002b80f74092d13e9f545eb39a5` |

**Why booleans pass.** [The strict helper](bundle_p2_v6/reproduce_all.py#L205) uses `type(v) is int`, but the code also uses ordinary list, dictionary and numeric equality at lines 284 to 287, 420 to 424, 515 to 528, 559 to 586 and 604 to 626. In [Python](https://docs.python.org/3/library/stdtypes.html#boolean-type-bool), `False == 0` and `True == 1`. Thus `[False,3,...]` passes the stride comparison. A [JSON boolean](https://www.rfc-editor.org/rfc/rfc8259.html#section-3) is a different type from a number. The treatment of `30.0` depends on the integer-token contract. The boolean witnesses stand independently of that choice.

Three of the four witnesses above are count or ID edits. I observed ten more accepted edits to those types. In P, Gaia 3.0 real parents accepted `3227.0`, AllWISE 3.0 real multi accepted `false`, ROSAT east pairs accepted `true`, subset element 1 accepted `3.0` and the first AllWISE 3.0 stride east tid accepted `3.0`. In Q, eRASS1 real multi accepted `false`, AllWISE stride 3.0 real parents `1121.0`, Gaia real parents `3227.0`, ledger BCU count `1323.0` and ROSAT east tid element 0 `2246.0`.

**Why a string passes.** The third witness is a quoted JSON string. At [lines 543 to 545](bundle_p2_v6/reproduce_all.py#L543), `float("NaN")` converts it to a nonfinite value, then `abs(nan - expected) > tolerance` evaluates false. I obtained the same acceptance separately for `max_real_sep_arcsec_stored_tangent` and `median_sep_arcsec_stored_tangent`. Spherical maximum zero raised `ValueError`, while `null` raised `TypeError` at 543. The latter stopped execution but violated the specified exception contract.

**Two lesser cases.** Changing only the eRASS1 real separation for tid 2 in C from 1.322631 to 14.875000 arcsec with refreshed references passed despite master `sep_er=1.3226309303314732`. Being within 15 arcsec and keeping the nearest name does not bind the measured distance. CSV tid text `2093.0` also parsed as the integer 2093. I assign no scientific significance to this last spelling. Neither example is needed for the decision.

### 5.4 Short reproducer for two decisive failures

Run this with Python 3.12 and `-B` from the root of a disposable V6 copy. It makes a fresh eight-file tree under the copied root for each direct call. The expected result under the requested contract is two `ValueError` exceptions. I observed two normal returns. In the first branch the uncompressed CSV has one line per tid in map order, with only the Swift fields exchanged.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import csv, gzip, hashlib, io, shutil
import reproduce_all as release

for test in ("identity", "subset"):
    with TemporaryDirectory(dir=".") as scratch:
        d = Path(scratch) / "data"
        shutil.copytree("data", d)
        p = d / "acquisition_provenance.json"
        body = p.read_bytes()
        if test == "identity":
            f = d / "xray_quality_flags_supplement.csv.gz"
            h = lambda b: hashlib.sha256(b).hexdigest().encode()
            original = f.read_bytes()
            rows = list(csv.reader(io.StringIO(gzip.decompress(original).decode())))
            header, a, b = rows[0], rows[3], rows[667]
            assert (a[0], b[0]) == ("2", "666")
            cols = [i for i, key in enumerate(header) if key.startswith("sx_")]
            assert len(cols) == 6
            for i in cols:
                a[i], b[i] = b[i], a[i]
            stream = io.StringIO(newline="")
            csv.writer(stream, lineterminator="\n").writerows(rows)
            changed = gzip.compress(stream.getvalue().encode(), mtime=0)
            f.write_bytes(changed)
            old, new = h(original), h(changed)
        else:
            old = b'"subset_tids": [\n      0,'
            new = b'"subset_tids": [\n      false,'
        assert body.count(old) == 1
        p.write_bytes(body.replace(old, new))
        try:
            release.validate_frozen_inputs(str(d))
        except ValueError:
            print(test, "ValueError")
        else:
            print(test, "returned normally")
```

## 6. Independent measurement and model criticism

I rebuilt the Gaia veto, sky splits, extinction-corrected colors, radio fallback, LAT covariates, availability and positive-flux masks directly from the CSVs. The 3,602 associations give 18 vetoes, 3,584 survivors and 3,371 complete low-energy states. The other 213 survivors lack a complete state. The 500 SUMSS-only values stand in for 1.4 GHz data. The veto leaves 375 without Gaia IDs and 542 without parallax. It cannot certify every association as a blazar.

Eigendecomposition of the standardized negative radio to W1 index and two negative colors gives loadings (0.566416, 0.573841, 0.591506) and variance share 0.726913. No X-ray, LAT or 4LAC variable enters this state. It is an empirical coordinate. Its scaling was learned on the available low-energy population.

I rebuilt the cubic spaces with truncated powers and quantile knots, projected off M1 by pivoted QR, profiled RSS with an analytic gradient and used 21 bounded L-BFGS-B starts. Seven centers covered 0.025 to 0.975 of the q05 to q95 span, crossed with width fractions 0.04, 0.15 and 0.40. I checked the selected RSS by a direct SVD solve. This gives a numerical challenge independent of the release's Nelder-Mead search. M1 has effective rank 16 despite 20 columns. M3 has 19 linear directions plus two shape parameters. The additive nonlinear index rival has rank 21. I used the declared nominal BIC penalties. With a searched transition and widths on a bound these contrasts are descriptive model comparisons.

| Refit | West eRASS1, longitude >= 180 deg | East 2SXPS, longitude < 180 deg |
|---|---:|---:|
| Positive flux N | 1377 | 805 |
| Pooled M1 photon-index slope | -0.345391 | -0.181534 |
| M3 low / high limiting slopes | +0.517702 / -1.437299 | +0.852682 / -1.717812 |
| Center `s_c` / width `w` | 0.347003 / 0.181709 | 0.515224 / 0.181465 |
| Index-slope zero `s_0` | 0.161456 | 0.388123 |
| BIC(M1) minus BIC(M3), D31 | +217.692955 | +172.202369 |
| BIC(bilinear) minus BIC(M3), D3B | +75.464237 | +43.176057 |
| BIC(additive) minus BIC(M3) | -15.084330 | -8.287432 |
| Gain from adding M3 interactions to additive | +19.108088 | -5.989018 |
| Five-fold RMS M3 / additive / boosted trees, dex | 0.434653 / 0.434532 / 0.405292 | 0.453999 / 0.447089 / 0.443774 |
| Paired loss z31 against M1 | 6.250477 | 6.359885 |

The two primary ID sets have zero overlap. The all-sky Swift comparison shares 742 West IDs. The center is the half-transition point. The zero is `s_0 = s_c + w log(-b_L/b_H)` for opposite slopes. These are different estimands.

**Tail checks.** Separate spline-controlled regressions below -0.1 and above 0.8 gave West +0.498 ± 0.068 (658) and -1.280 ± 0.129 (501), East +0.693 ± 0.113 (370) and -1.434 ± 0.144 (328), with HC3 standard errors. The largest leverage is 0.999057 in the low East tail. Removing that source, tid 2025, gives +0.683 ± 0.112. Deleting the highest-leverage observation separately in each other tail also preserves the signs.

The state and photon index correlate at -0.703 and -0.742. Restricting to `1.9 < Gamma_GeV < 2.4` gives low-tail slopes -0.182 ± 0.184 and +0.236 ± 0.282. Refitting M3 on that support gives D31 of -21.807 (706) and +2.409 (458). The full-sample projection is reproducible. It does not identify a sign reversal when comparing otherwise identical sources at the same photon index.

### 6.1 Prediction exports and stronger rivals

I checked 8,502 unique sample-tid rows, 2,490 distinct IDs, 21 columns, ten samples, the five fold assignments per sample, source names, targets and all 68,016 squared losses at export precision. The maximum absolute target discrepancy was below `5.001e-9` dex. Recomputed RMS, residual R-squared and paired-loss z values agreed within `6e-7`. I checked the observatory comparison table against the metrics and retrained all eight predictors on both primaries, including the specified histogram gradient booster. Predictions from the other seven models agreed within `6.3e-8` dex and the boosted predictions within `5.1e-9`.

On the 742-source overlap I recovered all six same-sign pairs beyond 2.5 robust units and all three beyond 3, in exported order. Residual correlation 0.688 and combined-score SD 1.427 preclude an independent standard-normal reading of the rank. I recovered 1,167 BCU IDs and rank assignments, 706 low, 73 intermediate and 388 high. Tids in that export sort as strings. The two score columns are uncalibrated. Neither export establishes an emission mechanism.

The equal-complexity additive model wins on both full primaries and all four paired endpoints. In 100 simulations per primary from that fitted additive model with no state interaction (seed 2026122704), my refits produced opposite M3 slopes and D31 above 10 in **100/100 on each sky**. One per sky cleared the full primary gate. None reached either observed D31 or D3B or beat the generating additive model by BIC. This directly shows how curvature and differing index support can mimic the headline signs. In 100 separate bilinear draws all gave opposite M3 slopes and none reached D3B of 25.

### 6.2 Paired endpoints and the cost of selection

I repeated the paired draws with the release's seed-42 stream for fixed designs, preserving the intervening draws, and separate parent resampling with seed 20261227. For each parent draw I sampled 3,158 rows with replacement from the W1 to W3 `^[ABC]{3}` group, standardized the covariates again, recomputed PCA and eligible pairs and refitted the knots and both centers. Values below use my independent optimizer. Each row has 200 draws and 200 finite pairs of slope zeros.

| Hard minus soft | N | Observed center shift | Observed zero shift | SD | 2.5% to 97.5% of center shifts | Nonpositive |
|---|---:|---:|---:|---:|---:|---:|
| 2SXPS HB minus SB, all sky | 1554 | +0.249586 | +0.234258 | 0.07366 | 0.09020 to 0.34938 | 0/200 |
| eRASS1 p4 minus p1, West | 992 | +0.366353 | +0.409091 | 0.15007 | 0.12185 to 0.68364 | 0/200 |
| ABC and both XRT rate flags 1 | 1274 | +0.270923 | +0.267283 | 0.08567 | 0.10987 to 0.41079 | 0/200 |
| ABC and both eRASS1 likelihoods >= 6 | 444 | +0.292299 | +0.306957 | 0.25308 | 0.04767 to 0.57191 | 2/200 |

The sealed SDs are 0.073728, 0.150113, 0.085771 and 0.253080. My last row ranges from -2.109 to +2.122. The broad tails warn against turning the center shift into a universal energy law. Additive minus M3 BIC on the baseline soft and hard bands is -32.73 and -57.80 for Swift, -28.74 and -51.29 for eRASS1.

Among the 3,371 baseline states, 212 have at least one W1 to W3 upper-limit flag, including 75 West and 32 East primary sources. One further row has a W1 Z flag. The pipeline uses numerical values in the baseline. Relearning the coordinate on ABC detections preserves opposite fitted slopes and changes model preference in favor of M3 on those primary masks. The 803-row clean joint cut still includes two W3 upper limits. It cannot substitute for the detection-only analysis.

### 6.3 Both R5 prose qualifications are present

1. [REPORT lines 119 and 127](bundle_p2_v6/REPORT.md#L119) and [RED_TEAM_AUDIT line 31](bundle_p2_v6/RED_TEAM_AUDIT.md#L31) specify `M1 + (Gamma_GeV - mean(Gamma_GeV)) * B_4(s)`. I checked the [centering](bundle_p2_v6/reproduce_all.py#L1244) and [interaction](bundle_p2_v6/reproduce_all.py#L3281). I obtain smooth-rival minus M3 BIC of +19.107 / +17.097 with centering and +25.680 / +24.157 with raw index. The added state basis has different knots, so the two designs need not span the same space.
2. [REPORT lines 68 and 69](bundle_p2_v6/REPORT.md#L68) and [RED_TEAM_AUDIT line 31](bundle_p2_v6/RED_TEAM_AUDIT.md#L31) explicitly limit Nelder-Mead termination to the local algorithm. The sealed tracker reports 7,286 fits, 21,858 starts, one retry, zero fallbacks, zero penalized or out-of-box final starts and zero final failures. Both observed primary widths are at the 0.04-span floor. They note 4,762 near-floor widths and cite R5's 184 small downhill refinements, zero affected observed primaries and a BAT recovery count changing from 6 to 7 of 250. I independently confirmed the illustrative ABC West improvement from D31 230.209617 to 230.260424 with width 0.188354 to 0.199105. I did not repeat R5's entire gradient census. Global optimality remains unproved.

## 7. Machine decision and independent Scale v1.0 ruling

I implemented the eight [decision predicates](bundle_p2_v6/reproduce_all.py#L1476) separately from the classifier, compared them with the sealed metrics and checked the scientific inputs to the predicates. Both verdicts have schema `discovery_classification_scale_v1.0`, hunt ID `multiwavelength-galaxy-connections`, integer `revision=7`, integer totals 8 and 8, `accepted_discovery=true`, `published_or_pushed=false`, offline caps A and E2, classification `A · E2 · [PHYS]` and status `CERTIFIED_MEASUREMENT_CROSSOVER_LAW`. The two verdict files have SHA-256 `bd97d25b128120a4474b0571004a7d68b82765b399c63515e043ca73456912df`. The classifier reproduces the full parsed verdict.

| Gate | Boolean | Decisive independent checks |
|---|---|---|
| G1 West | `true` | Low slope above +0.20, high below -0.80, D31 217.69, D3B 75.46, z31 6.25 |
| G2 East | `true` | Same sign limits, D31 172.20, D3B 43.18, z31 6.36. Common minima are 100, 25 and 4.5 |
| G3 other surveys and BAT | `true` | 5XMM, CSC and 2RXS opposite slopes, D31 52.26, 25.70 and 104.19. BAT N 111 gives two positive slopes and D31 -13.98 at the upper center bound |
| G4 transfer | `true` | Unadjusted residual R-squared / z31 West to East 0.173720 / 4.017563 and reverse 0.160751 / 2.764839. Reverse after recentering 0.183758 / 3.746642. West to East 5XMM 0.240517 and NVSS to SUMSS-only 0.302025. Both leakage differences zero |
| G5 paired energy | `true` | Both baseline shifts above +0.10. Nonpositive fractions 0/200 each, within 0.01 and 0.02 |
| G6 luminosity and availability | `true` | West and East luminosity N 967 and 680, D31 159.03 and 162.10, out-of-fold residual R-squared 0.30473 and 0.29421. West and ROSAT availability gains 0.018624 and 0.037817 bits, z 3.19 and 6.24 |
| G7 specified controls | `true` | 0/500 above D31 of 10. Maximum -3.324267 |
| G8 robustness | `true` | Joint clean, 4LAC-conditioned, LoTSS-conditioned and single-index West D31 129.11, 124.26, 160.65 and 166.12, above 80, 80, 80 and 100 |

I verified `type(value) is bool` and `value is True` for 8/8 gates. In separate copies I changed each gate to integer 1 in both verdicts. The [hygiene check](bundle_p2_v6/verify_offline.py#L359) rejected all eight and also rejected five wrong-type controls on revision, counts and flags. Isolating one failed threshold per gate removed full status in every case. Some demotions still set `accepted_discovery=true` for a partial result. The reverse raw z cutoff passes at 2.5 and fails at 2.499999. Either leakage difference set to `5e-324` disqualified the result.

**Limits of these passes**

* I refit all eight transfers using training means and knots. The raw reverse z falls short of 3 and the strict bidirectional flag is false. Per-model mean offset adjustment uses target outcomes. The release's +1e6 East corruption test protects West-trained coefficients and unadjusted predictions for that perturbation. The common PCA uses low-energy covariates across the parent population. In a further comparison with an additive nonlinear index predictor, unadjusted z for M3 versus additive was only +0.34 and +1.05 in the two primary directions. A claim of transferable superiority over strong rivals is unsupported.
* I recomputed luminosity distances by quadrature in the stated flat cosmology. The main conversion uses neutral X-ray index 2 and no LAT index K term. Common distance factors, discordant redshifts and redshift selection remain. I refitted the five-fold logistic models for **availability**. These count 1377/1619 West, 1200/3371 ROSAT and 806/1752 East. East includes tid 3149 with zero flux, excluded from its 805-source positive-flux fit. East availability z is only 1.16. There is no exposure-dependent flux-limit likelihood here.
* I reran the West conditional permutation, selection, Galactic absorption and heavy-flare challenges with independent numerical fits. Maxima across the 200, 100, 100 and 100 trials were -3.3243, -17.9543, -17.7374 and -6.5277. These 500 trials test D31 in the specified worlds. They cannot calibrate the entire discovery search, the additive rival, or every selection effect. Zero exceedances do not give zero probability. Paired loss z values use per-source losses from shared fits and should not be read as independent discovery significances.
* Swift-XRT pointing, sky coverage, non-simultaneous measurements, LAT flux and index covariance, pooled subpopulations and the 0.2 to 2.3 versus 0.3 to 10 keV responses all limit interpretation. BAT's weak constrained fit does not locate a high-energy cutoff. No within-source transition, monotone spectral path, calibrated BCU probability, synchrotron dominance or inverse-Compton switch follows from these projections.

**Gate V0 and grade.** I checked the frozen receipt for the official SkyDex `/hunt: multiwavelength-galaxy-connections`. Its 05:20:03 UTC entry records a 4,277-byte index with digest `10863663b2c3cc31caa75a46639fb0055ea5cd3ecf51ecc489a914923cd8decd`, ten distinct submission URLs and digests, ten HTTP 200 statuses and zero recorded 4FGL or 4LAC mentions. The NEOWISE project shares 2SXPS and studies a different outcome. [Gate V0](bundle_p2_v6/GATE_V0_REPORT.md#L19) credits the sequence, IR diagnostics, XRT work and Haemmerich et al. BlazEr1. I audited frozen receipts and the inherited bytes. I did not repeat R5's live TAP or literature queries, establish worldwide priority, submit anything or treat a receipt as external validation.

[Scale v1.0](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L25) gives A for a reusable, quantified measurement worth its own study. Its [TIC 146909530 example](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L133) is an apt calibration for a measured reversal with mechanism open. The independently recovered slopes, paired shifts, complementary instruments, controls, documented discrepancies and reproducible sealed products support [E2](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L39) for the narrow phrase in this report. PHYS identifies the measured relation between physical observables. It does not assert the proposed mechanism. The evidence lacks the change of shared reference exemplified by [the S anchor](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L119), an untouched prospective test against the strongest rivals and external replication. I claim no E3, E4 or separate cross-family sign-off under the [swarm procedure](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L233).

## 8. Required disposition

Keep the six seals intact. The scientific result warrants neither withdrawal nor a broader label. The remaining blocker is that the validator accepts inconsistent counterpart identities and mistyped provenance. The machine status on the given bytes and this referee's decision answer different questions.

1. In a successor, compare complete required counterpart masks before testing names. Bind the four repeated X-ray IDs to the matching master and nearest record for every tid, with explicit missingness rules. Require WISE designation, quality and W1 membership to agree. Reject orphaned quality payloads. Validate real separations against the available master distances using the documented spherical rounding and separate WISE and Gaia tangent-plane conventions.
2. Require actual nonnegative integer values for counts, multiplicities and ID elements including mirrors and lists. Validate numeric fields for type and finiteness before tolerance arithmetic, exclude booleans and strings, and report malformed values as field-specific `ValueError` exceptions. Define whether integral decimal CSV spellings are permitted.
3. Add the one-token witnesses, missing designation, stale and swapped IDs, both full flag exchanges, incompatible separation and null-summary case to isolated regressions. Keep the clean and re-encoding controls. Run the existing 23, the adjacent challenges and both external jobs with the successor pin. The present evidence calls for a validator correction without changing the measured V6 science.

VERDICT: ASTRA_NEEDS_FIX
