# Gate V0 Literature, Archive & SkyDex Novelty Clearance Report (`bundle_p2_v10`)

All live Gate V0 queries are recorded with timestamps, URLs, HTTP status codes, and SHA-256 body digests in `data/gate_v0_live_receipts.json` (initial snapshot `2026-12-25T03:36:55Z`; R2 live reconciliation `2026-12-25T14:55:00Z`; R4 live hunt recheck `2026-12-27T02:51:34Z`; R5 live hunt recheck `2026-12-27T05:20:03Z`, re-verified at `2026-12-27T06:32:50Z` in `ASTRA_R5`).

---

## 1. SkyDex Clearance (`/hunt: multiwavelength-galaxy-connections`)

1. **Dated `2026-12-25` (`7` entries), `2026-12-27T02:51Z` (`9` entries), and Live `2026-12-27T05:20Z` (`10` entries; `https://skydex.org/hunts.txt?id=multiwavelength-galaxy-connections`, HTTP 200, `4,277 B`, SHA-256 `10863663b2c3cc31caa75a46639fb0055ea5cd3ecf51ecc489a914923cd8decd`):**
   - `multiepoch-xray-neowise-galaxy-coupling.md`: **Explicit `2SXPS` overlap disclosure:** Uses `Swift-XRT 2SXPS` (`15` mentions), `Chandra CSC 2.1` (`9` mentions), and blazar exclusions (`6` mentions) to study X-ray vs 10-year NEOWISE variability. Contains `0` mentions of `4FGL` or `4LAC` and studies a different outcome.
   - Remaining `6` submissions from `2026-12-25` (`six-band-galaxy-residual-information-matrix.md`, `cold-ism-ifu-multiwavelength-galaxy-couplings.md`, `hi-uv-extended-disk-multiwavelength-couplings.md`, `radio-optical-ir-desi-galaxy-coupling.md`, `erosita-ls10-radio-uv-galaxy-couplings.md`, `tyche-2026-desi-erass1-quiescent-xbongs.md`): `0/6` mention `4FGL` or `4LAC`.
   - Two additions live at `2026-12-27T02:51Z` (`alfalfa-pair-centroids.md`, `xcoldgass-co21-redshift-audit.md`) plus one further addition live at `2026-12-27T05:20Z` (`hydrogen-gas-core-collapse-supernova-hosts.md`): all `10` full submission texts were fetched (`HTTP 200`) with individual SHA-256 digests archived in `data/gate_v0_live_receipts.json`; **`0/10` mention `4FGL` or `4LAC`**.
2. **SkyDex Index & Open PRs (`https://skydex.org/llms.txt`, HTTP 200):**
   - Frozen `2026-12-25T03:36Z` snapshot contained `2,423` findings (`2,458` lines); R2 recheck on `2026-12-25` saw `2,553` lines (`2,517+` findings) and open GitHub PRs `#3735, #3665, #3474, #2176` (all unrelated). Neither keyword scans nor dated receipts establish universal priority or external validation.

---

## 2. Live arXiv, Crossref & Zenodo Results (With Explicit Prior-Art Credit)

- **arXiv (`export.arxiv.org/api/query`, HTTP 200):** `all:"blazar" AND all:"sign reversal" AND all:"X-ray"` -> `0` hits; `all:"eRASS1" AND (all:"4FGL" OR all:"4LAC")` -> `1` hit (`2612.36793v1`, Galactic pulsars); `all:"2SXPS" AND (all:"4FGL" OR all:"4LAC")` -> `1` hit (`2203.14780v2`, IceCube neutrinos).
- **Zenodo (`https://zenodo.org/api/records`, HTTP 200, verified `2026-12-25` and `2026-12-27`):**
  - `+4FGL +eRASS1 +blazar` -> `0` hits; `+4FGL +2SXPS +blazar` -> `0` hits.
  - **`+4LAC +X-ray +gamma-ray` (`https://zenodo.org/api/records?q=%2B4LAC%20%2BX-ray%20%2Bgamma-ray&size=25`):** Returns **`15` hits** (`7371814`, `19849607`, `22875440`, `20359016`, `20469861`, `19808579`, `20359145`, `20359264`, `20359262`, `20359260`, `20359258`, `20359024`, `19807060`, `21460975`, `23352136`), including ISP BL Lac X-ray spectral surveys (`19849607` / `20469861`) and Swift-XRT hardness analyses (`19807060` / `20359024`). None tests conditional `d(log F_X)/d(Gamma_GeV)` fitted projections along `s_pc1`.
- **Prior-Art Attribution:**
  1. **Fossati et al. (1998, `astro-ph/9804103`) & Ghisellini et al. (2017, `arXiv:1702.02571`):** Blazar sequence and evolving two-hump SEDs.
  2. **Massaro et al. (2012, `10.1088/0004-637x/750/2/138`), Giommi et al. (2024, `arXiv:2401.10548`):** WISE strip and predictive IR diagnostics.
  3. **Marchesini et al. (2020, `arXiv:2004.02968`):** XRT and Fermi in 351 BL Lacs, including detectability and X-ray relation to mid-IR color.
  4. **Haemmerich et al. (2026, *BlazEr1* v2, `arXiv:2510.25589v2`, `10.1051/0004-6361/202557854`, Sec. 5.7.1) & Ding et al. (2025, `10.1088/1538-3873/ade479`):** eRASS1 blazar catalog, X-ray/gamma-ray flux-flux and index-index comparisons, and BCU classification (uses `log F_gamma` as ordinate, different estimand).
  5. **Sambruna et al. (2009, `arXiv:0912.2721`) & Pian et al. (1997, `astro-ph/9710331`):** BAT, LAT, and synchrotron tails reaching hard X-rays in extreme HSP states.
  6. **Ballet et al. (2023, `4FGL-DR4`, `arXiv:2307.12546v4`), Ajello et al. (2022, `4LAC-DR3`, `arXiv:2209.12070v2`), Jespersen et al. (2025, `arXiv:2503.03816v2`):** Source catalogs and optical/IR information-prediction motivation.

**Narrow Novelty Scope:** Distinction is claimed strictly for the measured **between-source conditional `d(log F_X)/d(Gamma_GeV)` fitted projections along radio/IR-only `s_pc1` at fixed GeV flux and variability**, compared against linear, smooth bilinear/quadratic, class, and nonlinear `M_AddGamma` baselines across six X-ray archives and paired sub-band endpoints (`s_c(E_X)`). Underlying two-hump radiation physics and energy dependence are established prior art.

**Gate V0 Verdict:** **`CLEAR` (for the narrow conditional estimand only)**.
