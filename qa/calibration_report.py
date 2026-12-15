#!/usr/bin/env python3
"""Classify the existing heterogeneous diagnostic cases; do not estimate sensitivity."""
import csv, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
TESTS = ROOT / "cldf/tests.csv"
CONTROL_TYPES = {
 "CAL_MOBILIAN_JARGON_x_CHOCTAW": ("pidgin_contact", "Mobilian Jargon is described as a Muskogean-based pidgin and interlingual medium among diverse Southeastern groups; this is a pidgin/lexifier diagnostic, not a simple donor-recipient loan inventory."),
 "CAL_MIKASUKI_x_CREEK": ("inheritance", "Mikasuki and Creek are members of the Muskogean family; this is an inherited-cognacy control, not an independent contact-positive example."),
 "CAL_KOASATI_x_ALABAMA": ("inheritance", "Koasati and Alabama are related Muskogean languages; this is an inherited-cognacy control, not an independent contact-positive example."),
 "CAL_YUCHI_x_CREEK": ("contact_context", "Yuchi communities were historically associated with Creek-speaking towns and later relocated alongside Creek neighbors. The cited sources establish contact context, not a gold-standard list of Yuchi-to-Creek lexical loans."),
 "CAL_NATCHEZ_x_CREEK": ("contact_context", "Haas's Natchez consultants spoke Creek, which served as an intermediary language, and archival records note Natchez materials made after Creek. This establishes a contact context, not a fully adjudicated list of lexical loans for this exact test."),
}
def main():
 with TESTS.open(encoding="utf-8-sig", newline="") as handle: rows=list(csv.DictReader(handle))
 controls=[r for r in rows if r.get("Hypothesis","").strip().lower()=="calibration" and r.get("ID","").strip() in CONTROL_TYPES]
 if {r["ID"] for r in controls} != set(CONTROL_TYPES): raise SystemExit("Calibration cases do not match the five explicitly classified diagnostic cases.")
 cases=[]
 for r in controls:
  kind,evidence=CONTROL_TYPES[r["ID"]]
  cases.append({"test":r["ID"],"control_type":kind,"recipient":r["Recipient"],"donor":r["Donor"],"shared_concepts":int(r["N_Items"]),"detected":r.get("Verdict","").strip().lower()=="detected","permutation_p":float(r["P_Perm"]),"max_rule_p":float(r["P_Max"]),"evidence_note":evidence})
 grouped={}
 for kind in sorted({c["control_type"] for c in cases}):
  subset=[c for c in cases if c["control_type"]==kind]
  grouped[kind]={"cases":len(subset),"detected":sum(c["detected"] for c in subset),"not_detected":sum(not c["detected"] for c in subset)}
 detected=sum(c["detected"] for c in cases)
 report={"title":"Timucua contact-detection diagnostic audit","source":"cldf/tests.csv","source_scope":"five heterogeneous diagnostic cases; no new simulations; not a gold-standard sensitivity panel","cases":cases,"summary":{"total_cases":len(cases),"detected":detected,"not_detected":len(cases)-detected,"by_control_type":grouped,"sensitivity_estimate":None,"specificity_estimate":None},"interpretation":["The five cases are not a homogeneous set of independent contact-positive controls.","The two same-family comparisons (Mikasuki–Creek and Koasati–Alabama) are inheritance diagnostics, not contact-sensitivity controls.","Mobilian Jargon–Choctaw is a pidgin/lexifier diagnostic and was detected.","Yuchi–Creek and Natchez–Creek are contact-context stress tests at 33 and 38 shared concepts; the cited evidence does not make either a gold-standard list of lexical loans.","The aggregate 3/5 fraction must not be reported as sensitivity. The panel also lacks defensible negative controls, so specificity cannot be estimated.","The current null result cannot exclude small, localized, or lexically restricted contact layers."]}
 out=ROOT/"qa/calibration_report.json"; out.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8"); print(json.dumps(report["summary"],indent=2)); print(f"Wrote {out.relative_to(ROOT)}")
if __name__=="__main__": main()
