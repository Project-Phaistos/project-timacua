#!/usr/bin/env python3
"""Guard the public lexical-candidate summary against source-audit overclaims."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
with (ROOT / "sources/broadwell_candidate_audit.csv").open(encoding="utf-8-sig", newline="") as f:
    rows = {r["candidate_id"]: r for r in csv.DictReader(f)}
row = rows.get("TIM-NEHA-003")
if row is None:
    raise SystemExit("Missing TIM-NEHA-003 source-audit record.")
if not row["decision"].startswith("Remove from the candidate-evidence set"):
    raise SystemExit("The neha/niha comparison is still presented as a supported candidate.")
template = (ROOT / "build/site/template.html").read_text(encoding="utf-8")
script = (ROOT / "build/site/site.js").read_text(encoding="utf-8")
if "not supported as a loan candidate" not in template:
    raise SystemExit("Website template lacks the neha/niha source caveat.")
if "not supported without independent source verification" not in script:
    raise SystemExit("Website findings lack the neha/niha source caveat.")
print("Candidate-claim QA: PASS")
