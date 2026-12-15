# Timucua downstream reproduction — 15 December 2026

## Execution

- Repository: `Project-Phaistos/project-timacua`
- Branch: `research-improvements-dec-2026`
- Commit tested: `22bedfdb37f3c9f6eb51865d2883a9e9b079f22e`
- Workflow: [Timucua analysis pipeline, run 9](https://github.com/Project-Phaistos/project-timacua/actions/runs/49426140821)
- Result: **completed successfully**. All analysis stages, repository-output rebuild, and artifact upload completed.
- Release QA: [run 133](https://github.com/Project-Phaistos/project-timacua/actions/runs/49426140766), completed successfully.
- Artifact: `timucua-analysis-run`, 84,619,950 bytes; retained by GitHub until 14 January 2027.
- Archived analysis package SHA-256: `00c1274e6278bda988b0713c93d4de05176e7c1ddbf0fe0fb46054ae3551309b`.
- External source pins: ASJP `cf4bf0d13c95256b1b48f440d07c5c098500a770`; WOLD `1df62b9bdc7292b35982aea49b4d5bd1951f6f3e`; IDS `bf6c9f8c7d25c15e61e338f3ed29ae46b844c0f8`; WALS `81298aa26d01fdc11b769bcc7fa87ad9e43d7ccd`; Concepticon `a89063d5657022a4ac11c557baef4958809e7c91`.
- Recorded key package versions: LingPy 2.6.14, LingRex 1.4.2, NumPy 2.4.6, pandas 3.1.2, pycldf 2.2.0, python-igraph 1.0.0, SciPy 1.17.1.

## Reproduced findings

- **H2 confirmatory:** retained the null. Mikasuki-residue × Timucua: 15 concepts, ΔS = +0.0243, z = +0.6412, permutation p = 0.2594; two-way maximum p = 0.5686. All 18 H2/robustness variants retained the null.
- **Candidate screen:** no Mikasuki or Creek candidate survived Benjamini–Hochberg correction; all 42 directional Mikasuki/Creek residue candidates were classified as rejected.
- **H3:** the aggregate test retained the null (63 concepts, ΔS = +0.0163, z = +0.8948, permutation p = 0.1845; two-way maximum p = 0.3922). A separate directional count was 7/63 Muskogean-to-Timucua items with per-item p ≤ .05 (11.1%; one-sided binomial p = 0.0374), versus 0/41 in the reverse residue direction. This does **not** satisfy the aggregate decision rules and is not evidence of a supported contact layer.
- **H3 placebo screen:** 1 of 50 control languages reached or exceeded the 7/63 rate (Finnish: 10/73, 13.7%). This is a post-hoc diagnostic, not a calibrated estimate of false-positive probability.
- **H4:** Apalachee × Timucua retained the null (24 concepts, z = -0.699, permutation p = 0.7446; two-way maximum p = 0.9412).
- **H1 Hitchiti:** the detailed comparison file shows all three checkable Mikasuki-residue concepts (who, tree, fire) attested in Gatschet's Hitchiti. Correct count: **0 absent of 3 checkable**. The archived H1 summary still writes `-6` because of bitwise inversion on an object column; the Haas/Boynton addendum independently computes the correct zero. A maintained workflow patch now fixes the published JSON while preserving the archived value in an audit field.
- **Calibration panel:** the five cases remain heterogeneous diagnostics: two inheritance checks and one pidgin/lexifier comparison detected; two contact-context stress tests not detected. The 3/5 fraction is not sensitivity or specificity.

## Comparison with the committed release

The reproduced H2/H3/H4 test statistics and candidate rankings agree with the committed `cldf/tests.csv` and `cldf/candidates.csv` at their published precision. The main outstanding discrepancy was the H1 summary's erroneous `-6`, which the addendum's independently computed correction already identified. The new workflow overlay corrects that output for subsequent runs.

## Corrections added after inspecting the run

The archived source package remains intact for provenance. The workflow now applies a small, tracked correction after extraction:
1. replaces the environment-specific `/tmp/claude-…/scratchpad/ext` fallback with the repository-relative `analysis/ext` path (while preserving `TIMUCUA_EXT`);
2. corrects `h1_summary.json` from the addendum's Boolean audit result, preserving the original archived value for traceability.

The corrections are unit-tested. A fresh workflow run is required to verify the new overlay end to end.

## Remaining research work

- The five existing calibration cases are not a held-out benchmark. Build a literature-adjudicated positive/negative panel split by language pair.
- The Timucua archival-text validator is only a schema/tool; no new text corpus or transcriptions are claimed. The Haas notebook still needs archive-specific reproduction permission and source-level review.
- The archive itself has not been rewritten; the source-controlled overlay is the current maintained fix. Keep issue #6 open until archive/source packaging and portability are reconciled.
- Keep the PR unmerged until the corrected-overlay run and its artifact are inspected. No stronger historical claim follows from this computational reproduction alone.
