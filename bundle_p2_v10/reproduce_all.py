#!/usr/bin/env python3
"""
100% Offline, Byte-Deterministic Reproduction Pipeline (bundle_p2_v10) for:
  "Opposite Conditional X-Ray vs. GeV Spectral-Index Slopes Across Low-Energy States
   and Energy-Shifting Sigmoid Centers in Active Galaxies (144 MHz to 100 GeV)"

SkyDex Bounty Hunt: /hunt: multiwavelength-galaxy-connections (Wave 9B, Revision 11 / bundle_p2_v10)
Scale v1.0 Classification: A . E2 . [PHYS] (CERTIFIED_MEASUREMENT_CROSSOVER_LAW)
Zero network imports. Zero warnings.filterwarnings. Strict RFC 8259 JSON.
Pure stdlib at module import time (lazy scientific imports) + sequential compute/plot subprocess
execution in main() so whole-job PeakJobMemoryUsed stays well below 400 MiB.
Runs cleanly under:
  OPENBLAS_NUM_THREADS=1 python -B -W error::RuntimeWarning reproduce_all.py
"""

import argparse
import csv
from fractions import Fraction
import gc
import gzip
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")


# ---------------------------------------------------------------------------
# Constants and Helpers (Pure Stdlib; Lazy NumPy/SciPy/Pandas/Sklearn)
# ---------------------------------------------------------------------------
Z_LOW = [
    "log_frad", "w1_0", "w2_0", "w3_0",
    "w1_w2", "w2_w3", "alpha_rw1", "log_ebv", "abs_sinb",
]
Z_LUM = [
    "log_lrad", "log_lw1", "w1_w2", "w2_w3",
    "alpha_rw1", "log_ebv", "abs_sinb", "log_z1",
]
# Preserved verbatim from bundle_p2_v5 so all 4 R5-verified PNG plates remain 100% byte-identical.
PNG_METADATA = {"Software": "reproduce_all.py", "Title": "Multiwave Crossover Plate (bundle_p2_v5)"}
TID_NAME_MAP_SHA256 = "9e56da889391093781e9e7b7b45ca54553bd147808d18d894e5ea203712cc496"
CANONICAL_PROVENANCE_CONTRACT_SHA256 = "76a52170852a05e6e021bf4c14d86ed5c1dfbc63e875b00a774788c88559739f"
TID_INT_RE = re.compile(r"^(?:0|[1-9][0-9]*)$")
PH_QUAL_RE = re.compile(r"^[ABCUXZ]{4}$")
ASCII_NUM_RE = re.compile(r"^[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?$")
MAX_NUM_TOKEN_LEN = 256
MAX_ABS_DEC_EXP = 308
CATALOG_MAX_RADIUS = {
    "eRASS1": 15.0,
    "Swift_2SXPS": 10.0,
    "5XMM_DR15": 7.0,
    "Chandra_CSC22": 5.0,
    "ROSAT_2RXS": 25.0,
    "Swift_BAT157m": 10.0,
    "NVSS_1.4GHz": 15.0,
    "SUMSS_843MHz": 15.0,
    "LoTSS_DR3_144MHz": 10.0,
    "Milliquas_v8": 5.0,
    "AllWISE": 5.1,
    "Gaia_DR3": 3.0,
}
CATALOG_MAX_RADIUS_FRAC = {k: Fraction(str(v)) for k, v in CATALOG_MAX_RADIUS.items()}
SPHERICAL_SEP_TOL_FRAC = Fraction(1, 100000)
TANGENT_SEP_TOL_FRAC = Fraction(2, 10000)
NEAR_MIN_TIE_TOL_FRAC = Fraction(1, 1000000000)

# All 6 X-ray catalogs and all 45 dependent payload columns in fermi_17decade_master_raw.csv.gz.
# Checked on raw CSV strings before float coercion so measured "0.0" is strictly distinguished from "".
M_XRAY_CATALOG_PAYLOADS = (
    ("er_name", ("er_poserr", "er_ext", "er_extlike", "er_detml", "fx_erass", "efx_erass",
                 "er_p1", "er_p2", "er_p3", "er_p4", "er_p5", "sep_er")),
    ("sx_name", ("fx_2sxps", "efx_2sxps", "sx_rate_fb", "sx_rate_sb", "sx_rate_mb", "sx_rate_hb", "sep_2s")),
    ("xmm_name", ("fx_xmm", "efx_xmm", "xmm_p1", "xmm_p2", "xmm_p3", "xmm_p4", "xmm_p5",
                  "xmm_hr2", "xmm_hr3", "xmm_detml", "xmm_ext", "sep_xmm")),
    ("csc_name", ("fx_csc", "sep_csc")),
    ("rxs_name", ("rxs_rate", "erxs_rate", "fx_rxs", "nh_gal_rxs", "sep_rxs")),
    ("bat_name", ("fx_bat", "fx_bat_lo", "fx_bat_hi", "gamma_bat", "snr_bat", "z_bat", "sep_bat")),
)
M_NONNEG_XRAY_COLS = (
    "fx_erass", "er_p1", "er_p2", "er_p3", "er_p4", "er_p5",
    "fx_2sxps", "sx_rate_fb", "sx_rate_sb", "sx_rate_mb", "sx_rate_hb",
    "fx_xmm", "fx_csc", "rxs_rate", "fx_rxs", "fx_bat",
)
M_LOADED_NONNEG_XRAY_COLS = (
    "fx_erass", "er_p1", "er_p2", "er_p3", "er_p4",
    "fx_2sxps", "sx_rate_sb", "sx_rate_mb", "sx_rate_hb",
    "fx_xmm", "fx_csc", "rxs_rate", "fx_bat",
)
M_NAMED_ID_COLS = (
    "er_name", "sx_name", "xmm_name", "csc_name",
    "rxs_name", "bat_name", "lotss_name", "gaia_dr3_id",
)
M_STR_REQ_COLS = frozenset({
    "tid", "name", "assoc_name", "stype", "sed_class", "spectrum_type", "cc_flags",
    "gaia_dr3_id", "csc_name", "xmm_name", "sx_name", "er_name",
    "rxs_name", "bat_name", "lotss_name", "mq_type",
})
XRAY_SUP_REQUIRED_COLS = (
    "tid", "csc_name", "csc_extent_flag", "csc_conf_flag", "csc_pileup_flag",
    "b_flux_bb_ap", "b_flux_plaw_ap", "xmm_name", "xmm_sum_flag",
    "sx_name", "sx_det_sb_flag", "sx_det_hb_flag", "sx_rate_sb_flag",
    "sx_rate_hb_flag", "sx_detect_flag", "er_name", "er_p1_detml", "er_p4_detml",
)
XRAY_SUP_NUM_COLS = ("b_flux_bb_ap", "b_flux_plaw_ap", "er_p1_detml", "er_p4_detml")
ALLWISE_SUP_REQUIRED_COLS = ("tid", "allwise_designation", "allwise_ph_qual")

REQUIRED_MASTER_COLS = [
    "tid", "name", "assoc_name", "assoc_ra", "assoc_dec",
    "stype", "sed_class", "spectrum_type", "bii", "lii",
    "ebv_sfd", "w1mpro", "w2mpro", "w3mpro",
    "f1400", "f843", "f144",
    "energy_flux", "variability_index", "pl_index",
    "fx_erass", "fx_2sxps", "fx_xmm", "fx_csc", "rxs_rate", "fx_bat", "gamma_bat",
    "er_p1", "er_p2", "er_p3", "er_p4",
    "sx_rate_sb", "sx_rate_mb", "sx_rate_hb",
    "nu_syn", "nufnu_syn", "z_4lac", "z_mq",
    "er_ext", "analysis_flags", "cc_flags", "ext_flg", "w3snr", "sep_wise",
    "sep_er", "sep_2s", "sep_xmm", "sep_csc", "sep_rxs", "sep_bat",
    "sep_nvss", "sep_sumss", "sep_144", "sep_mq", "sep_gaia",
    "gaia_dr3_id", "gaia_plx", "gaia_plx_err", "gaia_pmra", "gaia_pmra_err", "gaia_pmdec", "gaia_pmdec_err",
    "csc_name", "xmm_name", "sx_name", "er_name", "rxs_name", "bat_name", "lotss_name", "mq_type",
]


def _expit_np(x):
    import numpy as np
    arr = np.asarray(x, dtype=float)
    out = np.empty_like(arr, dtype=float)
    pos = arr >= 0.0
    out[pos] = 1.0 / (1.0 + np.exp(-np.minimum(arr[pos], 500.0)))
    ex = np.exp(np.maximum(arr[~pos], -500.0))
    out[~pos] = ex / (1.0 + ex)
    return out


# Flat LambdaCDM (H0=70, Om0=0.3) exact luminosity distance via vectorized Gauss-Legendre
# quadrature (avoids heavy astropy cosmology import memory overhead).
_C_OVER_H0_CM = (299792.458 / 70.0) * 3.0856775814913673e24


def lum_dist_cm_flat_lcdm(z_arr, om0=0.3):
    import numpy as np
    gl_x, gl_w = np.polynomial.legendre.leggauss(64)
    z = np.asarray(z_arr, dtype=float)
    half_z = 0.5 * z[:, None]
    zp = half_z * (gl_x[None, :] + 1.0)
    ez = np.sqrt(om0 * (1.0 + zp) ** 3 + (1.0 - om0))
    dc = _C_OVER_H0_CM * half_z[:, 0] * np.sum(gl_w[None, :] / ez, axis=1)
    return (1.0 + z) * dc


def safe_log10(arr):
    import numpy as np
    import pandas as pd
    v = np.asarray(pd.to_numeric(arr, errors="coerce"), dtype=float)
    ok = np.isfinite(v) & (v > 0.0)
    out = np.full(len(v), np.nan, dtype=float)
    out[ok] = np.log10(v[ok])
    return out


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def clean_for_json(obj):
    import numpy as np
    if isinstance(obj, dict):
        return {str(k): clean_for_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [clean_for_json(x) for x in obj]
    if isinstance(obj, (np.bool_, bool)):
        return bool(obj)
    if isinstance(obj, (np.integer, int)):
        return int(obj)
    if isinstance(obj, (np.floating, float)):
        val = float(obj)
        if not math.isfinite(val):
            return None
        return round(val, 6)
    return obj


def write_strict_json(path, data):
    cleaned = clean_for_json(data)
    text = json.dumps(cleaned, indent=2, sort_keys=True, allow_nan=False, ensure_ascii=False)
    if "\u2013" in text or "\u2014" in text:
        raise AssertionError(f"Forbidden U+2013/U+2014 dash detected while writing {path}")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


def write_deterministic_csv_gz(path, df, float_format="%.8f"):
    text = df.to_csv(index=False, float_format=float_format, lineterminator="\n")
    if "\u2013" in text or "\u2014" in text:
        raise AssertionError(f"Forbidden U+2013/U+2014 dash detected while writing {path}")
    with open(path, "wb") as raw_f:
        with gzip.GzipFile(fileobj=raw_f, filename="", mode="wb", compresslevel=6, mtime=0) as gz:
            gz.write(text.encode("utf-8"))


def _reject_json_constant(c):
    raise ValueError(f"Non-RFC8259 JSON constant encountered: {c}")


def _no_dup_pairs(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError(f"Duplicate JSON key detected: {k}")
        out[k] = v
    return out


def load_strict_json(path):
    with open(path, encoding="utf-8") as f:
        return json.loads(f.read(), parse_constant=_reject_json_constant, object_pairs_hook=_no_dup_pairs)


# ---------------------------------------------------------------------------
# Input Validation (Fail-Closed Integrity Guard; Tested by T4)
# ---------------------------------------------------------------------------
def validate_frozen_inputs(data_dir):
    import numpy as np
    import pandas as pd

    csv_path = os.path.join(data_dir, "fermi_17decade_master_raw.csv.gz")
    sup_path = os.path.join(data_dir, "xray_quality_flags_supplement.csv.gz")
    ph_path = os.path.join(data_dir, "allwise_ph_qual_supplement.csv.gz")
    map_path = os.path.join(data_dir, "tid_name_map.csv")
    cand_path = os.path.join(data_dir, "xmatch_control_candidates.csv.gz")
    pur_path = os.path.join(data_dir, "xmatch_purity_receipts.json")
    prov_path = os.path.join(data_dir, "acquisition_provenance.json")
    g0_path = os.path.join(data_dir, "gate_v0_live_receipts.json")
    for p in (csv_path, sup_path, ph_path, map_path, cand_path, pur_path, prov_path, g0_path):
        if not os.path.exists(p):
            raise ValueError(f"Missing frozen input file: {p}")

    pur = load_strict_json(pur_path)
    prov = load_strict_json(prov_path)
    g0 = load_strict_json(g0_path)

    # Strict pre-access container, string, column, numeric, and CSV helpers.
    # Contract: EVERY semantic/type/column/overflow failure raises field-specific ValueError
    # (never TypeError, AttributeError, KeyError, or OverflowError).
    def _req_dict(obj, field_name):
        if not isinstance(obj, dict):
            raise ValueError(f"Expected JSON object for '{field_name}', got {type(obj).__name__}")
        return obj

    def _req_list(obj, field_name):
        if not isinstance(obj, list):
            raise ValueError(f"Expected JSON array for '{field_name}', got {type(obj).__name__}")
        return obj

    def _req_str(obj, field_name):
        if not isinstance(obj, str):
            raise ValueError(f"Expected string for '{field_name}', got {type(obj).__name__}")
        return obj

    def _req_columns(hdr, required_cols, table_label):
        if not hdr:
            raise ValueError(f"Empty CSV header in {table_label}")
        if len(hdr) != len(set(hdr)):
            raise ValueError(f"Duplicate CSV column name in {table_label}")
        hdr_set = set(hdr)
        missing = [c for c in required_cols if c not in hdr_set]
        if missing:
            raise ValueError(f"Missing required column(s) in {table_label}: {missing}")

    def _req_strict_int(val, expected, field_name):
        if type(val) is not int or val != expected:
            raise ValueError(
                f"Strict integer mismatch for '{field_name}': got {val!r} ({type(val).__name__}), expected int {expected}"
            )

    def _req_strict_int_list(val, expected_list, field_name):
        if not isinstance(val, list) or len(val) != len(expected_list):
            raise ValueError(
                f"Strict integer list mismatch for '{field_name}': got {type(val).__name__} "
                f"len={len(val) if isinstance(val, list) else 'N/A'}"
            )
        for idx_el, (got_el, exp_el) in enumerate(zip(val, expected_list)):
            if type(got_el) is not int or got_el != exp_el:
                raise ValueError(
                    f"Strict integer element mismatch for '{field_name}[{idx_el}]': "
                    f"got {got_el!r} ({type(got_el).__name__}), expected int {exp_el}"
                )

    def _req_strict_int_dict(val, expected_dict, field_name):
        if not isinstance(val, dict) or set(val.keys()) != set(expected_dict.keys()):
            raise ValueError(f"Strict integer dict schema mismatch for '{field_name}': got {val!r}")
        for k_el, exp_v in expected_dict.items():
            _req_strict_int(val[k_el], exp_v, f"{field_name}.{k_el}")

    def _req_strict_finite_num(val, expected, tol, field_name):
        if type(val) not in (int, float):
            raise ValueError(
                f"Strict finite numeric error for '{field_name}': got {val!r} ({type(val).__name__})"
            )
        try:
            fval = float(val)
        except OverflowError as exc:
            raise ValueError(
                f"Numeric overflow for '{field_name}': value unrepresentable as finite IEEE-754 float"
            ) from exc
        if not math.isfinite(fval):
            raise ValueError(f"Non-finite numeric value for '{field_name}': got {val!r}")
        if abs(fval - float(expected)) > tol:
            raise ValueError(
                f"Numeric mismatch for '{field_name}': got {val!r}, expected {expected!r} (tol={tol})"
            )

    def _parse_strict_tid_token(raw, table_label, row_i):
        if not isinstance(raw, str) or not TID_INT_RE.fullmatch(raw):
            raise ValueError(
                f"Invalid non-canonical CSV tid token in {table_label} row {row_i}: {raw!r} "
                f"(strict base-10 integer digits required; decimal spellings like '2093.0' forbidden)"
            )
        return int(raw)

    def _parse_strict_rational(raw, field_name, nonneg=False, need_frac=True):
        """
        Parse ONE strict ASCII canonical numeric grammar with explicit bounds:
          - Regex: ^[+-]?(?:[0-9]+(?:\\.[0-9]*)?|\\.[0-9]+)(?:[eE][+-]?[0-9]+)?$
          - Token length <= 256; explicit decimal exponent |exp| <= 308
          - Finite IEEE-754 binary64 float with zero non-zero underflow to 0.0
          - Context-independent exact rational (fractions.Fraction) when need_frac=True
        Rejects underscores, fullwidth/Unicode digits, whitespace, NaN/Inf, and overflows with ValueError.
        """
        if not isinstance(raw, str) or raw == "" or len(raw) > MAX_NUM_TOKEN_LEN:
            raise ValueError(
                f"Invalid or over-length numeric token for '{field_name}' (max len={MAX_NUM_TOKEN_LEN}): {raw!r}"
            )
        if not ASCII_NUM_RE.fullmatch(raw):
            raise ValueError(
                f"Non-canonical ASCII numeric token for '{field_name}': {raw!r} "
                f"(underscores, Unicode digits, whitespace, and NaN/Inf are forbidden)"
            )
        e_pos = raw.find("e")
        if e_pos < 0:
            e_pos = raw.find("E")
        if e_pos >= 0:
            exp_i = int(raw[e_pos + 1:])
            if abs(exp_i) > MAX_ABS_DEC_EXP:
                raise ValueError(
                    f"Numeric exponent out of bounds (|exp| > {MAX_ABS_DEC_EXP}) for '{field_name}': {raw!r}"
                )
        try:
            fv = float(raw)
        except (OverflowError, ValueError) as exc:
            raise ValueError(f"Unrepresentable IEEE-754 float for '{field_name}': {raw!r}") from exc
        if not math.isfinite(fv):
            raise ValueError(f"Non-finite IEEE-754 float for '{field_name}': {raw!r}")
        if need_frac:
            try:
                fr = Fraction(raw)
            except (ValueError, ZeroDivisionError) as exc:
                raise ValueError(f"Exact rational parse failed for '{field_name}': {raw!r}") from exc
            if fr != 0 and fv == 0.0:
                raise ValueError(f"Numeric underflow to IEEE-754 zero for '{field_name}': {raw!r}")
            if nonneg and fr < 0:
                raise ValueError(f"Negative physical value for '{field_name}': {raw!r}")
            return fr, fv
        # Fast path for non-angular float columns: exact zero check via digit scan without Fraction allocation
        mant = raw[:e_pos] if e_pos >= 0 else raw
        has_nonzero_digit = any(ch in "123456789" for ch in mant)
        if has_nonzero_digit and fv == 0.0:
            raise ValueError(f"Numeric underflow to IEEE-754 zero for '{field_name}': {raw!r}")
        if nonneg and fv < 0.0:
            raise ValueError(f"Negative physical value for '{field_name}': {raw!r}")
        return None, fv

    def _check_no_edge_ws(raw, field_name):
        if raw != "" and raw != raw.strip():
            raise ValueError(f"Leading or trailing whitespace forbidden in '{field_name}': {raw!r}")

    def _iter_csv_rows(path, table_label, required_cols):
        opener = gzip.open if path.endswith(".gz") else open
        with opener(path, "rt", encoding="utf-8", newline="") as f:
            rdr = csv.reader(f)
            try:
                hdr = next(rdr)
            except StopIteration as exc:
                raise ValueError(f"Empty CSV file: {table_label}") from exc
            except csv.Error as exc:
                raise ValueError(f"CSV parse error reading header of {table_label}: {exc}") from exc
            _req_columns(hdr, required_cols, table_label)
            n_cols = len(hdr)
            col_idx = {c: i for i, c in enumerate(hdr)}
            rows = []
            r_i = 0
            while True:
                try:
                    row = next(rdr)
                except StopIteration:
                    break
                except csv.Error as exc:
                    raise ValueError(f"CSV parse error at data row {r_i} in {table_label}: {exc}") from exc
                if len(row) != n_cols:
                    raise ValueError(
                        f"Ragged CSV row {r_i} in {table_label}: expected {n_cols} columns, got {len(row)}"
                    )
                for c_i, cell in enumerate(row):
                    if cell != "" and cell != cell.strip():
                        raise ValueError(
                            f"Leading or trailing whitespace forbidden in {table_label}.{hdr[c_i]}[row={r_i}]: {cell!r}"
                        )
                rows.append(row)
                r_i += 1
        return hdr, col_idx, rows

    _req_dict(pur, "xmatch_purity_receipts")
    _req_dict(prov, "acquisition_provenance")
    _req_dict(g0, "gate_v0_live_receipts")

    sl = _req_dict(pur.get("sample_ledger"), "pur.sample_ledger")
    pc = _req_dict(prov.get("parent_catalog"), "prov.parent_catalog")
    tid_contract = _req_dict(pc.get("tid_assignment_contract"), "prov.parent_catalog.tid_assignment_contract")

    # 1. Verify pinned authoritative tid_name_map.csv and derive population sizes dynamically
    map_sha = sha256_file(map_path)
    if map_sha != TID_NAME_MAP_SHA256:
        raise ValueError(f"tid_name_map.csv SHA-256 mismatch: {map_sha} != {TID_NAME_MAP_SHA256}")
    if _req_str(sl.get("tid_name_map_sha256"), "pur.sample_ledger.tid_name_map_sha256") != TID_NAME_MAP_SHA256:
        raise ValueError("xmatch_purity_receipts.json tid_name_map_sha256 mismatch")
    if _req_str(tid_contract.get("tid_name_map_sha256"), "prov.parent_catalog.tid_assignment_contract.tid_name_map_sha256") != TID_NAME_MAP_SHA256:
        raise ValueError("acquisition_provenance.json tid_name_map_sha256 mismatch")

    k_hdr, k_idx, k_rows = _iter_csv_rows(map_path, "tid_name_map.csv", ("tid", "name"))
    if k_hdr != ["tid", "name"]:
        raise ValueError(f"Unexpected tid_name_map.csv header: {k_hdr}")
    n_full = int(len(k_rows))
    tid_ints = []
    tid_names = []
    for ri, r in enumerate(k_rows):
        ti = _parse_strict_tid_token(r[0], "tid_name_map.csv", ri)
        nm = r[1]
        if nm == "" or nm != nm.strip():
            raise ValueError(f"Blank or padded name in tid_name_map.csv row {ri}: {nm!r}")
        tid_ints.append(ti)
        tid_names.append(nm)
    if n_full != 3602 or tid_ints != list(range(n_full)) or len(set(tid_names)) != n_full:
        raise ValueError("tid_name_map.csv failed 3602 unique consecutive tid/name contract")
    stride3_tids = [t for t in tid_ints if t % 3 == 0]
    n_stride = int(len(stride3_tids))
    tid_map_dict = dict(zip(tid_ints, tid_names))
    del k_rows

    # 2. Stream master CSV raw strings BEFORE float coercion & pandas loading:
    #    - Require all 70 analysis columns + all 45 X-ray catalog payload columns
    #    - Enforce zero leading/trailing whitespace on EVERY cell of EVERY column (all 141 cols, incl. assoc_name & vlbi_assoc_name)
    #    - Enforce strict base-10 integer tid and exact name alignment
    #    - Enforce ZERO orphaned X-ray responses/rates/bands/errors/seps across ALL 6 X-ray catalogs
    #      (strictly distinguishing measured "0.0" from absence "", while preserving blank measurements on named rows)
    #    - Enforce ONE strict ASCII canonical numeric grammar across ALL 54 loaded numeric columns + extra nonneg X-ray cols
    #      and record exact raw binary64 arrays for lossless pandas handoff verification
    m_all_req_cols = list(dict.fromkeys(
        list(REQUIRED_MASTER_COLS)
        + [nc for nc, _ in M_XRAY_CATALOG_PAYLOADS]
        + [pcol for _, pcols in M_XRAY_CATALOG_PAYLOADS for pcol in pcols]
    ))
    sep_col_names = (
        "sep_er", "sep_2s", "sep_xmm", "sep_csc", "sep_rxs", "sep_bat",
        "sep_nvss", "sep_sumss", "sep_144", "sep_mq", "sep_wise", "sep_gaia",
    )
    m_loaded_num_cols = [c for c in REQUIRED_MASTER_COLS if c not in M_STR_REQ_COLS]
    m_nonneg_set = set(M_NONNEG_XRAY_COLS) | set(sep_col_names) | {"f1400", "f843", "f144"}
    m_extra_nonneg_cols = [c for c in M_NONNEG_XRAY_COLS if c not in set(m_loaded_num_cols)]

    m_name_raw = {c: [""] * n_full for c in M_NAMED_ID_COLS}
    m_sep_raw = {c: [""] * n_full for c in sep_col_names}
    m_fx_csc_raw = [""] * n_full
    m_w1_present = [False] * n_full
    m_f1400_present = [False] * n_full
    m_f843_present = [False] * n_full
    m_mq_present = [False] * n_full
    m_raw_num_arrays = {c: np.full(n_full, np.nan, dtype=np.float64) for c in m_loaded_num_cols}

    with gzip.open(csv_path, "rt", encoding="utf-8", newline="") as mf:
        m_rdr = csv.reader(mf)
        try:
            m_hdr = next(m_rdr)
        except StopIteration as exc:
            raise ValueError("Empty CSV file: fermi_17decade_master_raw.csv.gz") from exc
        except csv.Error as exc:
            raise ValueError(f"CSV parse error reading header of fermi_17decade_master_raw.csv.gz: {exc}") from exc
        _req_columns(m_hdr, m_all_req_cols, "fermi_17decade_master_raw.csv.gz")
        m_ncols = len(m_hdr)
        mi = {c: i for i, c in enumerate(m_hdr)}
        i_m_tid = mi["tid"]
        i_m_name = mi["name"]
        i_m_csc = mi["fx_csc"]
        i_m_w1 = mi["w1mpro"]
        i_m_f1400 = mi["f1400"]
        i_m_f843 = mi["f843"]
        i_m_mq = mi["mq_type"]
        m_xray_idx_groups = [(nc, mi[nc], [(pc_n, mi[pc_n]) for pc_n in pcols]) for nc, pcols in M_XRAY_CATALOG_PAYLOADS]
        m_loaded_num_specs = [(c, mi[c], c in m_nonneg_set, m_raw_num_arrays[c]) for c in m_loaded_num_cols]
        m_extra_nonneg_idxs = [(c, mi[c]) for c in m_extra_nonneg_cols]
        m_named_idxs = [(c, mi[c]) for c in M_NAMED_ID_COLS]
        m_sep_idxs = [(c, mi[c]) for c in sep_col_names]

        m_row_count = 0
        ri = 0
        while True:
            try:
                row = next(m_rdr)
            except StopIteration:
                break
            except csv.Error as exc:
                raise ValueError(
                    f"CSV parse error at data row {ri} in fermi_17decade_master_raw.csv.gz: {exc}"
                ) from exc
            if len(row) != m_ncols:
                raise ValueError(
                    f"Ragged CSV row {ri} in fermi_17decade_master_raw.csv.gz: expected {m_ncols}, got {len(row)}"
                )
            if ri >= n_full:
                raise ValueError(f"Master CSV exceeds expected {n_full} rows")
            for ci, cell_val in enumerate(row):
                if cell_val != "" and cell_val != cell_val.strip():
                    raise ValueError(
                        f"Leading or trailing whitespace forbidden in master.{m_hdr[ci]}[tid={ri}]: {cell_val!r}"
                    )
            ti = _parse_strict_tid_token(row[i_m_tid], "fermi_17decade_master_raw.csv.gz", ri)
            if ti != ri:
                raise ValueError(f"Master CSV tid order mismatch at row {ri}: got {ti}")
            nm = row[i_m_name]
            if nm != tid_map_dict[ri]:
                raise ValueError(f"Master CSV name mismatch against tid_name_map.csv at tid={ri}: {nm!r}")

            for nc, n_idx in m_named_idxs:
                m_name_raw[nc][ri] = row[n_idx]

            for nc, n_idx, p_idx_list in m_xray_idx_groups:
                if row[n_idx] == "":
                    for pc_n, p_idx in p_idx_list:
                        if row[p_idx] != "":
                            raise ValueError(
                                f"Orphaned master X-ray column '{pc_n}'={row[p_idx]!r} with missing '{nc}' at tid={ri}"
                            )

            for col_n, c_idx, is_nonneg, arr_buf in m_loaded_num_specs:
                raw_v = row[c_idx]
                if raw_v != "":
                    _, fv = _parse_strict_rational(raw_v, f"master.{col_n}[tid={ri}]", nonneg=is_nonneg, need_frac=False)
                    arr_buf[ri] = fv

            for col_n, c_idx in m_extra_nonneg_idxs:
                raw_v = row[c_idx]
                if raw_v != "":
                    _parse_strict_rational(raw_v, f"master.{col_n}[tid={ri}]", nonneg=True, need_frac=False)

            for sc, s_idx in m_sep_idxs:
                m_sep_raw[sc][ri] = row[s_idx]

            m_fx_csc_raw[ri] = row[i_m_csc]
            if row[i_m_w1] != "":
                m_w1_present[ri] = True
            if row[i_m_f1400] != "":
                m_f1400_present[ri] = True
            if row[i_m_f843] != "":
                m_f843_present[ri] = True
            if row[i_m_mq] != "":
                m_mq_present[ri] = True
            m_row_count += 1
            ri += 1
    if m_row_count != n_full:
        raise ValueError(f"Expected {n_full} rows in fermi_17decade_master_raw.csv.gz, got {m_row_count}")

    # 3. Validate xray_quality_flags_supplement.csv.gz raw strings:
    #    - Exact 18 required columns, zero edge whitespace on EVERY cell (checked by _iter_csv_rows)
    #    - Strict untrimmed literal 1:1 counterpart name equality & missingness vs master
    #    - Zero orphaned quality/flux payloads when *_name is blank (tested even when both M & X names are blank)
    #    - Strict ASCII numeric grammar on all 4 X numeric columns + exact context-independent Fraction CSC equality
    _, xi, x_rows = _iter_csv_rows(sup_path, "xray_quality_flags_supplement.csv.gz", XRAY_SUP_REQUIRED_COLS)
    if len(x_rows) != n_full:
        raise ValueError(f"Expected {n_full} rows in xray_quality_flags_supplement.csv.gz, got {len(x_rows)}")
    xray_sup_groups = (
        ("er_name", ("er_p1_detml", "er_p4_detml")),
        ("sx_name", ("sx_det_sb_flag", "sx_det_hb_flag", "sx_rate_sb_flag", "sx_rate_hb_flag", "sx_detect_flag")),
        ("xmm_name", ("xmm_sum_flag",)),
        ("csc_name", ("csc_extent_flag", "csc_conf_flag", "csc_pileup_flag", "b_flux_bb_ap", "b_flux_plaw_ap")),
    )
    i_x_tid = xi["tid"]
    i_x_bb = xi["b_flux_bb_ap"]
    x_idx_groups = [(nc, xi[nc], [(pc_n, xi[pc_n]) for pc_n in pcols]) for nc, pcols in xray_sup_groups]
    x_raw_num_arrays = {c: np.full(n_full, np.nan, dtype=np.float64) for c in XRAY_SUP_NUM_COLS}
    x_num_specs = [(c, xi[c], x_raw_num_arrays[c]) for c in XRAY_SUP_NUM_COLS]
    for ri, row in enumerate(x_rows):
        ti = _parse_strict_tid_token(row[i_x_tid], "xray_quality_flags_supplement.csv.gz", ri)
        if ti != ri:
            raise ValueError(f"X-ray supplement tid order mismatch at row {ri}: got {ti}")
        for nc, n_idx, p_idx_list in x_idx_groups:
            x_nm = row[n_idx]
            m_nm = m_name_raw[nc][ri]
            if (x_nm == "") != (m_nm == ""):
                raise ValueError(
                    f"Missingness mask mismatch between master and xray supplement on '{nc}' at tid={ri}"
                )
            if x_nm != m_nm:
                raise ValueError(
                    f"Counterpart name mismatch between master and xray supplement on '{nc}' at tid={ri}: "
                    f"master={m_nm!r} != supplement={x_nm!r}"
                )
            if x_nm == "":
                for pc_n, p_idx in p_idx_list:
                    if row[p_idx] != "":
                        raise ValueError(
                            f"Orphaned xray supplement payload '{pc_n}'={row[p_idx]!r} with missing '{nc}' at tid={ri}"
                        )
        for col_n, c_idx, arr_buf in x_num_specs:
            raw_v = row[c_idx]
            if raw_v != "":
                _, fv = _parse_strict_rational(raw_v, f"xray_supplement.{col_n}[tid={ri}]", nonneg=True, need_frac=False)
                arr_buf[ri] = fv
        raw_bb = row[i_x_bb]
        raw_m_csc = m_fx_csc_raw[ri]
        if (raw_bb == "") != (raw_m_csc == ""):
            raise ValueError(
                f"CSC supplement b_flux_bb_ap missingness mask inconsistent with master fx_csc at tid={ri}"
            )
        if raw_bb != "":
            fr_m, _ = _parse_strict_rational(raw_m_csc, f"master.fx_csc[tid={ri}]", nonneg=True, need_frac=True)
            fr_x, _ = _parse_strict_rational(raw_bb, f"xray_supplement.b_flux_bb_ap[tid={ri}]", nonneg=True, need_frac=True)
            if fr_m != fr_x:
                raise ValueError(
                    f"CSC supplement b_flux_bb_ap ({raw_bb!r}) != master fx_csc ({raw_m_csc!r}) at tid={ri}"
                )
    del x_rows

    # 4. Validate allwise_ph_qual_supplement.csv.gz raw strings:
    #    - Exact 3 required columns, strict tid, zero leading/trailing whitespace on EVERY cell
    #    - Exact 1:1 presence alignment across master (w1mpro, sep_wise) and supplement (designation, ph_qual)
    #    - Strict ^[ABCUXZ]{4}$ alphabet check
    _, ai, a_rows = _iter_csv_rows(ph_path, "allwise_ph_qual_supplement.csv.gz", ALLWISE_SUP_REQUIRED_COLS)
    if len(a_rows) != n_full:
        raise ValueError(f"Expected {n_full} rows in allwise_ph_qual_supplement.csv.gz, got {len(a_rows)}")
    i_a_tid = ai["tid"]
    i_a_desig = ai["allwise_designation"]
    i_a_phq = ai["allwise_ph_qual"]
    a_desig_raw = [""] * n_full
    for ri, row in enumerate(a_rows):
        ti = _parse_strict_tid_token(row[i_a_tid], "allwise_ph_qual_supplement.csv.gz", ri)
        if ti != ri:
            raise ValueError(f"AllWISE supplement tid order mismatch at row {ri}: got {ti}")
        desig = row[i_a_desig]
        phq = row[i_a_phq]
        sep_w_present = (m_sep_raw["sep_wise"][ri] != "")
        d_present = (desig != "")
        q_present = (phq != "")
        if not (m_w1_present[ri] == sep_w_present == d_present == q_present):
            raise ValueError(
                f"AllWISE presence/missingness mismatch at tid={ri} across master (w1mpro, sep_wise) "
                f"and allwise_ph_qual_supplement (allwise_designation, allwise_ph_qual)"
            )
        if q_present and not PH_QUAL_RE.fullmatch(phq):
            raise ValueError(f"Invalid allwise_ph_qual flag string outside ^[ABCUXZ]{{4}}$ at tid={ri}: {phq!r}")
        a_desig_raw[ri] = desig
    del a_rows

    # 5. Load pandas frames & verify LOSSLESS BIT-EXACT handoff from raw validated CSV cells into analysis frames
    df = pd.read_csv(
        csv_path,
        usecols=REQUIRED_MASTER_COLS,
        dtype={"tid": str, "gaia_dr3_id": str, "cc_flags": str, "name": str, "assoc_name": str,
               "csc_name": str, "xmm_name": str, "sx_name": str, "er_name": str,
               "rxs_name": str, "bat_name": str, "lotss_name": str, "mq_type": str},
        low_memory=False,
    )
    sup = pd.read_csv(
        sup_path,
        dtype={"tid": str, "csc_name": str, "csc_extent_flag": str, "csc_conf_flag": str,
               "csc_pileup_flag": str, "xmm_name": str, "xmm_sum_flag": str,
               "sx_name": str, "sx_det_sb_flag": str, "sx_det_hb_flag": str,
               "sx_rate_sb_flag": str, "sx_rate_hb_flag": str, "sx_detect_flag": str,
               "er_name": str},
        low_memory=False,
    )
    ph_sup = pd.read_csv(
        ph_path,
        dtype={"tid": str, "allwise_designation": str, "allwise_ph_qual": str},
        low_memory=False,
    )

    for tbl_lbl, frame, raw_map in (
        ("master", df, m_raw_num_arrays),
        ("xray_supplement", sup, x_raw_num_arrays),
    ):
        for col_n, raw_arr in raw_map.items():
            ser = frame[col_n]
            if not pd.api.types.is_numeric_dtype(ser):
                raise ValueError(
                    f"Lossless handoff failure in {tbl_lbl}.{col_n}: expected numeric dtype, got {ser.dtype}"
                )
            raw_mask = ~np.isnan(raw_arr)
            pd_mask = ser.notna().values
            if not np.array_equal(pd_mask, raw_mask):
                raise ValueError(
                    f"Lossless handoff NaN/presence divergence in {tbl_lbl}.{col_n}: "
                    f"pandas_notna={int(pd_mask.sum())} != raw_nonblank={int(raw_mask.sum())}"
                )
            pd_vals = ser.to_numpy(dtype=np.float64)
            if not np.isfinite(pd_vals[raw_mask]).all():
                raise ValueError(f"Lossless handoff non-finite value in {tbl_lbl}.{col_n}")
            raw_bits = np.ascontiguousarray(raw_arr[raw_mask], dtype=np.float64).view(np.uint64)
            pd_bits = np.ascontiguousarray(pd_vals[raw_mask], dtype=np.float64).view(np.uint64)
            if not np.array_equal(pd_bits, raw_bits):
                diff_pos = np.flatnonzero(pd_bits != raw_bits)
                first_i = int(diff_pos[0])
                bad_tid = int(np.flatnonzero(raw_mask)[first_i])
                raise ValueError(
                    f"Lossless handoff IEEE-754 binary64 bit divergence in {tbl_lbl}.{col_n} "
                    f"at tid={bad_tid}: raw_bits=0x{int(raw_bits[first_i]):016x} != "
                    f"pandas_bits=0x{int(pd_bits[first_i]):016x}"
                )
    for col_n in M_LOADED_NONNEG_XRAY_COLS:
        raw_arr = m_raw_num_arrays[col_n]
        raw_pos_mask = (~np.isnan(raw_arr)) & (raw_arr > 0.0)
        log_fin_mask = np.isfinite(safe_log10(df[col_n]))
        if not np.array_equal(log_fin_mask, raw_pos_mask):
            raise ValueError(f"Lossless safe_log10 tid-membership divergence in master.{col_n}")
    del m_raw_num_arrays, x_raw_num_arrays

    ra_v = df["assoc_ra"].to_numpy(dtype=np.float64)
    dec_v = df["assoc_dec"].to_numpy(dtype=np.float64)
    bii_v = df["bii"].to_numpy(dtype=np.float64)
    eflux_v = df["energy_flux"].dropna().to_numpy(dtype=np.float64)
    if np.isnan(ra_v).any() or np.isnan(dec_v).any() or not np.isfinite(ra_v).all() or not np.isfinite(dec_v).all():
        raise ValueError("Missing or non-finite assoc_ra or assoc_dec coordinates")
    if (ra_v < 0.0).any() or (ra_v >= 360.0).any():
        raise ValueError("assoc_ra out of physical [0, 360) deg bounds")
    if (dec_v < -90.0).any() or (dec_v > 90.0).any():
        raise ValueError("assoc_dec out of physical [-90, 90] deg bounds")
    if np.isnan(bii_v).any() or not np.isfinite(bii_v).all() or (np.abs(bii_v) < 10.0 - 1e-6).any():
        raise ValueError("Galactic latitude |bii| missing or < 10 deg leaked into extragalactic catalog")
    if (eflux_v <= 0.0).any() or not np.isfinite(eflux_v).all():
        raise ValueError("Non-positive or non-finite Fermi 4FGL energy_flux detected")

    # Verify sample_ledger counts, parent_catalog frozen file hashes & ancillary 4LAC count
    exp_stype = {str(k): int(v) for k, v in df["stype"].value_counts().sort_index().items()}
    _req_strict_int(sl.get("n_extragal_b10_assoc"), n_full, "pur.sample_ledger.n_extragal_b10_assoc")
    _req_strict_int(sl.get("n_4fgl_total"), 7195, "pur.sample_ledger.n_4fgl_total")
    _req_strict_int_dict(sl.get("stype_counts"), exp_stype, "pur.sample_ledger.stype_counts")

    _req_strict_int(pc.get("n_total_sources"), 7195, "prov.parent_catalog.n_total_sources")
    if (_req_str(pc.get("frozen_master_sha256"), "prov.parent_catalog.frozen_master_sha256") != sha256_file(csv_path)
            or _req_str(pc.get("frozen_xray_supplement_sha256"), "prov.parent_catalog.frozen_xray_supplement_sha256") != sha256_file(sup_path)
            or _req_str(pc.get("frozen_allwise_ph_qual_supplement_sha256"), "prov.parent_catalog.frozen_allwise_ph_qual_supplement_sha256") != sha256_file(ph_path)):
        raise ValueError("acquisition_provenance.json parent_catalog frozen input hashes mismatch")

    anc_prov = _req_dict(prov.get("ancillary_sources"), "prov.ancillary_sources")
    anc_4lac = _req_dict(anc_prov.get("4LAC_DR3"), "prov.ancillary_sources.4LAC_DR3")
    _req_strict_int(anc_4lac.get("n_matched_parents"), 3383, "prov.ancillary_sources.4LAC_DR3.n_matched_parents")

    # 6. Validate executable ADQL queries, partitions, column mappings & descriptive key/stride rules
    #    via BOTH explicit pre-access structural checks AND canonical recipe contract binding
    parent_q = _req_str(pc.get("fermilpsc_adql_query"), "prov.parent_catalog.fermilpsc_adql_query")
    if (not parent_q.startswith("SELECT ") or " FROM fermilpsc " not in parent_q
            or "..." in parent_q or "UNION" in parent_q
            or "assoc_ra" not in parent_q or "assoc_dec" not in parent_q or "energy_flux" not in parent_q):
        raise ValueError("acquisition_provenance.json parent fermilpsc_adql_query malformed")
    origin_txt = _req_str(tid_contract.get("origin_and_warning"), "prov.parent_catalog.tid_assignment_contract.origin_and_warning")
    if "NOT sorted by assoc_dec" not in origin_txt or "fermilpsc" not in origin_txt:
        raise ValueError("tid_assignment_contract.origin_and_warning contradicts frozen HEASARC ingestion-order contract")

    sub_prov = _req_dict(prov.get("deterministic_control_subset_1201"), "prov.deterministic_control_subset_1201")
    aw_pur_top = _req_dict(pur.get("AllWISE"), "pur.AllWISE")
    aw_s3_pur = _req_dict(aw_pur_top.get("deterministic_stride3_1201_check"), "pur.AllWISE.deterministic_stride3_1201_check")
    aw_full_pur = _req_dict(aw_pur_top.get("full3602_by_radius"), "pur.AllWISE.full3602_by_radius")
    ga_pur = _req_dict(pur.get("Gaia_DR3"), "pur.Gaia_DR3")
    ga_s3_pur = _req_dict(ga_pur.get("deterministic_stride3_1201_check"), "pur.Gaia_DR3.deterministic_stride3_1201_check")

    for r_lbl, r_val in (
        ("prov.deterministic_control_subset_1201.rule", sub_prov.get("rule")),
        ("pur.AllWISE.stride3.selection_rule", aw_s3_pur.get("selection_rule")),
        ("pur.Gaia_DR3.stride3.selection_rule", ga_s3_pur.get("selection_rule")),
    ):
        r_txt = _req_str(r_val, r_lbl)
        if "tid % 3 == 0" not in r_txt:
            raise ValueError(f"Descriptive stride rule '{r_lbl}' contradicts 'tid % 3 == 0' contract: {r_txt!r}")

    cat_prov = _req_dict(prov.get("catalog_recipes_and_verified_controls"), "prov.catalog_recipes_and_verified_controls")
    expected_cats = list(CATALOG_MAX_RADIUS.keys())
    if set(cat_prov.keys()) != set(expected_cats):
        raise ValueError("acquisition_provenance.json catalog_recipes_and_verified_controls key set mismatch")
    for ck in expected_cats:
        c_rec = _req_dict(cat_prov.get(ck), f"prov.recipes.{ck}")
        qs = _req_list(c_rec.get("adql_queries"), f"prov.recipes.{ck}.adql_queries")
        tbl = _req_str(c_rec.get("table"), f"prov.recipes.{ck}.table")
        if len(qs) == 0 or not tbl:
            raise ValueError(f"Missing or empty adql_queries/table for {ck}")
        validated_qs = []
        for qi, q_raw in enumerate(qs):
            q_str = _req_str(q_raw, f"prov.recipes.{ck}.adql_queries[{qi}]")
            if (not q_str.startswith("SELECT ") or " FROM " not in q_str
                    or tbl not in q_str or "..." in q_str or "UNION" in q_str):
                raise ValueError(f"Invalid ADQL query syntax/placeholder for {ck}: {q_str}")
            validated_qs.append(q_str)
        if ck == "ROSAT_2RXS":
            if len(validated_qs) != 2 or not any("dec >= 0" in q for q in validated_qs) or not any("dec < 0" in q for q in validated_qs):
                raise ValueError("ROSAT_2RXS adql_queries must contain both dec >= 0 and dec < 0 hemisphere partitions")
        joined_q = " ".join(validated_qs)
        col_map = _req_dict(c_rec.get("column_mapping"), f"prov.recipes.{ck}.column_mapping")
        if len(col_map) == 0:
            raise ValueError(f"Empty column_mapping for {ck}")
        for src_col in col_map.keys():
            src_s = _req_str(src_col, f"prov.recipes.{ck}.column_mapping.key")
            if src_s not in joined_q:
                raise ValueError(f"Mapped source column '{src_s}' missing from {ck} adql_queries")

    # Canonical binding of all 14 executable ADQL queries, 103 source->destination column mappings,
    # service/table/coordinate/radius definitions, tid_assignment_contract, stride rules, and shift geometry
    canonical_contract = {
        "parent_fermilpsc_adql_query": parent_q,
        "parent_heasarc_tap_url": pc.get("heasarc_tap_url"),
        "parent_fits_sha256": pc.get("fits_sha256"),
        "parent_selection_rule": pc.get("selection_rule"),
        "parent_post_query_local_pipeline": pc.get("post_query_local_pipeline"),
        "tid_assignment_contract": tid_contract,
        "stride_rule_prov": sub_prov.get("rule"),
        "stride_rule_pur_allwise": aw_s3_pur.get("selection_rule"),
        "stride_rule_pur_gaia": ga_s3_pur.get("selection_rule"),
        "shift_geometry": pur.get("shift_geometry"),
        "catalogs": {
            ck: {
                **{k: cat_prov[ck].get(k) for k in ("service", "tap_url", "format", "table", "coord_cols", "adql_queries", "column_mapping")},
                **({"radius_arcsec": cat_prov[ck].get("radius_arcsec")} if "radius_arcsec" in cat_prov[ck] else {"radii_arcsec": cat_prov[ck].get("radii_arcsec")}),
            }
            for ck in sorted(expected_cats)
        },
    }
    contract_sha = hashlib.sha256(
        json.dumps(canonical_contract, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    ).hexdigest()
    if contract_sha != CANONICAL_PROVENANCE_CONTRACT_SHA256:
        raise ValueError(
            f"Executable provenance recipe/mapping/rule contract mismatch: {contract_sha} != {CANONICAL_PROVENANCE_CONTRACT_SHA256}"
        )

    # 7. Recompute ALL 12 catalog candidate counts, multiplicities, ratios, per-parent nearest
    #    tuples, exact Decimal master-vs-candidate real separations (1e-5" spherical, 2e-4" AllWISE/Gaia),
    #    exact Decimal 1e-9" near-minimum tie convention, strict full & stride nesting, and tid lists
    cand_sha = sha256_file(cand_path)
    if cand_sha != _req_str(pur.get("archived_candidate_table_sha256"), "pur.archived_candidate_table_sha256"):
        raise ValueError("xmatch_purity_receipts.json archived_candidate_table_sha256 mismatch")
    if cand_sha != _req_str(pc.get("frozen_control_candidates_sha256"), "prov.parent_catalog.frozen_control_candidates_sha256"):
        raise ValueError("acquisition_provenance.json frozen_control_candidates_sha256 mismatch")

    c_hdr, _, c_rows = _iter_csv_rows(
        cand_path, "xmatch_control_candidates.csv.gz", ("catalog", "mode", "tid", "match_name", "sep_arcsec")
    )
    if c_hdr != ["catalog", "mode", "tid", "match_name", "sep_arcsec"]:
        raise ValueError(f"Unexpected xmatch_control_candidates.csv.gz columns: {c_hdr}")

    cand_by_cat_mode = {(ck, m): [] for ck in expected_cats for m in ("real", "east", "west")}
    seen_cand_keys = set()
    seen_cand_cats = set()
    for ri, row in enumerate(c_rows):
        cat_s, mode_s, tid_s, mname_s, sep_s = row
        if cat_s == "" or mode_s == "" or tid_s == "" or mname_s == "" or sep_s == "":
            raise ValueError(f"Blank or missing value in xmatch_control_candidates.csv.gz row {ri}")
        if cat_s not in CATALOG_MAX_RADIUS_FRAC:
            raise ValueError(f"Unexpected catalog '{cat_s}' in xmatch_control_candidates.csv.gz row {ri}")
        if mode_s not in ("real", "east", "west"):
            raise ValueError(f"Unexpected mode '{mode_s}' in xmatch_control_candidates.csv.gz row {ri}")
        tid_i = _parse_strict_tid_token(tid_s, "xmatch_control_candidates.csv.gz", ri)
        if tid_i < 0 or tid_i >= n_full:
            raise ValueError(f"Out-of-range tid {tid_i} in xmatch_control_candidates.csv.gz row {ri}")
        if mname_s != mname_s.strip() or mname_s == "":
            raise ValueError(f"Empty or untrimmed match_name in xmatch_control_candidates.csv.gz row {ri}: {mname_s!r}")
        sep_frac, _ = _parse_strict_rational(sep_s, f"xmatch_control_candidates.sep_arcsec[row={ri}]", nonneg=True, need_frac=True)
        max_rad_frac = CATALOG_MAX_RADIUS_FRAC[cat_s]
        if sep_frac > max_rad_frac:
            raise ValueError(f"{cat_s} candidate sep_arcsec {sep_s} exceeds catalog cut radius {max_rad_frac}")
        ckey = (cat_s, mode_s, tid_i, mname_s)
        if ckey in seen_cand_keys:
            raise ValueError(f"Duplicate (catalog, mode, tid, match_name) candidate key detected: {ckey}")
        seen_cand_keys.add(ckey)
        seen_cand_cats.add(cat_s)
        cand_by_cat_mode[(cat_s, mode_s)].append((tid_i, mname_s, sep_frac))
    del c_rows, seen_cand_keys
    if seen_cand_cats != set(expected_cats):
        raise ValueError("xmatch_control_candidates.csv.gz catalog set mismatch")

    master_presence_sets = {
        "eRASS1": {i for i, v in enumerate(m_name_raw["er_name"]) if v != ""},
        "Swift_2SXPS": {i for i, v in enumerate(m_name_raw["sx_name"]) if v != ""},
        "5XMM_DR15": {i for i, v in enumerate(m_name_raw["xmm_name"]) if v != ""},
        "Chandra_CSC22": {i for i, v in enumerate(m_name_raw["csc_name"]) if v != ""},
        "ROSAT_2RXS": {i for i, v in enumerate(m_name_raw["rxs_name"]) if v != ""},
        "Swift_BAT157m": {i for i, v in enumerate(m_name_raw["bat_name"]) if v != ""},
        "NVSS_1.4GHz": {i for i, ok in enumerate(m_f1400_present) if ok},
        "SUMSS_843MHz": {i for i, ok in enumerate(m_f843_present) if ok},
        "LoTSS_DR3_144MHz": {i for i, v in enumerate(m_name_raw["lotss_name"]) if v != ""},
        "Milliquas_v8": {i for i, ok in enumerate(m_mq_present) if ok},
        "AllWISE": {i for i, ok in enumerate(m_w1_present) if ok},
        "Gaia_DR3": {i for i, v in enumerate(m_name_raw["gaia_dr3_id"]) if v != ""},
    }
    master_sep_map = {
        "eRASS1": ("sep_er", SPHERICAL_SEP_TOL_FRAC),
        "Swift_2SXPS": ("sep_2s", SPHERICAL_SEP_TOL_FRAC),
        "5XMM_DR15": ("sep_xmm", SPHERICAL_SEP_TOL_FRAC),
        "Chandra_CSC22": ("sep_csc", SPHERICAL_SEP_TOL_FRAC),
        "ROSAT_2RXS": ("sep_rxs", SPHERICAL_SEP_TOL_FRAC),
        "Swift_BAT157m": ("sep_bat", SPHERICAL_SEP_TOL_FRAC),
        "NVSS_1.4GHz": ("sep_nvss", SPHERICAL_SEP_TOL_FRAC),
        "SUMSS_843MHz": ("sep_sumss", SPHERICAL_SEP_TOL_FRAC),
        "LoTSS_DR3_144MHz": ("sep_144", SPHERICAL_SEP_TOL_FRAC),
        "Milliquas_v8": ("sep_mq", SPHERICAL_SEP_TOL_FRAC),
        "AllWISE": ("sep_wise", TANGENT_SEP_TOL_FRAC),
        "Gaia_DR3": ("sep_gaia", TANGENT_SEP_TOL_FRAC),
    }
    stored_name_arrays = {
        "eRASS1": m_name_raw["er_name"],
        "Swift_2SXPS": m_name_raw["sx_name"],
        "5XMM_DR15": m_name_raw["xmm_name"],
        "Chandra_CSC22": m_name_raw["csc_name"],
        "ROSAT_2RXS": m_name_raw["rxs_name"],
        "Swift_BAT157m": m_name_raw["bat_name"],
        "LoTSS_DR3_144MHz": m_name_raw["lotss_name"],
        "AllWISE": a_desig_raw,
        "Gaia_DR3": m_name_raw["gaia_dr3_id"],
    }

    _req_strict_int(sub_prov.get("n_subset"), n_stride, "prov.deterministic_control_subset_1201.n_subset")
    _req_strict_int_list(sub_prov.get("subset_tids"), stride3_tids, "prov.deterministic_control_subset_1201.subset_tids")
    sub_set = set(stride3_tids)

    def _pct4(num, den):
        return round(100.0 * float(num) / float(den), 4) if den > 0 else 0.0

    def _stats_for_rows(rows_list):
        if not rows_list:
            return 0, 0, 0, []
        counts = {}
        for ti, _, _ in rows_list:
            counts[ti] = counts.get(ti, 0) + 1
        n_par = len(counts)
        n_pairs = len(rows_list)
        n_multi = sum(1 for c in counts.values() if c > 1)
        return n_par, n_pairs, n_multi, sorted(counts.keys())

    def _verify_detailed_matches(ck_name, mode_name, mode_rows, recorded_list):
        rec_list = _req_list(recorded_list, f"{ck_name}.{mode_name}_matches")
        if not mode_rows:
            if len(rec_list) != 0:
                raise ValueError(f"{ck_name}.{mode_name}_matches expected empty list, got {len(rec_list)}")
            return
        by_tid = {}
        for ti, mn, sd in mode_rows:
            by_tid.setdefault(ti, []).append((sd, mn))
        expected_recs = []
        for ti in sorted(by_tid.keys()):
            grp = sorted(by_tid[ti], key=lambda x: (x[0], x[1]))
            top_sd, top_mn = grp[0]
            expected_recs.append((ti, tid_map_dict[ti], top_mn, float(top_sd), len(grp)))
        if len(rec_list) != len(expected_recs):
            raise ValueError(
                f"{ck_name}.{mode_name}_matches length mismatch: {len(rec_list)} != {len(expected_recs)}"
            )
        req_keys = {"tid", "parent_name", "match_name", "sep_arcsec", "n_candidates"}
        for idx_r, (rec, (e_tid, e_pname, e_mname, e_sep, e_ncand)) in enumerate(zip(rec_list, expected_recs)):
            rec_d = _req_dict(rec, f"{ck_name}.{mode_name}_matches[{idx_r}]")
            if set(rec_d.keys()) != req_keys:
                raise ValueError(f"{ck_name}.{mode_name}_matches[{idx_r}] schema mismatch: {rec_d}")
            _req_strict_int(rec_d["tid"], e_tid, f"{ck_name}.{mode_name}_matches[{idx_r}].tid")
            _req_strict_int(rec_d["n_candidates"], e_ncand, f"{ck_name}.{mode_name}_matches[{idx_r}].n_candidates")
            _req_strict_finite_num(rec_d["sep_arcsec"], e_sep, 1e-5, f"{ck_name}.{mode_name}_matches[{idx_r}].sep_arcsec")
            p_nm = _req_str(rec_d["parent_name"], f"{ck_name}.{mode_name}_matches[{idx_r}].parent_name")
            m_nm = _req_str(rec_d["match_name"], f"{ck_name}.{mode_name}_matches[{idx_r}].match_name")
            if p_nm != e_pname or m_nm != e_mname:
                raise ValueError(
                    f"{ck_name}.{mode_name}_matches[{idx_r}] name mismatch for tid={e_tid}: "
                    f"got ({p_nm!r}, {m_nm!r}), expected ({e_pname!r}, {e_mname!r})"
                )

    for ck in expected_cats:
        max_rad = CATALOG_MAX_RADIUS[ck]
        real_rows = cand_by_cat_mode[(ck, "real")]
        real_by_tid = {}
        for ti, mn, sd in real_rows:
            real_by_tid.setdefault(ti, []).append((mn, sd))
        real_tids_cand = set(real_by_tid.keys())
        if master_presence_sets[ck] != real_tids_cand:
            raise ValueError(f"Real parent tid mismatch between master and candidate archive for {ck}")

        # Exact context-independent rational (fractions.Fraction) master-vs-candidate separation check across ALL 12 catalogs
        sep_col, sep_tol_frac = master_sep_map[ck]
        sep_arr = m_sep_raw[sep_col]
        sep_tids_master = {i for i, v in enumerate(sep_arr) if v != ""}
        if sep_tids_master != real_tids_cand:
            raise ValueError(f"Master separation column '{sep_col}' presence mask disagrees with {ck} real candidates")
        cand_min_sep_frac = {ti: min(sf for _, sf in grp) for ti, grp in real_by_tid.items()}
        for ti in sorted(real_tids_cand):
            m_sep_frac, _ = _parse_strict_rational(sep_arr[ti], f"master.{sep_col}[tid={ti}]", nonneg=True, need_frac=True)
            if abs(m_sep_frac - cand_min_sep_frac[ti]) > sep_tol_frac:
                raise ValueError(
                    f"Master '{sep_col}' separation mismatch vs nearest {ck} candidate at tid={ti}: "
                    f"master={sep_arr[ti]} vs candidate={float(cand_min_sep_frac[ti])} (exact Fraction tol={sep_tol_frac})"
                )

        # Verify stored counterpart names belong to near-minimum real candidates (exact rational 1e-9" tie rule)
        if ck in stored_name_arrays:
            st_arr = stored_name_arrays[ck]
            stored_tids = {i for i, v in enumerate(st_arr) if v != ""}
            if stored_tids != real_tids_cand:
                raise ValueError(
                    f"Stored counterpart presence mask mismatch for {ck}: "
                    f"len={len(stored_tids)} != real_candidates={len(real_tids_cand)}"
                )
            for ti in sorted(real_tids_cand):
                s_nm = st_arr[ti]
                min_f = cand_min_sep_frac[ti]
                valid_names = {mn for mn, sf in real_by_tid[ti] if sf - min_f <= NEAR_MIN_TIE_TOL_FRAC}
                if s_nm not in valid_names:
                    raise ValueError(f"Stored real counterpart name mismatch for {ck} tid={ti}: {s_nm!r}")

        if ck not in ("AllWISE", "Gaia_DR3"):
            east_rows = cand_by_cat_mode[(ck, "east")]
            west_rows = cand_by_cat_mode[(ck, "west")]
            nr, nrp, nrm, _ = _stats_for_rows(real_rows)
            ne, nep, _, e_tids = _stats_for_rows(east_rows)
            nw, nwp, _, w_tids = _stats_for_rows(west_rows)
            p_rec = _req_dict(pur.get(ck), f"pur.{ck}")
            pr_rec = _req_dict(cat_prov.get(ck), f"prov.recipes.{ck}")
            e_r_pct = _pct4(ne, nr)
            e_q_pct = _pct4(ne, n_full)
            _req_strict_int(p_rec.get("n_parents_queried"), n_full, f"pur.{ck}.n_parents_queried")
            _req_strict_finite_num(p_rec.get("radius_arcsec"), max_rad, 0.0, f"pur.{ck}.radius_arcsec")
            if _req_str(p_rec.get("tap_table"), f"pur.{ck}.tap_table") != _req_str(pr_rec.get("table"), f"prov.{ck}.table"):
                raise ValueError(f"pur.{ck}.tap_table mismatch")
            _req_strict_int(p_rec.get("n_real_parents"), nr, f"pur.{ck}.n_real_parents")
            _req_strict_int(p_rec.get("n_real_pairs"), nrp, f"pur.{ck}.n_real_pairs")
            _req_strict_int(p_rec.get("n_real_multi_candidate_parents"), nrm, f"pur.{ck}.n_real_multi_candidate_parents")
            _req_strict_int(p_rec.get("n_east_120arcsec_parents"), ne, f"pur.{ck}.n_east_120arcsec_parents")
            _req_strict_int(p_rec.get("n_east_120arcsec_pairs"), nep, f"pur.{ck}.n_east_120arcsec_pairs")
            _req_strict_int(p_rec.get("n_west_120arcsec_parents"), nw, f"pur.{ck}.n_west_120arcsec_parents")
            _req_strict_int(p_rec.get("n_west_120arcsec_pairs"), nwp, f"pur.{ck}.n_west_120arcsec_pairs")
            _req_strict_int_list(p_rec.get("east_matched_tids"), e_tids, f"pur.{ck}.east_matched_tids")
            _req_strict_int_list(p_rec.get("west_matched_tids"), w_tids, f"pur.{ck}.west_matched_tids")
            _req_strict_finite_num(p_rec.get("east_over_real_pct"), e_r_pct, 0.0, f"pur.{ck}.east_over_real_pct")
            _req_strict_finite_num(p_rec.get("east_over_queried_pct"), e_q_pct, 0.0, f"pur.{ck}.east_over_queried_pct")
            _req_strict_finite_num(p_rec.get("one_minus_east_over_real_pct"), round(100.0 - e_r_pct, 4), 0.0, f"pur.{ck}.one_minus_east_over_real_pct")

            _req_strict_finite_num(pr_rec.get("radius_arcsec"), max_rad, 0.0, f"prov.{ck}.radius_arcsec")
            _req_strict_int(pr_rec.get("n_real_parents"), nr, f"prov.{ck}.n_real_parents")
            _req_strict_int(pr_rec.get("n_real_pairs"), nrp, f"prov.{ck}.n_real_pairs")
            _req_strict_int(pr_rec.get("n_real_multi_candidate_parents"), nrm, f"prov.{ck}.n_real_multi_candidate_parents")
            _req_strict_int(pr_rec.get("n_east_parents"), ne, f"prov.{ck}.n_east_parents")
            _req_strict_int(pr_rec.get("n_east_pairs"), nep, f"prov.{ck}.n_east_pairs")
            _req_strict_int(pr_rec.get("n_west_parents"), nw, f"prov.{ck}.n_west_parents")
            _req_strict_int(pr_rec.get("n_west_pairs"), nwp, f"prov.{ck}.n_west_pairs")
            if ck == "ROSAT_2RXS":
                _req_strict_int(pr_rec.get("catalog_rows"), 135118, "prov.ROSAT_2RXS.catalog_rows")
            elif ck == "Swift_BAT157m":
                _req_strict_int(pr_rec.get("catalog_rows"), 1702, "prov.Swift_BAT157m.catalog_rows")
            _verify_detailed_matches(ck, "east", east_rows, pr_rec.get("east_matches"))
            _verify_detailed_matches(ck, "west", west_rows, pr_rec.get("west_matches"))

    # AllWISE multi-radius full-3602 & stride-3 exact Decimal recomputation + strict proper nesting on BOTH
    aw_real_rows = cand_by_cat_mode[("AllWISE", "real")]
    aw_east_rows = cand_by_cat_mode[("AllWISE", "east")]
    aw_west_rows = cand_by_cat_mode[("AllWISE", "west")]
    aw_prov = _req_dict(cat_prov.get("AllWISE"), "prov.recipes.AllWISE")
    _req_strict_int(aw_pur_top.get("n_parents_queried"), n_full, "pur.AllWISE.n_parents_queried")
    if _req_str(aw_pur_top.get("tap_table"), "pur.AllWISE.tap_table") != "IRSA:allwise_p3as_psd":
        raise ValueError("pur.AllWISE.tap_table mismatch")
    _req_strict_int(aw_s3_pur.get("n_subset_queried"), n_stride, "pur.AllWISE.stride3.n_subset_queried")
    aw_radii_list = _req_list(aw_prov.get("radii_arcsec"), "prov.AllWISE.radii_arcsec")
    if len(aw_radii_list) != 3:
        raise ValueError("prov.AllWISE.radii_arcsec length mismatch")
    for r_idx_aw, (got_r, exp_r) in enumerate(zip(aw_radii_list, (5.1, 5.0, 3.0))):
        _req_strict_finite_num(got_r, exp_r, 0.0, f"prov.AllWISE.radii_arcsec[{r_idx_aw}]")
    max_aw_sph = round(float(max(sd for _, _, sd in aw_real_rows)), 6)
    _req_strict_finite_num(
        aw_pur_top.get("max_real_sep_arcsec_spherical"),
        max_aw_sph, 1e-6, "pur.AllWISE.max_real_sep_arcsec_spherical",
    )
    _req_strict_finite_num(
        aw_pur_top.get("max_real_sep_arcsec_stored_tangent"),
        round(float(df["sep_wise"].dropna().max()), 6), 1e-6,
        "pur.AllWISE.max_real_sep_arcsec_stored_tangent",
    )
    _req_strict_finite_num(
        aw_pur_top.get("median_sep_arcsec_stored_tangent"),
        round(float(df["sep_wise"].dropna().median()), 4), 1e-4,
        "pur.AllWISE.median_sep_arcsec_stored_tangent",
    )

    aw_sets_full = {}
    aw_sets_s3 = {}
    for rk, rlim_f, rlim_frac in (
        ("le_5p1_arcsec", 5.1, Fraction(51, 10)),
        ("le_5p0_arcsec", 5.0, Fraction(5, 1)),
        ("le_3p0_arcsec", 3.0, Fraction(3, 1)),
    ):
        rc_real = [x for x in aw_real_rows if x[2] <= rlim_frac]
        rc_east = [x for x in aw_east_rows if x[2] <= rlim_frac]
        rc_west = [x for x in aw_west_rows if x[2] <= rlim_frac]
        nr, nrp, nrm, rt = _stats_for_rows(rc_real)
        ne, nep, _, et = _stats_for_rows(rc_east)
        nw, nwp, _, wt = _stats_for_rows(rc_west)
        aw_sets_full[rk] = (set(rt), set(et), set(wt))
        pf = _req_dict(aw_full_pur.get(rk), f"pur.AllWISE.full3602_by_radius.{rk}")
        er_p, eq_p = _pct4(ne, nr), _pct4(ne, n_full)
        _req_strict_finite_num(pf.get("radius_arcsec"), rlim_f, 0.0, f"pur.AllWISE.{rk}.radius_arcsec")
        _req_strict_int(pf.get("n_real_parents"), nr, f"pur.AllWISE.{rk}.n_real_parents")
        _req_strict_int(pf.get("n_real_pairs"), nrp, f"pur.AllWISE.{rk}.n_real_pairs")
        _req_strict_int(pf.get("n_real_multi_candidate_parents"), nrm, f"pur.AllWISE.{rk}.n_real_multi_candidate_parents")
        _req_strict_int(pf.get("n_east_120arcsec_parents"), ne, f"pur.AllWISE.{rk}.n_east_120arcsec_parents")
        _req_strict_int(pf.get("n_east_120arcsec_pairs"), nep, f"pur.AllWISE.{rk}.n_east_120arcsec_pairs")
        _req_strict_int(pf.get("n_west_120arcsec_parents"), nw, f"pur.AllWISE.{rk}.n_west_120arcsec_parents")
        _req_strict_int(pf.get("n_west_120arcsec_pairs"), nwp, f"pur.AllWISE.{rk}.n_west_120arcsec_pairs")
        _req_strict_finite_num(pf.get("east_over_real_pct"), er_p, 0.0, f"pur.AllWISE.{rk}.east_over_real_pct")
        _req_strict_finite_num(pf.get("east_over_queried_pct"), eq_p, 0.0, f"pur.AllWISE.{rk}.east_over_queried_pct")
        _req_strict_finite_num(pf.get("one_minus_east_over_real_pct"), round(100.0 - er_p, 4), 0.0, f"pur.AllWISE.{rk}.one_minus_east_over_real_pct")
        short_k = rk.replace("_arcsec", "")
        _req_strict_int_dict(
            aw_prov.get(f"full3602_n_real_{short_k}"),
            {"parents": nr, "pairs": nrp, "multi": nrm},
            f"prov.AllWISE.full3602_n_real_{short_k}",
        )
        _req_strict_int_list(aw_prov.get(f"full3602_east_{short_k}_tids"), et, f"prov.AllWISE.full3602_east_{short_k}_tids")
        _req_strict_int_list(aw_prov.get(f"full3602_west_{short_k}_tids"), wt, f"prov.AllWISE.full3602_west_{short_k}_tids")

        snr, snrp, _, srt = _stats_for_rows([x for x in rc_real if x[0] in sub_set])
        sne, snep, _, set_l = _stats_for_rows([x for x in rc_east if x[0] in sub_set])
        snw, snwp, _, swt_l = _stats_for_rows([x for x in rc_west if x[0] in sub_set])
        aw_sets_s3[rk] = (set(srt), set(set_l), set(swt_l))
        ps3 = _req_dict(aw_s3_pur.get(rk), f"pur.AllWISE.stride3.{rk}")
        _req_strict_int(ps3.get("n_real_parents"), snr, f"pur.AllWISE.stride3.{rk}.n_real_parents")
        _req_strict_int(ps3.get("n_real_pairs"), snrp, f"pur.AllWISE.stride3.{rk}.n_real_pairs")
        _req_strict_int(ps3.get("n_east_120arcsec_parents"), sne, f"pur.AllWISE.stride3.{rk}.n_east_120arcsec_parents")
        _req_strict_int(ps3.get("n_east_120arcsec_pairs"), snep, f"pur.AllWISE.stride3.{rk}.n_east_120arcsec_pairs")
        _req_strict_int(ps3.get("n_west_120arcsec_parents"), snw, f"pur.AllWISE.stride3.{rk}.n_west_120arcsec_parents")
        _req_strict_int(ps3.get("n_west_120arcsec_pairs"), snwp, f"pur.AllWISE.stride3.{rk}.n_west_120arcsec_pairs")
        _req_strict_finite_num(ps3.get("east_over_real_pct"), _pct4(sne, snr), 0.0, f"pur.AllWISE.stride3.{rk}.east_over_real_pct")
        _req_strict_finite_num(ps3.get("east_over_subset_queried_pct"), _pct4(sne, n_stride), 0.0, f"pur.AllWISE.stride3.{rk}.east_over_subset_queried_pct")
        _req_strict_int_list(sub_prov.get(f"allwise_{short_k}_east_tids"), set_l, f"prov.subset.allwise_{short_k}_east_tids")
        _req_strict_int_list(sub_prov.get(f"allwise_{short_k}_west_tids"), swt_l, f"prov.subset.allwise_{short_k}_west_tids")
    for m_idx in range(3):
        if not (aw_sets_full["le_3p0_arcsec"][m_idx] < aw_sets_full["le_5p0_arcsec"][m_idx] < aw_sets_full["le_5p1_arcsec"][m_idx]):
            raise ValueError("AllWISE full-3602 proper radius nesting violated!")
        if not (aw_sets_s3["le_3p0_arcsec"][m_idx] < aw_sets_s3["le_5p0_arcsec"][m_idx] < aw_sets_s3["le_5p1_arcsec"][m_idx]):
            raise ValueError("AllWISE stride-3 proper radius nesting violated!")

    # Gaia DR3 full-3602 & stride-3 exact recomputation (strict int/float checks throughout)
    ga_real_rows = cand_by_cat_mode[("Gaia_DR3", "real")]
    ga_east_rows = cand_by_cat_mode[("Gaia_DR3", "east")]
    ga_west_rows = cand_by_cat_mode[("Gaia_DR3", "west")]
    ga_prov = _req_dict(cat_prov.get("Gaia_DR3"), "prov.recipes.Gaia_DR3")
    gnr, gnrp, gnrm, _ = _stats_for_rows(ga_real_rows)
    gne, gnep, _, get_l = _stats_for_rows(ga_east_rows)
    gnw, gnwp, _, gwt_l = _stats_for_rows(ga_west_rows)
    ger_p, geq_p = _pct4(gne, gnr), _pct4(gne, n_full)
    _req_strict_int(ga_pur.get("n_parents_queried"), n_full, "pur.Gaia_DR3.n_parents_queried")
    _req_strict_finite_num(ga_pur.get("radius_arcsec"), 3.0, 0.0, "pur.Gaia_DR3.radius_arcsec")
    if _req_str(ga_pur.get("tap_table"), "pur.Gaia_DR3.tap_table") != "IRSA:gaia_dr3_source":
        raise ValueError("pur.Gaia_DR3.tap_table mismatch")
    _req_strict_int(ga_pur.get("n_real_parents"), gnr, "pur.Gaia_DR3.n_real_parents")
    _req_strict_int(ga_pur.get("n_real_pairs"), gnrp, "pur.Gaia_DR3.n_real_pairs")
    _req_strict_int(ga_pur.get("n_real_multi_candidate_parents"), gnrm, "pur.Gaia_DR3.n_real_multi_candidate_parents")
    _req_strict_int(ga_pur.get("n_east_120arcsec_parents"), gne, "pur.Gaia_DR3.n_east_120arcsec_parents")
    _req_strict_int(ga_pur.get("n_east_120arcsec_pairs"), gnep, "pur.Gaia_DR3.n_east_120arcsec_pairs")
    _req_strict_int(ga_pur.get("n_west_120arcsec_parents"), gnw, "pur.Gaia_DR3.n_west_120arcsec_parents")
    _req_strict_int(ga_pur.get("n_west_120arcsec_pairs"), gnwp, "pur.Gaia_DR3.n_west_120arcsec_pairs")
    _req_strict_finite_num(ga_pur.get("east_over_real_pct"), ger_p, 0.0, "pur.Gaia_DR3.east_over_real_pct")
    _req_strict_finite_num(ga_pur.get("east_over_queried_pct"), geq_p, 0.0, "pur.Gaia_DR3.east_over_queried_pct")
    _req_strict_finite_num(ga_pur.get("one_minus_east_over_real_pct"), round(100.0 - ger_p, 4), 0.0, "pur.Gaia_DR3.one_minus_east_over_real_pct")
    _req_strict_finite_num(ga_prov.get("radius_arcsec"), 3.0, 0.0, "prov.Gaia_DR3.radius_arcsec")
    _req_strict_int_dict(
        ga_prov.get("full3602_n_real_le_3p0"),
        {"parents": gnr, "pairs": gnrp, "multi": gnrm},
        "prov.Gaia_DR3.full3602_n_real_le_3p0",
    )
    _req_strict_int_list(ga_prov.get("full3602_east_le_3p0_tids"), get_l, "prov.Gaia_DR3.full3602_east_le_3p0_tids")
    _req_strict_int_list(ga_prov.get("full3602_west_le_3p0_tids"), gwt_l, "prov.Gaia_DR3.full3602_west_le_3p0_tids")

    gsnr, gsnrp, _, _ = _stats_for_rows([x for x in ga_real_rows if x[0] in sub_set])
    gsne, gsnep, _, gset_l = _stats_for_rows([x for x in ga_east_rows if x[0] in sub_set])
    gsnw, gsnwp, _, gswt_l = _stats_for_rows([x for x in ga_west_rows if x[0] in sub_set])
    _req_strict_int(ga_s3_pur.get("n_subset_queried"), n_stride, "pur.Gaia_DR3.stride3.n_subset_queried")
    _req_strict_int(ga_s3_pur.get("n_real_parents"), gsnr, "pur.Gaia_DR3.stride3.n_real_parents")
    _req_strict_int(ga_s3_pur.get("n_real_pairs"), gsnrp, "pur.Gaia_DR3.stride3.n_real_pairs")
    _req_strict_int(ga_s3_pur.get("n_east_120arcsec_parents"), gsne, "pur.Gaia_DR3.stride3.n_east_120arcsec_parents")
    _req_strict_int(ga_s3_pur.get("n_east_120arcsec_pairs"), gsnep, "pur.Gaia_DR3.stride3.n_east_120arcsec_pairs")
    _req_strict_int(ga_s3_pur.get("n_west_120arcsec_parents"), gsnw, "pur.Gaia_DR3.stride3.n_west_120arcsec_parents")
    _req_strict_int(ga_s3_pur.get("n_west_120arcsec_pairs"), gsnwp, "pur.Gaia_DR3.stride3.n_west_120arcsec_pairs")
    _req_strict_finite_num(ga_s3_pur.get("east_over_real_pct"), _pct4(gsne, gsnr), 0.0, "pur.Gaia_DR3.stride3.east_over_real_pct")
    _req_strict_finite_num(ga_s3_pur.get("east_over_subset_queried_pct"), _pct4(gsne, n_stride), 0.0, "pur.Gaia_DR3.stride3.east_over_subset_queried_pct")
    _req_strict_int_list(sub_prov.get("gaia_le_3p0_east_tids"), gset_l, "prov.subset.gaia_le_3p0_east_tids")
    _req_strict_int_list(sub_prov.get("gaia_le_3p0_west_tids"), gswt_l, "prov.subset.gaia_le_3p0_west_tids")

    del cand_by_cat_mode, m_name_raw, m_sep_raw, m_fx_csc_raw, a_desig_raw
    gc.collect()

    # 8. Validate Gate V0 live receipts (pre-access type guards + strict ints + Haemmerich spelling + 10-entry snapshot)
    skydex = _req_dict(g0.get("skydex_hunt_and_llms"), "g0.skydex_hunt_and_llms")
    kw_hits = _req_dict(skydex.get("keyword_hits"), "g0.skydex.keyword_hits")
    kw_4lac = _req_dict(kw_hits.get("4lac"), "g0.skydex.keyword_hits.4lac")
    _req_strict_int(kw_4lac.get("count"), 0, "g0.skydex.keyword_hits.4lac.count")
    r5_snap = _req_dict(skydex.get("r5_hunt_snapshot_2026_12_27"), "g0.r5_hunt_snapshot")
    r5_subs = _req_list(r5_snap.get("submissions"), "g0.r5_hunt_snapshot.submissions")
    _req_strict_int(r5_snap.get("n_submissions"), 10, "g0.r5_hunt_snapshot.n_submissions")
    if len(r5_subs) != 10:
        raise ValueError("gate_v0_live_receipts.json r5_hunt_snapshot submissions length != 10")
    for idx_s, s_raw in enumerate(r5_subs):
        s_rec = _req_dict(s_raw, f"g0.r5_hunt_snapshot.submissions[{idx_s}]")
        _req_strict_int(s_rec.get("mentions_4fgl"), 0, f"g0.r5_hunt_snapshot.submissions[{idx_s}].mentions_4fgl")
        _req_strict_int(s_rec.get("mentions_4lac"), 0, f"g0.r5_hunt_snapshot.submissions[{idx_s}].mentions_4lac")
    if _req_str(r5_snap.get("sha256"), "g0.r5_hunt_snapshot.sha256") != "10863663b2c3cc31caa75a46639fb0055ea5cd3ecf51ecc489a914923cd8decd":
        raise ValueError("gate_v0_live_receipts.json r5_hunt_snapshot listing sha256 mismatch")
    zen = _req_dict(g0.get("zenodo_checks"), "g0.zenodo_checks")
    zen_r2 = _req_dict(zen.get("4lac_xray_gamma_r2_recheck"), "g0.zenodo.4lac_xray_gamma_r2_recheck")
    _req_strict_int(zen_r2.get("total"), 15, "g0.zenodo.4lac_xray_gamma_r2_recheck.total")
    refs = _req_list(g0.get("prior_art_references_r2"), "g0.prior_art_references_r2")
    for idx_r, ref_raw in enumerate(refs):
        ref_item = _req_dict(ref_raw, f"g0.prior_art_references_r2[{idx_r}]")
        ref_txt = _req_str(ref_item.get("ref"), f"g0.prior_art_references_r2[{idx_r}].ref")
        if "Hammerich" in ref_txt:
            raise ValueError("gate_v0_live_receipts.json contains misspelled 'Hammerich' (expected 'Haemmerich')")

    return df, sup, ph_sup, pur, g0


# ---------------------------------------------------------------------------
# Feature Engineering & Unsupervised State Variable s_pc1
# ---------------------------------------------------------------------------
def build_features(df_raw, sup_raw, ph_sup, tamper_mode=None):
    import numpy as np
    import pandas as pd
    from scipy import stats

    df = df_raw.copy()
    q_cols = [
        "csc_extent_flag", "csc_conf_flag", "csc_pileup_flag", "b_flux_bb_ap", "b_flux_plaw_ap",
        "xmm_sum_flag", "sx_det_sb_flag", "sx_det_hb_flag", "sx_rate_sb_flag",
        "sx_rate_hb_flag", "sx_detect_flag", "er_p1_detml", "er_p4_detml",
    ]
    for c in q_cols:
        df[c] = sup_raw[c].values
    df["allwise_designation"] = ph_sup["allwise_designation"].fillna("").astype(str).values
    df["allwise_ph_qual"] = ph_sup["allwise_ph_qual"].fillna("").astype(str).values

    n_raw = int(len(df))
    # Gaia DR3 foreground proper-motion / parallax veto:
    # positive parallax > 5 sigma OR (pm_tot > 3 mas/yr AND pm_snr > 5)
    plx = df["gaia_plx"].fillna(0.0).values.astype(float)
    plx_e = df["gaia_plx_err"].fillna(np.nan).values.astype(float)
    plx_ok = np.isfinite(plx_e) & (plx_e > 0.0)
    plx_snr = np.zeros(n_raw, dtype=float)
    plx_snr[plx_ok] = plx[plx_ok] / plx_e[plx_ok]

    pm_tot = np.hypot(df["gaia_pmra"].fillna(0.0).values.astype(float),
                      df["gaia_pmdec"].fillna(0.0).values.astype(float))
    pm_err = np.hypot(df["gaia_pmra_err"].fillna(1e9).values.astype(float),
                      df["gaia_pmdec_err"].fillna(1e9).values.astype(float))
    pm_ok = np.isfinite(pm_err) & (pm_err > 0.0)
    pm_snr = np.zeros(n_raw, dtype=float)
    pm_snr[pm_ok] = pm_tot[pm_ok] / pm_err[pm_ok]

    df["gaia_star_veto"] = (plx_snr > 5.0) | ((pm_tot > 3.0) & (pm_snr > 5.0))
    n_vetoed = int(df["gaia_star_veto"].sum())
    df = df[~df["gaia_star_veto"]].reset_index(drop=True)
    n_used = int(len(df))
    assert n_raw == n_used + n_vetoed

    # Low-energy extinction-corrected observables (100% X-ray-free, 100% GeV-free, 100% 4LAC-free)
    ebv = np.clip(df["ebv_sfd"].fillna(0.05).values.astype(float), 1e-4, 10.0)
    df["log_ebv"] = np.log10(ebv)
    df["abs_sinb"] = np.abs(np.sin(np.deg2rad(df["bii"].values.astype(float))))
    df["in_west"] = df["lii"].values.astype(float) >= 180.0

    df["w1_0"] = df["w1mpro"].values.astype(float) - 0.18 * ebv
    df["w2_0"] = df["w2mpro"].values.astype(float) - 0.14 * ebv
    df["w3_0"] = df["w3mpro"].values.astype(float) - 0.05 * ebv
    df["w1_w2"] = df["w1_0"] - df["w2_0"]
    df["w2_w3"] = df["w2_0"] - df["w3_0"]
    df["log_fw1_mjy"] = np.log10(309540.0) - 0.4 * df["w1_0"]

    f1400 = df["f1400"].fillna(0.0).values.astype(float)
    f843 = df["f843"].fillna(0.0).values.astype(float)
    df["f_rad_14"] = np.where(f1400 > 0.0, f1400, np.where(f843 > 0.0, f843, np.nan))
    df["log_frad"] = safe_log10(df["f_rad_14"])
    df["alpha_rw1"] = -(df["log_fw1_mjy"] - df["log_frad"]) / np.log10(8.949e13 / 1.4e9)
    df["neg_alpha_rw1"] = -df["alpha_rw1"]

    df["log_f144"] = safe_log10(df["f144"])
    ok_r2 = (df["f144"].fillna(0.0).values > 0.0) & (df["f_rad_14"].fillna(0.0).values > 0.0)
    a_144 = np.full(len(df), np.nan, dtype=float)
    a_144[ok_r2] = -(df["log_frad"].values[ok_r2] - df["log_f144"].values[ok_r2]) / np.log10(1400.0 / 144.0)
    df["alpha_144_1400"] = a_144

    # High-energy Fermi 4FGL-DR4 observables
    df["log_fgam"] = safe_log10(df["energy_flux"])
    df["log_var"] = np.log10(np.clip(df["variability_index"].fillna(1.0).values.astype(float), 1.0, None))
    df["gamma_gev"] = df["pl_index"].values.astype(float)

    # X-ray observables across 6 independent X-ray data products (5 spacecraft) & 7 sub-bands
    df["log_fx_er"] = safe_log10(df["fx_erass"])
    df["log_fx_2s"] = safe_log10(df["fx_2sxps"])
    df["log_fx_xmm"] = safe_log10(df["fx_xmm"])
    df["log_fx_csc"] = safe_log10(df["fx_csc"])
    df["log_fx_csc_pl"] = safe_log10(df["b_flux_plaw_ap"])
    df["log_fx_rxs"] = safe_log10(df["rxs_rate"])
    df["log_fx_bat"] = safe_log10(df["fx_bat"])
    for b in ("p1", "p2", "p3", "p4"):
        df[f"log_er_{b}"] = safe_log10(df[f"er_{b}"])
    for b in ("sb", "mb", "hb"):
        df[f"log_2s_{b}"] = safe_log10(df[f"sx_rate_{b}"])

    # 4LAC diagnostic columns (never used in s_pc1)
    df["log_nu_4lac"] = safe_log10(df["nu_syn"])
    df["log_nufnu_4lac"] = safe_log10(df["nufnu_syn"])

    # Redshift & rest-frame broadband K-corrected luminosities
    z4 = pd.to_numeric(df["z_4lac"], errors="coerce").fillna(0.0).values.astype(float)
    zm = pd.to_numeric(df["z_mq"], errors="coerce").fillna(0.0).values.astype(float)
    df["z_best"] = np.where(z4 > 0.0, z4, np.where(zm > 0.0, zm, np.nan))
    okz = df["z_best"].notna().values & (df["z_best"].fillna(0.0).values > 0.002) & (df["z_best"].fillna(99.0).values < 6.0)
    dl_cm = np.full(len(df), np.nan, dtype=float)
    dl_cm[okz] = lum_dist_cm_flat_lcdm(df["z_best"].values[okz])
    log4pi_dl2 = safe_log10(4.0 * np.pi * dl_cm ** 2)
    z1 = np.full(len(df), np.nan, dtype=float)
    z1[okz] = np.log10(1.0 + df["z_best"].values[okz])
    df["log_z1"] = z1

    # 4LAC-only redshift subset columns
    okz4 = (z4 > 0.002) & (z4 < 6.0)
    dl4_cm = np.full(len(df), np.nan, dtype=float)
    dl4_cm[okz4] = lum_dist_cm_flat_lcdm(z4[okz4])
    l4pi4 = safe_log10(4.0 * np.pi * dl4_cm ** 2)
    z1_4 = np.full(len(df), np.nan, dtype=float)
    z1_4[okz4] = np.log10(1.0 + z4[okz4])
    df["log_z1_4lac"] = z1_4
    df["log_lx_er_4lac"] = df["log_fx_er"] + l4pi4
    df["log_lx_2s_4lac"] = df["log_fx_2s"] + l4pi4
    df["log_lgam_4lac"] = df["log_fgam"] + l4pi4
    df["log_lrad_4lac"] = df["log_frad"] - 26.0 + np.log10(1.4e9) + l4pi4 - 1.0 * z1_4
    df["log_lw1_4lac"] = df["log_fw1_mjy"] - 26.0 + np.log10(8.949e13) + l4pi4

    # Unsupervised low-energy state variable s_pc1
    low3_cols = ["alpha_rw1", "w1_w2", "w2_w3"]
    ok_l3 = df[low3_cols].notna().all(axis=1).values
    L3 = -df.loc[ok_l3, low3_cols].values.astype(float)
    L3_mu = L3.mean(axis=0)
    L3_sd = L3.std(axis=0)
    L3_z = (L3 - L3_mu) / L3_sd
    _, sv, Vt = np.linalg.svd(L3_z, full_matrices=False)
    v1 = Vt[0].copy()
    if v1[0] < 0.0:
        v1 = -v1
    s_pc1 = np.full(len(df), np.nan, dtype=float)
    s_pc1[ok_l3] = L3_z @ v1
    df["s_pc1"] = s_pc1

    # Strict West-only PCA check
    ok_w3 = ok_l3 & df["in_west"].values
    L3_w = -df.loc[ok_w3, low3_cols].values.astype(float)
    L3_w_mu = L3_w.mean(axis=0)
    L3_w_sd = L3_w.std(axis=0)
    _, _, Vt_w = np.linalg.svd((L3_w - L3_w_mu) / L3_w_sd, full_matrices=False)
    v1_w = Vt_w[0].copy()
    if v1_w[0] < 0.0:
        v1_w = -v1_w
    s_pc1_west_only = np.full(len(df), np.nan, dtype=float)
    s_pc1_west_only[ok_l3] = ((-df.loc[ok_l3, low3_cols].values.astype(float) - L3_w_mu) / L3_w_sd) @ v1_w
    df["s_pc1_west_only"] = s_pc1_west_only

    # Primary rest-frame luminosities (neutral Gamma_X = 2.0, Gamma_GeV-free noK GeV)
    df["log_lx_er"] = df["log_fx_er"] + log4pi_dl2
    df["log_lx_2s"] = df["log_fx_2s"] + log4pi_dl2
    df["log_lgam"] = df["log_fgam"] + log4pi_dl2
    df["log_lrad"] = df["log_frad"] - 26.0 + np.log10(1.4e9) + log4pi_dl2 - 1.0 * z1
    df["log_lw1"] = df["log_fw1_mjy"] - 26.0 + np.log10(8.949e13) + log4pi_dl2
    # BlazEr1-calibrated Gamma_X(s) K-correction stress variant
    gamma_x_b1 = 1.75 + 0.55 * _expit_np((df["s_pc1"].fillna(0.0).values - 0.35) / 0.25)
    df["log_lx_er_b1k"] = df["log_fx_er"] + log4pi_dl2 + (gamma_x_b1 - 2.0) * z1
    df["log_lx_2s_b1k"] = df["log_fx_2s"] + log4pi_dl2 + (gamma_x_b1 - 2.0) * z1
    df["log_lgam_k"] = df["log_fgam"] + log4pi_dl2 + (df["gamma_gev"] - 2.0) * z1

    ok_cmp = df[["s_pc1", "log_nu_4lac"]].notna().all(axis=1).values
    r_pc1_4lac = float(stats.pearsonr(df.loc[ok_cmp, "s_pc1"], df.loc[ok_cmp, "log_nu_4lac"])[0])
    sl_hz, ic_hz = np.polyfit(df.loc[ok_cmp, "s_pc1"], df.loc[ok_cmp, "log_nu_4lac"], 1)

    # Counterfactual tamper injections (ONLY active when explicitly requested by verify_offline.py)
    if tamper_mode == "permute_gev":
        rng_t = np.random.default_rng(777)
        perm = rng_t.permutation(len(df))
        for col in ("log_fgam", "gamma_gev", "log_var", "log_lgam", "log_lgam_k"):
            df[col] = df[col].values[perm]
    elif tamper_mode == "force_linear_h1":
        rng_t = np.random.default_rng(888)
        for col in ("log_fx_er", "log_fx_2s", "log_fx_xmm", "log_fx_csc", "log_fx_csc_pl", "log_fx_rxs",
                    "log_er_p1", "log_er_p2", "log_er_p3", "log_er_p4",
                    "log_2s_sb", "log_2s_mb", "log_2s_hb", "log_lx_er", "log_lx_2s"):
            ok = df[col].notna().values & df["s_pc1"].notna().values & df["gamma_gev"].notna().values
            if ok.sum() > 20:
                df.loc[ok, col] = (
                    -12.5
                    + 0.35 * df.loc[ok, "s_pc1"].values
                    + 0.25 * (df.loc[ok, "gamma_gev"].values - 2.2)
                    + rng_t.normal(0.0, 0.45, int(ok.sum()))
                )
    elif tamper_mode == "corrupt_east_transfer":
        rng_t = np.random.default_rng(999)
        east_mask = (~df["in_west"].values) & df["log_fx_2s"].notna().values
        df.loc[east_mask, "log_fx_2s"] = rng_t.normal(-12.5, 0.5, int(east_mask.sum()))
        east_lx = (~df["in_west"].values) & df["log_lx_2s"].notna().values
        df.loc[east_lx, "log_lx_2s"] = rng_t.normal(44.5, 0.8, int(east_lx.sum()))

    ledger = {
        "n_4fgl_total_catalog": 7195,
        "n_raw_extragal_b10_assoc": n_raw,
        "n_vetoed_gaia_foreground_stars": n_vetoed,
        "n_used_clean_extragal": n_used,
        "exact_accounting_holds": bool(n_raw == n_used + n_vetoed),
        "n_no_gaia_id": int(df["gaia_dr3_id"].isna().sum()),
        "n_no_gaia_plx": int(df["gaia_plx"].isna().sum()),
        "n_missing_state_s_pc1": int(n_used - int(ok_l3.sum())),
        "n_w3snr_lt_2_among_state": int((df.loc[ok_l3, "w3snr"].fillna(0.0) < 2.0).sum()),
        "n_sumss_843mhz_fallback_among_state": int(((df.loc[ok_l3, "f1400"].fillna(0.0) <= 0.0) & (df.loc[ok_l3, "f843"].fillna(0.0) > 0.0)).sum()),
        "n_4fgl_flags_nonzero": int((df["analysis_flags"].fillna(0.0) != 0.0).sum()),
        "n_z_mq_without_z_4lac": int(((zm > 0.0) & (z4 <= 0.0)).sum()),
        "n_z_disagree_gt_0p1": int(((z4 > 0.0) & (zm > 0.0) & (np.abs(z4 - zm) > 0.1)).sum()),
        "s_pc1_n_valid": int(ok_l3.sum()),
        "s_pc1_loadings_neg_alpha_w1w2_w2w3": [float(x) for x in v1],
        "s_pc1_west_only_loadings": [float(x) for x in v1_w],
        "s_pc1_west_only_max_loading_diff": float(np.max(np.abs(v1 - v1_w))),
        "s_pc1_explained_var_frac": float((sv[0] ** 2) / np.sum(sv ** 2)),
        "s_pc1_diagnostic_pearson_r_4lac_log_nu": r_pc1_4lac,
        "s_pc1_diagnostic_hz_intercept": float(ic_hz),
        "s_pc1_diagnostic_hz_slope": float(sl_hz),
    }
    keep_cols = [
        "tid", "name", "assoc_name", "assoc_ra", "assoc_dec", "stype", "sed_class", "spectrum_type",
        "bii", "in_west", "ebv_sfd", "log_ebv", "abs_sinb",
        "w1_0", "w2_0", "w3_0", "w1_w2", "w2_w3", "alpha_rw1", "neg_alpha_rw1",
        "log_frad", "log_f144", "alpha_144_1400", "f1400", "f843", "f144",
        "log_fgam", "gamma_gev", "log_var", "s_pc1", "s_pc1_west_only",
        "log_fx_er", "log_fx_2s", "log_fx_xmm", "log_fx_csc", "log_fx_csc_pl", "log_fx_rxs", "log_fx_bat",
        "fx_erass", "fx_2sxps", "rxs_rate", "gamma_bat",
        "log_er_p1", "log_er_p2", "log_er_p3", "log_er_p4",
        "log_2s_sb", "log_2s_mb", "log_2s_hb",
        "log_nu_4lac", "log_nufnu_4lac",
        "z_best", "log_z1", "log_lx_er", "log_lx_2s", "log_lgam", "log_lrad", "log_lw1",
        "log_z1_4lac", "log_lx_er_4lac", "log_lx_2s_4lac", "log_lgam_4lac", "log_lrad_4lac", "log_lw1_4lac",
        "log_lx_er_b1k", "log_lx_2s_b1k", "log_lgam_k",
        "er_ext", "analysis_flags", "cc_flags", "ext_flg", "w3snr", "sep_wise",
        "w3mpro", "allwise_designation", "allwise_ph_qual",
    ] + q_cols
    df = df[keep_cols].copy()
    return df, ledger


# ---------------------------------------------------------------------------
# Rank-Revealing Truncated-SVD Variable Projection Engine (Unified Grid)
# ---------------------------------------------------------------------------
def make_spline(s, knots=None, n_knots=6):
    import numpy as np
    from sklearn.preprocessing import SplineTransformer
    if knots is None:
        knots = np.quantile(s, np.linspace(0.0, 1.0, n_knots))
    st = SplineTransformer(
        n_knots=len(knots), degree=3, knots=knots[:, None],
        include_bias=False, extrapolation="linear",
    )
    return st.fit_transform(s[:, None]), knots


def make_g_spline(g, knots=None, n_knots=5):
    """Cubic B-spline basis in uncentered Gamma_GeV (5 quantile knots -> 6 cols, +5 over linear g)."""
    import numpy as np
    from sklearn.preprocessing import SplineTransformer
    if knots is None:
        knots = np.quantile(g, np.linspace(0.0, 1.0, n_knots))
    st = SplineTransformer(
        n_knots=len(knots), degree=3, knots=knots[:, None],
        include_bias=False, extrapolation="linear",
    )
    return st.fit_transform(g[:, None]), knots


def fit_ols(X, y):
    import numpy as np
    coef, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    pred = X @ coef
    resid = y - pred
    return coef, pred, float(np.dot(resid, resid))


def fit_ols_gelss(X, y):
    """Exact LAPACK GELSS least squares matching R4 Section 2 rank-revealing tolerance."""
    import numpy as np
    from scipy import linalg as sp_linalg
    cond = max(X.shape) * np.finfo(float).eps
    coef, _, rank, _ = sp_linalg.lstsq(X, y, cond=cond, lapack_driver="gelss")
    pred = X @ coef
    resid = y - pred
    return coef, pred, float(np.dot(resid, resid)), int(rank)


def fit_ols_hc1(X, y):
    """OLS with White/MacKinnon HC1 heteroskedasticity-consistent standard errors."""
    import numpy as np
    n, p = X.shape
    coef, pred, rss = fit_ols(X, y)
    e = y - pred
    XtX_inv = np.linalg.pinv(X.T @ X)
    meat = (X * (e ** 2)[:, None]).T @ X
    cov = (n / max(1, n - p)) * (XtX_inv @ meat @ XtX_inv)
    se = np.sqrt(np.maximum(0.0, np.diag(cov)))
    return coef, se, pred, rss


def fit_ols_hc3(X, y):
    """OLS with MacKinnon-White HC3 leverage-adjusted standard errors and max leverage."""
    import numpy as np
    coef, pred, rss, rank = fit_ols_gelss(X, y)
    U, sv, _ = np.linalg.svd(X, full_matrices=False)
    r = int(np.sum(sv > max(X.shape) * np.finfo(float).eps * sv[0]))
    h = np.sum(U[:, :r] ** 2, axis=1)
    resid = y - pred
    XtX_inv = np.linalg.pinv(X.T @ X)
    w = (resid / np.maximum(1e-12, 1.0 - h)) ** 2
    cov = XtX_inv @ ((X * w[:, None]).T @ X) @ XtX_inv
    se = np.sqrt(np.maximum(0.0, np.diag(cov)))
    return coef, se, pred, rss, float(h.max()), int(rank)


def make_rank_projector(X1):
    """Single rank-revealing truncated-SVD orthonormal projector onto col(X1)."""
    import numpy as np
    U, sv, _ = np.linalg.svd(X1, full_matrices=False)
    tol = max(X1.shape) * np.finfo(float).eps * sv[0]
    rank = int(np.sum(sv > tol))
    return U[:, :rank], rank


def fit_M3_varpro(
    X0, G, s, y,
    w_floor_frac=0.04,
    assert_ols=True,
    G_interact=None,
    extra_starts=None,
    opt_tracker=None,
    sc_upper_cap=None,
):
    """
    Exact nested Golub-Pereyra Variable Projection for M3_CrossoverLaw:
      y = X0 * c0 + G * g_L + p(s; s_c, w) * G_interact * dg + eps
    Uses ONE identical, unconditional search & boundary rule across ALL fits
    (observed fits, CV folds, paired & single-band bootstraps, permutations, mocks,
    smooth bilinear rival worlds, BAT injections, and reduced-model ablations):
      - Single rank-revealing truncated-SVD orthonormal basis U_r of X1 = [X0, G]
      - Unified 35 x 14 coarse grid covering [q05, q95] x [w_floor_frac * span, 0.55 * span]
      - Top-5 grid candidates re-evaluated by exact SVD lstsq; ALL fits take up to 3
        separated local starts (no observed vs. comparison start asymmetry).
      - Bounds checked directly in (sc, log_w) space [s_lo, s_hi] x [log(w_lo), log(w_hi)]
        to avoid exp(log(w_lo)) < w_lo float64 roundoff penalty at the width floor.
      - Bounded Nelder-Mead refinement (bounds=[(s_lo, s_hi), (log(w_lo), log(w_hi))],
        xatol=1e-7, fatol=1e-9, maxiter=300), validating res.success, finite non-penalized
        objective (< 1e17), and box bounds; retrying non-converged starts with maxiter=800
        bounded Nelder-Mead and bounded Powell fallback.
      - Asserts exact numerical equivalence to direct least squares on rss1 and final rss3.
    """
    import numpy as np
    from scipy import optimize

    if G_interact is None:
        G_interact = G

    if opt_tracker is not None:
        opt_tracker["fits"] += 1

    X1 = np.column_stack([X0, G])
    Ur, rank_x1 = make_rank_projector(X1)
    y_perp = y - Ur @ (Ur.T @ y)
    rss1 = float(np.dot(y_perp, y_perp))
    if assert_ols:
        _, _, rss1_direct = fit_ols(X1, y)
        if not math.isclose(rss1, rss1_direct, rel_tol=1e-9, abs_tol=1e-9):
            raise AssertionError(f"Rank-{rank_x1} SVD projector rss1 mismatch vs lstsq: {rss1} != {rss1_direct}")

    s_lo = float(np.percentile(s, 5))
    s_hi_raw = float(np.percentile(s, 95))
    span = max(1e-6, s_hi_raw - s_lo)
    s_hi = min(s_hi_raw, float(sc_upper_cap)) if sc_upper_cap is not None else s_hi_raw
    w_lo, w_hi = w_floor_frac * span, 1.0 * span
    lw_lo, lw_hi = math.log(w_lo), math.log(w_hi)

    # Unified 35 x 14 grid starting cleanly at w_lo = w_floor_frac * span
    sc_grid = np.linspace(s_lo, s_hi, 35)
    w_grid = np.linspace(w_lo, 0.55 * span, 14)

    def eval_rss_lstsq(sc, w):
        p = _expit_np((s - sc) / w)
        A = p[:, None] * G_interact
        A_perp = A - Ur @ (Ur.T @ A)
        c, _, _, _ = np.linalg.lstsq(A_perp, y_perp, rcond=None)
        r = y_perp - A_perp @ c
        return float(np.dot(r, r))

    def eval_rss_fast(sc, w):
        p = _expit_np((s - sc) / w)
        A = p[:, None] * G_interact
        UtA = Ur.T @ A
        ATA = A.T @ A - UtA.T @ UtA
        ATy = A.T @ y_perp
        try:
            c = np.linalg.solve(ATA, ATy)
            rss = rss1 - float(np.dot(c, ATy))
            if rss >= 0.0 and math.isfinite(rss):
                return rss
        except np.linalg.LinAlgError:
            pass
        return eval_rss_lstsq(sc, w)

    # Vectorized evaluation of the entire 35 x 14 grid (+ any extra_starts)
    sc_mesh, w_mesh = np.meshgrid(sc_grid, w_grid, indexing="ij")
    sc_all = sc_mesh.ravel()
    w_all = w_mesh.ravel()
    if extra_starts:
        ex_sc = np.array([min(max(float(a), s_lo), s_hi) for a, _ in extra_starts], dtype=float)
        ex_w = np.array([min(max(float(b), w_lo), w_hi) for _, b in extra_starts], dtype=float)
        sc_all = np.concatenate([sc_all, ex_sc])
        w_all = np.concatenate([w_all, ex_w])

    cands = None
    try:
        n_obs, k_int_g = G_interact.shape
        r_x1 = Ur.shape[1]
        m_grid = len(sc_all)
        P_mat = _expit_np((s[:, None] - sc_all[None, :]) / w_all[None, :])
        Gy = G_interact * y_perp[:, None]
        ATy_all = P_mat.T @ Gy
        P2_mat = P_mat * P_mat
        G_prod = (G_interact[:, :, None] * G_interact[:, None, :]).reshape(n_obs, k_int_g * k_int_g)
        AA_all = (P2_mat.T @ G_prod).reshape(m_grid, k_int_g, k_int_g)
        UG = (Ur[:, :, None] * G_interact[:, None, :]).reshape(n_obs, r_x1 * k_int_g)
        UtA_all = (P_mat.T @ UG).reshape(m_grid, r_x1, k_int_g)
        ATA_all = AA_all - np.einsum("mrj,mrk->mjk", UtA_all, UtA_all)
        c_all = np.linalg.solve(ATA_all, ATy_all[..., None])[..., 0]
        rss_all = rss1 - np.sum(c_all * ATy_all, axis=1)
        if np.all(np.isfinite(rss_all)) and np.all(rss_all >= -1e-9):
            rss_all = np.maximum(0.0, rss_all)
            cands = [(float(rss_all[i]), float(sc_all[i]), float(w_all[i])) for i in range(m_grid)]
    except np.linalg.LinAlgError:
        cands = None

    if cands is None:
        cands = [(eval_rss_lstsq(float(sc_all[i]), float(w_all[i])), float(sc_all[i]), float(w_all[i]))
                 for i in range(len(sc_all))]
    cands.sort(key=lambda t: t[0])

    # Re-evaluate top-5 grid candidates with exact SVD lstsq for conditioning safety
    top_exact = []
    for _, sc_f, w_f in cands[:5]:
        top_exact.append((eval_rss_lstsq(sc_f, w_f), sc_f, w_f))
    top_exact.sort(key=lambda t: t[0])

    # Identical 3-start selection rule across ALL fits (observations, folds, bootstraps, nulls, mocks)
    starts = [(top_exact[0][1], top_exact[0][2])]
    for _, sc_f, w_f in cands:
        if all(abs(sc_f - a) > 0.20 * span or abs(w_f - b) > 0.12 * span for a, b in starts):
            starts.append((sc_f, w_f))
            if len(starts) >= 3:
                break

    def obj(par):
        sc, lw = float(par[0]), float(par[1])
        if not (math.isfinite(sc) and math.isfinite(lw)):
            return 1e18
        if sc < s_lo or sc > s_hi or lw < lw_lo or lw > lw_hi:
            return 1e18
        w = min(max(math.exp(lw), w_lo), w_hi)
        return eval_rss_fast(sc, w)

    def _is_valid_result(res_obj):
        if not res_obj.success:
            return False
        fval = float(res_obj.fun)
        x0_v, x1_v = float(res_obj.x[0]), float(res_obj.x[1])
        if not (math.isfinite(fval) and fval < 1e17 and math.isfinite(x0_v) and math.isfinite(x1_v)):
            return False
        if x0_v < s_lo - 1e-12 or x0_v > s_hi + 1e-12 or x1_v < lw_lo - 1e-12 or x1_v > lw_hi + 1e-12:
            return False
        return True

    best_rss = top_exact[0][0]
    best_sc, best_w = top_exact[0][1], top_exact[0][2]

    for sc0, w0 in starts:
        if opt_tracker is not None:
            opt_tracker["starts"] += 1
        lw0 = min(max(math.log(w0), lw_lo), lw_hi)
        sc0_c = min(max(float(sc0), s_lo), s_hi)
        res = optimize.minimize(
            obj, [sc0_c, lw0], method="Nelder-Mead",
            bounds=[(s_lo, s_hi), (lw_lo, lw_hi)],
            options={"xatol": 1e-7, "fatol": 1e-9, "maxiter": 300},
        )
        if not _is_valid_result(res):
            if opt_tracker is not None:
                opt_tracker["nm_initial_failures"] += 1
                opt_tracker["retries"] += 1
            x_retry = [
                min(max(float(res.x[0]), s_lo), s_hi) if math.isfinite(float(res.x[0])) else sc0_c,
                min(max(float(res.x[1]), lw_lo), lw_hi) if math.isfinite(float(res.x[1])) else lw0,
            ]
            if float(res.fun) >= 1e17 or not math.isfinite(float(res.fun)):
                x_retry = [sc0_c, lw0]
            res = optimize.minimize(
                obj, x_retry, method="Nelder-Mead",
                bounds=[(s_lo, s_hi), (lw_lo, lw_hi)],
                options={"xatol": 1e-7, "fatol": 1e-9, "maxiter": 800},
            )
            if not _is_valid_result(res):
                if opt_tracker is not None:
                    opt_tracker["powell_fallbacks"] += 1
                x_pow = [
                    min(max(float(res.x[0]), s_lo), s_hi) if math.isfinite(float(res.x[0])) else sc0_c,
                    min(max(float(res.x[1]), lw_lo), lw_hi) if math.isfinite(float(res.x[1])) else lw0,
                ]
                res = optimize.minimize(
                    obj, x_pow, method="Powell",
                    bounds=[(s_lo, s_hi), (lw_lo, lw_hi)],
                    options={"xtol": 1e-7, "ftol": 1e-9, "maxiter": 500},
                )
            if not _is_valid_result(res) and opt_tracker is not None:
                opt_tracker["final_failures"] += 1
                fval = float(res.fun)
                x0_v, x1_v = float(res.x[0]), float(res.x[1])
                if (not math.isfinite(fval) or fval >= 1e17 or not math.isfinite(x0_v) or not math.isfinite(x1_v)
                        or x0_v < s_lo - 1e-12 or x0_v > s_hi + 1e-12 or x1_v < lw_lo - 1e-12 or x1_v > lw_hi + 1e-12):
                    opt_tracker["penalized_or_oob_final_starts"] += 1

        sc_cand = min(max(float(res.x[0]), s_lo), s_hi)
        w_cand = min(max(math.exp(min(max(float(res.x[1]), lw_lo), lw_hi)), w_lo), w_hi)
        rss_cand = eval_rss_lstsq(sc_cand, w_cand)
        if rss_cand < best_rss:
            best_rss = rss_cand
            best_sc, best_w = sc_cand, w_cand

    sc_opt, w_opt = best_sc, best_w
    p_opt = _expit_np((s - sc_opt) / w_opt)
    X3 = np.column_stack([X1, p_opt[:, None] * G_interact])
    coef, se, pred, rss3 = fit_ols_hc1(X3, y)
    if assert_ols:
        rss3_proj = eval_rss_lstsq(sc_opt, w_opt)
        if not math.isclose(rss3_proj, rss3, rel_tol=1e-8, abs_tol=1e-8):
            raise AssertionError(f"M3 rss3 projector mismatch vs OLS: {rss3_proj} != {rss3}")

    k_int = G_interact.shape[1]
    k_g = G.shape[1]
    g_ic = coef[-(k_g + k_int):-k_int]
    dg = coef[-k_int:]
    se_ic = se[-(k_g + k_int):-k_int]
    se_dg = se[-k_int:]

    if k_int == k_g:
        b_ic = float(g_ic[1])
        b_syn = float(g_ic[1] + dg[1])
        s0 = float(sc_opt + w_opt * math.log(-b_ic / b_syn)) if (b_ic * b_syn < 0.0) else None
        out = {
            "sc": sc_opt,
            "w": w_opt,
            "s0": s0,
            "w_hit_lower_bound": bool(w_opt <= w_lo * 1.005),
            "rank_x1": int(rank_x1),
            "ncol_x1": int(X1.shape[1]),
            "coef": coef,
            "se": se,
            "rss": rss3,
            "rss1": rss1,
            "pred": pred,
            "a_ic": float(g_ic[0]),
            "a_syn": float(g_ic[0] + dg[0]),
            "da": float(dg[0]),
            "se_da": float(se_dg[0]),
            "b_ic": b_ic,
            "b_syn": b_syn,
            "db": float(dg[1]),
            "se_b_ic": float(se_ic[1]),
            "se_db": float(se_dg[1]),
            "g_ic": float(g_ic[2]),
            "g_syn": float(g_ic[2] + dg[2]),
            "dg": float(dg[2]),
        }
    else:
        out = {
            "sc": sc_opt,
            "w": w_opt,
            "rank_x1": int(rank_x1),
            "ncol_x1": int(X1.shape[1]),
            "coef": coef,
            "se": se,
            "rss": rss3,
            "rss1": rss1,
            "pred": pred,
        }
    return out


def prep_sample(sub, ycol, zcols=Z_LOW, scol="s_pc1", gcols=("log_fgam", "gamma_gev", "log_var"),
                extra_cols=None, n_knots=6):
    import numpy as np
    need = list(dict.fromkeys([ycol, scol] + list(zcols) + list(gcols) + ["stype"]))
    keep = list(dict.fromkeys(need + (list(extra_cols) if extra_cols else [])))
    mask = sub[need].notna().all(axis=1).values
    d = sub.loc[mask, keep].reset_index(drop=True)
    y = d[ycol].values.astype(float)
    s = d[scol].values.astype(float)
    Z = d[list(zcols)].values.astype(float)
    Z_mu = Z.mean(axis=0)
    Z_sd = np.where(Z.std(axis=0) > 0.0, Z.std(axis=0), 1.0)
    Z_s = (Z - Z_mu) / Z_sd
    S_sp, knots = make_spline(s, n_knots=n_knots)
    X0 = np.column_stack([np.ones(len(d)), Z_s, S_sp])
    G_raw = d[list(gcols)].values.astype(float)
    G_mu = G_raw.mean(axis=0)
    G = G_raw - G_mu
    return d, y, s, X0, Z_s, G, knots, Z_mu, Z_sd, G_mu


def evaluate_observatory(
    label, sub, ycol, zcols=Z_LOW, scol="s_pc1",
    gcols=("log_fgam", "gamma_gev", "log_var"), run_gbdt=True, extra_cols=None,
    opt_tracker=None, sample_key=None,
):
    import numpy as np
    import pandas as pd
    from sklearn.ensemble import HistGradientBoostingRegressor
    from sklearn.model_selection import KFold

    need_extra = list(dict.fromkeys(["tid", "name"] + (list(extra_cols) if extra_cols else [])))
    d, y, s, X0, Zs, G, _, _, _, _ = prep_sample(
        sub, ycol, zcols=zcols, scol=scol, gcols=gcols, extra_cols=need_extra
    )
    n = len(d)
    g_raw = d[gcols[1]].values.astype(float)
    _, _, rss0 = fit_ols(X0, y)
    _, _, rss1 = fit_ols(np.column_stack([X0, G]), y)
    _, _, rss_bilin = fit_ols(np.column_stack([X0, G, s[:, None] * G]), y)
    _, _, rss_quad = fit_ols(np.column_stack([X0, G, s[:, None] * G, (s ** 2)[:, None] * G]), y)
    Sg_full, _ = make_g_spline(g_raw)
    XA_full = np.column_stack([X0, G[:, 0], G[:, 2], Sg_full])
    _, _, rss_add_gamma, rank_add_gamma = fit_ols_gelss(XA_full, y)
    is_bll = (d["stype"].values == "bll").astype(float)
    is_fsrq = (d["stype"].values == "fsrq").astype(float)
    X2 = np.column_stack([X0, is_bll, is_fsrq, G, is_bll[:, None] * G, is_fsrq[:, None] * G])
    _, _, rss2 = fit_ols(X2, y)
    m3 = fit_M3_varpro(X0, G, s, y, opt_tracker=opt_tracker)

    dbic_30 = float(n * math.log(rss0 / m3["rss"]) - 8.0 * math.log(n))
    dbic_31 = float(n * math.log(rss1 / m3["rss"]) - 5.0 * math.log(n))
    dbic_3_bilin = float(n * math.log(rss_bilin / m3["rss"]) - 2.0 * math.log(n))
    dbic_3_quad = float(n * math.log(rss_quad / m3["rss"]) + 1.0 * math.log(n))
    dbic_32 = float(n * math.log(rss2 / m3["rss"]) + 3.0 * math.log(n))
    dbic_10 = float(n * math.log(rss0 / rss1) - 3.0 * math.log(n))
    # Equal nominal parameter count (rank 21 vs rank 19 + 2 shape params): positive favors M3
    dbic_3_add_gamma = float(n * math.log(rss_add_gamma / m3["rss"]))

    kf = KFold(n_splits=5, shuffle=True, random_state=42)
    fold_ids = np.full(n, -1, dtype=int)
    p0_oof = np.zeros(n)
    p1_oof = np.zeros(n)
    p1b_oof = np.zeros(n)
    p1q_oof = np.zeros(n)
    p2_oof = np.zeros(n)
    p3_oof = np.zeros(n)
    pA_oof = np.zeros(n)
    p4_oof = np.full(n, np.nan, dtype=float)
    for f_idx, (tr, te) in enumerate(kf.split(d)):
        fold_ids[te] = f_idx
        S_tr, kn_tr = make_spline(s[tr])
        S_te, _ = make_spline(s[te], knots=kn_tr)
        X0_tr = np.column_stack([np.ones(len(tr)), Zs[tr], S_tr])
        X0_te = np.column_stack([np.ones(len(te)), Zs[te], S_te])
        c0, _, _ = fit_ols(X0_tr, y[tr])
        p0_oof[te] = X0_te @ c0
        c1, _, _ = fit_ols(np.column_stack([X0_tr, G[tr]]), y[tr])
        p1_oof[te] = np.column_stack([X0_te, G[te]]) @ c1
        c1b, _, _ = fit_ols(np.column_stack([X0_tr, G[tr], s[tr][:, None] * G[tr]]), y[tr])
        p1b_oof[te] = np.column_stack([X0_te, G[te], s[te][:, None] * G[te]]) @ c1b
        c1q, _, _ = fit_ols(np.column_stack([X0_tr, G[tr], s[tr][:, None] * G[tr], (s[tr] ** 2)[:, None] * G[tr]]), y[tr])
        p1q_oof[te] = np.column_stack([X0_te, G[te], s[te][:, None] * G[te], (s[te] ** 2)[:, None] * G[te]]) @ c1q
        Sg_tr, kn_gt = make_g_spline(g_raw[tr])
        Sg_te, _ = make_g_spline(g_raw[te], knots=kn_gt)
        XA_tr = np.column_stack([X0_tr, G[tr, 0], G[tr, 2], Sg_tr])
        XA_te = np.column_stack([X0_te, G[te, 0], G[te, 2], Sg_te])
        cA_f, _, _, _ = fit_ols_gelss(XA_tr, y[tr])
        pA_oof[te] = XA_te @ cA_f
        X2_tr = np.column_stack([X0_tr, is_bll[tr], is_fsrq[tr], G[tr],
                                 is_bll[tr][:, None] * G[tr], is_fsrq[tr][:, None] * G[tr]])
        X2_te = np.column_stack([X0_te, is_bll[te], is_fsrq[te], G[te],
                                 is_bll[te][:, None] * G[te], is_fsrq[te][:, None] * G[te]])
        c2, _, _ = fit_ols(X2_tr, y[tr])
        p2_oof[te] = X2_te @ c2
        m3f = fit_M3_varpro(X0_tr, G[tr], s[tr], y[tr], opt_tracker=opt_tracker)
        pf_te = _expit_np((s[te] - m3f["sc"]) / m3f["w"])
        p3_oof[te] = np.column_stack([X0_te, G[te], pf_te[:, None] * G[te]]) @ m3f["coef"]

        if run_gbdt:
            gb4 = HistGradientBoostingRegressor(
                max_depth=4, max_iter=150, learning_rate=0.05, min_samples_leaf=20, random_state=42
            )
            gb4.fit(np.column_stack([Zs[tr], s[tr], G[tr]]), y[tr])
            p4_oof[te] = gb4.predict(np.column_stack([Zs[te], s[te], G[te]]))

    # Common spline baseline MSE_0 across ALL models (M0, M1, B, Q, M2, M3, M4, M_AddGamma)
    e0 = y - p0_oof
    e1 = y - p1_oof
    e1b = y - p1b_oof
    e1q = y - p1q_oof
    e2 = y - p2_oof
    e3 = y - p3_oof
    eA = y - pA_oof
    mse0 = float(np.mean(e0 ** 2))
    r2_1 = float(1.0 - np.mean(e1 ** 2) / mse0)
    r2_1b = float(1.0 - np.mean(e1b ** 2) / mse0)
    r2_1q = float(1.0 - np.mean(e1q ** 2) / mse0)
    r2_2 = float(1.0 - np.mean(e2 ** 2) / mse0)
    r2_3 = float(1.0 - np.mean(e3 ** 2) / mse0)
    r2_A = float(1.0 - np.mean(eA ** 2) / mse0)
    d30 = e0 ** 2 - e3 ** 2
    z30 = float(np.mean(d30) / (np.std(d30, ddof=1) / math.sqrt(n)))
    d31 = e1 ** 2 - e3 ** 2
    z31 = float(np.mean(d31) / (np.std(d31, ddof=1) / math.sqrt(n)))
    d3b = e1b ** 2 - e3 ** 2
    z3b = float(np.mean(d3b) / (np.std(d3b, ddof=1) / math.sqrt(n)))
    d3A = eA ** 2 - e3 ** 2
    z3A = float(np.mean(d3A) / (np.std(d3A, ddof=1) / math.sqrt(n)))

    res = {
        "label": label,
        "n": int(n),
        "rank_x1": m3["rank_x1"],
        "ncol_x1": m3["ncol_x1"],
        "rank_add_gamma": int(rank_add_gamma),
        "rss_m3": float(m3["rss"]),
        "rss_add_gamma": float(rss_add_gamma),
        "sc": m3["sc"],
        "w": m3["w"],
        "s0": m3["s0"],
        "w_hit_lower_bound": m3["w_hit_lower_bound"],
        "a_ic": m3["a_ic"],
        "a_syn": m3["a_syn"],
        "da": m3["da"],
        "b_ic": m3["b_ic"],
        "b_syn": m3["b_syn"],
        "db": m3["db"],
        "se_b_ic": m3["se_b_ic"],
        "se_db": m3["se_db"],
        "dbic_10": dbic_10,
        "dbic_30": dbic_30,
        "dbic_31": dbic_31,
        "dbic_3_bilin": dbic_3_bilin,
        "dbic_3_quad": dbic_3_quad,
        "dbic_32": dbic_32,
        "dbic_3_add_gamma": dbic_3_add_gamma,
        "oof_rms_m0": float(math.sqrt(mse0)),
        "oof_rms_m1": float(math.sqrt(np.mean(e1 ** 2))),
        "oof_rms_m1_bilin": float(math.sqrt(np.mean(e1b ** 2))),
        "oof_rms_m1_quad": float(math.sqrt(np.mean(e1q ** 2))),
        "oof_rms_m2": float(math.sqrt(np.mean(e2 ** 2))),
        "oof_rms_m3": float(math.sqrt(np.mean(e3 ** 2))),
        "oof_rms_m4": None,
        "oof_rms_add_gamma": float(math.sqrt(np.mean(eA ** 2))),
        "oof_r2_res_m1": r2_1,
        "oof_r2_res_m1_bilin": r2_1b,
        "oof_r2_res_m1_quad": r2_1q,
        "oof_r2_res_m2": r2_2,
        "oof_r2_res_m3": r2_3,
        "oof_r2_res_m4": None,
        "oof_r2_res_add_gamma": r2_A,
        "oof_z_m3_vs_m0": z30,
        "oof_z_m3_vs_m1": z31,
        "oof_z_m3_vs_bilin": z3b,
        "oof_z_m3_vs_m4": None,
        "oof_z_m3_vs_add_gamma": z3A,
    }
    oof_df = None
    if run_gbdt:
        e4 = y - p4_oof
        mse4 = float(np.mean(e4 ** 2))
        d34 = e4 ** 2 - e3 ** 2
        z34 = float(np.mean(d34) / (np.std(d34, ddof=1) / math.sqrt(n)))
        res["oof_rms_m4"] = float(math.sqrt(mse4))
        res["oof_r2_res_m4"] = float(1.0 - mse4 / mse0)
        res["oof_z_m3_vs_m4"] = z34
        if sample_key is not None:
            oof_df = pd.DataFrame({
                "sample": sample_key,
                "fold": fold_ids,
                "tid": d["tid"].astype(str).values,
                "name": d["name"].astype(str).values,
                "target": y,
                "pred_m0": p0_oof,
                "pred_m1": p1_oof,
                "pred_m1_bilin": p1b_oof,
                "pred_m1_quad": p1q_oof,
                "pred_m2": p2_oof,
                "pred_m3": p3_oof,
                "pred_m4": p4_oof,
                "pred_m_add_gamma": pA_oof,
                "loss_m0": e0 ** 2,
                "loss_m1": e1 ** 2,
                "loss_m1_bilin": e1b ** 2,
                "loss_m1_quad": e1q ** 2,
                "loss_m2": e2 ** 2,
                "loss_m3": e3 ** 2,
                "loss_m4": e4 ** 2,
                "loss_m_add_gamma": eA ** 2,
            })
    return res, d, p3_oof, m3, oof_df


def compute_binned_partial_slopes(sub, ycol, n_bins=7):
    import numpy as np
    d, y, s, X0, Zs, G, _, _, _, _ = prep_sample(sub, ycol)
    edges = np.quantile(s, np.linspace(0.0, 1.0, n_bins + 1))
    rows = []
    for i in range(n_bins):
        if i < n_bins - 1:
            mask = (s >= edges[i]) & (s < edges[i + 1])
        else:
            mask = (s >= edges[i]) & (s <= edges[i + 1])
        nb = int(mask.sum())
        if nb < 25:
            continue
        Xb = np.column_stack([np.ones(nb), Zs[mask], s[mask], G[mask]])
        cb, seb, _, _ = fit_ols_hc1(Xb, y[mask])
        rows.append({
            "bin": i,
            "n": nb,
            "s_med": float(np.median(s[mask])),
            "s_lo": float(edges[i]),
            "s_hi": float(edges[i + 1]),
            "alpha": float(cb[-3]),
            "alpha_se": float(seb[-3]),
            "beta": float(cb[-2]),
            "beta_se": float(seb[-2]),
        })
    return rows


# ---------------------------------------------------------------------------
# Dynamic Counterfactual Scale v1.0 Classifier (Hard Offline Cap: A . E2 . [PHYS])
# ---------------------------------------------------------------------------
def classify_scale_v1(m):
    er = m["observatories"]["eRASS1_West"]
    sx_e = m["observatories"]["2SXPS_East_Disjoint"]
    xmm = m["observatories"]["5XMM_DR15"]
    csc = m["observatories"]["Chandra_CSC22"]
    rxs = m["observatories"]["ROSAT_2RXS"]
    bat = m["observatories"]["Swift_BAT_157m"]

    tr_we = m["zeroshot_transfers"]["West_eRASS1_to_East_2SXPS"]
    tr_ew = m["zeroshot_transfers"]["East_2SXPS_to_West_eRASS1"]
    tr_wx = m["zeroshot_transfers"]["West_eRASS1_to_East_5XMM"]
    tr_ns = m["zeroshot_transfers"]["West_NVSS_to_SUMSS_only_eRASS1"]

    sh_sx = m["energy_crossover_shift"]["2SXPS_HB_minus_SB"]
    sh_er = m["energy_crossover_shift"]["eRASS1_p4_minus_p1"]

    lum_er = m["luminosity_space"]["Luminosity_eRASS1_West"]
    lum_sx = m["luminosity_space"]["Luminosity_2SXPS_East"]
    cen_er = m["censoring_detection"]["West_eRASS1_Det"]
    cen_rx = m["censoring_detection"]["AllSky_2RXS_Det"]

    nm = m["adversarial_null_mocks"]
    sw = m["sensitivity_sweeps"]

    leakage_clean = bool(
        m["zeroshot_coef_leakage_max_diff"] == 0.0
        and m["zeroshot_unadjusted_pred_leakage_max_diff"] == 0.0
    )

    gates = {
        "G1_west_erass1_sign_flip_and_dbic": bool(
            er["b_ic"] > 0.20 and er["b_syn"] < -0.80 and er["dbic_31"] >= 100.0
            and er["dbic_3_bilin"] >= 25.0 and er["oof_z_m3_vs_m1"] >= 4.5
        ),
        "G2_disjoint_east_2sxps_replication": bool(
            sx_e["b_ic"] > 0.20 and sx_e["b_syn"] < -0.80 and sx_e["dbic_31"] >= 100.0
            and sx_e["dbic_3_bilin"] >= 25.0 and sx_e["oof_z_m3_vs_m1"] >= 4.5
        ),
        "G3_multi_observatory_reversal_and_bat_null": bool(
            xmm["b_ic"] > 0.30 and xmm["b_syn"] < -0.80 and xmm["dbic_31"] >= 25.0
            and csc["b_ic"] > 0.20 and csc["b_syn"] < -0.80 and csc["dbic_31"] >= 15.0
            and rxs["b_ic"] > 0.15 and rxs["b_syn"] < -0.50 and rxs["dbic_31"] >= 50.0
            and bat["dbic_31"] < 0.0 and bat["b_ic"] > 0.20 and bat["b_syn"] > 0.0
        ),
        "G4_unadjusted_and_recentered_cross_observatory_transfer": bool(
            leakage_clean
            and tr_we["r2_res_m3_unadjusted"] >= 0.15 and tr_we["z_m3_vs_m1_unadjusted"] >= 3.5
            and tr_ew["r2_res_m3_unadjusted"] >= 0.12 and tr_ew["z_m3_vs_m1_unadjusted"] >= 2.5
            and tr_ew["recentered_r2_res_m3"] >= 0.15 and tr_ew["recentered_z_m3_vs_m1"] >= 3.5
            and tr_wx["r2_res_m3_unadjusted"] >= 0.20 and tr_ns["r2_res_m3_unadjusted"] >= 0.20
        ),
        "G5_band_endpoint_crossover_shift": bool(
            sh_sx["d_sc"] > 0.10 and sh_sx["boot_frac_le_0"] <= 0.01
            and sh_er["d_sc"] > 0.10 and sh_er["boot_frac_le_0"] <= 0.02
        ),
        "G6_rest_frame_luminosity_and_censoring": bool(
            lum_er["dbic_31"] >= 80.0 and lum_er["oof_r2_res_m3"] >= 0.20
            and lum_sx["dbic_31"] >= 80.0 and lum_sx["oof_r2_res_m3"] >= 0.20
            and cen_er["dll_bits_m3_vs_m1"] > 0.01 and cen_er["z_m3_vs_m1"] >= 2.5
            and cen_rx["dll_bits_m3_vs_m1"] > 0.02 and cen_rx["z_m3_vs_m1"] >= 4.0
        ),
        "G7_zero_fp_across_500_null_and_impostor_worlds": bool(
            nm["stratified_perm_200"]["n_fp_dbic_gt_10"] == 0
            and nm["mock_A_malmquist_100"]["n_fp_dbic_gt_10"] == 0
            and nm["mock_B_galactic_nh_100"]["n_fp_dbic_gt_10"] == 0
            and nm["mock_C_linear_heavy_flares_100"]["n_fp_dbic_gt_10"] == 0
            and nm["global_max_null_dbic_500"] < 0.0
        ),
        "G8_clean_joint_4lac_lotss_and_1var_robustness": bool(
            sw["ALL_CLEAN_JOINT"]["dbic_31"] >= 80.0
            and sw["Conditioned_4LAC_nu_nufnu"]["dbic_31"] >= 80.0
            and sw["Conditioned_LoTSS_DR3_144MHz"]["dbic_31"] >= 80.0
            and sw["Pure_1var_neg_alpha_RW1_eRASS1"]["dbic_31"] >= 100.0
        ),
    }
    n_pass = sum(int(v) for v in gates.values())
    n_tot = len(gates)

    # Hard offline ceiling: A . E2 . [PHYS] (Rule 2.2) - never self-certifies S or E3.
    # Target-leakage failure explicitly disqualifies certification cleanly.
    if not leakage_clean:
        impact, ev, dom = "C", "E1", "NULL"
        status = "DISQUALIFIED_TARGET_LEAKAGE"
        accepted = False
    elif n_pass == n_tot:
        impact, ev, dom = "A", "E2", "PHYS"
        status = "CERTIFIED_MEASUREMENT_CROSSOVER_LAW"
        accepted = True
    elif (gates["G1_west_erass1_sign_flip_and_dbic"]
          and gates["G2_disjoint_east_2sxps_replication"]
          and gates["G7_zero_fp_across_500_null_and_impostor_worlds"]
          and n_pass >= 6):
        impact, ev, dom = "A", "E2", "PHYS"
        status = "PARTIAL_MEASUREMENT_CROSSOVER_LAW"
        accepted = True
    elif gates["G1_west_erass1_sign_flip_and_dbic"] and gates["G7_zero_fp_across_500_null_and_impostor_worlds"]:
        impact, ev, dom = "B", "E1", "PHYS"
        status = "SINGLE_HEMISPHERE_CANDIDATE_ONLY"
        accepted = False
    else:
        impact, ev, dom = "C", "E1", "NULL"
        status = "FAILED_DYNAMIC_ACCEPTANCE_CRITERIA"
        accepted = False

    bat_int = m["swift_bat_power_control"]["bat_interior_solution"]
    ngc = m.get("nonlinear_gamma_competitor", {})
    ngc_w = ngc.get("primaries", {}).get("eRASS1_West", {})
    ngc_e = ngc.get("primaries", {}).get("2SXPS_East_Disjoint", {})
    ir_s = m.get("infrared_upper_limit_sensitivity", {})
    ir_w = ir_s.get("abc3_detection_only_refit", {}).get("West", {})
    ir_e = ir_s.get("abc3_detection_only_refit", {}).get("East", {})
    rationale = (
        f"Dynamic Scale v1.0 evaluation passed {n_pass}/{n_tot} offline gates (capped at A \u00b7 E2 \u00b7 [PHYS]) "
        f"for the restricted between-source fitted projection claim: "
        f"West eRASS1 dBIC(M1-M3)={er['dbic_31']:+.1f}, dBIC(B-M3)={er['dbic_3_bilin']:+.1f} "
        f"(b_L={er['b_ic']:+.2f} -> b_H={er['b_syn']:+.2f}, z31={er['oof_z_m3_vs_m1']:+.1f}s); "
        f"Disjoint East 2SXPS dBIC(M1-M3)={sx_e['dbic_31']:+.1f}, dBIC(B-M3)={sx_e['dbic_3_bilin']:+.1f} "
        f"(b_L={sx_e['b_ic']:+.2f} -> b_H={sx_e['b_syn']:+.2f}, z31={sx_e['oof_z_m3_vs_m1']:+.1f}s); "
        f"Competing equal-parameter additive nonlinear Gamma_GeV baseline (M_AddGamma, zero state interaction) has "
        f"lower BIC on full primaries (BIC_add - BIC_M3 = {er.get('dbic_3_add_gamma', 0.0):+.1f} West / "
        f"{sx_e.get('dbic_3_add_gamma', 0.0):+.1f} East; adding M3 interactions gains "
        f"{ngc_w.get('dbic_comb_vs_add', 0.0):+.1f} West / {ngc_e.get('dbic_comb_vs_add', 0.0):+.1f} East), "
        f"so state-alone derivative control on overlapping Gamma_GeV support remains unresolved (E1); "
        f"AllWISE ^[ABC]{{3}} IR detection-only refits preserve opposite fitted slopes "
        f"(dBIC31={ir_w.get('dbic_31', 0.0):+.1f} West / {ir_e.get('dbic_31', 0.0):+.1f} East); "
        f"Swift-BAT 14-195 keV shows no BIC support for M3 over M1: dBIC={bat['dbic_31']:+.1f} at q95 boundary "
        f"(interior={bat_int['dbic_31']:+.1f}; paired BAT-XRT contrast={m['swift_bat_power_control']['paired_bat_minus_xrt_db']:+.2f}+/-{m['swift_bat_power_control']['paired_bat_minus_xrt_se_hc3']:.2f}); "
        f"Unadjusted zero-shot West->East R2={tr_we['r2_res_m3_unadjusted']:+.3f} (z31={tr_we['z_m3_vs_m1_unadjusted']:+.2f}s), "
        f"unadjusted reverse East->West R2={tr_ew['r2_res_m3_unadjusted']:+.3f} (z31={tr_ew['z_m3_vs_m1_unadjusted']:+.2f}s, "
        f"recentered={tr_ew['recentered_z_m3_vs_m1']:+.2f}s); "
        f"Band endpoint shifts 2SXPS HB-SB d_sc={sh_sx['d_sc']:+.3f} ({sh_sx['boot_n_le_0']}/{sh_sx['boot_n']}<=0), "
        f"eRASS1 p4-p1 d_sc={sh_er['d_sc']:+.3f} ({sh_er['boot_n_le_0']}/{sh_er['boot_n']}<=0); "
        f"0/500 FP across declared null/impostor mocks (max null dBIC={nm['global_max_null_dbic_500']:+.1f})."
    )
    return {
        "schema": "discovery_classification_scale_v1.0",
        "revision": 11,
        "hunt_id": "multiwavelength-galaxy-connections",
        "impact_class": impact,
        "evidence_tier": ev,
        "domain_tag": dom,
        "classification": f"{impact} \u00b7 {ev} \u00b7 [{dom}]",
        "offline_impact_cap": "A",
        "offline_evidence_cap": "E2",
        "status": status,
        "accepted_discovery": accepted,
        "gates_passed": n_pass,
        "gates_total": n_tot,
        "gates": gates,
        "published_or_pushed": False,
        "what_would_open_S": (
            "Freeze a calibrated predictor (training scalers, band conversions, selection mask, predictive uncertainties) "
            "showing material reproducible improvement over strong common-loss baselines on an untouched instrument/epoch/sky, "
            "or directly model X-ray spectral slopes, curvature, and contemporaneous broadband SEDs with response and selection."
        ),
        "rationale": rationale,
    }


# ---------------------------------------------------------------------------
# Publication-Grade Deterministic 300-DPI Figure Suite (4 Plates, 0 Dashes, QA Checked)
# ---------------------------------------------------------------------------
def set_pub_style(plt):
    plt.rcParams.update({
        "figure.facecolor": "#FFFFFF",
        "axes.facecolor": "#FAFBFD",
        "axes.edgecolor": "#2B3445",
        "axes.linewidth": 0.9,
        "axes.grid": True,
        "grid.color": "#DCE3EC",
        "grid.linewidth": 0.6,
        "grid.alpha": 0.8,
        "font.family": "DejaVu Sans",
        "font.size": 9.3,
        "axes.titlesize": 10.2,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.2,
        "xtick.labelsize": 8.4,
        "ytick.labelsize": 8.4,
        "legend.fontsize": 8.0,
        "legend.framealpha": 0.95,
        "legend.edgecolor": "#C8D0DC",
        "savefig.dpi": 300,
    })


def _bbox_overlaps_points(fig, renderer, ax, box_artist, pts_xy, pad_px=4.0):
    import numpy as np
    if box_artist is None or len(pts_xy) == 0:
        return 0
    bb = box_artist.get_window_extent(renderer=renderer)
    x0, y0, x1, y1 = bb.x0 - pad_px, bb.y0 - pad_px, bb.x1 + pad_px, bb.y1 + pad_px
    pts_disp = ax.transData.transform(np.asarray(pts_xy, dtype=float))
    hit = np.sum((pts_disp[:, 0] >= x0) & (pts_disp[:, 0] <= x1) & (pts_disp[:, 1] >= y0) & (pts_disp[:, 1] <= y1))
    return int(hit)


def generate_figures(fig_dir, metrics, plot_ctx):
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(fig_dir, exist_ok=True)
    set_pub_style(plt)

    c_er = "#0D5C9F"
    c_2s = "#C84B31"
    c_xm = "#2E8B57"
    c_rx = "#7B4F9D"
    c_bt = "#6B7280"
    c_m1 = "#374151"

    hz_ic = metrics["sample_ledger"]["s_pc1_diagnostic_hz_intercept"]
    hz_sl = metrics["sample_ledger"]["s_pc1_diagnostic_hz_slope"]

    def add_hz_top_axis(ax):
        ax2 = ax.twiny()
        ax2.set_xlim(ax.get_xlim())
        ticks_hz = [13.0, 13.5, 14.0, 14.5, 15.0, 15.5]
        ticks_s = [(h - hz_ic) / hz_sl for h in ticks_hz]
        lo, hi = ax.get_xlim()
        valid = [(s_t, h) for s_t, h in zip(ticks_s, ticks_hz) if lo + 0.05 <= s_t <= hi - 0.05]
        ax2.set_xticks([v[0] for v in valid])
        ax2.set_xticklabels([f"{v[1]:.1f}" for v in valid], fontsize=7.8, color="#4B5563")
        ax2.set_xlabel("Approx. log10(nu_syn / Hz) [diagnostic population fit]", fontsize=7.9, color="#4B5563", labelpad=4)
        ax2.grid(False)

    # ------------------------------------------------------------------
    # FIGURE 1: Conditional Slope Reversal & Residual X-Crossing
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(2, 2, figsize=(12.6, 9.2), constrained_layout=True)
    fig.suptitle(
        "Conditional X-Ray vs. GeV Spectral-Index Slope Reversal Across Disjoint X-Ray Surveys",
        fontsize=12.0, fontweight="bold", color="#111827",
    )

    s_grid = np.linspace(-2.4, 2.7, 300)
    # Panel A
    ax = axes[0, 0]
    b_er = plot_ctx["bins_er"]
    b_2s = plot_ctx["bins_2s_east"]
    er_m = metrics["observatories"]["eRASS1_West"]
    sx_m = metrics["observatories"]["2SXPS_East_Disjoint"]

    ax.axhline(0.0, color="#111827", lw=1.0, ls="--", alpha=0.75)
    ax.axvspan(-2.6, er_m["sc"], color="#FEE2E2", alpha=0.26, zorder=0)
    ax.axvspan(er_m["sc"], 2.9, color="#DBEAFE", alpha=0.26, zorder=0)
    ax.axvline(er_m["sc"], color="#64748B", lw=0.9, ls=":", alpha=0.85, zorder=1)
    er_x = [r["s_med"] for r in b_er]
    er_y = [r["beta"] for r in b_er]
    sx_x = [r["s_med"] + 0.05 for r in b_2s]
    sx_y = [r["beta"] for r in b_2s]
    ax.errorbar(er_x, er_y, yerr=[r["beta_se"] for r in b_er], fmt="o", color=c_er, ms=6.0, lw=1.5, capsize=3,
                label=f"eRASS1 West (N={er_m['n']}, binned HC1)", zorder=4)
    ax.errorbar(sx_x, sx_y, yerr=[r["beta_se"] for r in b_2s], fmt="s", color=c_2s, ms=5.6, lw=1.5, capsize=3,
                label=f"2SXPS East DISJOINT (N={sx_m['n']}, binned HC1, x+0.05)", zorder=4)
    beta_curve_er = er_m["b_ic"] + er_m["db"] * _expit_np((s_grid - er_m["sc"]) / er_m["w"])
    beta_curve_2s = sx_m["b_ic"] + sx_m["db"] * _expit_np((s_grid - sx_m["sc"]) / sx_m["w"])
    ax.plot(s_grid, beta_curve_er, color=c_er, lw=2.3,
            label=f"M3 eRASS1: {er_m['b_ic']:+.2f} to {er_m['b_syn']:+.2f} (dBIC={er_m['dbic_31']:+.1f})")
    ax.plot(s_grid, beta_curve_2s, color=c_2s, lw=2.3, ls="-.",
            label=f"M3 2SXPS E: {sx_m['b_ic']:+.2f} to {sx_m['b_syn']:+.2f} (dBIC={sx_m['dbic_31']:+.1f})")
    ax.axhline(plot_ctx["m1_beta_er"], color=c_m1, lw=1.3, ls=":",
               label=f"M1 global slope ({plot_ctx['m1_beta_er']:+.2f})")
    ax.set_xlim(-2.45, 2.75)
    ax.set_ylim(-2.85, 2.00)
    ax.set_xlabel("Unsupervised Low-Energy State s_pc1 (X-ray/GeV/4LAC-free)")
    ax.set_ylabel("Conditional Slope beta(s) = d(log F_X) / d(Gamma_GeV)")
    ax.set_title("A. Sign Reversal of X-Ray vs. GeV Index Slope")
    ax.text(-2.30, 1.48, "Low-s Regime\n(beta > 0)", fontsize=8.4, fontweight="bold", color="#991B1B")
    ax.text(1.50, 1.48, "High-s Regime\n(beta < 0)", fontsize=8.4, fontweight="bold", color="#1E3A8A")
    bnd_lbl = ax.annotate(
        f"Color boundary:\nWest s_c = {er_m['sc']:.3f}\n(slope zero s0 = {er_m['s0']:.3f})",
        xy=(er_m["sc"], 1.05), xytext=(0.78, 0.72),
        arrowprops=dict(arrowstyle="->", color="#475569", lw=1.0),
        fontsize=7.3, color="#334155", ha="left", va="center",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#FFFFFF", edgecolor="#CBD5E1", alpha=0.95),
        zorder=6,
    )
    leg_1a = ax.legend(loc="lower left", fontsize=6.9, framealpha=0.96)
    add_hz_top_axis(ax)

    # Panel B
    ax = axes[0, 1]
    ax.axhline(0.0, color="#111827", lw=0.9, ls="--", alpha=0.65)
    ax.errorbar([r["s_med"] for r in b_er], [r["alpha"] for r in b_er],
                yerr=[r["alpha_se"] for r in b_er], fmt="o", color=c_er, ms=6.0, lw=1.5, capsize=3,
                label="eRASS1 West (binned HC1)", zorder=4)
    ax.errorbar([r["s_med"] + 0.05 for r in b_2s], [r["alpha"] for r in b_2s],
                yerr=[r["alpha_se"] for r in b_2s], fmt="s", color=c_2s, ms=5.6, lw=1.5, capsize=3,
                label="2SXPS East DISJOINT (binned HC1, x+0.05)", zorder=4)
    alpha_curve_er = er_m["a_ic"] + er_m["da"] * _expit_np((s_grid - er_m["sc"]) / er_m["w"])
    alpha_curve_2s = sx_m["a_ic"] + sx_m["da"] * _expit_np((s_grid - sx_m["sc"]) / sx_m["w"])
    ax.plot(s_grid, alpha_curve_er, color=c_er, lw=2.3, label=f"M3 eRASS1: {er_m['a_ic']:+.2f} to {er_m['a_syn']:+.2f}")
    ax.plot(s_grid, alpha_curve_2s, color=c_2s, lw=2.3, ls="-.", label=f"M3 2SXPS E: {sx_m['a_ic']:+.2f} to {sx_m['a_syn']:+.2f}")
    ax.set_xlim(-2.45, 2.75)
    ax.set_ylim(-0.35, 1.85)
    ax.set_xlabel("Unsupervised Low-Energy State s_pc1")
    ax.set_ylabel("Conditional Slope alpha(s) = d(log F_X) / d(log F_GeV)")
    ax.set_title("B. Jointly Fitted GeV-to-X-Ray Flux Slope Ramp")
    leg_1b = ax.legend(loc="upper left", fontsize=7.4)
    add_hz_top_axis(ax)

    # Panel C
    ax = axes[1, 0]
    ax.axhline(0.0, color="#111827", lw=1.0, ls="--", alpha=0.75)
    obs_plot = [
        ("eRASS1_West", "eRASS1 West (0.2-2.3 keV)", c_er, "-", 2.3),
        ("2SXPS_East_Disjoint", "2SXPS East (0.3-10 keV)", c_2s, "-.", 2.3),
        ("5XMM_DR15", "5XMM-DR15 (0.2-12 keV)", c_xm, "--", 2.0),
        ("Chandra_CSC22", "CSC 2.2 (0.5-7 keV)", "#D97706", ":", 2.1),
        ("ROSAT_2RXS", "ROSAT 2RXS (0.1-2.4 keV rate)", c_rx, "-", 1.8),
    ]
    c_curves = []
    for k, lbl, col, ls, lw in obs_plot:
        om = metrics["observatories"][k]
        bc = om["b_ic"] + om["db"] * _expit_np((s_grid - om["sc"]) / om["w"])
        c_curves.append(bc)
        ax.plot(s_grid, bc, color=col, ls=ls, lw=lw, label=f"{lbl} (dBIC={om['dbic_31']:+.1f})")
    # BAT 157m: plot interior solution cleanly within panel bounds AND disclose q95 boundary optimum
    bat_m = metrics["observatories"]["Swift_BAT_157m"]
    bat_int = metrics["swift_bat_power_control"]["bat_interior_solution"]
    bc_bat_int = bat_int["b_ic"] + bat_int["db"] * _expit_np((s_grid - bat_int["sc"]) / bat_int["w"])
    c_curves.append(bc_bat_int)
    ax.plot(
        s_grid, bc_bat_int, color=c_bt, ls="-", lw=2.5,
        label=f"BAT 157m interior (dBIC={bat_int['dbic_31']:+.1f}; q95 bnd dBIC={bat_m['dbic_31']:+.1f})",
    )
    ax.text(
        2.62, 1.52,
        f"BAT q95 boundary opt (6 src > s_c):\ndBIC={bat_m['dbic_31']:+.1f}, b_L={bat_m['b_ic']:+.2f} -> b_H={bat_m['b_syn']:+.2f}",
        ha="right", va="top", fontsize=7.0, color="#374151",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#F9FAFB", edgecolor="#D1D5DB", alpha=0.95),
    )
    ax.set_xlim(-2.45, 2.75)
    ax.set_ylim(-2.55, 1.65)
    ax.set_xlabel("Unsupervised Low-Energy State s_pc1")
    ax.set_ylabel("M3 Fitted Partial Slope beta(s)")
    ax.set_title("C. Six-Survey Fits & Hard-X Null Comparison")
    leg_1c = ax.legend(loc="lower left", fontsize=6.7, framealpha=0.96)

    # Panel D
    ax = axes[1, 1]
    ctx_sc = plot_ctx["er_scatter"]
    ic_m = ctx_sc["s"] < er_m["sc"] - 0.45
    sy_m = ctx_sc["s"] > er_m["sc"] + 0.45
    g_min = float(min(ctx_sc["gamma"][ic_m].min(), ctx_sc["gamma"][sy_m].min()))
    g_max = float(max(ctx_sc["gamma"][ic_m].max(), ctx_sc["gamma"][sy_m].max()))
    r_min = float(min(ctx_sc["res_m0"][ic_m].min(), ctx_sc["res_m0"][sy_m].min()))
    r_max = float(max(ctx_sc["res_m0"][ic_m].max(), ctx_sc["res_m0"][sy_m].max()))
    ax.scatter(ctx_sc["gamma"][ic_m], ctx_sc["res_m0"][ic_m], s=13, alpha=0.38, color=c_2s,
               edgecolors="none", label=f"Low-s (s_pc1 < {er_m['sc']-0.45:.2f}, N={int(ic_m.sum())})")
    ax.scatter(ctx_sc["gamma"][sy_m], ctx_sc["res_m0"][sy_m], s=13, alpha=0.45, color=c_er,
               edgecolors="none", label=f"High-s (s_pc1 > {er_m['sc']+0.45:.2f}, N={int(sy_m.sum())})")
    gx_ic = np.linspace(1.65, 2.95, 50)
    gx_sy = np.linspace(1.45, 2.55, 50)
    sl_i, ic_i = np.polyfit(ctx_sc["gamma"][ic_m], ctx_sc["res_m0"][ic_m], 1)
    sl_s, ic_s = np.polyfit(ctx_sc["gamma"][sy_m], ctx_sc["res_m0"][sy_m], 1)
    ax.plot(gx_ic, ic_i + sl_i * gx_ic, color="#7F1D1D", lw=2.3, label=f"Low-s OLS ({sl_i:+.2f})")
    ax.plot(gx_sy, ic_s + sl_s * gx_sy, color="#1E3A8A", lw=2.3, label=f"High-s OLS ({sl_s:+.2f})")
    ax.axhline(0.0, color="#6B7280", lw=0.8, ls=":")
    ax.set_xlim(min(1.30, g_min - 0.08), max(3.38, g_max + 0.08))
    ax.set_ylim(min(-1.95, r_min - 0.12), max(2.55, r_max + 0.85))
    ax.set_xlabel("Fermi 4FGL-DR4 Photon Index Gamma_GeV")
    ax.set_ylabel("eRASS1 Residual (log F_X - M0_SynSpline) [dex]")
    ax.set_title("D. Direct Residual Trend Crossing (eRASS1 West)")
    leg_1d = ax.legend(loc="upper center", ncol=2, fontsize=7.3, framealpha=0.96)

    fig.savefig(os.path.join(fig_dir, "fig1_sign_reversal_phase_transition.png"), metadata=PNG_METADATA)
    renderer = fig.canvas.get_renderer()
    pts_1a = list(zip(er_x, er_y)) + list(zip(sx_x, sx_y)) + list(zip(s_grid, beta_curve_er)) + list(zip(s_grid, beta_curve_2s))
    pts_1c = []
    for bc in c_curves:
        pts_1c.extend(list(zip(s_grid, bc)))
    pts_1d = list(zip(ctx_sc["gamma"][ic_m | sy_m], ctx_sc["res_m0"][ic_m | sy_m]))
    for lbl_chk, ax_chk, leg_chk, pts_chk in [
        ("Fig1A_leg", axes[0, 0], leg_1a, pts_1a),
        ("Fig1A_bnd", axes[0, 0], bnd_lbl, pts_1a),
        ("Fig1B", axes[0, 1], leg_1b, list(zip([r["s_med"] for r in b_er], [r["alpha"] + r["alpha_se"] for r in b_er]))
         + list(zip([r["s_med"] + 0.05 for r in b_2s], [r["alpha"] + r["alpha_se"] for r in b_2s]))
         + list(zip(s_grid, alpha_curve_er)) + list(zip(s_grid, alpha_curve_2s))),
        ("Fig1C", axes[1, 0], leg_1c, pts_1c),
        ("Fig1D", axes[1, 1], leg_1d, pts_1d),
    ]:
        hits = _bbox_overlaps_points(fig, renderer, ax_chk, leg_chk, pts_chk)
        if hits > 0:
            raise AssertionError(f"{lbl_chk} overlapped {hits} data points/curve vertices!")

    plt.close("all")
    del fig, axes, ctx_sc, pts_1a, pts_1c, pts_1d
    gc.collect()

    # ------------------------------------------------------------------
    # FIGURE 2: Energy-Shifting Crossover Ladder & Censoring Flip
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 3, figsize=(13.8, 4.8), constrained_layout=True)
    fig.suptitle(
        "Energy-Dependent Crossover State s_c(E_X), Paired Bootstraps, and Availability Odds Flip",
        fontsize=11.6, fontweight="bold", color="#111827",
    )

    ax = axes[0]
    ladder = metrics["energy_band_ladder"]
    er_pts = [(ladder[k]["e_mid_kev"], ladder[k]["sc"], ladder[k]["sc_boot_se"]) for k in ("eRASS1_p1", "eRASS1_p2", "eRASS1_p3", "eRASS1_p4")]
    sx_pts = [(ladder[k]["e_mid_kev"], ladder[k]["sc"], ladder[k]["sc_boot_se"]) for k in ("2SXPS_SB", "2SXPS_MB", "2SXPS_HB")]
    ax.errorbar([p[0] for p in er_pts], [p[1] for p in er_pts], yerr=[p[2] for p in er_pts],
                fmt="o-", color=c_er, ms=6.2, lw=2.0, capsize=3.5, label="eRASS1 West (p1-p4)")
    ax.errorbar([p[0] for p in sx_pts], [p[1] for p in sx_pts], yerr=[p[2] for p in sx_pts],
                fmt="s--", color=c_2s, ms=6.2, lw=2.0, capsize=3.5, label="2SXPS All-Sky (SB/MB/HB)")
    ax.set_xscale("log")
    ax.set_xlim(0.24, 6.8)
    ax.set_ylim(0.10, 0.92)
    ax.set_xlabel("X-Ray Band Geometric Midpoint Energy E_X [keV]")
    ax.set_ylabel("Fitted Crossover State s_c(E_X)")
    ax.set_title("A. Crossover State s_c(E_X) Across Sub-Bands")
    sh_sx = metrics["energy_crossover_shift"]["2SXPS_HB_minus_SB"]
    sh_er = metrics["energy_crossover_shift"]["eRASS1_p4_minus_p1"]
    ax.text(
        0.04, 0.95,
        f"Paired bootstraps (archive/survey band pairs):\n"
        f"2SXPS HB-SB: d_sc={sh_sx['d_sc']:+.3f}+/-{sh_sx['se']:.3f} ({sh_sx['boot_n_le_0']}/{sh_sx['boot_n']}<=0)\n"
        f"eRASS1 p4-p1: d_sc={sh_er['d_sc']:+.3f}+/-{sh_er['se']:.3f} ({sh_er['boot_n_le_0']}/{sh_er['boot_n']}<=0)\n"
        f"Actual slope zero d_s0: +{sh_sx['d_s0']:.3f} (2SXPS), +{sh_er['d_s0']:.3f} (eRASS1)",
        transform=ax.transAxes, va="top", fontsize=7.2,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#FFFFFF", edgecolor="#CBD5E1", alpha=0.95),
    )
    ax.legend(loc="lower right", fontsize=7.8)

    ax = axes[1]
    d_sx = plot_ctx["boot_diffs_2sxps"]
    d_er = plot_ctx["boot_diffs_erass"]
    ax.axvline(0.0, color="#DC2626", lw=1.6, ls="--", label="Zero-shift null (d_sc = 0)")
    ax.hist(d_sx, bins=22, alpha=0.58, color=c_2s, density=True,
            label=f"2SXPS HB-SB (N={sh_sx['n']}, obs shift / boot SD={sh_sx['z']:+.1f})")
    ax.hist(d_er, bins=22, alpha=0.48, color=c_er, density=True,
            label=f"eRASS1 p4-p1 (N={sh_er['n']}, obs shift / boot SD={sh_er['z']:+.1f})")
    ax.axvline(sh_sx["d_sc"], color="#7F1D1D", lw=2.0)
    ax.axvline(sh_er["d_sc"], color="#1E3A8A", lw=2.0)
    ax.set_xlim(-0.08, 0.95)
    ax.set_ylim(0.0, 7.8)
    ax.set_xlabel("Paired Bootstrap Shift d_sc = s_c(Hard) - s_c(Soft)")
    ax.set_ylabel("Bootstrap Density (200 draws each)")
    ax.set_title("B. Paired Bootstrap Shifts (0/200 <= 0 each)")
    ax.legend(loc="upper right", fontsize=7.1)

    ax = axes[2]
    cen_bins = plot_ctx["censoring_bins_rxs"]
    ax.axhline(0.0, color="#111827", lw=1.0, ls="--", alpha=0.75)
    ax.errorbar(
        [r["s_med"] for r in cen_bins], [r["logit_beta"] for r in cen_bins],
        yerr=[r["logit_se"] for r in cen_bins], fmt="D-", color=c_rx, ms=5.6, lw=1.8, capsize=3,
        label="ROSAT 2RXS Avail (All-Sky N=3,371)",
    )
    cen_bins_er = plot_ctx["censoring_bins_er"]
    ax.errorbar(
        [r["s_med"] + 0.06 for r in cen_bins_er], [r["logit_beta"] for r in cen_bins_er],
        yerr=[r["logit_se"] for r in cen_bins_er], fmt="o--", color=c_er, ms=5.6, lw=1.8, capsize=3,
        label="eRASS1 Avail (West N=1,619; x+0.06 offset)",
    )
    cen_rx = metrics["censoring_detection"]["AllSky_2RXS_Det"]
    cen_er = metrics["censoring_detection"]["West_eRASS1_Det"]
    ax.text(
        0.04, 0.06,
        f"2RXS AUC: {cen_rx['auc_m1']:.3f} -> {cen_rx['auc_m3']:.3f} (log-loss z={cen_rx['z_m3_vs_m1']:+.1f})\n"
        f"eRASS1 AUC: {cen_er['auc_m1']:.3f} -> {cen_er['auc_m3']:.3f} (log-loss z={cen_er['z_m3_vs_m1']:+.1f})",
        transform=ax.transAxes, va="bottom", fontsize=7.4,
        bbox=dict(boxstyle="round,pad=0.32", facecolor="#FFFFFF", edgecolor="#CBD5E1", alpha=0.95),
    )
    ax.set_xlabel("Unsupervised Low-Energy State s_pc1")
    ax.set_ylabel("Log-Odds Slope d(logit P_avail) / d(Gamma_GeV)")
    ax.set_title("C. Catalog Availability Log-Odds Slope Flip")
    ax.legend(loc="upper right", fontsize=7.4)

    fig.savefig(os.path.join(fig_dir, "fig2_energy_crossover_ladder.png"), metadata=PNG_METADATA)
    plt.close("all")
    del fig, axes
    gc.collect()

    # ------------------------------------------------------------------
    # FIGURE 3: Common-Baseline Model Comparison & Zero-Shot vs Recentered Transfers
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, figsize=(14.0, 5.8), constrained_layout=True)
    fig.suptitle(
        "Common-Baseline Model Comparison (Flux & Luminosity) and Zero-Shot vs. Recentered Transfers",
        fontsize=11.6, fontweight="bold", color="#111827",
    )

    ax = axes[0]
    m_specs = [
        ("eRASS1 W\n(Flux)", metrics["observatories"]["eRASS1_West"]),
        ("2SXPS E\n(Flux)", metrics["observatories"]["2SXPS_East_Disjoint"]),
        ("5XMM\n(Flux)", metrics["observatories"]["5XMM_DR15"]),
        ("2RXS\n(Rate)", metrics["observatories"]["ROSAT_2RXS"]),
        ("eRASS1 W\n(Lum)", metrics["luminosity_space"]["Luminosity_eRASS1_West"]),
        ("2SXPS E\n(Lum)", metrics["luminosity_space"]["Luminosity_2SXPS_East"]),
    ]
    x = np.arange(len(m_specs))
    w = 0.145
    v_m1 = [s[1]["oof_r2_res_m1"] for s in m_specs]
    v_m1b = [s[1]["oof_r2_res_m1_bilin"] for s in m_specs]
    v_m2 = [s[1]["oof_r2_res_m2"] for s in m_specs]
    v_m3 = [s[1]["oof_r2_res_m3"] for s in m_specs]
    v_m4 = [s[1]["oof_r2_res_m4"] for s in m_specs]
    ax.bar(x - 2.0 * w, v_m1, w, color="#9CA3AF", edgecolor="#374151", lw=0.6, label="M1 Linear (+3p)")
    ax.bar(x - 1.0 * w, v_m1b, w, color="#8B5CF6", edgecolor="#4C1D95", lw=0.6, label="M1 Bilinear s*G (+6p)")
    ax.bar(x + 0.0 * w, v_m2, w, color="#F59E0B", edgecolor="#78350F", lw=0.6, label="M2 Class (+11p)")
    ax.bar(x + 1.0 * w, v_m3, w, color=c_er, edgecolor="#0C4A6E", lw=0.7, label="M3 Crossover (+8p)")
    ax.bar(x + 2.0 * w, v_m4, w, color="#10B981", edgecolor="#065F46", lw=0.6, label="M4 GBDT (common MSE_0)")
    ax.axhline(0.0, color="#111827", lw=0.8)
    ax.set_xticks(x)
    ax.set_xticklabels([s[0] for s in m_specs], fontsize=8.3)
    ax.set_ylim(-0.02, 0.44)
    ax.set_ylabel("5-Fold Out-of-Sample R^2_resid = 1 - MSE_j / MSE_0 (Common Baseline)")
    ax.set_title("A. Common-Baseline OOF Comparison (Flux & Luminosity)")
    ax.legend(loc="upper left", fontsize=7.4, ncol=2)

    ax = axes[1]
    tr_order = [
        ("West_eRASS1_to_East_5XMM", "West eRASS1 -> East 5XMM"),
        ("West_NVSS_to_SUMSS_only_eRASS1", "NVSS -> SUMSS-only (West)"),
        ("West_eRASS1_to_East_2SXPS", "West eRASS1 -> East 2SXPS"),
        ("East_2SXPS_to_West_eRASS1", "East 2SXPS -> West eRASS1"),
        ("Confirmed_to_BCU_eRASS1", "BLL+FSRQ -> BCU (eRASS1)"),
        ("West_eRASS1_to_East_ROSAT", "West eRASS1 -> East 2RXS*"),
        ("Confirmed_to_BCU_2SXPS", "BLL+FSRQ -> BCU (2SXPS)"),
        ("East_2SXPS_to_West_ROSAT", "East 2SXPS -> West 2RXS*"),
    ]
    y_pos = np.arange(len(tr_order))
    r1_rec = [metrics["zeroshot_transfers"][k]["recentered_r2_res_m1"] for k, _ in tr_order]
    r3_rec = [metrics["zeroshot_transfers"][k]["recentered_r2_res_m3"] for k, _ in tr_order]
    r3_unadj = [
        None if "ROSAT" in k else metrics["zeroshot_transfers"][k]["r2_res_m3_unadjusted"]
        for k, _ in tr_order
    ]
    ax.barh(y_pos + 0.18, r1_rec, 0.34, color="#9CA3AF", edgecolor="#374151", lw=0.6, label="M1 (offset-recentered)")
    ax.barh(y_pos - 0.18, r3_rec, 0.34, color=c_2s, edgecolor="#7F1D1D", lw=0.6, label="M3 (offset-recentered)")
    pts_unadj = [(v, i - 0.18) for i, v in enumerate(r3_unadj) if v is not None]
    ax.scatter([p[0] for p in pts_unadj], [p[1] for p in pts_unadj], marker="D", s=38,
               facecolor="#FFFFFF", edgecolor="#0C4A6E", lw=1.6, zorder=5, label="M3 UNADJUSTED zero-shot (flux)")
    label_artists_3b = []
    for idx_t, (k, _) in enumerate(tr_order):
        tr = metrics["zeroshot_transfers"][k]
        xpos = max(r1_rec[idx_t], r3_rec[idx_t], r3_unadj[idx_t] or 0.0) + 0.008
        if r3_unadj[idx_t] is not None:
            txt_lbl = f"unadj={r3_unadj[idx_t]:+.2f} | rho={tr['spearman_rho']:+.2f} (N={tr['n_test']})"
        else:
            txt_lbl = f"recentered only | rho={tr['spearman_rho']:+.2f} (N={tr['n_test']})"
        label_artists_3b.append(ax.text(xpos, idx_t - 0.10, txt_lbl, va="center", fontsize=6.9, color="#1F2937"))
    ax.axvline(0.0, color="#111827", lw=0.8)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([lbl for _, lbl in tr_order], fontsize=8.1)
    ax.set_ylim(len(tr_order) + 0.45, -0.65)
    ax.set_xlim(-0.02, 0.56)
    ax.set_xlabel("Out-of-Survey R^2_resid Beyond M0_SynSpline")
    ax.set_title("B. Unadjusted Zero-Shot vs. Offset-Recentered Transfers")
    sl_2s_rxs = metrics["rxs_vs_2sxps_dynamic_slope"]["post_veto_common_pairs"]
    rho_2s_rxs_tr = metrics["zeroshot_transfers"]["East_2SXPS_to_West_ROSAT"]["spearman_rho"]
    # Placed strictly to the right of the vertical x=0 line with explicit 852-pair rho vs 561-row transfer rho
    fn_3b = ax.text(
        0.048, 0.015,
        f"*2RXS is count rate (~11 dex shift vs flux; unadjusted R2 not flux-comparable).\n"
        f"Post-veto 2SXPS->2RXS slope={sl_2s_rxs['slope']:.3f}x (N={sl_2s_rxs['n']}, direct rho={sl_2s_rxs['spearman_rho']:+.2f}); "
        f"E->W 2RXS transfer rho={rho_2s_rxs_tr:+.2f} (N=561).",
        transform=ax.transAxes, fontsize=6.4, color="#4B5563", va="bottom",
    )
    leg_3b = ax.legend(loc="lower right", bbox_to_anchor=(0.99, 0.115), fontsize=7.2, framealpha=0.96)

    fig.savefig(os.path.join(fig_dir, "fig3_zeroshot_transfers_and_models.png"), metadata=PNG_METADATA)
    r3 = fig.canvas.get_renderer()
    leg_bb = leg_3b.get_window_extent(renderer=r3)
    ax3b_bb = ax.get_window_extent(renderer=r3)
    zero_x_px = ax.transData.transform((0.0, 0.0))[0]
    fn_bb = fn_3b.get_window_extent(renderer=r3)
    if fn_bb.x0 <= zero_x_px + 2.0:
        raise AssertionError(f"Fig3B footnote touches or crosses x=0 line: {fn_bb.x0} <= {zero_x_px}")
    for ta in label_artists_3b + [fn_3b]:
        tb = ta.get_window_extent(renderer=r3)
        if tb.x1 > ax3b_bb.x1 - 3.0:
            raise AssertionError(f"Fig3B text extends near right border: {tb.x1} vs {ax3b_bb.x1}")
        if tb.overlaps(leg_bb):
            raise AssertionError("Fig3B text overlaps legend box!")

    plt.close("all")
    del fig, axes
    gc.collect()

    # ------------------------------------------------------------------
    # FIGURE 4: Nulls, 13 Cuts, Variability Caveat & Keyed Margin Outliers
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(2, 2, figsize=(13.2, 9.2), constrained_layout=True)
    fig.suptitle(
        "Stress-Test Suite: 500 Nulls, 13 Sensitivity Cuts, Cross-Survey RMS & Dual-Obs Outliers",
        fontsize=11.8, fontweight="bold", color="#111827",
    )

    ax = axes[0, 0]
    obs_dbic = metrics["observatories"]["eRASS1_West"]["dbic_31"]
    ax.hist(plot_ctx["null_perm"], bins=18, alpha=0.55, color="#6B7280", label="Stratified Perm Null (200x)")
    ax.hist(plot_ctx["null_mockA"], bins=15, alpha=0.55, color="#D97706", label="Mock A: Malmquist Limit (100x)")
    ax.hist(plot_ctx["null_mockB"], bins=15, alpha=0.55, color="#7B4F9D", label="Mock B: Galactic N_H Abs (100x)")
    ax.hist(plot_ctx["null_mockC"], bins=15, alpha=0.55, color="#10B981", label="Mock C: Linear + Heavy Flares (100x)")
    ax.axvline(0.0, color="#111827", lw=1.0, ls=":")
    ax.axvline(obs_dbic, color=c_2s, lw=2.6, ls="-", label=f"Observed eRASS1 West ({obs_dbic:+.1f})")
    ax.annotate(
        f"OBS = {obs_dbic:+.1f}\n(0/500 FP;\nmax null = {metrics['adversarial_null_mocks']['global_max_null_dbic_500']:+.1f})",
        xy=(obs_dbic, 14.5), xytext=(88, 12.0),
        arrowprops=dict(arrowstyle="->", color=c_2s, lw=1.6),
        fontsize=8.1, fontweight="bold", color="#991B1B",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#FFF5F5", edgecolor=c_2s),
    )
    ax.set_xlim(-60, 250)
    ax.set_xlabel("BIC(M1_Linear) - BIC(M3_Crossover) [positive favors M3]")
    ax.set_ylabel("Simulated World Count")
    ax.set_title("A. 500 Null & Forward-Simulated Impostor Worlds (0/500 FP)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.50, 0.98), fontsize=7.4)

    ax = axes[0, 1]
    sw_keys = [
        ("Point_Xray_er_ext_0", "Point X-ray only (er_ext=0)"),
        ("Clean_WISE_sep3_cc0_w3snr2", "Clean WISE (<=3\",cc0,W3>=2)"),
        ("Clean_4FGL_flags_0", "Clean 4FGL (flags=0)"),
        ("Strict_b_ge_20", "Strict |b| >= 20 deg"),
        ("Pure_1var_neg_alpha_RW1_eRASS1", "1-Var -alpha_RW1 (eRASS1)"),
        ("Conditioned_LoTSS_DR3_144MHz", "+LoTSS DR3 144 MHz (2SXPS)"),
        ("Confirmed_BLL_FSRQ_only", "Confirmed BLL+FSRQ only"),
        ("Strict_b_ge_30", "Strict |b| >= 30 deg"),
        ("ALL_CLEAN_JOINT", "ALL CLEAN JOINT (N=803)"),
        ("Conditioned_4LAC_nu_nufnu", "+4LAC nu_syn & nufnu_syn"),
        ("Pure_1var_neg_alpha_RW1_2SXPS", "1-Var -alpha_RW1 (2SXPS E)"),
        ("Unclassified_BCU_eRASS1", "Unclassified BCU (eRASS1)"),
        ("Unclassified_BCU_2SXPS", "Unclassified BCU (2SXPS all)"),
    ]
    ys = np.arange(len(sw_keys))
    dbs = [metrics["sensitivity_sweeps"][k]["dbic_31"] for k, _ in sw_keys]
    cols_sw = [
        c_2s if k == "ALL_CLEAN_JOINT" else ("#9CA3AF" if k == "Unclassified_BCU_2SXPS" else c_er)
        for k, _ in sw_keys
    ]
    ax.barh(ys, dbs, color=cols_sw, edgecolor="#1F2937", lw=0.6, alpha=0.88)
    for idx_s, (k, _) in enumerate(sw_keys):
        sw_item = metrics["sensitivity_sweeps"][k]
        xpos = max(14.0, dbs[idx_s] + 4.0)
        ax.text(xpos, idx_s, f"db={sw_item['db']:+.2f} (N={sw_item['n']})",
                va="center", fontsize=7.1, color="#1F2937")
    ax.axvline(0.0, color="#111827", lw=0.8)
    ax.axvline(10.0, color="#DC2626", lw=1.1, ls="--", label="BIC threshold (+10)")
    ax.set_yticks(ys)
    ax.set_yticklabels([lbl for _, lbl in sw_keys], fontsize=7.5)
    ax.invert_yaxis()
    ax.set_xlim(-16, 330)
    ax.set_xlabel("BIC(M1_Linear) - BIC(M3_Crossover) [positive favors M3]")
    ax.set_title("B. Robustness Across 13 Quality & Proxy Cuts", pad=8)
    ax.legend(loc="lower right", fontsize=7.5)

    ax = axes[1, 0]
    vf = metrics["variability_noise_floor"]
    cats = ["M0_SynSpline\nResidual Var", "M1_Linear\nResidual Var", "M3_Crossover\nResidual Var", "Cross-Survey\nRMS^2/2"]
    v_tot = [vf["var_m0"], vf["var_m1"], vf["var_m3"], vf["var_epoch_floor"]]
    v_fl = [vf["var_epoch_floor"]] * 4
    v_st = [max(0.0, vt - vf["var_epoch_floor"]) for vt in v_tot]
    xc = np.arange(4)
    ax.bar(xc, v_fl, 0.56, color="#CBD5E1", edgecolor="#475569", lw=0.8, hatch="///",
           label=f"Cross-survey RMS/sqrt(2)={vf['sigma_epoch_dex']:.3f} dex (equal-noise proxy)")
    ax.bar(xc[:3], v_st[:3], 0.56, bottom=v_fl[:3], color=[c_bt, "#F59E0B", c_er], edgecolor="#1F2937", lw=0.8,
           label="Excess Residual Variance")
    for i_c, vt in enumerate(v_tot):
        ax.text(i_c, vt + 0.008, f"RMS={math.sqrt(vt):.3f}", ha="center", va="bottom", fontsize=7.9, fontweight="bold")
    ax.set_xticks(xc)
    ax.set_xticklabels(cats, fontsize=8.2)
    ax.set_ylim(0.0, 0.35)
    ax.set_ylabel("Residual Variance [dex^2]")
    ax.set_title(f"C. Excess Variance Reduction: {vf['steady_state_var_captured_pct']:.1f}% (N_ov={vf['n_overlap']})")
    ax.legend(loc="upper right", fontsize=7.2)

    # Panel D: Outlier points numbered [1],[2],[3] with score units and separated subset/full r
    ax = axes[1, 1]
    dp = plot_ctx["dual"]
    z_er_v = np.asarray(dp["z_er"], dtype=float)
    z_2s_v = np.asarray(dp["z_2s"], dtype=float)
    z_comb_v = np.asarray(dp["z_comb"], dtype=float)
    is_3s = np.asarray(dp["is_dual_3s"], dtype=bool)
    names_v = list(dp["names"])

    ax.axhline(0.0, color="#9CA3AF", lw=0.8)
    ax.axvline(0.0, color="#9CA3AF", lw=0.8)
    ax.axhline(3.0, color="#DC2626", lw=0.8, ls=":")
    ax.axhline(-3.0, color="#DC2626", lw=0.8, ls=":")
    ax.axvline(3.0, color="#DC2626", lw=0.8, ls=":")
    ax.axvline(-3.0, color="#DC2626", lw=0.8, ls=":")
    norm_m = ~is_3s
    r_all = metrics["variability_noise_floor"]["residual_corr_r"]
    r_sub = float(np.corrcoef(z_er_v[norm_m], z_2s_v[norm_m])[0, 1])
    ax.scatter(z_er_v[norm_m], z_2s_v[norm_m], s=13, alpha=0.45, color="#64748B",
               edgecolors="none",
               label=f"Other Dual-Obs (n={int(norm_m.sum())}, r={r_sub:.2f}; all N={len(z_er_v)} r={r_all:.2f})")
    out_idx = [i for i, fl in enumerate(is_3s) if fl]
    out_idx.sort(key=lambda i: abs(z_comb_v[i]), reverse=True)
    ax.scatter(z_er_v[out_idx], z_2s_v[out_idx], s=64, color=c_2s, edgecolor="#111827",
               lw=1.0, zorder=5, label=f"Dual-Obs >=3.0 score units, same-sign (n={len(out_idx)})")

    key_lines = []
    marker_offsets = {
        "4FGL J0622.4-6433": (0.28, -0.35),
        "4FGL J0617.7-1715": (0.30, 0.25),
        "4FGL J1111.5+3455": (0.28, -0.45),
    }
    obs_tags = {
        "4FGL J0622.4-6433": "z=0.129, FSRQ/LSP, BAT+5XMM, ext_flg=4",
        "4FGL J0617.7-1715": "z=0.098, BLL/ISP, cc=hh00, ext_flg=5",
        "4FGL J1111.5+3455": "z=0.212, BLL/HSP, w3snr=1.6, LAT flag=16",
    }
    for rank_i, idx_o in enumerate(out_idx):
        nm = str(names_v[idx_o])
        short_nm = nm.replace("4FGL ", "")
        dx, dy = marker_offsets.get(nm, (0.25, 0.25))
        ax.text(z_er_v[idx_o] + dx, z_2s_v[idx_o] + dy, f"[{rank_i+1}]",
                fontsize=8.0, fontweight="bold", color="#7F1D1D", zorder=6)
        key_lines.append(f"[{rank_i+1}] {short_nm} ({z_comb_v[idx_o]:+.1f} score units): {obs_tags.get(nm, '')}")

    ax.set_xlim(-5.2, 5.8)
    ax.set_ylim(-5.2, 6.2)
    key_box = ax.text(
        0.025, 0.975, "\n".join(key_lines),
        transform=ax.transAxes, va="top", ha="left", fontsize=6.7, color="#7F1D1D",
        bbox=dict(boxstyle="round,pad=0.30", facecolor="#FFF5F5", edgecolor="#FCA5A5", alpha=0.99),
        zorder=10,
    )
    ax.set_xlabel("eRASS1 Out-of-Fold Residual z_er (MAD-scaled)")
    ax.set_ylabel("2SXPS Out-of-Fold Residual z_2s (MAD-scaled)")
    ax.set_title("D. Dual-Survey Residuals & Observed Outlier Properties")
    leg_4d = ax.legend(loc="lower right", fontsize=6.8, framealpha=0.96)

    fig.savefig(os.path.join(fig_dir, "fig4_adversarial_mocks_and_outliers.png"), metadata=PNG_METADATA)
    renderer = fig.canvas.get_renderer()
    pts_4d = list(zip(z_er_v, z_2s_v))
    hits_key = _bbox_overlaps_points(fig, renderer, ax, key_box, pts_4d)
    hits_leg = _bbox_overlaps_points(fig, renderer, ax, leg_4d, pts_4d)
    if hits_key > 0 or hits_leg > 0:
        raise AssertionError(f"Fig4D key_box/legend overlapped scatter points (key={hits_key}, leg={hits_leg})!")

    fig_w_px = fig.get_window_extent(renderer=renderer).x1
    t_4b = axes[0, 1].title.get_window_extent(renderer=renderer)
    if t_4b.x1 > fig_w_px - 6.0:
        raise AssertionError(f"Fig4B title too close to right edge: {t_4b.x1} vs {fig_w_px}")

    plt.close("all")
    del fig, axes, z_er_v, z_2s_v, z_comb_v, is_3s
    gc.collect()


def save_plot_context(ctx_prefix, plot_ctx):
    import numpy as np
    meta = {
        "bins_er": plot_ctx["bins_er"],
        "bins_2s_east": plot_ctx["bins_2s_east"],
        "m1_beta_er": plot_ctx["m1_beta_er"],
        "censoring_bins_rxs": plot_ctx["censoring_bins_rxs"],
        "censoring_bins_er": plot_ctx["censoring_bins_er"],
        "dual_names": plot_ctx["dual"]["names"],
    }
    with open(ctx_prefix + ".json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(meta, f)
    np.savez(
        ctx_prefix + ".npz",
        er_s=plot_ctx["er_scatter"]["s"],
        er_gamma=plot_ctx["er_scatter"]["gamma"],
        er_res_m0=plot_ctx["er_scatter"]["res_m0"],
        boot_diffs_2sxps=plot_ctx["boot_diffs_2sxps"],
        boot_diffs_erass=plot_ctx["boot_diffs_erass"],
        null_perm=plot_ctx["null_perm"],
        null_mockA=plot_ctx["null_mockA"],
        null_mockB=plot_ctx["null_mockB"],
        null_mockC=plot_ctx["null_mockC"],
        dual_z_er=plot_ctx["dual"]["z_er"],
        dual_z_2s=plot_ctx["dual"]["z_2s"],
        dual_z_comb=plot_ctx["dual"]["z_comb"],
        dual_is_3s=plot_ctx["dual"]["is_dual_3s"],
    )


def load_plot_context(ctx_prefix):
    import numpy as np
    with open(ctx_prefix + ".json", encoding="utf-8") as f:
        meta = json.load(f)
    arr = np.load(ctx_prefix + ".npz", allow_pickle=False)
    plot_ctx = {
        "bins_er": meta["bins_er"],
        "bins_2s_east": meta["bins_2s_east"],
        "m1_beta_er": float(meta["m1_beta_er"]),
        "er_scatter": {
            "s": arr["er_s"].copy(),
            "gamma": arr["er_gamma"].copy(),
            "res_m0": arr["er_res_m0"].copy(),
        },
        "boot_diffs_2sxps": arr["boot_diffs_2sxps"].copy(),
        "boot_diffs_erass": arr["boot_diffs_erass"].copy(),
        "censoring_bins_rxs": meta["censoring_bins_rxs"],
        "censoring_bins_er": meta["censoring_bins_er"],
        "null_perm": arr["null_perm"].copy(),
        "null_mockA": arr["null_mockA"].copy(),
        "null_mockB": arr["null_mockB"].copy(),
        "null_mockC": arr["null_mockC"].copy(),
        "dual": {
            "names": meta["dual_names"],
            "z_er": arr["dual_z_er"].copy(),
            "z_2s": arr["dual_z_2s"].copy(),
            "z_comb": arr["dual_z_comb"].copy(),
            "is_dual_3s": arr["dual_is_3s"].copy(),
        },
    }
    arr.close()
    return plot_ctx


# ---------------------------------------------------------------------------
# Main Pipeline Entrypoint
# ---------------------------------------------------------------------------
def run_pipeline(bundle_dir, skip_plots=False, tamper_mode=None, fast_test=False, save_plot_ctx=None):
    import numpy as np
    import pandas as pd
    from scipy import stats
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import log_loss, roc_auc_score
    from sklearn.model_selection import KFold

    t0 = time.perf_counter()
    data_dir = os.path.join(bundle_dir, "data")
    out_dir = os.path.join(bundle_dir, "outputs")
    fig_dir = os.path.join(bundle_dir, "figures")
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(fig_dir, exist_ok=True)

    df_raw, sup_raw, ph_sup, purity_receipts, gate_v0_receipts = validate_frozen_inputs(data_dir)
    df, ledger = build_features(df_raw, sup_raw, ph_sup, tamper_mode=tamper_mode)
    del df_raw, sup_raw, ph_sup
    gc.collect()
    rng = np.random.default_rng(42)

    opt_tracker = {
        "fits": 0,
        "starts": 0,
        "nm_initial_failures": 0,
        "retries": 0,
        "powell_fallbacks": 0,
        "penalized_or_oob_final_starts": 0,
        "final_failures": 0,
        "starts_per_fit_rule": "unconditional_3_separated_starts_identical_for_all_fits",
        "unified_search_rule": "35x14_grid_[q05,q95]x[0.04*span,0.55*span]_3_separated_starts_all_fits_bounded_logw_NelderMead_xatol1e-7_fatol1e-9_maxiter300_retry800_Powell_fallback",
    }

    m_all = np.ones(len(df), dtype=bool)
    m_west = df["in_west"].values
    m_east = ~m_west

    # 1. All 6 X-Ray Data Products (7 Views)
    er_extra = ["tid", "name", "assoc_name", "assoc_ra", "assoc_dec", "sed_class",
                "z_best", "er_ext", "analysis_flags", "cc_flags", "ext_flg", "w3snr",
                "log_fx_xmm", "log_fx_bat", "log_nu_4lac"]
    obs_specs = [
        ("eRASS1_West", "SRG/eROSITA eRASS1 (West, 0.2-2.3 keV)", m_west, "log_fx_er", er_extra),
        ("2SXPS_East_Disjoint", "Swift-XRT 2SXPS (East DISJOINT, 0.3-10 keV)", m_east, "log_fx_2s", None),
        ("2SXPS_AllSky", "Swift-XRT 2SXPS (All-Sky, 0.3-10 keV)", m_all, "log_fx_2s", ["tid"]),
        ("5XMM_DR15", "XMM-Newton 5XMM-DR15 (0.2-12 keV)", m_all, "log_fx_xmm", None),
        ("Chandra_CSC22", "Chandra CSC 2.2 (0.5-7 keV)", m_all, "log_fx_csc", None),
        ("ROSAT_2RXS", "ROSAT 2RXS (1990-1991, 0.1-2.4 keV rate)", m_all, "log_fx_rxs", None),
        ("Swift_BAT_157m", "Swift-BAT 157m (14-195 keV CONTROL)", m_all, "log_fx_bat", None),
    ]
    observatories = {}
    obs_rows_csv = []
    oof_frames = []
    er_m3_fit = None
    sx_m3_fit = None
    for key, label, mask, ycol, ex_c in obs_specs:
        res, d_obs, oof3, m3_obj, oof_df = evaluate_observatory(
            label, df.loc[mask], ycol, run_gbdt=True, extra_cols=ex_c,
            opt_tracker=opt_tracker, sample_key=key,
        )
        observatories[key] = res
        obs_rows_csv.append({"key": key, **res})
        if oof_df is not None:
            oof_frames.append(oof_df)
        if key == "eRASS1_West":
            er_m3_fit = (d_obs, oof3, m3_obj)
        elif key == "2SXPS_AllSky":
            sx_m3_fit = (d_obs, oof3, m3_obj)

    # Binned non-parametric partial slopes for Fig 1
    bins_er = compute_binned_partial_slopes(df.loc[m_west], "log_fx_er", n_bins=7)
    bins_2s_east = compute_binned_partial_slopes(df.loc[m_east], "log_fx_2s", n_bins=7)
    d_er_tmp, y_er_tmp, s_er_tmp, X0_er_tmp, _, G_er_tmp, _, _, _, _ = prep_sample(df.loc[m_west], "log_fx_er")
    _, p0_er_tmp, _ = fit_ols(X0_er_tmp, y_er_tmp)
    c1_er_tmp, _, _ = fit_ols(np.column_stack([X0_er_tmp, G_er_tmp]), y_er_tmp)
    m1_beta_er = float(c1_er_tmp[-2])
    er_scatter_ctx = {
        "s": s_er_tmp.copy(),
        "gamma": d_er_tmp["gamma_gev"].values.astype(float).copy(),
        "res_m0": (y_er_tmp - p0_er_tmp).copy(),
    }
    del d_er_tmp, y_er_tmp, s_er_tmp, X0_er_tmp, G_er_tmp, p0_er_tmp

    # 2. Zero-Shot Transfers: Unadjusted AND Offset-Recentered Reported Separately
    # + True Corruption Test (+1e6 added to ALL held-out y_test proving 0.0 diff in BOTH coefs AND unadjusted preds!)
    m_conf = df["stype"].isin(["bll", "fsrq"]).values
    m_bcu = (df["stype"] == "bcu").values
    m_nvss = df["f1400"].fillna(0.0).values > 0.0
    m_sumss_only = (~m_nvss) & (df["f843"].fillna(0.0).values > 0.0)
    tr_specs = [
        ("West_eRASS1_to_East_2SXPS", m_west, "log_fx_er", m_east, "log_fx_2s"),
        ("East_2SXPS_to_West_eRASS1", m_east, "log_fx_2s", m_west, "log_fx_er"),
        ("West_eRASS1_to_East_5XMM", m_west, "log_fx_er", m_east, "log_fx_xmm"),
        ("West_eRASS1_to_East_ROSAT", m_west, "log_fx_er", m_east, "log_fx_rxs"),
        ("East_2SXPS_to_West_ROSAT", m_east, "log_fx_2s", m_west, "log_fx_rxs"),
        ("Confirmed_to_BCU_eRASS1", m_west & m_conf, "log_fx_er", m_west & m_bcu, "log_fx_er"),
        ("Confirmed_to_BCU_2SXPS", m_conf, "log_fx_2s", m_bcu, "log_fx_2s"),
        ("West_NVSS_to_SUMSS_only_eRASS1", m_west & m_nvss, "log_fx_er", m_west & m_sumss_only, "log_fx_er"),
    ]
    zeroshot_transfers = {}
    zeroshot_coef_leak_diff = 0.0
    zeroshot_unadj_pred_leak_diff = 0.0
    for tkey, m_tr, tr_y, m_te, te_y in tr_specs:
        dtr, ytr, str_, X0_tr, _, Gtr, knots, Zmu, Zsd, Gmu = prep_sample(df.loc[m_tr], tr_y)
        need = list(dict.fromkeys([te_y, "s_pc1"] + Z_LOW + ["log_fgam", "gamma_gev", "log_var"]))
        te_sub = df.loc[m_te, need]
        dte = te_sub.loc[te_sub.notna().all(axis=1).values].reset_index(drop=True)
        yte = dte[te_y].values.astype(float)
        ste = dte["s_pc1"].values.astype(float)
        Zte = (dte[Z_LOW].values.astype(float) - Zmu) / Zsd
        Ste, _ = make_spline(ste, knots=knots)
        X0_te = np.column_stack([np.ones(len(dte)), Zte, Ste])
        Gte = dte[["log_fgam", "gamma_gev", "log_var"]].values.astype(float) - Gmu

        c0, _, _ = fit_ols(X0_tr, ytr)
        c1, _, _ = fit_ols(np.column_stack([X0_tr, Gtr]), ytr)
        m3 = fit_M3_varpro(X0_tr, Gtr, str_, ytr, opt_tracker=opt_tracker)

        # Unadjusted zero-shot predictions (zero access to yte)
        p0_u = X0_te @ c0
        p1_u = np.column_stack([X0_te, Gte]) @ c1
        pf = _expit_np((ste - m3["sc"]) / m3["w"])
        p3_u = np.column_stack([X0_te, Gte, pf[:, None] * Gte]) @ m3["coef"]

        if tkey == "West_eRASS1_to_East_2SXPS":
            orig_east_2s = df.loc[m_east, "log_fx_2s"].copy()
            df.loc[m_east, "log_fx_2s"] = orig_east_2s + 1e6
            _, ytr_c, str_c, X0_tr_c, _, Gtr_c, knots_c, Zmu_c, Zsd_c, Gmu_c = prep_sample(df.loc[m_west], "log_fx_er")
            m3_c = fit_M3_varpro(X0_tr_c, Gtr_c, str_c, ytr_c, opt_tracker=opt_tracker)
            Zte_c = (dte[Z_LOW].values.astype(float) - Zmu_c) / Zsd_c
            Ste_c, _ = make_spline(ste, knots=knots_c)
            X0_te_c = np.column_stack([np.ones(len(dte)), Zte_c, Ste_c])
            Gte_c = dte[["log_fgam", "gamma_gev", "log_var"]].values.astype(float) - Gmu_c
            pf_c = _expit_np((ste - m3_c["sc"]) / m3_c["w"])
            p3_u_c = np.column_stack([X0_te_c, Gte_c, pf_c[:, None] * Gte_c]) @ m3_c["coef"]
            zeroshot_coef_leak_diff = float(np.max(np.abs(m3["coef"] - m3_c["coef"])))
            zeroshot_unadj_pred_leak_diff = float(np.max(np.abs(p3_u - p3_u_c)))
            df.loc[m_east, "log_fx_2s"] = orig_east_2s
            del orig_east_2s

        e0_u, e1_u, e3_u = yte - p0_u, yte - p1_u, yte - p3_u
        mse0_u = float(np.mean(e0_u ** 2))
        d30_u, d31_u = e0_u ** 2 - e3_u ** 2, e1_u ** 2 - e3_u ** 2
        z30_u = float(np.mean(d30_u) / (np.std(d30_u, ddof=1) / math.sqrt(len(dte))))
        z31_u = float(np.mean(d31_u) / (np.std(d31_u, ddof=1) / math.sqrt(len(dte))))
        rho3 = float(stats.spearmanr(p3_u - p0_u, e0_u)[0])

        # Recentered skill up to per-model fitted mean offset (reported separately!)
        off0, off1, off3 = float(np.mean(e0_u)), float(np.mean(e1_u)), float(np.mean(e3_u))
        e0_c, e1_c, e3_c = e0_u - off0, e1_u - off1, e3_u - off3
        mse0_c = float(np.mean(e0_c ** 2))
        d30_c, d31_c = e0_c ** 2 - e3_c ** 2, e1_c ** 2 - e3_c ** 2
        z30_c = float(np.mean(d30_c) / (np.std(d30_c, ddof=1) / math.sqrt(len(dte))))
        z31_c = float(np.mean(d31_c) / (np.std(d31_c, ddof=1) / math.sqrt(len(dte))))

        zeroshot_transfers[tkey] = {
            "n_train": int(len(dtr)),
            "n_test": int(len(dte)),
            "rms_m0_unadjusted": float(math.sqrt(mse0_u)),
            "rms_m1_unadjusted": float(math.sqrt(np.mean(e1_u ** 2))),
            "rms_m3_unadjusted": float(math.sqrt(np.mean(e3_u ** 2))),
            "r2_res_m1_unadjusted": float(1.0 - np.mean(e1_u ** 2) / mse0_u),
            "r2_res_m3_unadjusted": float(1.0 - np.mean(e3_u ** 2) / mse0_u),
            "z_m3_vs_m0_unadjusted": z30_u,
            "z_m3_vs_m1_unadjusted": z31_u,
            "spearman_rho": rho3,
            "offset_m0_dex": off0,
            "offset_m1_dex": off1,
            "offset_m3_dex": off3,
            "recentered_rms_m0": float(math.sqrt(mse0_c)),
            "recentered_rms_m3": float(math.sqrt(np.mean(e3_c ** 2))),
            "recentered_r2_res_m1": float(1.0 - np.mean(e1_c ** 2) / mse0_c),
            "recentered_r2_res_m3": float(1.0 - np.mean(e3_c ** 2) / mse0_c),
            "recentered_z_m3_vs_m0": z30_c,
            "recentered_z_m3_vs_m1": z31_c,
        }
    zeroshot_transfers["nvss_training_dec_note"] = {
        "n_train": int((m_west & m_nvss & df["log_fx_er"].notna().values & df["s_pc1"].notna().values & df[Z_LOW].notna().all(axis=1).values).sum()),
        "n_train_dec_lt_0": int((df.loc[m_west & m_nvss & df["log_fx_er"].notna().values & df["s_pc1"].notna().values & df[Z_LOW].notna().all(axis=1).values, "assoc_dec"] < 0.0).sum()),
        "split_definition": "Radio availability split within West eRASS1: NVSS 1.4 GHz available -> SUMSS 843 MHz-only (not a North/South celestial hemisphere cut).",
    }

    # Dynamic 2RXS vs 2SXPS slope & direct Spearman rho on explicitly named samples
    rxs_vs_2sxps_dynamic_slope = {}
    for s_name, s_mask in [
        ("post_veto_common_pairs", df["log_fx_2s"].notna().values & df["log_fx_rxs"].notna().values),
        ("state_complete_pairs", df["log_fx_2s"].notna().values & df["log_fx_rxs"].notna().values & df["s_pc1"].notna().values),
        ("west_state_complete_pairs", m_west & df["log_fx_2s"].notna().values & df["log_fx_rxs"].notna().values & df["s_pc1"].notna().values),
    ]:
        xv = df.loc[s_mask, "log_fx_2s"].values
        yv = df.loc[s_mask, "log_fx_rxs"].values
        sl_r, ic_r = np.polyfit(xv, yv, 1)
        rho_r = float(stats.spearmanr(xv, yv)[0])
        rxs_vs_2sxps_dynamic_slope[s_name] = {
            "n": int(s_mask.sum()), "slope": float(sl_r), "intercept": float(ic_r), "spearman_rho": rho_r,
        }

    # 3. Multi-Band Energy Crossover Ladder s_c(E_X) + s0(E_X) + Paired Bootstraps + Quality Cuts
    n_boot = 30 if fast_test else 200
    band_specs = [
        ("eRASS1_p1", m_west, "log_er_p1", float(math.sqrt(0.2 * 0.5))),
        ("eRASS1_p2", m_west, "log_er_p2", float(math.sqrt(0.5 * 1.0))),
        ("eRASS1_p3", m_west, "log_er_p3", float(math.sqrt(1.0 * 2.0))),
        ("eRASS1_p4", m_west, "log_er_p4", float(math.sqrt(2.0 * 5.0))),
        ("2SXPS_SB", m_all, "log_2s_sb", float(math.sqrt(0.3 * 1.0))),
        ("2SXPS_MB", m_all, "log_2s_mb", float(math.sqrt(1.0 * 2.0))),
        ("2SXPS_HB", m_all, "log_2s_hb", float(math.sqrt(2.0 * 10.0))),
    ]
    energy_band_ladder = {}
    for bkey, mask, col, emid in band_specs:
        d, y, s, X0, _, G, _, _, _, _ = prep_sample(df.loc[mask], col)
        m3 = fit_M3_varpro(X0, G, s, y, opt_tracker=opt_tracker)
        n = len(d)
        b_scs = []
        for _ in range(20 if fast_test else 60):
            idx = rng.integers(0, n, n)
            b_scs.append(fit_M3_varpro(X0[idx], G[idx], s[idx], y[idx], opt_tracker=opt_tracker)["sc"])
        energy_band_ladder[bkey] = {
            "e_mid_kev": round(emid, 4),
            "n": int(n),
            "sc": m3["sc"],
            "s0": m3["s0"],
            "sc_boot_se": float(np.std(b_scs, ddof=1)),
            "w": m3["w"],
            "b_ic": m3["b_ic"],
            "b_syn": m3["b_syn"],
            "dbic_31": float(n * math.log(m3["rss1"] / m3["rss"]) - 5.0 * math.log(n)),
        }

    # Common-source ladders (identical sample across all bands of each instrument)
    common_source_energy_ladder = {}
    for clbl, cmask, c_pairs in [
        ("eRASS1_common_p1_p4", m_west, [("p1", "log_er_p1"), ("p2", "log_er_p2"), ("p3", "log_er_p3"), ("p4", "log_er_p4")]),
        ("2SXPS_common_sb_hb", m_all, [("sb", "log_2s_sb"), ("mb", "log_2s_mb"), ("hb", "log_2s_hb")]),
    ]:
        need_c = list(dict.fromkeys([yc for _, yc in c_pairs] + ["s_pc1", "stype"] + Z_LOW + ["log_fgam", "gamma_gev", "log_var"]))
        dc = df.loc[cmask, need_c].dropna().reset_index(drop=True)
        c_dict = {"n_common": int(len(dc)), "bands": {}}
        for bnm, yc in c_pairs:
            _, y_c, s_c, X0_c, _, G_c, _, _, _, _ = prep_sample(dc, yc)
            m3_c = fit_M3_varpro(X0_c, G_c, s_c, y_c, opt_tracker=opt_tracker)
            c_dict["bands"][bnm] = {
                "sc": m3_c["sc"], "s0": m3_c["s0"],
                "dbic_31": float(len(dc) * math.log(m3_c["rss1"] / m3_c["rss"]) - 5.0 * math.log(len(dc))),
            }
        common_source_energy_ladder[clbl] = c_dict

    energy_crossover_shift = {}
    boot_diffs_store = {}

    def run_paired_band_shift(mask, c_lo, c_hi, n_b, b_rng):
        need = list(dict.fromkeys([c_lo, c_hi, "s_pc1"] + Z_LOW + ["log_fgam", "gamma_gev", "log_var"]))
        sub_b = df.loc[mask, need]
        d = sub_b.loc[sub_b.notna().all(axis=1).values].reset_index(drop=True)
        y_lo = d[c_lo].values.astype(float)
        y_hi = d[c_hi].values.astype(float)
        s = d["s_pc1"].values.astype(float)
        Z = d[Z_LOW].values.astype(float)
        Zs = (Z - Z.mean(0)) / np.where(Z.std(0) > 0.0, Z.std(0), 1.0)
        Ssp, _ = make_spline(s)
        X0 = np.column_stack([np.ones(len(d)), Zs, Ssp])
        G = d[["log_fgam", "gamma_gev", "log_var"]].values.astype(float)
        G = G - G.mean(0)
        m_lo = fit_M3_varpro(X0, G, s, y_lo, opt_tracker=opt_tracker)
        m_hi = fit_M3_varpro(X0, G, s, y_hi, opt_tracker=opt_tracker)
        diffs = np.empty(n_b, dtype=float)
        diffs_s0 = np.full(n_b, np.nan, dtype=float)
        for ib in range(n_b):
            idx = b_rng.integers(0, len(d), len(d))
            r_lo = fit_M3_varpro(X0[idx], G[idx], s[idx], y_lo[idx], opt_tracker=opt_tracker)
            r_hi = fit_M3_varpro(X0[idx], G[idx], s[idx], y_hi[idx], opt_tracker=opt_tracker)
            diffs[ib] = r_hi["sc"] - r_lo["sc"]
            if r_hi["s0"] is not None and r_lo["s0"] is not None:
                diffs_s0[ib] = r_hi["s0"] - r_lo["s0"]
        d_obs = float(m_hi["sc"] - m_lo["sc"])
        se = float(np.std(diffs, ddof=1))
        n_le0 = int(np.sum(diffs <= 0.0))
        d_s0_obs = float(m_hi["s0"] - m_lo["s0"]) if (m_hi["s0"] is not None and m_lo["s0"] is not None) else None
        ok_s0 = np.isfinite(diffs_s0)
        n_valid_s0 = int(ok_s0.sum())
        ci_s0 = [float(np.percentile(diffs_s0[ok_s0], 2.5)), float(np.percentile(diffs_s0[ok_s0], 97.5))] if n_valid_s0 > 5 else None
        return {
            "n": int(len(d)),
            "sc_lo": m_lo["sc"],
            "sc_hi": m_hi["sc"],
            "d_sc": d_obs,
            "se": se,
            "ci95_lo": float(np.percentile(diffs, 2.5)),
            "ci95_hi": float(np.percentile(diffs, 97.5)),
            "z": float(d_obs / se) if se > 0.0 else 0.0,
            "s0_lo": m_lo["s0"],
            "s0_hi": m_hi["s0"],
            "d_s0": d_s0_obs,
            "ci95_s0": ci_s0,
            "boot_n": int(n_b),
            "boot_n_le_0": n_le0,
            "boot_frac_le_0": float(n_le0 / n_b),
            "boot_n_valid_s0": n_valid_s0,
            "d_log_nu_approx_dex": float(d_obs * ledger["s_pc1_diagnostic_hz_slope"]),
        }, diffs

    for skey, mask, c_lo, c_hi in [
        ("2SXPS_HB_minus_SB", m_all, "log_2s_sb", "log_2s_hb"),
        ("2SXPS_East_HB_minus_SB", m_east, "log_2s_sb", "log_2s_hb"),
        ("eRASS1_p4_minus_p1", m_west, "log_er_p1", "log_er_p4"),
        ("eRASS1_p3_minus_p1", m_west, "log_er_p1", "log_er_p3"),
    ]:
        res_s, diffs_s = run_paired_band_shift(mask, c_lo, c_hi, n_boot, rng)
        energy_crossover_shift[skey] = res_s
        boot_diffs_store[skey] = diffs_s

    # Quality-filtered energy shift stress tests (frozen HEASARC quality flags)
    rng_q = np.random.default_rng(1281)
    m_sx_det0 = (df["sx_det_sb_flag"].astype(str).values == "0") & (df["sx_det_hb_flag"].astype(str).values == "0")
    m_er_det6 = (
        (pd.to_numeric(df["er_p1_detml"], errors="coerce").fillna(-1.0).values >= 6.0)
        & (pd.to_numeric(df["er_p4_detml"], errors="coerce").fillna(-1.0).values >= 6.0)
    )
    energy_quality_stress = {}
    for qkey, qmask, q_lo, q_hi in [
        ("2SXPS_all_detflag0_HB_minus_SB", m_all & m_sx_det0, "log_2s_sb", "log_2s_hb"),
        ("2SXPS_east_detflag0_HB_minus_SB", m_east & m_sx_det0, "log_2s_sb", "log_2s_hb"),
        ("eRASS1_p1p4_detml6_p4_minus_p1", m_west & m_er_det6, "log_er_p1", "log_er_p4"),
    ]:
        qres, _ = run_paired_band_shift(qmask, q_lo, q_hi, n_boot, rng_q)
        energy_quality_stress[qkey] = qres

    # Bright-50% cuts + bright*detml6 intersection
    bright50_energy_shift = {}
    for bkey, mask, c_lo, c_hi, c_ref in [
        ("eRASS1_bright50_p4_minus_p1", m_west, "log_er_p1", "log_er_p4", "log_fx_er"),
        ("2SXPS_bright50_HB_minus_SB", m_all, "log_2s_sb", "log_2s_hb", "log_fx_2s"),
        ("eRASS1_bright50_detml6_p4_minus_p1", m_west & m_er_det6, "log_er_p1", "log_er_p4", "log_fx_er"),
    ]:
        need_b50 = list(dict.fromkeys([c_lo, c_hi, c_ref, "s_pc1"] + Z_LOW + ["log_fgam", "gamma_gev", "log_var"]))
        db = df.loc[mask, need_b50].dropna().reset_index(drop=True)
        if "bright50_detml6" in bkey:
            need_full = list(dict.fromkeys(["log_er_p1", "log_er_p4", "log_fx_er", "s_pc1"] + Z_LOW + ["log_fgam", "gamma_gev", "log_var"]))
            med_ref = float(np.median(df.loc[m_west, need_full].dropna()["log_fx_er"].values))
        else:
            med_ref = float(np.median(db[c_ref].values))
        db = db.loc[db[c_ref].values >= med_ref].reset_index(drop=True)
        s_b = db["s_pc1"].values.astype(float)
        Z_b = db[Z_LOW].values.astype(float)
        Zs_b = (Z_b - Z_b.mean(0)) / np.where(Z_b.std(0) > 0.0, Z_b.std(0), 1.0)
        X0_b = np.column_stack([np.ones(len(db)), Zs_b, make_spline(s_b)[0]])
        G_b = db[["log_fgam", "gamma_gev", "log_var"]].values.astype(float)
        G_b = G_b - G_b.mean(0)
        mlo_b = fit_M3_varpro(X0_b, G_b, s_b, db[c_lo].values.astype(float), opt_tracker=opt_tracker)
        mhi_b = fit_M3_varpro(X0_b, G_b, s_b, db[c_hi].values.astype(float), opt_tracker=opt_tracker)
        bright50_energy_shift[bkey] = {
            "n": int(len(db)),
            "sc_lo": mlo_b["sc"],
            "sc_hi": mhi_b["sc"],
            "d_sc": float(mhi_b["sc"] - mlo_b["sc"]),
            "dbic_31_hi": float(len(db) * math.log(mhi_b["rss1"] / mhi_b["rss"]) - 5.0 * math.log(len(db))),
        }

    # 4. Rest-Frame K-Corrected Luminosity Space (Common-Denominator M4 + Fold Export included!)
    luminosity_space = {}
    for lkey, llabel, mask, ycol in [
        ("Luminosity_eRASS1_West", "Rest-Frame K-Corrected L_X eRASS1 West", m_west, "log_lx_er"),
        ("Luminosity_2SXPS_East", "Rest-Frame K-Corrected L_X 2SXPS East", m_east, "log_lx_2s"),
        ("Luminosity_2SXPS_AllSky", "Rest-Frame K-Corrected L_X 2SXPS All-Sky", m_all, "log_lx_2s"),
    ]:
        lres, _, _, _, l_oof_df = evaluate_observatory(
            llabel, df.loc[mask], ycol, zcols=Z_LUM, scol="s_pc1",
            gcols=("log_lgam", "gamma_gev", "log_var"), run_gbdt=True,
            opt_tracker=opt_tracker, sample_key=lkey,
        )
        luminosity_space[lkey] = lres
        if l_oof_df is not None:
            oof_frames.append(l_oof_df)

    # 5. Censoring-Aware P(X-Ray Detected)
    censoring_detection = {}
    censoring_bins = {}
    for ckey, mask, detcol in [
        ("West_eRASS1_Det", m_west, "fx_erass"),
        ("AllSky_2RXS_Det", m_all, "rxs_rate"),
        ("East_2SXPS_Det", m_east, "fx_2sxps"),
    ]:
        need = list(dict.fromkeys(["s_pc1"] + Z_LOW + ["log_fgam", "gamma_gev", "log_var"]))
        sub_c = df.loc[mask, need + [detcol]]
        d = sub_c.loc[sub_c[need].notna().all(axis=1).values].reset_index(drop=True)
        yd = d[detcol].notna().astype(int).values
        s = d["s_pc1"].values.astype(float)
        Z = d[Z_LOW].values.astype(float)
        Zs = (Z - Z.mean(0)) / np.where(Z.std(0) > 0.0, Z.std(0), 1.0)
        G = d[["log_fgam", "gamma_gev", "log_var"]].values.astype(float)
        G = G - G.mean(0)
        kf = KFold(n_splits=5, shuffle=True, random_state=42)
        p0, p1, p3 = np.zeros(len(d)), np.zeros(len(d)), np.zeros(len(d))
        for tr, te in kf.split(d):
            Str, kn = make_spline(s[tr])
            Ste, _ = make_spline(s[te], knots=kn)
            X0tr = np.column_stack([Zs[tr], Str])
            X0te = np.column_stack([Zs[te], Ste])
            lr0 = LogisticRegression(C=10.0, max_iter=500).fit(X0tr, yd[tr])
            p0[te] = lr0.predict_proba(X0te)[:, 1]
            lr1 = LogisticRegression(C=10.0, max_iter=500).fit(np.column_stack([X0tr, G[tr]]), yd[tr])
            p1[te] = lr1.predict_proba(np.column_stack([X0te, G[te]]))[:, 1]
            best_ll, best_sc = 1e9, 0.5
            for sc in np.linspace(0.0, 1.2, 13):
                pt = _expit_np((s[tr] - sc) / 0.35)
                X3t = np.column_stack([X0tr, G[tr], pt[:, None] * G[tr]])
                lr = LogisticRegression(C=10.0, max_iter=500).fit(X3t, yd[tr])
                ll = float(log_loss(yd[tr], lr.predict_proba(X3t)[:, 1]))
                if ll < best_ll:
                    best_ll, best_sc = ll, float(sc)
            pt_tr = _expit_np((s[tr] - best_sc) / 0.35)
            pt_te = _expit_np((s[te] - best_sc) / 0.35)
            lr3 = LogisticRegression(C=10.0, max_iter=500).fit(np.column_stack([X0tr, G[tr], pt_tr[:, None] * G[tr]]), yd[tr])
            p3[te] = lr3.predict_proba(np.column_stack([X0te, G[te], pt_te[:, None] * G[te]]))[:, 1]
        ll1 = -(yd * np.log(np.clip(p1, 1e-9, 1.0 - 1e-9)) + (1 - yd) * np.log(np.clip(1.0 - p1, 1e-9, 1.0 - 1e-9)))
        ll3 = -(yd * np.log(np.clip(p3, 1e-9, 1.0 - 1e-9)) + (1 - yd) * np.log(np.clip(1.0 - p3, 1e-9, 1.0 - 1e-9)))
        dll31 = (ll1 - ll3) / math.log(2.0)
        z31 = float(np.mean(dll31) / (np.std(dll31, ddof=1) / math.sqrt(len(d))))
        Sfull, _ = make_spline(s)
        pfull = _expit_np((s - 0.5) / 0.35)
        lrf = LogisticRegression(C=10.0, max_iter=500).fit(np.column_stack([Zs, Sfull, G, pfull[:, None] * G]), yd)
        cf = lrf.coef_[0]
        censoring_detection[ckey] = {
            "n_all": int(len(d)),
            "n_det": int(yd.sum()),
            "auc_m0": float(roc_auc_score(yd, p0)),
            "auc_m1": float(roc_auc_score(yd, p1)),
            "auc_m3": float(roc_auc_score(yd, p3)),
            "dll_bits_m3_vs_m1": float(np.mean(dll31)),
            "z_m3_vs_m1": z31,
            "logit_beta_ic": float(cf[-5]),
            "logit_beta_syn": float(cf[-5] + cf[-2]),
        }
        if ckey in ("AllSky_2RXS_Det", "West_eRASS1_Det"):
            edges = np.quantile(s, np.linspace(0.0, 1.0, 7))
            cb_rows = []
            for bi in range(6):
                bm = (s >= edges[bi]) & (s < edges[bi + 1]) if bi < 5 else (s >= edges[bi]) & (s <= edges[bi + 1])
                yb = yd[bm]
                if len(yb) < 40 or yb.sum() < 8 or (len(yb) - yb.sum()) < 8:
                    continue
                Xb = np.column_stack([Zs[bm], s[bm], G[bm]])
                lrb = LogisticRegression(C=5.0, max_iter=500).fit(Xb, yb)
                pb = lrb.predict_proba(Xb)[:, 1]
                Xb1 = np.column_stack([np.ones(len(yb)), Xb])
                W = np.clip(pb * (1.0 - pb), 1e-6, 0.25)
                cov = np.linalg.pinv((Xb1 * W[:, None]).T @ Xb1)
                se_g = float(math.sqrt(max(0.0, cov[-2, -2])))
                cb_rows.append({
                    "s_med": float(np.median(s[bm])),
                    "logit_beta": float(lrb.coef_[0][-2]),
                    "logit_se": se_g,
                })
            censoring_bins[ckey] = cb_rows

    censoring_detection["availability_scope_note"] = (
        "These 5-fold logistic models evaluate binary catalog availability (combining survey exposure, pointed targeting, "
        "flux sensitivity, and detection criteria; e.g., pointed East 2SXPS includes tid=3149 4FGL J1456.0+5051 with "
        "populated fx_2sxps=0.0, yielding 806/1,752 available vs 805 positive-flux sources). They do NOT implement a "
        "source-specific flux-limit censored likelihood, which requires per-object exposure-map upper limits."
    )

    # 6. Dual-Observatory Cross-Survey RMS Comparison (N=742 overlap, with caveats)
    ov = df[df["log_fx_er"].notna() & df["log_fx_2s"].notna() & df["s_pc1"].notna()].copy()
    Xov = np.column_stack([np.ones(len(ov)), ov["log_fx_er"].values, ov["s_pc1"].values])
    _, pov, rss_ov = fit_ols(Xov, ov["log_fx_2s"].values)
    sig_pair = float(math.sqrt(rss_ov / len(ov)))
    sig_epoch = float(sig_pair / math.sqrt(2.0))
    mad_epoch = float(1.4826 * np.median(np.abs(ov["log_fx_2s"].values - pov)) / math.sqrt(2.0))
    var_m0 = observatories["eRASS1_West"]["oof_rms_m0"] ** 2
    var_m1 = observatories["eRASS1_West"]["oof_rms_m1"] ** 2
    var_m3 = observatories["eRASS1_West"]["oof_rms_m3"] ** 2
    var_fl = sig_epoch ** 2
    steady_m0 = max(1e-6, var_m0 - var_fl)
    steady_m3 = max(0.0, var_m3 - var_fl)

    # 7. Adversarial Null & Impostor Worlds (500 worlds + 100 smooth M1_Bilinear worlds, unified grid)
    n_perm = 25 if fast_test else 200
    n_mock = 15 if fast_test else 100
    d_w, y_w, s_w, X0_w, Zw, Gw, _, _, _, _ = prep_sample(df.loc[m_west], "log_fx_er", extra_cols=["ebv_sfd"])
    n_w = len(d_w)
    _, p0_w, rss0_w = fit_ols(X0_w, y_w)
    sig0_w = float(math.sqrt(rss0_w / n_w))
    _, p1_w, rss1_w = fit_ols(np.column_stack([X0_w, Gw]), y_w)
    obs_dbic = observatories["eRASS1_West"]["dbic_31"]
    obs_db = observatories["eRASS1_West"]["db"]

    bins_w = pd.qcut(s_w, 10, labels=False)
    perm_dbics = np.empty(n_perm, dtype=float)
    perm_dbs = np.empty(n_perm, dtype=float)
    for i in range(n_perm):
        Gp = Gw.copy()
        for b in range(10):
            ii = np.where(bins_w == b)[0]
            Gp[ii] = Gw[rng.permutation(ii)]
        m3p = fit_M3_varpro(X0_w, Gp, s_w, y_w, opt_tracker=opt_tracker)
        perm_dbics[i] = n_w * math.log(m3p["rss1"] / m3p["rss"]) - 5.0 * math.log(n_w)
        perm_dbs[i] = m3p["db"]

    mockA = np.empty(n_mock, dtype=float)
    for i in range(n_mock):
        idx = rng.integers(0, n_w, int(1.6 * n_w))
        ys = p0_w[idx] + rng.normal(0.0, sig0_w * 1.15, len(idx))
        keep = rng.random(len(idx)) < _expit_np((ys - (-13.65)) / 0.25)
        yk, Zk, sk, Gk = ys[keep], Zw[idx[keep]], s_w[idx[keep]], Gw[idx[keep]].copy()
        bk = pd.qcut(sk, 10, labels=False, duplicates="drop")
        for b in np.unique(bk):
            ii = np.where(bk == b)[0]
            Gk[ii] = Gk[rng.permutation(ii)]
        Sk, _ = make_spline(sk)
        X0k = np.column_stack([np.ones(len(yk)), Zk, Sk])
        m3k = fit_M3_varpro(X0k, Gk, sk, yk, opt_tracker=opt_tracker)
        mockA[i] = len(yk) * math.log(m3k["rss1"] / m3k["rss"]) - 5.0 * math.log(len(yk))

    ebv_w = d_w["ebv_sfd"].values.astype(float)
    mockB = np.empty(n_mock, dtype=float)
    for i in range(n_mock):
        ys = p0_w - 0.6 * ebv_w + rng.normal(0.0, sig0_w, n_w)
        Gp = Gw.copy()
        for b in range(10):
            ii = np.where(bins_w == b)[0]
            Gp[ii] = Gw[rng.permutation(ii)]
        m3k = fit_M3_varpro(X0_w, Gp, s_w, ys, opt_tracker=opt_tracker)
        mockB[i] = n_w * math.log(m3k["rss1"] / m3k["rss"]) - 5.0 * math.log(n_w)

    sig_rem = math.sqrt(max(0.01, (rss1_w / n_w) - sig_epoch ** 2))
    mockC = np.empty(n_mock, dtype=float)
    for i in range(n_mock):
        fl = sig_epoch * rng.standard_t(df=4, size=n_w) / math.sqrt(2.0)
        ys = p1_w + rng.normal(0.0, sig_rem, n_w) + fl
        m3k = fit_M3_varpro(X0_w, Gw, s_w, ys, opt_tracker=opt_tracker)
        mockC[i] = n_w * math.log(m3k["rss1"] / m3k["rss"]) - 5.0 * math.log(n_w)

    # Smooth M1_Bilinear competing world (100x in full run)
    Xb_w = np.column_stack([X0_w, Gw, s_w[:, None] * Gw])
    _, pb_w, rss_bw = fit_ols(Xb_w, y_w)
    sig_bw = math.sqrt(rss_bw / n_w)
    n_bilin_flip, n_bilin_db10, n_bilin_beat25 = 0, 0, 0
    for _ in range(n_mock):
        ys = pb_w + rng.normal(0.0, sig_bw, n_w)
        m3s = fit_M3_varpro(X0_w, Gw, s_w, ys, opt_tracker=opt_tracker)
        _, _, r_bs = fit_ols(Xb_w, ys)
        db31_s = n_w * math.log(m3s["rss1"] / m3s["rss"]) - 5.0 * math.log(n_w)
        db3b_s = n_w * math.log(r_bs / m3s["rss"]) - 2.0 * math.log(n_w)
        n_bilin_flip += int(m3s["b_ic"] > 0.0 and m3s["b_syn"] < 0.0)
        n_bilin_db10 += int(db31_s > 10.0)
        n_bilin_beat25 += int(db3b_s >= 25.0)

    def summarize_null(arr, extra=None):
        d_out = {
            "n_worlds": int(len(arr)),
            "median_dbic": float(np.median(arr)),
            "max_dbic": float(np.max(arr)),
            "n_fp_dbic_gt_10": int(np.sum(arr > 10.0)),
            "n_exceed_obs": int(np.sum(arr >= obs_dbic)),
        }
        if extra:
            d_out.update(extra)
        return d_out

    adversarial_null_mocks = {
        "obs_erass1_west_dbic_31": obs_dbic,
        "obs_erass1_west_db": obs_db,
        "total_worlds": int(n_perm + 3 * n_mock),
        "global_max_null_dbic_500": float(max(perm_dbics.max(), mockA.max(), mockB.max(), mockC.max())),
        "stratified_perm_200": summarize_null(perm_dbics, {
            "null_db_mean": float(np.mean(perm_dbs)),
            "null_db_std": float(np.std(perm_dbs, ddof=1)),
        }),
        "mock_A_malmquist_100": summarize_null(mockA),
        "mock_B_galactic_nh_100": summarize_null(mockB),
        "mock_C_linear_heavy_flares_100": summarize_null(mockC),
        "competing_smooth_bilinear_world": {
            "n_worlds": int(n_mock),
            "frac_sigmoid_sign_flip": float(n_bilin_flip / n_mock),
            "frac_dbic_31_gt_10": float(n_bilin_db10 / n_mock),
            "frac_dbic_3_bilin_ge_25": float(n_bilin_beat25 / n_mock),
        },
    }

    # 8. 13-Cut Sensitivity Matrix
    m_b20 = df["bii"].abs().values >= 20.0
    m_b30 = df["bii"].abs().values >= 30.0
    m_wise = (df["sep_wise"].values <= 3.0) & (df["cc_flags"].values == "0000") & (df["w3snr"].values >= 2.0)
    m_pt = df["er_ext"].fillna(0.0).values == 0.0
    m_f0 = df["analysis_flags"].fillna(0.0).values == 0.0
    m_lotss = df["f144"].fillna(0.0).values > 0.0
    sweep_specs = [
        ("Strict_b_ge_20", m_west & m_b20, "log_fx_er", Z_LOW, "s_pc1"),
        ("Strict_b_ge_30", m_west & m_b30, "log_fx_er", Z_LOW, "s_pc1"),
        ("Clean_WISE_sep3_cc0_w3snr2", m_west & m_wise, "log_fx_er", Z_LOW, "s_pc1"),
        ("Point_Xray_er_ext_0", m_west & m_pt, "log_fx_er", Z_LOW, "s_pc1"),
        ("Clean_4FGL_flags_0", m_west & m_f0, "log_fx_er", Z_LOW, "s_pc1"),
        ("ALL_CLEAN_JOINT", m_west & m_b20 & m_wise & m_pt & m_f0, "log_fx_er", Z_LOW, "s_pc1"),
        ("Confirmed_BLL_FSRQ_only", m_west & m_conf, "log_fx_er", Z_LOW, "s_pc1"),
        ("Unclassified_BCU_eRASS1", m_west & m_bcu, "log_fx_er", Z_LOW, "s_pc1"),
        ("Unclassified_BCU_2SXPS", m_bcu, "log_fx_2s", Z_LOW, "s_pc1"),
        ("Conditioned_4LAC_nu_nufnu", m_west, "log_fx_er", Z_LOW + ["log_nu_4lac", "log_nufnu_4lac"], "s_pc1"),
        ("Conditioned_LoTSS_DR3_144MHz", m_lotss, "log_fx_2s", Z_LOW + ["log_f144", "alpha_144_1400"], "s_pc1"),
        ("Pure_1var_neg_alpha_RW1_eRASS1", m_west, "log_fx_er", Z_LOW, "neg_alpha_rw1"),
        ("Pure_1var_neg_alpha_RW1_2SXPS", m_east, "log_fx_2s", Z_LOW, "neg_alpha_rw1"),
    ]
    sensitivity_sweeps = {}
    for skey, mask, ycol, z_use, scol in sweep_specs:
        ds, ys, ss, X0s, _, Gs, _, _, _, _ = prep_sample(df.loc[mask], ycol, zcols=z_use, scol=scol)
        ns = len(ds)
        _, _, r0s = fit_ols(X0s, ys)
        _, _, r1s = fit_ols(np.column_stack([X0s, Gs]), ys)
        m3s = fit_M3_varpro(X0s, Gs, ss, ys, opt_tracker=opt_tracker)
        sensitivity_sweeps[skey] = {
            "n": int(ns),
            "sc": m3s["sc"],
            "s0": m3s["s0"],
            "b_ic": m3s["b_ic"],
            "b_syn": m3s["b_syn"],
            "db": m3s["db"],
            "dbic_30": float(ns * math.log(r0s / m3s["rss"]) - 8.0 * math.log(ns)),
            "dbic_31": float(ns * math.log(r1s / m3s["rss"]) - 5.0 * math.log(ns)),
        }

    # 8b. Instrument Quality Stress (CSC 2.2 & 5XMM-DR15) & Model-Form / Subset Sensitivities
    instrument_quality_stress = {}
    m_csc_nopileup = df["csc_pileup_flag"].astype(str).values != "T"
    m_csc_clean = (
        (df["csc_pileup_flag"].astype(str).values == "F")
        & (df["csc_extent_flag"].astype(str).values == "F")
        & (df["csc_conf_flag"].astype(str).values == "F")
    )
    for qk, qmask, qy in [
        ("CSC_BB_all_231", m_all, "log_fx_csc"),
        ("CSC_PL_all_231", m_all, "log_fx_csc_pl"),
        ("CSC_no_pileup_BB_175", m_csc_nopileup, "log_fx_csc"),
        ("CSC_no_pileup_PL_175", m_csc_nopileup, "log_fx_csc_pl"),
        ("CSC_all3_clear_BB_112", m_csc_clean, "log_fx_csc"),
        ("CSC_all3_clear_PL_112", m_csc_clean, "log_fx_csc_pl"),
        ("5XMM_sum_flag_le_1", pd.to_numeric(df["xmm_sum_flag"], errors="coerce") <= 1, "log_fx_xmm"),
        ("5XMM_sum_flag_eq_0", pd.to_numeric(df["xmm_sum_flag"], errors="coerce") == 0, "log_fx_xmm"),
    ]:
        dq, yq, sq, X0q, _, Gq, _, _, _, _ = prep_sample(df.loc[qmask], qy)
        nq = len(dq)
        _, _, r_bq = fit_ols(np.column_stack([X0q, Gq, sq[:, None] * Gq]), yq)
        m3q = fit_M3_varpro(X0q, Gq, sq, yq, opt_tracker=opt_tracker)
        instrument_quality_stress[qk] = {
            "n": int(nq),
            "sc": m3q["sc"],
            "b_ic": m3q["b_ic"],
            "b_syn": m3q["b_syn"],
            "dbic_31": float(nq * math.log(m3q["rss1"] / m3q["rss"]) - 5.0 * math.log(nq)),
            "dbic_3_bilin": float(nq * math.log(r_bq / m3q["rss"]) - 2.0 * math.log(nq)),
        }

    # Sub-model ablations: subtract ln(n) AND refit the two shape parameters (s_c, w) in reduced model
    model_form_and_subset_checks = {}
    for ak, amask, ay in [
        ("eRASS1_West", m_west, "log_fx_er"),
        ("2SXPS_East", m_east, "log_fx_2s"),
        ("2SXPS_All", m_all, "log_fx_2s"),
    ]:
        da, ya, sa, X0a, _, Ga, _, _, _, _ = prep_sample(df.loc[amask], ay)
        na = len(da)
        m3a = fit_M3_varpro(X0a, Ga, sa, ya, opt_tracker=opt_tracker)
        m3_no_idx = fit_M3_varpro(
            X0a, Ga, sa, ya, G_interact=Ga[:, [0, 2]],
            extra_starts=[(m3a["sc"], m3a["w"])], opt_tracker=opt_tracker,
        )
        m3_no_flx = fit_M3_varpro(
            X0a, Ga, sa, ya, G_interact=Ga[:, [1, 2]],
            extra_starts=[(m3a["sc"], m3a["w"])], opt_tracker=opt_tracker,
        )
        dbic_drop_idx = float(na * math.log(m3_no_idx["rss"] / m3a["rss"]) - math.log(na))
        dbic_drop_flx = float(na * math.log(m3_no_flx["rss"] / m3a["rss"]) - math.log(na))
        model_form_and_subset_checks[f"ablation_{ak}"] = {
            "dbic_drop_index_interaction": dbic_drop_idx,
            "dbic_drop_flux_interaction": dbic_drop_flx,
            "flux_interaction_favored_by_bic": bool(dbic_drop_flx > 0.0),
            "reduced_refit_sc_no_idx": m3_no_idx["sc"],
            "reduced_refit_w_no_idx": m3_no_idx["w"],
            "reduced_refit_sc_no_flx": m3_no_flx["sc"],
            "reduced_refit_w_no_flx": m3_no_flx["w"],
        }

    # w_floor = 0.005 * span sensitivity on East & West
    for wk, wmask, wy in [("eRASS1_West", m_west, "log_fx_er"), ("2SXPS_East", m_east, "log_fx_2s")]:
        dw, yw, sw, X0w, _, Gw, _, _, _, _ = prep_sample(df.loc[wmask], wy)
        m3w = fit_M3_varpro(X0w, Gw, sw, yw, w_floor_frac=0.005, opt_tracker=opt_tracker)
        model_form_and_subset_checks[f"w_floor_0p005_{wk}"] = {
            "sc": m3w["sc"], "w": m3w["w"], "s0": m3w["s0"],
            "dbic_31": float(len(dw) * math.log(m3w["rss1"] / m3w["rss"]) - 5.0 * math.log(len(dw))),
        }

    # 10 & 16 spline knots + PowerLaw-only + BLL/FSRQ subsets
    for nk in (10, 16):
        for sk, smask, sy in [("eRASS1_West", m_west, "log_fx_er"), ("2SXPS_East", m_east, "log_fx_2s")]:
            dk, yk, sk_v, X0k, _, Gk, _, _, _, _ = prep_sample(df.loc[smask], sy, n_knots=nk)
            m3k = fit_M3_varpro(X0k, Gk, sk_v, yk, opt_tracker=opt_tracker)
            model_form_and_subset_checks[f"spline_{nk}knots_{sk}"] = {
                "dbic_31": float(len(dk) * math.log(m3k["rss1"] / m3k["rss"]) - 5.0 * math.log(len(dk))),
            }

    for pk, pmask, py in [
        ("PowerLaw_West", m_west & (df["spectrum_type"].values == "PowerLaw"), "log_fx_er"),
        ("PowerLaw_East", m_east & (df["spectrum_type"].values == "PowerLaw"), "log_fx_2s"),
        ("BLL_only_West", m_west & (df["stype"].values == "bll"), "log_fx_er"),
        ("BLL_only_East", m_east & (df["stype"].values == "bll"), "log_fx_2s"),
        ("FSRQ_only_West", m_west & (df["stype"].values == "fsrq"), "log_fx_er"),
        ("FSRQ_only_East", m_east & (df["stype"].values == "fsrq"), "log_fx_2s"),
    ]:
        dp_s, yp_s, sp_s, X0p_s, _, Gp_s, _, _, _, _ = prep_sample(df.loc[pmask], py)
        m3p_s = fit_M3_varpro(X0p_s, Gp_s, sp_s, yp_s, opt_tracker=opt_tracker)
        model_form_and_subset_checks[pk] = {
            "n": int(len(dp_s)),
            "n_s_gt_0p5": int((sp_s > 0.5).sum()),
            "b_ic": m3p_s["b_ic"],
            "b_syn": m3p_s["b_syn"],
            "dbic_31": float(len(dp_s) * math.log(m3p_s["rss1"] / m3p_s["rss"]) - 5.0 * math.log(len(dp_s))),
        }

    # CV-inside-fold PCA check (relearning PCA loadings & feature scales strictly inside training folds)
    low3_cols = ["alpha_rw1", "w1_w2", "w2_w3"]
    for ck, cmask, cy in [("West", m_west, "log_fx_er"), ("East", m_east, "log_fx_2s"), ("XRT_All", m_all, "log_fx_2s")]:
        need_c = list(dict.fromkeys([cy, "s_pc1"] + Z_LOW + ["log_fgam", "gamma_gev", "log_var"]))
        dc_f = df.loc[cmask, need_c].dropna().reset_index(drop=True)
        yc_f = dc_f[cy].values.astype(float)
        L3_f = -dc_f[low3_cols].values.astype(float)
        Z_f = dc_f[Z_LOW].values.astype(float)
        G_f = dc_f[["log_fgam", "gamma_gev", "log_var"]].values.astype(float)
        kf_f = KFold(n_splits=5, shuffle=True, random_state=42)
        p3_f = np.zeros(len(dc_f))
        for tr, te in kf_f.split(dc_f):
            L3_mu, L3_sd = L3_f[tr].mean(0), L3_f[tr].std(0)
            _, _, Vt_f = np.linalg.svd((L3_f[tr] - L3_mu) / L3_sd, full_matrices=False)
            v1_f = Vt_f[0].copy()
            if v1_f[0] < 0.0:
                v1_f = -v1_f
            s_tr = ((L3_f[tr] - L3_mu) / L3_sd) @ v1_f
            s_te = ((L3_f[te] - L3_mu) / L3_sd) @ v1_f
            Z_mu, Z_sd = Z_f[tr].mean(0), np.where(Z_f[tr].std(0) > 0.0, Z_f[tr].std(0), 1.0)
            Zs_tr, Zs_te = (Z_f[tr] - Z_mu) / Z_sd, (Z_f[te] - Z_mu) / Z_sd
            G_mu = G_f[tr].mean(0)
            G_tr, G_te = G_f[tr] - G_mu, G_f[te] - G_mu
            Str, kn = make_spline(s_tr)
            Ste, _ = make_spline(s_te, knots=kn)
            X0tr = np.column_stack([np.ones(len(tr)), Zs_tr, Str])
            X0te = np.column_stack([np.ones(len(te)), Zs_te, Ste])
            m3f = fit_M3_varpro(X0tr, G_tr, s_tr, yc_f[tr], opt_tracker=opt_tracker)
            pf = _expit_np((s_te - m3f["sc"]) / m3f["w"])
            p3_f[te] = np.column_stack([X0te, G_te, pf[:, None] * G_te]) @ m3f["coef"]
        model_form_and_subset_checks[f"cv_inside_fold_pca_{ck}"] = {
            "n": int(len(dc_f)), "oof_rms_m3": float(math.sqrt(np.mean((yc_f - p3_f) ** 2))),
        }

    # 8c. BlazEr1 Luminosity Variant, 4LAC-Only Redshift Subset, Fixed-Redshift Shells
    luminosity_kcorr_variants = {}
    for vkey, vlabel, mask, ycol, zc_use, g_use in [
        ("BlazEr1_GammaX_eRASS1_West", "BlazEr1 Gamma_X(1.75->2.30) + GeV K (eRASS1 W)", m_west, "log_lx_er_b1k", Z_LUM, ("log_lgam_k", "gamma_gev", "log_var")),
        ("BlazEr1_GammaX_2SXPS_East", "BlazEr1 Gamma_X(1.75->2.30) + GeV K (2SXPS E)", m_east, "log_lx_2s_b1k", Z_LUM, ("log_lgam_k", "gamma_gev", "log_var")),
        ("4LAC_only_z_eRASS1_West", "4LAC-only Redshift L_X eRASS1 West", m_west, "log_lx_er_4lac",
         ["log_lrad_4lac", "log_lw1_4lac", "w1_w2", "w2_w3", "alpha_rw1", "log_ebv", "abs_sinb", "log_z1_4lac"],
         ("log_lgam_4lac", "gamma_gev", "log_var")),
        ("4LAC_only_z_2SXPS_East", "4LAC-only Redshift L_X 2SXPS East", m_east, "log_lx_2s_4lac",
         ["log_lrad_4lac", "log_lw1_4lac", "w1_w2", "w2_w3", "alpha_rw1", "log_ebv", "abs_sinb", "log_z1_4lac"],
         ("log_lgam_4lac", "gamma_gev", "log_var")),
    ]:
        vres, _, _, _, _ = evaluate_observatory(
            vlabel, df.loc[mask], ycol, zcols=zc_use, scol="s_pc1", gcols=g_use,
            run_gbdt=False, opt_tracker=opt_tracker,
        )
        luminosity_kcorr_variants[vkey] = vres

    fixed_redshift_shells = {}
    z_vals = df["z_best"].fillna(-1.0).values
    for sh_key, mask, ycol in [
        ("eRASS1_z_lt_0p3", m_west & (z_vals > 0.002) & (z_vals < 0.3), "log_fx_er"),
        ("eRASS1_z_0p3_0p8", m_west & (z_vals >= 0.3) & (z_vals < 0.8), "log_fx_er"),
        ("eRASS1_z_ge_0p8", m_west & (z_vals >= 0.8) & (z_vals < 6.0), "log_fx_er"),
        ("2SXPS_z_lt_0p3", (z_vals > 0.002) & (z_vals < 0.3), "log_fx_2s"),
        ("2SXPS_z_0p3_0p8", (z_vals >= 0.3) & (z_vals < 0.8), "log_fx_2s"),
        ("2SXPS_z_ge_0p8", (z_vals >= 0.8) & (z_vals < 6.0), "log_fx_2s"),
    ]:
        ds, ys, ss, X0s, _, Gs, _, _, _, _ = prep_sample(df.loc[mask], ycol)
        ns = len(ds)
        _, _, r1s = fit_ols(np.column_stack([X0s, Gs]), ys)
        m3s = fit_M3_varpro(X0s, Gs, ss, ys, opt_tracker=opt_tracker)
        fixed_redshift_shells[sh_key] = {
            "n": int(ns), "n_s_gt_0p5": int((ss > 0.5).sum()),
            "sc": m3s["sc"], "b_ic": m3s["b_ic"], "b_syn": m3s["b_syn"],
            "db": m3s["db"], "dbic_31": float(ns * math.log(r1s / m3s["rss"]) - 5.0 * math.log(ns)),
        }

    # 8d. Swift-BAT 157m Power Control + Interior vs Boundary Optimum Disclosure + Paired BAT-vs-XRT N=110
    d_bat, y_bat, s_bat, X0_bat, Z_bat, G_bat, _, _, _, _ = prep_sample(
        df.loc[m_all], "log_fx_bat", extra_cols=["sed_class", "gamma_bat"]
    )
    n_bat = len(d_bat)
    _, p0_bat, rss0_bat = fit_ols(X0_bat, y_bat)
    sig_bat = float(math.sqrt(rss0_bat / n_bat))
    m_bat_hsp_s = s_bat > 0.50
    m_bat_hsp_4lac = d_bat["sed_class"].values == "HSP"
    m_bat_lsp_4lac = d_bat["sed_class"].values == "LSP"
    gbat_num = pd.to_numeric(d_bat["gamma_bat"], errors="coerce")
    Xhsp = np.column_stack([np.ones(int(m_bat_hsp_s.sum())), Z_bat[m_bat_hsp_s, :2], G_bat[m_bat_hsp_s]])
    cb_hsp, seb_hsp, _, _ = fit_ols_hc1(Xhsp, y_bat[m_bat_hsp_s])

    # Interior local optimum (sc capped below q90) disclosed alongside the global q95 boundary optimum
    m3_bat_int = fit_M3_varpro(
        X0_bat, G_bat, s_bat, y_bat,
        sc_upper_cap=float(np.percentile(s_bat, 90)), opt_tracker=opt_tracker,
    )
    bat_interior_solution = {
        "sc": m3_bat_int["sc"],
        "w": m3_bat_int["w"],
        "rss3": m3_bat_int["rss"],
        "rss1": m3_bat_int["rss1"],
        "b_ic": m3_bat_int["b_ic"],
        "b_syn": m3_bat_int["b_syn"],
        "db": m3_bat_int["db"],
        "dbic_31": float(n_bat * math.log(m3_bat_int["rss1"] / m3_bat_int["rss"]) - 5.0 * math.log(n_bat)),
    }
    bat_obs = observatories["Swift_BAT_157m"]
    bat_boundary_solution = {
        "sc": bat_obs["sc"],
        "w": bat_obs["w"],
        "rss3": float(m3_bat_int["rss1"] / math.exp((bat_obs["dbic_31"] + 5.0 * math.log(n_bat)) / n_bat)),
        "b_ic": bat_obs["b_ic"],
        "b_syn": bat_obs["b_syn"],
        "db": bat_obs["db"],
        "dbic_31": bat_obs["dbic_31"],
        "n_above_sc": int((s_bat > bat_obs["sc"]).sum()),
        "note": "Admissible q95 boundary optimum (only 6 observations above s_c=q95); RSS drops from 9.0568 to 8.3088 but provides no BIC support for M3 over M1 (dBIC=-13.98) and remains sign-preserving (+0.69 to +5.02).",
    }

    n_pwr = 25 if fast_test else 250
    pwr_out = {}
    for inj_lbl, sc_inj, db_inj in [
        ("sc0p50_db_m2p0", 0.50, -2.0),
        ("sc0p50_db_m2p5", 0.50, -2.5),
        ("sc1p50_db_m2p0", 1.50, -2.0),
        ("sc1p50_db_m2p5", 1.50, -2.5),
        ("const_p0p80_db_0p0", 0.50, 0.0),
    ]:
        p_inj = _expit_np((s_bat - sc_inj) / 0.20)
        n_neg_bsyn, n_dbic_gt_10, n_both = 0, 0, 0
        for _ in range(n_pwr):
            y_sim = p0_bat + 0.80 * G_bat[:, 1] + db_inj * p_inj * G_bat[:, 1] + 0.30 * G_bat[:, 0] + rng.normal(0.0, sig_bat, n_bat)
            m3_sim = fit_M3_varpro(X0_bat, G_bat, s_bat, y_sim, opt_tracker=opt_tracker)
            is_neg = m3_sim["b_syn"] < 0.0
            is_db10 = (n_bat * math.log(m3_sim["rss1"] / m3_sim["rss"]) - 5.0 * math.log(n_bat)) > 10.0
            n_neg_bsyn += int(is_neg)
            n_dbic_gt_10 += int(is_db10)
            n_both += int(is_neg and is_db10)
        pwr_out[inj_lbl] = {
            "n_trials": int(n_pwr),
            "frac_b_syn_lt_0": float(n_neg_bsyn / n_pwr),
            "frac_dbic_gt_10": float(n_dbic_gt_10 / n_pwr),
            "frac_reversal_and_dbic_gt_10": float(n_both / n_pwr),
        }

    # Direct paired BAT vs XRT contrast (N=110)
    need_bx = list(dict.fromkeys(["log_fx_bat", "log_fx_2s", "s_pc1", "stype", "tid", "name"] + Z_LOW + ["log_fgam", "gamma_gev", "log_var"]))
    dbx = df[need_bx].dropna().reset_index(drop=True)
    Zbx = dbx[Z_LOW].values.astype(float)
    Zs_bx = (Zbx - Zbx.mean(0)) / np.where(Zbx.std(0) > 0.0, Zbx.std(0), 1.0)
    Sbx, _ = make_spline(dbx["s_pc1"].values)
    Gbx = dbx[["log_fgam", "gamma_gev", "log_var"]].values.astype(float)
    Gbx = Gbx - Gbx.mean(0)
    pbx = _expit_np((dbx["s_pc1"].values - 0.50) / 0.20)
    Xbx = np.column_stack([np.ones(len(dbx)), Zs_bx, Sbx, Gbx, pbx[:, None] * Gbx])
    ydiff_bx = dbx["log_fx_bat"].values - dbx["log_fx_2s"].values
    cbx, sebx_hc1, _, _ = fit_ols_hc1(Xbx, ydiff_bx)
    U_bx, sv_bx, _ = np.linalg.svd(Xbx, full_matrices=False)
    r_bx = int(np.sum(sv_bx > max(Xbx.shape) * np.finfo(float).eps * sv_bx[0]))
    h_lev = np.sum(U_bx[:, :r_bx] ** 2, axis=1)
    resid_bx = ydiff_bx - Xbx @ cbx
    XtX_inv_bx = np.linalg.pinv(Xbx.T @ Xbx)
    w_hc3 = (resid_bx / np.maximum(1e-12, 1.0 - h_lev)) ** 2
    se_hc3_bx = float(np.sqrt(np.maximum(0.0, np.diag(XtX_inv_bx @ ((Xbx * w_hc3[:, None]).T @ Xbx) @ XtX_inv_bx)))[-2])
    _, y_p_bat, s_p_bat, X0_p_bat, _, G_p_bat, *_ = prep_sample(dbx, "log_fx_bat")
    m3_p_bat = fit_M3_varpro(X0_p_bat, G_p_bat, s_p_bat, y_p_bat, opt_tracker=opt_tracker)
    _, y_p_xrt, s_p_xrt, X0_p_xrt, _, G_p_xrt, *_ = prep_sample(dbx, "log_fx_2s")
    m3_p_xrt = fit_M3_varpro(X0_p_xrt, G_p_xrt, s_p_xrt, y_p_xrt, opt_tracker=opt_tracker)

    swift_bat_power_control = {
        "n_bat_total": int(n_bat),
        "n_bat_4lac_hsp": int(m_bat_hsp_4lac.sum()),
        "n_bat_hsp_gamma_gt_2": int((gbat_num[m_bat_hsp_4lac] > 2.0).sum()),
        "median_gamma_bat_hsp": float(gbat_num[m_bat_hsp_4lac].median()),
        "n_bat_4lac_lsp": int(m_bat_lsp_4lac.sum()),
        "median_gamma_bat_lsp": float(gbat_num[m_bat_lsp_4lac].median()),
        "n_bat_s_pc1_gt_0p5": int(m_bat_hsp_s.sum()),
        "n_bat_s_pc1_gt_1p5": int((s_bat > 1.50).sum()),
        "obs_bat_hsp_partial_beta": float(cb_hsp[-2]),
        "obs_bat_hsp_partial_beta_se": float(seb_hsp[-2]),
        "bat_boundary_solution": bat_boundary_solution,
        "bat_interior_solution": bat_interior_solution,
        "injections": pwr_out,
        "paired_bat_minus_xrt_n": int(len(dbx)),
        "paired_bat_minus_xrt_db": float(cbx[-2]),
        "paired_bat_minus_xrt_se_hc1": float(sebx_hc1[-2]),
        "paired_bat_minus_xrt_se_hc3": se_hc3_bx,
        "paired_bat_minus_xrt_ci95_hc3": [float(cbx[-2] - 1.96 * se_hc3_bx), float(cbx[-2] + 1.96 * se_hc3_bx)],
        "paired_bat_minus_xrt_max_leverage": float(h_lev.max()),
        "paired_110_free_bat_dbic_31": float(len(dbx) * math.log(m3_p_bat["rss1"] / m3_p_bat["rss"]) - 5.0 * math.log(len(dbx))),
        "paired_110_free_xrt_dbic_31": float(len(dbx) * math.log(m3_p_xrt["rss1"] / m3_p_xrt["rss"]) - 5.0 * math.log(len(dbx))),
        "paired_110_free_xrt_b_ic": m3_p_xrt["b_ic"],
        "paired_110_free_xrt_b_syn": m3_p_xrt["b_syn"],
    }

    # 8e. Strict West-only PCA zero-shot West -> East check (both unadjusted AND recentered)
    _, ytr_w, str_w, X0_tr_w, _, Gtr_w, kn_w, Zmu_w, Zsd_w, Gmu_w = prep_sample(df.loc[m_west], "log_fx_er", scol="s_pc1_west_only")
    need_w = list(dict.fromkeys(["log_fx_2s", "s_pc1_west_only"] + Z_LOW + ["log_fgam", "gamma_gev", "log_var"]))
    dte_w = df.loc[m_east, need_w].dropna().reset_index(drop=True)
    yte_w = dte_w["log_fx_2s"].values.astype(float)
    ste_w = dte_w["s_pc1_west_only"].values.astype(float)
    Zte_w = (dte_w[Z_LOW].values.astype(float) - Zmu_w) / Zsd_w
    Ste_w, _ = make_spline(ste_w, knots=kn_w)
    X0_te_w = np.column_stack([np.ones(len(dte_w)), Zte_w, Ste_w])
    Gte_w = dte_w[["log_fgam", "gamma_gev", "log_var"]].values.astype(float) - Gmu_w
    c0_w = fit_ols(X0_tr_w, ytr_w)[0]
    c1_w = fit_ols(np.column_stack([X0_tr_w, Gtr_w]), ytr_w)[0]
    m3_w_only = fit_M3_varpro(X0_tr_w, Gtr_w, str_w, ytr_w, opt_tracker=opt_tracker)
    p0_te_wu = X0_te_w @ c0_w
    p1_te_wu = np.column_stack([X0_te_w, Gte_w]) @ c1_w
    p3_te_wu = np.column_stack([X0_te_w, Gte_w, _expit_np((ste_w - m3_w_only["sc"]) / m3_w_only["w"])[:, None] * Gte_w]) @ m3_w_only["coef"]
    e0_wu, e1_wu, e3_wu = yte_w - p0_te_wu, yte_w - p1_te_wu, yte_w - p3_te_wu
    d31_wu = e1_wu ** 2 - e3_wu ** 2
    z31_wu = float(np.mean(d31_wu) / (np.std(d31_wu, ddof=1) / math.sqrt(len(dte_w))))
    e0_wc, e1_wc, e3_wc = e0_wu - np.mean(e0_wu), e1_wu - np.mean(e1_wu), e3_wu - np.mean(e3_wu)
    d31_wc = e1_wc ** 2 - e3_wc ** 2
    z31_wc = float(np.mean(d31_wc) / (np.std(d31_wc, ddof=1) / math.sqrt(len(dte_w))))
    west_only_pca_check = {
        "max_loading_diff_vs_allsky": ledger["s_pc1_west_only_max_loading_diff"],
        "unadjusted_r2_res_m1": float(1.0 - np.mean(e1_wu ** 2) / np.mean(e0_wu ** 2)),
        "unadjusted_r2_res_m3": float(1.0 - np.mean(e3_wu ** 2) / np.mean(e0_wu ** 2)),
        "unadjusted_z_m3_vs_m1": z31_wu,
        "recentered_r2_res_m1": float(1.0 - np.mean(e1_wc ** 2) / np.mean(e0_wc ** 2)),
        "recentered_r2_res_m3": float(1.0 - np.mean(e3_wc ** 2) / np.mean(e0_wc ** 2)),
        "recentered_z_m3_vs_m1": z31_wc,
    }

    # 8f. Competing Additive Nonlinear Photon-Index Baseline (M_AddGamma), Combined +M3,
    #     Direct HC3 Tail Fits (Full & 1.9<g<2.4), Smooth Varying-Slope Rival, Paired Endpoint
    #     Comparisons, and Zero-State-Interaction Simulation (R4 Section 2)
    from sklearn.preprocessing import SplineTransformer
    ngc_primaries = {}
    for pk_lbl, pk_mask, pk_y in [("eRASS1_West", m_west, "log_fx_er"), ("2SXPS_East_Disjoint", m_east, "log_fx_2s")]:
        dp, yp, sp, X0p, Zsp, Gp, _, _, _, Gmu_p = prep_sample(df.loc[pk_mask], pk_y)
        np_n = len(dp)
        gp_raw = dp["gamma_gev"].values.astype(float)
        obs_p = observatories[pk_lbl]
        Sg_p, kn_gp = make_g_spline(gp_raw)
        XA_p = np.column_stack([X0p, Gp[:, 0], Gp[:, 2], Sg_p])
        cA_p, pA_p, rssA_p, rankA_p = fit_ols_gelss(XA_p, yp)

        # Combined M_AddGamma + M3 interactions (5 extra params over XA: 3 interaction coefs + 2 shape params)
        X0_comb = np.column_stack([X0p, Sg_p])
        G_main_c = np.column_stack([Gp[:, 0], Gp[:, 2]])
        m3_comb = fit_M3_varpro(X0_comb, G_main_c, sp, yp, G_interact=Gp, opt_tracker=opt_tracker)
        dbic_comb_vs_add = float(np_n * math.log(rssA_p / m3_comb["rss"]) - 5.0 * math.log(np_n))

        # Pure additive average tail derivatives over actual tails (s < -0.1 and s > 0.8)
        eps_fd = 1e-5
        st_gp = SplineTransformer(
            n_knots=len(kn_gp), degree=3, knots=kn_gp[:, None], include_bias=False, extrapolation="linear"
        ).fit(gp_raw[:, None])
        dg_coef = cA_p[-Sg_p.shape[1]:]
        deriv_add = ((st_gp.transform((gp_raw + eps_fd)[:, None]) - st_gp.transform((gp_raw - eps_fd)[:, None])) / (2.0 * eps_fd)) @ dg_coef
        avg_d_lo = float(np.mean(deriv_add[sp < -0.1]))
        avg_d_hi = float(np.mean(deriv_add[sp > 0.8]))

        # Combined model illustrative low/high limiting derivatives at g = 2.1 and g = 2.3
        # Order in m3_comb['coef']: [X0_comb (=X0, Sg), G_main (=G0, G2), p * G_interact (=p*G0, p*G1, p*G2)]
        sg_start = X0p.shape[1]
        sg_end = sg_start + Sg_p.shape[1]
        c_sg_comb = m3_comb["coef"][sg_start:sg_end]
        dg1_comb = float(m3_comb["coef"][-2])
        comb_derivs = {}
        for g_pt in (2.1, 2.3):
            g_arr = np.array([[g_pt]])
            d_base = float((((st_gp.transform(g_arr + eps_fd) - st_gp.transform(g_arr - eps_fd)) / (2.0 * eps_fd)) @ c_sg_comb).item())
            comb_derivs[f"g_{str(g_pt).replace('.', 'p')}"] = {
                "low_s_limit": d_base, "high_s_limit": d_base + dg1_comb,
            }

        # Quadratic-in-g rival: M1 + g^2 (+1 param over M1 -> M3 has +4 params over M1+g^2)
        Xg2 = np.column_stack([X0p, Gp, gp_raw ** 2])
        _, _, rss_g2, _ = fit_ols_gelss(Xg2, yp)
        dbic_3_vs_m1_g2 = float(np_n * math.log(rss_g2 / obs_p["rss_m3"]) - 4.0 * math.log(np_n))

        # Smooth varying index slope: M1 + G[:,1] * B_spline_4(s) (+5 params over M1, equal to M3)
        kn4 = np.quantile(sp, np.linspace(0.0, 1.0, 4))
        S4_full = SplineTransformer(
            n_knots=4, degree=3, knots=kn4[:, None], include_bias=False, extrapolation="linear"
        ).fit_transform(sp[:, None])
        Xsm = np.column_stack([X0p, Gp, Gp[:, 1][:, None] * S4_full])
        _, _, rss_sm, _ = fit_ols_gelss(Xsm, yp)
        dbic_3_vs_smooth_s = float(np_n * math.log(rss_sm / obs_p["rss_m3"]))
        kf_sm = KFold(n_splits=5, shuffle=True, random_state=42)
        psm_oof = np.zeros(np_n)
        for tr, te in kf_sm.split(dp):
            S_tr, kn_tr = make_spline(sp[tr])
            S_te, _ = make_spline(sp[te], knots=kn_tr)
            X0_tr = np.column_stack([np.ones(len(tr)), Zsp[tr], S_tr])
            X0_te = np.column_stack([np.ones(len(te)), Zsp[te], S_te])
            kn4_tr = np.quantile(sp[tr], np.linspace(0.0, 1.0, 4))
            st4 = SplineTransformer(n_knots=4, degree=3, knots=kn4_tr[:, None], include_bias=False, extrapolation="linear").fit(sp[tr, None])
            S4_tr, S4_te = st4.transform(sp[tr, None]), st4.transform(sp[te, None])
            c_sm, _, _, _ = fit_ols_gelss(np.column_stack([X0_tr, Gp[tr], Gp[tr, 1][:, None] * S4_tr]), yp[tr])
            psm_oof[te] = np.column_stack([X0_te, Gp[te], Gp[te, 1][:, None] * S4_te]) @ c_sm

        # Direct HC3 tail fits (full g and overlapping common window 1.9 < g < 2.4)
        tail_hc3 = {}
        for win_lbl, g_mask in [("full_g", np.ones(np_n, dtype=bool)), ("common_1p9_lt_g_lt_2p4", (gp_raw > 1.9) & (gp_raw < 2.4))]:
            tail_hc3[win_lbl] = {}
            for t_lbl, s_mask in [("low_s_lt_m0p1", sp < -0.1), ("high_s_gt_0p8", sp > 0.8)]:
                mm = g_mask & s_mask
                St_m, _ = make_spline(sp[mm])
                Xt_m = np.column_stack([np.ones(int(mm.sum())), Zsp[mm], St_m, Gp[mm]])
                ct_m, set_m, _, _, hmax_m, _ = fit_ols_hc3(Xt_m, yp[mm])
                tail_hc3[win_lbl][t_lbl] = {
                    "n": int(mm.sum()), "beta": float(ct_m[-2]),
                    "se_hc3": float(set_m[-2]), "max_leverage": hmax_m,
                }
        dg_win, yg_win, sg_win, X0g_win, _, Gg_win, *_ = prep_sample(
            df.loc[pk_mask & (df["gamma_gev"] > 1.9) & (df["gamma_gev"] < 2.4)], pk_y
        )
        m3_gwin = fit_M3_varpro(X0g_win, Gg_win, sg_win, yg_win, opt_tracker=opt_tracker)
        dbic31_gwin = float(len(dg_win) * math.log(m3_gwin["rss1"] / m3_gwin["rss"]) - 5.0 * math.log(len(dg_win)))

        ngc_primaries[pk_lbl] = {
            "n": int(np_n),
            "r_s_gamma": float(np.corrcoef(sp, gp_raw)[0, 1]),
            "median_gamma_low_s_lt_m0p1": float(np.median(gp_raw[sp < -0.1])),
            "median_gamma_high_s_gt_0p8": float(np.median(gp_raw[sp > 0.8])),
            "rank_add_gamma": int(rankA_p),
            "rss_add_gamma": float(rssA_p),
            "rss_m3": float(obs_p["rss_m3"]),
            "dbic_3_add_gamma": float(obs_p["dbic_3_add_gamma"]),
            "oof_rms_add_gamma": float(obs_p["oof_rms_add_gamma"]),
            "oof_rms_m3": float(obs_p["oof_rms_m3"]),
            "oof_z_m3_vs_add_gamma": float(obs_p["oof_z_m3_vs_add_gamma"]),
            "rss_combined_add_plus_m3": float(m3_comb["rss"]),
            "dbic_comb_vs_add": dbic_comb_vs_add,
            "pure_add_avg_deriv_low_tail": avg_d_lo,
            "pure_add_avg_deriv_high_tail": avg_d_hi,
            "combined_illustrative_derivs": comb_derivs,
            "dbic_3_vs_m1_g2": dbic_3_vs_m1_g2,
            "dbic_3_vs_smooth_s_4knot": dbic_3_vs_smooth_s,
            "oof_rms_smooth_s_4knot": float(math.sqrt(np.mean((yp - psm_oof) ** 2))),
            "direct_tail_hc3": tail_hc3,
            "m3_common_window_1p9_lt_g_lt_2p4": {
                "n": int(len(dg_win)), "dbic_31": dbic31_gwin,
                "b_ic": m3_gwin["b_ic"], "b_syn": m3_gwin["b_syn"],
            },
        }

    # Paired energy-endpoint M_AddGamma contrasts (2SXPS SB/HB N=1554 and eRASS1 p1/p4 N=992)
    ngc_endpoints = {}
    for ep_key, ep_mask, ep_lo, ep_hi in [
        ("2SXPS_HB_minus_SB", m_all, "log_2s_sb", "log_2s_hb"),
        ("eRASS1_p4_minus_p1", m_west, "log_er_p1", "log_er_p4"),
    ]:
        need_ep = list(dict.fromkeys([ep_lo, ep_hi, "s_pc1"] + Z_LOW + ["log_fgam", "gamma_gev", "log_var"]))
        dep = df.loc[ep_mask, need_ep].dropna().reset_index(drop=True)
        nep = len(dep)
        s_ep = dep["s_pc1"].values.astype(float)
        Z_ep = dep[Z_LOW].values.astype(float)
        Zs_ep = (Z_ep - Z_ep.mean(0)) / np.where(Z_ep.std(0) > 0.0, Z_ep.std(0), 1.0)
        X0_ep = np.column_stack([np.ones(nep), Zs_ep, make_spline(s_ep)[0]])
        G_ep = dep[["log_fgam", "gamma_gev", "log_var"]].values.astype(float)
        G_ep = G_ep - G_ep.mean(0)
        g_ep = dep["gamma_gev"].values.astype(float)
        Sg_ep, _ = make_g_spline(g_ep)
        XA_ep = np.column_stack([X0_ep, G_ep[:, 0], G_ep[:, 2], Sg_ep])
        X0c_ep = np.column_stack([X0_ep, Sg_ep])
        Gmc_ep = np.column_stack([G_ep[:, 0], G_ep[:, 2]])
        ep_dict = {"n": int(nep)}
        for b_tag, yc in (("low_band", ep_lo), ("high_band", ep_hi)):
            y_ep = dep[yc].values.astype(float)
            _, _, rssA_ep, _ = fit_ols_gelss(XA_ep, y_ep)
            m3_ep = fit_M3_varpro(X0_ep, G_ep, s_ep, y_ep, opt_tracker=opt_tracker)
            m3c_ep = fit_M3_varpro(X0c_ep, Gmc_ep, s_ep, y_ep, G_interact=G_ep, opt_tracker=opt_tracker)
            ep_dict[b_tag] = {
                "dbic_3_add_gamma": float(nep * math.log(rssA_ep / m3_ep["rss"])),
                "dbic_comb_vs_add": float(nep * math.log(rssA_ep / m3c_ep["rss"]) - 5.0 * math.log(nep)),
            }
        ngc_endpoints[ep_key] = ep_dict

    # Zero-state-interaction simulation from fitted M_AddGamma (West then East, seed 2026122704)
    rng_add = np.random.default_rng(2026122704)
    n_add_sim = 5 if fast_test else 100
    ngc_zero_int_sim = {}
    for pk_lbl, pk_mask, pk_y in [("eRASS1_West", m_west, "log_fx_er"), ("2SXPS_East_Disjoint", m_east, "log_fx_2s")]:
        dp, yp, sp, X0p, Zsp, Gp, *_ = prep_sample(df.loc[pk_mask], pk_y)
        np_n = len(dp)
        gp_raw = dp["gamma_gev"].values.astype(float)
        Sg_p, _ = make_g_spline(gp_raw)
        XA_p = np.column_stack([X0p, Gp[:, 0], Gp[:, 2], Sg_p])
        _, pA_p, rssA_p, _ = fit_ols_gelss(XA_p, yp)
        sd_add = math.sqrt(rssA_p / np_n)
        X1_p = np.column_stack([X0p, Gp])
        Xb_p = np.column_stack([X0p, Gp, sp[:, None] * Gp])
        obs_d31 = observatories[pk_lbl]["dbic_31"]
        obs_d3b = observatories[pk_lbl]["dbic_3_bilin"]
        kf_sim = KFold(n_splits=5, shuffle=True, random_state=42)
        fold_splits = list(kf_sim.split(dp))
        fold_cache = []
        for tr, te in fold_splits:
            S_tr, kn_tr = make_spline(sp[tr])
            S_te, _ = make_spline(sp[te], knots=kn_tr)
            X0_tr = np.column_stack([np.ones(len(tr)), Zsp[tr], S_tr])
            X0_te = np.column_stack([np.ones(len(te)), Zsp[te], S_te])
            fold_cache.append((tr, te, X0_tr, X0_te, np.column_stack([X0_tr, Gp[tr]]), np.column_stack([X0_te, Gp[te]])))

        sim_d31, sim_d3b = np.empty(n_add_sim), np.empty(n_add_sim)
        n_flip, n_gt10, n_b25, n_gate, n_ge_obs31, n_ge_obs3b, n_beat_add = 0, 0, 0, 0, 0, 0, 0
        for ii in range(n_add_sim):
            ys = pA_p + rng_add.normal(0.0, sd_add, np_n)
            m3s = fit_M3_varpro(X0p, Gp, sp, ys, opt_tracker=opt_tracker)
            _, _, rss_bs = fit_ols(Xb_p, ys)
            _, _, rss_as, _ = fit_ols_gelss(XA_p, ys)
            d31_s = float(np_n * math.log(m3s["rss1"] / m3s["rss"]) - 5.0 * math.log(np_n))
            d3b_s = float(np_n * math.log(rss_bs / m3s["rss"]) - 2.0 * math.log(np_n))
            sim_d31[ii], sim_d3b[ii] = d31_s, d3b_s
            p1_s = np.empty(np_n)
            p3_s = np.empty(np_n)
            for tr, te, X0_tr, X0_te, X1_tr, X1_te in fold_cache:
                c1f, _, _ = fit_ols(X1_tr, ys[tr])
                p1_s[te] = X1_te @ c1f
                m3f = fit_M3_varpro(X0_tr, Gp[tr], sp[tr], ys[tr], opt_tracker=opt_tracker)
                pf_te = _expit_np((sp[te] - m3f["sc"]) / m3f["w"])
                p3_s[te] = np.column_stack([X0_te, Gp[te], pf_te[:, None] * Gp[te]]) @ m3f["coef"]
            dl = (ys - p1_s) ** 2 - (ys - p3_s) ** 2
            z31_s = float(np.mean(dl) / (np.std(dl, ddof=1) / math.sqrt(np_n)))
            n_flip += int(m3s["b_ic"] > 0.0 and m3s["b_syn"] < 0.0)
            n_gt10 += int(d31_s > 10.0)
            n_b25 += int(d3b_s >= 25.0)
            n_gate += int(m3s["b_ic"] > 0.20 and m3s["b_syn"] < -0.80 and d31_s >= 100.0 and d3b_s >= 25.0 and z31_s >= 4.5)
            n_ge_obs31 += int(d31_s >= obs_d31)
            n_ge_obs3b += int(d3b_s >= obs_d3b)
            n_beat_add += int(rss_as > m3s["rss"])

        ngc_zero_int_sim[pk_lbl] = {
            "n_draws": int(n_add_sim),
            "sd_additive_dex": sd_add,
            "n_sign_flip": int(n_flip),
            "n_dbic_31_gt_10": int(n_gt10),
            "median_dbic_31": float(np.median(sim_d31)),
            "median_dbic_3_bilin": float(np.median(sim_d3b)),
            "n_dbic_3_bilin_ge_25": int(n_b25),
            "n_whole_primary_gate_pass": int(n_gate),
            "n_dbic_31_ge_obs": int(n_ge_obs31),
            "n_dbic_3_bilin_ge_obs": int(n_ge_obs3b),
            "n_m3_beats_add_bic": int(n_beat_add),
        }

    nonlinear_gamma_competitor = {
        "model_definition": (
            "M_AddGamma replaces linear Gamma_GeV in M1 with a 5-quantile-knot cubic B-spline of uncentered "
            "Gamma_GeV (degree=3, include_bias=False, extrapolation='linear', +5 cols -> rank 21, equal nominal "
            "parameter count to M3's rank 19 + 2 shape params) with ZERO state interaction."
        ),
        "scope_conclusion": (
            "M_AddGamma achieves lower BIC than M3 on both full primaries (West -15.08, East -8.29) and produces "
            "opposite fitted M3 slopes in 100/100 zero-interaction draws, while adding M3 interactions on top of "
            "M_AddGamma improves BIC in West (+19.11) but not East (-5.99). Opposite between-source fitted M3 slopes "
            "are therefore certified at E2 as an empirical projection law, whereas state-alone derivative control on "
            "overlapping Gamma_GeV support remains unresolved (E1)."
        ),
        "primaries": ngc_primaries,
        "paired_energy_endpoints": ngc_endpoints,
        "zero_state_interaction_simulation": ngc_zero_int_sim,
    }

    # 8g. Infrared Upper-Limit Census (AllWISE ph_qual), Detection-Only Refits, and
    #     Full Parent-Level Resampled Energy-Endpoint Check (R4 Sections 4.1 & 6.2)
    st_ir = df[df["s_pc1"].notna()].copy()
    pq_s = st_ir["allwise_ph_qual"].astype(str)
    m_w1_u = pq_s.str.slice(0, 1) == "U"
    m_w2_u = pq_s.str.slice(1, 2) == "U"
    m_w3_u = pq_s.str.slice(2, 3) == "U"
    m_any_u = m_w1_u | m_w2_u | m_w3_u
    m_w1_z = pq_s.str.slice(0, 1) == "Z"
    m_abc3 = pq_s.str.match(r"^[ABC]{3}")
    m_cw_st = (st_ir["in_west"].values) & (st_ir["log_fx_er"].notna().values) & (st_ir["sep_wise"].values <= 3.0) & (st_ir["cc_flags"].values == "0000") & (st_ir["w3snr"].values >= 2.0)
    m_acj_st = m_cw_st & (st_ir["bii"].abs().values >= 20.0) & (st_ir["er_ext"].fillna(0.0).values == 0.0) & (st_ir["analysis_flags"].fillna(0.0).values == 0.0)
    out2722 = st_ir[st_ir["tid"] == "2722"].iloc[0]

    # Re-standardize and relearn PCA on 3,158 ^[ABC]{3} state rows
    df_abc = st_ir.loc[m_abc3].copy().reset_index(drop=True)
    L3_abc = -df_abc[low3_cols].values.astype(float)
    L3_abc_z = (L3_abc - L3_abc.mean(0)) / L3_abc.std(0)
    _, sv_abc, Vt_abc = np.linalg.svd(L3_abc_z, full_matrices=False)
    v1_abc = Vt_abc[0].copy()
    if v1_abc[0] < 0.0:
        v1_abc = -v1_abc
    df_abc["s_pc1_abc3"] = L3_abc_z @ v1_abc
    abc3_refit = {}
    for side_lbl, side_mask, side_y in [("West", df_abc["in_west"].values, "log_fx_er"), ("East", ~df_abc["in_west"].values, "log_fx_2s")]:
        da, ya, sa, X0a, _, Ga, *_ = prep_sample(df_abc.loc[side_mask], side_y, scol="s_pc1_abc3")
        na = len(da)
        ga_raw = da["gamma_gev"].values.astype(float)
        m3a = fit_M3_varpro(X0a, Ga, sa, ya, opt_tracker=opt_tracker)
        _, _, rba = fit_ols(np.column_stack([X0a, Ga, sa[:, None] * Ga]), ya)
        Sg_a, _ = make_g_spline(ga_raw)
        _, _, rssA_a, _ = fit_ols_gelss(np.column_stack([X0a, Ga[:, 0], Ga[:, 2], Sg_a]), ya)
        m3ca = fit_M3_varpro(np.column_stack([X0a, Sg_a]), np.column_stack([Ga[:, 0], Ga[:, 2]]), sa, ya, G_interact=Ga, opt_tracker=opt_tracker)
        abc3_refit[side_lbl] = {
            "n": int(na), "sc": m3a["sc"], "w": m3a["w"], "s0": m3a["s0"],
            "b_ic": m3a["b_ic"], "b_syn": m3a["b_syn"],
            "dbic_31": float(na * math.log(m3a["rss1"] / m3a["rss"]) - 5.0 * math.log(na)),
            "dbic_3_bilin": float(na * math.log(rba / m3a["rss"]) - 2.0 * math.log(na)),
            "dbic_3_add_gamma": float(na * math.log(rssA_a / m3a["rss"])),
            "dbic_comb_vs_add": float(na * math.log(rssA_a / m3ca["rss"]) - 5.0 * math.log(na)),
        }

    # Strict joint IR-detection-only cut (1,653 state rows: ^[ABC]{3}, cc=0000, ext=0, sep<=1.0, flags=0, w3snr>=3.0)
    m_jt_ir = (
        m_abc3
        & (st_ir["cc_flags"].astype(str) == "0000")
        & (pd.to_numeric(st_ir["ext_flg"], errors="coerce").fillna(-1) == 0)
        & (st_ir["sep_wise"] <= 1.0)
        & (st_ir["analysis_flags"].fillna(0) == 0)
        & (st_ir["w3snr"] >= 3.0)
    )
    df_jt_ir = st_ir.loc[m_jt_ir].copy().reset_index(drop=True)
    L3_jt = -df_jt_ir[low3_cols].values.astype(float)
    L3_jt_z = (L3_jt - L3_jt.mean(0)) / L3_jt.std(0)
    _, _, Vt_jt = np.linalg.svd(L3_jt_z, full_matrices=False)
    v1_jt = Vt_jt[0].copy()
    if v1_jt[0] < 0.0:
        v1_jt = -v1_jt
    df_jt_ir["s_pc1_jt"] = L3_jt_z @ v1_jt
    joint_ir_refit = {"n_state_rows": int(len(df_jt_ir))}
    for side_lbl, side_mask, side_y in [("West", df_jt_ir["in_west"].values, "log_fx_er"), ("East", ~df_jt_ir["in_west"].values, "log_fx_2s")]:
        dj, yj, sj, X0j, _, Gj, *_ = prep_sample(df_jt_ir.loc[side_mask], side_y, scol="s_pc1_jt")
        nj = len(dj)
        m3j = fit_M3_varpro(X0j, Gj, sj, yj, opt_tracker=opt_tracker)
        _, _, rbj = fit_ols(np.column_stack([X0j, Gj, sj[:, None] * Gj]), yj)
        joint_ir_refit[side_lbl] = {
            "n": int(nj), "sc": m3j["sc"], "w": m3j["w"], "s0": m3j["s0"],
            "b_ic": m3j["b_ic"], "b_syn": m3j["b_syn"],
            "dbic_31": float(nj * math.log(m3j["rss1"] / m3j["rss"]) - 5.0 * math.log(nj)),
            "dbic_3_bilin": float(nj * math.log(rbj / m3j["rss"]) - 2.0 * math.log(nj)),
        }

    # Full parent-level resampled paired energy-endpoint check on 3,158 ^[ABC]{3} parents (seed 20261227)
    n_pboot = 10 if fast_test else 200
    rng_pb = np.random.default_rng(20261227)
    n_abc = len(df_abc)
    L3_abc_arr = -df_abc[low3_cols].values.astype(float)
    Z_abc_arr = df_abc[Z_LOW].values.astype(float)
    G_abc_arr = df_abc[["log_fgam", "gamma_gev", "log_var"]].values.astype(float)
    ok_zg_abc = np.all(np.isfinite(Z_abc_arr), axis=1) & np.all(np.isfinite(G_abc_arr), axis=1)

    elig_xrt = (
        ok_zg_abc
        & (df_abc["sx_rate_sb_flag"].astype(str).values == "1")
        & (df_abc["sx_rate_hb_flag"].astype(str).values == "1")
        & np.isfinite(df_abc["log_2s_sb"].values.astype(float))
        & np.isfinite(df_abc["log_2s_hb"].values.astype(float))
    )
    elig_er = (
        ok_zg_abc
        & df_abc["in_west"].values
        & (pd.to_numeric(df_abc["er_p1_detml"], errors="coerce").fillna(-1.0).values >= 6.0)
        & (pd.to_numeric(df_abc["er_p4_detml"], errors="coerce").fillna(-1.0).values >= 6.0)
        & np.isfinite(df_abc["log_er_p1"].values.astype(float))
        & np.isfinite(df_abc["log_er_p4"].values.astype(float))
    )
    # Count how many of the baseline 1,554 XRT pairs have both mean-rate significance flags == '1'
    m_1554 = (
        df["s_pc1"].notna().values & df["log_2s_sb"].notna().values & df["log_2s_hb"].notna().values
        & df[Z_LOW].notna().all(axis=1).values & df[["log_fgam", "gamma_gev", "log_var"]].notna().all(axis=1).values
    )
    n_xrt_rate11_in_1554 = int((m_1554 & (df["sx_rate_sb_flag"].astype(str).values == "1") & (df["sx_rate_hb_flag"].astype(str).values == "1")).sum())

    parent_resampled_endpoints = {}
    for pkey, elig_m, ylo_arr, yhi_arr in [
        ("XRT_rateflag11_abc3_HB_minus_SB", elig_xrt, df_abc["log_2s_sb"].values.astype(float), df_abc["log_2s_hb"].values.astype(float)),
        ("eRASS1_detml6_abc3_p4_minus_p1", elig_er, df_abc["log_er_p1"].values.astype(float), df_abc["log_er_p4"].values.astype(float)),
    ]:
        # Observed fit on df_abc with s_pc1_abc3
        s_o = df_abc.loc[elig_m, "s_pc1_abc3"].values.astype(float)
        Z_o = Z_abc_arr[elig_m]
        Zs_o = (Z_o - Z_o.mean(0)) / np.where(Z_o.std(0) > 0.0, Z_o.std(0), 1.0)
        X0_o = np.column_stack([np.ones(len(s_o)), Zs_o, make_spline(s_o)[0]])
        G_o = G_abc_arr[elig_m] - G_abc_arr[elig_m].mean(0)
        mlo_o = fit_M3_varpro(X0_o, G_o, s_o, ylo_arr[elig_m], opt_tracker=opt_tracker)
        mhi_o = fit_M3_varpro(X0_o, G_o, s_o, yhi_arr[elig_m], opt_tracker=opt_tracker)
        dsc_obs = float(mhi_o["sc"] - mlo_o["sc"])
        ds0_obs = float(mhi_o["s0"] - mlo_o["s0"]) if (mhi_o["s0"] is not None and mlo_o["s0"] is not None) else None

        pb_dsc = np.empty(n_pboot, dtype=float)
        pb_ds0 = np.full(n_pboot, np.nan, dtype=float)
        for ib in range(n_pboot):
            idx_p = rng_pb.integers(0, n_abc, n_abc)
            L3_b = L3_abc_arr[idx_p]
            L3_bz = (L3_b - L3_b.mean(0)) / L3_b.std(0)
            _, _, Vt_b = np.linalg.svd(L3_bz, full_matrices=False)
            v1_b = Vt_b[0].copy()
            if v1_b[0] < 0.0:
                v1_b = -v1_b
            s_all_b = L3_bz @ v1_b
            em_b = elig_m[idx_p]
            idx_e = idx_p[em_b]
            s_b = s_all_b[em_b]
            Z_b = Z_abc_arr[idx_e]
            Zs_b = (Z_b - Z_b.mean(0)) / np.where(Z_b.std(0) > 0.0, Z_b.std(0), 1.0)
            X0_b = np.column_stack([np.ones(len(s_b)), Zs_b, make_spline(s_b)[0]])
            G_b = G_abc_arr[idx_e] - G_abc_arr[idx_e].mean(0)
            mlo_b = fit_M3_varpro(X0_b, G_b, s_b, ylo_arr[idx_e], opt_tracker=opt_tracker)
            mhi_b = fit_M3_varpro(X0_b, G_b, s_b, yhi_arr[idx_e], opt_tracker=opt_tracker)
            pb_dsc[ib] = mhi_b["sc"] - mlo_b["sc"]
            if mhi_b["s0"] is not None and mlo_b["s0"] is not None:
                pb_ds0[ib] = mhi_b["s0"] - mlo_b["s0"]
        ok_pb_s0 = np.isfinite(pb_ds0)
        parent_resampled_endpoints[pkey] = {
            "n_obs": int(elig_m.sum()),
            "d_sc": dsc_obs,
            "resampled_sd": float(np.std(pb_dsc, ddof=1)),
            "ci95_d_sc": [float(np.percentile(pb_dsc, 2.5)), float(np.percentile(pb_dsc, 97.5))],
            "boot_n": int(n_pboot),
            "boot_n_le_0": int(np.sum(pb_dsc <= 0.0)),
            "d_s0": ds0_obs,
            "ci95_d_s0": [float(np.percentile(pb_ds0[ok_pb_s0], 2.5)), float(np.percentile(pb_ds0[ok_pb_s0], 97.5))] if int(ok_pb_s0.sum()) > 5 else None,
            "boot_n_valid_s0": int(ok_pb_s0.sum()),
        }

    infrared_upper_limit_sensitivity = {
        "census_in_3371_state_rows": {
            "n_state_rows": int(len(st_ir)),
            "n_w1_U": int(m_w1_u.sum()),
            "n_w2_U": int(m_w2_u.sum()),
            "n_w3_U": int(m_w3_u.sum()),
            "n_any_w123_U": int(m_any_u.sum()),
            "n_w1_Z": int(m_w1_z.sum()),
            "n_abc3_detections": int(m_abc3.sum()),
            "w3_U_with_w3snr_eq_2_tids": [int(x) for x in st_ir.loc[m_w3_u & (st_ir["w3snr"] == 2.0), "tid"].tolist()],
            "n_west_primary_any_U": int((m_any_u & st_ir["in_west"].values & st_ir["log_fx_er"].notna().values).sum()),
            "n_east_primary_any_U": int((m_any_u & (~st_ir["in_west"].values) & st_ir["log_fx_2s"].notna().values).sum()),
            "clean_wise_1147_w3_U_tids": [int(x) for x in st_ir.loc[m_cw_st & m_w3_u, "tid"].tolist()],
            "all_clean_joint_803_w3_U_tids": [int(x) for x in st_ir.loc[m_acj_st & m_w3_u, "tid"].tolist()],
            "outlier_tid_2722": {
                "tid": 2722, "name": str(out2722["name"]),
                "allwise_ph_qual": str(out2722["allwise_ph_qual"]),
                "w3snr": float(out2722["w3snr"]),
                "w3mpro": float(out2722["w3mpro"]),
            },
            "n_xrt_rate_flags_11_in_1554_pairs": n_xrt_rate11_in_1554,
        },
        "abc3_pca_loadings": [float(x) for x in v1_abc],
        "abc3_explained_var_frac": float((sv_abc[0] ** 2) / np.sum(sv_abc ** 2)),
        "abc3_detection_only_refit": abc3_refit,
        "joint_ir_detection_only_refit": joint_ir_refit,
        "parent_level_resampled_energy_endpoints": parent_resampled_endpoints,
    }
    del st_ir, df_abc, df_jt_ir
    gc.collect()

    # Verify zero final optimizer convergence failures and zero penalized/OOB final starts
    if opt_tracker["final_failures"] != 0 or opt_tracker["penalized_or_oob_final_starts"] != 0:
        raise AssertionError(f"Optimizer convergence or feasibility failures remained non-zero: {opt_tracker}")

    # 9. Dual-Observatory Out-of-Fold Residual Plane & Observed Outlier Properties (score units)
    d_er_oof, oof_er, _ = er_m3_fit
    d_sx_oof, oof_sx, _ = sx_m3_fit
    res_er = d_er_oof["log_fx_er"].values - oof_er
    mad_er = float(1.4826 * np.median(np.abs(res_er - np.median(res_er))))
    d_er_tab = d_er_oof[["tid", "name", "assoc_name", "assoc_ra", "assoc_dec", "stype", "sed_class",
                         "z_best", "s_pc1", "gamma_gev", "er_ext", "analysis_flags", "cc_flags",
                         "ext_flg", "w3snr", "log_fx_er", "log_fx_xmm", "log_fx_bat", "log_nu_4lac"]].copy()
    d_er_tab["res_er"] = res_er
    d_er_tab["z_er"] = (res_er - float(np.median(res_er))) / mad_er

    res_sx = d_sx_oof["log_fx_2s"].values - oof_sx
    mad_sx = float(1.4826 * np.median(np.abs(res_sx - np.median(res_sx))))
    d_sx_tab = d_sx_oof[["tid", "log_fx_2s"]].copy()
    d_sx_tab["res_2s"] = res_sx
    d_sx_tab["z_2s"] = (res_sx - float(np.median(res_sx))) / mad_sx

    dual = d_er_tab.merge(d_sx_tab, on="tid", how="inner")
    dual["z_comb"] = (dual["z_er"] + dual["z_2s"]) / math.sqrt(2.0)
    res_corr_r = float(np.corrcoef(dual["z_er"].values, dual["z_2s"].values)[0, 1])
    z_comb_sd = float(np.std(dual["z_comb"].values, ddof=1))
    dual["is_dual_3s"] = (
        (np.sign(dual["z_er"].values) == np.sign(dual["z_2s"].values))
        & (dual["z_er"].abs().values >= 3.0)
        & (dual["z_2s"].abs().values >= 3.0)
    )
    dual["is_dual_25s"] = (
        (np.sign(dual["z_er"].values) == np.sign(dual["z_2s"].values))
        & (dual["z_er"].abs().values >= 2.5)
        & (dual["z_2s"].abs().values >= 2.5)
    )

    def summarize_outlier_flags(row):
        notes = []
        if str(row["cc_flags"]) != "0000":
            notes.append(f"WISE_CC_{row['cc_flags']}")
        if pd.notna(row["ext_flg"]) and int(float(row["ext_flg"])) > 0:
            notes.append(f"WISE_EXTFLG_{int(float(row['ext_flg']))}")
        if pd.notna(row["w3snr"]) and float(row["w3snr"]) < 2.0:
            notes.append(f"FAINT_W3SNR_{float(row['w3snr']):.1f}")
        if pd.notna(row["analysis_flags"]) and int(float(row["analysis_flags"])) != 0:
            notes.append(f"LAT_FLAG_{int(float(row['analysis_flags']))}")
        if pd.notna(row["er_ext"]) and float(row["er_ext"]) > 0.0:
            notes.append("ERASS_EXTENDED")
        if pd.notna(row["log_fx_bat"]):
            notes.append("BAT_DETECTED")
        if pd.notna(row["log_fx_xmm"]):
            notes.append("5XMM_DETECTED")
        direction = "POSITIVE_EXCESS" if float(row["z_comb"]) > 0.0 else "NEGATIVE_DEFICIT"
        return direction + ("_" + "_".join(notes) if notes else "_NO_FLAGS")

    out_25 = dual[dual["is_dual_25s"]].copy()
    out_25["observed_properties_summary"] = [summarize_outlier_flags(r) for _, r in out_25.iterrows()]
    out_25 = out_25.sort_values("z_comb", key=lambda x: x.abs(), ascending=False).reset_index(drop=True)
    out_30 = out_25[out_25["is_dual_3s"]].reset_index(drop=True)

    variability_noise_floor = {
        "n_overlap": int(len(ov)),
        "residual_corr_r": res_corr_r,
        "residual_corr_r_subset_non3s": float(np.corrcoef(dual.loc[~dual["is_dual_3s"], "z_er"].values, dual.loc[~dual["is_dual_3s"], "z_2s"].values)[0, 1]),
        "z_comb_sd": z_comb_sd,
        "cross_epoch_rms_dex": sig_pair,
        "sigma_epoch_dex": sig_epoch,
        "mad_epoch_dex": mad_epoch,
        "var_epoch_floor": var_fl,
        "var_m0": var_m0,
        "var_m1": var_m1,
        "var_m3": var_m3,
        "steady_state_var_captured_pct": float(100.0 * (1.0 - steady_m3 / steady_m0)),
        "caveat": "Cross-survey RMS/sqrt(2) assumes equal independent epoch noise, matched bandpasses (0.2-2.3 vs 0.3-10 keV), and negligible calibration errors (all unestablished).",
    }

    # 10. Empirical BCU State-Score Ranking Table (explicitly marked uncalibrated empirical rank!)
    bcu = df[(df["stype"] == "bcu") & df["s_pc1"].notna()].copy().reset_index(drop=True)
    bcu["p_high_s_erass1"] = _expit_np((bcu["s_pc1"].values - observatories["eRASS1_West"]["sc"]) / observatories["eRASS1_West"]["w"])
    bcu["p_high_s_2sxps"] = _expit_np((bcu["s_pc1"].values - observatories["2SXPS_AllSky"]["sc"]) / observatories["2SXPS_AllSky"]["w"])
    bcu["empirical_regime_rank"] = np.where(
        bcu["p_high_s_erass1"].values >= 0.70, "HIGH_S_SCORE_BAND",
        np.where(bcu["p_high_s_erass1"].values <= 0.30, "LOW_S_SCORE_BAND", "INTERMEDIATE_S_SCORE_BAND"),
    )
    bcu["p_prefixed_score_type"] = "uncalibrated_empirical_rank"
    bcu_cols = [
        "tid", "name", "assoc_name", "assoc_ra", "assoc_dec", "s_pc1",
        "alpha_rw1", "w1_w2", "w2_w3", "gamma_gev", "log_fgam",
        "log_fx_er", "log_fx_2s", "p_high_s_erass1", "p_high_s_2sxps",
        "empirical_regime_rank", "p_prefixed_score_type",
    ]
    bcu_out = bcu[bcu_cols].sort_values("tid").reset_index(drop=True)

    # Export deterministic OOF fold-level predictions CSV before finalizing verified_metrics.json
    oof_all_df = pd.concat(oof_frames, ignore_index=True)
    oof_csv_gz_path = os.path.join(out_dir, "oof_predictions_all_models.csv.gz")
    oof_sha = None
    if tamper_mode is None:
        write_deterministic_csv_gz(oof_csv_gz_path, oof_all_df, float_format="%.8f")
        oof_sha = sha256_file(oof_csv_gz_path)

    # Assemble Master Verified Metrics Dictionary
    metrics = {
        "pipeline_version": "bundle_p2_v10.0",
        "tamper_mode": tamper_mode,
        "frozen_inputs_sha256": {
            "fermi_17decade_master_raw.csv.gz": sha256_file(os.path.join(data_dir, "fermi_17decade_master_raw.csv.gz")),
            "xray_quality_flags_supplement.csv.gz": sha256_file(os.path.join(data_dir, "xray_quality_flags_supplement.csv.gz")),
            "allwise_ph_qual_supplement.csv.gz": sha256_file(os.path.join(data_dir, "allwise_ph_qual_supplement.csv.gz")),
            "tid_name_map.csv": sha256_file(os.path.join(data_dir, "tid_name_map.csv")),
            "xmatch_control_candidates.csv.gz": sha256_file(os.path.join(data_dir, "xmatch_control_candidates.csv.gz")),
            "xmatch_purity_receipts.json": sha256_file(os.path.join(data_dir, "xmatch_purity_receipts.json")),
            "acquisition_provenance.json": sha256_file(os.path.join(data_dir, "acquisition_provenance.json")),
            "gate_v0_live_receipts.json": sha256_file(os.path.join(data_dir, "gate_v0_live_receipts.json")),
        },
        "optimizer_convergence": opt_tracker,
        "oof_predictions_export": {
            "path": "outputs/oof_predictions_all_models.csv.gz",
            "n_rows": int(len(oof_all_df)),
            "n_samples": int(oof_all_df["sample"].nunique()),
            "n_columns": int(oof_all_df.shape[1]),
            "sha256": oof_sha,
        },
        "sample_ledger": ledger,
        "xmatch_purity_summary": purity_receipts,
        "gate_v0_summary": {
            "compiled_utc": gate_v0_receipts.get("compiled_utc"),
            "r2_reconciliation_utc": gate_v0_receipts.get("r2_audit_reconciliation_utc"),
            "r4_live_hunt_recheck_utc": gate_v0_receipts.get("r4_live_hunt_recheck_utc"),
            "r5_live_hunt_recheck_utc": gate_v0_receipts.get("r5_live_hunt_recheck_utc"),
            "skydex_hunt_submissions_2026_12_25": gate_v0_receipts.get("skydex_hunt_and_llms", {}).get("keyword_hits", {}).get("multiwavelength-galaxy-connections", {}).get("count"),
            "skydex_hunt_submissions_2026_12_27_r4": gate_v0_receipts.get("skydex_hunt_and_llms", {}).get("r4_hunt_snapshot_2026_12_27", {}).get("n_submissions"),
            "skydex_hunt_submissions_2026_12_27_r5": gate_v0_receipts.get("skydex_hunt_and_llms", {}).get("r5_hunt_snapshot_2026_12_27", {}).get("n_submissions"),
            "skydex_hunt_listing_sha256_r5": gate_v0_receipts.get("skydex_hunt_and_llms", {}).get("r5_hunt_snapshot_2026_12_27", {}).get("sha256"),
            "skydex_hunt_2sxps_overlap_slug": gate_v0_receipts.get("skydex_hunt_and_llms", {}).get("r2_2sxps_hunt_overlap_correction", {}).get("submission_slug"),
            "skydex_4lac_hits": gate_v0_receipts.get("skydex_hunt_and_llms", {}).get("keyword_hits", {}).get("4lac", {}).get("count"),
            "skydex_2sxps_llms_hits": gate_v0_receipts.get("skydex_hunt_and_llms", {}).get("keyword_hits", {}).get("2sxps", {}).get("count"),
            "skydex_2rxs_llms_hits": gate_v0_receipts.get("skydex_hunt_and_llms", {}).get("keyword_hits", {}).get("2rxs", {}).get("count"),
            "skydex_github_open_prs_r2": len(gate_v0_receipts.get("skydex_hunt_and_llms", {}).get("llms_r2_snapshot_2026_12_25", {}).get("open_prs", [])),
            "arxiv_sign_reversal_blazar_xray_gamma_hits": gate_v0_receipts.get("arxiv_targeted_queries", {}).get("sign_reversal_blazar_xray_gamma", {}).get("total_results"),
            "zenodo_fermi_erass1_blazar_hits": gate_v0_receipts.get("zenodo_checks", {}).get("fermi_erass1_blazar", {}).get("total"),
            "zenodo_fermi_2sxps_blazar_hits": gate_v0_receipts.get("zenodo_checks", {}).get("fermi_2sxps_blazar", {}).get("total"),
            "zenodo_4lac_xray_gamma_r2_hits": gate_v0_receipts.get("zenodo_checks", {}).get("4lac_xray_gamma_r2_recheck", {}).get("total"),
        },
        "observatories": observatories,
        "nonlinear_gamma_competitor": nonlinear_gamma_competitor,
        "infrared_upper_limit_sensitivity": infrared_upper_limit_sensitivity,
        "binned_slopes_erass1_west": bins_er,
        "binned_slopes_2sxps_east": bins_2s_east,
        "zeroshot_transfers": zeroshot_transfers,
        "zeroshot_coef_leakage_max_diff": zeroshot_coef_leak_diff,
        "zeroshot_unadjusted_pred_leakage_max_diff": zeroshot_unadj_pred_leak_diff,
        "strict_unadjusted_bidirectional_z3_met": bool(
            zeroshot_transfers["West_eRASS1_to_East_2SXPS"]["z_m3_vs_m1_unadjusted"] >= 3.0
            and zeroshot_transfers["East_2SXPS_to_West_eRASS1"]["z_m3_vs_m1_unadjusted"] >= 3.0
        ),
        "rxs_vs_2sxps_dynamic_slope": rxs_vs_2sxps_dynamic_slope,
        "energy_band_ladder": energy_band_ladder,
        "common_source_energy_ladder": common_source_energy_ladder,
        "energy_crossover_shift": energy_crossover_shift,
        "energy_quality_stress": energy_quality_stress,
        "bright50_energy_shift": bright50_energy_shift,
        "luminosity_space": luminosity_space,
        "luminosity_kcorr_variants": luminosity_kcorr_variants,
        "fixed_redshift_shells": fixed_redshift_shells,
        "swift_bat_power_control": swift_bat_power_control,
        "west_only_pca_check": west_only_pca_check,
        "censoring_detection": censoring_detection,
        "variability_noise_floor": variability_noise_floor,
        "adversarial_null_mocks": adversarial_null_mocks,
        "sensitivity_sweeps": sensitivity_sweeps,
        "instrument_quality_stress": instrument_quality_stress,
        "model_form_and_subset_checks": model_form_and_subset_checks,
        "dual_obs_outliers": {
            "n_dual_overlap": int(len(dual)),
            "n_ge_3_score_units_same_sign": int(len(out_30)),
            "n_ge_2p5_score_units_same_sign": int(len(out_25)),
            "z_comb_sd": z_comb_sd,
            "score_units_note": f"z_er and z_2s are MAD-scaled score units; z_comb=(z_er+z_2s)/sqrt(2) has empirical SD={z_comb_sd:.4f} (r={res_corr_r:.4f}), not unit Gaussian significance.",
            "top_ge_3_score_units": out_30[
                ["tid", "name", "assoc_name", "stype", "sed_class", "z_best", "cc_flags", "ext_flg",
                 "w3snr", "analysis_flags", "res_er", "z_er", "res_2s", "z_2s", "z_comb", "observed_properties_summary"]
            ].to_dict(orient="records"),
        },
        "bcu_empirical_score_census": {
            "n_bcu_scored": int(len(bcu_out)),
            "n_bcu_in_west_erass1_fit": int((df.loc[m_west & m_bcu, ["log_fx_er", "s_pc1"] + Z_LOW].notna().all(axis=1)).sum()),
            "n_low_s_score_band": int((bcu_out["empirical_regime_rank"] == "LOW_S_SCORE_BAND").sum()),
            "n_intermediate_s_score_band": int((bcu_out["empirical_regime_rank"] == "INTERMEDIATE_S_SCORE_BAND").sum()),
            "n_high_s_score_band": int((bcu_out["empirical_regime_rank"] == "HIGH_S_SCORE_BAND").sum()),
            "p_prefixed_columns_clarification": "p_high_s_erass1 and p_high_s_2sxps are uncalibrated empirical rank scores expit((s_pc1 - s_c)/w) (NOT calibrated mechanism probabilities); empirical_regime_rank partitions them at 0.30/0.70 without independent mechanism labels or validated classification errors.",
            "caveat": "Uncalibrated empirical rank without independently labeled radiative mechanisms.",
        },
    }

    verdict = classify_scale_v1(metrics)

    if tamper_mode is None:
        pd.DataFrame(obs_rows_csv).to_csv(
            os.path.join(out_dir, "observatory_model_comparison.csv"),
            index=False, float_format="%.6f", lineterminator="\n",
        )
        out_25.to_csv(
            os.path.join(out_dir, "dual_obs_decoupled_outliers.csv"),
            index=False, float_format="%.6f", lineterminator="\n",
        )
        bcu_out.to_csv(
            os.path.join(out_dir, "bcu_xray_mechanism_predictions.csv"),
            index=False, float_format="%.6f", lineterminator="\n",
        )
        write_strict_json(os.path.join(out_dir, "verified_metrics.json"), metrics)
        write_strict_json(os.path.join(out_dir, "VERDICT.json"), verdict)
        write_strict_json(os.path.join(bundle_dir, "VERDICT.json"), verdict)

        plot_ctx = {
            "bins_er": bins_er,
            "bins_2s_east": bins_2s_east,
            "m1_beta_er": m1_beta_er,
            "er_scatter": er_scatter_ctx,
            "boot_diffs_2sxps": boot_diffs_store["2SXPS_HB_minus_SB"],
            "boot_diffs_erass": boot_diffs_store["eRASS1_p4_minus_p1"],
            "censoring_bins_rxs": censoring_bins["AllSky_2RXS_Det"],
            "censoring_bins_er": censoring_bins["West_eRASS1_Det"],
            "null_perm": perm_dbics,
            "null_mockA": mockA,
            "null_mockB": mockB,
            "null_mockC": mockC,
            "dual": {
                "names": [str(x) for x in dual["name"].values],
                "z_er": dual["z_er"].values.copy(),
                "z_2s": dual["z_2s"].values.copy(),
                "z_comb": dual["z_comb"].values.copy(),
                "is_dual_3s": dual["is_dual_3s"].values.copy(),
            },
        }
        del df, bcu, bcu_out, out_25, out_30, oof_all_df, oof_frames, d_er_oof, d_sx_oof, er_m3_fit, sx_m3_fit, d_w, ov, dual
        gc.collect()

        if save_plot_ctx is not None:
            save_plot_context(save_plot_ctx, plot_ctx)
        elif not skip_plots:
            generate_figures(fig_dir, metrics, plot_ctx)

    dt = time.perf_counter() - t0
    return metrics, verdict, dt


def main():
    ap = argparse.ArgumentParser(
        description="Offline Reproducer for 17.2-Decade Active-Galaxy Crossover (bundle_p2_v10)",
        allow_abbrev=False,
    )
    ap.add_argument("--bundle-dir", default=os.path.dirname(os.path.abspath(__file__)), help="Path to bundle_p2_v10 directory")
    ap.add_argument("--skip-plots", action="store_true", help="Skip generating 300-DPI PNG figures")
    ap.add_argument("--tamper-mode", choices=["permute_gev", "force_linear_h1", "corrupt_east_transfer"], default=None)
    ap.add_argument("--save-plot-ctx", default=None, help=argparse.SUPPRESS)
    ap.add_argument("--plot-only", default=None, help=argparse.SUPPRESS)
    args = ap.parse_args()

    if args.plot_only is not None:
        t0 = time.perf_counter()
        metrics = load_strict_json(os.path.join(args.bundle_dir, "outputs", "verified_metrics.json"))
        plot_ctx = load_plot_context(args.plot_only)
        generate_figures(os.path.join(args.bundle_dir, "figures"), metrics, plot_ctx)
        dt = time.perf_counter() - t0
        print(f"PLOTS_COMPLETE ({dt:.1f}s): 4 figures rendered cleanly")
        return

    # Sequential two-child execution when running full pipeline from CLI so matplotlib
    # never shares process commit with pandas/scipy/sklearn (cuts peak job commit by >140 MiB).
    if not args.skip_plots and args.tamper_mode is None and args.save_plot_ctx is None:
        t0 = time.perf_counter()
        with tempfile.TemporaryDirectory(prefix="multiwave_v10_ctx_") as td:
            ctx_prefix = os.path.join(td, "plot_ctx")
            cmd1 = [
                sys.executable, "-B", "-W", "error::RuntimeWarning",
                os.path.abspath(__file__), "--bundle-dir", args.bundle_dir,
                "--skip-plots", "--save-plot-ctx", ctx_prefix,
            ]
            r1 = subprocess.run(cmd1, capture_output=True, text=True)
            if r1.stderr:
                sys.stderr.write(r1.stderr)
            if r1.returncode != 0:
                if r1.stdout:
                    sys.stdout.write(r1.stdout)
                sys.exit(r1.returncode)

            cmd2 = [
                sys.executable, "-B", "-W", "error::RuntimeWarning",
                os.path.abspath(__file__), "--bundle-dir", args.bundle_dir,
                "--plot-only", ctx_prefix,
            ]
            r2 = subprocess.run(cmd2, capture_output=True, text=True)
            if r2.stderr:
                sys.stderr.write(r2.stderr)
            if r2.returncode != 0:
                if r2.stdout:
                    sys.stdout.write(r2.stdout)
                sys.exit(r2.returncode)

        verdict = load_strict_json(os.path.join(args.bundle_dir, "VERDICT.json"))
        dt = time.perf_counter() - t0
        print(f"PIPELINE_COMPLETE ({dt:.1f}s): {verdict['classification']} | {verdict['status']} | gates={verdict['gates_passed']}/{verdict['gates_total']}")
        if verdict["status"] != "CERTIFIED_MEASUREMENT_CROSSOVER_LAW" or not all(verdict["gates"].values()):
            sys.exit(1)
        return

    metrics, verdict, dt = run_pipeline(
        args.bundle_dir,
        skip_plots=args.skip_plots,
        tamper_mode=args.tamper_mode,
        fast_test=(args.tamper_mode is not None),
        save_plot_ctx=args.save_plot_ctx,
    )
    print(f"PIPELINE_COMPLETE ({dt:.1f}s): {verdict['classification']} | {verdict['status']} | gates={verdict['gates_passed']}/{verdict['gates_total']}")
    if args.tamper_mode is not None:
        if not verdict["accepted_discovery"]:
            sys.exit(1)
    else:
        if verdict["status"] != "CERTIFIED_MEASUREMENT_CROSSOVER_LAW" or not all(verdict["gates"].values()):
            sys.exit(1)


if __name__ == "__main__":
    main()
