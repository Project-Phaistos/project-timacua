#!/usr/bin/env python3
"""Index Broadwell's Sept. 2024 dictionary and cross-check Timucua CLDF forms."""
from __future__ import annotations
import csv
import re
import unicodedata
from collections import Counter
from pathlib import Path

source = Path("broadwell-dictionary.txt")
out_dir = Path("sources")
out_dir.mkdir(parents=True, exist_ok=True)
text = source.read_text(encoding="utf-8", errors="replace")
lines = text.split("\n")
start_re = re.compile(
    r"^\S+(?:\s+\[[^\]]+\])?\s+"
    r"(?:nprop\b|pron\b|adj\b|adv\b|quant\b|post\b|prep\b|"
    r"conj\b|interj\b|num\b|vt\b|vi\b|v\b|n\b|{{|[0-9]\)|\*)"
)
starts = []
page = 1
for i, raw in enumerate(lines):
    page += raw.count("\f")
    clean = raw.replace("\f", "")
    if start_re.match(clean):
        starts.append((i, clean, page))

fields = ["headword", "phonetic_form", "part_of_speech", "status", "pdf_page"]
rows = []
for n, (idx, first, page_no) in enumerate(starts):
    end = starts[n + 1][0] if n + 1 < len(starts) else len(lines)
    block = "\n".join(x.replace("\f", "") for x in lines[idx:end]).strip()
    headword = re.match(r"^(\S+)", first).group(1)
    phon = re.match(r"^\S+\s+\[([^\]]+)\]", first)
    rest = first[len(headword):].strip()
    pos = re.match(
        r"(nprop|pron|adj|adv|quant|post|prep|conj|interj|num|vt|vi|v|n)\b",
        rest,
    )
    status = re.search(r"\[Status\s+([^\]]+)\]", block, re.I | re.S)
    status_value = re.sub(r"\s+", " ", status.group(1)).strip() if status else ""
    rows.append({
        "headword": headword,
        "phonetic_form": phon.group(1).strip() if phon else "",
        "part_of_speech": pos.group(1) if pos else "",
        "status": status_value,
        "pdf_page": page_no,
    })

csv_path = out_dir / "broadwell_dictionary_index.csv"
with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

def norm(value: str) -> str:
    return "".join(ch for ch in unicodedata.normalize("NFC", value).casefold() if not ch.isspace())

# Exact IPA-string matches are a screening aid only, not cognacy or borrowing judgments.
cldf_path = Path("cldf/forms.csv")
cldf_forms = []
with cldf_path.open(encoding="utf-8-sig", newline="") as f:
    for form in csv.DictReader(f):
        if form.get("Language_ID") == "TIMUCUA":
            cldf_forms.append(form)
cldf_by_form = {}
for form in cldf_forms:
    cldf_by_form.setdefault(norm(form.get("Form", "")), []).append(form)

matches = []
for entry in rows:
    key = norm(entry["phonetic_form"])
    if not key:
        continue
    for form in cldf_by_form.get(key, []):
        matches.append({
            "dictionary_headword": entry["headword"],
            "dictionary_phonetic_form": entry["phonetic_form"],
            "dictionary_status": entry["status"],
            "dictionary_pdf_page": entry["pdf_page"],
            "cldf_form_id": form.get("ID", ""),
            "cldf_parameter_id": form.get("Parameter_ID", ""),
            "cldf_form": form.get("Form", ""),
            "cldf_source": form.get("Source", ""),
            "match_type": "exact phonetic string (whitespace-normalized)",
        })
match_path = out_dir / "broadwell_cldf_exact_form_matches.csv"
match_fields = list(matches[0]) if matches else [
    "dictionary_headword", "dictionary_phonetic_form", "dictionary_status",
    "dictionary_pdf_page", "cldf_form_id", "cldf_parameter_id",
    "cldf_form", "cldf_source", "match_type"
]
with match_path.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=match_fields)
    writer.writeheader()
    writer.writerows(matches)

status_counts = Counter(r["status"] or "Unspecified" for r in rows)
unique = len({r["headword"].casefold() for r in rows})
report = [
    "# Broadwell Timucua dictionary source index",
    "",
    "Source: George Aaron Broadwell, *A Timucua–English–Spanish Dictionary*,",
    "draft version September 2024. The dictionary is Broadwell's work and carries no",
    "reuse licence, so the PDF is not redistributed in this repository.",
    "",
    "The metadata index records headword spellings, any bracketed phonetic form,",
    "an easily detectable initial part-of-speech label, the dictionary's own status",
    "label, and PDF page number. It does not redistribute definitions or examples.",
    "",
    f"- Parsed entry records: {len(rows):,}",
    f"- Distinct headword spellings (case-insensitive): {unique:,}",
    f"- PDF pages containing entries: {min(r['pdf_page'] for r in rows)}–{max(r['pdf_page'] for r in rows)}",
    f"- Timucua forms in the existing CLDF wordlist: {len(cldf_forms):,}",
    f"- Exact phonetic-string matches for manual review: {len(matches):,}",
    f"- Records with no dictionary status label: {status_counts['Unspecified']:,}",
    "",
    "## Status labels in the source",
    "",
]
for label, count in sorted(status_counts.items()):
    report.append(f"- {label}: {count:,}")
report += [
    "",
    "## Exact-form cross-check",
    "",
    "The companion CSV lists exact matches between the dictionary's bracketed",
    "phonetic forms and existing CLDF Timucua forms after whitespace normalization.",
    "These are retrieval candidates only. Identical phonetic strings do not establish",
    "shared meaning, cognacy, borrowing, direction of transfer, or chronology.",
    "Non-matches do not establish that a dictionary item is new: the two sources may",
    "use different transcription conventions or represent different concepts.",
    "",
    "## Interpretation and limitations",
    "",
    "The parser uses entry-like line patterns and is intended as a reviewable index.",
    "It is not a fully validated lexical database: multi-sense entries remain together,",
    "some headword boundaries or grammatical labels may require manual correction,",
    "and blank status does not mean low confidence. Duplicate headwords are retained.",
    "The dictionary's label 'Borrowed' is reproduced as source metadata; it does not",
    "by itself identify a Muskogean source or demonstrate Timucua–Muskogean contact.",
    "All candidate comparisons must be checked against the dictionary entry and its",
    "cited historical text before being used as evidence.",
    "",
    "The PDF and online dictionary should be cited as the authoritative source.",
    "The online Webonary version may have changed since this September 2024 draft.",
    "",
    "## Semantic review queue",
    "",
    "The companion `broadwell_semantic_review.csv` creates one stable, page-linked",
    "review record for each parsed dictionary entry. It carries the headword,",
    "phonetic form, source status, PDF page and source line, so a reviewer can",
    "find the entry in the dictionary. It copies no definition or example text.",
    "",
    "The normalized gloss, sense number, semantic domain, Concepticon ID, and CLDF",
    "parameter ID are completed for three manually reviewed examples: `efa` “dog”,",
    "`ilaqe` “night / become night / afternoon”, and `neha` “sauce / grease /",
    "medicinal liquid”. The remaining entries are marked `needs_human_review`.",
    "The queue is a structured annotation workspace, not a completed semantic",
    "dataset and not input to the confirmatory borrowing test. Rebuilds preserve",
    "completed human annotations rather than silently replacing them.",
    "",
    "## Manual comparison audit",
    "",
    "See broadwell_candidate_audit.csv for source-traceable review of three comparisons.",
    "Timucua efa 'dog' is marked Confident (PDF p. 86); Gatschet (1884:58)",
    "explicitly states that Maskoki ífa went over to Timucua. The CLDF also has",
    "Creek, Alabama, and Koasati ifa for 'dog'. This is historical evidence for",
    "transfer, not a new result from the statistical test, and the current CLDF",
    "contains no Mikasuki dog form.",
    "",
    "Timucua ilaqe [ilake] is 'become night; afternoon; night' and Confident",
    "(PDF p. 138). Creek and Mikasuki niɬaki are comparison forms for 'night',",
    "but the forms are not an obvious regular sound match; borrowing is unproven.",
    "",
    "Timucua neha is 'sauce; grease; medicinal liquid' (PDF p. 198), with no",
    "status label. Creek and Chickasaw niha are comparison forms. A separate",
    "Timucua niha 'older sibling' entry is marked Probable (PDF p. 201) and",
    "must not be conflated with neha 'grease'.",
    "",
    "The dictionary's 277 entries marked 'Borrowed' are not automatically",
    "Muskogean loans: the label does not name a donor language.",
    "",
    "## Files",
    "",
    "- broadwell_dictionary_index.csv: parsed headword metadata and source page.",
    "- broadwell_cldf_exact_form_matches.csv: exact-form screening against the",
    "  Timucua forms already in the CLDF.",
    "- broadwell_candidate_audit.csv: manual assessment of the comparisons above.",
    "- broadwell_semantic_review.csv: page-linked review queue, with normalized",
    "  meanings and concept links awaiting human annotation.",
    "",
    "## Rebuilding",
    "",
    "Download the September 2024 PDF from the dictionary's download page at",
    "https://www.webonary.org/timucua/ and check that its SHA-256 is",
    "04af325890c62865587b42e966b11fc4c895792219b5603d7a89d83637548423.",
    "A later draft will give different counts. Then, from the repository root:",
    "",
    "    pdftotext -layout <downloaded.pdf> broadwell-dictionary.txt",
    "    python tools/build_broadwell_dictionary_index.py",
    "    python tools/build_broadwell_semantic_review.py",
]
(out_dir / "BROADWELL_DICTIONARY_INDEX.md").write_text("\n".join(report) + "\n", encoding="utf-8")
print(f"Wrote {len(rows)} entry records, {unique} distinct headwords, {len(matches)} exact-form screening matches.")
