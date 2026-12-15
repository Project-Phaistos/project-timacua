import json
import tempfile
import unittest
from pathlib import Path

from qa.analysis_source_patches import correct_h1_output, patch_source


class AnalysisSourcePatchTests(unittest.TestCase):
    def test_portable_external_data_fallback(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "analysis" / "src"
            src.mkdir(parents=True)
            common = src / "common.py"
            validation = src / "03_validation.py"
            validation.write_text('Known case: Spanish loans in nine WOLD languages', encoding="utf-8")
            common.write_text(
                'ROOT = "/repo/analysis"\nEXT = os.environ.get(\n'
                '    "TIMUCUA_EXT",\n'
                '    "/tmp/claude-0/-home-claude/b5ae2517-b589-579e-913a-ccba6dd0f3f0/scratchpad/ext",\n'
                ')\n',
                encoding="utf-8",
            )
            patch_source(root)
            text = common.read_text(encoding="utf-8")
            self.assertIn('os.path.join(ROOT, "ext")', text)
            self.assertNotIn("/tmp/claude-", text)
            self.assertIn("seven WOLD languages", validation.read_text(encoding="utf-8"))
            patch_source(root)  # idempotent

    def test_h1_count_is_corrected_and_original_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            out = root / "analysis" / "results" / "h1_hitchiti"
            out.mkdir(parents=True)
            (out / "h1_summary.json").write_text(json.dumps({
                "h1": {"checkable": 3, "absent_from_hitchiti": -6, "verdict": "not supported"}
            }), encoding="utf-8")
            (out / "haas1937_boynton_summary.json").write_text(json.dumps({
                "h1_count_correction": {"checkable": 3, "absent_from_hitchiti": 0}
            }), encoding="utf-8")
            correct_h1_output(root)
            data = json.loads((out / "h1_summary.json").read_text(encoding="utf-8"))
            self.assertEqual(data["h1"]["absent_from_hitchiti"], 0)
            self.assertEqual(data["h1"]["archived_absent_from_hitchiti"], -6)
            self.assertTrue(data["h1"]["correction_applied"])


if __name__ == "__main__":
    unittest.main()
