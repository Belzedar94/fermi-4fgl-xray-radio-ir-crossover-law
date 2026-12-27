A · E2 · [PHYS]

# ASTRA_R10 FINAL | Independent P2 verification of the multiwavelength galaxy hunt

2026-12-27 UTC | SkyDex `/hunt: multiwavelength-galaxy-connections` | [V10](bundle_p2_v10/README.md) | machine revision 11 | [Scale v1.0](../../../DISCOVERY_CLASSIFICATION_SCALE.md)

**Certify the restricted measurement.** I close [R9-1a, R9-1b and the three requirements of R9 section 7](ASTRA_R9_HUNT_MULTIWAVE_AUDIT.md#L535). On the pinned selections, the fitted partial slope of log X-ray flux against the LAT photon index changes sign from the low to the high radio/IR score tail in two source-disjoint samples. The fitted sigmoid center rises between the soft and hard endpoints on each full paired mask. Both results survive an independent reconstruction.

**Keep the mechanism at E1.** A model with a curved index term and no state interaction wins the full-sample BIC comparison in both hemispheres. It also reproduces opposite fitted slopes in 200/200 additional simulations. In a separate paired test it reaches both observed center shifts together in 52/500 draws. These are serious obstacles to identifying a change of radiation mechanism. They leave the numerical projection testable and useful.

| Decision point | Independent result |
|---|---|
| [Identity and continuity](#11-custody-ledger) | 10/10 external pins, 231/231 payloads. All 16 specified files equal in all 15 pairs of releases V5 through V10. |
| [Final consecutive `--all` calls](#13-outer-windows-job-objects) | Attempts 5 and 6 passed at 333.180 and 333.801 MiB. Both rc 0, 0 B stderr, 26/26 files equal. Four earlier failures are included in section 1.3. |
| [R9-1a](#21-r9-1a-signed-zero-and-all-populated-values) | 58/58 numeric columns verified independently. All nine pristine signed zeros preserved. All three lossy integer spellings rejected at each of three precisions. |
| [R9-1b](#22-r9-1b-two-parser-boundaries) | All requested M, X and C boundaries pass. Both readers preserve the limit and translate parser faults with the original cause. |
| [R9 section 7 item 3](#41-exact-arithmetic) | Four exact CSV angle tests and exact CSC equality distinguished from P/Q floating receipts. Both R9 shifted witnesses reproduced. Two minor qualifications on units and diagnostics in section 4. |
| [Executed regression suite](#3-did-t4c-actually-execute-the-promised-tests) | V9 prefixes 9/9 and 97/97. V10 returns 13/13 controls and rejects 107/107 distinct probes with concrete `ValueError`. |
| [Machine outcome](#71-executable-certificate) | `CERTIFIED_MEASUREMENT_CROSSOVER_LAW`, 8/8 strict boolean gates, `published_or_pushed=false`. No new release blocker. |

## 1. Identity, original bytes and scope of replay

I took the ten digests from the commission, independent of the copies' own inventories. I read [R9](ASTRA_R9_HUNT_MULTIWAVE_AUDIT.md), the [README](bundle_p2_v10/README.md), [REPORT](bundle_p2_v10/REPORT.md), [RED_TEAM_AUDIT](bundle_p2_v10/RED_TEAM_AUDIT.md), [GATE_V0_REPORT](bundle_p2_v10/GATE_V0_REPORT.md), [VERDICT](bundle_p2_v10/VERDICT.json), [pipeline](bundle_p2_v10/reproduce_all.py), [verifier](bundle_p2_v10/verify_offline.py) and the Scale. R9 SHA-256 was `4ddc54616e2296ccdc5fd1c4c9f9c26beb1628ae7d4d38a278946c240c4db35a`. Scale SHA-256 was `c79286623db6390bcee5782d64dca4ed37467eef103cbe3e8ac14c76f09d2ed9`.

### 1.1 Custody ledger

| V | Payloads | Bytes incl. manifest | Plain | Gzip | JSON | Manifest SHA-256, external = computed |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 18 | 4558895 | 14 | 1 | 5 | `7802d4f173cc1951668a9bb2d8a6032f0d4c4d96e1cc637004d84229e0a88fd8` |
| 2 | 20 | 4610003 | 15 | 2 | 5 | `a0dfa8aa1d213967b990f704b58cb0a17a5060fa4dde8766d27fcec26e43e3da` |
| 3 | 21 | 5488017 | 15 | 3 | 5 | `87a392e58dc2c804c4b15f18d9ecb305140591397ae8eca0861b028fef609ed7` |
| 4 | 22 | 5589881 | 16 | 3 | 6 | `93b632b8a20486cb4b2800c93888c00b5b1654833758344c632274b396f7ed09` |
| 5 | 25 | 6255936 | 17 | 5 | 6 | `6d4f77560fa1cd07c127ee5bdf964808ce7b47c0b33b742e47e35f788b619d5e` |
| 6 | 25 | 6276856 | 17 | 5 | 6 | `bb61fde08967823254e885fa38c03d36023ef4a6ff3853ff2cad50f4993b4403` |
| 7 | 25 | 6299851 | 17 | 5 | 6 | `dc6b96a5d108f259786d313eb01812d55059f5b5eb46f93c6f2da6d24341fd2b` |
| 8 | 25 | 6330501 | 17 | 5 | 6 | `2b86168925b274a7bae5f627fca478649945d6e1b111707860e7be11eb54330a` |
| 9 | 25 | 6342515 | 17 | 5 | 6 | `0dc7dd9f149044cc52d6e259b3365ffad857f7cea6340f98767253b83fbd81aa` |
| 10 | 25 | 6351971 | 17 | 5 | 6 | `141e0492b9243c7e8f844b1954ddeb4a281f11e59e56dd38ad62d9e8b2f234e6` |

I hashed each manifest before interpreting it, required two-space SHA-256 entries with relative path components, rejected dot traversal, duplicate or case-colliding paths and reparse points, and compared the full tree to the manifest plus itself. Every release had exactly `data`, `figures` and `outputs` as directories, zero cache directories, zero unexpected files and zero missing entries.

Plain counts include manifests. I strictly decoded UTF-8 after decompressing every `.csv.gz`. Across 162 plain and 39 inflated streams (63,818,612 bytes), I found zero U+2013 and zero U+2014, including a second scan of decoded JSON keys and strings. V10 alone contributed 22 text streams and 7,520,377 decoded bytes. All 57 JSON files passed strict parsing, including all six in V10 (P, Q, G, both verdicts and `verified_metrics.json`). I rejected nonstandard numeric constants under [RFC 8259 section 6](https://www.rfc-editor.org/rfc/rfc8259#section-6), and additionally required unique object keys, finite converted numbers and UTF-8 encodable strings.

### 1.2 What stayed fixed

Direct byte comparisons covered 8/8 data files, 4/4 PNGs and 4/4 numerical exports for each of the 15 distinct V5 through V10 pairs. That gives 240/240 equalities, including 80/80 against V10. I included compressed bytes and PNG metadata. I decoded the plates at 3780 x 2760, 4140 x 1440, 4200 x 1740 and 3960 x 2760 pixels. Their V5 title is intentional in [pipeline line 48](bundle_p2_v10/reproduce_all.py#L48). Appendix A gives the individual hashes.

Separately, I recovered identical bytes for both verdicts after replacing only their integer `revision` fields, and for metrics after replacing only the `pipeline_version` field. Those three files have version-specific bytes. Of 31 top-level pipeline functions, 27 had identical Python syntax trees throughout V5 through V10. The four others were `validate_frozen_inputs`, `classify_scale_v1`, `run_pipeline` and `main`. I checked the V9 to V10 change outside validation for revision, version and execution-path changes and independently refit the science below.

### 1.3 Outer Windows Job Objects

I used the project environment on 64-bit Windows 10 build 19045 with CPython 3.12.0, NumPy 2.3.5, pandas 3.1.2, SciPy 1.18.0, scikit-learn 1.9.1, Matplotlib 3.10.8 and pywin32 312. The project launcher `.venv/Scripts/python.exe` had SHA-256 `d55736b9f3d6b4ca7985b82db8ce11edfa09994cf93ce31c6b506543b74f32eb` and the base interpreter `42ac541168e97dedb9aabd8be335539fc41c682e414b9e8d137b164fb68683b0`. Each measured root ran this command in a fresh verified copy under `D:/tmp_astra_hunt_multiwave_r10/`.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin 141e0492b9243c7e8f844b1954ddeb4a281f11e59e56dd38ad62d9e8b2f234e6
```

Each attempt received empty, separate temp, profile, app-data, XDG and Matplotlib directories, a cleared `PYTHONPATH`, no user site or bytecode, UTF-8 mode, hash seed 0, OMP and MKL also at one thread, loopback discard proxies and an empty proxy bypass list. Cold here means clean application inputs, build directories and caches. Windows file pages can stay resident. The poisoned proxies are a safeguard, with no claim of kernel network isolation. I kept external provenance research separate from the verifier.

I implemented the following outer monitor independently of the bundled one. The [accounting counters](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_accounting_information) and [extended job memory peak](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information) come from the live outer handle. The limit is 419,430,400 bytes. I imposed no memory cap that could hide a high-water mark.

1. Create a fresh GUID-named Win32 Job Object. Check zero prior processes and zero limit flags. Attach independent binary output and error files to the child, with NUL input.
2. Launch with `CREATE_SUSPENDED | CREATE_NO_WINDOW`. Call `AssignProcessToJobObject` before any child code runs. Require `IsProcessInJob`, active count 1 and `ResumeThread` previous count 1.
3. Wait for the root handle and read its exit code. Keep polling `JobObjectBasicAccountingInformation.ActiveProcesses` through zero. Query `JobObjectExtendedLimitInformation.PeakJobMemoryUsed` before closing the job. Convert by dividing by 1,048,576. The measurement covers the verifier and descendants. My observing parent is outside the job.
4. Check the two streams, completion marker, original manifest membership, all hashes and actual bytes. Start the next attempt only after drainage and comparison. Compare each of the final 26 paths directly across sealed, Cold 1 and Cold 2.

| Try | PID | Start UTC | Drained UTC | Wall s | Total / active | rc | Out B | Err B | Peak B | Peak MiB | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 37240 | 20:40:44.442 | 20:44:22.708 | 218.265 | 10/0 | 1 | 344 | 1915 | 330907648 | 315.57812 | fail |
| 2 | 20292 | 20:44:23.238 | 20:45:35.777 | 72.539 | 10/0 | 1 | 344 | 1915 | 330113024 | 314.82031 | fail |
| 3 | 13140 | 20:45:36.411 | 20:46:00.119 | 23.708 | 10/0 | 1 | 344 | 1914 | 327819264 | 312.63281 | fail |
| 4 | 16720 | 20:46:00.525 | 20:46:17.191 | 16.665 | 10/0 | 1 | 344 | 1653 | 328138752 | 312.93750 | fail |
| 5 | 2728 | 20:49:58.164 | 21:08:48.937 | 1130.768 | 49/0 | 0 | 1058 | 0 | 349364224 | 333.17969 | pass |
| 6 | 4372 | 21:08:57.532 | 21:29:43.441 | 1245.901 | 49/0 | 0 | 1058 | 0 | 350015488 | 333.80078 | pass |

| Try | Outer stdout SHA-256 | Inner build times, s | Largest inner job peak, MiB |
| --- | --- | --- | --- |
| 5 | `32ab567c035fa4160b667dd41bd3d2e031bb411d5708045963ef1efecf7c56e9` | 418.9 / 357.5 | 302.57 |
| 6 | `c1b83d1abcb902ea1f606e3fa9188bae03f82fdc092480ea2240727123d3ca37` | 440.0 / 401.4 | 303.12 |

Cold 1 is attempt 5 and Cold 2 is attempt 6. The second launch followed job drainage by 8.595 s. The larger outer peak left 66.199 MiB of headroom under the required 400.0 MiB. Both stdout captures ended with `ALL_OFFLINE_CHECKS_PASSED!`. I confirmed `Sealed == Cold 1 == Cold 2` for 26/26 files. Timings are part of stdout, so its digest is logged separately from payload identity.

**Two different equality checks matter.** Each outer working copy contained 26 files, all rechecked after use. Each `--all` also created two new inner builds. Only the eight inputs and pipeline were seeded. All four PNGs, four CSV-family outputs, two verdicts and the metrics were built afresh. From outside the job I opened transient files read-only with sharing for read, write and delete, accepted only correct sizes and bytes, and observed all 20/20 files in each of the 4 inner builds of the passing attempts before cleanup. The remaining six files are the four documents, verifier and manifest. They belong to the outer 26-file check. Thus I verified both the full trees and what the pipeline actually rebuilds.

**Failure record.** I excluded a short manifest-only smoke test. Attempts 1 to 4 each failed during the first inner reconstruction. The [verifier](bundle_p2_v10/verify_offline.py#L781) surfaced NumPy allocation errors in the variable-projection calculation at [line 1651](bundle_p2_v10/reproduce_all.py#L1651) (via line 138 on attempt 3), requesting about 4.57, 5.81, 2.55 and 4.65 MiB respectively. All four stopped with the sealed copies intact. The small allocations and the host's available commit margin (about 23.93 MiB at 20:46:16.854 UTC just before attempt 4 exited) are consistent with host pressure. They do not prove a unique cause. The outer peak and the system-wide remaining commit are different quantities. I waited for sustained headroom, with no edits to release code, command or ceiling. The table retains failures so the successful pair cannot be read as a first-try reliability claim.

An early ancillary trace also ran out of memory in its T1 prelude, before T4c. A shifted-distance trial was interrupted during post-call hashing. I reran the trace as described in section 3 and completed the interrupted and outstanding shifted trials from clean copies. Only completed, checked trials enter the totals.

## 2. Direct hostile validation of the R9 witnesses

I treated the external pin and the standalone semantics as separate claims. I used the V10 validator from a verified scratch copy. Each direct trial copied the eight original data files into a new temporary directory. M is the master, X the X-ray supplement, A the AllWISE supplement, K the key map and C the candidate archive. P, Q and G are the acquisition, purity and Gate V0 JSON files. Row indices here start at zero and exclude the header.

For a mutation I read the selected record with `csv.reader`, checked the original token and row identity, wrote the altered record with `csv.writer` and its original line ending, and left the other records intact. I used gzip level 1, `mtime=0`. I replaced the old file digest in P and Q, checking occurrence counts before and after. The replacement counts (P,Q) were (1,0) for M, X and A, (1,1) for C and (3,2) for K. I left pinned code and manifest untouched. I rehashed all eight inputs before and after `validate_frozen_inputs(str(data_dir))`, required unchanged parser limits, captured tracebacks and checked the intended failure site or message. This defeats the trivial explanation that an old receipt hash rejected every edit.

In the following ledger **V** means `type(exc) is ValueError`, never a subclass. **C** in an outcome means V with `type(exc.__cause__) is csv.Error`, matching context and explicit cause chaining. Successful controls actually returned their frames. The last line is a separate fault-injection experiment. Adding the 54 Q trials in [section 4.2](#42-where-binary64-remains-observable) to the direct subtotal gives 462 cases, 165 returns and 297 concrete rejections. The standalone reproducer in Appendix C repeats a subset.

| Series | Calls | Returned | Concrete V | Of V, chained CSV |
| --- | --- | --- | --- | --- |
| direct | 47 | 21 | 26 | 11 |
| low | 27 | 9 | 18 | 9 |
| angular | 213 | 102 | 111 | 0 |
| shifted | 36 | 18 | 18 | 0 |
| scope | 85 | 6 | 79 | 1 |
| Direct subtotal | 408 | 156 | 252 | 21 |
| inject | 58 | 0 | 58 | 0 |

### 2.1 R9-1a. Signed zero and all populated values

**Closed.** At [lines 702 to 738](bundle_p2_v10/reproduce_all.py#L702) the validator checks the numeric dtype, the complete presence mask and finiteness. It selects populated positions in the same order, makes each side contiguous binary64 and views both as `np.uint64`. For equal masks the selection is a bijection from populated row positions to packed positions. Equal 64-bit words there imply equal binary64 encodings at each populated position, including sign at zero. On inequality, indexing the populated row list by the first packed mismatch gives the original tid. This argument concerns the binary64 representation of `float(raw)`. Decimal spellings can alias that value. Missing positions carry a mask, with no promise about NaN payloads.

I used an independent reference, `struct.pack(">d", float(token)).hex()`, against each returned value. At decimal precisions 7, 28 and 80 I reconciled the three returned frames by ordered tid and raw cell, including all 327,782 positions (3,602 rows across 70, 18 and 3 columns respectively). Across 208,916 numeric positions, 123,279 were populated and 85,637 blank. All populated words agreed, with zero nonfinite conversions and zero missing-mask discrepancies.

| Frame | Loaded numerics | Populated | Strictly positive | Zeros, either sign | Negative zeros |
|---|---:|---:|---:|---:|---:|
| M | 54 | 119902 | 103962 | 7750 | 9 |
| X | 4 | 3377 | 2925 | 452 | 0 |

All nine were `-0.0` with word `8000000000000000`. Their tids were `z_mq` 1936, `gaia_pmra` 650 and 1394, and `gaia_pmdec` 109, 906, 1703, 1883, 2561 and 3364. I compared finite `safe_log10` membership with strictly positive raw decimals for every one of the 58 columns, including all 13 production X-ray checks. Positive logs matched scalar `math.log10` within relative or absolute tolerance `1e-14`. The three extra raw M fields `er_p5`, `sx_rate_fb` and `fx_rxs` and the C separation are outside the 58-column pandas handoff.

I changed only M `analysis_flags` at tid 0, `4FGL J0908.5-8751`, originally `0`. For rejected trials I independently reread the edited column with pandas to identify the inferred type and bits. The table gives raw and pandas binary64 words in hex. Each row represents three trials.

| Token | dtype | Raw | pandas | At precision 7, 28, 80 |
|---|---|---|---|---|
| `-0` | int64 | `8000000000000000` | `0000000000000000` | V, V, V |
| `-00` | int64 | `8000000000000000` | `0000000000000000` | V, V, V |
| `-00000` | int64 | `8000000000000000` | `0000000000000000` | V, V, V |
| `-0.0` | float64 | `8000000000000000` | `8000000000000000` | return x3 |
| `-0e0` | float64 | `8000000000000000` | `8000000000000000` | return x3 |
| `+0` | int64 | `0000000000000000` | `0000000000000000` | return x3 |

All nine rejections reached [line 728](bundle_p2_v10/reproduce_all.py#L728) with this diagnostic.

```text
Lossless handoff IEEE-754 binary64 bit divergence in master.analysis_flags at tid=0: raw_bits=0x8000000000000000 != pandas_bits=0x0000000000000000
```

The other R9 `-0` witnesses, M `ext_flg` at tid 1 and `fx_2sxps` at tid 3149, returned with the negative sign intact at all three precisions. Every accepting zero trial also passed the full frame comparison.

**Independent coverage challenge.** In a separate process I intercepted the pandas return in memory on pristine data, changed the last populated value of one column at a time to the next binary64 toward positive infinity and restored the reader after each call. Every column, 54 M and 4 X, produced V naming the expected column, original tid and both exact words. This tests that each guard actually fires. The injected frames are separate from the direct file edits and all cold runs.

### 2.2 R9-1b. Two parser boundaries

**Closed.** The default `csv.field_size_limit()` was 131072. The pipeline has no setter. The embedded T4c program reads the limit three times without an argument. Both [the shared reader](bundle_p2_v10/reproduce_all.py#L393) and [the streamed master reader](bundle_p2_v10/reproduce_all.py#L496) enclose the header and each next-record fetch in handlers. End of iteration stays separate. Each `csv.Error` is chained via `raise ValueError(...) from exc` before control leaves the reader. A field that reaches the numeric parser faces the distinct [256-character rule](bundle_p2_v10/reproduce_all.py#L346).

I used `original.zfill(n)`, so the value stays constant. C row 0 is 5XMM_DR15 east, tid 82. In this table **V** alone is a direct length rejection with no CSV cause and **C** retains the parser cause.

| Field | Original | 256 | 257 | 131072 | 131073 | Numeric path / parser path |
|---|---|---|---|---|---|---|
| M `fx_erass` tid 8 | `4.07282037e-14` | return | V | V | C | 562 > 347 / 527 |
| X `b_flux_bb_ap` tid 58 | `5.973966081066452e-12` | return | V | V | C | 631 > 347 / 592 > 414 |
| C `sep_arcsec` row 0 | `6.623303` | return | V | V | C | 888 > 347 / 866 > 414 |

At 131073 each cause was `field larger than field limit (131072)` and each outer message included the correct filename and data row 8, 58 or 0. Three zero-only 131073-character tokens followed the same paths. Overlong first header fields on M, X, A and C chained at 502 or 402 with table and header context. An overlong A designation at row 1 chained at 652 > 414. K is intercepted earlier.

In a separate subprocess I temporarily lowered the parser limit, checked it before and after each call and restored 131072 in a `finally` block after each setting. All three tables gave the same result at each entry. This covers 27 individual calls, including three actual parser failures at limit 256 on a 257-character field.

| Parser limit | Return | Numeric V | Chained C |
|---:|---|---|---|
| 256 | 256 | none | 257 |
| 257 | 256 | 257 | 258 |
| 300 | 256 | 257, 300 | 301 |

### 2.3 Cross-check against the R9 bytes

Two mutations independently reproduced the exact [R9 section 1](ASTRA_R9_HUNT_MULTIWAVE_AUDIT.md#L24) digest pairs.

| Edit | M SHA-256 | P SHA-256 |
|---|---|---|
| `-0` | `8649131326b916088b4615abcbf58277ae832c14277877adf9b29d8384d91633` | `077014b76c067baa20822ab0aa3bcefe9c2334b897f31d917943c275e7025e15` |
| length 131073 | `ad06924ab4ec25c33264269c46811d0f26678ee52325df443accdff18533bb90` | `cac3134020b23b30af0ee9d197e0c630cb80b7e2610ad6c21cd8fa0c8ee11956` |

Separately I ran `--check-manifest --verify-pin` with the external V10 pin on 12 fully populated altered copies, comprising the three lossy zeros at precision 28 and the nine oversized M/X/C fields. All gave rc 2 and zero stdout bytes. This control establishes byte rejection independently of the direct semantic outcomes.

## 3. Did T4c actually execute the promised tests?

**Yes.** I extracted `tf_script` by parsing both verifiers as Python, parsed the embedded programs themselves and compared the literal `pos_ctrls` and `t4c_probes` tuples in order. All names are unique in their release. The first 9 and first 97 in V10 equal the complete corresponding V9 tuples. I also compared all 97 names to the numbered [R9 negative trace](ASTRA_R9_HUNT_MULTIWAVE_AUDIT.md#L478).

| Version | Embedded characters | Embedded UTF-8 SHA-256 | Positive | Negative |
|---|---:|---|---:|---:|
| V9 | 37705 | `a042b9aa77642f27fdd67d1ad75a2cf6d53427374d0e9f2d07c407502ce5df42` | 9 | 97 |
| V10 | 42831 | `0a53f145c6f9303868053578180e5c276c0796af2dfb1ce1643c4df0920f0a5b` | 13 | 107 |

I used two complementary execution checks.

* The intact `--all` calls executed the ordinary subprocess path, including the counterfactuals and T4b. The success string alone only reports tuple lengths.
* For actual call accounting I ran the exact embedded T4 and T4c blocks with their imports and helpers in a separate interpreter per version. I left out unrelated T1 to T3 and T4b in this trace. A wrapper around each real validator recorded the directory, input bytes, decimal context, return or exception class, explicit cause and pipeline line numbers, then returned or re-raised the original result. It required eight files at entry, unchanged files on exit, a new directory per case, deletion of previous cases and no surviving case directories. V9 made 107 observed calls and V10 made 121. One in each is the earlier `neg_flux_tid2` T4 rejection. It contributes zero to T4c totals.

I fingerprinted every case by file, hashing inflated bytes for gzip streams, substituting the corresponding inflated digest for compressed digest references in JSON, and hashing the sorted filename-to-hash map. This removes gzip wrapper variability while retaining actual test contents. V9 and V10 prefix names, decimal precisions, fingerprints and outcomes all agree. There were 107 distinct V10 negative fingerprints. Each negative changed input bytes and reached the real validator. The 14 additions also passed an independent reconstruction of the edited CSV rows and JSON receipts. Their branch outcomes appear in Appendix B.

[Controls at lines 902 to 1014](bundle_p2_v10/verify_offline.py#L902) add `-0.0` with an explicit packed sign-bit assertion and the three 256-character cases. The [negative tuple](bundle_p2_v10/verify_offline.py#L1016) contains 5 + 18 + 28 + 33 + 13 + 10 tests. The last ten cover the lossy `-0` and three lengths per table. The [acceptance path](bundle_p2_v10/verify_offline.py#L1456) resets its flag per probe and checks identity of the exception class. I separately executed that guard's syntax tree with synthetic outcomes. Only concrete `ValueError` satisfied it. A subclass of `ValueError`, `csv.Error`, `TypeError`, `KeyError`, `OverflowError` and a normal return all failed the harness. The real trace establishes the correct sites and causes for the additions beyond that type test.

## 4. R9 section 7 item 3 | Exact scope and residual wording

**Closed at the requested scope.** I compared [README lines 32 to 37](bundle_p2_v10/README.md#L32), [RED_TEAM_AUDIT lines 19 to 33](bundle_p2_v10/RED_TEAM_AUDIT.md#L19) and [REPORT line 38](bundle_p2_v10/REPORT.md#L38) against executable branches and counterexamples. All three distinguish the following four CSV predicates, the separate CSC equality, the binary64 receipts, data whitespace, required header names and K's early digest guard. Some source comments around lines 858 and 1077 still say Decimal. The operands and operations under test use `fractions.Fraction`.

### 4.1 Exact arithmetic

| Predicate | Actual comparison and independent attack | Outcome |
|---|---|---|
| 1. Real matches | Absolute difference between M separation and minimum real C separation at most `1/100000` arcsec spherical or `2/10000` for AllWISE and Gaia DR3. I tested both signs at equality and one `1e-40` arcsec step outside, at precisions 7, 28 and 80. | 72 returns exactly at tolerance, 72 V outside at [1014](bundle_p2_v10/reproduce_all.py#L1014). |
| 2. Catalog ceilings | The comparison at [891](bundle_p2_v10/reproduce_all.py#L891) rejects strictly larger distances. I used each of 12 ceilings plus `1e-40` at precision 7, keeping binary64 equal to the ceiling. | 12 V at the catalog cut. |
| 3. AllWISE multiple radii | [Inclusive cuts](bundle_p2_v10/reproduce_all.py#L1109) at 51/10, 5 and 3 arcsec. The first is also the catalog ceiling. I moved east tid 3 about 3 and east tid 1 about 5 by 0 or ±`1e-40` at all three precisions. | 12 returns below or at the internal cuts, 6 V above on changed east counts. Full and stride sets nest strictly. |
| 4. Near-minimum ties | At [the counterpart check](bundle_p2_v10/reproduce_all.py#L1033), distance minus minimum at most `1/1000000000` arcsec permits a tie. I used the two Swift_BAT157m candidates at tid 612 with gaps `1e-9` plus 0 or ±`3e-34` at all three precisions. | 6 returns inside or at the bound, 3 V outside on counterpart identity. |
| CSC flux, separate from angles | [Line 643](bundle_p2_v10/reproduce_all.py#L643) checks exact M `fx_csc` against X `b_flux_bb_ap`. I changed either side separately at tid 58 and each precision. | 12 returns for equivalent forms, 18 V for genuine differences. |

Real-match fixtures below are singletons. The vectors correspond in order. I constructed perturbed tokens by integer scaling at `10^40` to avoid decimal-context rounding in the test itself.

```text
field   sep_er sep_2s sep_xmm sep_csc sep_rxs sep_bat sep_nvss sep_sumss sep_144 sep_mq sep_wise sep_gaia
tid     2      2      9       58      2       123     133      0         239     2      1        0
arcsec  15     10     7       5       25      10      15       15        10      5      5.1      3
```

For the tie I set `SWIFT J0428.6-3788` to `1e-6 + a*1e-34` and `SWIFT J0428.8-3805` to `1.001e-6 + b*1e-34` with (a,b) equal to (6,3), (3,3), (6,9). CSC accepted `5.9739660810664520e-12` and `+5.973966081066452E-012`. It rejected `5.974e-12`, `5.973966081066453e-12` and `5.97396608106645200000000001e-12`. The last case survives conversion to the same float, which makes the exact test discriminating.

### 4.2 Where binary64 remains observable

The [shifted nearest selection](bundle_p2_v10/reproduce_all.py#L971) orders exact C values but hands a float to the [P check](bundle_p2_v10/reproduce_all.py#L985). The [numeric receipt helper](bundle_p2_v10/reproduce_all.py#L324) rejects `abs(float(got) - float(expected)) > tol`. I kept P's angular numbers fixed and changed only C and its P/Q byte references. I applied both signs of `1e-5 + k*1e-40` arcsec for k = -1, 0, 1 at each precision. These are the [two R9 east controls](ASTRA_R9_HUNT_MULTIWAVE_AUDIT.md#L94).

| eRASS1 C row / tid | P token | One tested C token | Decimal position | Binary64 gap | Results across 18 |
|---|---|---|---|---|---|
| 20032 / 104 | `11.893049` | `11.8930590000000000000000000000000000000001` | outside | `9.999999999621423e-06` | 18 returns, even just outside |
| 20033 / 280 | `3.214226` | `3.2142360000000000000000000000000000000000` | equal | `1.0000000000065512e-05` | 18 V, even just inside, 1074 > 985 > 325 |

V10 chose the wording correction permitted in R9. The floating behavior persists as disclosed. On the pristine archive I compared all 133 detailed records against exact P decimal tokens and obtained maximum discrepancy zero.

I separately tested [Q's three AllWISE summaries](bundle_p2_v10/reproduce_all.py#L1091). They concern real separations. They are distinct from the east/west detail in P. Both maxima use six decimals with tolerance `1e-6`, the median uses four with `1e-4`. In another 54 direct calls beyond section 2's subtotal I perturbed the Q number alone around both tolerance endpoints by 0 or ±`1e-40` at each precision. For maxima 5.036828 and 5.036723 the floating gap was `1.000000000139778e-06` on either side, giving 36 V. For median 0.1775, the lower gap `9.999999999998899e-05` gave 9 returns, the upper gap `0.00010000000000001674` gave 9 V. Thus the results follow the implemented floating test even where exact decimals would decide differently.

### 4.3 Data cells, headers, K and diagnostic precision

* The M stream checks all 141 cells using edge stripping and reports the expected tid and column. The shared reader checks all X, A and C cells and reports a zero-based data row before key validation. Later keyed checks can identify the tid. I added a space, tab, quoted LF, U+00A0 or U+2003 on each edge separately to M `assoc_name` tid 166 and `vlbi_assoc_name` tid 3, X `csc_name` tid 58, A `allwise_designation` tid 1 and C `match_name` row 0. All 50 gave V at the whitespace check.
* [Header validation](bundle_p2_v10/reproduce_all.py#L276) requires uniqueness and the exact required labels. Both edges of each of four required labels failed. Both edges of each optional unselected M label `vlbi_assoc_name` and `ra` returned, as specified. Six duplicate-label trials in M/X/A/C failed. C also requires its exact ordered schema. The same optional M label can pass in a header while an edge space in the corresponding data fails.
* K is checked [at line 439](bundle_p2_v10/reproduce_all.py#L439) against `9e56da889391093781e9e7b7b45ca54553bd147808d18d894e5ea203712cc496` before its parser and exact header. Ten cell paddings, two header paddings, one duplicate label and a 131073-character header all hit that pin even after refreshing all five P/Q references. The sealed key order gives 3,602 parents and 1,201 stride-3 parents.

**Two wording qualifications for future documentation.** First, README line 34 and RED_TEAM_AUDIT line 24 call the default limit 131072 bytes. [CPython 3.12.0's CSV implementation](https://github.com/python/cpython/blob/v3.12.0/Modules/_csv.c#L615-L626) counts decoded characters. M `vlbi_assoc_name` at tid 3 accepted 65,537 and 131,072 repetitions of U+00E9 (131,074 and 262,144 UTF-8 bytes), then chained a parser error at 131,073 characters. For the required ASCII numeric witnesses each character occupies one byte.

Second, read the diagnostic wording as referring to available context. Headers identify the file and header, with no data row yet. Raw record faults identify the file and row. Some later semantic checks identify other evidence, such as catalog, token and ceiling at 891 or a composite key at 894, without a row number. I would remove any implication of a row number on every exception. Neither qualification changes a boundary, bypasses validation or misses R9's requirement for available parser context. This is bounded evidence about the named contract. It cannot certify every I/O failure, corrupt compression stream, arbitrary archive substitution or resource exhaustion.

## 5. Provenance and archive statistics

### 5.1 Parent and cross-identification

Outside the offline tests I obtained [the FSSC v35 FITS catalog](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/14yr_catalog/gll_psc_v35.fit) in scratch, 7,819,200 bytes. Its SHA-256 `e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6` matches P. I parsed the binary table independently using FITS headers, big-endian field offsets and an 883-byte row. Finite counterpart coordinates, absolute Galactic latitude above 10 degrees and the 11 lowercased classes in P yielded the identical set of 3,602 source names. Class, flags and spectral model agreed for every row. The two counterpart coordinates and PL index agreed after rounding the FITS values to four decimal places. Seven index uncertainties are unavailable. The master has finite serialization precision, with maximum relative energy-flux discrepancy about `4.76e-5` from FITS. R9-1a addresses handoff from the sealed CSV onwards.

A minor counting distinction affects [REPORT line 32](bundle_p2_v10/REPORT.md#L32). There are 7,195 table records. The [FSSC DR4 catalog note](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/14yr_catalog/) and [catalog paper](https://arxiv.org/abs/2307.12546) give 7,194 sources. I found both Crab Nebula PWN entries `4FGL J0534.5+2201i` and `4FGL J0534.5+2201s`. They describe two components, and both are outside this selection. The parent count stands.

My separate raw CSV census found 698,203 data cells with clean edges, unique headers and full widths. M, X, A and K have 3,602 ordered rows each with 141, 18, 3 and 2 columns. C has 21,495 five-field records and 21,495 unique (catalog, mode, tid, match name) keys. Counts by mode were 20,310 real, 634 east and 551 west. I recomputed matches with rational minima, compared the presence sets to the frozen M columns and checked all stored counterpart names available for comparison. Multiplicity below counts parents with more than one real candidate. The last two columns count shifted parents.

| Catalog | Real parents | Real pairs | Multiple | East | West |
|---|---:|---:|---:|---:|---:|
| eRASS1 | 1447 | 1447 | 0 | 8 | 8 |
| Swift 2SXPS | 1643 | 1654 | 3 | 7 | 5 |
| 5XMM DR15 | 278 | 278 | 0 | 3 | 1 |
| Chandra CSC 2.2 | 261 | 356 | 58 | 2 | 2 |
| ROSAT 2RXS | 1303 | 1304 | 1 | 1 | 2 |
| Swift BAT 157m | 114 | 115 | 1 | 0 | 0 |
| NVSS | 2975 | 2978 | 3 | 6 | 15 |
| SUMSS | 731 | 734 | 3 | 2 | 7 |
| LoTSS DR3 | 1800 | 1986 | 170 | 30 | 31 |
| Milliquas v8 | 2620 | 2621 | 1 | 0 | 3 |
| AllWISE | 3440 | 3470 | 30 | 426 | 363 |
| Gaia DR3 | 3227 | 3367 | 118 | 124 | 104 |

All 19,839 real parent-catalog incidences met tolerance. The largest spherical discrepancy was about `5.004e-7` arcsec or less, with AllWISE and Gaia tangent differences at most `0.00012330` and `0.00014390` arcsec. For the nine catalogs with a retained name or ID, all 13,513 names were at the exact minimum. I reconciled P names, counts, positions and Q tid lists for 59 detailed east and 74 west matches. At radii 3, 5 and 5.1 arcsec the full AllWISE real/east/west nested counts were 3386/151/135, 3439/415/349 and 3440/426/363. The corresponding stride counts were 1121/40/46, 1142/123/127 and 1143/126/131. The east/west asymmetry and multiple candidates limit what a single offset can say about association probabilities.

Across 45 dependent M fields and 13 X fields I found zero orphans among 39,926 and 12,647 populated cells respectively. The four shared counterpart-name columns agree. The 242 paired CSC fluxes agree exactly as fractions. Named sources can lack a measured flux (19 CSC and 4 Swift), and Swift tid 3149 has a populated zero. The AllWISE magnitude, separation, designation, valid four-character quality and real-parent presence sets all agree.

### 5.2 Provenance checks and their limit

I independently reconstructed the canonical sorted compact JSON for the parent query and rules, stride definitions, shift geometry and per-catalog service, coordinates, queries, columns and radii. Its SHA-256 was `76a52170852a05e6e021bf4c14d86ed5c1dfbc63e875b00a774788c88559739f`, matching [the contract](bundle_p2_v10/reproduce_all.py#L828). There are 14 distinct query strings without ellipses across the parent and 12 catalog recipes. There are 102 catalog mapping keys and 103 destinations because CSC `b_flux_bb_ap` feeds two fields. I did not repeat all live TAP queries or reconstruct source fluxes from event files.

I counted 4,292 integer and 147 float leaves in P, 282 and 67 in Q, and 215 integers in G. The validator targets 23 specified G counts. The remaining 192 integers, source values exchangeable within legal flag domains and other archival content still require the external byte pin. A valid digest establishes identity against the supplied reference. It cannot certify the survey's selection function, coordinate association or calibration.

The [Gate V0 ledger](bundle_p2_v10/GATE_V0_REPORT.md#L9) agrees with the archived SkyDex snapshot at 2026-12-27T05:20:03Z, 4,277 bytes, SHA-256 `10863663b2c3cc31caa75a46639fb0055ea5cd3ecf51ecc489a914923cd8decd`. Ten distinct submission URLs and body hashes recorded HTTP 200. All ten list zero 4FGL and 4LAC mentions. The NEOWISE entry lists 15 mentions of 2SXPS. These are historical receipts. I have not independently fetched those ten bodies or established current priority.

The [Fermi blazar sequence](https://arxiv.org/abs/1702.02571), [Swift and Fermi BL Lac study](https://arxiv.org/abs/2004.02968) and [BlazEr1 eROSITA work](https://arxiv.org/abs/2510.25589) already connect spectral shape, sample properties and multi-band observables. The defensible increment here is the specified fitted comparison, disjoint primary test, paired endpoints and reusable rival-loss archive. A first-ever X-ray and gamma-ray connection claim would exceed the evidence.

## 6. Independent attempts to break the measurement

I rebuilt the following analyses from the frozen CSVs without importing either release script for the statistical calculations. I used the archived metrics and outputs for comparisons. The split, model family and proposed grade were visible. This is retrospective verification. Exploratory cuts and simulations below are sensitivity tests with no new discovery threshold.

### 6.1 Selection, estimator and independent solver

The parallax and proper-motion veto removes 18 of 3,602, leaving 3,584. Complete state construction gives 3,371, split 1,619 West (Galactic longitude at least 180 degrees) and 1,752 East. The flux regressions require positive response. West eRASS1 has 1,377 and East 2SXPS has 805, with no shared tid or source name. These are associated extragalactic samples with a dominant blazar component. They include other classes.

I used the principal eigenvector of the standardized negative radio to W1 index and two negative dereddened WISE colors, oriented to positive first loading. The loadings were (0.566416, 0.573841, 0.591506), explained fraction 0.726913. No X-ray flux, LAT index or 4LAC peak enters that score. The frozen radio recipe uses the SUMSS 843 MHz fallback on 500 state rows. The score is a proxy. Variability, non-simultaneity and differences in radio frequency remain relevant.

I formed the baseline from the nine low-energy/environment columns, intercept and cubic state spline. G contains centered log GeV energy flux, photon index and log variability. M1 adds G. M3 adds G times `p = expit((s - sc)/w)`. For a log10 X-ray response the fitted partial photon-index slope is `bL + (bH - bL)*p` in dex per index unit. The coefficients bL and bH are limiting slopes. The half-change center is `sc`. The zero is `s0 = sc + w*ln(-bL/bH)` only for opposite signs. The coefficient interpretation is conditional on the specified projection and covariates.

I used an equivalent cubic truncated-power basis at the empirical knots with linear extrapolation, pivoted QR for the fixed column space, residualized least squares for the varying terms and a final SVD solve. I profiled RSS with analytic derivatives and bounded L-BFGS-B in center and width scaled by the 5th to 95th percentile span. The main search used nine equally spaced centers and two initial width fractions (0.04, 0.21), center in the percentile interval and width fraction in [0.04, 1]. I checked the residualized optimum against direct least squares. The release uses a different grid and bounded Nelder-Mead procedure. I recomputed luminosity offsets by adaptive integration with the stated flat cosmology. The luminosity test inherits the release's neutral X-ray photon index and absence of an index-dependent GeV K correction.

I define D31, D3B and D3A as BIC of M1, bilinear and additive curved-index models respectively minus BIC of M3. Positive favors M3. With n responses each equals `n ln(RSS_rival/RSS_3) - k ln(n)` for k = 5, 2 and 0. The flux M1 and M3 linear ranks were 16 and 19, and M3 adds two nonlinear parameters. The additive spline has rank 21. Corresponding luminosity ranks were 17, 20 and 22. Redundant regressors must be handled consistently.

| Refit | n | M1 slope | bL | bH | sc | w | s0 | D31 | D3B | D3A |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| eRASS1 West | 1377 | -0.345 | +0.518 | -1.437 | 0.347 | 0.182 | 0.161 | 217.693 | 75.464 | -15.084 |
| 2SXPS East | 805 | -0.182 | +0.853 | -1.718 | 0.515 | 0.181 | 0.388 | 172.202 | 43.176 | -8.287 |
| 2SXPS all | 1577 | -0.187 | +0.848 | -1.658 | 0.447 | 0.199 | 0.313 | 309.258 | 77.608 | -59.046 |
| 5XMM DR15 | 262 | +0.186 | +1.135 | -1.681 | 0.861 | 0.195 | 0.784 | 52.259 | 19.452 | 6.349 |
| CSC 2.2 | 231 | +0.015 | +0.650 | -1.708 | 1.220 | 0.389 | 0.844 | 25.705 | 3.491 | 7.755 |
| 2RXS rate | 1200 | -0.289 | +0.341 | -0.986 | 0.667 | 0.297 | 0.352 | 104.186 | 15.400 | 20.452 |
| BAT 157m | 111 | +0.654 | +0.689 | +5.024 | 2.174 | 0.193 | undefined | -13.980 | -3.937 | 5.018 |
| Luminosity West | 967 | -0.235 | +0.615 | -1.445 | 0.616 | 0.254 | 0.399 | 159.026 | 43.555 | -7.601 |
| Luminosity East | 680 | -0.158 | +0.904 | -1.609 | 0.506 | 0.185 | 0.399 | 162.098 | 23.518 | 20.622 |
| Luminosity 2SXPS all | 1292 | -0.167 | +0.929 | -1.656 | 0.527 | 0.240 | 0.389 | 297.508 | 54.311 | 3.358 |

Across these ten fits the largest absolute discrepancy from stored comparable numerical fields (ranks, n, slopes, sc, w, defined s0, M3 RSS and the three contrasts) was below `5.3e-7`. The distinction between a fit and a physical measurement matters most for BAT. Its center is at the upper boundary, with only six rows above it per the report. D31 is negative and there is no fitted zero. The large high-tail coefficient is poorly supported. A hard-X transition or its physical absence cannot be inferred there.

**Optimizer qualification.** The cold metrics report 7,286 fits, 21,858 starts, one initial failure and one retry, zero Powell fallbacks, final failures or penalized/out-of-bounds final starts. Both primary widths hit the floor (0.181709 and 0.181465). Changing the floor fraction from 0.01 to 0.04, 0.08 and 0.15 kept both signs and D31 above 146 in both samples, but moved sc from 0.337 to 0.431 West and 0.444 to 0.834 East. I independently found the local-search discrepancy already disclosed in [REPORT section 3](bundle_p2_v10/REPORT.md#L68). For the West ABC infrared subset the archived point (0.451750, 0.188354) gives D31 230.210, while (0.456895, 0.199105) gives 230.260. The improvement of 0.051 leaves the decision unchanged. Local termination gives no proof of a global optimum or a precisely measured physical width.

### 6.2 Direct tails, shared support and the strongest rival

I refit the linear controlled slope separately at s below -0.1 and above 0.8. The uncertainties use HC3 with residuals divided by one minus the hat diagonal. The lower rows restrict the LAT index to the open interval (1.9, 2.4).

| Selection | n low | Low slope ± SE | n high | High slope ± SE | D31 in selection |
|---|---:|---:|---:|---:|---:|
| West | 658 | +0.498 ± 0.068 | 501 | -1.280 ± 0.129 | 217.69 |
| East | 370 | +0.693 ± 0.113 | 328 | -1.434 ± 0.144 | 172.20 |
| West shared window, 706 rows | 281 | -0.182 ± 0.184 | 273 | -1.032 ± 0.326 | -21.81 |
| East shared window, 458 rows | 202 | +0.236 ± 0.282 | 169 | -1.322 ± 0.378 | 2.41 |

State and LAT index correlate at -0.703 and -0.742. East low-tail maximum leverage is 0.999057 at tid 2025. The common-support rows lose a precise positive low-tail estimate. This is an identification problem even with excellent numerical reproducibility.

The equal-parameter rival keeps the other G terms and replaces linear index by a cubic spline with five quantile knots. Its fitted mean has no state-index interaction. Its mean index derivatives evaluated over the observed low and high tails are already +0.255 and -1.550 West, +0.579 and -1.931 East. Different index distributions can therefore produce an apparent reversal. Adding the M3 interactions on top of that rival improves BIC by 19.108 West but worsens it by 5.989 East.

I also tried class composition as an explanation. Giving BLL, FSRQ and BCU separate intercept and G adjustments in both models reduces the incremental D31 to 62.38 West and 29.12 East. Within BLL alone the separate D31 values are -2.38 and +22.29, within BCU +20.00 and -2.10, within FSRQ -12.57 and -14.18. Only five FSRQs in each primary fall in the high tail. The pooled result cannot be assigned to every subclass. Restricting to positive reported LAT index uncertainties at most 0.10 leaves 775 and 598 rows, opposite signs and D31 of 199.35 and 170.24. Such a restriction does not propagate errors in both axes.

### 6.3 Prediction archive and transfer

I reconciled all 8,502 distinct sample/tid pairs, 2,490 distinct tids, source names, targets, 21 fields and five shuffled fold memberships for ten samples. I used the seed-42 permutation split into five parts. I recomputed all 68,016 losses as squared differences of the exported targets and eight predictions. Maximum differences were `5.0e-9` for target recovery, `3.93e-8` for losses and `5.29e-7` across 200 reconstructed aggregate comparisons. I checked the seven 47-column observatory records against metrics and regenerated all eight predictors in both primary five-fold tests, including the histogram gradient booster. Maximum primary prediction discrepancy from the export was below `5.0e-8`.

For the next table, residual R² is `1 - SSE3/SSE0`. The descriptive z statistic is the mean paired loss improvement times the square root of n divided by its sample standard deviation. Positive favors M3. I repeated with training-only PCA and centering, then with those restrictions and six 30-degree Galactic longitude blocks per hemisphere, `floor((l mod 180)/30)`. The last column counts held-out folds won over M1 and over the additive rival.

| Primary and split | R² | z31 | RMS3 | RMS additive | z vs additive | Wins vs M1 / additive |
|---|---:|---:|---:|---:|---:|---:|
| West, archive | 0.2217 | 6.250 | 0.43465 | 0.43453 | -0.021 | 5/5, 2/5 |
| East, archive | 0.2547 | 6.360 | 0.45400 | 0.44709 | -0.915 | 5/5, 1/5 |
| West, training only | 0.2213 | 6.240 | 0.43507 | 0.43480 | -0.047 | 5/5, 2/5 |
| East, training only | 0.2577 | 6.343 | 0.45217 | 0.44609 | -0.809 | 5/5, 2/5 |
| West, longitude | 0.2343 | 6.359 | 0.43446 | 0.43403 | -0.076 | 6/6, 3/6 |
| East, longitude | 0.2715 | 6.241 | 0.44511 | 0.44512 | +0.001 | 6/6, 3/6 |

For unadjusted West to East transfer I obtained R² 0.17372, z31 4.018. Reverse transfer gave 0.16075, 2.765. Allowing target-mean recentering gave 0.21292, 5.346 and 0.18376, 3.747. The latter uses target outcomes and must be labeled. Training-only PCA gave unadjusted 0.17406, 4.029 and 0.16208, 2.798. West to East 5XMM and NVSS to SUMSS-only gave unadjusted R² 0.24052 and 0.30203. Gains over a linear comparison persist. Predictive dominance over a competitive curved-index baseline does not follow. Folds share training information and instruments reuse many sources, so these z values are descriptive.

I regenerated all 1,167 BCU label assignments from the eRASS1 scores with 0.30 and 0.70 cutoffs (706 low, 73 intermediate, 388 high). Both score columns agreed to within `5.7e-7`. These are empirical ranks without independent mechanism labels. I also recovered the same-sign dual residual list on 742 common objects using median/MAD normalization. At absolute per-instrument threshold 2.5 it is 166, 1183, 2722, 824, 485, 315 in ranked order, shrinking to the first three at 3. Residual correlation is 0.688 and the standard deviation of their sum divided by square root of two is 1.427. Treating a combined rank as an independent Gaussian significance would be incorrect. Tid 2722 also has a W3 upper limit.

### 6.4 Paired endpoint shifts

I reconstructed the positive-rate masks and fit soft and hard responses on exactly the same rows within each comparison. For the first four rows I reproduced the random stream with NumPy `default_rng(42)`, accounting for the preceding 60 draws in each of seven single bands. I resampled paired row indices 200 times per comparison, keeping the design fixed within each baseline mask and using the independent solver. The interval runs between the 2.5th and 97.5th percentiles of the fitted center difference. The resampling searches used ten starts per fit in the first four rows and sixteen for the two overlap exclusions. The zero-crossing difference is given separately.

| Pair | n | Low sc | High sc | Delta sc | Delta s0 | SD of Delta sc | Percentiles | Nonpositive sc shifts |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| 2SXPS HB minus SB | 1554 | 0.3366 | 0.5861 | 0.2496 | 0.2343 | 0.0737 | [0.0902, 0.3494] | 0/200 |
| 2SXPS East only | 790 | 0.4576 | 0.5769 | 0.1192 | 0.1511 | 0.0795 | [0.0342, 0.3576] | 0/200 |
| eRASS1 p4 minus p1 | 992 | 0.2923 | 0.6586 | 0.3664 | 0.4091 | 0.1501 | [0.1218, 0.6836] | 0/200 |
| eRASS1 p3 minus p1 | 1222 | 0.2994 | 0.3768 | 0.0774 | 0.0793 | 0.0655 | [-0.0340, 0.2262] | 14/200 |
| Swift excluding overlap | 965 | 0.4683 | 0.6197 | 0.1513 | 0.1684 | 0.1025 | [0.0400, 0.4041] | 3/200 |
| eROSITA excluding overlap | 403 | 0.5016 | 0.5846 | 0.0830 | 0.2689 | 1.4600 | [-2.7077, 2.4481] | 78/200 |

The independently refitted full-sample SDs were 0.073662 and 0.150066, close to the archived 0.073728 and 0.150113. The two full endpoint samples share 589 sources, with sc shifts +0.4683 and +0.5782 on that intersection. The last two rows are my exploratory exclusions (seed 2026122710, Swift first). All 200 pairs of zeros existed in each row except the last, where 170 did. The eROSITA-only remainder has an unstable center. The disjoint hemisphere replication is strongest for the fitted signs. The two full endpoint results involve dependent samples, and the weaker intermediate-band result rules out any confident assertion of strict monotonicity at each step. Varying the width floor fraction over 0.01, 0.04, 0.08 and 0.15 left both full endpoint shifts positive throughout.

Of 3,371 state rows, 212 have at least one W1/W2/W3 U flag (75 West primary, 32 East primary). On 3,158 ABC-only parents, with the score relearned, West and East retain 1,302 and 772, D31 about 230 and 185 and D3A about +9.7 and +3.5. On the stricter joint IR cut of 1,653 parents they retain 673 and 409, D31 101.02 and 67.87. Selection changes the ranking of plausible models. Upper limits used as points in the baseline are a genuine caveat.

I repeated the [parent resampling](bundle_p2_v10/reproduce_all.py#L4130) with seed 20261227, redrawing 3,158 parents, restandardizing and refitting PCA, applying paired quality and eligibility, and recomputing knots each time. There are 1,330 pairs with both mean-rate flags equal to 1 in the full 1,554. The ABC subset with those flags gives 1,274 pairs, Delta sc +0.270923, SD 0.08567, interval [0.10987, 0.41079], 0/200 nonpositive. For eRASS1 ABC with both detection likelihoods at least 6, 444 remain, Delta sc +0.292299, SD 0.25308, interval [0.04767, 0.57191], 2/200 nonpositive. All 200 zeros exist in each comparison. The alternate Swift SD differs by about 0.00010 from the sealed 0.085771. This is a solver sensitivity, separate from the identical sealed replay.

### 6.5 Selection effects and null experiments

I repeated the five-fold catalog-availability logistic comparison, using the same penalized spline basis, C = 10, 13 trial centers from 0 to 1.2 and width 0.35. I selected the center by training loss only and computed the test log-loss gain in bits per row. The second version also trained the score, scaling and centering within folds.

| Archive | Available / eligible | Gain | z | Gain, training only | z, training only |
|---|---:|---:|---:|---:|---:|
| eRASS1 West | 1377 / 1619 | 0.018624 | 3.190 | 0.018339 | 3.097 |
| 2RXS all | 1200 / 3371 | 0.037817 | 6.238 | 0.037671 | 6.205 |
| 2SXPS East | 806 / 1752 | 0.005122 | 1.162 | 0.005138 | 1.182 |

Availability includes the Swift zero. Exposure, targeting, depth and the catalog pipeline all contribute. This analysis supplies no per-object censoring likelihood. The strict 5XMM flag-zero cut leaves 109 objects with D31 -4.90. Restricting CSC to false pileup, extent and confusion flags leaves 112 with D31 -2.49. The positive full-catalog comparisons are therefore sample-specific. The sensitivity checks used in G8 address different samples.

I reconstructed the West control generators and random schedule with a separate optimizer. The maximum D31 over 200 permutations within score deciles was -3.3243, over 100 selection mocks -17.9543, over 100 Galactic absorption proxies -17.7374, and over 100 linear heavy-flare worlds -6.5277. The declared 0/500 above 10 holds. These are conditional simulations. Treating that count as the false-discovery probability for this search would be unsound.

Three further challenges expose why the narrower wording is necessary.

1. **Bilinear truth.** All 100 smooth bilinear simulations had opposite M3 signs and D31 above 10. None reached D3B at least 25. This tests the value of comparing with the bilinear rival explicitly.
2. **Curved-index truth.** I simulated independent Gaussian errors about the fitted additive mean on each primary, with scale `sqrt(RSS/n)`, 100 trials each, seed 2026122704, West first. All 100 per side gave opposite fitted signs and D31 above 10. One per side met the complete primary threshold including the five-fold loss test. None reached the observed D31, reached the observed D3B or beat the additive model by BIC. That experiment tests a particular error model. It does not identify a unique cause.
3. **Paired additive alternative.** I fit separate additive mean surfaces to each of the four band responses on their full paired masks. For each of 500 draws (seed 2026122711) I drew one fair sign per tid, shared across bands and catalogs. I constructed `y* = fitted + sign * residual / sqrt(1 - leverage)`, refit M3 in each band and compared hard minus soft centers with the observed values. This preserves within-tid residual dependence under a conditional mean with zero state interaction. Swift reached or exceeded its observed shift in 164/500, eROSITA in 154/500, both in 52/500. Even the noiseless fitted additive means give positive contrasts about 0.187 and 0.289. High leverage (maxima 0.987 and 0.716), conditional selection and use of fitted nuisance surfaces make these diagnostic counts. They do not supply a calibrated test of a jet mechanism or a joint test of all eight gates.

### 6.6 Physical reading

Opposite signs are compatible with differing X-ray spectral components across the blazar population. The archived broad-band measurements do not separate those components. The same radio/IR axis is correlated with the index, redshift, source mix and detectability. Band selection can also change sensitivity to absorption, spectral curvature and variability. The center is a parameter of the simultaneous three-coefficient interpolation. It is neither the location of a measured synchrotron peak nor a time at which an individual jet changed state. The results constrain a between-source regression on these exact samples. They cannot establish an inverse-Compton to synchrotron transition, a universal state derivative at fixed index or a causal within-source law.

## 7. Gate logic, Scale decision and falsification

### 7.1 Executable certificate

`VERDICT.json` and `outputs/VERDICT.json` are byte-identical with SHA-256 `78fd260471b6a54313e50c7b65953da65f27fb9b796c2692c3df5c566e687400`. I checked the exact schema `discovery_classification_scale_v1.0`, hunt ID, status `CERTIFIED_MEASUREMENT_CROSSOVER_LAW`, grade `A · E2 · [PHYS]`, offline caps A and E2, integer revision 11, integer counts 8 and 8, `accepted_discovery is True`, `published_or_pushed is False`, and all eight named gate values by identity with Python `True`. Metrics give `bundle_p2_v10.0` and null tamper mode. Re-evaluating the classifier and serializing its output reproduced the verdict bytes.

I independently evaluated the 53 scalar comparisons in [lines 2092 to 2142](bundle_p2_v10/reproduce_all.py#L2092). The values below come from the frozen numeric fields, checked against the refits and exported losses above. All eight passed.

| Gate | Decisive observed values | Test |
|---|---|---|
| G1 West | +0.517702, -1.437299, 217.692955, 75.464237, 6.250477 | bL > 0.20, bH < -0.80, D31 >= 100, D3B >= 25, z31 >= 4.5 |
| G2 East | +0.852682, -1.717812, 172.202369, 43.176057, 6.359885 | Same criteria as G1 on disjoint East |
| G3 other instruments | XMM (+1.135, -1.681, 52.26), CSC (+0.650, -1.708, 25.70), ROSAT (+0.341, -0.986, 104.19), BAT (+0.689, +5.024, -13.98) | bL above 0.30/0.20/0.15, bH below -0.80/-0.80/-0.50 and D31 at least 25/15/50 respectively. BAT bL > 0.20, bH > 0, D31 < 0 |
| G4 transfer | Both leakage differences 0.0. Unadjusted R² and z pairs (0.17372, 4.018), (0.16075, 2.765). Reverse recentered (0.18376, 3.747). Other R² 0.24052, 0.30203 | Exact zero. Pair minima (0.15, 3.5), (0.12, 2.5), (0.15, 3.5). Others at least 0.20 |
| G5 band centers | +0.249586 and +0.366353, both fractions 0/200 | Both above 0.10, nonpositive fractions at most 0.01 and 0.02 |
| G6 luminosity and availability | D31 and residual R² (159.026, 0.304729), (162.098, 0.294210). Availability bits and z (0.018624, 3.190), (0.037817, 6.238) | Luminosity at least (80, 0.20). Availability gains above 0.01 and 0.02, z at least 2.5 and 4 |
| G7 declared mocks | Counts 0, 0, 0, 0. Global maximum -3.324267 | Each count of D31 > 10 must be zero and maximum below zero |
| G8 robustness | Clean joint 129.110, 4LAC conditioned 124.256, LoTSS conditioned 160.646, single radio/IR index 166.121 | D31 at least 80, 80, 80, 100 respectively |

I then changed each scalar in memory to its threshold and both adjacent binary64 values, or to the threshold and adjacent integers for counts. All 159 trials satisfied my independent comparator, changed only the intended gate when failing and withdrew full status on each failure. A nonzero leakage difference disqualified the run. I also substituted integer truth values for the eight gates and two other booleans and floating values for the three required integers in both verdict files together on a disposable copy. The verifier's hygiene check rejected 13/13. The full status and the independent tests matter because [the partial branch](bundle_p2_v10/reproduce_all.py#L2155) can retain A and E2 with fewer than eight passes.

The intact verifier also exercised GeV permutation, forced linear truth, corrupted East transfer, a negative flux, target leakage, transfer threshold regression, the eleven T5 negative CLI/custody calls, two help-order controls, strict boolean rejection and T6. T6 reads the two stored zero differences. The pipeline generates those diagnostics by adding one million to East log Swift outcomes and rebuilding West coefficients and unadjusted predictions. This is a specific leakage challenge. I separately withheld target responses from the transfer fits and used training-only preprocessing as reported above.

### 7.2 Disposition

* **Scope alignment.** README and REPORT state revision 11, 8/8, the exact classification and the unpublished flag. RED_TEAM_AUDIT identifies revision 11, describes the repair and cites the previous round's gate result. Its historical reference alone cannot certify V10. The two current JSON verdicts, classifier and fresh runs supply the current evidence. The body of the science report explicitly narrows the claim to the fitted between-source comparison. Interpret the status string within that boundary.
* **A and PHYS.** The [impact criterion](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L26) and [TIC 146909530 calibration](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L133) allow a reusable measured reversal with an open cause. The observable here concerns spectral slopes and band dependence. The source-level predictions, rival losses and documented selection allow independent tests of when a pooled linear slope is misleading. I find no shared reference change or demonstrated general predictive advantage that would justify S.
* **E2.** Complementary instruments, disjoint primary sources, rival and null tests, an independent numerical reconstruction, documented selection limits and sealed local replay meet [the internal standard](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L39) for this precise projection. Keep the mechanism, common-support state-only derivative and any within-source transition at E1. There is no independent external-team validation of this exact claim here.
* **Falsification.** Reconstructing the pinned masks and estimator with loss of either opposite primary sign pair or either positive full paired center shift would contradict the numerical claim. For a stronger one, freeze the fitted score, band conversions, uncertainty model, sample restrictions, common-support region and loss before scoring a disjoint instrument, epoch or sky sample. Require improvement over both curved-index and smooth interaction rivals. Mechanism discrimination needs contemporaneous response-folded X-ray spectra and broadband SEDs including absorption, variability and detection limits.
* **Authority.** This is the commissioned internal R10 referee decision. The proposed grade and R9 were visible. I do not attest a blinded review, an additional model family's credentials or the separate coordination and public-priority approvals described in [the project rules](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L233). The release remains unpublished in its machine record.

## Appendix A | Full V10 path and digest ledger

Every row passed the three-way comparison. A yes in the third column marks a member of the 16-file cross-version test. Role distinguishes copies seeded into each inner build, outputs built there and files checked only as part of the full outer trees.

| Path | B | V5:10 tested | Role | V10 SHA-256 |
| --- | --- | --- | --- | --- |
| `GATE_V0_REPORT.md` | 5122 |  | outer | `ef41ec5ecb580eb3422d7f2e69112bd4676ed2d684afa4c1b6fbb9b90d9bfc96` |
| `README.md` | 17775 |  | outer | `949ba2a13bf81bf553587979578e964fe2f50cea450f8a323faf85de71d8d48e` |
| `RED_TEAM_AUDIT.md` | 7950 |  | outer | `84ab856dbd948cd176b97d94d36ac4c75c9fed0f73a6913b7da257c5638bdf1d` |
| `REPORT.md` | 35557 |  | outer | `91a11f572b044af2ecfae3b88d663312ffc180a8a3fe104300047097c3ef5e3c` |
| `SHA256SUMS.txt` | 2432 |  | outer | `141e0492b9243c7e8f844b1954ddeb4a281f11e59e56dd38ad62d9e8b2f234e6` |
| `VERDICT.json` | 2477 |  | build | `78fd260471b6a54313e50c7b65953da65f27fb9b796c2692c3df5c566e687400` |
| `data/acquisition_provenance.json` | 101565 | yes | seed | `4a4bf527d9c89d303672584fc59817de8ed7d74a42143237bb106e2bc05089b9` |
| `data/allwise_ph_qual_supplement.csv.gz` | 42256 | yes | seed | `5630b27c45a53a7dcbadf9ebdbd903244b189bb21133ee09afa9569abafdc67e` |
| `data/fermi_17decade_master_raw.csv.gz` | 1304035 | yes | seed | `db4c10b8eb1cf16f3e553f786c03bc50f0e6991a63de20fe8ce342356286ea5a` |
| `data/gate_v0_live_receipts.json` | 36514 | yes | seed | `61885da95370a26fa4fca1eb182b7b117fcfd63ee88faad114425e89c8a0922b` |
| `data/tid_name_map.csv` | 81765 | yes | seed | `9e56da889391093781e9e7b7b45ca54553bd147808d18d894e5ea203712cc496` |
| `data/xmatch_control_candidates.csv.gz` | 341246 | yes | seed | `9e928c20e55658229be2612bfa8c76c17d59535d16381080daf0cbf2fdd879e3` |
| `data/xmatch_purity_receipts.json` | 14509 | yes | seed | `70f6bb7e7ab8d1e550af78ee8960c2f5f9f44fdb1bc8d8d66dece4b5aab487e7` |
| `data/xray_quality_flags_supplement.csv.gz` | 60984 | yes | seed | `e0eb167fb29ca9ad69ebc3b37730e157696b72d7171a778839069033e5a45a9a` |
| `figures/fig1_sign_reversal_phase_transition.png` | 1056853 | yes | build | `f9d594b9cb5b2a737bc7d61d5991a4c5f5eba779fa26143869da1b5303af6eb1` |
| `figures/fig2_energy_crossover_ladder.png` | 480813 | yes | build | `aae7b048958d556f514adc956f78e2ff0b171b6fae5d0cc47e855429d21ac389` |
| `figures/fig3_zeroshot_transfers_and_models.png` | 426847 | yes | build | `a608d1273d89c99bfca25627e3c690fb2391cb2714c0ad907dd131bfe594e523` |
| `figures/fig4_adversarial_mocks_and_outliers.png` | 865909 | yes | build | `16f33fc81580b94647e80cc0999611db7d8cbce297c2f15c43e4bdcaa4cc1878` |
| `outputs/VERDICT.json` | 2477 |  | build | `78fd260471b6a54313e50c7b65953da65f27fb9b796c2692c3df5c566e687400` |
| `outputs/bcu_xray_mechanism_predictions.csv` | 220998 | yes | build | `46ecabc1a535eda0246fc960f64a8a235e5454612f99ab6c3e3eb53a1e8aee82` |
| `outputs/dual_obs_decoupled_outliers.csv` | 1857 | yes | build | `e5bab6b25a4b4b07dcc4087c5f8ed4b4688f8a4acbe297f82c2b2dacb538c869` |
| `outputs/observatory_model_comparison.csv` | 3625 | yes | build | `a6feb7217c71c417a93466b479d83d8da3bd487aaefcd8a10fe4abec1f381f10` |
| `outputs/oof_predictions_all_models.csv.gz` | 823224 | yes | build | `a1a943c0242937cfcd81c7c3baa728f796bc47c81dd8321f4e27972916c81d39` |
| `outputs/verified_metrics.json` | 81868 |  | build | `c82a8f99426d21220186aeb239ab884a8731b1c32f8a801597d56c81575e5c0e` |
| `reproduce_all.py` | 244010 |  | seed | `d143d9167b7e8eeeb781579b65b4322bd154442c5a2a1b582eb14a6f591d8180` |
| `verify_offline.py` | 89303 |  | outer | `7deb332d280d40cde5077282195982fe52e5dcc8fecffb20f2af1be61c7a9dbe` |

## Appendix B | Observed T4c execution order

The SHA-256 of case names in order, one UTF-8 name per line including the last LF, was `27f2bb4b35f9d25b25260137325b23ed428acaa8feaf061db96c66acca0cfdc1` for the V10 controls and `3cae508d447e8abaa37c51b93bb5307a1fcdd85b0333ff0a5ceb37161f1b16d6` for V10 probes. V9 and the corresponding V10 prefixes give `543d309f3f34e230bb07d6158f233065b3a05609bb10b8ee6f642902b5681772` and `66a4b7ab0dbffa98a5166d99ba82de04ca2a8731f8ec851426acd80b4b8e67a1` respectively.

| No. | Control in execution order | Precision | Result |
| --- | --- | --- | --- |
| 1 | `ctrl_untouched` | 28 | return |
| 2 | `ctrl_recomp_cand` | 28 | return |
| 3 | `ctrl_reformat_json` | 28 | return |
| 4 | `ctrl_csc_equiv_decimal` | 28 | return |
| 5 | `ctrl_dec_sep_exact_sph` | 28 | return |
| 6 | `ctrl_dec_sep_exact_aw` | 28 | return |
| 7 | `ctrl_bat_tie_5e10` | 28 | return |
| 8 | `ctrl_bat_tie_exact_long` | 28 | return |
| 9 | `ctrl_decimal_prec7` | 7 | return |
| 10 | `r9_m_analysis_flags_neg0p0_tid0` | 28 | return |
| 11 | `r9_m_fx_erass_len256_tid8` | 28 | return |
| 12 | `r9_x_bb_len256_tid58` | 28 | return |
| 13 | `r9_c_sep_len256_row0` | 28 | return |

Each numbered probe gave exact concrete `ValueError`. Read down the left column, then down the right. Numbers trace the V10 pipeline call sites. A trailing C denotes a chained `csv.Error`. The earlier T4 negative is excluded.

| No. | Probe | V10 lines | No. | Probe | V10 lines |
| --- | --- | --- | --- | --- | --- |
| 1 | `bad_id_sha` | 443 | 55 | `r7_m_orph_er_p1_tid1` | 555 |
| 2 | `empty_aw30_tids` | 1156 > 294 | 56 | `r7_m_orph_sx_rate_sb_tid133` | 555 |
| 3 | `bad_stride3_denom` | 1148 > 288 | 57 | `r7_m_orph_fx_erass_zero_tid1` | 555 |
| 4 | `bad_erass1_adql` | 814 | 58 | `r7_m_orph_fx_2sxps_zero_tid133` | 555 |
| 5 | `swap_tid_map` | 439 | 59 | `r7_m_orph_fx_xmm_zero_tid1` | 555 |
| 6 | `aw_n_parents_1` | 1082 > 288 | 60 | `r7_m_orph_rxs_rate_zero_tid0` | 555 |
| 7 | `aw_stride_n_subset_1` | 1085 > 288 | 61 | `r7_m_orph_fx_bat_zero_tid0` | 555 |
| 8 | `ga_n_parents_1` | 1173 > 288 | 62 | `r7_m_transfer_fx_erass_8_to_1` | 555 |
| 9 | `ga_stride_n_subset_1` | 1199 > 288 | 63 | `r7_x_true_orphan_tid0` | 625 |
| 10 | `prov_n_subset_1` | 942 > 288 | 64 | `r7_csc_5p974` | 643 |
| 11 | `prov_aw51_multi_0` | 1135 > 309 > 288 | 65 | `r7_csc_1ulp` | 643 |
| 12 | `prov_ga_parents_1` | 1188 > 309 > 288 | 66 | `r7_ws_x_er_name` | 592 > 421 |
| 13 | `sx_east_ncand_999` | 1074 > 984 > 288 | 67 | `r7_ws_a_desig` | 652 > 421 |
| 14 | `rxs_sep_250` | 891 | 68 | `r7_dec_sep_over_sph` | 1014 |
| 15 | `rxs_name_bad` | 1074 > 989 | 69 | `r7_dec_sep_over_aw` | 1014 |
| 16 | `sx_transfer_2093_182` | 1074 > 984 > 288 | 70 | `r7_bat_tie_2e9` | 1033 |
| 17 | `sx_dup_2093` | 894 | 71 | `r7_te_rxs_q0_null` | 811 > 273 |
| 18 | `bad_origin_dec` | 781 | 72 | `r7_te_erass_table_true` | 806 > 273 |
| 19 | `bad_stride_rule_2` | 797 | 73 | `r7_te_g0_ref_null` | 1236 > 273 |
| 20 | `bad_er_col_wrong` | 853 | 74 | `r7_ovf_aw_sph` | 1092 > 319 |
| 21 | `drop_rxs_south` | 818 | 75 | `r7_ovf_rxs_east_sep` | 1074 > 985 > 319 |
| 22 | `bad_rxs_map` | 853 | 76 | `r7_ovf_aw30_pct` | 1131 > 319 |
| 23 | `bad_parent_sql` | 778 | 77 | `r7_obj_q_sample_ledger` | 432 > 263 |
| 24 | `xsup_swap_sx_2_7` | 618 | 78 | `r7_obj_p_parent_catalog` | 433 > 263 |
| 25 | `xsup_swap_sx_2_666` | 618 | 79 | `r7_obj_p_recipes` | 799 > 263 |
| 26 | `r6_xsup_sx_name_swap_only` | 618 | 80 | `r7_obj_g_sub0` | 1225 > 263 |
| 27 | `xsup_bad_er_name` | 618 | 81 | `r7_delcol_m_fx_erass` | 503 > 284 |
| 28 | `xsup_bad_sx_name` | 618 | 82 | `r7_delcol_x_er_name` | 592 > 403 > 284 |
| 29 | `xsup_bad_xmm_name` | 618 | 83 | `r7_delcol_a_desig` | 652 > 403 > 284 |
| 30 | `xsup_bad_csc_name` | 618 | 84 | `r7_p_4lac_3383_float` | 770 > 288 |
| 31 | `xsup_orphan_sx_flag` | 614 | 85 | `r8_m_fx_csc_underscore_tid58` | 562 > 351 |
| 32 | `wise_clear_desig_tid1` | 669 | 86 | `r8_m_fx_erass_underscore_tid8` | 562 > 351 |
| 33 | `erass_sep_mismatch_tid2` | 1014 | 87 | `r8_m_fx_csc_fullwidth_tid58` | 562 > 351 |
| 34 | `cand_tid_decimal_2093p0` | 883 > 331 | 88 | `r8_m_sep_wise_underscore_tid1` | 562 > 351 |
| 35 | `json_subset_tids0_false` | 943 > 300 | 89 | `r8_m_sep_wise_fullwidth_tid1` | 562 > 351 |
| 36 | `json_subset_tids1_float` | 943 > 300 | 90 | `r8_ws_m_assoc_name_lead_tid166` | 538 |
| 37 | `json_rxs_east_true` | 1052 > 288 | 91 | `r8_ws_m_assoc_name_trail_tid166` | 538 |
| 38 | `json_aw_sph_nan_str` | 1092 > 313 | 92 | `r8_ws_m_vlbi_lead_tid3` | 538 |
| 39 | `json_aw_sph_null` | 1092 > 313 | 93 | `r8_ws_m_vlbi_trail_tid3` | 538 |
| 40 | `json_aw51_multi_float` | 1135 > 309 > 288 | 94 | `r8_erass_tol_plus_1e40_tid2` | 1014 |
| 41 | `json_ga_parents_float` | 1188 > 309 > 288 | 95 | `r8_bat_tie_1e9_plus_3e34_tid612` | 1033 |
| 42 | `json_ledger_bcu_float` | 760 > 309 > 288 | 96 | `r8_num_over_exp_1e500` | 562 > 361 |
| 43 | `json_rxs_etid0_float` | 1056 > 300 | 97 | `r8_num_over_len_257` | 562 > 347 |
| 44 | `r6_prov_aw30_multi_false` | 1135 > 309 > 288 | 98 | `r9_m_analysis_flags_neg0_tid0` | 728 |
| 45 | `r6_prov_rxs_east_pairs_true` | 1067 > 288 | 99 | `r9_m_fx_erass_len257_tid8` | 562 > 347 |
| 46 | `r6_prov_aw30_etid0_float` | 1156 > 300 | 100 | `r9_m_fx_erass_len_limit_tid8` | 562 > 347 |
| 47 | `r6_pur_erass_multi_false` | 1051 > 288 | 101 | `r9_m_fx_erass_len_limit_p1_tid8` | 527 C |
| 48 | `r6_pur_aw_s3_30_real_float` | 1148 > 288 | 102 | `r9_x_bb_len257_tid58` | 631 > 347 |
| 49 | `r6_pur_ga_real_float` | 1177 > 288 | 103 | `r9_x_bb_len_limit_tid58` | 631 > 347 |
| 50 | `r6_pur_aw_tang_max_nan` | 1096 > 313 | 104 | `r9_x_bb_len_limit_p1_tid58` | 592 > 414 C |
| 51 | `r6_pur_aw_tang_med_nan` | 1101 > 313 | 105 | `r9_c_sep_len257_row0` | 888 > 347 |
| 52 | `r7_m_orph_fx_erass_tid1` | 555 | 106 | `r9_c_sep_len_limit_row0` | 888 > 347 |
| 53 | `r7_m_orph_fx_2sxps_tid133` | 555 | 107 | `r9_c_sep_len_limit_p1_row0` | 866 > 414 C |
| 54 | `r7_m_orph_fx_xmm_tid1` | 555 |  |  |  |

## Appendix C | Tested minimal R9 reproducer

I also executed the following 21-case subset successfully from a clean disposable V10 copy with scratch temp paths and `python -B -W error::RuntimeWarning -`. It is a compact independent check of the primary regressions. It leaves the calling copy intact. The larger precision, injection, angle, header and additional limit grids above were separate.

```python
from pathlib import Path
import csv, gzip, hashlib, io, shutil, struct, tempfile
import reproduce_all as r

M = "fermi_17decade_master_raw.csv.gz"
X = "xray_quality_flags_supplement.csv.gz"
C = "xmatch_control_candidates.csv.gz"
P, Q = "acquisition_provenance.json", "xmatch_purity_receipts.json"
bits = lambda s: struct.pack(">d", float(s)).hex()
digest = lambda b: hashlib.sha256(b).hexdigest().encode()

def one(file, i, col, edit, want):
    with tempfile.TemporaryDirectory() as work:
        d = Path(shutil.copytree("data", Path(work) / "data"))
        old = (d / file).read_bytes()
        rows = gzip.decompress(old).splitlines(keepends=True)
        head, row = csv.reader([rows[0].decode(), rows[i+1].decode()])
        j = head.index(col)
        if file != C:
            assert row[head.index("tid")] == str(i)
        row[j] = row[j].zfill(edit) if type(edit) is int else edit
        buf = io.StringIO(newline="")
        end = "\r\n" if rows[i+1].endswith(b"\r\n") else "\n"
        csv.writer(buf, lineterminator=end).writerow(row)
        rows[i+1] = buf.getvalue().encode()
        new = gzip.compress(b"".join(rows), compresslevel=1, mtime=0)
        (d / file).write_bytes(new)
        for label in ([P, Q] if file == C else [P]):
            receipt = (d / label).read_bytes()
            assert receipt.count(digest(old)) == 1
            (d / label).write_bytes(receipt.replace(digest(old), digest(new)))
        cap = csv.field_size_limit()
        try:
            frames = r.validate_frozen_inputs(str(d))
        except Exception as e:
            assert type(e) is ValueError
            got = "C" if type(e.__cause__) is csv.Error else "V"
            if col == "analysis_flags":
                assert "raw_bits=0x8000000000000000 != pandas_bits=0x0000000000000000" in str(e)
            elif got == "C":
                assert file in str(e) and f"data row {i} " in str(e)
            else:
                assert "over-length" in str(e)
        else:
            got = "OK"
            if file != C:
                assert bits(frames[int(file == X)].loc[i, col]) == bits(row[j])
        assert (got, csv.field_size_limit()) == (want, cap)
        print(file, i, col, edit, got)

for s in ("-0", "-00", "-00000", "-0.0", "-0e0", "+0"):
    one(M, 0, "analysis_flags", s, "V" if s in ("-0", "-00", "-00000") else "OK")
sites = [(M, 8, "fx_erass"), (X, 58, "b_flux_bb_ap"), (C, 0, "sep_arcsec")]
limit = csv.field_size_limit()
assert limit == 131072
for site in sites:
    for n, result in [(256, "OK"), (257, "V"), (limit, "V"), (limit + 1, "C")]:
        one(*site, n, result)
try:
    csv.field_size_limit(256)
    for site in sites:
        one(*site, 257, "C")
finally:
    csv.field_size_limit(limit)
assert csv.field_size_limit() == limit
```

## Close

I rechecked all ten external digests and 231 indexed payloads and compared opening and closing snapshots of 251 protected files by relative path, byte count, last-write time and SHA-256. These cover 241 release files, the nine earlier referee reports and the Scale. All matched. This new report is the sole retained R10 work product from this audit. I left the sealed releases untouched and performed no reseal, publication or push.

VERDICT: ASTRA_CERTIFIED_P2_EUREKA
