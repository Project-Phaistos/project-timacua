# Release QA and calibration audit

Run from the repository root:

- `python qa/check_release.py` validates row counts, unique IDs, foreign keys and CLDF extents for the public data.
- `python qa/calibration_report.py` regenerates the five-positive-control contact-detection summary from the committed test table.
- `python qa/audit_analysis_source.py` checks the archived analysis code for portability and decision-rule hazards.
- `python qa/compare_sqlite.py` compares rebuilt SQLite table contents and schema definitions with the committed database.
- `python qa/check_candidate_claims.py` checks that the public candidate summary reflects the source audit and does not overstate the *neha–niha* comparison.
- `python -m unittest discover -s tests -v` tests the archival-text annotation validator.

## Contact-detection calibration

The calibration audit classifies five heterogeneous diagnostic cases: two inheritance checks, one pidgin/lexifier comparison, and two contact-context stress tests. Three are detected and two are not, but the aggregate 3/5 is not a sensitivity estimate. See [calibration_controls.md](calibration_controls.md) for source evidence and the distinction between inheritance and contact. The current table has no defensible negative-control panel, so specificity cannot be estimated.

The next experiment is specified in [`calibration_design.md`](calibration_design.md), with an intentionally empty, source-backed control-entry template in [`calibration_controls_template.csv`](calibration_controls_template.csv). The template is not a dataset and contains no invented control examples.

See [`calibration_controls.md`](calibration_controls.md) for the evidence classification of the existing cases.

## Archived analysis source audit

The committed machine-readable findings are in [`analysis_source_audit.json`](analysis_source_audit.json); CI regenerates the file and checks that it is unchanged.

The archived code counts five assessable criteria and requires six for the strong candidate tier, so no candidate can reach it. That is the registered rule: the pre-registration says the strong tier "is unreachable in the pilot because C5 and C6 cannot be assessed", and the audit checks that the sentence is present. In the pilot no candidate survives Benjamini–Hochberg correction and none meets more than four criteria, so no threshold would have changed a tier. The audit also detects an environment-specific absolute fallback path for external datasets. The H1 source-check script separately corrects an archived negative count of -6 caused by bitwise inversion of an object column.

These findings are reported rather than silently rewriting scientific decisions. The strong tier opens only when C5 (opacity) and C6 (chronology) are adjudicated. The reproduction workflow sets `TIMUCUA_EXT` and restores external datasets at the exact commits recorded in `cldf/provenance.json`. The reproduction sequence no longer creates an extra manifest; the pre-registered hypotheses and decision rules remain unchanged.

## SQLite rebuild comparison

The rebuild workflow regenerates CLDF, SQLite, wide tables and the website from the archived source package. The SQLite comparator distinguishes binary-file changes from changes to actual table contents or schema. Machine-readable source, calibration and SQLite comparison reports are published as GitHub Actions artifacts.

See [`research_roadmap.md`](research_roadmap.md) for the proposed validation and research sequence.

## Scope

These checks establish release integrity and reproducibility properties; they do not validate historical-linguistic interpretations or replace independent expert review. The complete downstream analysis rerun is a separate workflow: [`reproduce-analysis.yml`](../.github/workflows/reproduce-analysis.yml). It starts from the archived Stage 1 inputs and uses provenance-pinned external datasets.
