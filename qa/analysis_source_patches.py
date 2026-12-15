#!/usr/bin/env python3
"""Apply maintained corrections to the archived Timucua analysis package.

The large historical analysis_all.zip is retained for provenance. These small,
reviewable patches are applied immediately after extraction by the reproduction
workflow, so the run does not depend on an environment-specific /tmp path and
the H1 JSON reports the independently recomputed Boolean count.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


LEGACY_EXT = '    "/tmp/claude-0/-home-claude/b5ae2517-b589-579e-913a-ccba6dd0f3f0/scratchpad/ext",'
PORTABLE_EXT = '    os.path.join(ROOT, "ext"),'


def patch_source(root: Path) -> None:
    common = root / "analysis" / "src" / "common.py"
    source = common.read_text(encoding="utf-8")
    if LEGACY_EXT in source:
        source = source.replace(LEGACY_EXT, PORTABLE_EXT, 1)
        common.write_text(source, encoding="utf-8")
    elif PORTABLE_EXT not in source:
        raise RuntimeError("common.py contains neither the known legacy fallback nor the maintained portable path")

    validation = root / "analysis" / "src" / "03_validation.py"
    validation_source = validation.read_text(encoding="utf-8")
    validation_source = validation_source.replace(
        "Known case: Spanish loans in nine WOLD languages",
        "Known case: Spanish loans in seven WOLD languages",
    )
    validation.write_text(validation_source, encoding="utf-8")


def correct_h1_output(root: Path) -> None:
    out = root / "analysis" / "results" / "h1_hitchiti"
    summary_path = out / "h1_summary.json"
    correction_path = out / "haas1937_boynton_summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    correction = json.loads(correction_path.read_text(encoding="utf-8"))["h1_count_correction"]
    h1 = summary["h1"]
    if int(h1["checkable"]) != int(correction["checkable"]):
        raise RuntimeError("H1 checkable count differs between the primary result and correction audit")
    original = h1.get("archived_absent_from_hitchiti", h1.get("absent_from_hitchiti"))
    h1["archived_absent_from_hitchiti"] = original
    h1["absent_from_hitchiti"] = int(correction["absent_from_hitchiti"])
    h1["correction_applied"] = True
    h1["correction_note"] = (
        "The archived H1 script used bitwise inversion on an object column. "
        "The absent count is recomputed from the Boolean attested_in_hitchiti field; "
        "the original archived value is retained in archived_absent_from_hitchiti."
    )
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("source", "outputs"))
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    if args.stage == "source":
        patch_source(args.root)
    else:
        correct_h1_output(args.root)


if __name__ == "__main__":
    main()
