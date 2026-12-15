# Timucua project: research and validation roadmap

## Status and limits

The public release contains 67 languages, 100 concepts, 6,799 forms, 2,424 cognate judgments, 607 comparisons, 32 test rows and 24 place-name records. The release rebuild and integrity workflows verify that the published CLDF, SQLite database, tables and website can be reconstructed consistently. The full downstream analysis pipeline also completed successfully on 15 December 2026 (PR commit `22bedfdb37f3c9f6eb51865d2883a9e9b079f22e`; [workflow run 9](https://github.com/Project-Phaistos/project-timacua/actions/runs/49426140821)). Its H2/H3/H4 statistics and candidate rankings agree with the committed `cldf/tests.csv` and `cldf/candidates.csv` at published precision. The run artifact and detailed findings are recorded in [`analysis_reproduction_2026-12.md`](analysis_reproduction_2026-12.md).

Those checks are not a rerun of the linguistic analyses. The downstream analysis reproduction is a separate workflow and must complete successfully before its outputs can be treated as newly reproduced results. The current contact-detection audit contains five heterogeneous diagnostic cases: two inheritance checks, one pidgin/lexifier comparison and two contact-context stress tests. Three are detected and two are not, but the aggregate 3/5 is not a sensitivity estimate. The archived analysis also contains a WOLD-based Spanish-loan diagnostic across seven recipient languages. That is a useful external positive benchmark, but it is a single donor family of comparisons and its non-Spanish/unknown labels are not a fully adjudicated negative panel.

No new Timucua transcription, archival permission, or independent expert adjudication is claimed by this roadmap.

## Workstream 1 — Reproduce the published analysis

1. Run the GitHub Actions downstream reproduction workflow from the current main branch.
2. Verify all analysis stages complete, including the pre-analysis calibration, post-analysis similarity grid, Workstream B, WALS typology, Apalachee check, Hitchiti check and Haas/Boynton source checks.
3. Retain the run log, exact analysis archive SHA-256, resolved Python package versions, and provenance commit IDs for ASJP, WOLD, IDS, WALS and Concepticon.
4. Compare generated test tables, candidate lists, similarity grids and source-check outputs with the published release. Explain every difference.
5. Do not update public inferential claims until the differences have been reviewed.

Acceptance: a green full analysis run, archived outputs, an environment/provenance record, and a human-readable difference report.

## Workstream 2 — Resolve known technical issues

- Replace the environment-specific external-data fallback in `analysis/src/common.py` with a repository-relative default while preserving the `TIMUCUA_EXT` override. The workflow currently sets this variable explicitly, but local portability still needs correction.
- Keep the corrected H1 absent count (0 of 3 checkable Hitchiti concepts) as the displayed result; preserve the original erroneous value only as an audit note, not as a result.
- Ensure the source archive, working scripts and documentation agree about the H1 calculation.
- Add a direct unit test for nullable/object Boolean handling and missing-value exclusion.
- Add an automated check that the reproduction workflow does not create an extra run-specific hash manifest.
- Record dependencies as a reproducible environment artifact from the successful workflow; do not describe an unpinned install list as a lockfile.

Acceptance: source audit reports no unresolved runtime-path issue, H1 unit test passes, and CI confirms the documented commands match the archive.

## Workstream 3 — Validate contact detection

### Existing benchmark

The existing five cases are heterogeneous diagnostics, not a representative validation sample. The method detects both same-family inheritance cases and the Mobilian Jargon–Choctaw pidgin/lexifier case, but not the Yuchi–Creek and Natchez–Creek contact-context stress tests at 33 and 38 concepts. These results do not estimate sensitivity. See [`calibration_controls.md`](calibration_controls.md) for source classification.\n\nThe archived pipeline also runs an independent WOLD Spanish-loan diagnostic (`analysis/validation/wold_candidate_metrics.csv`). It covers seven recipient languages with 450 concepts each. Across 3,150 candidate concepts, 1,037 of 1,453 WOLD-labelled Spanish-loan concepts were detected, alongside 34 flagged non-Spanish-loan candidates (micro precision 96.8%, recall 71.4%). On the much smaller ASJP-100 overlap (165 concepts across the seven lists, 27 labelled loans), no candidate survived Benjamini–Hochberg correction. This is important evidence that the candidate screen works on large, source-labelled known-loan sets but has low candidate-level power at the small concept counts available in the Timucua pilot. The WOLD check is still limited to Spanish as donor and is not a held-out multi-donor benchmark; its non-Spanish/unknown categories are not all proven non-loans.

### New benchmark protocol

- Build a literature-adjudicated panel with documented positives, defensible negatives and unresolved cases.
- Record recipient, donor, direction, source citation, evidence note, shared-concept count, semantic domain, adjudicator, confidence and split assignment for every pair.
- A negative control must have affirmative evidence supporting the negative classification; absence of a contact claim in a paper is not enough.
- Split by language pair into development and held-out test sets before tuning.
- For positive pairs with enough data, run repeated subsamples at 5, 10, 15, 20, 30, 40 and 60 concepts, with a recorded seed and repetition count.
- Stratify by semantic domain rather than pooling unrelated vocabularies.
- Report detection and false-positive rates with binomial confidence intervals, precision/recall only where panel prevalence is meaningful, permutation and maximum-rule p-values, exclusions and sample sizes.
- Do not tune on the existing five pairs and then report those same pairs as independent validation.

Acceptance: a source-cited control table, an independently held-out benchmark, and a report with uncertainty intervals and explicit limits.

## Workstream 4 — Audit lexical candidates

- Keep Timucua `efa` 'dog' as historically documented transfer: Gatschet explicitly reports Maskoki `ífa` as having passed into Timucua; Broadwell independently records Timucua `efa` with a confident dictionary status.
- Keep Timucua `ilaqe` 'night / become night / afternoon' versus Muskogean `niɬaki` as exploratory only. The initial nasal and lateral/fricative differences need a regular sound-correspondence account before a loan claim.
- Remove Timucua `neha` 'grease' versus Muskogean `niha` from the supported candidate list unless an independent Muskogean source verifies the proposed sense and the phonological comparison. Do not conflate it with Timucua `niha` 'older sibling'.
- For each future candidate, record the exact source form, sense, page, source confidence, proposed donor, sound correspondence, direction and chronology. Distinguish dictionary evidence, historical statements, and statistical results.

Acceptance: every displayed candidate has an auditable source trail and an explicit evidence grade.

## Workstream 5 — Build a primary-text corpus

The existing annotation tool is a schema and validator, not a corpus. The next phase should begin with a small set of legally usable, well-imaged archival texts.

- Identify the archive, collection, item, folio/page and image identifier for every source.
- Obtain written permission or confirm applicable terms before redistributing images or substantial transcriptions.
- Keep diplomatic transcription separate from normalization, segmentation, gloss and translation.
- Mark uncertain and unreadable tokens rather than guessing.
- Preserve reviewer, date, revision history and source citation.
- Have at least two qualified readers review high-value transcriptions and adjudicate disagreements.
- Publish only the material whose rights and consultation conditions permit publication.

The Haas notebook requires separate confirmation of American Philosophical Society reproduction terms. Tribal consultation approval does not by itself establish archive or copyright permission.

Acceptance: a small, rights-cleared, independently reviewed corpus with token-level citations and uncertainty metadata.

## Workstream 6 — Expand beyond lexical comparison

Only after a text corpus exists, investigate morphology, syntax and discourse. Prioritize recurring grammatical morphemes, inflectional paradigms, constituent order and constructions that can be compared across multiple texts. Keep each claim linked to actual attestations; do not infer structural relationships from a small wordlist.

Acceptance: reproducible analyses built from cited primary-text annotations, with competing explanations and independent review.

## Workstream 7 — Independent review and publication

- Ask a Timucua specialist and a Muskogean specialist to review the source transcriptions, candidate judgments and interpretation.
- Record disagreements and unresolved readings rather than forcing a single answer.
- Separate confirmed historical transfers, plausible hypotheses, statistical associations and unsupported lookalikes in the public site.
- Update the abstract, website and paper only after the reproduction and review stages are complete.

Acceptance: review comments, documented resolutions, and a release note identifying exactly what changed.

## Immediate order of operations

1. Complete the full downstream reproduction run.
2. Correct archive portability and H1 calculation at source.
3. Expand the contact benchmark using cited, adjudicated pairs.
4. Finish the Broadwell candidate audit and remove unsupported matches.
5. Secure archival permissions and begin a small text corpus.
6. Commission independent linguistic review before making stronger historical claims.
