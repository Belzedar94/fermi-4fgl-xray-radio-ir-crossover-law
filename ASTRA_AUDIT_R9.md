A · E2 · [PHYS]

# ASTRA_R9 FINAL | Independent verification of the multiwavelength galaxy hunt

2026-12-27 | SkyDex `/hunt: multiwavelength-galaxy-connections` | [V9](bundle_p2_v9/README.md) | machine revision 10 | [Scale v1.0](../../../DISCOVERY_CLASSIFICATION_SCALE.md)

**Withhold final release certification.** I recover the measured sign reversal in the two disjoint primary samples and the upward shift of the fitted center in both full paired samples. Every concrete [R8 section 1](ASTRA_R8_HUNT_MULTIWAVE_AUDIT.md#L19) failure I replayed is repaired. Two new one-cell examples falsify the universal promises made in closing [R8-1](ASTRA_R8_HUNT_MULTIWAVE_AUDIT.md#L474). They concern a lost sign bit and an exception that bypasses the numeric grammar. Neither changed a sealed measurement. The external pin rejected both edits.

| Question | Independent result |
|---|---|
| Can the frozen release be identified? | 9/9 external pins, 206/206 payload entries, 64/64 V5 through V8 comparisons to V9. No extra files, cache directories or disallowed dashes in V9. 6/6 strict JSONs. |
| Can it be replayed under the requested outer limit? | Yes. Attempts 2 and 3 passed consecutively at 333.09 and 333.32 MiB. The earlier failed attempt is included below. |
| Did the old sample loss, pandas exception, identifier padding and decimal-context errors recur? | No. The sealed handoff passes all 58 columns independently. Both signs of all 12 real-match boundaries classify correctly at precision 7, 28 and 80. |
| Did T4c actually run the advertised checks? | 9/9 controls returned, 97/97 separate mutations raised exactly `ValueError`. The earlier T4 negative is counted separately. |
| Is the standalone guarantee true over its stated domain? | **No. R9-1a and R9-1b below block sign-off.** Also narrow the angular wording for shifted JSON receipts. |
| What survives scientifically? | 8/8 machine gates. Class A, E2 for the restricted between-source fitted projection. E1 for identifying a distinct interaction or physical transition. |

## 1. Release-blocking findings

I tested [README lines 32 to 37](bundle_p2_v9/README.md#L32), [RED_TEAM_AUDIT lines 19 to 33](bundle_p2_v9/RED_TEAM_AUDIT.md#L19) and [REPORT line 38](bundle_p2_v9/REPORT.md#L38) against [the standalone validator](bundle_p2_v9/reproduce_all.py#L337). M denotes the master, X the X-ray supplement, A the AllWISE supplement, K the key map, C the candidate archive, P acquisition provenance, Q purity receipts and G Gate V0 receipts. In the tables below, **V** means `type(exc) is ValueError`. A return means the actual function returned its frames.

Each direct trial started from clean copies. I edited CSV fields with the Python CSV writer, preserved the other rows, compressed with level 1 and `mtime=0`, and refreshed the affected internal digest references in P and, where applicable, Q. I left the executable, external digest and manifest alone. I called `validate_frozen_inputs(data_dir)` directly, recorded exception classes and call sites, and checked all eight input files again after the call. A stale local digest would be an inadequate test of semantic acceptance. Separately I ran the real pin check on complete copies.

### R9-1a | Accepted integer spelling loses the binary64 sign

At M tid 0 (`4FGL J0908.5-8751`), change only `analysis_flags` from `0` to `-0`. This column is one of the explicitly checked 54. The spelling satisfies the new grammar. The validator returns normally. Both missingness and the positive mask agree. The returned column has dtype `int64`. Casting its value to binary64 as the validator does gives a different bit pattern from `float(raw)`.

| Raw input | Returned dtype | Expected binary64, hex | Returned binary64, hex | Direct result at each of 7, 28, 80 |
|---|---|---|---|---|
| `-0`, `-00`, `-00000` | int64 | `8000000000000000` | `0000000000000000` | returns, mismatch only at tid 0 |
| `-0.0`, `-0e0` | float64 | `8000000000000000` | `8000000000000000` | returns, exact |
| `+0` | int64 | `0000000000000000` | `0000000000000000` | returns, exact |

[Lines 684 to 705](bundle_p2_v9/reproduce_all.py#L684) test numeric dtype, valid masks and finite values correctly here. At line 698 [`np.array_equal`](https://numpy.org/doc/stable/reference/generated/numpy.array_equal.html) compares floating values. Opposite signed zeros compare equal. This explains all 9/9 mismatches. Under the same edit `ext_flg` at tid 1 and `fx_2sxps` at tid 3149 preserved the sign. On the pristine frames all nine populated negative zeros survived. On the `analysis_flags=-0` copy I compared the complete 3,584 by 89 feature frame, including dtypes, and its ledger to pristine. They were identical. The issue is confined to the stated bit guarantee in this example.

For `-0` the edited M SHA-256 was `8649131326b916088b4615abcbf58277ae832c14277877adf9b29d8384d91633` and P was `077014b76c067baa20822ab0aa3bcefe9c2334b897f31d917943c275e7025e15`. Pinned check returned 2.

### R9-1b | An overlength numeric field escapes as `_csv.Error`

On unmodified CPython 3.12.0, [`csv.field_size_limit()`](https://docs.python.org/3.12/library/csv.html#csv.field_size_limit) returned 131072. I zero-filled each original token on the left with `original.zfill(n)`. These are valid decimal strings for exactly the original value. Only their length varies. Every row below is a separate one-field trial per length.

| Field | Original token | 256 | 257 | 131072 | 131073 |
|---|---|---|---|---|---|
| M `fx_erass` tid 8 | `4.07282037e-14` | returns | V | V | `_csv.Error` at [508](bundle_p2_v9/reproduce_all.py#L508) |
| X `b_flux_bb_ap` tid 58 | `5.973966081066452e-12` | returns | V | V | `_csv.Error` at [570](bundle_p2_v9/reproduce_all.py#L570) via [405](bundle_p2_v9/reproduce_all.py#L405) |
| C `sep_arcsec` data row 0, 5XMM east tid 82 | `6.623303` | returns | V | V | `_csv.Error` at [833](bundle_p2_v9/reproduce_all.py#L833) via 405 |

The exception reads `field larger than field limit (131072)`. Both raw readers can fail while obtaining the next record, before [the 256-character guard](bundle_p2_v9/reproduce_all.py#L346). Thus all oversized examples were rejected, but the specified exception type failed for three distinct paths. Three 131073-character zero-only trials produced the same exception. Separately I temporarily set the parser limit to 256, 257 and 300 in an isolated test process, restoring it after each block. A 257-character field gives `_csv.Error` at the first setting and V at the other two. The default-setting counterexample requires no changed interpreter option.

For the M length-131073 trial the M SHA-256 was `ad06924ab4ec25c33264269c46811d0f26678ee52325df443accdff18533bb90` and P was `cac3134020b23b30af0ee9d197e0c630cb80b7e2610ad6c21cd8fa0c8ee11956`. Pinned check returned 2.

### Tested reproducer for both failures

Use `python -B -W error::RuntimeWarning -` from a disposable, verified V9 copy with temporary and cache paths directed to scratch. Feed the following on stdin. The two hex columns are raw and returned, respectively. I executed the code extracted from this report and confirmed all six outcomes.

```python
from pathlib import Path
import csv, gzip, hashlib, io, shutil, struct, tempfile
import reproduce_all as r

def test(tid, col, value):
    with tempfile.TemporaryDirectory() as work:
        d = Path(work) / "data"
        shutil.copytree("data", d)
        m = d / "fermi_17decade_master_raw.csv.gz"
        p = d / "acquisition_provenance.json"
        old = m.read_bytes()
        lines = gzip.decompress(old).splitlines(keepends=True)
        hdr, row = list(csv.reader([lines[0].decode(), lines[tid+1].decode()]))
        assert row[hdr.index("tid")] == str(tid)
        row[hdr.index(col)] = value
        buf = io.StringIO(newline="")
        csv.writer(buf, lineterminator="\r\n").writerow(row)
        lines[tid+1] = buf.getvalue().encode()
        new = gzip.compress(b"".join(lines), compresslevel=1, mtime=0)
        digest = lambda b: hashlib.sha256(b).hexdigest().encode()
        assert p.read_bytes().count(digest(old)) == 1
        m.write_bytes(new)
        p.write_bytes(p.read_bytes().replace(digest(old), digest(new)))
        try:
            df = r.validate_frozen_inputs(str(d))[0]
        except Exception as exc:
            print(col, len(value), type(exc), type(exc) is ValueError)
            return
        bits = lambda x: struct.pack(">d", float(x)).hex()
        print(col, len(value), df[col].dtype, bits(value), bits(df.loc[tid, col]))

test(0, "analysis_flags", "-0")
test(0, "analysis_flags", "-0.0")
for n in (256, 257, 131072, 131073):
    test(8, "fx_erass", "4.07282037e-14".zfill(n))
```

### Additional scope correction | Shifted-control receipt comparisons

The four named CSV angle checks in the [report](bundle_p2_v9/REPORT.md#L38) use fractions and passed. The expression "ALL angular predicates" in the [README](bundle_p2_v9/README.md#L36) and [red-team audit](bundle_p2_v9/RED_TEAM_AUDIT.md#L25) overstates that result. For detailed east/west records the nearest candidate is selected exactly, then [line 940](bundle_p2_v9/reproduce_all.py#L940) converts its separation to float. [Line 952](bundle_p2_v9/reproduce_all.py#L952) compares it to P with a [binary64 absolute tolerance](bundle_p2_v9/reproduce_all.py#L324). Q also includes [rounded separation summaries](bundle_p2_v9/reproduce_all.py#L1058).

I kept the JSON angular values fixed, refreshed C's internal byte references, and moved each unique eRASS1 east C distance both up and down by `1e-5 + k * 1e-40` arcsec for `k = -1, 0, 1`. I constructed the numbers as integers scaled by `10^40` and compared against the exact decimal P token. The results repeat at precisions 7, 28 and 80.

| C data row, tid | P separation | Illustrative changed C separation | Exact test relative to 1e-5 | Binary64 gap | Actual |
|---|---|---|---|---|---|
| 20032, 104 | `11.893049` | `11.8930590000000000000000000000000000000001` | outside | `9.999999999621423e-06` | returns |
| 20033, 280 | `3.214226` | `3.2142360000000000000000000000000000000000` | equal | `1.0000000000065512e-05` | V at 1041, 952, 325 |

Tid 104 returned in all 18 cases. Tid 280 failed in all 18, including the just-inside cases. These are shifted controls. Their sealed distances agree and the real-candidate R8 grid below is unaffected. State explicitly which JSON receipt comparisons use rounded floats, or retain exact JSON numeric tokens for those comparisons too. There is no measured astrometric consequence at this scale.

## 2. External custody and replay

I took the nine pins from the request, verified manifest bytes before trusting the listed paths, recomputed every payload digest and matched the actual inventory in both directions. I rejected duplicate and unsafe names, case collisions, reparse points, missing files and extra files or directories. The only subdirectories in each release were `data`, `figures` and `outputs`. Byte totals include the manifest. V1 denotes `bundle_p2`.

| Release | Payloads | Bytes | Recomputed SHA-256 of SHA256SUMS.txt, matched externally |
| --- | --- | --- | --- |
| V1 | 18 | 4,558,895 | `7802d4f173cc1951668a9bb2d8a6032f0d4c4d96e1cc637004d84229e0a88fd8` |
| V2 | 20 | 4,610,003 | `a0dfa8aa1d213967b990f704b58cb0a17a5060fa4dde8766d27fcec26e43e3da` |
| V3 | 21 | 5,488,017 | `87a392e58dc2c804c4b15f18d9ecb305140591397ae8eca0861b028fef609ed7` |
| V4 | 22 | 5,589,881 | `93b632b8a20486cb4b2800c93888c00b5b1654833758344c632274b396f7ed09` |
| V5 | 25 | 6,255,936 | `6d4f77560fa1cd07c127ee5bdf964808ce7b47c0b33b742e47e35f788b619d5e` |
| V6 | 25 | 6,276,856 | `bb61fde08967823254e885fa38c03d36023ef4a6ff3853ff2cad50f4993b4403` |
| V7 | 25 | 6,299,851 | `dc6b96a5d108f259786d313eb01812d55059f5b5eb46f93c6f2da6d24341fd2b` |
| V8 | 25 | 6,330,501 | `2b86168925b274a7bae5f627fca478649945d6e1b111707860e7be11eb54330a` |
| V9 | 25 | 6,342,515 | `0dc7dd9f149044cc52d6e259b3365ffad857f7cea6340f98767253b83fbd81aa` |

### V5 through V9 invariants

I compared the actual byte strings for each predecessor against V9, including gzip headers and PNG metadata. Each of V5, V6, V7 and V8 matched 8/8 data files, 4/4 images and 4/4 science tables. Transitivity gives equality across every version pair. These are the common SHA-256 values.

| Relative path | Bytes | SHA-256 in V5, V6, V7, V8 and V9 |
| --- | --- | --- |
| `data/acquisition_provenance.json` | 101,565 | `4a4bf527d9c89d303672584fc59817de8ed7d74a42143237bb106e2bc05089b9` |
| `data/allwise_ph_qual_supplement.csv.gz` | 42,256 | `5630b27c45a53a7dcbadf9ebdbd903244b189bb21133ee09afa9569abafdc67e` |
| `data/fermi_17decade_master_raw.csv.gz` | 1,304,035 | `db4c10b8eb1cf16f3e553f786c03bc50f0e6991a63de20fe8ce342356286ea5a` |
| `data/gate_v0_live_receipts.json` | 36,514 | `61885da95370a26fa4fca1eb182b7b117fcfd63ee88faad114425e89c8a0922b` |
| `data/tid_name_map.csv` | 81,765 | `9e56da889391093781e9e7b7b45ca54553bd147808d18d894e5ea203712cc496` |
| `data/xmatch_control_candidates.csv.gz` | 341,246 | `9e928c20e55658229be2612bfa8c76c17d59535d16381080daf0cbf2fdd879e3` |
| `data/xmatch_purity_receipts.json` | 14,509 | `70f6bb7e7ab8d1e550af78ee8960c2f5f9f44fdb1bc8d8d66dece4b5aab487e7` |
| `data/xray_quality_flags_supplement.csv.gz` | 60,984 | `e0eb167fb29ca9ad69ebc3b37730e157696b72d7171a778839069033e5a45a9a` |
| `figures/fig1_sign_reversal_phase_transition.png` | 1,056,853 | `f9d594b9cb5b2a737bc7d61d5991a4c5f5eba779fa26143869da1b5303af6eb1` |
| `figures/fig2_energy_crossover_ladder.png` | 480,813 | `aae7b048958d556f514adc956f78e2ff0b171b6fae5d0cc47e855429d21ac389` |
| `figures/fig3_zeroshot_transfers_and_models.png` | 426,847 | `a608d1273d89c99bfca25627e3c690fb2391cb2714c0ad907dd131bfe594e523` |
| `figures/fig4_adversarial_mocks_and_outliers.png` | 865,909 | `16f33fc81580b94647e80cc0999611db7d8cbce297c2f15c43e4bdcaa4cc1878` |
| `outputs/bcu_xray_mechanism_predictions.csv` | 220,998 | `46ecabc1a535eda0246fc960f64a8a235e5454612f99ab6c3e3eb53a1e8aee82` |
| `outputs/dual_obs_decoupled_outliers.csv` | 1,857 | `e5bab6b25a4b4b07dcc4087c5f8ed4b4688f8a4acbe297f82c2b2dacb538c869` |
| `outputs/observatory_model_comparison.csv` | 3,625 | `a6feb7217c71c417a93466b479d83d8da3bd487aaefcd8a10fe4abec1f381f10` |
| `outputs/oof_predictions_all_models.csv.gz` | 823,224 | `a1a943c0242937cfcd81c7c3baa728f796bc47c81dd8321f4e27972916c81d39` |

All four PNGs decoded. Fig1 through fig4 were 3780 x 2760, 4140 x 1440, 4200 x 1740 and 3960 x 2760 pixels, respectively. Their shared title metadata still identifies V5. Among 31 top-level pipeline definitions, 27 had identical abstract syntax trees in all five releases. The differences were in `validate_frozen_inputs`, `classify_scale_v1`, `run_pipeline` and `main`. From feature construction onward the V8 to V9 textual changes were the revision, version, help strings and temporary prefix. In separate comparisons substituting only the release identifier in verified metrics or the revision in either verdict recovered byte parity with each predecessor. These JSON comparisons are normalized. The 16 comparisons above have no normalization.

For each of V5 through V9 I decoded 17 plain files and all five inflated CSVs as strict UTF-8. V9 contained 7,510,921 decoded bytes. There were zero occurrences of U+2013 or U+2014, including escaped forms in decoded JSON keys and strings, and zero cache directories. P, Q, G, both verdicts and `outputs/verified_metrics.json` passed a separate [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259#section-6) reader. I also rejected duplicate object keys, non-finite numeric conversions and unpaired surrogate values. Python's default acceptance of NaN and Infinity was disabled. Extending the same checks to V1 through V4 gave 179 UTF-8 files across all nine versions, including 34 compressed tables, zero disallowed dashes and 51/51 strict JSON files.

### Sequential outer Win32 measurements

I measured on Windows 10 build 19045 with 64-bit CPython 3.12.0, pywin32 312, NumPy 2.3.5, pandas 3.1.2, SciPy 1.18.0, scikit-learn 1.9.1, Matplotlib 3.10.8. Each attempt used the project interpreter and an independently copied and verified 26-file bundle under `D:/tmp_astra_hunt_multiwave_r9/`. The measured command was

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin 0dc7dd9f149044cc52d6e259b3365ffad857f7cea6340f98767253b83fbd81aa
```

I gave each attempt empty personal, temporary, application-data and Matplotlib/cache directories. I removed `PYTHONPATH`, disabled user site and bytecode, set UTF-8, hash seed 0, OMP and MKL threads 1, set HTTP, HTTPS and ALL proxy to loopback port 9 and emptied `NO_PROXY`. Cold here means fresh application inputs, processes and writable directories. OS page cache was shared. Proxy settings alone cannot prove OS-wide network isolation.

I created a new, empty, uncapped Job Object for each command and redirected stdout and stderr separately. I called `CreateProcess` with `CREATE_SUSPENDED` and `CREATE_NO_WINDOW`, assigned the root, checked membership and one active process, and resumed with previous suspend count 1. I waited for root exit, then polled [`ActiveProcesses`](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_accounting_information) to zero. I read [`PeakJobMemoryUsed`](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information) before closing the outer handle. The limit is 419,430,400 bytes. The outer job includes the verifier and its descendants. No acceptance decision uses a sampled working set or the verifier's own child peak.

| Attempt | Root PID | UTC start to drain | Seconds | Active / total | Outer peak B | MiB | rc | Out / err B | Inner reads of 20 | Outer files of 26 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 9420 | 17:46:15.502 to 17:55:17.587 | 542.083 | 1 to 0 / 10 | 347,836,416 | 331.72266 | 1 | 344 / 1614 | 9 / 0 | 26 |
| 2 | 13536 | 17:55:20.025 to 18:19:18.348 | 1438.319 | 1 to 0 / 49 | 349,265,920 | 333.08594 | 0 | 1056 / 0 | 20 / 20 | 26 |
| 3 | 18708 | 18:19:20.314 to 18:35:47.296 | 986.979 | 1 to 0 / 49 | 349,511,680 | 333.32031 | 0 | 1056 / 0 | 20 / 20 | 26 |

The first attempt ended during inner cold 1. [Verifier line 781](bundle_p2_v9/verify_offline.py#L781) reported a NumPy `_ArrayMemoryError` allocating a 481 by 490 float64 array (1.80 MiB) at [pipeline line 1618](bundle_p2_v9/reproduce_all.py#L1618), called from line 4162. There was high system commit use near the failure. I cannot identify the precise cause from these observations. The job remained below the requested ceiling. This failure is excluded from the passing pair and retained in the table. I used fresh copies and the same command for the subsequent attempts.

Attempts 2 and 3 are Cold 1 and Cold 2 for the outer test. Sealed == Cold 1 == Cold 2 on 26/26 paths and complete byte strings. Each invocation reported `ALL_OFFLINE_CHECKS_PASSED!` and zero stderr on both internal generations. The table below records their own inner timings and child peaks for comparison.

| Outer attempt | Inner 1 s | Inner 2 s | Maximum child MiB | SHA-256 of outer stdout |
| --- | --- | --- | --- | --- |
| 2 | 521.3 | 517.9 | 302.81 | `510179122f9f126ea95d227d61727a32f886537d1acfc744e996ba010d16dd08` |
| 3 | 348.2 | 348.3 | 302.16 | `887b93e521e5b81fdabb3ad2db30f3a4558d1e061f00bf335be9ff75244564e0` |

The distinction between 26 and 11 matters. I compared the complete outer trees to the seal before launch and after job drain, including the verifier, manifest and four Markdown documents. [The inner verifier](bundle_p2_v9/verify_offline.py#L747) seeds only the pipeline and eight inputs, produces 11 files including both verdicts, and compares all 11 to the seal and to each other. In addition, an observer outside the measured job read transient files with sharing for read, write and delete and compared their actual bytes to the seal before cleanup. Its per-tree counts above reflect individual files observed equal, independent of the inner status text. The six remaining outer files are fixed inputs to the audit.

## 3. Direct replay of R8-1 and extension of the boundaries

I logged 882 direct calls across nine series, counting repeated controls and precision variants. Of these 182 returned, 682 raised V and 18 raised `_csv.Error`. Six of those 18 used the default CSV limit and 12 used deliberately changed limits. No `TypeError` escaped. The totals exclude the T4c trace, extra pristine feature baselines, the short reproducer and full replays.

### 3.1 Grammar and sample preservation

The [constants](bundle_p2_v9/reproduce_all.py#L53) and [full match](bundle_p2_v9/reproduce_all.py#L337) agree with the requested grammar.

```text
^[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?$
```

The explicit token limit is 256 characters and the absolute explicit decimal exponent limit is 308. A separate finiteness test handles overflow within that exponent bound. For exact fields the code compares the rational with zero, and on the fast path it checks nonzero mantissa digits when the binary result is zero. This preserves representable subnormals. Nonnegativity applies to the specified physical quantities. Empty measurements are governed by presence and cross-table constraints. The five `tid` fields have a separate canonical unsigned integer grammar.

| Single populated field | Underscore spelling | Additional trial | Outcome |
|---|---|---|---|
| M `fx_csc` 58 | `5.973_966081066452e-12` | first digit U+FF15 on original | V, V at 541 and 351 |
| M `fx_erass` 8 | `4.072_82037e-14` | first digit U+FF14 | V, V at 541 and 351 |
| M `sep_wise` 1 | `0.181_96129295257893` | first digit U+FF10 | V, V at 541 and 351 |
| X `b_flux_bb_ap` 58 | `5.973_966081066452e-12` | first digit U+FF15 | V, V at 609 and 351 |

The CSC and WISE underscore pairs reproduced the edited M and P hashes published in [R8](ASTRA_R8_HUNT_MULTIWAVE_AUDIT.md#L40). Each malformed spelling stopped before pandas and before any response or fold could be lost. The WISE `e0` control returned the same value and membership. No changed archive was silently fitted on these paths.

* I put `1_0` into one populated field of each of the 54 loaded M columns, three additional M columns, four X columns and C separation. All 62 raised V.
* I tried 15 invalid strings on each of M `fx_erass` 2, M `fx_csc` 58, X `b_flux_bb_ap` 58, C `sep_arcsec` row 0 and M `er_p5` 2. These covered `1e500`, `1e-309`, `0e309`, `0e-309`, `2e308`, both signs of `0.0000000000000001e-308`, 257 digits, `NaN`, `Inf`, trailing junk, internal space, an Arabic-Indic exponent digit, NUL and an underscore. All 75 raised V. A separate 257-character M `sep_er` token at 2 also raised V. At precision 7, 257 digits, the two over-limit exponents and underflow each raised V at all three original M sites (12/12).
* At M `fx_erass` 8 the boundary controls `0e-308`, `0e+308`, `1e-308`, `1e+308`, `1.7976931348623157E308`, `.1`, `+.1e+00`, `1.`, `-0.`, `+000.000` and 256 digits returned. Near zero, `0.0000000000000002e-308` raised V. Replacing the final mantissa digit with 3 or 5 produced the least positive binary64 and returned. Section 1 gives the upper-length exception.
* For M and X separately at CSC 58, `5.9739660810664520e-12`, `0.000000000005973966081066452` and `+5.973966081066452E-012` returned at all three precisions. `5.974e-12`, `5.973966081066453e-12` and `5.97396608106645200000000001e-12` each raised V at [621](bundle_p2_v9/reproduce_all.py#L621), including differences smaller than binary64 resolution. Total 18 exact returns and 18 correct rejections.

### 3.2 All loaded numeric columns

I enumerated the following sets independently and compared them to the production declarations and actual numeric dtypes. M also loads 16 string columns. X loads 14 others. The additional nonnegative M fields are `er_p5`, `sx_rate_fb` and `fx_rxs`, with 1,447, 1,643 and 1,268 populated values, respectively. C adds `sep_arcsec`. The grammar claim does not extend to every ancillary quantity in the 141-column master.

```text
M (54)
assoc_ra assoc_dec bii lii analysis_flags energy_flux pl_index variability_index
ebv_sfd z_4lac nu_syn nufnu_syn er_ext fx_erass er_p1 er_p2 er_p3 er_p4 sep_er
fx_2sxps sx_rate_sb sx_rate_mb sx_rate_hb sep_2s fx_xmm sep_xmm fx_csc sep_csc
rxs_rate sep_rxs fx_bat gamma_bat sep_bat f1400 sep_nvss f843 sep_sumss z_mq sep_mq
f144 sep_144 w1mpro w2mpro w3mpro w3snr ext_flg sep_wise gaia_plx gaia_plx_err
gaia_pmra gaia_pmra_err gaia_pmdec gaia_pmdec_err sep_gaia

X (4)
b_flux_bb_ap b_flux_plaw_ap er_p1_detml er_p4_detml
```

On each pristine return at decimal precision 7, 28 and 80 I matched the ordered string keys to tids 0 through 3601, then compared raw nonempty fields against `notna()` over all 327,782 positions of the 70, 18 and 3 returned M, X and A columns. String values matched after representing missing fields as empty strings. For every numeric series I checked `is_numeric_dtype`, finiteness, and the unsigned 64-bit view of each populated value against the binary64 parsed directly from the raw token. I compared the actual set of tids where `safe_log10` is finite to the independently positive rational tokens for all 58 columns, including ones whose log has no physical use. Finite logs also agreed with `math.log10` to relative and absolute tolerance `1e-14`.

| Frame | Numeric fields | Numeric positions | Populated | Strictly positive | Zero | Negative zero | Mask, bit or log-set differences |
|---|---:|---:|---:|---:|---:|---:|---:|
| M | 54 | 194508 | 119902 | 103962 | 7750 | 9 | 0 |
| X | 4 | 14408 | 3377 | 2925 | 452 | 0 | 0 |

All 123,279 populated binary64 values matched. Negative zeros occurred in `z_mq` (1), `gaia_pmra` (2) and `gaia_pmdec` (6). The production [positive-mask assertion](bundle_p2_v9/reproduce_all.py#L700) covers exactly the following 13 M columns. Here are the raw counts and my direct log-mask results.

| M column | Present | Zeros | Raw positive | Finite log | Symmetric difference of tids |
| --- | --- | --- | --- | --- | --- |
| `fx_erass` | 1447 | 0 | 1447 | 1447 | 0 |
| `er_p1` | 1447 | 141 | 1306 | 1306 | 0 |
| `er_p2` | 1447 | 18 | 1429 | 1429 | 0 |
| `er_p3` | 1447 | 23 | 1424 | 1424 | 0 |
| `er_p4` | 1447 | 313 | 1134 | 1134 | 0 |
| `fx_2sxps` | 1639 | 1 | 1638 | 1638 | 0 |
| `sx_rate_sb` | 1643 | 12 | 1631 | 1631 | 0 |
| `sx_rate_mb` | 1643 | 2 | 1641 | 1641 | 0 |
| `sx_rate_hb` | 1643 | 17 | 1626 | 1626 | 0 |
| `fx_xmm` | 278 | 0 | 278 | 278 | 0 |
| `fx_csc` | 242 | 0 | 242 | 242 | 0 |
| `rxs_rate` | 1303 | 0 | 1303 | 1303 | 0 |
| `fx_bat` | 114 | 0 | 114 | 114 | 0 |

For `fx_csc` 58 and `fx_erass` 8 I recovered log10 values -11.223737247558388 and -13.390104743863944. The four named Swift blanks (826, 983, 2131, 2462) and 19 named CSC blanks remained missing. The named Swift zero at 3149 remained populated and outside the positive set. The sealed result and the universal sign-bit failure in section 1 are compatible.

### 3.3 Whitespace by table

All 698,203 data cells and the five headers were clean on the seal. I added a single leading or trailing ASCII space to one data cell in every column, one edit per copy. I refreshed all map digest references in P and Q when testing K. Its independent code pin still fires first.

| Table | Rows x columns | Data cells | Trials, both sides | V | First failing line |
|---|---|---:|---:|---:|---|
| M | 3602 x 141 | 507882 | 282 | 282 | [517](bundle_p2_v9/reproduce_all.py#L517) |
| X | 3602 x 18 | 64836 | 36 | 36 | 570 via [412](bundle_p2_v9/reproduce_all.py#L412) |
| A | 3602 x 3 | 10806 | 6 | 6 | 630 via 412 |
| K | 3602 x 2 | 7204 | 4 | 4 | [429](bundle_p2_v9/reproduce_all.py#L429), fixed digest |
| C | 21495 x 5 | 107475 | 10 | 10 | 833 via 412 |

In 20 additional trials, M `assoc_name` 166 (`RX J062308.0-643619`) and `vlbi_assoc_name` 3 (`RFC J1026-8543`) each failed on both sides for ASCII space, tab, LF, nonbreaking space and U+2003. The four exact [R8 examples](ASTRA_R8_HUNT_MULTIWAVE_AUDIT.md#L95) are closed. The loops cover every data field, including unselected fields. Four K edits provide evidence of digest enforcement only. Several diagnostics refer to a data row or the map digest, so the blanket claim of field and tid diagnostics is too broad.

For clarity, I separately padded the **column labels** on the left and right. M `assoc_name` failed twice as a missing required column. Headers `vlbi_assoc_name` and `ra` returned on both sides. [Header validation](bundle_p2_v9/reproduce_all.py#L276) checks uniqueness and required names. Document the universal trim rule as applying to data cells. Include header tokens in that check if the intended assertion covers them too.

### 3.4 Exact predicates and the long-token grid

I selected the same single-neighbor real candidates as [R8](ASTRA_R8_HUNT_MULTIWAVE_AUDIT.md#L175). For each raw M separation `m` and tolerance `t` I wrote C as `m + sign * (t + epsilon)` for both signs. I generated 40-place decimal strings by integer arithmetic, checked the exact difference independently, and used `decimal.localcontext(prec=p)` only around the production call. The first ten rows use `t = 1/100000` arcsec. The final two use `t = 2/10000` arcsec for the tangent-plane master convention. Counts and largest gaps are independently reconstructed on the seal.

| Catalog | M field | Test tid | Radius, arcsec | Real parents | Sealed max absolute gap, arcsec |
|---|---|---:|---:|---:|---:|
| eRASS1 | `sep_er` | 2 | 15 | 1447 | 4.994396178e-7 |
| Swift_2SXPS | `sep_2s` | 2 | 10 | 1643 | 4.9994787045e-7 |
| 5XMM_DR15 | `sep_xmm` | 9 | 7 | 278 | 4.986741843e-7 |
| Chandra_CSC22 | `sep_csc` | 58 | 5 | 261 | 4.9807764195e-7 |
| ROSAT_2RXS | `sep_rxs` | 2 | 25 | 1303 | 4.99607057e-7 |
| Swift_BAT157m | `sep_bat` | 123 | 10 | 114 | 4.676493825e-7 |
| NVSS_1.4GHz | `sep_nvss` | 133 | 15 | 2975 | 4.9966886004e-7 |
| SUMSS_843MHz | `sep_sumss` | 0 | 15 | 731 | 4.99840021e-7 |
| LoTSS_DR3_144MHz | `sep_144` | 239 | 10 | 1800 | 5.0031936e-7 |
| Milliquas_v8 | `sep_mq` | 2 | 5 | 2620 | 4.9967213591e-7 |
| AllWISE | `sep_wise` | 1 | 5.1 | 3440 | 1.232950889403e-4 |
| Gaia_DR3 | `sep_gaia` | 0 | 3 | 3227 | 1.438945941564e-4 |

| Precision | Pristine | Exactly t, both signs | t + 1e-40, both signs | BAT below | BAT equal | BAT above |
|---:|---|---|---|---|---|---|
| 28 | returns | 24/24 return | 24/24 V | returns | returns | V |
| 7 | returns | 24/24 return | 24/24 V | returns | returns | V |
| 80 | returns | 24/24 return | 24/24 V | returns | returns | V |

All 72 outside cases stopped at [981](bundle_p2_v9/reproduce_all.py#L981) on the intended catalog, including eRASS1 tid 2 with `1.3226409303314732000000000000000000000001`. No precision-7 call was diverted by R8's unrelated eRASS1 tid 7 failure. I checked the inclusive [BAT tie](bundle_p2_v9/reproduce_all.py#L998) at tid 612, leaving the stored choice `SWIFT J0428.8-3805` in place. All three over-limit cases stopped at 1000.

| Other, SWIFT J0428.6-3788 | Stored, SWIFT J0428.8-3805 | Exact difference, arcsec |
|---|---|---|
| `0.0000010000000000000000000000000006` | `0.0000010010000000000000000000000003` | 1e-9 minus 3e-34 |
| `0.0000010000000000000000000000000003` | `0.0000010010000000000000000000000003` | 1e-9 |
| `0.0000010000000000000000000000000006` | `0.0000010010000000000000000000000009` | 1e-9 plus 3e-34 |

At precision 7 I also exceeded each catalog ceiling by `1e-40`. All 12 failed at [858](bundle_p2_v9/reproduce_all.py#L858) even though each binary64 conversion equaled its ceiling. AllWISE east tid 3 at 3 arcsec and tid 1 at 5 arcsec passed just below and exactly at each cut, then failed the archived count at [1094](bundle_p2_v9/reproduce_all.py#L1094) just above it. The perturbation was again `1e-40`. The [rational constants](bundle_p2_v9/reproduce_all.py#L70), raw token conversion and fraction subtraction explain context independence for the enumerated CSV predicates.

## 4. Archive consistency, T4c and trust boundary

### Independent archive reconstruction

I joined M, X, A and K in frozen ingestion order, obtaining 3,602 distinct LAT names and 1,201 stride-3 parents. Grouping by catalog, mode and tid, I verified all 21,495 unique four-part keys including match name. The 20,310 real, 634 east and 551 west rows met the indicated radii. The 19,839 real parent-catalog incidences matched the master presence and separation sets one for one. For the nine catalogs with stored counterpart identifiers all 13,513 names were at the exact minimum. The BAT pair above is tied at zero on the seal. The 59 east and 74 west detailed records in the first ten catalogs reproduced the control lists, names, multiplicities and distances.

Across the six M X-ray groups and four X groups I found zero orphaned values among 39,926 populated M dependent cells (45 columns) and 12,647 X cells (13 columns). All four shared name columns matched, including 3,629 populated pairs. All 242 CSC broadband measurements were rationally identical across M and X. The presence sets for W1, WISE separation, A designation, A quality code and real WISE match agreed on 3,440 parents. All populated quality codes matched `[ABCUXZ]{4}`.

| AllWISE cut, arcsec | Full real / east / west | Stride-3 real / east / west |
|---:|---|---|
| 3 | 3386 / 151 / 135 | 1121 / 40 / 46 |
| 5 | 3439 / 415 / 349 | 1142 / 123 / 127 |
| 5.1 | 3440 / 426 / 363 | 1143 / 126 / 131 |

Increasing the cut from 5 to 5.1 arcsec adds one real parent and 25 shifted incidences in aggregate. The shifted counts measure susceptibility to positional confusion. A shifted counterpart rate cannot establish the false association probability for a particular LAT source. Pointed coverage, sky density, shared counterparts and catalog selection all matter.

### What the suite actually executes

I separately extracted the literal [`tf_script`](bundle_p2_v9/verify_offline.py#L819) from the verifier AST and executed it with a recording wrapper around the original validator. The wrapper logged each disposable path, byte and typed field changes, precision and outcome, re-raised the original exceptions, verified the post-call bytes, and checked directory removal at the end. I compared the control and probe names to V8. The measured outer runs use the untouched verifier without this wrapper.

| Evidence | SHA-256 |
|---|---|
| `verify_offline.py` | `30d8e4ee78d1e36d7dd60741f76f4faaf232237e78b99f94be88e298ccd7df2d` |
| `reproduce_all.py` | `4f62c4d6d9732de3b7b102f62c07433d80c39a041da6d2b0816ba1b6c958da19` |
| Extracted script, 37,705 characters | `a042b9aa77642f27fdd67d1ad75a2cf6d53427374d0e9f2d07c407502ce5df42` |

I observed 107 distinct disposable paths. The original T4 negative flux at tid 2 failed at 386. The next **nine controls returned** in order. These were untouched, recompressed C, reformatted JSON, equivalent CSC decimal, exact spherical and WISE boundaries, BAT `5e-10` tie, exact long BAT tie and pristine precision 7. The first seven names were the V8 prefix. On the untouched return [lines 976 to 980](bundle_p2_v9/verify_offline.py#L976) additionally check three dtypes, two individual positive IDs and the 242/1447 counts. Section 3.2 supplies the independent full-column and bit checks.

All **97 distinct negative mutations** had changed inputs, unique changed-file digest sets and exact V, with the original 84 names as a prefix. The split is 5, 18, 28, 33 and 13 from the successive expansions. [Lines 1385 to 1394](bundle_p2_v9/verify_offline.py#L1385) fail on normal return or any other concrete class. The latest 13 include five spelling probes, four padding probes, two long-angle probes, exponent 500 and length 257. T4c exercises a representative subset of the full domain. The complete negative trace appears in the appendix.

### Semantic limits and the external pin

* Rebuilding the grouped parent, service, ADQL, key, stride, geometry, radius and mapping contract in sorted compact UTF-8 JSON produced `76a52170852a05e6e021bf4c14d86ed5c1dfbc63e875b00a774788c88559739f`. I count 14 queries and 102 mapping keys with 103 destinations. This establishes frozen recipe identity. I did not repeat the live archive queries or verify the upstream dust pixelization.
* I counted 4,292 integer and 147 float leaves in P, 282 and 67 in Q, and 215 integers in G. The R8 exhaustive [4,788-path P/Q experiment](ASTRA_R8_HUNT_MULTIWAVE_AUDIT.md#L289) is predecessor evidence. I used the V9 regression probes and an independent leaf census here. Each of the 23 specified G counts converted to an equal-valued float separately raised V. Converting the other 192 together returned. Swapping legal Swift flags between tids 2 and 7 or 2 and 666, and a legal A `AAAA` edit at tid 1, also returned as disclosed.
* On full copies I ran `--verify-pin` with `--check-manifest` on 287 changed direct trials. All exited 2 with zero stdout. The pristine control exited 0. I also appended data separately to every payload and the manifest, using harmless comments for scripts. The [pinned verifier](bundle_p2_v9/verify_offline.py#L173) alone caught 26/26. Appending one LF to README and updating its manifest entry passed the local manifest check, while the independent pin still rejected it.
* The scope statement about external custody is correct given a trusted verifier and externally held digest. The seal authenticates the specified bytes relative to that digest. It cannot certify the truth of live archives or the semantics of every allowed substitution. I checked the verifier bytes externally before execution.

## 5. Physical and statistical challenge

### 5.1 What was measured

My graded statement is that **in the frozen, selected, between-source samples, a specified sigmoid regression of log X-ray response has opposite fitted GeV photon-index slopes at low and high radio/IR score in disjoint West eRASS1 and East 2SXPS samples, and the fitted center moves upward from the soft to the hard endpoint in each full paired sample**. The projections condition on catalog values and finite positive responses. A change of flux in an individual jet, an intrinsic SED transition and an instrument-independent population derivative all require additional evidence.

I rebuilt the analysis using CSV dictionaries, an eigensolve of the standardized feature cross-product, independent distance quadrature and design matrices, without importing either release script for these refits. From 3,602 parents I recovered 18 astrometric vetoes, 3,584 survivors and 3,371 complete states, 1,619 at Galactic longitude at least 180 degrees (West) and 1,752 East. The primary subsets with positive flux were 1,377 and 805 with zero shared LAT IDs. The parents include 1,407 BLL, 1,323 BCU and 783 FSRQ labels, plus 89 others. Class mixture matters.

I used standardized `(-alpha_RW1, W2-W1, W3-W2)` with the frozen dust corrections and flux conventions. The first component had loadings (0.566416, 0.573841, 0.591506) and explained 72.6913% of the variance. The 500 SUMSS fallback rows use 843 MHz flux in the nominal 1.4 GHz definition. This score depends on the archive sample. Given the low-energy design, LAT flux and variability, the fitted coefficient on the LAT power-law photon index is

```text
b(s) = b_L + (b_H - b_L) expit((s - s_c) / w)
s_0  = s_c + w log(-b_L / b_H)   when b_L and b_H have opposite signs.
```

The midpoint `s_c` generally differs from the slope zero `s_0`. All three centered LAT regressors interact with the same sigmoid. The coefficient is a partial slope in that model. It does not isolate a unique emission component.

I used cubic splines at training quantiles with linear extrapolation, pivoted QR to remove the fixed design, analytic derivatives for the profiled residual sum of squares and a final SVD fit. My box search used L-BFGS-B in center and width scaled by the 5th to 95th percentile span. The center ranges over this interval and width over 0.04 to 1 times the span. For observed responses I used seven equally spaced centers at two initial relative widths (0.04, 0.275). This gives a solver check independent of the [three-start Nelder-Mead procedure](bundle_p2_v9/REPORT.md#L66).

D31, D3B and D3A below subtract BIC(M3) from the respective BIC of M1, the bilinear rival and the additive nonlinear photon-index rival. I used `n ln(RSS_rival/RSS_3)` less 5, 2 and 0 times `ln(n)`, respectively. Positive favors M3. The 20-column primary M1 design has rank 16. M3 has 19 linear directions plus two shape parameters. The additive spline has rank 21.

| Response | N | b_L | b_H | s_c | w | s_0 | D31 | D3B | D3A |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `eRASS1_West` | 1377 | 0.518 | -1.437 | 0.347 | 0.182 | 0.161 | 217.69 | 75.46 | -15.08 |
| `2SXPS_East_Disjoint` | 805 | 0.853 | -1.718 | 0.515 | 0.181 | 0.388 | 172.20 | 43.18 | -8.29 |
| `2SXPS_AllSky` | 1577 | 0.848 | -1.658 | 0.447 | 0.199 | 0.313 | 309.26 | 77.61 | -59.05 |
| `5XMM_DR15` | 262 | 1.135 | -1.681 | 0.861 | 0.195 | 0.784 | 52.26 | 19.45 | 6.35 |
| `Chandra_CSC22` | 231 | 0.650 | -1.708 | 1.220 | 0.389 | 0.844 | 25.70 | 3.49 | 7.75 |
| `ROSAT_2RXS` | 1200 | 0.341 | -0.986 | 0.667 | 0.297 | 0.352 | 104.19 | 15.40 | 20.45 |
| `Swift_BAT_157m` | 111 | 0.689 | 5.024 | 2.174 | 0.193 | none | -13.98 | -3.94 | 5.02 |
| `Luminosity_eRASS1_West` | 967 | 0.615 | -1.445 | 0.616 | 0.254 | 0.399 | 159.03 | 43.55 | -7.60 |
| `Luminosity_2SXPS_East` | 680 | 0.904 | -1.609 | 0.506 | 0.185 | 0.399 | 162.10 | 23.52 | 20.62 |
| `Luminosity_2SXPS_AllSky` | 1292 | 0.929 | -1.656 | 0.527 | 0.240 | 0.389 | 297.51 | 54.31 | 3.36 |

Across the ten rows the largest absolute differences from the six-decimal archive were below `5.20e-7` for either slope and `4.40e-7` for D31. The primary widths sit at the floor. [The release](bundle_p2_v9/REPORT.md#L69) reports 4,762 of 7,286 widths within 0.5% of the floor. Center and width are unidentified when the interaction vanishes. Local termination and nominal BIC differences do not furnish a regular likelihood-ratio significance or establish a globally preferred shape.

### 5.2 Rival explanation and common support

The pooled M1 slopes are -0.345 West and -0.182 East. The respective correlations of state with photon index are -0.703 and -0.742. Smooth curvature in the photon-index marginal can therefore resemble a changing conditional slope as the support moves across state. I refit separate tail regressions, rebuilding the design on each subset. Entries are slope, HC3 standard error and N.

| Support | West, s below -0.1 | West, s above 0.8 | East, s below -0.1 | East, s above 0.8 |
|---|---|---|---|---|
| Full | +0.498 (0.068), 658 | -1.280 (0.129), 501 | +0.693 (0.113), 370 | -1.434 (0.144), 328 |
| 1.9 < Gamma < 2.4 | -0.182 (0.184), 281 | -1.032 (0.326), 273 | +0.236 (0.282), 202 | -1.322 (0.378), 169 |

The East low-tail maximum leverage is 0.999057 (tid 2025). In the overlapping photon-index window the full window fits have D31 = -21.807 (706 West) and +2.409 (458 East). The positive low-tail slope is poorly constrained there. On the full primaries the equal-count additive competitor wins BIC by 15.084 and 8.287. Out-of-fold (OOF) RMS in dex is 0.43453 versus 0.43465 West and 0.44709 versus 0.45400 East for additive versus M3. The paired M3 loss advantage over additive, divided by its estimated standard error, is -0.021 and -0.915. [Adding interactions to the curved baseline](bundle_p2_v9/README.md#L26) gains BIC in West (+19.11) and loses in East (-5.99). A unique state interaction remains unresolved.

I counted 212 states with W1 to W3 upper-limit code U, including 75 and 32 primary rows, and one with Z. Relearning the score on 3,158 ABC-only parents gave

| Selection | West N, low to high, D31, D3A | East N, low to high, D31, D3A |
|---|---|---|
| First three bands ABC | 1302, +0.522 to -1.538, +230.260, +9.715 | 772, +0.836 to -1.830, +184.977, +3.514 |
| Joint strict IR, 1653 parents | 673, +0.387 to -1.614, +101.017, -8.638 | 409, +0.664 to -1.691, +67.870, +11.233 |
| BLL and FSRQ, baseline score | 921, +0.638 to -1.549, +148.094, -66.447 | 677, +0.859 to -1.765, +166.265, -1.602 |
| NVSS, baseline score | 948, +0.503 to -1.614, +119.895, -6.502 | 804, +0.860 to -1.716, +172.566, -8.464 |

The strict IR row further requires `cc_flags=0000`, `ext_flg=0`, separation at most 1 arcsec, zero LAT flags and W3 S/N at least 3. My West ABC solution improves the sealed D31 of +230.21 slightly, matching the prior [documented optimization sensitivity](bundle_p2_v9/REPORT.md#L69). Relative performance against the curved rival depends on the mask. XMM with summary flag 0 alone gives D31 = -4.90 (109). CSC with all three flags explicitly F gives -2.49 (112) on the broadband aperture flux. BAT at 14 to 195 keV has D31 = -13.98 at the upper center bound. Its extreme fitted high slope is weakly constrained. This is negative model-selection evidence within the BAT sample, insufficient to locate a physical cutoff.

### 5.3 Prediction, transfer and selection

I recovered all 8,502 distinct sample/tid pairs, 21 fields, 10 sample definitions, five fold labels and 2,490 distinct IDs in the [OOF export](bundle_p2_v9/outputs/oof_predictions_all_models.csv.gz). Recomputed targets differed by at most `5.00e-9`. Squaring the rounded residuals reproduced 68,016 losses to `3.93e-8`, and rebuilding 200 RMS, residual R-squared and paired-loss summaries agreed to `5.01e-7`. The 7 by 47 observatory table reconciled. On both primaries I refit all eight OOF predictors, including the histogram gradient booster. Maximum prediction differences were `5.70e-8` West and `3.06e-8` East or smaller.

Residual R-squared here is `1 - SSE(model)/SSE(M0)`. The z statistic uses the paired loss difference M1 minus M3 divided by its estimated standard error. Fold fits share training observations. These z values are descriptive performance statistics. They cannot be treated as independent detection significances. For a further test I learned PCA and preprocessing solely from each training subset. I also held out six Galactic latitude bands with edges -50, -30, 0, 30 and 50 degrees.

| Split | West residual R-squared, z, RMS M3 / additive | East residual R-squared, z, RMS M3 / additive |
|---|---|---|
| Archived five folds | 0.22167, 6.250, 0.43465 / 0.43453 | 0.25470, 6.360, 0.45400 / 0.44709 |
| Train-only transformations, same folds | 0.22126, 6.240, 0.43507 / 0.43479 | 0.25771, 6.343, 0.45217 / 0.44609 |
| Leave latitude band out | 0.23068, 6.527, 0.43400 / 0.43144 | 0.27057, 6.435, 0.44308 / 0.44104 |

M3 beat M1 on all 12 held-out latitude bands. It beat the additive model on 3/6 per primary. My unadjusted West to East transfer gave 0.173720 and z = 4.01756, reverse 0.160751 and z = 2.76484. Learning the score from training alone gave 0.174057 and 0.162079. The reverse recentered figures (0.183758, z = 3.74664) use target residual means and require a distinct interpretation. West to East XMM gave 0.240517 and NVSS to SUMSS-only in West gave 0.302025. Flux-to-ROSAT rate transfers gave only 0.00936 and 0.00135 unadjusted. Instrumental bandpass, units, response, absorption, variability and targeting preclude treating these transfers as a calibrated universal flux law.

I rebuilt five-fold catalog-availability logistic fits using seed 42, C = 10, 13 candidate centers between 0 and 1.2 and width 0.35. The bits per source gained over the linear model were 0.018624 (West, z = 3.190), 0.037817 (all-sky ROSAT, z = 6.238), and 0.005122 (East, z = 1.162). An additional logistic regression check initially hit the 500-iteration limit at tightened tolerance. I repeated it at `tol=1e-10` with a 6,000-iteration allowance, warning errors enabled and convergence checked. With train-only transformations the gains became 0.017599, 0.037555 and 0.005023. Against an additive curved-index logistic rival the latter three advantages were -0.004917, +0.003743 and -0.002519. Availability includes 1,377/1,619 West, 1,200/3,371 ROSAT and 806/1,752 East. It mixes targeting, exposure and detection. A flux-censoring analysis would require source-specific limits. Shared redshift, distance factors, redshift selection and assumed spectral conversions also limit the luminosity interpretation.

Using a common sign and a minimum absolute robust residual of 2.5 in both instruments, I recovered the six ranked tids in the dual export (166, 1183, 2722, 824, 485, 315). Three of those six clear 3.0 in both. Across 742 shared broadband measurements, robust residuals correlate at 0.688 and their sum divided by square root of two has SD 1.427. I would use that statistic for prioritization only. Tid 2722 also has IR code `AAUU`. All 1,167 BCU IDs and score bands matched, with 706 low, 73 intermediate and 388 high. Both sigmoid weights agreed within `5.7e-7`. These weights describe fitted location on the score axis. They have no demonstrated calibration as probabilities of jet mechanisms.

### 5.4 Paired endpoint shifts and a shared-source challenge

I refit the soft and hard responses on identical IDs per instrument. With the fixed baseline design I used paired resampling of rows, recomputing the center box from each draw. I replicated the seed-42 stream after the seven sets of 60 band draws. I used 10 initial shapes per bootstrap fit. The table gives hard minus soft and the 2.5% and 97.5% quantiles of 200 center differences per row.

| Selection | N | Center change | Zero change | Bootstrap SD | Center quantiles | Center <= 0 | Both zeros finite |
|---|---:|---:|---:|---:|---|---:|---:|
| 2SXPS HB minus SB | 1554 | +0.249586 | +0.234258 | 0.07366 | +0.0902, +0.3494 | 0 | 200 |
| 2SXPS East only | 790 | +0.119238 | +0.151127 | 0.07947 | +0.0342, +0.3576 | 0 | 200 |
| eRASS1 p4 minus p1 | 992 | +0.366353 | +0.409091 | 0.15007 | +0.1218, +0.6836 | 0 | 200 |
| eRASS1 p3 minus p1 | 1222 | +0.077430 | +0.079286 | 0.06553 | -0.0340, +0.2262 | 14 | 200 |
| 2SXPS only, excluding shared IDs | 965 | +0.151330 | +0.168356 | 0.09808 | +0.0367, +0.3845 | 0 | 200 |
| eRASS1 only, excluding shared IDs | 403 | +0.083042 | +0.268890 | 1.50052 | -2.8248, +2.4471 | 86 | 152 |
| Shared IDs, 2SXPS | 589 | +0.468296 | +0.379028 | 0.24830 | +0.0712, +0.9153 | 1 | 200 |
| Shared IDs, eRASS1 | 589 | +0.578192 | +0.559936 | 0.23941 | +0.1365, +0.9116 | 0 | 200 |

For the two full endpoint contrasts, centers moved from 0.33655 to 0.58614 and 0.29228 to 0.65863. The eRASS1 SD differs slightly from the archived 0.15011 under the alternative optimizer. Signs and primary endpoint counts agree. The soft to intermediate result cautions against claiming monotonicity at every energy. On quality-restricted pairs I obtained +0.07176 in East Swift (595 with both detection flags 0) and +0.22829 in eRASS1 (483 with both likelihoods at least 6). The [separate release resampling of ABC parents](bundle_p2_v9/REPORT.md#L161) relearns the score and masks. It reports 0/200 and 2/200 nonpositive center changes on its two quality samples.

**The two full paired samples overlap by 589 tids.** The last four rows are post hoc stress tests using `default_rng(2026122709)` in table order. For the 403 eRASS1-only rows, increasing to 32 starts on the same resamples gave 85/200 nonpositive and SD 1.4823. This instability survives a denser search. Removing the overlap changes the selected population and reduces precision. It challenges an assertion of two independent endpoint confirmations. The disjoint primary flux tests remain intact.

I also constructed a rival with **zero state by index interaction**. For each of the four endpoint responses I fit the additive cubic-index model on the fixed eligible design. I multiplied residuals divided by `sqrt(1-h_ii)` by one random sign per parent shared across both bands and instruments, added the fitted means and refit both centers. I used a 300 by 3,602 Rademacher array, `default_rng(2026122790)`, indexed by tid. This retains within-source residual products conditional on the fitted means, up to the leverage correction. The maximum leverages were 0.987 and 0.716. The unperturbed fitted means themselves projected to shifts of +0.187 and +0.289. Among 300 draws, **106 Swift, 96 eRASS1 and 41 jointly** equaled or exceeded their observed center shifts. This challenges specificity conditional on the fitted rival, leverage adjustment and selection masks. It gives no calibrated probability for the entire hunt.

### 5.5 What the null controls exclude

I independently reconstructed the [West simulations](bundle_p2_v9/reproduce_all.py#L3328) after the same seed-42 band and paired resampling calls. I used 20 starts per fit, including in the smooth bilinear rival. For the flare variance prescription I recovered the paired RMS divided by square root of two as 0.236686 dex. This is a proxy subject to cross-calibration and shared variability.

| Generator | Draws | Median D31 | Max D31 | D31 > 10 | Positive low, negative high |
|---|---:|---:|---:|---:|---:|
| Joint GeV permutation within state deciles | 200 | -27.317 | -3.324267 | 0 | 64 |
| Flux selection plus permutation | 100 | -32.623 | -17.954288 | 0 | 30 |
| Galactic dust plus permutation | 100 | -29.935 | -17.737418 | 0 | 42 |
| Linear plus heavy-tailed flares | 100 | -30.659 | -6.527730 | 0 | 10 |
| Smooth bilinear rival, outside G7 | 100 | +135.332 | +199.590244 | 100 | 100 |

The 500 declared trials reproduce the maximum and zero count. The alternative optimizer gave a mean slope difference of -0.006762 across permutations versus -0.006630 in the archive. I make no claim of bitwise agreement between optimizers. Slopes with the requested signs can occur even for weak fits. In the 100 additional bilinear trials none reached D3B of 25. [The release's additive rival trials](bundle_p2_v9/README.md#L26) also frequently mimic the reversal. G7 is conditional on the first four generators, the West fit, the search and the declared statistic. It gives no global false-positive rate for multiple searches, archive selections, a joint eight-gate decision or the physical mechanism.

## 6. Machine decision and independent grade

I checked the [root](bundle_p2_v9/VERDICT.json) and [output](bundle_p2_v9/outputs/VERDICT.json) verdicts against [the classifier](bundle_p2_v9/reproduce_all.py#L2035) and the [metrics](bundle_p2_v9/outputs/verified_metrics.json). Both files were identical, SHA-256 `92d420c136658366bd1dc1ed937ca1c43f04995e6912ea1142151785c55d50e9`. My independent evaluation of 53 comparisons agreed with all eight keys. Recomputing the classifier reproduced the serialized decision. I then exercised each cutoff at the boundary and on each side using adjacent binary64 values or adjacent integers. All 159 trials switched only the intended gate when required. Nonzero leakage, even one binary64 step from zero, caused disqualification.

| Strict JSON gate | Evidence checked | Result |
|---|---|---|
| G1 | West D31 217.693, D3B 75.464, z 6.250, both slope cuts | `true` |
| G2 | East D31 172.202, D3B 43.176, z 6.360, both slope cuts, independently disjoint | `true` |
| G3 | XMM, CSC and ROSAT sign and D31 cuts, BAT positive endpoints and negative D31 | `true` |
| G4 | Both stored leakage differences 0, unadjusted transfers, reverse recentered and XMM and radio cuts | `true` |
| G5 | Both full-sample center shifts above 0.1, both nonpositive fractions 0 | `true` |
| G6 | Luminosity D31 159.026 / 162.098, OOF residual R-squared 0.304729 / 0.294210, West and ROSAT availability gains | `true` |
| G7 | 0/500 above 10, maximum -3.324267 | `true` |
| G8 | Independent D31 for clean joint (803), 4LAC (1068), LoTSS (804), one-variable (1377) = 129.110, 124.256, 160.646, 166.121 | `true` |

I verified the schema `discovery_classification_scale_v1.0`, hunt ID, exact integer `revision=10` and `gates_passed=gates_total=8`, exact booleans `accepted_discovery=true` and `published_or_pushed=false`, the middle-dot label, A and E2 caps, and status `CERTIFIED_MEASUREMENT_CROSSOVER_LAW`. Substituting integer 1 for each gate individually, floats for the three integer fields, and integers for the two other booleans failed hygiene in 13/13 trials, even with both verdict files changed together. The counterfactual suite returned C and C for its nulls, B for corrupted East transfer and disqualification for leakage. The embedded status records the frozen machine decision. It does not settle the independent release review.

### Prior art, evidence tier and limits

I reconciled the [Gate V0 report](bundle_p2_v9/GATE_V0_REPORT.md#L9) with G's `2026-12-27T05:20:03Z` snapshot (4,277 bytes, SHA-256 `10863663b2c3cc31caa75a46639fb0055ea5cd3ecf51ecc489a914923cd8decd`). Ten distinct submission URLs and body digests recorded HTTP 200 and zero 4FGL or 4LAC mentions. The NEOWISE variability entry records 15 mentions of 2SXPS. These are historical receipts. I have not established current public priority or re-fetched the ten bodies.

The relevant precedents include [Ghisellini et al. on the Fermi blazar sequence](https://arxiv.org/abs/1702.02571), [Marchesini et al. on Swift and Fermi BL Lacs](https://arxiv.org/abs/2004.02968) and [the BlazEr1 eROSITA study](https://arxiv.org/abs/2510.25589). Broad SED trends and comparisons of X-ray and gamma-ray blazar properties have prior art. The defensible increment is a specified, reproducible conditional projection, disjoint primary comparison, paired band contrasts and reusable source-level rival losses. A keyword count cannot establish first discovery of a connection.

* **Impact A, domain PHYS.** The [A anchor](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L26) and the [TIC 146909530 calibration](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L133) support an informative measured reversal with an open cause. Here the reusable measurement lets another analyst test whether conditioning on radio and IR score improves on a pooled linear index slope and whether curvature alone suffices. The evidence supports a change to that comparison practice in this sample. There is no demonstrated change to a shared reference or decisive out-of-sample predictor sufficient for S.
* **Evidence E2 at the stated scope.** The primary split, complementary responses, adversarial controls, competing models, archive reconstruction and replays satisfy the [internal measurement standard](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L39). The signed-zero and oversized-field defects do not change these measurements on the identified bytes. E1 remains appropriate for the claim that state alone controls the derivative across shared index support or that a jet switches between inverse Compton and synchrotron dominance. The data are asynchronous, selected and partly censored. The covariates, response mixtures and fitted axes are shared. There is no external E3 confirmation in this audit.
* **Falsification and promotion.** An independent reconstruction on the same pinned IDs that loses the opposite primary slopes or the positive full paired contrasts under the frozen estimator would falsify the graded numerical claim. For a stronger one, freeze the trained scale, support, band conversions, selection model, uncertainties, primary contrast and loss before scoring a new sky, epoch or instrument. Require gain over curved-index and smooth interaction baselines with disjoint sources. A physical discrimination needs contemporaneous response-folded X-ray spectra, curvature and broadband SEDs with absorption, variability and detection limits accounted for.
* **Review provenance.** I performed this calculation as an internal adversarial reviewer. The proposed grade was visible. I claim neither a blinded second reading nor a separate cross-family attestation under the [project review rule](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L233).

## Appendix | T4c negative trace

Every entry below is a unique observed negative call ending in concrete `ValueError`. The numbers after each name are V9 pipeline line numbers in call order. The earlier negative flux test and all positive controls are excluded.

| No. | Probe | Lines | No. | Probe | Lines |
| --- | --- | --- | --- | --- | --- |
| 1 | `bad_id_sha` | 433 | 50 | `r6_pur_aw_tang_max_nan` | 1063 > 313 |
| 2 | `empty_aw30_tids` | 1123 > 294 | 51 | `r6_pur_aw_tang_med_nan` | 1068 > 313 |
| 3 | `bad_stride3_denom` | 1115 > 288 | 52 | `r7_m_orph_fx_erass_tid1` | 534 |
| 4 | `bad_erass1_adql` | 781 | 53 | `r7_m_orph_fx_2sxps_tid133` | 534 |
| 5 | `swap_tid_map` | 429 | 54 | `r7_m_orph_fx_xmm_tid1` | 534 |
| 6 | `aw_n_parents_1` | 1049 > 288 | 55 | `r7_m_orph_er_p1_tid1` | 534 |
| 7 | `aw_stride_n_subset_1` | 1052 > 288 | 56 | `r7_m_orph_sx_rate_sb_tid133` | 534 |
| 8 | `ga_n_parents_1` | 1140 > 288 | 57 | `r7_m_orph_fx_erass_zero_tid1` | 534 |
| 9 | `ga_stride_n_subset_1` | 1166 > 288 | 58 | `r7_m_orph_fx_2sxps_zero_tid133` | 534 |
| 10 | `prov_n_subset_1` | 909 > 288 | 59 | `r7_m_orph_fx_xmm_zero_tid1` | 534 |
| 11 | `prov_aw51_multi_0` | 1102 > 309 > 288 | 60 | `r7_m_orph_rxs_rate_zero_tid0` | 534 |
| 12 | `prov_ga_parents_1` | 1155 > 309 > 288 | 61 | `r7_m_orph_fx_bat_zero_tid0` | 534 |
| 13 | `sx_east_ncand_999` | 1041 > 951 > 288 | 62 | `r7_m_transfer_fx_erass_8_to_1` | 534 |
| 14 | `rxs_sep_250` | 858 | 63 | `r7_x_true_orphan_tid0` | 603 |
| 15 | `rxs_name_bad` | 1041 > 956 | 64 | `r7_csc_5p974` | 621 |
| 16 | `sx_transfer_2093_182` | 1041 > 951 > 288 | 65 | `r7_csc_1ulp` | 621 |
| 17 | `sx_dup_2093` | 861 | 66 | `r7_ws_x_er_name` | 570 > 412 |
| 18 | `bad_origin_dec` | 748 | 67 | `r7_ws_a_desig` | 630 > 412 |
| 19 | `bad_stride_rule_2` | 764 | 68 | `r7_dec_sep_over_sph` | 981 |
| 20 | `bad_er_col_wrong` | 820 | 69 | `r7_dec_sep_over_aw` | 981 |
| 21 | `drop_rxs_south` | 785 | 70 | `r7_bat_tie_2e9` | 1000 |
| 22 | `bad_rxs_map` | 820 | 71 | `r7_te_rxs_q0_null` | 778 > 273 |
| 23 | `bad_parent_sql` | 745 | 72 | `r7_te_erass_table_true` | 773 > 273 |
| 24 | `xsup_swap_sx_2_7` | 596 | 73 | `r7_te_g0_ref_null` | 1203 > 273 |
| 25 | `xsup_swap_sx_2_666` | 596 | 74 | `r7_ovf_aw_sph` | 1059 > 319 |
| 26 | `r6_xsup_sx_name_swap_only` | 596 | 75 | `r7_ovf_rxs_east_sep` | 1041 > 952 > 319 |
| 27 | `xsup_bad_er_name` | 596 | 76 | `r7_ovf_aw30_pct` | 1098 > 319 |
| 28 | `xsup_bad_sx_name` | 596 | 77 | `r7_obj_q_sample_ledger` | 422 > 263 |
| 29 | `xsup_bad_xmm_name` | 596 | 78 | `r7_obj_p_parent_catalog` | 423 > 263 |
| 30 | `xsup_bad_csc_name` | 596 | 79 | `r7_obj_p_recipes` | 766 > 263 |
| 31 | `xsup_orphan_sx_flag` | 592 | 80 | `r7_obj_g_sub0` | 1192 > 263 |
| 32 | `wise_clear_desig_tid1` | 647 | 81 | `r7_delcol_m_fx_erass` | 491 > 284 |
| 33 | `erass_sep_mismatch_tid2` | 981 | 82 | `r7_delcol_x_er_name` | 570 > 401 > 284 |
| 34 | `cand_tid_decimal_2093p0` | 850 > 331 | 83 | `r7_delcol_a_desig` | 630 > 401 > 284 |
| 35 | `json_subset_tids0_false` | 910 > 300 | 84 | `r7_p_4lac_3383_float` | 737 > 288 |
| 36 | `json_subset_tids1_float` | 910 > 300 | 85 | `r8_m_fx_csc_underscore_tid58` | 541 > 351 |
| 37 | `json_rxs_east_true` | 1019 > 288 | 86 | `r8_m_fx_erass_underscore_tid8` | 541 > 351 |
| 38 | `json_aw_sph_nan_str` | 1059 > 313 | 87 | `r8_m_fx_csc_fullwidth_tid58` | 541 > 351 |
| 39 | `json_aw_sph_null` | 1059 > 313 | 88 | `r8_m_sep_wise_underscore_tid1` | 541 > 351 |
| 40 | `json_aw51_multi_float` | 1102 > 309 > 288 | 89 | `r8_m_sep_wise_fullwidth_tid1` | 541 > 351 |
| 41 | `json_ga_parents_float` | 1155 > 309 > 288 | 90 | `r8_ws_m_assoc_name_lead_tid166` | 517 |
| 42 | `json_ledger_bcu_float` | 727 > 309 > 288 | 91 | `r8_ws_m_assoc_name_trail_tid166` | 517 |
| 43 | `json_rxs_etid0_float` | 1023 > 300 | 92 | `r8_ws_m_vlbi_lead_tid3` | 517 |
| 44 | `r6_prov_aw30_multi_false` | 1102 > 309 > 288 | 93 | `r8_ws_m_vlbi_trail_tid3` | 517 |
| 45 | `r6_prov_rxs_east_pairs_true` | 1034 > 288 | 94 | `r8_erass_tol_plus_1e40_tid2` | 981 |
| 46 | `r6_prov_aw30_etid0_float` | 1123 > 300 | 95 | `r8_bat_tie_1e9_plus_3e34_tid612` | 1000 |
| 47 | `r6_pur_erass_multi_false` | 1018 > 288 | 96 | `r8_num_over_exp_1e500` | 541 > 361 |
| 48 | `r6_pur_aw_s3_30_real_float` | 1115 > 288 | 97 | `r8_num_over_len_257` | 541 > 347 |
| 49 | `r6_pur_ga_real_float` | 1144 > 288 |  |  |  |

## 7. Required disposition

Keep V1 through V9 sealed. The named R8 failure cases are closed. **R9-1 remains a release blocker** under the explicit bit-exact and exact-exception requirements. It does not warrant killing the restricted science. A successor can close the gap with small, testable changes.

1. Preserve the directly parsed binary64 values or reject a lossy pandas conversion before returning. After verifying masks and finiteness, compare the populated arrays as unsigned 64-bit patterns, or compare the signs of zeros in addition to numeric equality. Add `-0` on integer-inferred `analysis_flags` and the `-0.0` control to T4c.
2. Keep the CSV resource bound. Catch `csv.Error` while reading headers and iterating records in both readers. Chain a concrete `ValueError` with table and available record context. Test 256, 257, the default parser limit and limit plus one on M, X and C. Verify the raw error branch directly with refreshed internal references.
3. Limit the exact angular assertion to the enumerated fraction checks or implement exact receipt comparisons and test both east examples. Distinguish data cells, header checks, row diagnostics and K's early digest guard. Preserve the 9 controls and 97 probes, issue a new external pin and repeat the two outer runs and unchanged-data comparisons.

At close I rechecked all nine supplied manifest digests and compared the opening and closing snapshots of 224 protected files by path, size, last-write time and SHA-256. All 206 payloads, nine manifests, eight earlier audits and the Scale were unchanged. This newly created report is the sole retained audit artifact. I did not edit, reseal, publish or push a release.

VERDICT: ASTRA_NEEDS_FIX
