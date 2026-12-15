# Calibration benchmark design: small and localized contact layers

## Current evidence

The five cases in the existing diagnostic table are heterogeneous: two same-family inheritance checks (Mikasuki–Creek and Koasati–Alabama), one pidgin/lexifier comparison (Mobilian Jargon–Choctaw), and two contact-context stress tests (Yuchi–Creek and Natchez–Creek). The method detects the two inheritance cases and the Mobilian Jargon case, but not the Yuchi or Natchez comparisons at 33 and 38 shared concepts.

This panel is not a gold-standard contact-positive benchmark. The two inheritance cases cannot be counted as contact sensitivity; the two contact-context cases are not yet source-adjudicated sets of lexical loans. The aggregate 3/5 fraction is not a sensitivity estimate. The current table also lacks defensible negative controls, so specificity cannot be estimated. See [calibration_controls.md](calibration_controls.md) for the source-based classification.

## Next benchmark release

Build a larger, literature-adjudicated panel and separate it by language pair before tuning. Do not tune on the existing five cases and then report them as independent validation.

### 1. Gold-standard control panel

For each pair, record recipient and proposed donor; expected status (documented lexical contact, inheritance, contact context only, no known contact, or unresolved); independent source citation and evidence note; comparable-concept count and semantic domain; direction of transfer; confidence and adjudicator; and development/held-out split.

Use qa/calibration_controls_template.csv as the blank data-entry template. Do not label a pair negative merely because a study did not discuss contact; negative controls need affirmative evidence supporting the classification.

### 2. Small-layer stress test

For every documented lexical-contact pair with enough data, repeatedly subsample shared concepts at fixed sizes (5, 10, 15, 20, 30, 40, and 60 where available). Preserve semantic-domain restrictions in separate strata. Keep the sampling seed and repetition count. Do not mix the same language pair across development and held-out sets.

### 3. Report

For each sample-size and domain stratum, report detection rates with binomial confidence intervals, false-positive rates on adjudicated negative controls, precision/recall only where panel prevalence is meaningful, permutation and maximum-rule p-values, contributing language pairs/concept counts, failures and exclusions.

### 4. Decision rule

A future null result should be interpreted only within sample-size and semantic-domain ranges where held-out lexical-contact positives show adequate detection and negative controls show acceptable false-positive rates. Until then, the defensible claim is narrower: the current test did not detect a large Timucua-derived layer in the available lists.

## Scope

This document specifies the next experiment; it does not report a new calibration run or manufacture control examples. The template remains empty pending source-backed adjudication.
