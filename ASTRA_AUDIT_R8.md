A · E2 · [PHYS]

# ASTRA_R8 FINAL | Independent referee audit of the multiwavelength galaxy hunt

2026-12-27 UTC | SkyDex `/hunt: multiwavelength-galaxy-connections` | [bundle_p2_v8](bundle_p2_v8/README.md) | machine `revision=9`

**Withhold release certification. Retain the measurement.** The exact [R7-1 regressions](ASTRA_R7_HUNT_MULTIWAVE_AUDIT.md#L420) now behave as requested. The orphan that changed the fitted sample in V7 is blocked. The external pin, dual cold replays, unchanged science products, 7 positive controls, 84 negative probes and all eight machine gates pass. I found one release blocker, **R8-1**, in the broader published input contract. A single spelling change that preserves the exact parsed CSC flux passes validation and removes a measured source from the fit. Another such change leaks `TypeError` from the validator. Two narrower failures concern identifier padding and context-dependent decimal arithmetic.

None of these defects affected the 26 sealed files. Every modified tree I tested against the external pin was refused. The new failures arise in the expressly independent semantic checks on disposable inputs. I found no basis for withdrawing the measured projection.

| Question | R8 determination |
|---|---|
| Byte custody and independent resource limit | Pass. Eight pins, all payloads, 48 predecessor comparisons, two process trees drained, both under 400.0 MiB. |
| R7 orphan, CSC, tolerance, tie, JSON, header, 4LAC and regression witnesses | Pass on the specified examples. No escaped P or Q numeric path under the requested substitutions. |
| Universal claims about identifiers, exact boundaries and field-specific failures in the stated subset | Fail. See section 1 for the counterexamples and their observed impact. |
| [Machine decision](bundle_p2_v8/VERDICT.json) | `CERTIFIED_MEASUREMENT_CROSSOVER_LAW`, 8/8 literal `true`, `published_or_pushed=false`. This status is a result of the science classifier. |
| Independent grade | A · E2 · [PHYS] for the restricted fitted projection in section 7. The physical mechanism remains E1. |

## 1. R8-1 | Raw acceptance and the values used in analysis can diverge

The [README, lines 31 to 35](bundle_p2_v8/README.md#L31) promises field-specific `ValueError`, literal identifier rules and exact decimal checks before features. [RED_TEAM_AUDIT, lines 18 to 34](bundle_p2_v8/RED_TEAM_AUDIT.md#L18) makes the same guarantees. These examples use fields expressly covered by those guarantees. All edits below refresh only the applicable embedded data digests. No manifest was regenerated. M, X, A, K, C, P, Q and G are the exact inputs identified in section 2. Source line numbers without another filename refer to [reproduce_all.py](bundle_p2_v8/reproduce_all.py).

### 1.1 One cell changes the sample with no change in decimal value

In M at tid 58, change `fx_csc` from `5.973966081066452e-12` to `5.973_966081066452e-12`. Leave X unchanged. The two tokens encode the same finite value under [Python Decimal](https://docs.python.org/3.12/library/decimal.html#decimal.Decimal). The [parser](bundle_p2_v8/reproduce_all.py#L321) accepts both. The [paired CSC check](bundle_p2_v8/reproduce_all.py#L551) correctly finds equality. The validator returns normally.

The defect occurs between parses. [Lines 592 to 608](bundle_p2_v8/reproduce_all.py#L592) infer numeric types again. M now contains a string at that location. [safe_log10](bundle_p2_v8/reproduce_all.py#L144) uses coercion to missing, so the value at [feature construction](bundle_p2_v8/reproduce_all.py#L1194) becomes NaN instead of -11.223737247558388. [Complete-case selection](bundle_p2_v8/reproduce_all.py#L1701) removes the source. A fullwidth leading digit in M also passed and yielded NaN. The underscore in X alone left M's logarithm intact. The direction of the edit matters.

I refit the affected observatory with all five folds and compared actual tids to the sealed out-of-fold (OOF) keys. I repeated the test on a primary response. D31 is BIC(M1) minus BIC(M3). The statistic z31 is the mean paired OOF squared-loss advantage over M1 divided by its estimated standard error. For West I replaced only M.`fx_erass` at tid 8, `4.07282037e-14` with `4.072_82037e-14`. The V8 validator returned normally on both edited data copies.

| Fit | N, sealed to edited | Only lost tid | D31, sealed to edited | OOF z31, sealed to edited |
|---|---|---|---|---|
| Chandra CSC 2.2 | 231 to 230 | 58 | 25.704532 to 24.563746 | 1.086248 to 2.719281 |
| eRASS1 West | 1377 to 1376 | 8 | 217.692955 to 217.472335 | 6.250477 to 6.497880 |

I also ran `python -B -W error::RuntimeWarning reproduce_all.py --skip-plots` on the changed CSC tree only. This deliberately **unpinned** impact experiment is outside the two resource trials. It completed in 431.6 s, rc 0, stderr 0 B, 7,286 fits, 21,858 starts, one retry, zero final failures. It still reported the certified machine label and 8/8. The 21-column export fell from 8,502 to 8,501 rows. Set subtraction gave exactly `(Chandra_CSC22, 58)` lost and zero gains. The external verifier rejected the changed tree before and after the run with rc 2 and empty stdout. The separate [OOF hygiene check](bundle_p2_v8/verify_offline.py#L396) also caught the changed count.

| CSC experiment | SHA-256 |
|---|---|
| Edited M | `7b4c0c4bd48ce4ec2a5657e71ed9d53fe4d6646e17a9db0bd52e7ba73ac3f261` |
| Refreshed P | `7fd079a16caa62bdf7e30150694e4e70eac3c709af4fcf218a95379e1966ecdf` |
| Sealed compressed OOF | `a1a943c0242937cfcd81c7c3baa728f796bc47c81dd8321f4e27972916c81d39` |
| Regenerated compressed OOF | `8654e01e4b70572733e4aa8d964e8d445b86516ac4b6cc6fbd79768920466593` |

The change in z includes reassignment of folds when N changes. It cannot be attributed entirely to the physical influence of one object. No confidence level or detection claim follows from these z values.

### 1.2 An unhandled exception in the declared separation checks

At M tid 1 replace `sep_wise` = `0.18196129295257893` with `0.181_96129295257893`. This is the same parsed decimal and is within tolerance of C's `0.181962`. The column becomes a string column. The maximum at [972](bundle_p2_v8/reproduce_all.py#L970) can be taken lexicographically. The median at [977](bundle_p2_v8/reproduce_all.py#L975) raises exactly `TypeError: Cannot perform reduction 'median' with string dtype`, escaping directly from `validate_frozen_inputs()`. The same number with suffix `e0` passed normally. A fullwidth initial zero caused a spurious maximum mismatch. The underscore trial produced M `b85f0e19f2a0855bc817533e6bdc0b4c37a2c23db2d7583eece46be7f5817166` and P `b43282c5168917a380cfff1a95375ceef35b11da8776c96a939c54e7c3c42852`.

The validator could reject these spellings explicitly by field or accept them and preserve their numerical values throughout. Both choices would prevent silent sample loss and this exception. This distinction also applies if the archive has never emitted an underscore.

### 1.3 Tested minimal reproducer

Run from a disposable copy of V8 with the project interpreter and `-B`. Each test creates and removes a separate copy of the eight inputs. It leaves the calling copy alone. I ran this code and observed the median exception, the preserved string followed by `log10 nan` and the padded association, in that order.

```python
from pathlib import Path
import csv, gzip, hashlib, io, shutil, tempfile
import reproduce_all as r

def test(tid, col, value):
    with tempfile.TemporaryDirectory(dir=".") as tmp:
        d = Path(tmp) / "data"
        shutil.copytree("data", d)
        m = d / "fermi_17decade_master_raw.csv.gz"
        a = d / "acquisition_provenance.json"
        raw = m.read_bytes()
        rows = gzip.decompress(raw).splitlines(keepends=True)
        head, row = list(csv.reader([rows[0].decode(), rows[tid+1].decode()]))
        assert row[head.index("tid")] == str(tid)
        row[head.index(col)] = value
        buf = io.StringIO(newline="")
        csv.writer(buf, lineterminator="\r\n").writerow(row)
        rows[tid+1] = buf.getvalue().encode()
        new = gzip.compress(b"".join(rows), compresslevel=1, mtime=0)
        digest = lambda b: hashlib.sha256(b).hexdigest().encode()
        assert a.read_bytes().count(digest(raw)) == 1
        m.write_bytes(new)
        a.write_bytes(a.read_bytes().replace(digest(raw), digest(new)))
        try:
            frame = r.validate_frozen_inputs(str(d))[0]
        except Exception as exc:
            print(col, type(exc).__name__, str(exc))
            return
        print(col, repr(frame.loc[tid, col]))
        if col == "fx_csc":
            print("log10", r.safe_log10(frame[col])[tid])

test(1, "sep_wise", "0.181_96129295257893")
test(58, "fx_csc", "5.973_966081066452e-12")
test(166, "assoc_name", " RX J062308.0-643619")
```

### 1.4 The identifier rule has exceptions

In the sealed tables I found no padded identifiers. In the 40 ordinary padding trials in section 4 all edits failed. But adding one ASCII space, separately on either side of M.`assoc_name` at tid 166 (`RX J062308.0-643619`), passed **2/2**. The space survived the returned frame and feature construction. This is a required identifier, read as a string and included in [export columns](bundle_p2_v8/reproduce_all.py#L4204). The West fit was unchanged. M.`vlbi_assoc_name` at tid 3 (`RFC J1026-8543`) also passed **2/2**. The latter is ancillary and excluded by `usecols`. [The checked list](bundle_p2_v8/reproduce_all.py#L87) and [the loop](bundle_p2_v8/reproduce_all.py#L457) cover the LAT key and specified match fields. The text says all identifier tokens. That wording exceeds the implementation.

### 1.5 Exact decimal input does not guarantee exact arithmetic

The [subtraction at 887](bundle_p2_v8/reproduce_all.py#L887) and [addition at 905](bundle_p2_v8/reproduce_all.py#L905) depend on the caller's [decimal context](https://docs.python.org/3.12/library/decimal.html#mitigating-round-off-error-with-increased-precision). I generated long, plain decimal tokens at precision 90 and checked their gaps independently using rational numbers. The contract specifies no precision cap.

* For each of the 12 single-neighbor pairs in section 4 I placed C on either side at exactly `tol + 1e-40`. All **24/24 returned normally** at default precision 28. With precision 80 all **24/24 raised ValueError**. For eRASS1 tid 2, M `1.3226309303314732` and C `1.3226409303314732000000000000000000000001` differ by more than `1e-5`. The default subtraction rounds the result to the limit.
* For BAT tid 612 I set the other real candidate `SWIFT J0428.6-3788` to the minimum and the stored `SWIFT J0428.8-3805` to the larger value. Both stay near the zero master separation. The following two inputs reverse their correct classifications under default arithmetic.

| Other candidate (arcsec) | Stored candidate (arcsec) | Exact gap | Precision 28 | Precision 80 |
|---|---|---|---|---|
| `0.0000010000000000000000000000000006` | `0.0000010010000000000000000000000009` | `1e-9 + 3e-34` | returned | ValueError |
| `0.0000010000000000000000000000000003` | `0.0000010010000000000000000000000003` | `1e-9` | ValueError at 907 | returned |

As a separate sensitivity test, calling the function on unchanged inputs under `decimal.localcontext(prec=7)` failed at line 907 on eRASS1 tid 7. Four lower-precision mutation trials hit that same unrelated check and provide no boundary evidence. The two cold runs used the default precision. The long-token differences are negligible for astrometry. They matter to the claimed exact predicate. The release blocker already follows from sections 1.1 and 1.2.

## 2. Chain of custody

I used the eight hashes supplied outside the release. For each original I hashed the manifest as bytes, parsed unique entries, hashed every payload and compared the full relative-path inventory in both directions. Only `data`, `figures` and `outputs` appeared below each root as directories. Zero reparse points, case collisions, rogue files or cache directories. The byte counts include the manifest.

| Original | Payloads | Bytes | Matched external SHA-256 of SHA256SUMS.txt |
|---|---:|---:|---|
| `bundle_p2` | 18 | 4,558,895 | `7802d4f173cc1951668a9bb2d8a6032f0d4c4d96e1cc637004d84229e0a88fd8` |
| `bundle_p2_v2` | 20 | 4,610,003 | `a0dfa8aa1d213967b990f704b58cb0a17a5060fa4dde8766d27fcec26e43e3da` |
| `bundle_p2_v3` | 21 | 5,488,017 | `87a392e58dc2c804c4b15f18d9ecb305140591397ae8eca0861b028fef609ed7` |
| `bundle_p2_v4` | 22 | 5,589,881 | `93b632b8a20486cb4b2800c93888c00b5b1654833758344c632274b396f7ed09` |
| `bundle_p2_v5` | 25 | 6,255,936 | `6d4f77560fa1cd07c127ee5bdf964808ce7b47c0b33b742e47e35f788b619d5e` |
| `bundle_p2_v6` | 25 | 6,276,856 | `bb61fde08967823254e885fa38c03d36023ef4a6ff3853ff2cad50f4993b4403` |
| `bundle_p2_v7` | 25 | 6,299,851 | `dc6b96a5d108f259786d313eb01812d55059f5b5eb46f93c6f2da6d24341fd2b` |
| `bundle_p2_v8` | 25 | 6,330,501 | `2b86168925b274a7bae5f627fca478649945d6e1b111707860e7be11eb54330a` |

I compared actual byte strings separately against V5, V6 and V7. All three comparisons gave 8/8 inputs, 4/4 PNGs and 4/4 science exports, including gzip headers, line endings and PNG metadata. The key column defines the shorthand used in the audit.

| Key | V5 = V6 = V7 = V8 | Bytes | SHA-256 prefix |
|---|---|---:|---|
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

PNG verification and full decoding succeeded at 3780 x 2760, 4140 x 1440, 4200 x 1740 and 3960 x 2760 pixels respectively. The remaining ten paths differ from each predecessor. They are the manifest, four Markdown files, two Python files and three result JSONs. Substituting just the revision in the verdicts and the pipeline version in the metrics recovers byte equality. Of 31 top-level functions in the pipeline, 27 have identical ASTs across those comparisons. Only `validate_frozen_inputs`, `classify_scale_v1`, `run_pipeline` and `main` differ. The V7 to V8 diff from `build_features` onward consists of release, temporary path and help text updates. I found no scientific algorithm change there.

I decoded 17 plain files and five inflated CSV streams as strict UTF-8, 7,498,907 bytes. I found zero U+2013 or U+2014, also checking decoded JSON strings. All six JSONs (P, Q, G, both verdicts and metrics) passed an independent [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259#section-6) parse, also rejecting duplicate names, nonfinite constants, float overflow and unencodable strings. JSON syntax accepts `3383.0`. Its use for a strict integer field is a separate schema question.

### 2.1 Two independent outer Win32 Job Objects

All scratch work was under `D:/tmp_astra_hunt_multiwave_r8/`. I used the project environment on Windows build 19045, CPython 3.12.0, pywin32 312, NumPy 2.3.5, SciPy 1.18.0, pandas 3.1.2, scikit-learn 1.9.1, Matplotlib 3.10.8 and Pillow 12.0.0. Each job had a fresh verified copy, separate initially empty temp, home, plotting and cache roots, bytecode and user site disabled, hash seed zero, OpenBLAS, MKL and OMP at one thread and proxies directed to `127.0.0.1:9`. The command in each copy was equivalent to

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin 2b86168925b274a7bae5f627fca478649945d6e1b111707860e7be11eb54330a
```

I created a new empty job, started the verifier suspended with file-backed stdout and stderr, assigned it to the job, checked membership and exactly one total and active process, then resumed it. Both previous suspend counts were 1. I waited for the verifier handle, polled [job accounting](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_accounting_information) through `ActiveProcesses == 0` and read [PeakJobMemoryUsed](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information) before closing the job. The acceptance limit was 419,430,400 bytes. It was a measurement criterion. No memory cap was imposed. These are aggregate job memory peaks, measured independently of the verifier logs and working sets. Job 2 began after job 1 drained.

| Outer | PID | Resume to drain UTC | Seconds | Total processes | Active at root exit to drain | Terminated by job | Peak bytes | MiB | rc | stdout / stderr B | Files equal |
|---|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | 32596 | 13:31:11.453 to 13:53:38.754 | 1347.297 | 49 | 1 to 0 | 0 | 345,456,640 | 329.453125 | 0 | 1056 / 0 | 26/26 |
| 2 | 22720 | 13:53:39.001 to 14:12:42.438 | 1143.433 | 49 | 1 to 0 | 0 | 347,054,080 | 330.9765625 | 0 | 1056 / 0 | 26/26 |

Outer 1 reported inner runtimes of 591.3 and 471.7 s with a maximum child job peak of 299.12 MiB. Its stdout SHA-256 was `4208dc9d7312d62ddcc73ff40aebad53e408428fd4c6d65ea8f674bfaf1a8807`. Outer 2 reported inner runtimes of 431.2 and 427.9 s with a maximum child job peak of 299.09 MiB. Its stdout SHA-256 was `6b246d44be4ee6b42376ae06b42bac7def7a0db1352981c049f01cba3523ad70`.

The outer copies each retained **26/26** unchanged files. I compared the complete dictionaries of names and bytes with the original and each other. Each `--all` additionally wipes and regenerates the eleven outputs twice, with 11/11 three-way matches reported each time. The six other static files beyond the inner tree are the four documents, verifier and manifest. They were checked in the outer trees. A first optional live observer used an unsupported context-manager operation on a Windows handle. I discarded its diagnostics and used a separate read-only observer with explicit close and shared deletion. That observer independently matched all 20 files (pipeline, eight inputs, eleven regenerated products) in each of the four temporary inner trees against sealed bytes before their removal. The observers were outside the jobs, wrote only to scratch and did not intercept either verifier stream.

Both verifiers reported manifest closure before and after, hygiene, the two inner cold regenerations, T1 through T6 including `7_ctrl_ok+84_prov_probes=ValueError` and `ALL_OFFLINE_CHECKS_PASSED!`. The verifier's child peak alone would be insufficient evidence for the outer bound. Cold here means clean application trees and caches. No claim is made about evicting the OS page cache or blocking arbitrary network traffic by proxies.

## 3. Independent archive reconciliation on the sealed inputs

I reconstructed the raw rows, masks and minima from CSV tokens separately from the release validator. K fixes the order of 3,602 distinct LAT names and integer tids 0 through 3601, with 1,201 at stride three. K's SHA-256 is `9e56da889391093781e9e7b7b45ca54553bd147808d18d894e5ea203712cc496`. X and A align row for row. The real/east/west candidate row counts are 20,310 / 634 / 551, totaling 21,495. I checked the composite key, radius bounds, direction, nearest distance, ties, presence sets and recorded control details. The table gives distinct parent counts with raw pair counts after the slash. The last column gives the single-neighbor tid used for both signs of each numerical boundary test.

| Catalog | Radius in arcsec | Real | East | West | Largest absolute M vs minimum C gap in arcsec | Test tid |
|---|---:|---:|---:|---:|---:|---:|
| `eRASS1` | 15 | 1447/1447 | 8/8 | 8/8 | 4.99439618e-07 | 2 |
| `Swift_2SXPS` | 10 | 1643/1654 | 7/9 | 5/5 | 4.9994787e-07 | 2 |
| `5XMM_DR15` | 7 | 278/278 | 3/3 | 1/1 | 4.98674184e-07 | 9 |
| `Chandra_CSC22` | 5 | 261/356 | 2/2 | 2/2 | 4.98077642e-07 | 58 |
| `ROSAT_2RXS` | 25 | 1303/1304 | 1/1 | 2/2 | 4.99607057e-07 | 2 |
| `Swift_BAT157m` | 10 | 114/115 | 0/0 | 0/0 | 4.67649383e-07 | 123 |
| `NVSS_1.4GHz` | 15 | 2975/2978 | 6/6 | 15/15 | 4.9966886e-07 | 133 |
| `SUMSS_843MHz` | 15 | 731/734 | 2/2 | 7/7 | 4.99840021e-07 | 0 |
| `LoTSS_DR3_144MHz` | 10 | 1800/1986 | 30/30 | 31/31 | 5.0031936e-07 | 239 |
| `Milliquas_v8` | 5 | 2620/2621 | 0/0 | 3/3 | 4.99672136e-07 | 2 |
| `AllWISE` | 5.1 | 3440/3470 | 426/428 | 363/365 | 0.000123295089 | 1 |
| `Gaia_DR3` | 3 | 3227/3367 | 124/145 | 104/112 | 0.000143894594 | 0 |

All 19,839 real parent-catalog incidences match the corresponding masks. For the nine catalogs with stored identifiers all 13,513 names occur at an actual minimum. One minimum is tied, BAT tid 612. All 133 individual control records (59 east and 74 west) agree. AllWISE full real/east/west counts at 3.0, 5.0 and 5.1 arcsec are 3386/151/135, 3439/415/349 and 3440/426/363. The corresponding stride counts are 1121/40/46, 1142/123/127 and 1143/126/131. All six sequences increase strictly. W1, WISE separation, designation, legal quality and real membership agree on 3,440. Offset counts measure chance associations in these displaced fields. Exposure and sky density vary, so these ratios do not give the posterior purity of an individual counterpart.

I found 39,926 populated M dependent cells and 12,647 in X with **zero orphans**, 3,629 common populated name pairs across the four shared catalogs and 242 exactly equal populated CSC broadband values. The name agreement includes the blank masks. The legitimate Swift blanks are tids 826, 983, 2131 and 2462. The 19 CSC blanks are 824, 1697, 1793, 1926, 1961, 2041, 2137, 2405, 2409, 2456, 2588, 2840, 2867, 2925, 3128, 3151, 3207, 3499 and 3577. Tid 3149 retains `fx_2sxps = 0.0`. There are also 141/18/23/313/912 measured zeros in eRASS1 p1 to p5 and 1/12/2/17 in Swift full/soft/medium/hard rates. I compared the 70 M, 18 X and 3 A columns actually returned by the validator to their raw tokens. All 327,782 presence indicators agreed. All 119,902 populated numeric M entries and 3,377 numeric X entries in inferred numeric columns agreed with independent binary64 conversion. The paired CSC arrays agreed including missingness. The finite-log masks matched exact positive decimal masks on all 13 nonnegative X-ray columns loaded from M. The parser discrepancy in section 1 is absent on the sealed inputs.

### 3.1 Upstream check independent of the local mirrors

Outside both offline jobs I obtained the two public NASA tables in scratch and checked their bytes against P. I read them with Astropy 8.0.3 and verified the FITS structure. This provides a direct check on the two parent catalogs.

* [4FGL-DR4](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/14yr_catalog/), `gll_psc_v35.fit`, 7,819,200 bytes, `e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6`. The 7,195 source names are unique. Applying the eleven classes, finite counterpart coordinates and absolute Galactic latitude above 10 degrees recovered exactly K's 3,602 names. Zero disagreements in class, ASSOC1, analysis flags or longitude side. The largest absolute PL_Index difference was 0.0000500 and the largest relative energy flux difference was 0.00004761, consistent with the precision of the frozen fields.
* [4LAC-DR3 high latitude](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/4LACDR3/), `table-4LAC-DR3-h.fits`, 910,080 bytes, `01ea965408db20baa007894b5710466d66bca6fbc794653710d6840d16381306`. I recovered 3,407 unique names with **3,383** in K. Only 3,368 of the matched rows have any populated imported value in M. The remaining 15 have blank labels and zero or nonfinite values in all six numerical FITS fields checked. Counting nonempty imported values would undercount the join.

I independently obtained the canonical recipe digest `76a52170852a05e6e021bf4c14d86ed5c1dfbc63e875b00a774788c88559739f`. I did not repeat the live TAP cross-matches. C stores candidate names and distances. Agreement with C cannot by itself prove celestial identity, completeness of the network responses or truth of every archived measurement.

## 4. Direct tests against R7-1

I imported the byte-checked V8 module in scratch and invoked `validate_frozen_inputs(data_dir)` itself. Each named trial started with a clean copy. I rewrote the specified CSV cells or JSON values, refreshing only P's corresponding `frozen_*_sha256` and, for C, Q's `archived_candidate_table_sha256`. I left K's code pin and the external manifest fixed. I compared the actual eight files after the call to the intended inputs and recorded return status, concrete exception type and source lines. This prevents a stale local checksum from explaining the deeper rejections.

| Direct series | Calls | Normal | Exact ValueError | Other |
|---|---:|---:|---:|---:|
| Raw rows, masks, CSC, names, tids and controls | 340 | 10 | 330 | 0 |
| Schemas, metadata, recipes, counts and headers | 341 | 1 | 340 | 0 |
| Angular, candidate and tie tests | 194 | 57 | 137 | 0 |
| Consistently regenerated AllWISE nesting violations | 12 | 0 | 12 | 0 |
| Separately re-encoded T4 and T4c edits | 89 | 4 | 85 | 0 |
| **R7 regression and adjacent cases** | **976** | **72** | **904** | **0** |
| Systematic numeric path sweep, section 4.4 | 5003 | 192 | 4811 | 0 |
| Additional spelling, identifier and precision challenges, section 1 | 16 | 13 | 2 | 1 |
| Further precision, malformed, 4LAC and G cases | 105 | 27 | 78 | 0 |

Counts represent calls, with repeated controls across series. Normal returns in the last two rows include incorrect acceptances. The counts exclude the extra low-precision pristine call, the minimal reproducer, V7 comparisons, embedded script executions, pipeline impact experiments and cold replays. On 61 paired V7 challenges I observed 31 normal returns, 7 ValueError, 10 AttributeError, 7 KeyError, 3 TypeError and 3 OverflowError. Thus the negative tests demonstrably distinguish versions.

On 243 complete trees from the 976 I additionally ran `verify_offline.py --verify-pin <external V8 digest> --check-manifest`. The original passed. **242/242 altered copies returned 2, stdout 0 B**, including valid re-encodings. All 16 section 1 challenge copies and three further G copies also failed their pin checks. These custody results and the standalone outcomes answer different questions.

### 4.1 The former orphan path is closed

* **One-cell M inserts.** At tid 1 I inserted `1e-12` and `0.0` separately into each of `fx_erass`, `fx_xmm`, `er_p1` and `fx_csc`. At 133 I did the same for `fx_2sxps` and `sx_rate_sb`, and at 0 for `rxs_rate` and `fx_bat`. I also used `1e-13` for `er_p1` and `0.01` for each of `sx_rate_sb` and `rxs_rate`. All 19 failed at [471](bundle_p2_v8/reproduce_all.py#L471). The first eRASS1 M and P hashes exactly match [R7 section 2.1](ASTRA_R7_HUNT_MULTIWAVE_AUDIT.md#L101).
* **Same N, different IDs.** I removed `4.07282037e-14` from M.`fx_erass` at tid 8 and put it at tid 1. The changed M was `eac5901632169b975c5ee1c22956007ae8584f5c70e5d84054b3b2d8bf1f83cf` and P `f6ef180acf1db96e7d9eacb5fe6b4a84b63faccff4a21bcd2108b420e843cacf`, exactly the [R7 reproducer](ASTRA_R7_HUNT_MULTIWAVE_AUDIT.md#L122). V7 returned normally. V8 rejected tid 1 at 471 before any feature construction. This test preserves the distribution of observed flux values.
* **Full dependency coverage.** I derived the six M field blocks from headers and the four X blocks independently. All names were already blank at tid 0. For every one of the 45 M and 13 X dependent fields I inserted a populated example, `0.0` and one space separately. All 135 M trials reached 471 and all 39 X trials reached [538](bundle_p2_v8/reproduce_all.py#L538). Thus this actually exercises the orphan branches. Clearing each of the four X names alone and then each corresponding pair of names with payloads retained failed 8/8. Four literal bad X names also failed.
* **WISE and presence.** Eleven trials rejected invalid length or alphabet (including `AZQX`, `ABC` and `bad`), blank or orphan quality, a borrowed designation, missing W1 or missing WISE separation. The sealed missing and zero cases in section 3 passed. The predicate is one-way. A name can exist without a measured response.

### 4.2 Value, identifier, angle and candidate conventions

**CSC.** At tid 58 I changed M.`fx_csc` and X.`b_flux_bb_ap` separately, 16 values on each side. The two equivalent spellings `5.9739660810664520e-12` and `0.000000000005973966081066452` passed on both sides. All 28 other calls raised exactly ValueError. These included `5.974e-12`, `5.97399e-12`, `5.973966081066453e-12` (one binary64 ULP), `5.97402581e-12`, `5.97390635e-12`, `5.97402583e-12`, `5.97390633e-12`, `8.1e-12`, the finer `5.97396608106645200000000001e-12`, deletion, NaN, infinity, a negative and overflow. Actual unequal finite pairs stopped at 554. The raw comparison no longer relies on relative closeness.

**Tids and names.** I changed tid 0 to `0.0` in M, X, A and K, and used `2093.0` on Swift's second east candidate in C. I also tested leading zero, plus, exponent, fullwidth digit, trailing space, NUL plus decimal suffix, fractional form and leading space on each table. All 45 failed. The 40 ordinary edge-space edits covered M's LAT, Milliquas, six X-ray, LoTSS and Gaia fields, X's four names, both A fields, K's name and C's catalog, mode and match name, on both sides. All failed. On K the [hard-coded digest at 375](bundle_p2_v8/reproduce_all.py#L375) fires first, so these failures do not exercise K's lexical or header guards. The supplementary association-name checks in section 1.4 expose the limit of the advertised rule.

**Distance.** With the tids in section 3 I set the single real C distance equal to the exact M token plus or minus each offset. The first ten catalogs use `t = 1e-5` arcsec. AllWISE and Gaia use `t = 2e-4`. I checked the intended differences before writing the changed CSVs.

| Absolute offset | Minus side | Plus side | Total |
|---|---|---|---|
| `0.999 t` | 12 pass | 12 pass | 24/24 valid |
| `t` | 12 pass | 12 pass | 24/24 valid |
| `t + 1e-12` | 12 ValueError | 12 ValueError | 24/24 rejected at 888 |
| `1.001 t` | 12 ValueError | 12 ValueError | 24/24 rejected at 888 |

For BAT tid 612 I held the other distance at zero and moved only the stored candidate. `5e-10` and `1e-9` passed, while `1.000000000001e-9`, `2e-9` and `1e-6` failed at 907. I also placed the other candidate at `4e-6` and tested both signs of all five offsets. The closer stored candidate always passed. The farther one passed only at or below `1e-9`. This recovers the inclusive near-minimum convention for the requested grid.

**Other R7 section 4.2 cases.** All of the following failed as intended.

* I removed or displaced one master separation per catalog, then used negative, infinite and unparseable distances in three columns (33 calls). I exceeded each radius by `1e-6` (12), corrupted each stored identifier or its nearest C label (9 + 9) and cleared a Swift master name.
* I exercised the second Swift east row at tid 2093 with blank or padded label, invalid or missing distance, tid 3602, fractional tid or an inversion of the nearest ordering. I appended a duplicate and duplicated keys at equal and unequal separations. I changed the east 2RXS entry at tid 2246 to 250 or 25.000001 arcsec in C and P together, with and without increasing both declared radii, and changed only the detail distance or name.
* I collapsed each successive WISE radius increment separately in real, east and west, for full and stride populations. I recomputed associated lists, masks, totals, ratios, extrema, embedded references and affected master distances. This included moving stride east tids 903, 2820 and 3384 to 4.998 arcsec. Six full cases reached 1034 and six stride cases reached 1036.

### 4.3 Pre-access guards

Every [R7 section 5.2](ASTRA_R7_HUNT_MULTIWAVE_AUDIT.md#L282) exception witness now raises exactly `ValueError`. The first four changed-file digests in the table agree in full with R7. The overflow input was the JSON integer 1 followed by 309 zeros.

| Single edit | V7 | V8 call path | Altered SHA-256 prefix |
|---|---|---|---|
| `P recipes.ROSAT_2RXS.adql_queries[0] = null` | TypeError | 685 > 257 | `316f4a164efb3bf1` |
| `P recipes.eRASS1.table = true` | TypeError | 680 > 257 | `2a296b25b88663a4` |
| `G prior_art_references_r2[0].ref = null` | TypeError | 1110 > 257 | `b8f38333224c08d9` |
| `Q AllWISE.max_real_sep_arcsec_spherical = 10**309` | OverflowError | 966 > 303 | `e0f0ed6475738ae3` |
| `P recipes.ROSAT_2RXS.east_matches[0].sep_arcsec = 10**309` | OverflowError | 948 > 859 > 303 | `b55f81ef7897f7c6` |
| `Q AllWISE full 3.0 east_over_real_pct = 10**309` | OverflowError | 1005 > 303 | `e2601ad6df263eb2` |

The ten object errors also failed before unsafe access. Here `recipes` denotes P.`catalog_recipes_and_verified_controls`, `subset` P.`deterministic_control_subset_1201`, and `stride` Q's `deterministic_stride3_1201_check`.

| Object | Replacement | V8 lines |
|---|---|---|
| Q sample_ledger | `[]` | 368 > 247 |
| P parent_catalog | `null` | 369 > 247 |
| P parent_catalog.tid_assignment_contract | `[]` | 370 > 247 |
| Q AllWISE.stride | `[]` | 659 > 247 |
| P subset | `null` | 657 > 247 |
| P recipes | `[]` | 673 > 247 |
| Q eRASS1 | `[]` | 915 > 247 |
| Q AllWISE full 3.0 block | `null` | 995 > 247 |
| Q Gaia_DR3 | `[]` | 661 > 247 |
| G first R5 submission | `"bad"` | 1099 > 247 |

I deleted each required column, one per call, removing its cells from every record. M 94/94, X 18/18, A 3/3 and C 5/5 failed at 268, K 2/2 at 375. No raw KeyError. Another 17 object, list or string cases failed at 247, 252 or 257. I tested the three WISE numerical summaries with null, false, zero, quoted numbers and quoted NaN, plus `1e400` for the spherical maximum. I tested the eRASS1 radius and three percentages with true, null and quoted NaN. All 28 failed. There were 27 further denominator and detail failures, two Gaia stride float failures (1121.0 and 1067.0) and seven failures on descriptive or recipe text.

I altered every executable query and every mapping entry one at a time. All 14 queries and 102 mapping keys failed at [727](bundle_p2_v8/reproduce_all.py#L727). The 103 destination count includes the two destinations encoded together by CSC's `b_flux_bb_ap`. The canonical digest detects a group difference. It does not generally localize an arbitrary changed string to one leaf. This qualifies the phrase “field-specific” for digest checks.

### 4.4 Exhaustive numeric path sweep on these JSONs

I walked every dictionary and list position, excluding booleans. Each trial changed one exact integer to its numerically equal float or one float to null. Five independent scratch trees were restored from pristine bytes between calls. I reconciled the logged paths to an independent enumeration and checked 5,003 distinct mutated document hashes. This is exhaustive for these transformations of these documents. It is not a proof over all possible future schemas.

| Input | int to float | float to null | Exact ValueError | Normal | Other |
|---|---:|---:|---:|---:|---:|
| P | 4292 | 147 | 4439 | 0 | 0 |
| Q | 282 | 67 | 349 | 0 | 0 |
| G | 215 | 0 | 23 | 192 | 0 |
| Total | 4789 | 214 | 4811 | 192 | 0 |

Zero escaped P or Q paths. P's integer failures split 3,939 at 284 and 353 at 272. Of its floats 133 failed at 297 and 14 at the canonical digest. Q gave 133 at 284, 149 at 272 and 67 at 297. P.`ancillary_sources.4LAC_DR3.n_matched_parents` rejected `3383.0`, `true`, `false` and `3384` at 644 > 272. The equal-float P digest was `3ee4d1329dda61cbc9abc8ede12133bd3e8ab7b1da3fd4a6bb9a6a9ba2d8220c`, exactly R7's escape. Huge integer, null and quoted NaN also failed. All 44 additional malformed or inadmissible numeric-token trials on M or X failed with ValueError.

**Scope check.** G's 23 protected counts are one keyword count, one submission total, ten 4FGL and ten 4LAC counts and one Zenodo count. The other 192 include HTTP, bibliographic and auxiliary keyword data. In the first submission, `mentions_2sxps=false`, `http=200.0` and `bytes=12852.0` passed, while `mentions_4lac=false` and `mentions_4fgl=0.0` failed. On correctly named matches, exchanging Swift flags alone at 2/7 or 2/666 and replacing tid 1's legal WISE quality with `AAAA` passed. Complete-copy pin verification rejected these changes. The [README](bundle_p2_v8/README.md#L31) and [red team report](bundle_p2_v8/RED_TEAM_AUDIT.md#L33) correctly allocate that residual byte protection to the external pin. I do not demand a semantic oracle for arbitrary legal archive values. The overclaims identified in section 1 are independently decidable from the inputs.

## 5. T4c | Actual calls, independent of printed counters

I extracted the literal `tf_script` from the AST of [verify_offline.py at 819](bundle_p2_v8/verify_offline.py#L819). The verifier SHA-256 is `713efa1964f75afce08442158428783a9ba04580f84a268f3b8bf4d869fd75a9` and the UTF-8 literal digest is `0c26c2ad4ccd42563796adb0431a6fbff86d03f60d5e25fc981d80ff1e72e614`. In a separate scratch copy I executed the unchanged literal with a recording wrapper that called the real validator and re-raised its exceptions. I discarded an initial incomplete trace because my observer assumed a non-null parent object. The complete run allowed that deliberate null, checked the corresponding single-document delta, and checked applicable refreshed references throughout. The two outer jobs had no wrapper.

The recording contained 92 distinct temporary trees, all subsequently removed. One was T4's negative flux tid 2, which reached 478 > 337. The other 91 were T4c. I inspected the actual parsed CSV and type-sensitive JSON differences. The following **7/7** returned normally.

| Positive control | Observed operation |
|---|---|
| `ctrl_untouched` | No changed bytes |
| `ctrl_recomp_cand` | Recompressed C, identical contents, refreshed P and Q |
| `ctrl_reformat_json` | Changed layout of P, Q and G with unchanged parsed types and values |
| `ctrl_csc_equiv_decimal` | X tid 58 trailing zero |
| `ctrl_dec_sep_exact_sph` | eRASS1 tid 2 exactly at the upper limit |
| `ctrl_dec_sep_exact_aw` | AllWISE tid 1 exactly at the upper limit |
| `ctrl_bat_tie_5e10` | BAT tid 612 stored candidate at `5e-10` arcsec |

All **84/84** negatives raised the concrete class `ValueError`. The embedded [except clause](bundle_p2_v8/verify_offline.py#L1308) would also accept subclasses. My recorder checked exact class identity. I then independently re-encoded the 89 nontrivial changes including T4, replayed them on fresh copies and recovered the same line paths. All three V7 controls and 42 previous negative names were retained. In the table, 1 to 5 are V5, 6 to 23 R5-1, 24 to 51 R6-1 plus the missing name, and 52 to 84 R7-1.

| # | Observed negative | Pipeline lines | # | Observed negative | Pipeline lines |
|---:|---|---|---:|---|---|
| 1 | `bad_id_sha` | 379 | 43 | `json_rxs_etid0_float` | 930 > 284 |
| 2 | `empty_aw30_tids` | 1030 > 278 | 44 | `r6_prov_aw30_multi_false` | 1009 > 293 > 272 |
| 3 | `bad_stride3_denom` | 1022 > 272 | 45 | `r6_prov_rxs_east_pairs_true` | 941 > 272 |
| 4 | `bad_erass1_adql` | 688 | 46 | `r6_prov_aw30_etid0_float` | 1030 > 284 |
| 5 | `swap_tid_map` | 375 | 47 | `r6_pur_erass_multi_false` | 925 > 272 |
| 6 | `aw_n_parents_1` | 956 > 272 | 48 | `r6_pur_aw_s3_30_real_float` | 1022 > 272 |
| 7 | `aw_stride_n_subset_1` | 959 > 272 | 49 | `r6_pur_ga_real_float` | 1051 > 272 |
| 8 | `ga_n_parents_1` | 1047 > 272 | 50 | `r6_pur_aw_tang_max_nan` | 970 > 297 |
| 9 | `ga_stride_n_subset_1` | 1073 > 272 | 51 | `r6_pur_aw_tang_med_nan` | 975 > 297 |
| 10 | `prov_n_subset_1` | 816 > 272 | 52 | `r7_m_orph_fx_erass_tid1` | 471 |
| 11 | `prov_aw51_multi_0` | 1009 > 293 > 272 | 53 | `r7_m_orph_fx_2sxps_tid133` | 471 |
| 12 | `prov_ga_parents_1` | 1062 > 293 > 272 | 54 | `r7_m_orph_fx_xmm_tid1` | 471 |
| 13 | `sx_east_ncand_999` | 948 > 858 > 272 | 55 | `r7_m_orph_er_p1_tid1` | 471 |
| 14 | `rxs_sep_250` | 765 | 56 | `r7_m_orph_sx_rate_sb_tid133` | 471 |
| 15 | `rxs_name_bad` | 948 > 863 | 57 | `r7_m_orph_fx_erass_zero_tid1` | 471 |
| 16 | `sx_transfer_2093_182` | 948 > 858 > 272 | 58 | `r7_m_orph_fx_2sxps_zero_tid133` | 471 |
| 17 | `sx_dup_2093` | 768 | 59 | `r7_m_orph_fx_xmm_zero_tid1` | 471 |
| 18 | `bad_origin_dec` | 655 | 60 | `r7_m_orph_rxs_rate_zero_tid0` | 471 |
| 19 | `bad_stride_rule_2` | 671 | 61 | `r7_m_orph_fx_bat_zero_tid0` | 471 |
| 20 | `bad_er_col_wrong` | 727 | 62 | `r7_m_transfer_fx_erass_8_to_1` | 471 |
| 21 | `drop_rxs_south` | 692 | 63 | `r7_x_true_orphan_tid0` | 538 |
| 22 | `bad_rxs_map` | 727 | 64 | `r7_csc_5p974` | 554 |
| 23 | `bad_parent_sql` | 652 | 65 | `r7_csc_1ulp` | 554 |
| 24 | `xsup_swap_sx_2_7` | 531 | 66 | `r7_ws_x_er_name` | 524 > 342 |
| 25 | `xsup_swap_sx_2_666` | 531 | 67 | `r7_ws_a_desig` | 576 > 342 |
| 26 | `r6_xsup_sx_name_swap_only` | 531 | 68 | `r7_dec_sep_over_sph` | 888 |
| 27 | `xsup_bad_er_name` | 531 | 69 | `r7_dec_sep_over_aw` | 888 |
| 28 | `xsup_bad_sx_name` | 531 | 70 | `r7_bat_tie_2e9` | 907 |
| 29 | `xsup_bad_xmm_name` | 531 | 71 | `r7_te_rxs_q0_null` | 685 > 257 |
| 30 | `xsup_bad_csc_name` | 531 | 72 | `r7_te_erass_table_true` | 680 > 257 |
| 31 | `xsup_orphan_sx_flag` | 527 | 73 | `r7_te_g0_ref_null` | 1110 > 257 |
| 32 | `wise_clear_desig_tid1` | 582 | 74 | `r7_ovf_aw_sph` | 966 > 303 |
| 33 | `erass_sep_mismatch_tid2` | 888 | 75 | `r7_ovf_rxs_east_sep` | 948 > 859 > 303 |
| 34 | `cand_tid_decimal_2093p0` | 757 > 315 | 76 | `r7_ovf_aw30_pct` | 1005 > 303 |
| 35 | `json_subset_tids0_false` | 817 > 284 | 77 | `r7_obj_q_sample_ledger` | 368 > 247 |
| 36 | `json_subset_tids1_float` | 817 > 284 | 78 | `r7_obj_p_parent_catalog` | 369 > 247 |
| 37 | `json_rxs_east_true` | 926 > 272 | 79 | `r7_obj_p_recipes` | 673 > 247 |
| 38 | `json_aw_sph_nan_str` | 966 > 297 | 80 | `r7_obj_g_sub0` | 1099 > 247 |
| 39 | `json_aw_sph_null` | 966 > 297 | 81 | `r7_delcol_m_fx_erass` | 431 > 268 |
| 40 | `json_aw51_multi_float` | 1009 > 293 > 272 | 82 | `r7_delcol_x_er_name` | 505 > 352 > 268 |
| 41 | `json_ga_parents_float` | 1062 > 293 > 272 | 83 | `r7_delcol_a_desig` | 563 > 352 > 268 |
| 42 | `json_ledger_bcu_float` | 634 > 293 > 272 | 84 | `r7_p_4lac_3383_float` | 644 > 272 |

In [R7 section 4.1](ASTRA_R7_HUNT_MULTIWAVE_AUDIT.md#L195) order, the 27 R6 witnesses map to probes `24, 25, 26, 27, 28, 29, 30, 32, 33, 34, 35, 37, 38, 40, 41, 44, 45, 36, 46, 47, 48, 49, 42, 43, 50, 51, 39`. This includes the nine previously absent variants. Probe 31 clears X's name and stops at 527. Probe 63 truly exercises 538 with both names blank. The 33 new cases include the equal-N transfer, both CSC discrepancies, representative angle and whitespace cases, all six type and overflow examples, four object cases, three deleted headers and 3383.0. The embedded suite samples those classes. The two-sided all-catalog grid, all ten objects, 122 header removals and numeric sweep above were tested separately.

## 6. Independent statistical and physical challenge

### 6.1 Estimand, samples and refit

I built an independent numerical implementation from raw CSV fields without importing the pipeline's feature, fitting or decision code. The Gaia parallax or proper-motion veto removed 18 of 3,602, leaving 3,584. Complete dereddened radio and W1 to W3 features gave 3,371, of which 1,619 are West (Galactic longitude at least 180 degrees) and 1,752 East. For 500 I recovered the SUMSS 843 MHz fallback used as a 1.4 GHz proxy. This approximation affects the state. The first eigenvector on standardized `(-alpha_rw1, W2-W1, W3-W2)` was (0.566416, 0.573841, 0.591506), explaining 72.6913%. No X-ray, GeV or 4LAC input enters this state. The two primary response fits share zero LAT IDs.

I used equivalent clamped cubic spline spaces with linear extrapolation, pivoted QR residualization of the fixed design, analytic derivatives for the profiled residual sum of squares, bounded L-BFGS-B and a final SVD least-squares solve. Observed fits used 16 starts, eight equally spaced center fractions from 0.015 to 0.985 at each of width fractions 0.04 and 0.34. The box is q05 to q95 for the center and 0.04 to 1 times this span for width. I integrated the specified flat cosmology by quadrature for the luminosity designs. Redshift selection, band conversions and shared distance terms constrain their interpretation.

At fixed low-energy controls, LAT energy flux and variability, the projected slope in dex per LAT photon-index unit is `b_L + (b_H - b_L) expit((s - s_c)/w)`. The half-change location `s_c` generally differs from the slope zero `s0 = s_c + w ln(-b_L/b_H)`. M1 adds centered LAT log energy flux, photon index and log variability to the low-energy spline model. M3 also interacts those three predictors with the common sigmoid. The primaries have M1 rank 16 and M3 rank 19 plus two shape parameters. The additive cubic index model has rank 21. I computed `D31 = n ln(RSS1/RSS3) - 5 ln(n)`, `D3B = n ln(RSS_bilinear/RSS3) - 2 ln(n)` and `D3A = n ln(RSS_add/RSS3)`. Positive values favor M3. The last column uses the archived folds.

| Response | N | b_L | b_H | s_c | s0 | D31 | D3B | D3A | OOF residual R2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| eRASS1 West | 1377 | +0.518 | -1.437 | 0.347 | 0.161 | +217.693 | +75.464 | -15.084 | 0.222 |
| 2SXPS East | 805 | +0.853 | -1.718 | 0.515 | 0.388 | +172.202 | +43.176 | -8.287 | 0.255 |
| 2SXPS all sky | 1577 | +0.848 | -1.658 | 0.447 | 0.313 | +309.258 | +77.608 | -59.046 | 0.249 |
| 5XMM DR15 | 262 | +1.135 | -1.681 | 0.861 | 0.784 | +52.259 | +19.452 | +6.349 | 0.287 |
| Chandra CSC 2.2 | 231 | +0.650 | -1.708 | 1.220 | 0.844 | +25.705 | +3.491 | +7.755 | 0.127 |
| 2RXS rate | 1200 | +0.341 | -0.986 | 0.667 | 0.352 | +104.186 | +15.400 | +20.452 | 0.161 |
| Swift BAT 157m | 111 | +0.689 | +5.024 | 2.174 | none | -13.980 | -3.937 | +5.018 | -0.123 |
| Luminosity West | 967 | +0.615 | -1.445 | 0.616 | 0.399 | +159.026 | +43.555 | -7.601 | 0.305 |
| Luminosity East | 680 | +0.904 | -1.609 | 0.506 | 0.399 | +162.098 | +23.518 | +20.622 | 0.294 |
| Luminosity Swift all sky | 1292 | +0.929 | -1.656 | 0.527 | 0.389 | +297.508 | +54.311 | +3.358 | 0.292 |

Across the ten full fits, the largest absolute difference from the rounded release was below `4.4e-7` in D31 and `5.2e-7` in the two slopes. West and East pooled slopes are -0.345 and -0.182. Both primary widths hit their floor (0.181709 and 0.181465). BAT's center is at q95 and its large positive high-state slope is poorly constrained. The negative D31 provides no evidence of a BAT reversal and cannot establish a physical cutoff. Chandra's z31 is only 1.09. The [release search](bundle_p2_v8/REPORT.md#L69) records 7,286 fits, 21,858 starts, one retry and zero final failures. Local termination does not establish a global optimum. With unidentified shape under a vanishing interaction and active bounds, these BIC contrasts are model scores. Interpreting them as calibrated odds would be unsafe.

### 6.2 Common support and rival fits

I fitted the two tails directly within their own supports with HC3 standard errors. The last column uses all states within the indicated photon-index cut.

| Support | s below -0.1, N and slope +/- SE | s above 0.8, N and slope +/- SE | D31 |
|---|---|---|---:|
| West full | 658, +0.498 +/- 0.068 | 501, -1.280 +/- 0.129 | 217.693 |
| East full | 370, +0.693 +/- 0.113 | 328, -1.434 +/- 0.144 | 172.202 |
| West, 1.9 < Gamma < 2.4 | 281, -0.182 +/- 0.184 | 273, -1.032 +/- 0.326 | -21.807 |
| East, 1.9 < Gamma < 2.4 | 202, +0.236 +/- 0.282 | 169, -1.322 +/- 0.378 | 2.409 |

East low-tail maximum leverage is 0.999057 at tid 2025. Deleting it leaves +0.683 +/- 0.112 and maximum leverage 0.798. The bigger problem is that state and Gamma correlate at -0.703 West and -0.742 East. The low-state evidence weakens sharply on common index support. A curved index relation can project onto different slopes in the two tails.

The equal-parameter model with a nonlinear index and zero state interaction wins by 15.084 and 8.287 BIC units on the full primaries. Its OOF RMS is 0.43453 and 0.44709 dex versus 0.43465 and 0.45400 for M3. The paired loss z for M3 against additive is -0.021 and -0.915. The [reported combined model](bundle_p2_v8/README.md#L25) gains 19.11 BIC units over additive in West and loses 5.99 in East. A change in the fitted projection is reproducible. State alone has not been shown to govern the derivative at fixed photon index.

There are 212 complete-state rows with at least one W1 to W3 U, including 75 and 32 primaries. Relearning the state on 3,158 `^[ABC]{3}` rows gives N 1,302 / 772, D31 +230.260 / +184.977 and D3A +9.715 / +3.514. My West search improves the sealed D31 of +230.21 slightly. Tightening to 1,653 clean parents (including W3 S/N at least 3 and separation at most 1 arcsec) gives N 673 / 409, D31 +101.017 / +67.870 and D3A -8.638 / +11.233. Relative support against the nonlinear alternative depends on selection.

### 6.3 Paired energy shifts and a rival with zero state interaction

I used positive common rows within each contrast. Swift HB versus SB compares 2 to 10 with 0.3 to 1 keV count rates. eRASS1 p4 versus p1 compares 2 to 5 with 0.2 to 0.5 keV. The two primary paired masks share **589** IDs, despite the disjoint primary broadband fits. The primary center estimates are 0.336555 to 0.586141 and 0.292281 to 0.658634.

I replayed 200 paired resamples per contrast using the fixed designs and the seed 42 stream after the seven 60-draw band sequences. For the last two I resampled all 3,158 detection-only parents, rebuilding standardizations, PCA, selections and knots, seed 20261227. Resample fits used six independent starts with a 16-start check of the unstable last row. Intervals are empirical 2.5% and 97.5% quantiles of the center difference. All draws had defined slope zeros.

| Pair | N | Hard minus soft s_c | Shift in s0 | SD | Interval | Nonpositive / 200 |
|---|---:|---:|---:|---:|---|---:|
| Swift HB minus SB | 1554 | +0.249586 | +0.234258 | 0.07366 | [0.09020, 0.34938] | 0 |
| Swift East only | 790 | +0.119238 | +0.151127 | 0.07947 | [0.03416, 0.35759] | 0 |
| eRASS1 p4 minus p1 | 992 | +0.366353 | +0.409091 | 0.15007 | [0.12185, 0.68364] | 0 |
| eRASS1 p3 minus p1 | 1222 | +0.077430 | +0.079286 | 0.06553 | [-0.03402, 0.22621] | 14 |
| IR detections and both Swift rate flags 1 | 1274 | +0.270923 | +0.267283 | 0.08567 | [0.10987, 0.41079] | 0 |
| IR detections and both eRASS1 likelihoods at least 6 | 444 | +0.292299 | +0.306957 | 0.25308 | [0.04767, 0.57191] | 2 |

The last row first gave SD 0.27986 and upper quantile 0.62587. In a full 16-start rerun only draw 132 shifted by over 0.0001. The harder-band RSS improved by 0.13476, taking that draw from +1.97125 to +0.28750. The lower-RSS solution recovered the sealed dispersion and upper quantile. The range remains -2.109 to +2.122. The p3 test and tails of the resampling distribution caution against a general monotone energy ladder.

**Independent paired challenge.** I fitted a separate additive index spline mean in each band with zero state interaction. I divided the paired residuals by `sqrt(1 - h_ii)` from the common additive design and multiplied both residuals of each source by the same draw. I used weights `(1 - sqrt(5))/2` and `(1 + sqrt(5))/2` with probabilities `(sqrt(5) + 1)/(2 sqrt(5))` and its complement. They have mean zero and variance one. This changes the residual law from R7's symmetric signs while preserving within-pair dependence in expectation. I added these perturbations to the fitted means and refit both M3 curves with 16 starts, NumPy `default_rng(2026122708)` in tid order, 400 draws Swift followed by 400 eRASS1.

| Primary pair | D3A soft / hard | Shift fitting additive means alone | Draws at or above observed shift | Both bands with opposite slopes |
|---|---|---:|---:|---:|
| Swift | -32.73 / -57.80 | +0.18685 | 124/400 | 400/400 |
| eRASS1 | -28.74 / -51.29 | +0.28940 | 117/400 | 400/400 |

This is a conditional diagnostic with estimated means, fixed covariates and maximum leverage 0.98661 / 0.71592. These frequencies have no calibrated global significance. The paired bootstrap estimates stability of the fitted summary. The rival experiment shows how readily a different underlying relation can produce a similar summary.

### 6.4 Predictive checks, selection and nulls

* **Export integrity.** I verified the 8,502 unique (sample, tid) keys, 2,490 distinct IDs, names, targets, 21 columns, ten samples, five folds each and 68,016 squared losses. The maximum absolute error from rounded predictions and targets was `3.93e-8` or less in loss, and below `5.29e-7` over 200 RMS, residual R2 and z comparisons. Refitting all eight predictors in both primaries gave maximum prediction discrepancy below `4.35e-8` dex. The seven 47-column observatory rows agree with the metrics.
* **Training-only controls.** Rebuilding state, centering and knots on the training rows of each shuffled fold gave West/East residual R2 0.22126/0.25771 and z31 6.240/6.343. Against additive the z values were -0.047/-0.809. The baseline uses parent covariates for PCA. This test removes held-out influence on preprocessing. Shared fitted models make the rowwise loss z descriptive.
* **New spatial test.** I partitioned each primary by `floor((Galactic longitude mod 180)/30)`. I held out one contiguous sector at a time and relearned PCA, means, scales, knots and models on the other five. West test sizes were 240, 248, 233, 245, 223, 188. East sizes were 108, 107, 145, 129, 151, 165. M3 beat M1 by squared loss in all 12 sectors, but beat additive in only 3/6 per side. Pooled residual R2 was 0.23429/0.27153. M3 versus additive RMS was 0.43446 versus 0.43403 West and 0.44511 versus 0.44512 East. This spatial split reuses the known survey populations.
* **Transfer.** I recomputed eight disjoint train/test transfers. West to East and the reverse yielded unadjusted residual R2 0.17372/0.16075, z31 4.018/2.765 and z against additive 0.337/1.052. Replacing held-out targets in my forward test left raw predictions unchanged. The two verifier leakage maxima were exactly zero. The reverse passes the declared 2.5 cut and falls below 3. The reverse recentered R2 0.18376 and z31 3.747 use target outcomes. The field `strict_unadjusted_bidirectional_z3_met` is false. East XMM and NVSS to SUMSS-only residual R2 were 0.24052 and 0.30203. Transfers to ROSAT count rate have little unadjusted gain and mix response units.
* **Availability.** I rebuilt five-fold logistic fits with C = 10, fixed width 0.35 and training log-loss search over 13 centers from 0 to 1.2. West, all-sky 2RXS and East gains in bits per source were 0.018624 (1377/1619, z 3.190), 0.037817 (1200/3371, z 6.238) and 0.005122 (806/1752, z 1.162). Tid 3149 explains East's 806 available versus 805 positive responses. Availability mixes targeting, exposure, sensitivity and detection. A flux-limit likelihood would require source-specific limits.
* **Adversarial worlds.** I regenerated 200 West conditional permutations and 100 each of selection, absorption and heavy-flare worlds, independently refitting M3. Their maximum D31 values were -3.3243, -17.9543, -17.7374 and -6.5277. No D31 exceeded 10. The count 0/500 is specific to those four families. The [archived metrics](bundle_p2_v8/outputs/verified_metrics.json) also record 100/100 smooth bilinear worlds flipping signs and exceeding D31 of 10, with zero reaching D3B of 25. The sealed additive simulations record 100/100 flips and D31 above 10 in each primary, with only one full primary-gate pass per side and no BIC victory over the generating model. The paired challenge above further limits physical interpretation.
* **Outliers and ranks.** The 742 shared West and all-sky Swift rows have robust residual correlation 0.68815. The combined score has SD 1.42708. Its large values lack a standard independent Gaussian interpretation. I recovered all six same-sign dual outliers above 2.5 in order (166, 1183, 2722, 824, 485, 315), including the first three above 3. Tid 2722 carries `AAUU`. Matching by tid, I recovered both BCU scores to within `5.67e-7` for 1,167 rows and their 706 low, 73 intermediate and 388 high labels. The exported scores are uncalibrated state ranks.

## 7. Machine decision and independent Scale v1.0 ruling

The [root verdict](bundle_p2_v8/VERDICT.json) and [output verdict](bundle_p2_v8/outputs/VERDICT.json) have identical SHA-256 `f99efea8ed62a845fd7f3a6b4af9cc56a8610e53b5d1f624d5e6535870285702`. I independently evaluated the eight predicates against the metrics and also recovered both verdicts byte for byte from the [release classifier](bundle_p2_v8/reproduce_all.py#L1942). I verified the exact gate names, JSON booleans, integer revision 9, integer totals 8 and 8, `accepted_discovery=true`, `published_or_pushed=false`, hunt ID, schema `discovery_classification_scale_v1.0`, domain PHYS, offline caps A and E2 and machine status `CERTIFIED_MEASUREMENT_CROSSOVER_LAW`.

| Gate | Boolean | Decisive measured values |
|---|---|---|
| G1 West | `true` | +0.518 to -1.437, D31 217.693, D3B 75.464, z31 6.250 |
| G2 disjoint East | `true` | +0.853 to -1.718, D31 172.202, D3B 43.176, z31 6.360 |
| G3 other instruments | `true` | XMM, CSC, 2RXS signs and D31 52.259, 25.705, 104.186. BAT both positive, D31 -13.980 |
| G4 transfer | `true` | Zero leakage deltas, four raw R2 0.174, 0.161, 0.241, 0.302. Forward/reverse z 4.018/2.765, reverse recentered 3.747 |
| G5 endpoints | `true` | Center differences +0.249586 and +0.366353. Zero nonpositive shifts in each 200 |
| G6 luminosity and availability | `true` | Luminosity D31 159.026/162.098 and residual R2 0.305/0.294. West and ROSAT availability pass |
| G7 four specified nulls | `true` | 0/500 exceed 10, global maximum -3.324267 |
| G8 sensitivities | `true` | Joint clean, 4LAC, LoTSS and single coordinate D31 129.110, 124.256, 160.646, 166.121 |

I crossed one threshold per gate in isolation. Each flipped just that predicate and removed full certification. I tested the reverse unadjusted z at 2.5 and 2.499999, recovering pass and fail. Either leakage delta set to `5e-324` gave `DISQUALIFIED_TARGET_LEAKAGE`. The verifier's hygiene check rejected integer 1 substituted for each gate individually in both verdicts, as well as float revision or totals and integer substitutes for the two decision booleans. A classifier success on its own cannot authenticate inputs.

### 7.1 Novelty and the sentence being graded

I reconciled [Gate V0](bundle_p2_v8/GATE_V0_REPORT.md#L7) to G. The 2026-12-27 05:20:03 UTC snapshot records a 4,277-byte index, SHA-256 `10863663b2c3cc31caa75a46639fb0055ea5cd3ecf51ecc489a914923cd8decd`, ten distinct submission URLs and body digests, HTTP 200 and zero recorded mentions of 4FGL or 4LAC. The NEOWISE entry has 15 mentions of 2SXPS and a different outcome. The dated snapshot cannot establish the present contents of the hunt. The relevant background includes [Ghisellini et al. on the blazar sequence](https://arxiv.org/abs/1702.02571), [Marchesini et al. on Swift X-rays and Fermi BL Lacs](https://arxiv.org/abs/2004.02968) and [Haemmerich et al. on BlazEr1](https://arxiv.org/abs/2510.25589). Cross-matching blazars across these bands has clear precedents. Neither a keyword census nor my targeted literature check establishes worldwide priority.

**The claim I grade.** On the two specified, versioned, selected source samples under the stated radio and infrared controls at fixed LAT energy flux and variability, the fitted between-source partial slope of log X-ray response with respect to the LAT photon index is positive at low state and negative at high state. In the two specified paired endpoint fits the harder band's sigmoid center is higher. Failure to reproduce the signs or a nonpositive primary center difference on these same masks would falsify the corresponding part.

[Scale v1.0 class A](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L26) is appropriate for a quantified, reusable spectral measurement worth separate study. [TIC 146909530](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L133) is a useful scale comparison for a reversal with open interpretation. The [PHYS criterion](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L49) applies to the spectral relation under test. The [E2 requirements](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L39) are met for that sentence by the complementary instruments, disjoint primary masks, direct checks of the sealed data, adversarial refits, competitor, selection sensitivities, nulls and reproducible custody. The proposed grade was visible. This is one internal independent review and carries no separate blind or [cross-family vote](../../../DISCOVERY_CLASSIFICATION_SCALE.md#L233).

I find no demonstrated change of reference at S level. E3 would require external recovery or qualifying acceptance. Non-simultaneous measurements, mixed classes, common support, correlated LAT flux and index errors, disparate responses, selection and the successful additive rival leave a within-source switch or a change from inverse Compton to synchrotron emission at **E1**. A decisive test would freeze the selection, calibration and uncertainties for an untouched instrument or epoch, compare predictive loss against the nonlinear alternative and use contemporaneous response-aware spectra to distinguish mechanisms.

## 8. Required disposition

Keep the eight versions sealed. The exact R7 defects were repaired, including the sole escaped P count and the master orphan. **R8-1 blocks final release sign-off** because the validator still permits a measurement to disappear under a value-preserving edit, and its own typed failure and exactness claims have counterexamples. The byte-verified projection survives.

1. In a successor, use one explicit numerical grammar and conversion path for validated cells and analysis. Either reject unsupported tokens with field and tid or preserve their values when constructing the frames. Check finite representability, positivity and missing masks through feature selection. Assert membership by tid as well as N. Retain the named blank and measured zero controls.
2. Enforce the documented whitespace rule on the association fields, or explicitly enumerate a narrower checked identifier set. Define supported token sizes and exponents. Use exact scaled integers or rational comparison for the angular predicates, or prove that a private decimal context covers the entire admitted domain. Include both boundary errors in section 1.5.
3. Preserve the 7 controls and 84 negative probes. Add the executable counterexamples, assert exact exception class, and check lossless handoff into the science frames. Maintain the external pin for full byte custody. Repeat the 16-file predecessor comparisons, gate checks and two outer replays under a new external digest.

At close I rechecked the eight pins and compared the opening and closing snapshots of all 197 protected files (181 payloads, eight manifests, seven earlier audits and the Scale) by path, size, last-write time and SHA-256. No changes were observed. The sole retained deliverable of this review is this report. I did not edit, reseal, publish or push any release.

VERDICT: ASTRA_NEEDS_FIX
