# Project Phaistos: Timucua–Muskogean comparative database

A CLDF database comparing Timucua with the Muskogean languages of the Southeast (Mikasuki, Hitchiti, Creek, Alabama, Koasati, Apalachee, Choctaw, Chickasaw and Proto-Muskogean), plus 50 control languages. It is the data layer of the proposal *Recovering Timucua: A Computer-Assisted Framework for Text Analysis and Contact Detection in Mikasuki and Muscogee* (Crowley, Phaistos Labs, 2026), and holds every form, cognate judgment, similarity score and test result from the pre-registered pilot.

## What's in it

| Path | Contents |
|---|---|
| `cldf/` | CLDF Wordlist: 67 languages, 100 concepts, 6,799 forms, 2,424 cognate judgments, plus four extra tables (below). Validates with `cldf validate`. |
| `db/project-phaistos.sqlite` | The same data as SQLite, with ready-made views (`db/views.sql`). |
| `tables/southeast_wordlist.csv` | One row per concept, one column per Southeastern language plus Timucua. |
| `tables/timucua_comparisons_wide.csv` | The same grid with each form's similarity to Timucua and its candidate p-value. |
| `analysis_all.zip` | Archived full pilot source package, including analysis code and supporting materials. The expanded `analysis/` working tree is not currently tracked in this repository. |
| `docs/` | The project website: one self-contained `index.html` explaining the data, with charts and a word-by-word explorer. |
| `build/` | `build.sh` rebuilds `cldf/`, `db/`, `tables/` and the website from the analysis source package. The website's sources are in `build/site/`. |
| `tools/timucua_text/` | A provenance-first, uncertainty-aware schema and CSV validator for future archival text annotation; no new Timucua transcriptions are claimed. |
| `sources/` | Index of Broadwell's September 2024 Timucua dictionary: parsed headwords, exact-form matches against the CLDF, a three-candidate audit and a semantic review queue. Described in `sources/BROADWELL_DICTIONARY_INDEX.md`; built by the scripts in `tools/`. |
| `qa/` | Release, calibration, source-audit and SQLite-comparison checks (see `qa/README.md`). |

### Languages

| Group | Lists | Source |
|---|---|---|
| Possible donor | Timucua | ASJP (Granberry 1993) |
| Muskogean | Mikasuki, Creek, Alabama, Koasati, Choctaw, Chickasaw | ASJP |
| Muskogean, added by hand | Hitchiti (Gatschet 1884), Hitchiti (Haas 1937), Apalachee (Kimball 1988) | transcribed from the sources, page numbers in `Source` |
| Reconstruction | Proto-Muskogean (33 concepts) | ASJP list of Booker (2005) |
| Calibration and special | Mobilian Jargon, Yuchi, Natchez, Warao, Spanish, English | ASJP |
| Control panel | 50 languages, one per family, outside North America | ASJP |

### Tables

- **forms.csv.** `Value` keeps the source spelling (ASJP code, Gatschet, Haas or Kimball). `Form` and `Segments` give the normalized IPA. `Normalization` logs each rule applied. The flags record the Stage 2 and 3 results: `Muskogean_Residue` (no cognate in another Muskogean language), `Strict_Residue`, `European_Flag`, `Loose_Mapping`, and Kimball's expert judgment for Apalachee (`Expert_Muskogean_Cognate`).
- **cognates.csv.** Automated cognate sets (LexStat and SCA) from the original Stage 2 run (`main-…`) and from the rerun with Hitchiti (`h1-…`).
- **comparisons.csv.** For every concept shared with Timucua, each Southeastern list's best form pair, SCA, NED and TPG similarity, its rank among all 87 Timucua concepts, and the candidate p-value. `Analysis_Status` says whether the pair was a pre-registered test or is descriptive only.
- **tests.csv.** All 32 aggregate tests: the H2 confirmatory and secondary tests, H3, H4, the Hitchiti check, the exploratory Warao run and the calibrations.
- **candidates.csv.** Candidate-loan tables from every analysis, in both directions.
- **place_names.csv.** 22 Timucua-period place names and 2 modern names often mistaken for Timucua, with how each passed into modern use and an evidence grade.

## Website

`docs/index.html` explains the whole database in Phaistos Labs styling: the findings with charts, every word by concept, Timucua beside each language, every test, the candidate loans, the place names and the method. It is a single file with the data built in, so it opens straight from disk.

The project website is published from `docs/` on the `main` branch using GitHub Pages. The repository and site are public; the earlier publication hold has been lifted.

## Release integrity checks

Run `python qa/check_release.py` to verify CLDF release integrity and `python qa/calibration_report.py` to reproduce the five-case diagnostic audit. The cases mix inheritance, a pidgin/lexifier comparison and contact-context stress tests; the aggregate 3/5 is not a sensitivity estimate. See [`qa/calibration_controls.md`](qa/calibration_controls.md). The [GitHub Actions release check](.github/workflows/release-qa.yml) also expands the archived source, rebuilds the CLDF, SQLite database, wide tables and website, validates the rebuilt data, runs unit tests for the archival-text annotation validator and checks that the calibration report is reproducible. The text annotation prototype preserves source spelling separately from normalization, segmentation and interpretation; it contains no invented transcriptions. See [`qa/README.md`](qa/README.md) and [`tools/timucua_text/`](tools/timucua_text/README.md).

## Quick start

```python
import sqlite3
db = sqlite3.connect("db/project-phaistos.sqlite")

# one concept across the Southeast
db.execute("select language, original, form, source from southeast_forms where concept = 'dog'").fetchall()

# Mikasuki words with no Muskogean cognate, closest Timucua match first
db.execute("""select concept, form, timucua_form, sca, p_candidate from timucua_vs_southeast
              where language = 'Mikasuki' and form_is_muskogean_residue = 1 order by p_candidate""").fetchall()

# every test and its verdict
db.execute("select test, z, p_perm, p_max, verdict from test_results").fetchall()
```

Or with pycldf: `Wordlist.from_metadata("cldf/Wordlist-metadata.json")`.

## Results so far

- **H2 (pre-registered): no large Timucua layer detected.** Mikasuki residue × Timucua gives z = 0.64 and p = 0.2594; the two-way maximum is p = 0.5686. Timucua ranks 29th of 51 candidate donors. This does not rule out smaller or localised contact.
- **The null is bounded.** The existing diagnostic set detects the two inheritance comparisons and the Mobilian Jargon–Choctaw pidgin/lexifier comparison, but not the Yuchi–Creek and Natchez–Creek contact-context stress tests at 33 to 38 concepts. These cases do not establish a general sensitivity estimate; the null result should not be used to exclude smaller or localized contact.
- **H1:** the 3 Mikasuki residue words covered by 1880s Hitchiti (who, tree, fire) are all attested there, so they predate the move to Florida.
- **H4:** Apalachee x Timucua is null too (z = −0.70).
- **Lexical leads:** Gatschet explicitly reports Maskoki *ífa* 'dog' as transferred into Timucua; retain this as historically documented transfer. Timucua *ilaqe* 'night' and Muskogean *niɬaki* remain an exploratory comparison because regular sound correspondences have not been established. Do not treat Timucua *neha* 'grease' and Muskogean *niha* as a supported match: the current source audit does not establish the required meaning on the Muskogean side.
- **Methods:** a plain permutation test flags 8 to 30% of unrelated pairs. The two-way rank rule used here brings that to about 2%.

**Reading `comparisons.csv`.** A candidate p-value ranks one pair against the other 86 Timucua concepts, so its floor is 0.0115. Short forms reach that floor by chance (*ma* 'that' matches in five languages). Only the analyses marked as tests in `Analysis_Status` and `tests.csv` were pre-registered; the rest is descriptive.

## Rebuild

```
pip install numpy pandas scipy rapidfuzz lingpy pycldf
unzip -q analysis_all.zip
bash build/build.sh
```

The full analysis source is preserved in [`analysis_all.zip`](analysis_all.zip). The rebuild scripts expect that archive to have been extracted so an `analysis/` directory exists at the repository root; inspect the archive contents first (`unzip -l analysis_all.zip`) and extract the `analysis/` tree before running `bash build/build.sh`. The published CLDF/SQLite release and the QA scripts can be used without expanding or rerunning that analysis package.


## Reproduce the analysis

The archived package contains the Stage 1 CLDF inputs and analysis protocol. The downstream analysis can be rerun against the documented source data:

```bash
unzip -q analysis_all.zip
python -m pip install numpy pandas scipy rapidfuzz 'lingpy==2.6.14' lingrex pycldf morfessor python-igraph
cd analysis/src
python 02_stage2_3_residue.py
python 03_validation.py
python 05_similarity_grid.py pre
python 06_placebo_and_calibration.py
python 06b_stratified_check.py
python 05_similarity_grid.py post
python 07_run_workstream_b.py
python 09_wals_typology.py
python 10_apalachee_h4.py
python 11_hitchiti_h1.py
python 12_haas1937_boynton_checks.py
```

The [reproduction workflow](.github/workflows/reproduce-analysis.yml) runs this sequence on GitHub Actions and uploads the generated outputs. It starts from the archived Stage 1 inputs; it does not refetch or rebuild those inputs from current upstream repositories. The separate [release rebuild workflow](.github/workflows/rebuild-release.yml) reconstructs the public CLDF, SQLite database and website from the archived analysis results plus the checked-in build scripts. These are distinct operations.

See [`qa/research_roadmap.md`](qa/research_roadmap.md) for the next research and validation phase.

## Sources and licences

- Code (`build/`, `analysis/src/`, `analysis/workstream_a/`) is under the MIT licence in `LICENSE`. The data keep their source licences, below.
- ASJP, WOLD, IDS, WALS and Concepticon data are CC-BY 4.0. Cite them as listed in `cldf/sources.bib` and `analysis/docs/bibliography_and_outreach.md`.
- Gatschet (1884) is in the public domain.
- Kimball (1988) Apalachee forms are short citations of a published vocabulary, credited per form.
- Broadwell's Timucua dictionary is his work and carries no reuse licence. `sources/` holds headword metadata and page references only; the PDF, definitions and examples are not redistributed here. Use the [online dictionary](https://www.webonary.org/timucua/).
- The Haas (1937) Hitchiti forms are transcribed from a digitized notebook in the Mary R. Haas Papers at the American Philosophical Society. Consult the APS terms before reproducing notebook images or substantial archival material elsewhere.

## Citation

Crowley, Dennis. 2026. *Project Phaistos: Timucua–Muskogean comparative database* (pilot release). Phaistos Labs.
