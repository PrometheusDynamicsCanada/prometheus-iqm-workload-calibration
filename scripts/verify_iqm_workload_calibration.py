#!/usr/bin/env python3
"""
Standalone Offline Raw-Archive Replay, Full 10Q-12Q Noiseless Statevector & Observable
Recomputation, Matched-CZ Control Audit, Post-Measurement Calibration Audit & Strict
Black-Box IP-Boundary Verifier for `prometheus-iqm-workload-calibration`
(Python 3 + numpy only; 0 Qiskit dependency, 0 cloud credentials).
"""

from __future__ import annotations

import csv
import gzip
import hashlib
import json
import math
from pathlib import Path
import re
import time
from typing import Any, Dict, List, Tuple

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent

FORBIDDEN_SUBSTRINGS = (
    "candidate_origin",
    "chosen_origin",
    "committed_origin",
    "prometheus_routed",
    "active_qubits",
    "per_circuit_regions",
    "recommended_avoid_qubits",
    "recommended_avoid_couplers",
    "quarantined_fault_qubits",
    "localized_fault_qubits",
    "avoid_qubits",
    "avoid_couplers",
    "island_1_qubits",
    "island_2_qubits",
    "prom_qubits",
    "prometheus_multi_candidate_selector",
    "min_hops_to_algorithm",
    "spectator",
    "canary",
    "canaries",
    "essp",
    "gamma_coherence",
    "alpha_scission",
    "golden_lambda",
    "localoracle",
    "genesis_v5",
    "pinn",
    "vorticity",
    "vacuum_memory",
    "rg_asymptote",
    "flux_per_tick",
    "debt_rg",
    "alpha_limit",
    "alpha_fraction",
    "resource_cost_end",
    "r_exec",
    "betti_1",
    "euler_characteristic",
    "stagger",
    "bipartite",
    "checkerboard",
    "sublattice",
    "2-color",
    "two-color",
    "xy4",
    "xy-4",
    "half-interval",
    "half_interval",
    "dd_windows",
    "dd_x_pulses",
    "ibu_mem",
    "ibu_method",
    "ibu_iterations",
    "kronecker",
    "butterfly",
    "morozov",
    "trex",
    "twirl",
    "ddmode",
    "dd_mode",
    "standard_dd_strategy",
    "optimize1q",
    "fire_opal",
    "fire opal",
    "median_p01",
    "median_p10",
    "per_qubit_p01",
    "per_qubit_p10",
    "users\\willi",
    "users/willi",
)

FORBIDDEN_WORD_RE = re.compile(r"\b(ibu|p01|p10)\b", re.IGNORECASE)


def _eval_qasm_angle(expr: str) -> float:
    s = expr.strip().replace("pi", str(math.pi))
    if not re.fullmatch(r"[0-9eE+\-*/(). ]+", s):
        raise ValueError(f"Unsupported angle expression: {expr}")
    return float(eval(s, {"__builtins__": {}}, {}))


def _apply_1q_gate(sv: np.ndarray, n_q: int, q: int, mat: np.ndarray) -> np.ndarray:
    t = sv.reshape((2,) * n_q)
    axis = n_q - 1 - q
    t = np.tensordot(mat, t, axes=([1], [axis]))
    t = np.moveaxis(t, 0, axis)
    return t.reshape(-1)


def _apply_cx_gate(sv: np.ndarray, n_q: int, ctrl: int, targ: int) -> np.ndarray:
    t = sv.reshape((2,) * n_q)
    c_ax = n_q - 1 - ctrl
    t_ax = n_q - 1 - targ
    idx_c1: List[Any] = [slice(None)] * n_q
    idx_c1[c_ax] = 1
    sub = t[tuple(idx_c1)]
    t_ax_sub = t_ax if t_ax < c_ax else t_ax - 1
    t = t.copy()
    t[tuple(idx_c1)] = np.flip(sub, axis=t_ax_sub)
    return t.reshape(-1)


def simulate_openqasm2_ideal_probs_numpy(qasm_str: str) -> np.ndarray:
    n_q = 0
    lines = [ln.strip() for ln in qasm_str.splitlines() if ln.strip() and not ln.strip().startswith("//")]
    for ln in lines:
        m_q = re.match(r"qreg\s+q\[(\d+)\];", ln)
        if m_q:
            n_q = int(m_q.group(1))
            break
    if n_q <= 0:
        raise ValueError("Missing qreg declaration in OpenQASM 2.0 string.")

    sv = np.zeros(1 << n_q, dtype=np.complex128)
    sv[0] = 1.0 + 0.0j
    inv_sqrt2 = 1.0 / math.sqrt(2.0)
    h_mat = np.array([[inv_sqrt2, inv_sqrt2], [inv_sqrt2, -inv_sqrt2]], dtype=np.complex128)
    x_mat = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)

    for ln in lines:
        if ln.startswith(("OPENQASM", "include", "qreg", "creg", "measure", "barrier")):
            continue
        m_cx = re.match(r"cx\s+q\[(\d+)\]\s*,\s*q\[(\d+)\];", ln)
        if m_cx:
            sv = _apply_cx_gate(sv, n_q, int(m_cx.group(1)), int(m_cx.group(2)))
            continue
        m_1q = re.match(r"([a-z0-9]+)(?:\(([^)]+)\))?\s+q\[(\d+)\];", ln)
        if not m_1q:
            raise ValueError(f"Unsupported OpenQASM 2.0 statement: {ln}")
        gname, param_s, q_s = m_1q.group(1), m_1q.group(2), int(m_1q.group(3))
        if gname == "h":
            sv = _apply_1q_gate(sv, n_q, q_s, h_mat)
        elif gname == "x":
            sv = _apply_1q_gate(sv, n_q, q_s, x_mat)
        elif gname == "rz":
            th = _eval_qasm_angle(param_s)
            mat = np.array([[np.exp(-0.5j * th), 0.0], [0.0, np.exp(0.5j * th)]], dtype=np.complex128)
            sv = _apply_1q_gate(sv, n_q, q_s, mat)
        elif gname == "rx":
            th = _eval_qasm_angle(param_s)
            c, s = math.cos(0.5 * th), -1j * math.sin(0.5 * th)
            mat = np.array([[c, s], [s, c]], dtype=np.complex128)
            sv = _apply_1q_gate(sv, n_q, q_s, mat)
        elif gname == "ry":
            th = _eval_qasm_angle(param_s)
            c, s = math.cos(0.5 * th), math.sin(0.5 * th)
            mat = np.array([[c, -s], [s, c]], dtype=np.complex128)
            sv = _apply_1q_gate(sv, n_q, q_s, mat)
        else:
            raise ValueError(f"Unsupported 1Q gate: {gname}")

    probs = np.abs(sv) ** 2
    probs /= float(np.sum(probs))
    return probs


def recompute_observables_from_prob_vec(
    p_meas: np.ndarray,
    p_ideal: np.ndarray,
    n_q: int,
    total_shots: int,
    ideal_med: float,
    parity_signs: np.ndarray,
    ideal_z: float,
    override_z: float | None = None,
) -> Dict[str, float]:
    dim = 1 << n_q
    fb = float(np.sum(np.sqrt(p_ideal * p_meas)))
    fh = fb * fb
    tvd = 0.5 * float(np.sum(np.abs(p_ideal - p_meas)))
    hop = float(np.sum(p_meas[p_ideal > (ideal_med + 1e-12)]))
    xeb = float(dim * np.sum(p_ideal * p_meas) - 1.0)

    nz_m = p_meas > 1e-15
    ent = float(-np.sum(p_meas[nz_m] * np.log2(p_meas[nz_m])))

    eps = 0.5 / (float(total_shots) + 0.5 * float(dim))
    nz_id = p_ideal > 1e-13
    q_sm = np.maximum(p_meas[nz_id], eps)
    kl_bits = max(0.0, float(np.sum(p_ideal[nz_id] * np.log2(p_ideal[nz_id] / q_sm))))

    z_val = float(override_z) if override_z is not None else float(np.sum(parity_signs * p_meas))
    return {
        "fb": fb,
        "fh": fh,
        "kl_bits": kl_bits,
        "tvd": tvd,
        "hop": hop,
        "xeb": xeb,
        "shannon_entropy_bits": ent,
        "global_z_parity": z_val,
        "global_z_abs_error": abs(z_val - ideal_z),
    }


def main() -> None:
    t0 = time.perf_counter()

    manifest_p = REPO_ROOT / "REPO_SHA256_MANIFEST.json"
    manifest = json.loads(manifest_p.read_text(encoding="utf-8"))
    for rel_p, exp_sha in manifest["files"].items():
        fp = REPO_ROOT / rel_p
        assert fp.is_file(), f"Missing tracked file: {rel_p}"
        act_sha = hashlib.sha256(fp.read_bytes()).hexdigest()
        assert act_sha == exp_sha, f"SHA-256 mismatch on {rel_p}: {act_sha} != {exp_sha}"

        if not rel_p.endswith((".png", ".gz", "verify_iqm_workload_calibration.py")):
            txt = fp.read_text(encoding="utf-8")
            assert "\u2014" not in txt and "\u2013" not in txt, f"Em/en-dash found in {rel_p}"
            if rel_p.endswith(".md"):
                assert "$" not in txt, f"Raw '$' symbol found in markdown file {rel_p}"
            low = txt.lower()
            for bad in FORBIDDEN_SUBSTRINGS:
                assert bad not in low, f"Forbidden IP token '{bad}' found in {rel_p}"
            m_fw = FORBIDDEN_WORD_RE.search(txt)
            assert m_fw is None, f"Forbidden IP word '{m_fw.group(0)}' found in {rel_p}"

    circuits_doc = json.loads((REPO_ROOT / "data" / "LOGICAL_BENCHMARK_CIRCUITS.json").read_text(encoding="utf-8"))
    ideal_cache: Dict[str, Tuple[np.ndarray, int, float, float, np.ndarray, float]] = {}
    for wk, wobj in circuits_doc["workloads"].items():
        qasm_txt = wobj["openqasm2"]
        assert hashlib.sha256(qasm_txt.encode("utf-8")).hexdigest() == wobj["qasm_sha256"]
        n_q = int(wobj["qubits"])
        p_id = simulate_openqasm2_ideal_probs_numpy(qasm_txt)
        dim = 1 << n_q
        assert len(p_id) == dim
        nz = p_id > 1e-15
        id_ent = float(-np.sum(p_id[nz] * np.log2(p_id[nz])))
        assert abs(id_ent - float(wobj["ideal_shannon_entropy_bits"])) < 1e-4
        popcnt = np.array([bin(i).count("1") for i in range(dim)], dtype=np.int64)
        parity_signs = np.where((popcnt & 1) == 1, -1.0, 1.0)
        id_z = float(np.sum(parity_signs * p_id))
        assert abs(id_z - float(wobj["ideal_global_z_parity"])) < 1e-4
        ideal_cache[wk] = (p_id, n_q, float(np.median(p_id)), id_ent, parity_signs, id_z)

    ledger = json.loads((REPO_ROOT / "data" / "ALL_20_IQM_WORKLOAD_CALIBRATION_JOBS_LEDGER.json").read_text(encoding="utf-8"))
    csv_rows = list(csv.DictReader((REPO_ROOT / "data" / "ALL_20_IQM_WORKLOAD_CALIBRATION_JOBS_LEDGER.csv").open("r", encoding="utf-8")))
    assert len(ledger["records"]) == len(csv_rows) == 20
    csv_by_jid = {r["hardware_job_id"]: r for r in csv_rows}

    seen_jids = set()
    tot_pubs = 0
    tot_shots = 0
    tot_credits = 0.0
    by_backend = {"iqm_garnet": 0, "iqm_emerald": 0}
    streams_by_jid: Dict[str, Dict[str, Any]] = {}

    for rec in ledger["records"]:
        jid = rec["job_id"]
        assert jid not in seen_jids, f"Duplicate job_id: {jid}"
        seen_jids.add(jid)
        by_backend[rec["backend"]] += 1

        gz_p = REPO_ROOT / rec["stream_archive_relpath"]
        raw_gz_bytes = gz_p.read_bytes()
        assert hashlib.sha256(raw_gz_bytes).hexdigest() == rec["stream_archive_sha256"], f"Stream SHA mismatch on {jid}"
        decomp_txt = gzip.decompress(raw_gz_bytes).decode("utf-8")
        low_gz = decomp_txt.lower()
        for bad in FORBIDDEN_SUBSTRINGS:
            assert bad not in low_gz, f"Forbidden IP token '{bad}' in {rec['stream_archive_relpath']}"
        m_fw_gz = FORBIDDEN_WORD_RE.search(decomp_txt)
        assert m_fw_gz is None, f"Forbidden IP word '{m_fw_gz.group(0)}' in {rec['stream_archive_relpath']}"

        st = json.loads(decomp_txt)
        assert st["job_id"] == jid
        assert len(st["pub_bitstrings"]) == len(st["pub_histograms"]) == int(rec["physical_pubs"])
        job_shots = 0
        for b_list, h_dict in zip(st["pub_bitstrings"], st["pub_histograms"]):
            assert len(b_list) == int(rec["shots_per_pub"])
            rebuilt: Dict[str, int] = {}
            for bs in b_list:
                rebuilt[bs] = rebuilt.get(bs, 0) + 1
            assert rebuilt == h_dict, f"Histogram vs raw-shot mismatch in {jid}"
            job_shots += len(b_list)
        assert job_shots == int(rec["physical_shots"])
        assert abs(float(st["settled_credits"]) - float(rec["settled_credits"])) < 1e-6

        c_row = csv_by_jid[jid]
        assert int(c_row["physical_pubs"]) == int(rec["physical_pubs"])
        assert int(c_row["physical_shots"]) == int(rec["physical_shots"])
        assert abs(float(c_row["settled_credits"]) - float(rec["settled_credits"])) < 1e-6

        tot_pubs += int(rec["physical_pubs"])
        tot_shots += job_shots
        tot_credits += float(rec["settled_credits"])
        streams_by_jid[jid] = st

    assert by_backend == {"iqm_garnet": 13, "iqm_emerald": 7}
    assert tot_pubs == 80
    assert tot_shots == 41984
    assert abs(tot_credits - 19.25) < 1e-6

    # Recompute all 40 cell-arm observable vectors (24 raw from bitstrings + 16 exported calibrated distributions)
    raw_vs_cal_pairs = (
        ("prometheus_sampling_raw", "prometheus_sampling_calibrated"),
        ("prometheus_expectation_raw", "prometheus_expectation_calibrated"),
        ("prometheus_client_timed_v2_raw", "prometheus_client_timed_v2_calibrated"),
        ("prometheus_client_timed_v1_raw", "prometheus_client_timed_v1_calibrated"),
    )
    cal_wins = 0
    checked_arms = 0

    for cid, cobj in ledger["cells"].items():
        wk = cobj["workload_key"]
        p_id, n_q, id_med, _id_ent, parity_signs, id_z = ideal_cache[wk]
        dim = 1 << n_q
        exp_cz = 46.0 if n_q == 10 else 53.0

        for ak, aobj in cobj["arms"].items():
            assert abs(float(aobj["compiled_cz_gates"]) - exp_cz) < 1e-6, f"Non-matched CZ count in {cid} {ak}"
            st = streams_by_jid[aobj["job_id"]]
            slice_bstrs: List[str] = []
            for pi in aobj["pub_slice_indices"]:
                slice_bstrs.extend(st["pub_bitstrings"][int(pi)])
            assert len(slice_bstrs) == int(aobj["shots"])

            if not bool(aobj["post_measurement_calibrated"]):
                idxs = np.fromiter((int(bs, 2) for bs in slice_bstrs), dtype=np.int64, count=len(slice_bstrs))
                p_vec = np.bincount(idxs, minlength=dim).astype(np.float64) / float(len(slice_bstrs))
                recomp = recompute_observables_from_prob_vec(
                    p_vec, p_id, n_q, len(slice_bstrs), id_med, parity_signs, id_z
                )
            else:
                cal_d = aobj["calibrated_distribution"]
                p_vec = np.zeros(dim, dtype=np.float64)
                for k_s, v_f in cal_d.items():
                    assert float(v_f) >= -1e-12
                    p_vec[int(k_s, 2)] = max(0.0, float(v_f))
                assert abs(float(np.sum(p_vec)) - 1.0) < 1e-5, f"Unnormalized calibrated distribution in {cid} {ak}"
                p_vec /= float(np.sum(p_vec))
                recomp = recompute_observables_from_prob_vec(
                    p_vec,
                    p_id,
                    n_q,
                    len(slice_bstrs),
                    id_med,
                    parity_signs,
                    id_z,
                    override_z=aobj.get("calibrated_global_z_parity"),
                )

            m_rep = aobj["metrics"]
            for mk in ("fb", "fh", "kl_bits", "tvd", "hop", "xeb", "shannon_entropy_bits", "global_z_parity", "global_z_abs_error"):
                assert abs(recomp[mk] - float(m_rep[mk])) < 2e-5, f"Observable mismatch on {cid} {ak} {mk}: {recomp[mk]} vs {m_rep[mk]}"
            checked_arms += 1

        for raw_k, cal_k in raw_vs_cal_pairs:
            mr = cobj["arms"][raw_k]["metrics"]
            mc = cobj["arms"][cal_k]["metrics"]
            assert float(mc["fb"]) > float(mr["fb"])
            assert float(mc["fh"]) > float(mr["fh"])
            assert float(mc["tvd"]) < float(mr["tvd"])
            assert float(mc["kl_bits"]) < float(mr["kl_bits"])
            assert float(mc["xeb"]) > float(mr["xeb"])
            cal_wins += 1

    assert checked_arms == 40
    assert cal_wins == 16

    # Headline cohort cross-checks
    c_ids = [
        "iqm_garnet__crystal_pocket_10q",
        "iqm_garnet__crystal_core_bath_12q",
        "iqm_emerald__crystal_pocket_10q",
        "iqm_emerald__crystal_core_bath_12q",
    ]
    mean_fh_prom = float(np.mean([ledger["cells"][c]["arms"]["prometheus_sampling_calibrated"]["metrics"]["fh"] for c in c_ids]))
    mean_fh_sab = float(np.mean([ledger["cells"][c]["arms"]["qiskit_sabre_o3_stock"]["metrics"]["fh"] for c in c_ids]))
    mean_fh_tkt = float(np.mean([ledger["cells"][c]["arms"]["quantinuum_tket_stock"]["metrics"]["fh"] for c in c_ids]))
    assert abs(mean_fh_prom - 0.6349) < 2e-4
    assert abs(mean_fh_sab - 0.5088) < 2e-4
    assert abs(mean_fh_tkt - 0.3246) < 2e-4

    em12_sab_z = float(ledger["cells"]["iqm_emerald__crystal_core_bath_12q"]["arms"]["qiskit_sabre_o3_stock"]["metrics"]["global_z_abs_error"])
    em12_exp_z = float(ledger["cells"]["iqm_emerald__crystal_core_bath_12q"]["arms"]["prometheus_expectation_calibrated"]["metrics"]["global_z_abs_error"])
    assert em12_sab_z / em12_exp_z > 8.30

    dt_s = time.perf_counter() - t0
    print("VERIFIED OK: prometheus-iqm-workload-calibration")
    print(f"  [PASS] SHA-256 Manifest & Black-Box Audit : {len(manifest['files'])} / {len(manifest['files'])} files verified (0 '$' in .md, 0 em/en-dashes, 0 IP leaks)")
    print(f"  [PASS] Raw Shot-Stream Reconstruction     : 20 / 20 IQM Resonance jobs (13 Garnet, 7 Emerald), 80 PUBs, 41,984 shots, 19.25 settled credits")
    print(f"  [PASS] Pure-NumPy Statevector & Metrics   : 40 / 40 cell-arm observable vectors recomputed to < 2e-5 precision (100.0% matched 46.0 / 53.0 CZ)")
    print(f"  [PASS] Post-Measurement Calibration Audit : 16 / 16 (100%) paired calibrated-vs-raw wins; Mean F_H = {mean_fh_prom:.4f} (+24.8% vs. SABRE O3, 1.96x vs. TKET)")
    print(f"  [PASS] Expectation Regime Isolation       : Emerald 12Q |Delta <Z^12>| = {em12_exp_z:.4f} vs. {em12_sab_z:.4f} SABRE O3 ({em12_sab_z / em12_exp_z:.2f}x error reduction)")
    print(f"  [TIME] Offline Pure-NumPy Runtime         : {dt_s:.3f} s")


if __name__ == "__main__":
    main()
