"""Standalone zero-dependency verification script for the AS-003 TOI-6284.03 bundle.

Run from inside the unpacked archive or repository root:
    python verify_toi6284_bundle.py
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RSUN_OVER_REARTH = 109.07637070600963

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CITATION.cff",
    ".zenodo.json",
    "canonical_toi6284_numbers.json",
    "toi6284_03_vetting_dossier_scrubbed.json",
    "tess_and_exofop_input_manifest.json",
    "fig1_toi6284_validation.png",
    "fig1_toi6284_validation.pdf",
]

PATH_PATTERNS = [
    r"[A-Za-z]:[/\\](?:Users|Projects)",
    r"/(?:home|Users|opt)/[A-Za-z0-9_.-]+",
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errors: list[str] = []
    passed = 0

    def check(cond: bool, msg: str) -> None:
        nonlocal passed
        if cond:
            passed += 1
            print(f"[PASS] {msg}")
        else:
            errors.append(msg)
            print(f"[FAIL] {msg}")

    total_bytes = 0
    for rel in REQUIRED_FILES:
        p = ROOT / rel
        ok = p.exists() and p.stat().st_size > 0
        if ok:
            total_bytes += p.stat().st_size
            print(f"  file: {rel} ({p.stat().st_size} B, sha256={sha256_file(p)[:16]})")
        check(ok, f"Required file present: {rel}")
    check(total_bytes < 5 * 1024 * 1024, f"Bundle size < 5 MB ({total_bytes / 1e6:.2f} MB)")

    canon = json.loads((ROOT / "canonical_toi6284_numbers.json").read_text(encoding="utf-8"))
    dossier = json.loads((ROOT / "toi6284_03_vetting_dossier_scrubbed.json").read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / "tess_and_exofop_input_manifest.json").read_text(encoding="utf-8"))

    # Prior art check
    check(
        canon["study_role_and_prior_art"]["is_original_discovery"] is False
        and "2607.23781" in canon["study_role_and_prior_art"]["primary_prior_discovery"],
        "Prior discovery Tschudi (2026, arXiv:2607.23781) explicitly credited",
    )

    # Recompute box & trapezoid radius
    r_star = float(canon["host_star"]["radius_rsun"])
    dep_box = float(dossier["lightcurve"]["box"]["depth_ppm"])
    dep_trap = float(dossier["lightcurve"]["trapezoid"]["depth_ppm"])
    rp_box = math.sqrt(dep_box * 1e-6) * r_star * RSUN_OVER_REARTH
    rp_trap = math.sqrt(dep_trap * 1e-6) * r_star * RSUN_OVER_REARTH
    check(
        abs(rp_box - 1.0947) < 0.005 and abs(rp_trap - 1.1923) < 0.005,
        f"Recomputed radii exact: box {rp_box:.3f} R_E, trapezoid {rp_trap:.3f} R_E",
    )

    # Recompute 6-sector pixel odds
    summed = dossier["pixel_summary"]["summed_host_dlogL"]
    margin = float(summed[0]) - max(float(x) for x in summed[1:])
    odds = math.exp(margin)
    check(
        abs(margin - 23.6996) < 0.01 and odds > 1.9e10,
        f"6-sector 2D TPF margin +{margin:.2f} nats -> {odds:.2e}:1 odds verified",
    )

    # SMC & honest 7/7 + 2 N/A checks
    smc = dossier["smc"]
    ag = canon["bayesian_validation_smc"]["automated_quality_checks"]
    check(
        abs(float(smc["FPP_raw"]) - 0.00034228) < 1e-6
        and float(smc["NFPP_raw"]) < 1e-15
        and ag["applicable_passed"] == 7 and ag["not_applicable_count"] == 2,
        f"SMC FPP_raw={100*smc['FPP_raw']:.4f}%, NFPP={smc['NFPP_raw']:.2e}, 7/7 checks (2 N/A) verified",
    )

    check(
        len(manifest["tess_spoc_lightcurves"]) == 6
        and len(manifest["tess_spoc_tpfs"]) == 6
        and len(manifest["gemini_south_zorro_contrast_curves"]) == 2,
        "Public manifest indexes 6 SPOC LC + 6 SPOC TPF + 2 Gemini-S Zorro files",
    )

    text_exts = {".json", ".md", ".cff", ".py", ".txt"}
    leaks = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if not p.is_file():
            continue
        if p.suffix.lower() in text_exts or p.name in ("LICENSE", ".zenodo.json"):
            c = p.read_text(encoding="utf-8", errors="ignore")
            for pat in PATH_PATTERNS:
                if re.search(pat, c):
                    leaks.append(f"{p.name}:{pat}")
    check(len(leaks) == 0, f"Public path hygiene scan (hits={leaks})")

    print(f"Checks passed: {passed} | Errors: {len(errors)}")
    print(f"OVERALL_PASS: {len(errors) == 0} | Errors: {len(errors)}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
