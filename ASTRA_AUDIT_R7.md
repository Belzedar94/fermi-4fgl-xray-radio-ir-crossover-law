A · E2 · [PHYS]

# ASTRA_R7 FINAL | Independent referee audit of bundle_p2_v7

27 December 2026 UTC | SkyDex `/hunt: multiwavelength-galaxy-connections` | Wave 9B | machine `revision=8`

**Decision. Retain the grade for the measurement and withhold final release certification.** I reproduced the opposite fitted partial slopes and both positive hard-minus-soft center shifts. Every specific V6 failure in [R6 sections 5 and 8](ASTRA_R6_HUNT_MULTIWAVE_AUDIT.md#L119) now raises `ValueError`. The documented contract also requires the validator to reject orphaned X-ray fluxes. I moved a real eRASS1 flux to a source with no eRASS1 counterpart. The direct validator returned normally. The West sample retained 1,377 rows and changed membership. Section 2 gives the tested reproducer and numerical impact.

**R7-1 is the remaining release blocker.** The cross-table guarantee still fails for the master responses. The published exact CSC equality and field-specific exception guarantees also exceed the implementation. I found no such flux inconsistency in the sealed data. Every changed copy submitted to external pin verification failed custody. The evidence supports a targeted correction to the validation and regression contract in a successor.

| Requirement | Independent disposition |
|---|---|
| Seven seals, frozen data, figures, science exports, hygiene | Pass. All payloads verified, 16/16 byte matches against each of V5 and V6. |
| Two sequential outer jobs | Pass. 334.914 and 334.578 MiB, each drained to zero, rc 0, empty stderr, 26/26 identical. |
| Direct replay of R6 failures and 3 equivalence controls | Pass. 27/27 exact `ValueError` exceptions and 3/3 normal controls. |
| Actual T4c execution | Pass for 3 controls and 5 + 18 + 19 negative probes. Its list covers a subset of the individual R6 variants. |
| Guarantee independent of the external pin | Fail. Sections 2 and 5 distinguish accepted inconsistencies, wrong exceptions and unused fields. |
| Machine classification | Pass on sealed bytes. Both verdicts are identical, 8/8 strict boolean gates are true, `published_or_pushed=false`. |
| Physical interpretation | E2 for the specified between-source projections only. A mechanism or unique interaction remains E1. |

## 1. Custody and full replays

I took the seven external hashes from the audit assignment. For each original I hashed the manifest bytes, parsed each entry, required a unique regular relative file, recomputed its SHA-256 and checked the inventory in both directions. Each tree contained only the root and `data`, `figures` and `outputs`. I found zero extra paths, case collisions, reparse points or cache directories. The table counts payloads separately and includes the manifest in total bytes.

| Tree | Payloads | Bytes | External SHA-256 matched |
| --- | --- | --- | --- |
| `bundle_p2` | 18 | 4,558,895 | `7802d4f173cc1951668a9bb2d8a6032f0d4c4d96e1cc637004d84229e0a88fd8` |
| `bundle_p2_v2` | 20 | 4,610,003 | `a0dfa8aa1d213967b990f704b58cb0a17a5060fa4dde8766d27fcec26e43e3da` |
| `bundle_p2_v3` | 21 | 5,488,017 | `87a392e58dc2c804c4b15f18d9ecb305140591397ae8eca0861b028fef609ed7` |
| `bundle_p2_v4` | 22 | 5,589,881 | `93b632b8a20486cb4b2800c93888c00b5b1654833758344c632274b396f7ed09` |
| `bundle_p2_v5` | 25 | 6,255,936 | `6d4f77560fa1cd07c127ee5bdf964808ce7b47c0b33b742e47e35f788b619d5e` |
| `bundle_p2_v6` | 25 | 6,276,856 | `bb61fde08967823254e885fa38c03d36023ef4a6ff3853ff2cad50f4993b4403` |
| `bundle_p2_v7` | 25 | 6,299,851 | `dc6b96a5d108f259786d313eb01812d55059f5b5eb46f93c6f2da6d24341fd2b` |

I compared the actual files as byte strings, including compressed streams, PNG metadata and line endings, against each predecessor separately. I confirmed 8/8 data files, 4/4 PNGs and 4/4 CSV or compressed CSV science exports identical across V5, V6 and V7. The key column identifies the eight inputs used below.

| Key | V5 = V6 = V7 | Bytes | SHA-256 prefix |
| --- | --- | --- | --- |
| P | `data/acquisition_provenance.json` | 101,565 | `4a4bf527d9c89d30` |
| A | `data/allwise_ph_qual_supplement.csv.gz` | 42,256 | `5630b27c45a53a7d` |
| M | `data/fermi_17decade_master_raw.csv.gz` | 1,304,035 | `db4c10b8eb1cf16f` |
| G | `data/gate_v0_live_receipts.json` | 36,514 | `61885da95370a26f` |
| K | `data/tid_name_map.csv` | 81,765 | `9e56da8893910937` |
| C | `data/xmatch_control_candidates.csv.gz` | 341,246 | `9e928c20e5565822` |
| Q | `data/xmatch_purity_receipts.json` | 14,509 | `70f6bb7e7ab8d1e5` |
| X | `data/xray_quality_flags_supplement.csv.gz` | 60,984 | `e0eb167fb29ca9ad` |
|  | `figures/fig1_sign_reversal_phase_transition.png` | 1,056,853 | `f9d594b9cb5b2a73` |
|  | `figures/fig2_energy_crossover_ladder.png` | 480,813 | `aae7b048958d556f` |
|  | `figures/fig3_zeroshot_transfers_and_models.png` | 426,847 | `a608d1273d89c99b` |
|  | `figures/fig4_adversarial_mocks_and_outliers.png` | 865,909 | `16f33fc81580b946` |
|  | `outputs/bcu_xray_mechanism_predictions.csv` | 220,998 | `46ecabc1a535eda0` |
|  | `outputs/dual_obs_decoupled_outliers.csv` | 1,857 | `e5bab6b25a4b4b07` |
|  | `outputs/observatory_model_comparison.csv` | 3,625 | `a6feb7217c71c417` |
|  | `outputs/oof_predictions_all_models.csv.gz` | 823,224 | `a1a943c0242937cf` |

All four PNGs passed integrity checking and full decoding. Pixel dimensions in figure order are 3780 x 2760, 4140 x 1440, 4200 x 1740 and 3960 x 2760. The V5 metadata is [deliberately retained](bundle_p2_v7/reproduce_all.py#L45). The other ten paths differ from each predecessor. They are the four Markdown files, two Python files, two verdicts, metrics and manifest. Within both verdicts only the integer revision changed from 6 or 7 to 8. Replacing just `pipeline_version` restores byte equality of the metrics. A function-level AST comparison left 27 of 31 functions unchanged. The source diff from `build_features` onward contains release identifiers, revision and temporary path changes. The scientific algorithm is preserved.

I strictly decoded 17 plain files and the five decompressed CSV streams as UTF-8, scanning 7,468,257 bytes in all. Zero U+2013 or U+2014 characters, also after decoding JSON escapes. All six JSON documents passed a separate [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html#section-6) parse with additional rejection of duplicate keys, nonfinite constants, float overflow and unencodable strings. They are P, Q, G, both verdicts and `outputs/verified_metrics.json`. A token such as `30.0` is legal JSON. The requirement for an integer token in a count is a separate application rule.

### 1.1 Independent resource accounting

All executable work, mutations, cold copies, logs and intermediate reports were confined to `D:/tmp_astra_hunt_multiwave_r7/`. I used the project environment on 64-bit Windows build 19045 with CPython 3.12.0, pywin32 312, NumPy 2.3.5, SciPy 1.18.0, pandas 3.1.2, scikit-learn 1.9.1 and Matplotlib 3.10.8. For **each** outer run I made a new verified copy and separate empty temp, plot and cache roots, set OpenBLAS, MKL and OMP to one thread, disabled bytecode, directed proxies to a closed local endpoint and invoked the unmodified verifier. The equivalent PowerShell command in each copy was

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin dc6b96a5d108f259786d313eb01812d55059f5b5eb46f93c6f2da6d24341fd2b
```

An independent controller outside the job created a fresh empty job and started the environment's Python launcher with `CREATE_SUSPENDED`, redirected binary output handles and no console. It assigned the process before resuming, checked membership and `ActiveProcesses = TotalProcesses = 1` and required `ResumeThread` to return 1. I waited for the launcher, captured its exit code, then polled [job accounting](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_accounting_information) until `ActiveProcesses == 0`. I read [PeakJobMemoryUsed](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information) on that still-open outer handle and compared the raw byte count to 419,430,400. The figures below include the verifier and descendants. Neither process working set nor the verifier's own child peak supplies the acceptance statistic.

| Outer | PID | Resume / drain UTC | Seconds | Total processes | Active at launcher exit / drain | Peak bytes | Peak MiB | rc | Stdout / stderr B | Same bytes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 27192 | 11:14:13.339 / 11:33:23.346 | 1150.016 | 49 | 1 / 0 | 351,182,848 | 334.9140625 | 0 | 1056 / 0 | 26/26 |
| 2 | 15520 | 11:33:23.670 / 11:56:03.904 | 1360.235 | 49 | 1 / 0 | 350,830,592 | 334.5781250 | 0 | 1056 / 0 | 26/26 |

| Outer | Inner 1 s | Inner 2 s | Reported inner job peak MiB | Live 20-file matches | Stdout SHA-256 prefix |
| --- | --- | --- | --- | --- | --- |
| 1 | 466.0 | 367.4 | 303.36 | 2 | `a537cf0f25b2b735` |
| 2 | 439.0 | 499.1 | 302.82 | 2 | `a57673185ec94e70` |

Outer 2 started only after outer 1 drained. Neither job reported a job-limit termination. Both printed `ALL_OFFLINE_CHECKS_PASSED!`. The two invocations each performed two internal full-wipe regenerations, comparing four PNGs, four CSV exports, metrics and both verdicts. I also observed 4/4 short-lived inner trees with all 20 expected files simultaneously byte-identical to their sealed counterparts (one pipeline source, eight inputs, eleven regenerated products). The other six paths in each full tree are the four documents, verifier and manifest. My final independent raw-byte comparison gave **Sealed = Cold 1 = Cold 2 for 26/26 files**. Both verifiers confirmed 11/11 product equality for each inner reconstruction.

Cold here means new directories and recomputation from the inputs. No operating-system cache flush, firewall isolation or exclusive use of the machine is assumed. The independent analysis ran outside these jobs. Elapsed times describe these runs only.

## 2. R7-1 | A master flux can enter the fit without any counterpart

[README lines 29 to 33](bundle_p2_v7/README.md#L29) and [RED_TEAM_AUDIT lines 18 to 32](bundle_p2_v7/RED_TEAM_AUDIT.md#L18) correctly give end-to-end cryptographic custody to the external `SHA256SUMS.txt` pin. They also claim zero orphaned quality or flux payloads across the master and supplement. The [acquisition contract](bundle_p2_v7/data/acquisition_provenance.json#L5375) specifies empty X-ray flux, rate and flag cells for unmatched parents. This gives a testable one-way implication for each of the four named catalogs. A populated master response requires a corresponding name, separation and real match. Some named sources legitimately lack a flux.

The [orphan loop](bundle_p2_v7/reproduce_all.py#L314) examines only `sup[pcol]`. The [master check](bundle_p2_v7/reproduce_all.py#L366) rejects negative values and separately compares CSC. [Real membership](bundle_p2_v7/reproduce_all.py#L592) uses the name for these four catalogs. Blank names, blank separations and no real candidate are mutually consistent even with a new positive master response. [Feature construction](bundle_p2_v7/reproduce_all.py#L912) takes its logarithm. The [sample mask](bundle_p2_v7/reproduce_all.py#L1418) and [observatory loop](bundle_p2_v7/reproduce_all.py#L2522) then admit the row without requiring the name. This is locally decidable from the eight inputs.

### 2.1 One-cell tests

For each separate trial I put `1e-12` in one empty M cell, left both counterpart names and the separation empty, left C untouched and refreshed only `P.parent_catalog.frozen_master_sha256`. I preserved all other inflated bytes, called the actual validator and ran the affected V7 observatory fit, including five folds, on both inputs. All three calls returned normally. Each altered copy failed the external check with rc 2 and empty stdout. Here `D31 = BIC(M1) - BIC(M3)` and `z31` summarizes the paired out-of-fold squared loss difference.

| New response without a real match | tid | N before / after | D31 before / after | z31 before / after |
|---|---:|---:|---:|---:|
| `fx_erass` West | 1 | 1377 / 1378 | 217.692955 / 217.176091 | 6.250477 / 6.033167 |
| `fx_2sxps` East | 133 | 805 / 806 | 172.202369 / 173.150784 | 6.359885 / 6.427133 |
| `fx_xmm` | 1 | 262 / 263 | 52.258643 / 51.915354 | 3.320347 / 3.930820 |

The first altered M has SHA-256 `ce87d99d2efce72104279ec9c3f8c0f2caa8e5036f94f840ba10cd387b4226e8`. The corresponding P has `3704c379714cb5c9fc07be92d2b9a99adadb6894ffe5d999fa9fd4001c236a8d`. I also observed acceptance of unmatched `er_p1` and `sx_rate_sb` individually. An unmatched `fx_csc` alone was caught by the paired CSC mask.

### 2.2 Preserving N, flux distribution and the machine label

In a fresh copy I moved `4.07282037e-14` from tid 8 (4FGL J1435.9-8348) to tid 1 (4FGL J1354.1-8750) in M.`fx_erass`. Only two cells in the inflated table changed, with identical total length. All names, flags, positions, separations, candidate records and the distribution of measured flux values stayed fixed. Only P's local master hash was refreshed. The rejection expected for tid 1 is independent of how missing flux on a matched row is treated.

I ran the full numerical pipeline on that disposable tree with `python -B -W error::RuntimeWarning reproduce_all.py --skip-plots`. This additional experiment was deliberately unpinned and excluded from the two cold jobs. It exited 0 with empty stderr and reported `CERTIFIED_MEASUREMENT_CROSSOVER_LAW`, 8/8. The newly recorded input digest matched the altered M. Both runs reported 7,286 fits, 21,858 starts and zero final failures.

| Quantity | Sealed | Two-cell transfer |
|---|---:|---:|
| West availability | 1377/1619 | 1377/1619 |
| West availability z | 3.190030 | 3.067064 |
| West positive-flux N | 1377 | 1377 |
| Low / high M3 slopes | +0.517702 / -1.437299 | +0.516850 / -1.435859 |
| D31 | 217.692955 | 217.369933 |
| BIC(bilinear) minus BIC(M3) | 75.464237 | 75.530200 |
| Out-of-fold z31 | 6.250477 | 6.247780 |
| Out-of-fold rows / columns / samples | 8502 / 21 / 10 | 8502 / 21 / 10 |

I independently refit the altered West sample and obtained D31 = 217.3699330. Exactly one out-of-fold key left, `(eRASS1_West, 8)`, and one entered, `(eRASS1_West, 1)`. The compressed out-of-fold SHA-256 changed from `a1a943c0242937cfcd81c7c3baa728f796bc47c81dd8321f4e27972916c81d39` to `b7571ab93ead18058fe4b4ffe8e82edca4aa24ca93bc7ad203dad0784536870b`. The external check failed before computation on P and afterward on `VERDICT.json`. No altered tree was resealed. The small change in slopes supports measurement stability under this test. The changed membership falsifies the validation guarantee.

### 2.3 Tested minimal reproducer

Run with CPython 3.12 and `-B` from the root of a disposable V7 copy. This creates a fresh data tree and exercises only the direct guard. I got M `eac5901632169b975c5ee1c22956007ae8584f5c70e5d84054b3b2d8bf1f83cf` and P `f6ef180acf1db96e7d9eacb5fe6b4a84b63faccff4a21bcd2108b420e843cacf` followed by `unexpected normal return`. A corrected validator should raise a field-specific `ValueError`.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import csv, gzip, hashlib, io, shutil
import reproduce_all as release

def sha(b):
    return hashlib.sha256(b).hexdigest().encode()

with TemporaryDirectory(dir=".") as scratch:
    d = Path(scratch) / "data"
    shutil.copytree("data", d)
    f = d / "fermi_17decade_master_raw.csv.gz"
    p = d / "acquisition_provenance.json"
    old = f.read_bytes()
    lines = gzip.decompress(old).splitlines(keepends=True)
    header = next(csv.reader([lines[0].decode()]))
    col = header.index("fx_erass")
    flux = "4.07282037e-14"
    for tid, before, after in [(8, flux, ""), (1, "", flux)]:
        row = next(csv.reader([lines[tid+1].decode()]))
        assert row[header.index("tid")] == str(tid) and row[col] == before
        if tid == 1:
            assert not row[header.index("er_name")] and not row[header.index("sep_er")]
        row[col] = after
        buf = io.StringIO(newline="")
        csv.writer(buf, lineterminator="\r\n").writerow(row)
        lines[tid+1] = buf.getvalue().encode()
    new = gzip.compress(b"".join(lines), mtime=0)
    body = p.read_bytes()
    assert body.count(sha(old)) == 1
    f.write_bytes(new)
    p.write_bytes(body.replace(sha(old), sha(new)))
    print(sha(new).decode(), sha(p.read_bytes()).decode())
    release.validate_frozen_inputs(str(d))
    print("unexpected normal return")
```

## 3. Independent audit of the sealed joins

I parsed all five tables with a separate CSV reader, used decimal arithmetic for the angular comparisons, indexed by catalog, mode and integer tid, and derived nearest sets from C. I recovered 3,602 distinct LAT IDs in K order and the 1,201 tids divisible by three. K has SHA-256 `9e56da889391093781e9e7b7b45ca54553bd147808d18d894e5ea203712cc496`. All 21,495 candidate keys were unique, nonempty, trimmed and in radius. There were 20,310 real, 634 east and 551 west **pairs**. Counts below are distinct parents per catalog and mode. The last column is the largest absolute master minus nearest-candidate separation in arcseconds.

| Catalog | Cut in arcsec | Real | Multiple | East | West | Maximum gap |
|---|---:|---:|---:|---:|---:|---:|
| eRASS1 | 15 | 1447 | 0 | 8 | 8 | 4.99440e-7 |
| Swift 2SXPS | 10 | 1643 | 3 | 7 | 5 | 4.99948e-7 |
| 5XMM DR15 | 7 | 278 | 0 | 3 | 1 | 4.98674e-7 |
| Chandra CSC 2.2 | 5 | 261 | 58 | 2 | 2 | 4.98078e-7 |
| ROSAT 2RXS | 25 | 1303 | 1 | 1 | 2 | 4.99607e-7 |
| Swift BAT 157m | 10 | 114 | 1 | 0 | 0 | 4.67649e-7 |
| NVSS | 15 | 2975 | 3 | 6 | 15 | 4.99669e-7 |
| SUMSS | 15 | 731 | 3 | 2 | 7 | 4.99840e-7 |
| LoTSS DR3 | 10 | 1800 | 170 | 30 | 31 | 5.00319e-7 |
| Milliquas v8 | 5 | 2620 | 1 | 0 | 3 | 4.99672e-7 |
| AllWISE | 5.1 | 3440 | 30 | 426 | 363 | 0.000123295089 |
| Gaia DR3 | 3 | 3227 | 118 | 124 | 104 | 0.000143894594 |

* I found exact parent-mask agreement and 19,839 real separation comparisons. The largest of the ten spherical gaps is at LoTSS tid 2764. Both larger tangent-plane versus spherical gaps occur at tid 3599. All are inside the applicable tolerances. I checked consistency with the archived separations. C does not supply independent sky positions for a new astrometric solution.
* I matched 13,513 stored IDs from the nine ID-bearing catalogs to actual minima. NVSS, SUMSS and Milliquas use presence and separation here. BAT tid 612 has two real candidates at 0.000000 arcsec. The stored `SWIFT J0428.8-3805` is a valid member alongside `SWIFT J0428.6-3788`. The archive alone does not resolve that tie.
* M and X agree literally in 4 x 3,602 name cells, including all 3,629 populated entries. Both CSC flux columns agree literally in all 242 populated cases and on the blank mask. I found zero orphaned X payloads and zero orphaned analysis responses in M, including the eRASS1 and Swift bands. Four named Swift rows lack a full flux and 19 named CSC rows lack the broadband flux. Requiring a flux for every name would reject valid rows.
* The five AllWISE sets for W1, separation, designation, valid `ph_qual` and real membership coincide at 3,440. In 3.0, 5.0 and 5.1 arcsec order the real/east/west parent triples are 3386/151/135, 3439/415/349 and 3440/426/363. On stride three they are 1121/40/46, 1142/123/127 and 1143/126/131. All six chains are strictly nested as sets. Gaia's stride triple is 1067/46/32.
* I regenerated the 59 east and 74 west nearest records for the ten other catalogs, including parent label, match label, separation and multiplicity. I also recomputed the counts, ID lists, mirrored summaries, percentages and denominators in P and Q. All agreed. The recipe serialization reproduces `76a52170852a05e6e021bf4c14d86ed5c1dfbc63e875b00a774788c88559739f`. I count 14 queries including the parent query and 102 mapping keys with 103 destinations. One maps to two destinations. This binds the recorded recipes without executing live archive queries.

## 4. Direct attack on the R6 repairs

I imported byte-checked copies of `reproduce_all.py` from V6 and V7. For each direct test I started with a fresh copy of the eight files, applied the indicated change, called `validate_frozen_inputs(str(data_dir))` and recorded the actual exception class and traceback. I checked the eight files after return or exception. For an edited M, X, A or C I updated only its corresponding `P.parent_catalog.frozen_*_sha256` and, for C, `Q.archived_candidate_table_sha256`. A synchronized challenge also changes the explicitly described receipt values. I never changed the compiled K hash, canonical recipe hash, manifests or external pins. This separates semantic failures from stale local digests.

### 4.1 Results for the named failures

The pristine control, level-1 recompression with identical inflated C and whitespace-only reformatting of all three input JSONs passed both functions. All 27 negative rows below raised **exactly `ValueError` in V7**. The first 26 returned normally on V6, the last raised `TypeError` there. This includes R6's extra 2/666 impact check outside its 120-case table. Numeric paths under P use `recipes` for `catalog_recipes_and_verified_controls` and `subset` for `deterministic_control_subset_1201`. In Q, `stride` means `deterministic_stride3_1201_check`. Lines follow the V7 call path to the raise. The last column identifies the matching embedded test by number in section 5.

| # | Change | ValueError lines | T4c |
| --- | --- | --- | --- |
| 1 | `X all six sx_* fields, 2 with 7` | 329 | 24 |
| 2 | `X all six sx_* fields, 2 with 666` | 329 | 25 |
| 3 | `X sx_name alone, 2 with 7` | 329 | outside |
| 4 | `X er_name[tid 2] = "bad"` | 329 | 26 |
| 5 | `X sx_name[tid 2] = "bad"` | 329 | 27 |
| 6 | `X xmm_name[tid 9] = "bad"` | 329 | 28 |
| 7 | `X csc_name[tid 58] = "bad"` | 329 | 29 |
| 8 | `A tid 1 delete J135303.49-875108.1, keep AABC` | 348 | 31 |
| 9 | `C eRASS1 real tid 2, 1.322631 to 14.875000` | 610 | 32 |
| 10 | `C Swift east J123058.0+122335 tid 2093 to 2093.0` | 489 > 257 | 33 |
| 11 | `P.subset.subset_tids[0] = false` | 537 > 231 | 34 |
| 12 | `Q.ROSAT_2RXS.n_east_120arcsec_parents = true` | 655 > 220 | 36 |
| 13 | `Q.AllWISE.max_real_sep_arcsec_spherical = "NaN"` | 695 > 244 | 37 |
| 14 | `P.recipes.AllWISE.full3602_n_real_le_5p1.multi = 30.0` | 733 > 240 > 220 | 39 |
| 15 | `P.recipes.Gaia_DR3.full3602_n_real_le_3p0.parents = 3227.0` | 786 > 240 > 220 | 40 |
| 16 | `P.recipes.AllWISE.full3602_n_real_le_3p0.multi = false` | 733 > 240 > 220 | outside |
| 17 | `P.recipes.ROSAT_2RXS.n_east_pairs = true` | 670 > 220 | outside |
| 18 | `P.subset.subset_tids[1] = 3.0` | 537 > 231 | 35 |
| 19 | `P.subset.allwise_le_3p0_east_tids[0] = 3.0` | 755 > 231 | outside |
| 20 | `Q.eRASS1.n_real_multi_candidate_parents = false` | 654 > 220 | outside |
| 21 | `Q.AllWISE.stride.le_3p0_arcsec.n_real_parents = 1121.0` | 747 > 220 | outside |
| 22 | `Q.Gaia_DR3.n_real_parents = 3227.0` | 775 > 220 | outside |
| 23 | `Q.sample_ledger.stype_counts.bcu = 1323.0` | 388 > 240 > 220 | 41 |
| 24 | `Q.ROSAT_2RXS.east_matched_tids[0] = 2246.0` | 659 > 231 | 42 |
| 25 | `Q.AllWISE.max_real_sep_arcsec_stored_tangent = "NaN"` | 700 > 244 | outside |
| 26 | `Q.AllWISE.median_sep_arcsec_stored_tangent = "NaN"` | 705 > 244 | outside |
| 27 | `Q.AllWISE.max_real_sep_arcsec_spherical = null` | 695 > 244 | 38 |

The six `sx_*` columns are the name, two detection flags, two rate flags and `sx_detect_flag`. I moved them together while preserving both tids. The changed X digest for 2/666 was `652c2c36ead7f79df6aeb0363c3c880e2b8e983c4176a0637dfc8858a80130fc`. The four single-token JSON hashes matched [R6 lines 171 to 174](ASTRA_R6_HUNT_MULTIWAVE_AUDIT.md#L171) exactly. Tid 2's `sep_er` is 1.3226309303314732 arcsec. Its mutated 14.875000 arcsec remains below the catalog cut, so rejection tests the new cross-table comparison. The `1121.0` witness belongs to AllWISE's 3.0 arcsec stride field. I also put `1121.0` and `1067.0` separately into Gaia's stride real-parent field. Both raised `ValueError` at 799 then 220, including the numerically equal value.

### 4.2 Coverage beyond the 27

| Direct V7 series | Calls | Returned as expected | ValueError | Other |
|---|---:|---:|---:|---:|
| Three controls, 27 R6 cases, 13 isolated supplement orphans, 46 extensions | 89 | 3 | 86 | 0 |
| Separation, labels, presence, radius and invalid distances | 111 | 24 | 87 | 0 |
| Five V5, 18 R5-1, 116 query or mapping edits, 65 adjacent cases | 204 | 0 | 204 | 0 |
| Total for these series | 404 | 27 | 377 | 0 |

* Clearing each X name alone failed at 324. Clearing the corresponding name in both M and X while retaining payloads failed at 337. For a separate, clean test of that branch I inserted one real value at otherwise unmatched tid 0 for each of the 2 eRASS1, 5 Swift, 1 XMM and 5 CSC supplement fields. All 13 reached 337. Deleting the populated CSC broadband value and setting it to `8.1e-12` failed at 378 and 381.
* A borrowed WISE designation failed the nearest check at 636. `AZQX` and `ABC` failed at 354. Blank quality, quality without a match, missing W1 and missing `sep_wise` failed at 348. For the three AllWISE numerical summaries, null, false, zero, quoted numbers and quoted `"NaN"` all failed. I separately rejected true, null and quoted `"NaN"` in the eRASS1 radius and three percentage fields.
* `0.0` as the first tid of M, X and A reached 305, 306 and 307 then 257. On K the SHA-256 comparison at 267 fires **before** its regex at 273. The candidate `2093.0` reached 489 then 257. Across all five tables 35 additional probes using leading zeros, leading plus, exponent, fullwidth digit, trailing space, NUL with a decimal suffix and fractional spellings all raised `ValueError`. K's syntax path on altered bytes is thus supported by inspection only.
* On every catalog I chose a single-neighbor real match away from the cuts. I placed its candidate at the master distance plus and minus 0.999 and 1.001 times the tolerance. For the ten spherical catalogs the tolerance is `1e-5` arcsec. For AllWISE and Gaia it is `2e-4`. All 24 inside calls passed and all 24 outside calls failed at 610. Removing or displacing one master distance in each catalog failed 24/24. Negative, infinite and unparseable master distances in three representative columns failed 9/9. I also set the exact decimal differences to the nominal inclusive boundary on both sides for all 12 catalogs. The [binary float comparison](bundle_p2_v7/reproduce_all.py#L609) admitted 10/24 and rejected 14/24. For example, 1.3226409303314732 minus the tid 2 eRASS1 master value is exactly 0.0000100000000000 in decimal and failed. Both AllWISE boundary cases failed and both Gaia cases passed. This last-bit issue has no effect on the sealed gaps. Specify the arithmetic or compare decimal tokens if exact inclusivity is required.
* One candidate per catalog at its ceiling plus 0.000001 arcsec failed 12/12. Nine nearest-label and nine stored-ID changes failed. I also synchronized C and P for the east 2RXS distance at 250.000000 and 25.000001 arcsec, and tried raising both radius declarations as well. I exercised detail-only edits, a blank master Swift name, duplicate keys at equal and unequal separation, appending the 2093 row, blank or padded labels, negative, missing or infinite distances, tid 3602, fractional 2093.2 and moving the second Swift neighbor ahead of the first.
* I collapsed each of the two consecutive AllWISE radius increments for real, east and west, on both full and stride-only populations. I regenerated affected pairs, masks, real master distances, lists, mirrors, ratios and maxima. For example, I moved stride east tids 903, 2820 and 3384 to 4.998 arcsec. In the corresponding stride-only real test a non-stride parent preserved the full increment. Six full failures reached 759 and six stride-only failures reached 761.
* I ran 27 separate denominator, population and detail typing tests and seven changes to origin, stride, filter, shift, service, mapping and selection text. Separate one-at-a-time alterations of every query and every mapping key's destination reached the recipe guard at 472 in 116/116 cases. These are independently constructed tests of the variants described in [R6 section 5.1](ASTRA_R6_HUNT_MULTIWAVE_AUDIT.md#L139). The counts here describe calls and include repeated controls across series. R6 did not supply all 120 altered directories.

In the 404 above plus the 77 challenges in section 5.2, I also ran the actual `--verify-pin <V7 digest> --check-manifest` on 254 complete copies. One untouched tree passed. **253/253 changed copies**, including both semantic re-encodings, returned 2 with zero stdout bytes and a manifest diagnostic. The 111 distance-series and 116 individual recipe tests used data-only trees. They are excluded from this pin count.

## 5. Execution of T4c and the limits of the written contract

### 5.1 What ran

The two outer runs reported T4c success. Separately, I extracted the literal `tf_script` from the AST of [verify_offline.py](bundle_p2_v7/verify_offline.py#L904), SHA-256 `34547d0266fc17bcaf38c4b7cf275f89851953e8fb2a84ca23c8ff2014e7f6f9`. The UTF-8 script hash was `cb1768adbdb3d81cd13f9e09a8dec641fff439f6972eb007028fc79dba8971b2`. I executed the unchanged script in a separate scratch copy with a recording wrapper around the original function. It captured inputs, called the real function and re-raised its exceptions. I checked the parsed CSV and type-sensitive JSON differences, local references and distinct temporary paths. I inspected the actual calls independently of the verifier's printed counters.

There were 46 distinct temporary trees, all subsequently removed. One was T4's negative flux control, which raised at 369. Then `ctrl_untouched`, `ctrl_recomp_cand` and `ctrl_reformat_json` all returned normally with equivalent content. The verifier reformats P and Q. My separate control also reformats G. Every remaining tree contained its intended semantic change and raised exactly `ValueError`. The table gives the actual line paths for probes 1 to 5 from V5, 6 to 23 from R5-1 and 24 to 42 from R6-1.

| # | T4c probe | Lines | # | T4c probe | Lines |
| --- | --- | --- | --- | --- | --- |
| 1 | `bad_id_sha` | 271 | 22 | `bad_rxs_map` | 472 |
| 2 | `empty_aw30_tids` | 755 > 226 | 23 | `bad_parent_sql` | 403 |
| 3 | `bad_stride3_denom` | 747 > 220 | 24 | `xsup_swap_sx_2_7` | 329 |
| 4 | `bad_erass1_adql` | 438 | 25 | `xsup_swap_sx_2_666` | 329 |
| 5 | `swap_tid_map` | 267 | 26 | `xsup_bad_er_name` | 329 |
| 6 | `aw_n_parents_1` | 686 > 220 | 27 | `xsup_bad_sx_name` | 329 |
| 7 | `aw_stride_n_subset_1` | 689 > 220 | 28 | `xsup_bad_xmm_name` | 329 |
| 8 | `ga_n_parents_1` | 771 > 220 | 29 | `xsup_bad_csc_name` | 329 |
| 9 | `ga_stride_n_subset_1` | 798 > 220 | 30 | `xsup_orphan_sx_flag` | 324 |
| 10 | `prov_n_subset_1` | 536 > 220 | 31 | `wise_clear_desig_tid1` | 348 |
| 11 | `prov_aw51_multi_0` | 733 > 240 > 220 | 32 | `erass_sep_mismatch_tid2` | 610 |
| 12 | `prov_ga_parents_1` | 786 > 240 > 220 | 33 | `cand_tid_decimal_2093p0` | 489 > 257 |
| 13 | `sx_east_ncand_999` | 677 > 576 > 220 | 34 | `json_subset_tids0_false` | 537 > 231 |
| 14 | `rxs_sep_250` | 589 | 35 | `json_subset_tids1_float` | 537 > 231 |
| 15 | `rxs_name_bad` | 677 > 579 | 36 | `json_rxs_east_true` | 655 > 220 |
| 16 | `sx_transfer_2093_182` | 677 > 576 > 220 | 37 | `json_aw_sph_nan_str` | 695 > 244 |
| 17 | `sx_dup_2093` | 503 | 38 | `json_aw_sph_null` | 695 > 244 |
| 18 | `bad_origin_dec` | 407 | 39 | `json_aw51_multi_float` | 733 > 240 > 220 |
| 19 | `bad_stride_rule_2` | 417 | 40 | `json_ga_parents_float` | 786 > 240 > 220 |
| 20 | `bad_er_col_wrong` | 472 | 41 | `json_ledger_bcu_float` | 388 > 240 > 220 |
| 21 | `drop_rxs_south` | 433 | 42 | `json_rxs_etid0_float` | 659 > 231 |

Thus **3/3 positive and 42/42 negative** is correct. The [README's reference to all R6 witnesses](bundle_p2_v7/README.md#L56) is too broad. The 19 added probes correspond to 18 of the 27 individual failures in section 4.1 and an additional missing-name case. The nine marked outside were separately tested here. In probe 30 only `X.sx_name` at tid 2 is cleared. That tests mask disagreement at 324. It cannot reach the orphan test at 337. Deleting the latter check would leave that particular probe green.

### 5.2 Additional challenges and exception contract

The following 77 calls are separate from the 404 and the embedded script. They produced 39 `ValueError` exceptions, 16 normal returns, 10 `AttributeError`, 6 `KeyError`, 3 `OverflowError` and 3 `TypeError`. They include the 35 CSV spelling tests summarized in section 4.2. The remaining outcomes have different implications.

1. **Accepted orphan responses.** Five of six M tests passed as detailed in section 2. A further three trials outside the 77 inserted `0.0` into the same empty eRASS1, Swift and XMM cells. All three passed. A measured zero can affect availability even when logarithmic fits exclude it.
2. **CSC equality.** The [comparison at 380](bundle_p2_v7/reproduce_all.py#L380) uses `np.allclose` with relative tolerance `1e-5` and zero absolute tolerance. At tid 58 M and X both read `5.973966081066452e-12`. Substituting `5.974e-12`, `5.97399e-12` or `5.973966081066453e-12` in X alone passed. The first is about 5.68 parts per million above the master. In four additional trials `5.97402581e-12` and `5.97390635e-12` passed, while `5.97402583e-12` and `5.97390633e-12` failed at 381. This is a relative comparison. The stated exact value guarantee fails even on well-formed numbers.
3. **Normalized identifiers.** A leading space on each of the four X names separately and a trailing space on the WISE designation passed. [Lines 325 and 326](bundle_p2_v7/reproduce_all.py#L325) and [line 628](bundle_p2_v7/reproduce_all.py#L628) strip whitespace. C labels are required to arrive trimmed. In three extra BAT trials I moved only the stored-name candidate at tid 612 away from the zero tie. An offset of `5e-10` arcsec passed, while `2e-9` and `1e-6` failed at 636. This recovers the `1e-9` near-minimum allowance. These conventions are reasonable if documented. Ten further trials rejected the four literal bad X names and six malformed WISE tokens, including `bad`.
4. **Exception type.** These are new witnesses beyond the R6 list. Rejection by an unhandled exception stops execution but violates the [promised error interface](bundle_p2_v7/README.md#L30). The first two cases below affect the expressly bound recipe. The third concerns a secondary reference check. All three valid JSON edits raised **`TypeError`**.

| Isolated edit | First failing operation | Altered file SHA-256 |
|---|---|---|
| P `recipes.ROSAT_2RXS.adql_queries[0] = null` | [432](bundle_p2_v7/reproduce_all.py#L432), containment test before element type check | `316f4a164efb3bf16f50e67909be5383eaf33b116a6f9b794bd265bfaf2f0471` |
| P `recipes.eRASS1.table = true` | [436](bundle_p2_v7/reproduce_all.py#L436), boolean searched in string | `2a296b25b88663a4bf630542aedf58e65a35ea4d22fb1b1aaf58c596dd04cd79` |
| G `prior_art_references_r2[0].ref = null` | [833](bundle_p2_v7/reproduce_all.py#L833), containment in null | `b8f38333224c08d9e7ee6171a96cac89524aace3ac775d144d17b48e3c740ce9` |

* **Finite numbers.** Replacing Q `AllWISE.max_real_sep_arcsec_spherical` with the JSON integer 1 followed by 309 zeros produced `OverflowError` at [243](bundle_p2_v7/reproduce_all.py#L243) via 695. The altered Q digest was `e0f0ed6475738ae30bcd6fa62d265441abb6cfbb7f04e396afbfd75691650b5b`. P `recipes.ROSAT_2RXS.east_matches[0].sep_arcsec` and Q `AllWISE.full3602_by_radius.le_3p0_arcsec.east_over_real_pct` failed identically via 577 and 729. The error arises converting the integer for `math.isfinite`. An exponential literal `1e400` and the quoted finite value `"5.036828"` in the spherical summary both yielded the expected `ValueError`.
* **Objects and columns.** Ten mistyped objects hit `.get` or `.keys` too early. These were Q `sample_ledger`, P `parent_catalog`, its `tid_assignment_contract`, Q `AllWISE.stride`, P `subset`, P `recipes`, Q `eRASS1`, Q's AllWISE full 3.0 block, Q `Gaia_DR3` and G's first R5 submission. The respective lines were 268, 270, 270, 413, 412, 421, 648, 721, 410 and 824. Deleting any one of the four X name columns or either A value column raised `KeyError`.
* **Limits of local knowledge.** Exchanging Swift flags while retaining both valid names, or substituting a legal but different WISE quality code, passed. A valid-looking value may require the original archive or the external pin to authenticate. G's first `mentions_2sxps = false` passed while `mentions_4lac = false` failed at 825. These scope observations carry no independent veto.

### 5.3 Systematic numeric leaf sweep

I enumerated every numeric scalar in the three sealed input JSONs, including every individual list position. I tested one mutation per path in its own fresh copy, converting each integer to its numerically equal float and each float to null. The 5,003 calls in this sweep are accounted separately and repeat some paths from the named suite. This is exhaustive for these transformations on the frozen documents only.

| Input | Integer to float | Float to null | ValueError | Returned normally |
| --- | --- | --- | --- | --- |
| P | 4292 | 147 | 4438 | 1 |
| Q | 282 | 67 | 349 | 0 |
| G | 215 | 0 | 23 | 192 |
| Total | 4789 | 214 | 4810 | 193 |

Every Q path and all but one P path rejected the chosen edit. This includes all 2,564 numeric positions within P's twelve catalog recipes and all 1,201 individual subset tids. P's [ancillary 4LAC count](bundle_p2_v7/data/acquisition_provenance.json#L16) accepted `3383.0` for `3383`. A separate complete-copy repeat with altered P `3ee4d1329dda61cbc9abc8ede12133bd3e8ab7b1da3fd4a6bb9a6a9ba2d8220c` failed external pin verification. This field is outside the twelve candidate archives. In G, the 23 rejections arose from the keyword count, submission count, 20 per-submission 4FGL and 4LAC counts and one Zenodo count at [814 to 828](bundle_p2_v7/reproduce_all.py#L814). The other 192 include HTTP statuses, identifiers, years and unchecked counts. Requiring semantic validation of every bibliographic number is unnecessary. The accurate claim is strict checks on the specified fields. The external pin binds every byte to the release. It cannot certify the truth of an upstream measurement.

For reconciliation, the extra tests outside the 481 and 5,003 calls are 24 exact decimal boundaries, three BAT tie cases, four CSC tolerance probes, three zero orphans, ten repeated name or WISE syntax probes and the 4LAC repeat. All 11 of those extra trials given complete-tree pin checks failed custody. The full direct V7 test matrix therefore contains 5,529 calls, with 5,254 exact `ValueError` exceptions, 253 normal returns including positive controls and 22 other exceptions. The instrumented T4 script, V6 controls, dedicated impact refits and verifier replays are separate experiments.

## 6. Independent statistical and physical assessment

### 6.1 What the fitted law measures

I reconstructed the analysis from the CSV cells with a numerical implementation that did not import the release's fit, feature or classification routines. The Gaia parallax or proper-motion veto removed 18 of 3,602, leaving 3,584. Complete radio and dereddened W1 to W3 features gave 3,371, including 500 using the SUMSS fallback. Diagonalizing the covariance of the three standardized, sign-oriented low-energy coordinates gave loadings (0.566416, 0.573841, 0.591506) and a 72.6913% variance fraction. The state uses only the radio and infrared features with dust correction. X-ray responses, LAT variables and 4LAC diagnostics are excluded. Using 843 MHz as a fallback for the 1.4 GHz proxy remains an approximation. The disjoint longitude split gave 1,619 West and 1,752 East with usable state, with zero common LAT IDs in the two primary response fits.

I represented the cubic spline space by truncated powers with linear extrapolation, standardized controls, used a rank-revealing pivoted QR projection, optimized the profiled residual sum of squares with analytic gradients and L-BFGS-B, and checked the final fit by SVD. For observed fits I used 18 starts, six center fractions from 0.04 to 0.96 at each of three width fractions 0.04, 0.15 and 0.45. Centers were restricted to q05 through q95 and widths to 0.04 through 1 times that span. I recovered rank 16 for primary M1 and rank 19 plus two shape parameters for M3. I used `D31 = n ln(RSS1/RSS3) - 5 ln(n)` and `D3B = n ln(RSS_bilinear/RSS3) - 2 ln(n)`. In the equal-parameter comparison `D3A = n ln(RSS_add/RSS3)`. Positive values favor M3.

The conditional partial slope is `b_L + (b_H - b_L) expit((s - s_c)/w)` in dex per LAT photon-index unit. The midpoint `s_c` is distinct from the zero `s0 = s_c + w ln(-b_L/b_H)` for opposite signs. The table gives independent estimates, including measures that do not favor M3. The last column uses the archived folds and losses.

| Response | N | b_L | b_H | s_c | s0 | D31 | D3B | D3A | OOF residual R2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| eRASS1 West | 1377 | +0.518 | -1.437 | 0.347 | 0.161 | 217.693 | 75.464 | -15.084 | 0.222 |
| 2SXPS East | 805 | +0.853 | -1.718 | 0.515 | 0.388 | 172.202 | 43.176 | -8.287 | 0.255 |
| 2SXPS all sky | 1577 | +0.848 | -1.658 | 0.447 | 0.313 | 309.258 | 77.608 | -59.046 | 0.249 |
| 5XMM DR15 | 262 | +1.135 | -1.681 | 0.861 | 0.784 | 52.259 | 19.452 | +6.349 | 0.287 |
| Chandra CSC 2.2 | 231 | +0.650 | -1.708 | 1.220 | 0.844 | 25.705 | 3.491 | +7.755 | 0.127 |
| ROSAT 2RXS rate | 1200 | +0.341 | -0.986 | 0.667 | 0.352 | 104.186 | 15.400 | +20.452 | 0.161 |
| Swift BAT 157m | 111 | +0.689 | +5.024 | 2.174 | none | -13.980 | -3.937 | +5.018 | -0.123 |
| Luminosity West | 967 | +0.615 | -1.445 | 0.616 | 0.399 | 159.026 | 43.555 | -7.601 | 0.305 |
| Luminosity East | 680 | +0.904 | -1.609 | 0.506 | 0.399 | 162.098 | 23.518 | +20.622 | 0.294 |
| Luminosity Swift all sky | 1292 | +0.929 | -1.656 | 0.527 | 0.390 | 297.508 | 54.312 | +3.358 | 0.292 |

The two pooled linear slopes of -0.345 and -0.182 hide opposite projected tails. Both primary M3 widths landed on the lower bound (0.181709 and 0.181465). BAT is at the upper center bound and its large high-state coefficient is weakly constrained. BAT provides no BIC support for the reversal and cannot establish a high-energy cutoff. The sealed optimizer reports one retry and no final failures across 7,286 fits. [REPORT section 3](bundle_p2_v7/REPORT.md#L69) distinguishes termination from global optimality. My West IR-detection-only refinement below independently exhibits the issue. I do not interpret BIC differences as calibrated odds in this boundary problem, where the shape is unidentified under a zero interaction.

### 6.2 Conditioning, leverage and the strongest rival

With separate direct linear fits within `s < -0.1` and `s > 0.8` and HC3 standard errors I obtained

| Support | Low state N, slope +/- SE | High state N, slope +/- SE | All-state D31 |
|---|---|---|---:|
| West full | 658, +0.498 +/- 0.068 | 501, -1.280 +/- 0.129 | 217.693 |
| East full | 370, +0.693 +/- 0.113 | 328, -1.434 +/- 0.144 | 172.202 |
| West, 1.9 < Gamma < 2.4 | 281, -0.182 +/- 0.184 | 273, -1.032 +/- 0.326 | -21.807 |
| East, 1.9 < Gamma < 2.4 | 202, +0.236 +/- 0.282 | 169, -1.322 +/- 0.378 | 2.409 |

The East low-tail maximum leverage is 0.999057 at tid 2025. Deleting it gives +0.682717 +/- 0.111591, with maximum leverage 0.7980. The sign persists. The larger identification problem is correlation between state and photon index, -0.703 West and -0.742 East. The low/high index medians are 2.435/1.930 and 2.378/1.912. Restricting to the common window removes convincing low-tail evidence. A curve in photon index alone can project onto different slopes across these distributions.

The rank-21 additive nonlinear index model has lower BIC on both full primaries. Its five-fold RMS is 0.43453 and 0.44709 dex versus 0.43465 and 0.45400 for M3. The loss z for M3 against additive is -0.021 and -0.915. Adding M3 interactions to additive gains +19.108 BIC units West and loses 5.989 East. The boosted tree also has lower RMS on both, 0.40529 and 0.44377. The data support a useful fitted summary without establishing a uniquely predictive interaction.

I recovered 212 state rows with at least one reported W1 to W3 upper limit, including 75 and 32 in the primaries. The baseline uses their point entries. Relearning the state on 3,158 `^[ABC]{3}` rows gives 1,302 West and 772 East, opposite slopes and D31 = 230.260 and 184.977. My West solution slightly improves the sealed 230.210, consistent with the disclosed local-fit qualification. D3A becomes +9.715 and +3.514. Combined versus additive gains +33.989 and +4.222. Under the stricter 1,653-parent cut (clean flags, point source, WISE separation at most 1 arcsec and W3 S/N at least 3), D31 is +101.017 and +67.870 on 673 and 409 rows. D3A changes to -8.638 and +11.233. Selection changes the comparison to the strong rival.

### 6.3 Paired energy shifts and a new no-interaction challenge

I used the same sources within each pair. The primary Swift comparison is 2 to 10 versus 0.3 to 1 keV count rate. The primary eRASS1 comparison is 2 to 5 versus 0.2 to 0.5 keV. I repeated 200 paired draws per contrast with the release's fixed design and random stream, then 200 per detection-only contrast resampling the 3,158 parents, restandardizing and relearning PCA, reselecting pairs and rebuilding spline knots. The latter used seed 20261227. Resampled fits used eight independent starts. Values here are my own, with small solver-dependent differences in dispersion. Intervals are empirical 2.5% and 97.5% quantiles.

| Contrast | N | Hard minus soft s_c | Shift in s0 | Bootstrap SD | Interval for shift in s_c | Nonpositive / 200 |
|---|---:|---:|---:|---:|---|---:|
| Swift HB minus SB | 1554 | +0.249586 | +0.234258 | 0.07366 | [0.09020, 0.34938] | 0 |
| Swift East only | 790 | +0.119238 | +0.151127 | 0.07947 | [0.03416, 0.35759] | 0 |
| eRASS1 p4 minus p1 | 992 | +0.366353 | +0.409091 | 0.15007 | [0.12185, 0.68364] | 0 |
| eRASS1 p3 minus p1 | 1222 | +0.077430 | +0.079286 | 0.06553 | [-0.03402, 0.22621] | 14 |
| IR detections and both Swift rate flags 1 | 1274 | +0.270923 | +0.267283 | 0.08567 | [0.10987, 0.41079] | 0 |
| IR detections and both eRASS1 likelihoods at least 6 | 444 | +0.292299 | +0.306957 | 0.25308 | [0.04767, 0.57191] | 2 |

The primary center pairs were 0.336555 to 0.586141 and 0.292281 to 0.658634. All 200 draws per row had valid slope zeros. In the last row the range was -2.109 to +2.122. The central percentiles alone understate the tail instability. The p3 comparison and varying response bands preclude a general monotone energy sequence.

**Independent challenge.** I tested whether two nonlinear additive means with no state interaction can nevertheless yield these fitted shifts. On the fixed primary paired designs, I fit the five-knot cubic index alternative to each band separately. For each source I multiplied both band residuals by the same random sign after dividing by `sqrt(1 - h_ii)` from the additive design. I added these residuals to the fitted means and refit both M3 curves with 18 starts. I used NumPy `default_rng(2026122707)`, 400 draws Swift followed by 400 eRASS1, in tid order. The common sign keeps the two-band residual products paired.

| Pair | D3A soft / hard | Shift from additive means alone | Draws with shift at least observed | Both bands show opposite fitted tails |
|---|---|---:|---:|---:|
| Swift | -32.73 / -57.80 | +0.18685 | 121/400 | 400/400 |
| eRASS1 | -28.74 / -51.29 | +0.28940 | 135/400 | 400/400 |

This result is compatible with the positive paired bootstrap. Resampling the data measures stability of the projection. The second experiment asks how often a competing conditional mean generates a similar projection. The latter is a diagnostic conditional on observed covariates, fitted residuals and assumed sign symmetry. In particular Swift's maximum leverage is 0.98661. These frequencies are not calibrated global p-values. They argue against identifying the shift with a physical switch.

### 6.4 Prediction, transfer, selection and nulls

* I reconstructed the 8,502 unique (sample, tid) rows, 2,490 distinct IDs, names, targets, 21 columns, five folds per sample and all 68,016 losses. Recomputing squared losses from rounded cells gave maximum absolute error `3.93e-8` or less. All recomputed RMS, residual R2 and paired z comparisons agreed with metrics within `5.29e-7`. I retrained all eight predictors on both primaries, recovering exported predictions within `5.62e-8` dex. The seven observatory comparison rows match the metrics.
* The baseline PCA uses parent covariates and the release centers LAT predictors over each sample. As a sensitivity test I learned the state, centering and knots on the training rows alone in each of the same five shuffled folds (seed 42). West and East residual R2 became 0.22126 and 0.25771, with z31 = 6.240 and 6.343. Against additive the z values remained -0.047 and -0.809. The main advantage over linear projection survives. Fold loss z values reuse fitted models and are descriptive.
* I recomputed all eight transfers. West to East and the reverse yielded raw residual R2 = 0.17372 and 0.16075, z31 = 4.018 and 2.765. The reverse clears 2.5 and falls short of 3. Its recentered z of 3.747 uses target outcomes. The raw z values against additive are only 0.337 and 1.052. East XMM and the NVSS to SUMSS-only tests gave raw residual R2 = 0.24052 and 0.30203. The target perturbation test recovered zero change in training coefficients and unadjusted predictions.
* I integrated the stated flat cosmology by quadrature to rebuild luminosities. Distance terms, incomplete redshifts and the assumed band corrections limit interpretation. Five-fold logistic availability gains in bits per source were 0.01862 West (1377/1619, z = 3.190), 0.03782 ROSAT (1200/3371, z = 6.238) and 0.00512 East (806/1752, z = 1.162). Tid 3149 contributes a measured zero to East availability and drops from its positive-flux fit. Availability combines exposure, targeting and detection. A source-specific censored likelihood was not fitted.
* I reran the West conditional permutation (200), selection, absorption and heavy-flare simulations (100 each) with independent numerical fits. Their maximum D31 values were -3.3243, -17.9543, -17.7374 and -6.5277. In 100 bilinear worlds all 100 flipped and exceeded D31 of 10, none reached D3B of 25. In 100 additive nonlinear worlds per primary all 100 flipped and exceeded D31 of 10 on each side. One draw per side cleared its whole primary gate. None reached either observed BIC contrast or beat the generating additive model by BIC. The 0/500 result is conditional on the four specified families. It cannot calibrate the search over model choices.
* I recovered 742 overlapping West and all-sky Swift rows. Their robust residual correlation is 0.688, so a summed score divided by `sqrt(2)` is not an independent Gaussian significance. The six same-sign dual outliers above 2.5 in order are tids 166, 1183, 2722, 824, 485 and 315. The first three survive 3. Tid 2722 has WISE `AAUU`. I reproduced both sigmoid scores for the 1,167 BCU rows and the 706 low, 73 intermediate and 388 high rankings. These are empirical ranks with no calibrated mechanism probabilities.

## 7. Machine decision and independent grade

Both [root](bundle_p2_v7/VERDICT.json) and [output](bundle_p2_v7/outputs/VERDICT.json) verdicts have SHA-256 `4750439ff36970290f5626a7258eb016d3b5faf0fb54c0c9a4628ee3d0de408c`. The serialized [classifier](bundle_p2_v7/reproduce_all.py#L1664) result matched them byte for byte. I checked the exact eight gate names and types, `revision`, `gates_total` and `gates_passed` as integers equal to 8, `accepted_discovery` as boolean true, `published_or_pushed` as boolean false, the hunt ID, schema, domain, grade and offline caps. The machine status on the given bytes is `CERTIFIED_MEASUREMENT_CROSSOVER_LAW`.

I independently evaluated the eight predicates against the metrics and cross-checked their inputs as described above.

| Gate | Boolean | Decisive measurements |
|---|---|---|
| G1 West | `true` | +0.518 to -1.437, D31 217.69, D3B 75.46, z31 6.25 |
| G2 disjoint East | `true` | +0.853 to -1.718, D31 172.20, D3B 43.18, z31 6.36 |
| G3 other surveys and BAT | `true` | XMM, CSC, ROSAT clear sign and D31 cuts. BAT D31 -13.98 with both coefficients positive. |
| G4 transfers | `true` | Both raw directions, the required recentered reverse, XMM and radio split pass their actual thresholds. Both leakage differences are 0. |
| G5 paired shifts | `true` | +0.24959 and +0.36635, each with 0/200 nonpositive |
| G6 luminosities and availability | `true` | Both luminosity fits clear D31 80 and R2 0.20. West and ROSAT clear the log-loss cuts. East availability is outside this predicate. |
| G7 declared mocks | `true` | 0/500 above 10, maximum -3.3243 |
| G8 four sensitivity tests | `true` | D31 129.11 clean joint, 124.26 with 4LAC, 160.65 with LoTSS on all-sky Swift, 166.12 with the single West radio-to-W1 proxy |

I replaced each boolean with integer 1 individually in both verdicts. The verifier's hygiene function rejected all eight and five additional type substitutions to revision, totals, acceptance and publication. I separately crossed one decision boundary per gate in a metrics copy. Each test lost precisely that gate and the full certified status. The raw reverse z boundary passed at 2.5 and failed at 2.499999. Either leakage statistic at `5e-324` disqualified the classification. The embedded permutation and forced-linear experiments returned `C · E1 · [NULL]`, East corruption `B · E1 · [PHYS]` and the leakage injection `DISQUALIFIED_TARGET_LEAKAGE`. The gates measure the stated numerical predicates. Section 2 demonstrates why they cannot substitute for validating source identities.

### Grade and falsifiers

I reviewed [Gate V0](bundle_p2_v7/GATE_V0_REPORT.md#L7) and G. The 2026-12-27 05:20:03 UTC SkyDex snapshot records a 4,277-byte index with digest `10863663b2c3cc31caa75a46639fb0055ea5cd3ecf51ecc489a914923cd8decd`, ten distinct submission URLs and body digests, ten HTTP 200 statuses and zero recorded mentions of 4FGL or 4LAC. The NEOWISE study shares 2SXPS, with 15 mentions, and targets another outcome. The [prior-work section](bundle_p2_v7/GATE_V0_REPORT.md#L25) credits the blazar sequence, infrared diagnostics, XRT work and Haemmerich et al. on BlazEr1. I audited frozen receipts. I did not repeat the live TAP queries or literature search and cannot establish worldwide priority, present-day listing contents or an external replication from this package.

**The phrase I grade is this.** On the specified, selected, versioned populations under the stated controls, the between-source projection of log X-ray response has positive low-state and negative high-state fitted partial slopes with respect to the LAT photon index in the two disjoint primaries. The fitted sigmoid centers increase from the soft to hard endpoints in both specified paired comparisons. Reversing a primary sign or obtaining a nonpositive primary shift on independent reconstruction of those same masks would falsify the corresponding part. Failure to generalize would bound transportability.

[Scale v1.0](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L25) supports A for a reusable quantitative measurement worth separate study. [TIC 146909530](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L133) is a useful A calibration for a measured reversal with an open mechanism. I apply the [PHYS criterion](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L49) because the result under test is the dependence of a spectral relation on state and energy. The source list defines where that test applies. I am grading neither a population frequency nor a software method. The disjoint samples, complementary instruments, competing fits, controls, documented selection and independent recovery on sealed bytes support [E2](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L39) for that phrase. The validation defect concerns altered inputs. I directly tested the disputed invariant on the sealed ones. The grade proposed by the authors was visible to me. This is one independent internal review and carries no separate [cross-family vote](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L233).

I find no demonstrated change of reference comparable to the [S example](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L119). An untouched instrument, epoch or sky test with frozen calibration, selection and uncertainty, showing material common-loss improvement over nonlinear rivals, would change that assessment. E3 needs external recovery or qualifying acceptance. A decisive physical interpretation additionally needs response-aware, preferably contemporaneous spectra or a prospective physical prediction with alternatives excluded. The surveys combine non-simultaneous measurements, different bandpasses, targeting, flux thresholds, LAT flux and index covariance and mixed populations. Neither a within-source transition nor an inverse-Compton to synchrotron switch follows. Those hypotheses remain E1.

## 8. Required disposition

Keep all seven releases sealed. The exact R6 examples are repaired. **R7-1 blocks final sign-off** because a normal return still permits an orphaned response to enter the fitted sample under the published cross-table contract. No withdrawal of the measured projection is warranted.

1. In a successor, require each populated X-ray analysis response, rate, band or quality field in either table to have the intended counterpart. Check this before feature construction. Preserve legitimately missing measurements on named rows and distinguish a measured zero from absence. Add the one-cell and equal-N transfers, verify membership by tid and exercise line 337 with both names already blank.
2. Enforce the advertised CSC value equality on finite parsed values or specify and justify the actual tolerance. State the name normalization, nearest-tie and separation boundary conventions. Include tests on both sides of each documented tolerance.
3. Validate object, column, list element and string types before access or containment. Convert unrepresentable summary values to field-specific `ValueError` failures. Name the subset of metadata checked semantically. Keep external manifest verification mandatory for byte custody.
4. Retain the three controls and 42 probes. Include the nine outside variants, malformed recipes and numeric overflow witnesses. Recheck the 16 immutable science files, all gates and both outer jobs against a new external pin.

I rechecked all seven pins at close. The opening and closing snapshots agreed for all 165 protected files (156 payloads, seven manifests, R6 and the Scale) on paths, lengths, last-write times and hashes. The sole deliverable is this new report. No original bundle was modified, sealed, published or pushed by this review.

VERDICT: ASTRA_NEEDS_FIX
