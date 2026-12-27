#!/usr/bin/env python3
"""
Strict Offline Verification, Sealing, Dual Cold-Replay & Counterfactual Tamper Suite
for the 17.2-Decade Active-Galaxy Spectral Crossover Bundle (bundle_p2_v10, machine revision=11).

Zero network imports. Zero warnings.filterwarnings. Pure stdlib parent (low memory).
CLI Parser Rules:
  - allow_abbrev=False (rejects abbreviations such as --se).
  - Order-independent -h/--help precedence: any invocation containing -h or --help prints
    help and exits 0 read-only without modifying files (including --all --seal --help and
    --all --help --seal).
  - Duplicate --verify-pin or duplicate/mixed mode flags fail closed (exit 2, 0 B stdout, 0 writes).
Fail-closed (exit 2, 0 B stdout, 0 mutations) on any manifest, pin, cache, dir, or CLI failure:
  1. External --verify-pin <64-hex> + exact zero-exemption SHA256SUMS.txt closure
     (rejects empty __pycache__, empty extra dirs, symlinks/junctions, case collisions,
     rogue files, duplicate/nested SHA256SUMS.txt, mixed/abbreviated/duplicate CLI flags).
  2. AST check (0 network imports, 0 warnings.filterwarnings), 0 U+2013/U+2014 across ALL text
     (including decompressed CSVs), strict RFC 8259 JSON (no NaN/Inf, no duplicate keys),
     exact middle-dot notation ('A · E2 · [PHYS]'), hard offline E2 & A-class caps, exact
     status == 'CERTIFIED_MEASUREMENT_CROSSOVER_LAW' with exact 8 gate keys strictly JSON
     boolean True (rejects integer 1), pinned tid_name_map.csv SHA-256 check, uniform 3-start
     search & 0 final/penalized optimizer failures, 21-column OOF fold export (incl. M_AddGamma),
     nonlinear_gamma_competitor & infrared_upper_limit_sensitivity presence, and non-assert
     VERDICT parity via subprocess.
  3. 2x isolated full-wipe poisoned-proxy cold replays (Sealed == Cold1 == Cold2 byte-identical,
     rc=0, 0 B stderr under -B -W error::RuntimeWarning, suspended-start Win32 Job-Object
     measured until ActiveProcesses == 0 with explicit ResumeThread DWORD / WAIT_FAILED /
     GetExitCodeProcess checks, failing if PeakJobMemoryUsed <= 0 or > 400 MiB).
  4. Counterfactual & tamper probes T1-T6 (T1-T4c in isolated child subprocess incl. +1e6 leakage
     disqualification, G4 2.499999 boundary, 13 positive semantic/boundary/context-independence
     controls + 107 isolated negative tamper rejections asserting exact concrete ValueError across
     5 v5, 18 R5-1, all 27 R6-1 + missing-name, 33 R7-1, 13 R8-1, and 10 R9-1 bit-exact -0 /
     overlength CSV field-limit cases; T5a-m real-subprocess rc=2 / 0 B stdout & help probes).
"""

import argparse
import ast
import ctypes
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

sys.dont_write_bytecode = True

BUNDLE_DIR = os.path.dirname(os.path.abspath(__file__))
ALLOWED_DIRS = {"", "data", "figures", "outputs"}
FORBIDDEN_DIR_NAMES = {"__pycache__", ".mplcache", ".pytest_cache", ".ipynb_checkpoints"}
FORBIDDEN_IMPORTS = {
    "requests", "urllib", "urllib3", "http", "socket",
    "ftplib", "ssl", "astroquery", "aiohttp", "httpx", "pyvo",
}
GENERATED_OUTPUTS = [
    "VERDICT.json",
    "outputs/VERDICT.json",
    "outputs/verified_metrics.json",
    "outputs/observatory_model_comparison.csv",
    "outputs/dual_obs_decoupled_outliers.csv",
    "outputs/bcu_xray_mechanism_predictions.csv",
    "outputs/oof_predictions_all_models.csv.gz",
    "figures/fig1_sign_reversal_phase_transition.png",
    "figures/fig2_energy_crossover_ladder.png",
    "figures/fig3_zeroshot_transfers_and_models.png",
    "figures/fig4_adversarial_mocks_and_outliers.png",
]
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
TID_NAME_MAP_SHA256 = "9e56da889391093781e9e7b7b45ca54553bd147808d18d894e5ea203712cc496"
EXPECTED_GATE_KEYS = frozenset({
    "G1_west_erass1_sign_flip_and_dbic",
    "G2_disjoint_east_2sxps_replication",
    "G3_multi_observatory_reversal_and_bat_null",
    "G4_unadjusted_and_recentered_cross_observatory_transfer",
    "G5_band_endpoint_crossover_shift",
    "G6_rest_frame_luminosity_and_censoring",
    "G7_zero_fp_across_500_null_and_impostor_worlds",
    "G8_clean_joint_4lac_lotss_and_1var_robustness",
})


def fail_err(msg, code=2):
    sys.stderr.write(msg.rstrip() + "\n")
    sys.stderr.flush()
    sys.exit(code)


def _is_reparse_point(path):
    if os.path.islink(path):
        return True
    if os.name == "nt":
        attrs = ctypes.windll.kernel32.GetFileAttributesW(str(path))
        if attrs != -1 and (attrs & 0x0400):
            return True
    return False


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(65536)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def scan_bundle_inventory(root):
    """
    Enumerate every directory and regular file in root with strict custody rules:
      - Reject symlinks / junctions on any file or directory.
      - Reject forbidden cache directories (including EMPTY __pycache__ / .mplcache).
      - Reject ANY directory outside ALLOWED_DIRS (including EMPTY extra directories).
      - Reject non-regular files and case-normalized path collisions.
    """
    if _is_reparse_point(root):
        raise ValueError(f"Root path is symlink/reparse point: {root}")
    files = []
    seen_lower = set()
    for dp, dns, fns in os.walk(root, followlinks=False):
        rel_dir = os.path.relpath(dp, root).replace("\\", "/")
        if rel_dir == ".":
            rel_dir = ""
        if rel_dir not in ALLOWED_DIRS:
            raise ValueError(f"Forbidden or unexpected directory (even if empty): '{rel_dir}'")
        for d in dns:
            dpath = os.path.join(dp, d)
            if _is_reparse_point(dpath):
                raise ValueError(f"Symlink/reparse directory forbidden: {dpath}")
            if d in FORBIDDEN_DIR_NAMES:
                raise ValueError(f"Forbidden cache directory present (even if empty): '{rel_dir}/{d}'")
            sub_rel = f"{rel_dir}/{d}" if rel_dir else d
            if sub_rel not in ALLOWED_DIRS:
                raise ValueError(f"Unexpected directory present (even if empty): '{sub_rel}'")
        for fn in fns:
            fpath = os.path.join(dp, fn)
            if _is_reparse_point(fpath) or not os.path.isfile(fpath):
                raise ValueError(f"Non-regular file or symlink forbidden: {fpath}")
            rel = f"{rel_dir}/{fn}" if rel_dir else fn
            low = rel.lower()
            if low in seen_lower:
                raise ValueError(f"Case-normalized path collision: {rel}")
            seen_lower.add(low)
            if rel == "SHA256SUMS.txt":
                continue
            files.append(rel)
    return sorted(files)


def clean_runtime_caches(root):
    for dp, dns, _ in os.walk(root):
        for d in list(dns):
            if d in FORBIDDEN_DIR_NAMES:
                shutil.rmtree(os.path.join(dp, d), ignore_errors=True)


def seal_manifest(root):
    clean_runtime_caches(root)
    files = scan_bundle_inventory(root)
    lines = [f"{sha256_file(os.path.join(root, rel))}  {rel}" for rel in files]
    mp = os.path.join(root, "SHA256SUMS.txt")
    with open(mp, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(f"SEALED SHA256SUMS.txt: {len(files)} files (SHA256={sha256_file(mp)})")


def verify_external_pin(root, pin_hex):
    if not pin_hex or not re.fullmatch(r"[0-9a-fA-F]{64}", pin_hex.strip()):
        fail_err(f"PIN_FAIL: malformed 64-hex pin '{pin_hex}'", code=2)
    mp = os.path.join(root, "SHA256SUMS.txt")
    if not os.path.exists(mp) or _is_reparse_point(mp) or not os.path.isfile(mp):
        fail_err("PIN_FAIL: SHA256SUMS.txt missing or invalid", code=2)
    got = sha256_file(mp)
    exp = pin_hex.strip().lower()
    if got != exp:
        fail_err(f"PIN_FAIL: SHA256SUMS.txt digest mismatch (got {got} != expected {exp})", code=2)
    return got


def check_manifest(root):
    mp = os.path.join(root, "SHA256SUMS.txt")
    if not os.path.exists(mp) or _is_reparse_point(mp) or not os.path.isfile(mp):
        sys.stderr.write("MANIFEST_FAIL: SHA256SUMS.txt missing or invalid\n")
        return False
    raw_bytes = open(mp, "rb").read()
    if b"\r" in raw_bytes:
        sys.stderr.write("MANIFEST_FAIL: CRLF line endings inside SHA256SUMS.txt\n")
        return False
    try:
        raw_text = raw_bytes.decode("utf-8")
    except UnicodeDecodeError:
        sys.stderr.write("MANIFEST_FAIL: non-UTF-8 SHA256SUMS.txt\n")
        return False
    if "\u2013" in raw_text or "\u2014" in raw_text:
        sys.stderr.write("MANIFEST_FAIL: forbidden U+2013/U+2014 dash inside SHA256SUMS.txt\n")
        return False

    seen = set()
    seen_lower = set()
    entries = []
    for raw in raw_text.splitlines():
        if not raw:
            sys.stderr.write("MANIFEST_FAIL: blank line in SHA256SUMS.txt\n")
            return False
        parts = raw.split("  ", 1)
        if len(parts) != 2:
            sys.stderr.write(f"MANIFEST_FAIL: malformed line: {raw}\n")
            return False
        h_exp, rel = parts[0], parts[1].replace("\\", "/")
        if not HEX64_RE.fullmatch(h_exp):
            sys.stderr.write(f"MANIFEST_FAIL: invalid sha256 hex '{h_exp}' on {rel}\n")
            return False
        if rel in seen or rel.lower() in seen_lower:
            sys.stderr.write(f"MANIFEST_FAIL: duplicate or case-colliding entry: {rel}\n")
            return False
        if rel == "SHA256SUMS.txt" or rel.endswith("/SHA256SUMS.txt"):
            sys.stderr.write(f"MANIFEST_FAIL: forbidden nested/self SHA256SUMS entry: {rel}\n")
            return False
        seen.add(rel)
        seen_lower.add(rel.lower())
        entries.append((h_exp, rel))

    try:
        actual = set(scan_bundle_inventory(root))
    except ValueError as exc:
        sys.stderr.write(f"MANIFEST_FAIL: {exc}\n")
        return False

    rogue = sorted(actual - seen)
    missing = sorted(seen - actual)
    if rogue:
        sys.stderr.write(f"MANIFEST_FAIL: untracked/rogue files: {rogue}\n")
        return False
    if missing:
        sys.stderr.write(f"MANIFEST_FAIL: missing files: {missing}\n")
        return False
    for h_exp, rel in entries:
        h_got = sha256_file(os.path.join(root, rel))
        if h_got != h_exp:
            sys.stderr.write(f"MANIFEST_FAIL: hash mismatch on {rel}\n")
            return False
    print(f"MANIFEST_PASS: {len(entries)}/{len(entries)} files exact (0 missing, 0 mismatch, 0 dup, 0 rogue, exact dir closure)")
    return True


def _check_no_dashes_obj(obj, rel):
    if isinstance(obj, str):
        if "\u2013" in obj or "\u2014" in obj:
            raise AssertionError(f"Forbidden U+2013/U+2014 dash inside JSON string in {rel}")
    elif isinstance(obj, list):
        for x in obj:
            _check_no_dashes_obj(x, rel)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            _check_no_dashes_obj(k, rel)
            _check_no_dashes_obj(v, rel)


def _reject_const(c):
    raise ValueError(f"Non-RFC8259 JSON constant: {c}")


def _no_dup_pairs(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError(f"Duplicate JSON key: {k}")
        out[k] = v
    return out


def load_strict_json(path):
    with open(path, encoding="utf-8") as f:
        return json.loads(f.read(), parse_constant=_reject_const, object_pairs_hook=_no_dup_pairs)


def check_ast_and_hygiene(root):
    files = scan_bundle_inventory(root)
    for rel in files:
        if "__pycache__" in rel or rel.endswith(".pyc"):
            raise AssertionError(f"Forbidden bytecode cache inside bundle: {rel}")

    for rel in files:
        if rel.endswith(".py"):
            src = open(os.path.join(root, rel), encoding="utf-8").read()
            tree = ast.parse(src, filename=rel)
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for a in node.names:
                        base = a.name.split(".")[0]
                        if base in FORBIDDEN_IMPORTS:
                            raise AssertionError(f"Forbidden network import '{base}' in {rel}")
                elif isinstance(node, ast.ImportFrom) and node.module:
                    base = node.module.split(".")[0]
                    if base in FORBIDDEN_IMPORTS:
                        raise AssertionError(f"Forbidden network import '{base}' in {rel}")
                elif isinstance(node, ast.Attribute) and node.attr == "filterwarnings":
                    raise AssertionError(f"Forbidden warnings.filterwarnings in {rel}")

    n_txt = 0
    for rel in files + ["SHA256SUMS.txt"]:
        if rel.endswith((".py", ".md", ".json", ".csv", ".txt")):
            txt = open(os.path.join(root, rel), encoding="utf-8").read()
            if "\u2013" in txt or "\u2014" in txt:
                raise AssertionError(f"Forbidden U+2013/U+2014 dash found in {rel}")
            n_txt += 1
        elif rel.endswith(".csv.gz"):
            with gzip.open(os.path.join(root, rel), "rt", encoding="utf-8") as gz_f:
                for line in gz_f:
                    if "\u2013" in line or "\u2014" in line:
                        raise AssertionError(f"Forbidden U+2013/U+2014 dash found inside {rel}")
            n_txt += 1

    n_json = 0
    for rel in files:
        if rel.endswith(".json"):
            obj = load_strict_json(os.path.join(root, rel))
            _check_no_dashes_obj(obj, rel)
            n_json += 1

    v1 = open(os.path.join(root, "VERDICT.json"), "rb").read()
    v2 = open(os.path.join(root, "outputs", "VERDICT.json"), "rb").read()
    if v1 != v2:
        raise AssertionError("VERDICT.json root vs outputs/VERDICT.json byte mismatch!")
    verdict = load_strict_json(os.path.join(root, "VERDICT.json"))
    if verdict.get("published_or_pushed") is not False:
        raise AssertionError("VERDICT.json published_or_pushed must be strict JSON boolean false!")
    if type(verdict.get("revision")) is not int or verdict.get("revision") != 11:
        raise AssertionError(f"VERDICT.json expected integer revision=11, got {verdict.get('revision')!r}")

    # Verify authoritative tid_name_map.csv SHA-256 directly
    tmap_path = os.path.join(root, "data", "tid_name_map.csv")
    if not os.path.exists(tmap_path) or sha256_file(tmap_path) != TID_NAME_MAP_SHA256:
        raise AssertionError("data/tid_name_map.csv missing or SHA-256 mismatch against pinned digest")

    # Enforce exact middle-dot notation, hard offline E2 & A-class caps, exact status,
    # exact 8-key gate schema, and strict JSON booleans (rejects integer 1 substitution)
    expected_cls = f"{verdict['impact_class']} \u00b7 {verdict['evidence_tier']} \u00b7 [{verdict['domain_tag']}]"
    if verdict.get("classification") != expected_cls:
        raise AssertionError(f"Middle-dot classification mismatch: {verdict.get('classification')} != {expected_cls}")
    if verdict.get("evidence_tier") not in ("E1", "E2"):
        raise AssertionError(f"Offline E2 cap violated: {verdict.get('evidence_tier')}")
    if verdict.get("impact_class") not in ("A", "B", "C"):
        raise AssertionError(f"Offline A-class cap violated: {verdict.get('impact_class')}")
    if verdict.get("status") != "CERTIFIED_MEASUREMENT_CROSSOVER_LAW":
        raise AssertionError(f"VERDICT status must be exact CERTIFIED_MEASUREMENT_CROSSOVER_LAW, got {verdict.get('status')}")
    if verdict.get("accepted_discovery") is not True:
        raise AssertionError("VERDICT accepted_discovery must be strict JSON boolean true")
    gates = verdict.get("gates")
    if (type(verdict.get("gates_passed")) is not int or verdict.get("gates_passed") != 8
            or type(verdict.get("gates_total")) is not int or verdict.get("gates_total") != 8
            or not isinstance(gates, dict) or set(gates.keys()) != EXPECTED_GATE_KEYS
            or not all(v is True for v in gates.values())):
        raise AssertionError("VERDICT must have exact 8 gate keys all strictly JSON boolean True (integer 1 rejected)")

    metrics = load_strict_json(os.path.join(root, "outputs", "verified_metrics.json"))
    opt_c = metrics.get("optimizer_convergence", {})
    if opt_c.get("final_failures", -1) != 0 or opt_c.get("penalized_or_oob_final_starts", -1) != 0:
        raise AssertionError(f"Optimizer convergence or feasibility failures non-zero: {opt_c}")
    if type(opt_c.get("fits")) is not int or type(opt_c.get("starts")) is not int or opt_c["starts"] != 3 * opt_c["fits"]:
        raise AssertionError(f"Optimizer search asymmetry detected (starts != 3 * fits): {opt_c}")
    if "nonlinear_gamma_competitor" not in metrics or "infrared_upper_limit_sensitivity" not in metrics:
        raise AssertionError("Missing required v5 nonlinear_gamma_competitor or infrared_upper_limit_sensitivity sections")

    # Verify deterministic OOF fold-level predictions export (21 cols incl. M_AddGamma)
    oof_path = os.path.join(root, "outputs", "oof_predictions_all_models.csv.gz")
    if not os.path.exists(oof_path):
        raise AssertionError("Missing outputs/oof_predictions_all_models.csv.gz")
    if sha256_file(oof_path) != metrics.get("oof_predictions_export", {}).get("sha256"):
        raise AssertionError("outputs/oof_predictions_all_models.csv.gz SHA-256 mismatch vs verified_metrics.json")
    expected_oof_hdr = (
        "sample,fold,tid,name,target,pred_m0,pred_m1,pred_m1_bilin,pred_m1_quad,"
        "pred_m2,pred_m3,pred_m4,pred_m_add_gamma,"
        "loss_m0,loss_m1,loss_m1_bilin,loss_m1_quad,loss_m2,loss_m3,loss_m4,loss_m_add_gamma"
    )
    oof_rows = 0
    oof_samples = set()
    with gzip.open(oof_path, "rt", encoding="utf-8") as gz_f:
        hdr = gz_f.readline().strip()
        if hdr != expected_oof_hdr:
            raise AssertionError(f"OOF predictions header mismatch: {hdr}")
        for line in gz_f:
            if not line.strip():
                continue
            parts = line.rstrip("\n").split(",")
            if len(parts) != 21:
                raise AssertionError(f"OOF predictions row column count != 21: {len(parts)}")
            oof_samples.add(parts[0])
            oof_rows += 1
    if oof_rows != 8502 or len(oof_samples) != 10:
        raise AssertionError(f"OOF predictions expected 8502 rows across 10 samples, got {oof_rows} across {len(oof_samples)}")

    # Check VERDICT parity against verified_metrics.json in a child process (explicit error independent of python -O)
    chk_code = (
        "import json, sys\n"
        "sys.path.insert(0, sys.argv[1])\n"
        "import reproduce_all as ra\n"
        "m = json.load(open(sys.argv[2], encoding='utf-8'))\n"
        "rv = ra.classify_scale_v1(m)\n"
        "v = json.load(open(sys.argv[3], encoding='utf-8'))\n"
        "ok = (rv == v and type(v.get('accepted_discovery')) is bool and type(v.get('published_or_pushed')) is bool "
        "and set(rv['gates'].keys()) == set(v['gates'].keys()) "
        "and all(type(v['gates'][k]) is bool and v['gates'][k] is rv['gates'][k] for k in rv['gates']))\n"
        "if not ok:\n"
        "    raise RuntimeError('VERDICT strict parity/type mismatch!')\n"
    )
    res_chk = subprocess.run(
        [sys.executable, "-B", "-c", chk_code, root,
         os.path.join(root, "outputs", "verified_metrics.json"),
         os.path.join(root, "VERDICT.json")],
        capture_output=True, text=True,
    )
    if res_chk.returncode != 0:
        raise AssertionError(f"VERDICT parity check failed: {res_chk.stderr}")

    print(
        f"HYGIENE_PASS: AST clean (0 network imports, 0 filterwarnings), 0 U+2013/U+2014 across {n_txt} text/csv.gz files, "
        f"{n_json}/{n_json} strict RFC 8259 JSONs (no NaN/Inf/dups), middle-dot & offline E2/A caps & 8/8 CERTIFIED exact, "
        f"OOF export {oof_rows} rows / {len(oof_samples)} samples verified"
    )


def _get_self_peak_ws_mib():
    if os.name != "nt":
        return 0.0
    class PROCESS_MEMORY_COUNTERS(ctypes.Structure):
        _fields_ = [
            ("cb", ctypes.c_uint32),
            ("PageFaultCount", ctypes.c_uint32),
            ("PeakWorkingSetSize", ctypes.c_size_t),
            ("WorkingSetSize", ctypes.c_size_t),
            ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
            ("QuotaPagedPoolUsage", ctypes.c_size_t),
            ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
            ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
            ("PagefileUsage", ctypes.c_size_t),
            ("PeakPagefileUsage", ctypes.c_size_t),
        ]
    pmc = PROCESS_MEMORY_COUNTERS()
    pmc.cb = ctypes.sizeof(PROCESS_MEMORY_COUNTERS)
    k32 = ctypes.windll.kernel32
    psapi = ctypes.windll.psapi
    k32.GetCurrentProcess.restype = ctypes.c_void_p
    psapi.GetProcessMemoryInfo.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint32]
    h = k32.GetCurrentProcess()
    if psapi.GetProcessMemoryInfo(h, ctypes.byref(pmc), pmc.cb):
        return pmc.PeakWorkingSetSize / (1024.0 * 1024.0)
    return 0.0


def run_child_with_memory_stats(cmd, env, cwd):
    """
    Launch child SUSPENDED, assign to a fresh Win32 Job Object BEFORE resuming,
    drain stdout/stderr pipes, wait until Job Object ActiveProcesses == 0, and
    measure PeakJobMemoryUsed (committed job peak across the entire child tree).
    Fails loudly if Job Object creation, assignment, or measurement fails or returns <= 0.
    """
    t0 = time.perf_counter()

    if os.name != "nt":
        p = subprocess.Popen(cmd, env=env, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out, err = p.communicate()
        dt = time.perf_counter() - t0
        return p.returncode, out.decode("utf-8", errors="replace"), err.decode("utf-8", errors="replace"), dt, 0.0, 0.0

    class SECURITY_ATTRIBUTES(ctypes.Structure):
        _fields_ = [
            ("nLength", ctypes.c_uint32),
            ("lpSecurityDescriptor", ctypes.c_void_p),
            ("bInheritHandle", ctypes.c_int32),
        ]

    class STARTUPINFOW(ctypes.Structure):
        _fields_ = [
            ("cb", ctypes.c_uint32),
            ("lpReserved", ctypes.c_wchar_p),
            ("lpDesktop", ctypes.c_wchar_p),
            ("lpTitle", ctypes.c_wchar_p),
            ("dwX", ctypes.c_uint32),
            ("dwY", ctypes.c_uint32),
            ("dwXSize", ctypes.c_uint32),
            ("dwYSize", ctypes.c_uint32),
            ("dwXCountChars", ctypes.c_uint32),
            ("dwYCountChars", ctypes.c_uint32),
            ("dwFillAttribute", ctypes.c_uint32),
            ("dwFlags", ctypes.c_uint32),
            ("wShowWindow", ctypes.c_uint16),
            ("cbReserved2", ctypes.c_uint16),
            ("lpReserved2", ctypes.c_void_p),
            ("hStdInput", ctypes.c_void_p),
            ("hStdOutput", ctypes.c_void_p),
            ("hStdError", ctypes.c_void_p),
        ]

    class PROCESS_INFORMATION(ctypes.Structure):
        _fields_ = [
            ("hProcess", ctypes.c_void_p),
            ("hThread", ctypes.c_void_p),
            ("dwProcessId", ctypes.c_uint32),
            ("dwThreadId", ctypes.c_uint32),
        ]

    class JOBOBJECT_BASIC_ACCOUNTING_INFORMATION(ctypes.Structure):
        _fields_ = [
            ("TotalUserTime", ctypes.c_int64),
            ("TotalKernelTime", ctypes.c_int64),
            ("ThisPeriodTotalUserTime", ctypes.c_int64),
            ("ThisPeriodTotalKernelTime", ctypes.c_int64),
            ("TotalPageFaultCount", ctypes.c_uint32),
            ("TotalProcesses", ctypes.c_uint32),
            ("ActiveProcesses", ctypes.c_uint32),
            ("TotalTerminatedProcesses", ctypes.c_uint32),
        ]

    class IO_COUNTERS(ctypes.Structure):
        _fields_ = [(n, ctypes.c_uint64) for n in (
            "ReadOperationCount", "WriteOperationCount", "OtherOperationCount",
            "ReadTransferCount", "WriteTransferCount", "OtherTransferCount",
        )]

    class JOBOBJECT_BASIC_LIMIT_INFORMATION(ctypes.Structure):
        _fields_ = [
            ("PerProcessUserTimeLimit", ctypes.c_int64),
            ("PerJobUserTimeLimit", ctypes.c_int64),
            ("LimitFlags", ctypes.c_uint32),
            ("MinimumWorkingSetSize", ctypes.c_size_t),
            ("MaximumWorkingSetSize", ctypes.c_size_t),
            ("ActiveProcessLimit", ctypes.c_uint32),
            ("Affinity", ctypes.c_size_t),
            ("PriorityClass", ctypes.c_uint32),
            ("SchedulingClass", ctypes.c_uint32),
        ]

    class JOBOBJECT_EXTENDED_LIMIT_INFORMATION(ctypes.Structure):
        _fields_ = [
            ("BasicLimitInformation", JOBOBJECT_BASIC_LIMIT_INFORMATION),
            ("IoInfo", IO_COUNTERS),
            ("ProcessMemoryLimit", ctypes.c_size_t),
            ("JobMemoryLimit", ctypes.c_size_t),
            ("PeakProcessMemoryUsed", ctypes.c_size_t),
            ("PeakJobMemoryUsed", ctypes.c_size_t),
        ]

    class JOBOBJECT_BASIC_PROCESS_ID_LIST(ctypes.Structure):
        _fields_ = [
            ("NumberOfAssignedProcesses", ctypes.c_uint32),
            ("NumberOfProcessIdsInList", ctypes.c_uint32),
            ("ProcessIdList", ctypes.c_size_t * 32),
        ]

    class PROCESS_MEMORY_COUNTERS(ctypes.Structure):
        _fields_ = [
            ("cb", ctypes.c_uint32),
            ("PageFaultCount", ctypes.c_uint32),
            ("PeakWorkingSetSize", ctypes.c_size_t),
            ("WorkingSetSize", ctypes.c_size_t),
            ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
            ("QuotaPagedPoolUsage", ctypes.c_size_t),
            ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
            ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
            ("PagefileUsage", ctypes.c_size_t),
            ("PeakPagefileUsage", ctypes.c_size_t),
        ]

    k32 = ctypes.windll.kernel32
    psapi = ctypes.windll.psapi
    k32.CreateJobObjectW.restype = ctypes.c_void_p
    k32.OpenProcess.restype = ctypes.c_void_p
    k32.CreateFileW.restype = ctypes.c_void_p
    k32.CreatePipe.argtypes = [ctypes.POINTER(ctypes.c_void_p), ctypes.POINTER(ctypes.c_void_p), ctypes.c_void_p, ctypes.c_uint32]
    k32.SetHandleInformation.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_uint32]
    k32.CreateProcessW.argtypes = [
        ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_void_p, ctypes.c_void_p,
        ctypes.c_int32, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_wchar_p,
        ctypes.c_void_p, ctypes.c_void_p,
    ]
    k32.AssignProcessToJobObject.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
    k32.AssignProcessToJobObject.restype = ctypes.c_int32
    k32.ResumeThread.argtypes = [ctypes.c_void_p]
    k32.ResumeThread.restype = ctypes.c_uint32
    k32.WaitForSingleObject.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    k32.WaitForSingleObject.restype = ctypes.c_uint32
    k32.GetExitCodeProcess.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32)]
    k32.GetExitCodeProcess.restype = ctypes.c_int32
    k32.QueryInformationJobObject.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_uint32, ctypes.c_void_p]
    k32.QueryInformationJobObject.restype = ctypes.c_int32
    k32.ReadFile.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint32, ctypes.POINTER(ctypes.c_uint32), ctypes.c_void_p]
    k32.CloseHandle.argtypes = [ctypes.c_void_p]
    k32.TerminateProcess.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    psapi.GetProcessMemoryInfo.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint32]

    h_job = k32.CreateJobObjectW(None, None)
    if not h_job:
        raise RuntimeError("Win32 CreateJobObjectW failed (job memory unavailable)")

    sa = SECURITY_ATTRIBUTES(ctypes.sizeof(SECURITY_ATTRIBUTES), None, 1)
    out_r, out_w = ctypes.c_void_p(), ctypes.c_void_p()
    err_r, err_w = ctypes.c_void_p(), ctypes.c_void_p()
    if not k32.CreatePipe(ctypes.byref(out_r), ctypes.byref(out_w), ctypes.byref(sa), 0):
        k32.CloseHandle(h_job)
        raise RuntimeError("CreatePipe stdout failed")
    if not k32.CreatePipe(ctypes.byref(err_r), ctypes.byref(err_w), ctypes.byref(sa), 0):
        k32.CloseHandle(out_r); k32.CloseHandle(out_w); k32.CloseHandle(h_job)
        raise RuntimeError("CreatePipe stderr failed")
    k32.SetHandleInformation(out_r, 1, 0)
    k32.SetHandleInformation(err_r, 1, 0)
    h_nul = k32.CreateFileW("NUL", 0x80000000, 3, ctypes.byref(sa), 3, 0x80, None)
    if h_nul == ctypes.c_void_p(-1).value:
        h_nul = None

    si = STARTUPINFOW()
    si.cb = ctypes.sizeof(STARTUPINFOW)
    si.dwFlags = 0x00000100  # STARTF_USESTDHANDLES
    si.hStdInput = h_nul
    si.hStdOutput = out_w
    si.hStdError = err_w
    pi = PROCESS_INFORMATION()

    cmdline = subprocess.list2cmdline(cmd)
    env_items = sorted((str(k), str(v)) for k, v in env.items())
    env_str = "\0".join(f"{k}={v}" for k, v in env_items) + "\0\0"
    env_buf = ctypes.create_unicode_buffer(env_str)

    # CREATE_SUSPENDED | CREATE_UNICODE_ENVIRONMENT | CREATE_NO_WINDOW
    flags = 0x00000004 | 0x00000400 | 0x08000000
    ok = k32.CreateProcessW(
        None, ctypes.create_unicode_buffer(cmdline), None, None, 1, flags,
        env_buf, cwd, ctypes.byref(si), ctypes.byref(pi),
    )
    k32.CloseHandle(out_w)
    k32.CloseHandle(err_w)
    if h_nul is not None:
        k32.CloseHandle(h_nul)
    if not ok:
        k32.CloseHandle(out_r); k32.CloseHandle(err_r); k32.CloseHandle(h_job)
        raise RuntimeError(f"CreateProcessW failed: {ctypes.GetLastError()}")

    if not k32.AssignProcessToJobObject(h_job, pi.hProcess):
        k32.TerminateProcess(pi.hProcess, 1)
        k32.CloseHandle(pi.hThread); k32.CloseHandle(pi.hProcess)
        k32.CloseHandle(out_r); k32.CloseHandle(err_r); k32.CloseHandle(h_job)
        raise RuntimeError("AssignProcessToJobObject failed before resume")

    if k32.ResumeThread(pi.hThread) == 0xFFFFFFFF:
        k32.TerminateProcess(pi.hProcess, 1)
        k32.CloseHandle(pi.hThread); k32.CloseHandle(pi.hProcess)
        k32.CloseHandle(out_r); k32.CloseHandle(err_r); k32.CloseHandle(h_job)
        raise RuntimeError("ResumeThread failed")
    k32.CloseHandle(pi.hThread)

    def drain_pipe(h_pipe, chunks):
        buf = ctypes.create_string_buffer(65536)
        nread = ctypes.c_uint32(0)
        while k32.ReadFile(h_pipe, buf, 65536, ctypes.byref(nread), None) and nread.value > 0:
            chunks.append(buf.raw[:nread.value])
        k32.CloseHandle(h_pipe)

    out_chunks, err_chunks = [], []
    t_out = threading.Thread(target=drain_pipe, args=(out_r, out_chunks))
    t_err = threading.Thread(target=drain_pipe, args=(err_r, err_chunks))
    t_out.start()
    t_err.start()

    peak_ws_mib = 0.0
    plist = JOBOBJECT_BASIC_PROCESS_ID_LIST()
    pmc = PROCESS_MEMORY_COUNTERS()
    pmc.cb = ctypes.sizeof(PROCESS_MEMORY_COUNTERS)
    ret_len = ctypes.c_uint32(0)
    acct = JOBOBJECT_BASIC_ACCOUNTING_INFORMATION()

    WAIT_OBJECT_0 = 0x00000000
    WAIT_TIMEOUT = 0x00000102
    WAIT_FAILED = 0xFFFFFFFF

    while True:
        wait_rc = k32.WaitForSingleObject(pi.hProcess, 50)
        if wait_rc == WAIT_FAILED:
            err_code = ctypes.GetLastError()
            k32.TerminateProcess(pi.hProcess, 1)
            k32.CloseHandle(pi.hProcess)
            t_out.join()
            t_err.join()
            k32.CloseHandle(h_job)
            raise RuntimeError(f"WaitForSingleObject failed: GetLastError={err_code}")
        if k32.QueryInformationJobObject(h_job, 3, ctypes.byref(plist), ctypes.sizeof(plist), ctypes.byref(ret_len)):
            ws_sum = 0.0
            for idx_pid in range(min(32, int(plist.NumberOfProcessIdsInList))):
                pid_val = int(plist.ProcessIdList[idx_pid])
                h = k32.OpenProcess(0x0410, False, pid_val)
                if h:
                    if psapi.GetProcessMemoryInfo(h, ctypes.byref(pmc), pmc.cb):
                        ws_sum += pmc.PeakWorkingSetSize / (1024.0 * 1024.0)
                    k32.CloseHandle(h)
            peak_ws_mib = max(peak_ws_mib, ws_sum)
        if wait_rc == WAIT_OBJECT_0:
            break
        if wait_rc != WAIT_TIMEOUT:
            k32.TerminateProcess(pi.hProcess, 1)
            k32.CloseHandle(pi.hProcess)
            t_out.join()
            t_err.join()
            k32.CloseHandle(h_job)
            raise RuntimeError(f"WaitForSingleObject unexpected return: {wait_rc:#x}")

    exit_code = ctypes.c_uint32(0)
    if not k32.GetExitCodeProcess(pi.hProcess, ctypes.byref(exit_code)):
        err_code = ctypes.GetLastError()
        k32.CloseHandle(pi.hProcess)
        t_out.join()
        t_err.join()
        k32.CloseHandle(h_job)
        raise RuntimeError(f"GetExitCodeProcess failed: GetLastError={err_code}")
    k32.CloseHandle(pi.hProcess)
    t_out.join()
    t_err.join()

    # Wait until ALL descendant processes in the Job Object have exited (ActiveProcesses == 0)
    while True:
        if not k32.QueryInformationJobObject(h_job, 1, ctypes.byref(acct), ctypes.sizeof(acct), ctypes.byref(ret_len)):
            k32.CloseHandle(h_job)
            raise RuntimeError("QueryInformationJobObject(BasicAccounting) failed")
        if acct.ActiveProcesses == 0:
            break
        time.sleep(0.02)

    jinfo = JOBOBJECT_EXTENDED_LIMIT_INFORMATION()
    if not k32.QueryInformationJobObject(h_job, 9, ctypes.byref(jinfo), ctypes.sizeof(jinfo), ctypes.byref(ret_len)):
        k32.CloseHandle(h_job)
        raise RuntimeError("QueryInformationJobObject(ExtendedLimit) failed")
    peak_job_bytes = int(jinfo.PeakJobMemoryUsed)
    k32.CloseHandle(h_job)

    if peak_job_bytes <= 0:
        raise RuntimeError(f"Job-memory measurement returned invalid PeakJobMemoryUsed={peak_job_bytes}")

    dt = time.perf_counter() - t0
    peak_job_mib = peak_job_bytes / (1024.0 * 1024.0)
    return int(exit_code.value), b"".join(out_chunks).decode("utf-8", errors="replace"), b"".join(err_chunks).decode("utf-8", errors="replace"), dt, peak_job_mib, peak_ws_mib


def run_cold_replays(root):
    sealed_hashes = {rel: sha256_file(os.path.join(root, rel)) for rel in GENERATED_OUTPUTS}
    cold_hashes = []
    max_job_mib = 0.0
    max_ws_mib = 0.0
    times = []
    with tempfile.TemporaryDirectory(prefix="multiwave_v10_cold_") as td:
        for idx in (1, 2):
            cdir = os.path.join(td, f"cold{idx}")
            os.makedirs(cdir)
            shutil.copytree(os.path.join(root, "data"), os.path.join(cdir, "data"))
            shutil.copy2(os.path.join(root, "reproduce_all.py"), os.path.join(cdir, "reproduce_all.py"))
            mpl_dir = os.path.join(td, f"mpl{idx}")
            os.makedirs(mpl_dir)
            env = os.environ.copy()
            env.update({
                "OPENBLAS_NUM_THREADS": "1",
                "OMP_NUM_THREADS": "1",
                "MKL_NUM_THREADS": "1",
                "PYTHONHASHSEED": "0",
                "PYTHONNOUSERSITE": "1",
                "PYTHONDONTWRITEBYTECODE": "1",
                "HTTP_PROXY": "http://127.0.0.1:9",
                "HTTPS_PROXY": "http://127.0.0.1:9",
                "ALL_PROXY": "http://127.0.0.1:9",
                "NO_PROXY": "",
                "MPLCONFIGDIR": mpl_dir,
            })
            rc, out, err, dt, job_mib, ws_mib = run_child_with_memory_stats(
                [sys.executable, "-B", "-W", "error::RuntimeWarning",
                 os.path.join(cdir, "reproduce_all.py"), "--bundle-dir", cdir],
                env=env, cwd=cdir,
            )
            if rc != 0:
                raise AssertionError(f"Cold replay {idx} failed (rc={rc}):\nSTDOUT: {out}\nSTDERR: {err}")
            if len(err) != 0:
                raise AssertionError(f"Cold replay {idx} emitted non-empty stderr ({len(err)} B): {err}")
            if os.name == "nt" and job_mib <= 0.0:
                raise AssertionError(f"Cold replay {idx} PeakJobMemoryUsed unavailable ({job_mib})")
            if job_mib > 400.0:
                raise AssertionError(f"Cold replay {idx} exceeded 400 MiB child PeakJobMemoryUsed: {job_mib:.2f} MiB")
            max_job_mib = max(max_job_mib, job_mib)
            max_ws_mib = max(max_ws_mib, ws_mib)
            times.append(dt)
            ch = {rel: sha256_file(os.path.join(cdir, rel)) for rel in GENERATED_OUTPUTS}
            for rel in GENERATED_OUTPUTS:
                if ch[rel] != sealed_hashes[rel]:
                    raise AssertionError(f"Cold replay {idx} byte mismatch on {rel}: {ch[rel]} != {sealed_hashes[rel]}")
            cold_hashes.append(ch)
    if cold_hashes[0] != cold_hashes[1]:
        raise AssertionError("Cold1 != Cold2 hash mismatch!")
    parent_ws = _get_self_peak_ws_mib()
    print(
        f"COLD_REPLAY_PASS: 2x poisoned-proxy full-wipe replays ({times[0]:.1f}s / {times[1]:.1f}s, rc=0, 0 B stderr, "
        f"child PeakJobMemoryUsed={max_job_mib:.2f} MiB <= 400 MiB, child PeakWorkingSetSize={max_ws_mib:.2f} MiB, "
        f"verifier parent PeakWorkingSetSize={parent_ws:.2f} MiB), "
        f"{len(GENERATED_OUTPUTS)}/{len(GENERATED_OUTPUTS)} outputs 100% byte-identical (Sealed == Cold1 == Cold2)"
    )


def run_counterfactual_and_tamper_tests(root):
    # T1 CLI: Permute GeV observables -> CLI exits rc=1
    t1_cli = subprocess.run(
        [sys.executable, "-B", "-W", "error::RuntimeWarning",
         os.path.join(root, "reproduce_all.py"), "--bundle-dir", root,
         "--skip-plots", "--tamper-mode", "permute_gev"],
        capture_output=True, text=True,
    )
    if t1_cli.returncode != 1:
        raise RuntimeError(f"T1 CLI expected rc=1 on permute_gev, got {t1_cli.returncode}")

    # T1-T4c scientific counterfactuals executed inside isolated child subprocess (parent stays pure stdlib!)
    tf_script = r"""
import copy, csv, decimal, gzip, io, json, os, shutil, struct, sys, tempfile
from decimal import Decimal
import numpy as np
import pandas as pd
sys.path.insert(0, sys.argv[1])
import reproduce_all as ra

def _req(cond, msg):
    if not cond:
        raise RuntimeError(msg)

root = sys.argv[1]
m1, v1, _ = ra.run_pipeline(root, skip_plots=True, tamper_mode='permute_gev', fast_test=True)
_req((not v1['accepted_discovery']) and v1['impact_class'] == 'C' and v1['domain_tag'] == 'NULL', v1['classification'])

m2, v2, _ = ra.run_pipeline(root, skip_plots=True, tamper_mode='force_linear_h1', fast_test=True)
_req(m2['observatories']['eRASS1_West']['dbic_31'] <= 0.0, str(m2['observatories']['eRASS1_West']['dbic_31']))
_req(v2['impact_class'] == 'C' and v2['domain_tag'] == 'NULL', v2['classification'])

m3, v3, _ = ra.run_pipeline(root, skip_plots=True, tamper_mode='corrupt_east_transfer', fast_test=True)
_req(not v3['gates']['G2_disjoint_east_2sxps_replication'], 'G2 stayed True')
_req(not v3['gates']['G4_unadjusted_and_recentered_cross_observatory_transfer'], 'G4 stayed True')
_req(v3['impact_class'] not in ('S', 'A'), v3['classification'])

def _read_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)

def _write_json(p, obj):
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(obj))

def _edit_csv_gz(path, fn_mut):
    with gzip.open(path, 'rt', encoding='utf-8', newline='') as f:
        rows = list(csv.reader(f))
    fn_mut(rows)
    buf = io.StringIO(newline='')
    csv.writer(buf, lineterminator='\n').writerows(rows)
    with gzip.open(path, 'wb', compresslevel=1) as gz_w:
        gz_w.write(buf.getvalue().encode('utf-8'))

def _refresh_sha(pcopy_dir, fname, prov_key, pur_key=None):
    fsha = ra.sha256_file(os.path.join(pcopy_dir, fname))
    pp = os.path.join(pcopy_dir, 'acquisition_provenance.json')
    po = _read_json(pp)
    po['parent_catalog'][prov_key] = fsha
    _write_json(pp, po)
    if pur_key is not None:
        qp = os.path.join(pcopy_dir, 'xmatch_purity_receipts.json')
        qo = _read_json(qp)
        qo[pur_key] = fsha
        _write_json(qp, qo)

with tempfile.TemporaryDirectory(prefix='multiwave_v10_t4_') as td:
    # T4: Negative physical X-ray flux on a NAMED eRASS1 row (tid=2)
    dcopy = os.path.join(td, 'neg_flux_tid2')
    shutil.copytree(os.path.join(root, 'data'), dcopy)
    cp = os.path.join(dcopy, 'fermi_17decade_master_raw.csv.gz')
    def _mut_neg(rows):
        ci = rows[0].index('fx_erass')
        _req(rows[3][rows[0].index('tid')] == '2' and rows[3][rows[0].index('er_name')] != '', 'expected named tid 2')
        rows[3][ci] = '-1.23e-12'
    _edit_csv_gz(cp, _mut_neg)
    _refresh_sha(dcopy, 'fermi_17decade_master_raw.csv.gz', 'frozen_master_sha256')
    caught = False
    try:
        ra.validate_frozen_inputs(dcopy)
    except ValueError:
        caught = True
    _req(caught, 'validate_frozen_inputs did not reject negative X-ray flux!')
    shutil.rmtree(dcopy)

    # Read reference master sep_er (tid=2) and AllWISE single-neighbor sep_wise (tid=1)
    with gzip.open(os.path.join(root, 'data', 'fermi_17decade_master_raw.csv.gz'), 'rt', encoding='utf-8', newline='') as f:
        m_ref = list(csv.reader(f))
    m_hdr = m_ref[0]
    tid2_sep_er = Decimal(m_ref[3][m_hdr.index('sep_er')])
    tid1_sep_wise = Decimal(m_ref[2][m_hdr.index('sep_wise')])
    del m_ref

    # T4c: 13 positive semantic/boundary/context-independence controls + 107 isolated negative tamper probes
    # (5 v5 + 18 R5-1 + 28 R6-1 [all 27 R6 variants + missing-name] + 33 R7-1 + 13 R8-1 + 10 R9-1 closure probes)
    pos_ctrls = (
        'ctrl_untouched', 'ctrl_recomp_cand', 'ctrl_reformat_json',
        'ctrl_csc_equiv_decimal', 'ctrl_dec_sep_exact_sph',
        'ctrl_dec_sep_exact_aw', 'ctrl_bat_tie_5e10',
        'ctrl_bat_tie_exact_long', 'ctrl_decimal_prec7',
        'r9_m_analysis_flags_neg0p0_tid0',
        'r9_m_fx_erass_len256_tid8',
        'r9_x_bb_len256_tid58',
        'r9_c_sep_len256_row0',
    )
    for ctrl in pos_ctrls:
        ccopy = os.path.join(td, ctrl)
        shutil.copytree(os.path.join(root, 'data'), ccopy)
        if ctrl == 'ctrl_recomp_cand':
            cp_c = os.path.join(ccopy, 'xmatch_control_candidates.csv.gz')
            with gzip.open(cp_c, 'rt', encoding='utf-8') as f:
                raw_txt = f.read()
            with gzip.open(cp_c, 'wt', encoding='utf-8', compresslevel=1, newline='\n') as gz_w:
                gz_w.write(raw_txt)
            _refresh_sha(ccopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        elif ctrl == 'ctrl_reformat_json':
            for jf in ('acquisition_provenance.json', 'xmatch_purity_receipts.json', 'gate_v0_live_receipts.json'):
                jp = os.path.join(ccopy, jf)
                jobj = _read_json(jp)
                with open(jp, 'w', encoding='utf-8', newline='\n') as fw:
                    fw.write(json.dumps(jobj, separators=(',', ':')))
        elif ctrl == 'ctrl_csc_equiv_decimal':
            def _mut_csc_eq(rows):
                ci = rows[0].index('b_flux_bb_ap')
                _req(rows[59][0] == '58' and rows[59][ci] == '5.973966081066452e-12', 'expected tid 58 csc flux')
                rows[59][ci] = '5.9739660810664520e-12'
            _edit_csv_gz(os.path.join(ccopy, 'xray_quality_flags_supplement.csv.gz'), _mut_csc_eq)
            _refresh_sha(ccopy, 'xray_quality_flags_supplement.csv.gz', 'frozen_xray_supplement_sha256')
        elif ctrl == 'ctrl_dec_sep_exact_sph':
            def _mut_sph_eq(rows):
                for r in rows[1:]:
                    if r[0] == 'eRASS1' and r[1] == 'real' and r[2] == '2':
                        r[4] = format(tid2_sep_er + Decimal('1e-5'), 'f')
                        return
                raise RuntimeError('missing eRASS1 real tid 2')
            _edit_csv_gz(os.path.join(ccopy, 'xmatch_control_candidates.csv.gz'), _mut_sph_eq)
            _refresh_sha(ccopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        elif ctrl == 'ctrl_dec_sep_exact_aw':
            def _mut_aw_eq(rows):
                for r in rows[1:]:
                    if r[0] == 'AllWISE' and r[1] == 'real' and r[2] == '1':
                        r[4] = format(tid1_sep_wise + Decimal('2e-4'), 'f')
                        return
                raise RuntimeError('missing AllWISE real tid 1')
            _edit_csv_gz(os.path.join(ccopy, 'xmatch_control_candidates.csv.gz'), _mut_aw_eq)
            _refresh_sha(ccopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        elif ctrl == 'ctrl_bat_tie_5e10':
            def _mut_bat_ok(rows):
                for r in rows[1:]:
                    if r[0] == 'Swift_BAT157m' and r[1] == 'real' and r[2] == '612' and r[3] == 'SWIFT J0428.8-3805':
                        r[4] = '0.0000000005'
                        return
                raise RuntimeError('missing BAT tid 612')
            _edit_csv_gz(os.path.join(ccopy, 'xmatch_control_candidates.csv.gz'), _mut_bat_ok)
            _refresh_sha(ccopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        elif ctrl == 'ctrl_bat_tie_exact_long':
            def _mut_bat_long_ok(rows):
                hit = 0
                for r in rows[1:]:
                    if r[0] == 'Swift_BAT157m' and r[1] == 'real' and r[2] == '612':
                        if r[3] == 'SWIFT J0428.6-3788':
                            r[4] = '0.0000010000000000000000000000000003'; hit += 1
                        elif r[3] == 'SWIFT J0428.8-3805':
                            r[4] = '0.0000010010000000000000000000000003'; hit += 1
                _req(hit == 2, 'missing BAT tid 612 pair')
            _edit_csv_gz(os.path.join(ccopy, 'xmatch_control_candidates.csv.gz'), _mut_bat_long_ok)
            _refresh_sha(ccopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        elif ctrl == 'r9_m_analysis_flags_neg0p0_tid0':
            def _mut_r9_neg0p0(rows):
                ci = rows[0].index('analysis_flags')
                _req(rows[1][rows[0].index('tid')] == '0', 'expected tid 0')
                rows[1][ci] = '-0.0'
            _edit_csv_gz(os.path.join(ccopy, 'fermi_17decade_master_raw.csv.gz'), _mut_r9_neg0p0)
            _refresh_sha(ccopy, 'fermi_17decade_master_raw.csv.gz', 'frozen_master_sha256')
        elif ctrl == 'r9_m_fx_erass_len256_tid8':
            def _mut_r9_m256(rows):
                ci = rows[0].index('fx_erass')
                _req(rows[9][rows[0].index('tid')] == '8' and rows[9][ci] == '4.07282037e-14', 'expected tid 8 fx_erass')
                rows[9][ci] = rows[9][ci].zfill(256)
            _edit_csv_gz(os.path.join(ccopy, 'fermi_17decade_master_raw.csv.gz'), _mut_r9_m256)
            _refresh_sha(ccopy, 'fermi_17decade_master_raw.csv.gz', 'frozen_master_sha256')
        elif ctrl == 'r9_x_bb_len256_tid58':
            def _mut_r9_x256(rows):
                ci = rows[0].index('b_flux_bb_ap')
                _req(rows[59][0] == '58' and rows[59][ci] == '5.973966081066452e-12', 'expected tid 58 b_flux_bb_ap')
                rows[59][ci] = rows[59][ci].zfill(256)
            _edit_csv_gz(os.path.join(ccopy, 'xray_quality_flags_supplement.csv.gz'), _mut_r9_x256)
            _refresh_sha(ccopy, 'xray_quality_flags_supplement.csv.gz', 'frozen_xray_supplement_sha256')
        elif ctrl == 'r9_c_sep_len256_row0':
            def _mut_r9_c256(rows):
                _req(rows[1][4] == '6.623303', 'expected C row 0 sep_arcsec')
                rows[1][4] = rows[1][4].zfill(256)
            _edit_csv_gz(os.path.join(ccopy, 'xmatch_control_candidates.csv.gz'), _mut_r9_c256)
            _refresh_sha(ccopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        if ctrl == 'ctrl_decimal_prec7':
            with decimal.localcontext() as ctx:
                ctx.prec = 7
                df_ret, sup_ret, ph_ret, _, _ = ra.validate_frozen_inputs(ccopy)
        else:
            df_ret, sup_ret, ph_ret, _, _ = ra.validate_frozen_inputs(ccopy)
        if ctrl == 'r9_m_analysis_flags_neg0p0_tid0':
            _req(struct.pack('>d', float(df_ret.loc[0, 'analysis_flags'])).hex() == '8000000000000000', 'neg0p0 sign bit lost')
        if ctrl == 'ctrl_untouched':
            # Explicit lossless handoff & tid-membership check on returned analysis frames
            _req(pd.api.types.is_numeric_dtype(df_ret['fx_csc']) and pd.api.types.is_numeric_dtype(df_ret['fx_erass']) and pd.api.types.is_numeric_dtype(df_ret['sep_wise']), 'returned numeric dtype check failed')
            _req(np.isfinite(ra.safe_log10(df_ret['fx_csc']))[58] and np.isfinite(ra.safe_log10(df_ret['fx_erass']))[8], 'tid 58/8 positive handoff check failed')
            _req(int(np.isfinite(ra.safe_log10(df_ret['fx_csc'])).sum()) == 242 and int(np.isfinite(ra.safe_log10(df_ret['fx_erass'])).sum()) == 1447, 'positive flux tid count check failed')
        shutil.rmtree(ccopy)

    t4c_probes = (
        # 5 v5 probes
        'bad_id_sha', 'empty_aw30_tids', 'bad_stride3_denom', 'bad_erass1_adql', 'swap_tid_map',
        # 18 R5-1 counterexamples
        'aw_n_parents_1', 'aw_stride_n_subset_1', 'ga_n_parents_1', 'ga_stride_n_subset_1',
        'prov_n_subset_1', 'prov_aw51_multi_0', 'prov_ga_parents_1', 'sx_east_ncand_999',
        'rxs_sep_250', 'rxs_name_bad', 'sx_transfer_2093_182', 'sx_dup_2093',
        'bad_origin_dec', 'bad_stride_rule_2', 'bad_er_col_wrong', 'drop_rxs_south',
        'bad_rxs_map', 'bad_parent_sql',
        # 19 existing R6-1 + 9 previously outside R6-1 variants (= all 27 R6 variants + missing-name)
        'xsup_swap_sx_2_7', 'xsup_swap_sx_2_666', 'r6_xsup_sx_name_swap_only',
        'xsup_bad_er_name', 'xsup_bad_sx_name', 'xsup_bad_xmm_name', 'xsup_bad_csc_name',
        'xsup_orphan_sx_flag', 'wise_clear_desig_tid1', 'erass_sep_mismatch_tid2',
        'cand_tid_decimal_2093p0', 'json_subset_tids0_false', 'json_subset_tids1_float',
        'json_rxs_east_true', 'json_aw_sph_nan_str', 'json_aw_sph_null',
        'json_aw51_multi_float', 'json_ga_parents_float', 'json_ledger_bcu_float',
        'json_rxs_etid0_float', 'r6_prov_aw30_multi_false', 'r6_prov_rxs_east_pairs_true',
        'r6_prov_aw30_etid0_float', 'r6_pur_erass_multi_false', 'r6_pur_aw_s3_30_real_float',
        'r6_pur_ga_real_float', 'r6_pur_aw_tang_max_nan', 'r6_pur_aw_tang_med_nan',
        # 33 R7-1 closure probes
        'r7_m_orph_fx_erass_tid1', 'r7_m_orph_fx_2sxps_tid133', 'r7_m_orph_fx_xmm_tid1',
        'r7_m_orph_er_p1_tid1', 'r7_m_orph_sx_rate_sb_tid133',
        'r7_m_orph_fx_erass_zero_tid1', 'r7_m_orph_fx_2sxps_zero_tid133',
        'r7_m_orph_fx_xmm_zero_tid1', 'r7_m_orph_rxs_rate_zero_tid0',
        'r7_m_orph_fx_bat_zero_tid0', 'r7_m_transfer_fx_erass_8_to_1',
        'r7_x_true_orphan_tid0', 'r7_csc_5p974', 'r7_csc_1ulp',
        'r7_ws_x_er_name', 'r7_ws_a_desig',
        'r7_dec_sep_over_sph', 'r7_dec_sep_over_aw', 'r7_bat_tie_2e9',
        'r7_te_rxs_q0_null', 'r7_te_erass_table_true', 'r7_te_g0_ref_null',
        'r7_ovf_aw_sph', 'r7_ovf_rxs_east_sep', 'r7_ovf_aw30_pct',
        'r7_obj_q_sample_ledger', 'r7_obj_p_parent_catalog', 'r7_obj_p_recipes',
        'r7_obj_g_sub0', 'r7_delcol_m_fx_erass', 'r7_delcol_x_er_name',
        'r7_delcol_a_desig', 'r7_p_4lac_3383_float',
        # 13 R8-1 closure probes
        'r8_m_fx_csc_underscore_tid58', 'r8_m_fx_erass_underscore_tid8', 'r8_m_fx_csc_fullwidth_tid58',
        'r8_m_sep_wise_underscore_tid1', 'r8_m_sep_wise_fullwidth_tid1',
        'r8_ws_m_assoc_name_lead_tid166', 'r8_ws_m_assoc_name_trail_tid166',
        'r8_ws_m_vlbi_lead_tid3', 'r8_ws_m_vlbi_trail_tid3',
        'r8_erass_tol_plus_1e40_tid2', 'r8_bat_tie_1e9_plus_3e34_tid612',
        'r8_num_over_exp_1e500', 'r8_num_over_len_257',
        # 10 new R9-1 closure probes (R9-1a signed -0 bit loss + R9-1b 257/limit/limit+1 on M, X, C)
        'r9_m_analysis_flags_neg0_tid0',
        'r9_m_fx_erass_len257_tid8', 'r9_m_fx_erass_len_limit_tid8', 'r9_m_fx_erass_len_limit_p1_tid8',
        'r9_x_bb_len257_tid58', 'r9_x_bb_len_limit_tid58', 'r9_x_bb_len_limit_p1_tid58',
        'r9_c_sep_len257_row0', 'r9_c_sep_len_limit_row0', 'r9_c_sep_len_limit_p1_row0',
    )
    for probe_name in t4c_probes:
        pcopy = os.path.join(td, probe_name)
        shutil.copytree(os.path.join(root, 'data'), pcopy)
        prov_p = os.path.join(pcopy, 'acquisition_provenance.json')
        pur_p = os.path.join(pcopy, 'xmatch_purity_receipts.json')
        g0_p = os.path.join(pcopy, 'gate_v0_live_receipts.json')
        cand_p = os.path.join(pcopy, 'xmatch_control_candidates.csv.gz')
        m_p = os.path.join(pcopy, 'fermi_17decade_master_raw.csv.gz')
        xsup_p = os.path.join(pcopy, 'xray_quality_flags_supplement.csv.gz')
        ph_p = os.path.join(pcopy, 'allwise_ph_qual_supplement.csv.gz')
        if probe_name == 'bad_id_sha':
            o = _read_json(prov_p)
            o['parent_catalog']['tid_assignment_contract']['tid_name_map_sha256'] = 'invalid_rule'
            _write_json(prov_p, o)
        elif probe_name == 'empty_aw30_tids':
            o = _read_json(prov_p)
            o['deterministic_control_subset_1201']['allwise_le_3p0_east_tids'] = []
            _write_json(prov_p, o)
        elif probe_name == 'bad_stride3_denom':
            o = _read_json(pur_p)
            o['AllWISE']['deterministic_stride3_1201_check']['le_3p0_arcsec']['n_real_parents'] = 1
            _write_json(pur_p, o)
        elif probe_name == 'bad_erass1_adql':
            o = _read_json(prov_p)
            o['catalog_recipes_and_verified_controls']['eRASS1']['adql_queries'] = ['SELECT ... broken']
            _write_json(prov_p, o)
        elif probe_name == 'swap_tid_map':
            m_path = os.path.join(pcopy, 'tid_name_map.csv')
            with open(m_path, encoding='utf-8') as f:
                mlines = f.readlines()
            mlines[1], mlines[2] = mlines[2], mlines[1]
            with open(m_path, 'w', encoding='utf-8', newline='\n') as f:
                f.writelines(mlines)
        elif probe_name == 'aw_n_parents_1':
            o = _read_json(pur_p); o['AllWISE']['n_parents_queried'] = 1; _write_json(pur_p, o)
        elif probe_name == 'aw_stride_n_subset_1':
            o = _read_json(pur_p); o['AllWISE']['deterministic_stride3_1201_check']['n_subset_queried'] = 1; _write_json(pur_p, o)
        elif probe_name == 'ga_n_parents_1':
            o = _read_json(pur_p); o['Gaia_DR3']['n_parents_queried'] = 1; _write_json(pur_p, o)
        elif probe_name == 'ga_stride_n_subset_1':
            o = _read_json(pur_p); o['Gaia_DR3']['deterministic_stride3_1201_check']['n_subset_queried'] = 1; _write_json(pur_p, o)
        elif probe_name == 'prov_n_subset_1':
            o = _read_json(prov_p); o['deterministic_control_subset_1201']['n_subset'] = 1; _write_json(prov_p, o)
        elif probe_name == 'prov_aw51_multi_0':
            o = _read_json(prov_p); o['catalog_recipes_and_verified_controls']['AllWISE']['full3602_n_real_le_5p1']['multi'] = 0; _write_json(prov_p, o)
        elif probe_name == 'prov_ga_parents_1':
            o = _read_json(prov_p); o['catalog_recipes_and_verified_controls']['Gaia_DR3']['full3602_n_real_le_3p0']['parents'] = 1; _write_json(prov_p, o)
        elif probe_name == 'sx_east_ncand_999':
            o = _read_json(prov_p); o['catalog_recipes_and_verified_controls']['Swift_2SXPS']['east_matches'][0]['n_candidates'] = 999; _write_json(prov_p, o)
        elif probe_name in ('rxs_sep_250', 'rxs_name_bad', 'sx_transfer_2093_182', 'sx_dup_2093', 'erass_sep_mismatch_tid2', 'cand_tid_decimal_2093p0'):
            with gzip.open(cand_p, 'rt', encoding='utf-8') as f:
                ctext = f.read()
            if probe_name == 'rxs_sep_250':
                _req('ROSAT_2RXS,east,2246,2RXS J160624.0+181522,23.308775' in ctext, 'missing 2RXS row')
                ctext = ctext.replace('ROSAT_2RXS,east,2246,2RXS J160624.0+181522,23.308775',
                                      'ROSAT_2RXS,east,2246,2RXS J160624.0+181522,250.000000', 1)
            elif probe_name == 'rxs_name_bad':
                _req('ROSAT_2RXS,east,2246,2RXS J160624.0+181522,23.308775' in ctext, 'missing 2RXS row')
                ctext = ctext.replace('ROSAT_2RXS,east,2246,2RXS J160624.0+181522,23.308775',
                                      'ROSAT_2RXS,east,2246,bad,23.308775', 1)
            elif probe_name == 'sx_transfer_2093_182':
                _req('Swift_2SXPS,east,2093,2SXPS J123058.0+122335,9.485943' in ctext, 'missing 2SXPS 2093 row')
                ctext = ctext.replace('Swift_2SXPS,east,2093,2SXPS J123058.0+122335,9.485943',
                                      'Swift_2SXPS,east,182,2SXPS J123058.0+122335,9.485943', 1)
            elif probe_name == 'sx_dup_2093':
                _req('Swift_2SXPS,east,2093,2SXPS J123058.0+122335,9.485943' in ctext, 'missing 2SXPS 2093 row')
                ctext = ctext.replace('Swift_2SXPS,east,2093,2SXPS J123058.0+122335,9.485943',
                                      'Swift_2SXPS,east,2093,2SXPS J123057.9+122322,7.248923', 1)
            elif probe_name == 'erass_sep_mismatch_tid2':
                _req('eRASS1,real,2,' in ctext, 'missing eRASS1 tid 2 row')
                clines = ctext.splitlines()
                for ci, cl in enumerate(clines):
                    if cl.startswith('eRASS1,real,2,'):
                        parts = cl.split(',')
                        parts[4] = '14.875000'
                        clines[ci] = ','.join(parts)
                        break
                ctext = '\n'.join(clines) + '\n'
            elif probe_name == 'cand_tid_decimal_2093p0':
                _req('Swift_2SXPS,east,2093,2SXPS J123058.0+122335,9.485943' in ctext, 'missing 2SXPS 2093 row')
                ctext = ctext.replace('Swift_2SXPS,east,2093,2SXPS J123058.0+122335,9.485943',
                                      'Swift_2SXPS,east,2093.0,2SXPS J123058.0+122335,9.485943', 1)
            with gzip.open(cand_p, 'wt', encoding='utf-8', compresslevel=1, newline='\n') as f:
                f.write(ctext)
            _refresh_sha(pcopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        elif probe_name == 'bad_origin_dec':
            o = _read_json(prov_p); o['parent_catalog']['tid_assignment_contract']['origin_and_warning'] = 'Assigned by ascending assoc_dec'; _write_json(prov_p, o)
        elif probe_name == 'bad_stride_rule_2':
            o = _read_json(prov_p); o['deterministic_control_subset_1201']['rule'] = 'tid % 3 == 2'; _write_json(prov_p, o)
        elif probe_name == 'bad_er_col_wrong':
            o = _read_json(prov_p)
            q0 = o['catalog_recipes_and_verified_controls']['eRASS1']['adql_queries'][0]
            o['catalog_recipes_and_verified_controls']['eRASS1']['adql_queries'][0] = q0.replace('c.error_radius', 'c.error_radius_wrong', 1)
            _write_json(prov_p, o)
        elif probe_name == 'drop_rxs_south':
            o = _read_json(prov_p)
            o['catalog_recipes_and_verified_controls']['ROSAT_2RXS']['adql_queries'] = [
                o['catalog_recipes_and_verified_controls']['ROSAT_2RXS']['adql_queries'][0]
            ]
            _write_json(prov_p, o)
        elif probe_name == 'bad_rxs_map':
            o = _read_json(prov_p); o['catalog_recipes_and_verified_controls']['ROSAT_2RXS']['column_mapping']['bb_flux'] = 'rxs_rate'; _write_json(prov_p, o)
        elif probe_name == 'bad_parent_sql':
            o = _read_json(prov_p); o['parent_catalog']['fermilpsc_adql_query'] = 'SELECT bad FROM fermilpsc WHERE 1=0'; _write_json(prov_p, o)
        elif probe_name in ('xsup_swap_sx_2_7', 'xsup_swap_sx_2_666'):
            t_other = 7 if probe_name == 'xsup_swap_sx_2_7' else 666
            def _mut_swap(rows, toth=t_other):
                hdr = rows[0]
                cols = [i for i, k in enumerate(hdr) if k.startswith('sx_')]
                a, b = rows[3], rows[toth + 1]
                _req(a[0] == '2' and b[0] == str(toth), 'swap tid alignment error')
                for ci in cols:
                    a[ci], b[ci] = b[ci], a[ci]
            _edit_csv_gz(xsup_p, _mut_swap)
            _refresh_sha(pcopy, 'xray_quality_flags_supplement.csv.gz', 'frozen_xray_supplement_sha256')
        elif probe_name == 'r6_xsup_sx_name_swap_only':
            def _mut_sw_nm(rows):
                ci = rows[0].index('sx_name')
                rows[3][ci], rows[8][ci] = rows[8][ci], rows[3][ci]
            _edit_csv_gz(xsup_p, _mut_sw_nm)
            _refresh_sha(pcopy, 'xray_quality_flags_supplement.csv.gz', 'frozen_xray_supplement_sha256')
        elif probe_name in ('xsup_bad_er_name', 'xsup_bad_sx_name', 'xsup_bad_xmm_name', 'xsup_bad_csc_name'):
            col_nm = probe_name.replace('xsup_bad_', '')
            def _mut_bad_nm(rows, cn=col_nm):
                ci = rows[0].index(cn)
                for r in rows[1:]:
                    if r[ci].strip():
                        r[ci] = 'bad'
                        return
                raise RuntimeError('no populated row for ' + cn)
            _edit_csv_gz(xsup_p, _mut_bad_nm)
            _refresh_sha(pcopy, 'xray_quality_flags_supplement.csv.gz', 'frozen_xray_supplement_sha256')
        elif probe_name == 'xsup_orphan_sx_flag':
            def _mut_orph(rows):
                ci = rows[0].index('sx_name')
                for r in rows[1:]:
                    if r[ci].strip():
                        r[ci] = ''
                        return
            _edit_csv_gz(xsup_p, _mut_orph)
            _refresh_sha(pcopy, 'xray_quality_flags_supplement.csv.gz', 'frozen_xray_supplement_sha256')
        elif probe_name == 'wise_clear_desig_tid1':
            def _mut_wise(rows):
                ci = rows[0].index('allwise_designation')
                _req(rows[2][0] == '1' and rows[2][ci].strip() != '', 'expected populated tid 1 designation')
                rows[2][ci] = ''
            _edit_csv_gz(ph_p, _mut_wise)
            _refresh_sha(pcopy, 'allwise_ph_qual_supplement.csv.gz', 'frozen_allwise_ph_qual_supplement_sha256')
        elif probe_name == 'json_subset_tids0_false':
            o = _read_json(prov_p); o['deterministic_control_subset_1201']['subset_tids'][0] = False; _write_json(prov_p, o)
        elif probe_name == 'json_subset_tids1_float':
            o = _read_json(prov_p); o['deterministic_control_subset_1201']['subset_tids'][1] = 3.0; _write_json(prov_p, o)
        elif probe_name == 'json_rxs_east_true':
            o = _read_json(pur_p); o['ROSAT_2RXS']['n_east_120arcsec_parents'] = True; _write_json(pur_p, o)
        elif probe_name == 'json_aw_sph_nan_str':
            o = _read_json(pur_p); o['AllWISE']['max_real_sep_arcsec_spherical'] = 'NaN'; _write_json(pur_p, o)
        elif probe_name == 'json_aw_sph_null':
            o = _read_json(pur_p); o['AllWISE']['max_real_sep_arcsec_spherical'] = None; _write_json(pur_p, o)
        elif probe_name == 'json_aw51_multi_float':
            o = _read_json(prov_p); o['catalog_recipes_and_verified_controls']['AllWISE']['full3602_n_real_le_5p1']['multi'] = 30.0; _write_json(prov_p, o)
        elif probe_name == 'json_ga_parents_float':
            o = _read_json(prov_p); o['catalog_recipes_and_verified_controls']['Gaia_DR3']['full3602_n_real_le_3p0']['parents'] = 3227.0; _write_json(prov_p, o)
        elif probe_name == 'json_ledger_bcu_float':
            o = _read_json(pur_p); o['sample_ledger']['stype_counts']['bcu'] = 1323.0; _write_json(pur_p, o)
        elif probe_name == 'json_rxs_etid0_float':
            o = _read_json(pur_p); o['ROSAT_2RXS']['east_matched_tids'][0] = 2246.0; _write_json(pur_p, o)
        elif probe_name == 'r6_prov_aw30_multi_false':
            o = _read_json(prov_p); o['catalog_recipes_and_verified_controls']['AllWISE']['full3602_n_real_le_3p0']['multi'] = False; _write_json(prov_p, o)
        elif probe_name == 'r6_prov_rxs_east_pairs_true':
            o = _read_json(prov_p); o['catalog_recipes_and_verified_controls']['ROSAT_2RXS']['n_east_pairs'] = True; _write_json(prov_p, o)
        elif probe_name == 'r6_prov_aw30_etid0_float':
            o = _read_json(prov_p); o['deterministic_control_subset_1201']['allwise_le_3p0_east_tids'][0] = 3.0; _write_json(prov_p, o)
        elif probe_name == 'r6_pur_erass_multi_false':
            o = _read_json(pur_p); o['eRASS1']['n_real_multi_candidate_parents'] = False; _write_json(pur_p, o)
        elif probe_name == 'r6_pur_aw_s3_30_real_float':
            o = _read_json(pur_p); o['AllWISE']['deterministic_stride3_1201_check']['le_3p0_arcsec']['n_real_parents'] = 1121.0; _write_json(pur_p, o)
        elif probe_name == 'r6_pur_ga_real_float':
            o = _read_json(pur_p); o['Gaia_DR3']['n_real_parents'] = 3227.0; _write_json(pur_p, o)
        elif probe_name == 'r6_pur_aw_tang_max_nan':
            o = _read_json(pur_p); o['AllWISE']['max_real_sep_arcsec_stored_tangent'] = 'NaN'; _write_json(pur_p, o)
        elif probe_name == 'r6_pur_aw_tang_med_nan':
            o = _read_json(pur_p); o['AllWISE']['median_sep_arcsec_stored_tangent'] = 'NaN'; _write_json(pur_p, o)
        elif probe_name in (
            'r7_m_orph_fx_erass_tid1', 'r7_m_orph_fx_2sxps_tid133', 'r7_m_orph_fx_xmm_tid1',
            'r7_m_orph_er_p1_tid1', 'r7_m_orph_sx_rate_sb_tid133',
            'r7_m_orph_fx_erass_zero_tid1', 'r7_m_orph_fx_2sxps_zero_tid133',
            'r7_m_orph_fx_xmm_zero_tid1', 'r7_m_orph_rxs_rate_zero_tid0',
            'r7_m_orph_fx_bat_zero_tid0',
        ):
            spec = {
                'r7_m_orph_fx_erass_tid1': (1, 'fx_erass', '1e-12'),
                'r7_m_orph_fx_2sxps_tid133': (133, 'fx_2sxps', '1e-12'),
                'r7_m_orph_fx_xmm_tid1': (1, 'fx_xmm', '1e-12'),
                'r7_m_orph_er_p1_tid1': (1, 'er_p1', '1e-13'),
                'r7_m_orph_sx_rate_sb_tid133': (133, 'sx_rate_sb', '0.01'),
                'r7_m_orph_fx_erass_zero_tid1': (1, 'fx_erass', '0.0'),
                'r7_m_orph_fx_2sxps_zero_tid133': (133, 'fx_2sxps', '0.0'),
                'r7_m_orph_fx_xmm_zero_tid1': (1, 'fx_xmm', '0.0'),
                'r7_m_orph_rxs_rate_zero_tid0': (0, 'rxs_rate', '0.0'),
                'r7_m_orph_fx_bat_zero_tid0': (0, 'fx_bat', '0.0'),
            }[probe_name]
            def _mut_m_orph(rows, sp=spec):
                ti, cn, val = sp
                ci = rows[0].index(cn)
                _req(rows[ti + 1][rows[0].index('tid')] == str(ti) and rows[ti + 1][ci] == '', 'expected empty unmatched cell')
                rows[ti + 1][ci] = val
            _edit_csv_gz(m_p, _mut_m_orph)
            _refresh_sha(pcopy, 'fermi_17decade_master_raw.csv.gz', 'frozen_master_sha256')
        elif probe_name == 'r7_m_transfer_fx_erass_8_to_1':
            def _mut_xfer(rows):
                ci = rows[0].index('fx_erass')
                _req(rows[9][ci] == '4.07282037e-14' and rows[2][ci] == '', 'expected tid 8->1 transfer preconditions')
                rows[9][ci] = ''
                rows[2][ci] = '4.07282037e-14'
            _edit_csv_gz(m_p, _mut_xfer)
            _refresh_sha(pcopy, 'fermi_17decade_master_raw.csv.gz', 'frozen_master_sha256')
        elif probe_name == 'r7_x_true_orphan_tid0':
            def _mut_x0(rows):
                ci_nm = rows[0].index('sx_name')
                ci_fl = rows[0].index('sx_detect_flag')
                _req(rows[1][0] == '0' and rows[1][ci_nm] == '' and rows[1][ci_fl] == '', 'expected blank tid 0 sx')
                rows[1][ci_fl] = '0'
            _edit_csv_gz(xsup_p, _mut_x0)
            _refresh_sha(pcopy, 'xray_quality_flags_supplement.csv.gz', 'frozen_xray_supplement_sha256')
        elif probe_name in ('r7_csc_5p974', 'r7_csc_1ulp'):
            val = '5.974e-12' if probe_name == 'r7_csc_5p974' else '5.973966081066453e-12'
            def _mut_csc_bad(rows, v=val):
                ci = rows[0].index('b_flux_bb_ap')
                _req(rows[59][0] == '58', 'expected tid 58')
                rows[59][ci] = v
            _edit_csv_gz(xsup_p, _mut_csc_bad)
            _refresh_sha(pcopy, 'xray_quality_flags_supplement.csv.gz', 'frozen_xray_supplement_sha256')
        elif probe_name == 'r7_ws_x_er_name':
            def _mut_ws_x(rows):
                ci = rows[0].index('er_name')
                for r in rows[1:]:
                    if r[ci] != '':
                        r[ci] = ' ' + r[ci]
                        return
            _edit_csv_gz(xsup_p, _mut_ws_x)
            _refresh_sha(pcopy, 'xray_quality_flags_supplement.csv.gz', 'frozen_xray_supplement_sha256')
        elif probe_name == 'r7_ws_a_desig':
            def _mut_ws_a(rows):
                ci = rows[0].index('allwise_designation')
                rows[2][ci] = rows[2][ci] + ' '
            _edit_csv_gz(ph_p, _mut_ws_a)
            _refresh_sha(pcopy, 'allwise_ph_qual_supplement.csv.gz', 'frozen_allwise_ph_qual_supplement_sha256')
        elif probe_name == 'r7_dec_sep_over_sph':
            def _mut_sph_ov(rows):
                for r in rows[1:]:
                    if r[0] == 'eRASS1' and r[1] == 'real' and r[2] == '2':
                        r[4] = format(tid2_sep_er + Decimal('1e-5') + Decimal('1e-12'), 'f')
                        return
            _edit_csv_gz(cand_p, _mut_sph_ov)
            _refresh_sha(pcopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        elif probe_name == 'r7_dec_sep_over_aw':
            def _mut_aw_ov(rows):
                for r in rows[1:]:
                    if r[0] == 'AllWISE' and r[1] == 'real' and r[2] == '1':
                        r[4] = format(tid1_sep_wise + Decimal('2e-4') + Decimal('1e-12'), 'f')
                        return
            _edit_csv_gz(cand_p, _mut_aw_ov)
            _refresh_sha(pcopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        elif probe_name == 'r7_bat_tie_2e9':
            def _mut_bat_bad(rows):
                for r in rows[1:]:
                    if r[0] == 'Swift_BAT157m' and r[1] == 'real' and r[2] == '612' and r[3] == 'SWIFT J0428.8-3805':
                        r[4] = '0.000000002'
                        return
            _edit_csv_gz(cand_p, _mut_bat_bad)
            _refresh_sha(pcopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        elif probe_name == 'r7_te_rxs_q0_null':
            o = _read_json(prov_p); o['catalog_recipes_and_verified_controls']['ROSAT_2RXS']['adql_queries'][0] = None; _write_json(prov_p, o)
        elif probe_name == 'r7_te_erass_table_true':
            o = _read_json(prov_p); o['catalog_recipes_and_verified_controls']['eRASS1']['table'] = True; _write_json(prov_p, o)
        elif probe_name == 'r7_te_g0_ref_null':
            o = _read_json(g0_p); o['prior_art_references_r2'][0]['ref'] = None; _write_json(g0_p, o)
        elif probe_name == 'r7_ovf_aw_sph':
            o = _read_json(pur_p); o['AllWISE']['max_real_sep_arcsec_spherical'] = 10 ** 309; _write_json(pur_p, o)
        elif probe_name == 'r7_ovf_rxs_east_sep':
            o = _read_json(prov_p); o['catalog_recipes_and_verified_controls']['ROSAT_2RXS']['east_matches'][0]['sep_arcsec'] = 10 ** 309; _write_json(prov_p, o)
        elif probe_name == 'r7_ovf_aw30_pct':
            o = _read_json(pur_p); o['AllWISE']['full3602_by_radius']['le_3p0_arcsec']['east_over_real_pct'] = 10 ** 309; _write_json(pur_p, o)
        elif probe_name == 'r7_obj_q_sample_ledger':
            o = _read_json(pur_p); o['sample_ledger'] = []; _write_json(pur_p, o)
        elif probe_name == 'r7_obj_p_parent_catalog':
            o = _read_json(prov_p); o['parent_catalog'] = None; _write_json(prov_p, o)
        elif probe_name == 'r7_obj_p_recipes':
            o = _read_json(prov_p); o['catalog_recipes_and_verified_controls'] = []; _write_json(prov_p, o)
        elif probe_name == 'r7_obj_g_sub0':
            o = _read_json(g0_p); o['skydex_hunt_and_llms']['r5_hunt_snapshot_2026_12_27']['submissions'][0] = 'bad'; _write_json(g0_p, o)
        elif probe_name == 'r7_delcol_m_fx_erass':
            def _dm(rows):
                ci = rows[0].index('fx_erass')
                for r in rows: del r[ci]
            _edit_csv_gz(m_p, _dm)
            _refresh_sha(pcopy, 'fermi_17decade_master_raw.csv.gz', 'frozen_master_sha256')
        elif probe_name == 'r7_delcol_x_er_name':
            def _dx(rows):
                ci = rows[0].index('er_name')
                for r in rows: del r[ci]
            _edit_csv_gz(xsup_p, _dx)
            _refresh_sha(pcopy, 'xray_quality_flags_supplement.csv.gz', 'frozen_xray_supplement_sha256')
        elif probe_name == 'r7_delcol_a_desig':
            def _da(rows):
                ci = rows[0].index('allwise_designation')
                for r in rows: del r[ci]
            _edit_csv_gz(ph_p, _da)
            _refresh_sha(pcopy, 'allwise_ph_qual_supplement.csv.gz', 'frozen_allwise_ph_qual_supplement_sha256')
        elif probe_name == 'r7_p_4lac_3383_float':
            o = _read_json(prov_p); o['ancillary_sources']['4LAC_DR3']['n_matched_parents'] = 3383.0; _write_json(prov_p, o)
        elif probe_name in (
            'r8_m_fx_csc_underscore_tid58', 'r8_m_fx_erass_underscore_tid8', 'r8_m_fx_csc_fullwidth_tid58',
            'r8_m_sep_wise_underscore_tid1', 'r8_m_sep_wise_fullwidth_tid1',
            'r8_ws_m_assoc_name_lead_tid166', 'r8_ws_m_assoc_name_trail_tid166',
            'r8_ws_m_vlbi_lead_tid3', 'r8_ws_m_vlbi_trail_tid3',
            'r8_num_over_exp_1e500', 'r8_num_over_len_257',
        ):
            r8_m_spec = {
                'r8_m_fx_csc_underscore_tid58': (58, 'fx_csc', '5.973_966081066452e-12'),
                'r8_m_fx_erass_underscore_tid8': (8, 'fx_erass', '4.072_82037e-14'),
                'r8_m_fx_csc_fullwidth_tid58': (58, 'fx_csc', '\uff15.973966081066452e-12'),
                'r8_m_sep_wise_underscore_tid1': (1, 'sep_wise', '0.181_96129295257893'),
                'r8_m_sep_wise_fullwidth_tid1': (1, 'sep_wise', '\uff10.18196129295257893'),
                'r8_ws_m_assoc_name_lead_tid166': (166, 'assoc_name', ' RX J062308.0-643619'),
                'r8_ws_m_assoc_name_trail_tid166': (166, 'assoc_name', 'RX J062308.0-643619 '),
                'r8_ws_m_vlbi_lead_tid3': (3, 'vlbi_assoc_name', ' RFC J1026-8543'),
                'r8_ws_m_vlbi_trail_tid3': (3, 'vlbi_assoc_name', 'RFC J1026-8543 '),
                'r8_num_over_exp_1e500': (2, 'fx_erass', '1e500'),
                'r8_num_over_len_257': (2, 'sep_er', '0.' + ('0' * 254) + '1'),
            }[probe_name]
            def _mut_r8_m(rows, sp=r8_m_spec):
                ti, cn, val = sp
                ci = rows[0].index(cn)
                _req(rows[ti + 1][rows[0].index('tid')] == str(ti), f'expected tid {ti}')
                rows[ti + 1][ci] = val
            _edit_csv_gz(m_p, _mut_r8_m)
            _refresh_sha(pcopy, 'fermi_17decade_master_raw.csv.gz', 'frozen_master_sha256')
        elif probe_name == 'r8_erass_tol_plus_1e40_tid2':
            def _mut_e40(rows):
                for r in rows[1:]:
                    if r[0] == 'eRASS1' and r[1] == 'real' and r[2] == '2':
                        r[4] = '1.3226409303314732000000000000000000000001'
                        return
                raise RuntimeError('missing eRASS1 tid 2')
            _edit_csv_gz(cand_p, _mut_e40)
            _refresh_sha(pcopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        elif probe_name == 'r8_bat_tie_1e9_plus_3e34_tid612':
            def _mut_bat_long_bad(rows):
                hit = 0
                for r in rows[1:]:
                    if r[0] == 'Swift_BAT157m' and r[1] == 'real' and r[2] == '612':
                        if r[3] == 'SWIFT J0428.6-3788':
                            r[4] = '0.0000010000000000000000000000000006'; hit += 1
                        elif r[3] == 'SWIFT J0428.8-3805':
                            r[4] = '0.0000010010000000000000000000000009'; hit += 1
                _req(hit == 2, 'missing BAT tid 612 pair')
            _edit_csv_gz(cand_p, _mut_bat_long_bad)
            _refresh_sha(pcopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        elif probe_name == 'r9_m_analysis_flags_neg0_tid0':
            def _mut_r9_neg0(rows):
                ci = rows[0].index('analysis_flags')
                _req(rows[1][rows[0].index('tid')] == '0', 'expected tid 0')
                rows[1][ci] = '-0'
            _edit_csv_gz(m_p, _mut_r9_neg0)
            _refresh_sha(pcopy, 'fermi_17decade_master_raw.csv.gz', 'frozen_master_sha256')
        elif probe_name in ('r9_m_fx_erass_len257_tid8', 'r9_m_fx_erass_len_limit_tid8', 'r9_m_fx_erass_len_limit_p1_tid8'):
            lim = csv.field_size_limit()
            nlen = {'r9_m_fx_erass_len257_tid8': 257, 'r9_m_fx_erass_len_limit_tid8': lim, 'r9_m_fx_erass_len_limit_p1_tid8': lim + 1}[probe_name]
            def _mut_r9_mlen(rows, nl=nlen):
                ci = rows[0].index('fx_erass')
                _req(rows[9][rows[0].index('tid')] == '8' and rows[9][ci] == '4.07282037e-14', 'expected tid 8 fx_erass')
                rows[9][ci] = rows[9][ci].zfill(nl)
            _edit_csv_gz(m_p, _mut_r9_mlen)
            _refresh_sha(pcopy, 'fermi_17decade_master_raw.csv.gz', 'frozen_master_sha256')
        elif probe_name in ('r9_x_bb_len257_tid58', 'r9_x_bb_len_limit_tid58', 'r9_x_bb_len_limit_p1_tid58'):
            lim = csv.field_size_limit()
            nlen = {'r9_x_bb_len257_tid58': 257, 'r9_x_bb_len_limit_tid58': lim, 'r9_x_bb_len_limit_p1_tid58': lim + 1}[probe_name]
            def _mut_r9_xlen(rows, nl=nlen):
                ci = rows[0].index('b_flux_bb_ap')
                _req(rows[59][0] == '58' and rows[59][ci] == '5.973966081066452e-12', 'expected tid 58 b_flux_bb_ap')
                rows[59][ci] = rows[59][ci].zfill(nl)
            _edit_csv_gz(xsup_p, _mut_r9_xlen)
            _refresh_sha(pcopy, 'xray_quality_flags_supplement.csv.gz', 'frozen_xray_supplement_sha256')
        elif probe_name in ('r9_c_sep_len257_row0', 'r9_c_sep_len_limit_row0', 'r9_c_sep_len_limit_p1_row0'):
            lim = csv.field_size_limit()
            nlen = {'r9_c_sep_len257_row0': 257, 'r9_c_sep_len_limit_row0': lim, 'r9_c_sep_len_limit_p1_row0': lim + 1}[probe_name]
            def _mut_r9_clen(rows, nl=nlen):
                _req(rows[1][4] == '6.623303', 'expected C row 0 sep_arcsec')
                rows[1][4] = rows[1][4].zfill(nl)
            _edit_csv_gz(cand_p, _mut_r9_clen)
            _refresh_sha(pcopy, 'xmatch_control_candidates.csv.gz', 'frozen_control_candidates_sha256', 'archived_candidate_table_sha256')
        else:
            raise RuntimeError(f'Unhandled T4c probe: {probe_name}')
        caught_p = False
        try:
            ra.validate_frozen_inputs(pcopy)
        except Exception as exc_other:
            if type(exc_other) is ValueError:
                caught_p = True
            else:
                raise RuntimeError(f'Probe {probe_name} raised non-exact ValueError {type(exc_other).__name__}: {exc_other}')
        shutil.rmtree(pcopy)
        _req(caught_p, f'validate_frozen_inputs did not reject semantic tamper probe {probe_name}!')

# T4b: Target-leakage disqualification AND exact G4 2.50 boundary
m_live = _read_json(os.path.join(root, 'outputs', 'verified_metrics.json'))
m_leak = copy.deepcopy(m_live)
m_leak['zeroshot_unadjusted_pred_leakage_max_diff'] = 1e-8
v_leak = ra.classify_scale_v1(m_leak)
_req((not v_leak['accepted_discovery']) and v_leak['status'] == 'DISQUALIFIED_TARGET_LEAKAGE', str(v_leak))
_req(not v_leak['gates']['G4_unadjusted_and_recentered_cross_observatory_transfer'], 'G4 stayed True on leakage!')

m_zfail = copy.deepcopy(m_live)
m_zfail['zeroshot_transfers']['East_2SXPS_to_West_eRASS1']['z_m3_vs_m1_unadjusted'] = 2.499999
v_zfail = ra.classify_scale_v1(m_zfail)
_req(not v_zfail['gates']['G4_unadjusted_and_recentered_cross_observatory_transfer'], 'G4 passed at 2.499999!')
_req(v_zfail['status'] != 'CERTIFIED_MEASUREMENT_CROSSOVER_LAW', v_zfail['status'])

print(f"SUB_T1_T4C_OK:{v1['classification']}|{m2['observatories']['eRASS1_West']['dbic_31']:+.1f}|{v2['classification']}|{v3['classification']}|{v_leak['status']}|{len(pos_ctrls)}_ctrl_ok+{len(t4c_probes)}_prov_probes=ValueError")
"""
    res_sub = subprocess.run([sys.executable, "-B", "-", root], input=tf_script, capture_output=True, text=True)
    if res_sub.returncode != 0:
        raise AssertionError(f"Subprocess T1-T4c counterfactuals failed:\n{res_sub.stdout}\n{res_sub.stderr}")
    sub_tag = res_sub.stdout.strip().split("SUB_T1_T4C_OK:")[-1]

    # T5a-k: Real-subprocess negative custody & CLI closure probes (ALL must exit rc=2 AND emit 0 B stdout!)
    # plus T5l-m: Order-independent read-only --help precedence probes (--all --help --seal AND --all --seal --help)
    real_pin = sha256_file(os.path.join(root, "SHA256SUMS.txt"))
    with tempfile.TemporaryDirectory(prefix="multiwave_v10_t5_") as td:
        for mode in (
            "byte_flip_json", "byte_flip_png", "rogue_file", "empty_pycache",
            "empty_extra_dir", "dup_manifest", "nested_manifest", "wrong_pin",
            "mixed_flags", "abbrev_seal", "dup_verify_pin",
        ):
            bcopy = os.path.join(td, mode)
            shutil.copytree(root, bcopy)
            cmd = [sys.executable, "-B", os.path.join(bcopy, "verify_offline.py"), "--check-manifest"]
            if mode == "byte_flip_json":
                tp = os.path.join(bcopy, "outputs", "verified_metrics.json")
                raw = bytearray(open(tp, "rb").read())
                raw[-2] = ord(" ") if raw[-2] != ord(" ") else ord("\n")
                open(tp, "wb").write(raw)
            elif mode == "byte_flip_png":
                tp = os.path.join(bcopy, "figures", "fig2_energy_crossover_ladder.png")
                raw = bytearray(open(tp, "rb").read())
                raw[-10] ^= 0x01
                open(tp, "wb").write(raw)
            elif mode == "rogue_file":
                open(os.path.join(bcopy, "rogue_untracked.txt"), "w", encoding="utf-8").write("tamper\n")
            elif mode == "empty_pycache":
                os.makedirs(os.path.join(bcopy, "__pycache__"))
            elif mode == "empty_extra_dir":
                os.makedirs(os.path.join(bcopy, "extra_empty_dir"))
            elif mode == "dup_manifest":
                mp = os.path.join(bcopy, "SHA256SUMS.txt")
                lines = open(mp, encoding="utf-8").readlines()
                open(mp, "w", encoding="utf-8", newline="\n").writelines(lines + [lines[0]])
            elif mode == "nested_manifest":
                open(os.path.join(bcopy, "data", "SHA256SUMS.txt"), "w", encoding="utf-8").write("nested\n")
            elif mode == "wrong_pin":
                cmd = [sys.executable, "-B", os.path.join(bcopy, "verify_offline.py"),
                       "--all", "--verify-pin", "0" * 64]
            elif mode == "mixed_flags":
                cmd = [sys.executable, "-B", os.path.join(bcopy, "verify_offline.py"), "--seal", "--all"]
            elif mode == "abbrev_seal":
                cmd = [sys.executable, "-B", os.path.join(bcopy, "verify_offline.py"), "--se"]
            elif mode == "dup_verify_pin":
                cmd = [sys.executable, "-B", os.path.join(bcopy, "verify_offline.py"),
                       "--check-manifest", "--verify-pin", "0" * 64, "--verify-pin", real_pin]

            res = subprocess.run(cmd, capture_output=True)
            if res.returncode != 2:
                raise RuntimeError(f"T5 {mode} expected rc=2, got {res.returncode}: stderr={res.stderr}")
            if len(res.stdout) != 0:
                raise RuntimeError(f"T5 {mode} expected 0 B stdout on failure, got {len(res.stdout)} B: {res.stdout}")

        # Verify order-independent --help precedence (both orders print help, exit 0, 0 B stderr, read-only)
        hcopy = os.path.join(td, "help_precedence")
        shutil.copytree(root, hcopy)
        for h_args in (["--all", "--help", "--seal"], ["--all", "--seal", "--help"]):
            res_h = subprocess.run([sys.executable, "-B", os.path.join(hcopy, "verify_offline.py")] + h_args, capture_output=True)
            if res_h.returncode != 0 or len(res_h.stderr) != 0 or len(res_h.stdout) == 0:
                raise RuntimeError(f"T5 help precedence {h_args} failed: rc={res_h.returncode} stderr={res_h.stderr}")
        if sha256_file(os.path.join(hcopy, "SHA256SUMS.txt")) != real_pin:
            raise RuntimeError("T5 help precedence mutated SHA256SUMS.txt!")

        # Verify strict boolean rejection in check_ast_and_hygiene (integer 1 in gate must raise AssertionError)
        icopy = os.path.join(td, "int_gate_reject")
        shutil.copytree(root, icopy)
        for vp in (os.path.join(icopy, "VERDICT.json"), os.path.join(icopy, "outputs", "VERDICT.json")):
            vd = load_strict_json(vp)
            vd["gates"]["G1_west_erass1_sign_flip_and_dbic"] = 1
            open(vp, "w", encoding="utf-8", newline="\n").write(json.dumps(vd, indent=2, sort_keys=True) + "\n")
        int_rejected = False
        try:
            check_ast_and_hygiene(icopy)
        except AssertionError:
            int_rejected = True
        if not int_rejected:
            raise RuntimeError("check_ast_and_hygiene failed to reject integer 1 gate mutation!")

    # T6: Verify zero-leakage metrics recorded in verified_metrics.json
    m_live = load_strict_json(os.path.join(root, "outputs", "verified_metrics.json"))
    if m_live["zeroshot_coef_leakage_max_diff"] != 0.0:
        raise RuntimeError("coef leakage non-zero!")
    if m_live["zeroshot_unadjusted_pred_leakage_max_diff"] != 0.0:
        raise RuntimeError("unadjusted pred leakage non-zero!")

    print(
        f"TAMPER_TESTS_PASS: T1-T4c({sub_tag}, neg_flux=ValueError), "
        f"T5(11 negative rc=2/0B probes + 2 order-independent --help probes + strict-bool gate test), "
        f"T6(zero_leakage coef=0.0, unadj_pred=0.0)"
    )


def main():
    ap = argparse.ArgumentParser(
        description="Offline Forensic Verifier for 17.2-Decade Multi-Wavelength Bundle (bundle_p2_v10, revision=11). "
                    "Any invocation containing -h/--help prints help and exits 0 read-only regardless of flag order; "
                    "abbreviations and duplicate flags are rejected (rc=2, 0 B stdout).",
        allow_abbrev=False,
    )
    grp = ap.add_mutually_exclusive_group()
    grp.add_argument("--seal", action="store_true", help="Clean runtime caches and seal SHA256SUMS.txt")
    grp.add_argument("--check-manifest", action="store_true", help="Verify SHA256SUMS.txt strictly (rc=2, 0 B stdout on failure)")
    grp.add_argument("--all", action="store_true", help="Run full offline certification suite")
    ap.add_argument(
        "--verify-pin", action="append", default=None,
        help="Verify root SHA256SUMS.txt against expected 64-hex SHA-256 digest (duplicate flags rejected)",
    )

    # Order-independent read-only help precedence before any conflict/duplicate check
    raw_argv = sys.argv[1:]
    if "-h" in raw_argv or "--help" in raw_argv:
        ap.print_help()
        sys.exit(0)

    # Reject duplicate primary flags before any action/write
    for flag in ("--seal", "--check-manifest", "--all"):
        if raw_argv.count(flag) > 1:
            fail_err(f"CLI_FAIL: duplicate flag {flag} forbidden", code=2)

    # Reject unknown/mixed/duplicate flags with rc=2 and 0 B stdout BEFORE any write
    args, unknown = ap.parse_known_args()
    if unknown:
        fail_err(f"CLI_FAIL: unrecognized arguments: {unknown}", code=2)
    if args.verify_pin is not None and len(args.verify_pin) > 1:
        fail_err("CLI_FAIL: duplicate --verify-pin flags forbidden", code=2)
    verify_pin = args.verify_pin[0] if args.verify_pin else None
    if args.seal and verify_pin is not None:
        fail_err("CLI_FAIL: --seal cannot be combined with --verify-pin", code=2)

    if args.seal:
        seal_manifest(BUNDLE_DIR)
        return

    if verify_pin is not None:
        verify_external_pin(BUNDLE_DIR, verify_pin)
        if not args.check_manifest and not args.all:
            if not check_manifest(BUNDLE_DIR):
                sys.exit(2)
            print(f"PIN_PASS: SHA256SUMS.txt matches pin {verify_pin.lower()}")
            return

    if args.check_manifest:
        ok = check_manifest(BUNDLE_DIR)
        sys.exit(0 if ok else 2)

    if args.all:
        # Fail closed on manifest & directory closure BEFORE running hygiene or importing pipeline!
        if not check_manifest(BUNDLE_DIR):
            sys.exit(2)
        check_ast_and_hygiene(BUNDLE_DIR)
        run_cold_replays(BUNDLE_DIR)
        run_counterfactual_and_tamper_tests(BUNDLE_DIR)
        if verify_pin is not None:
            verify_external_pin(BUNDLE_DIR, verify_pin)
        if not check_manifest(BUNDLE_DIR):
            sys.exit(2)
        print("ALL_OFFLINE_CHECKS_PASSED!")
        return

    ap.print_help()


if __name__ == "__main__":
    main()
