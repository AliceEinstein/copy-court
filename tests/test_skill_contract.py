from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]


class SkillContractTests(unittest.TestCase):
    def test_generated_prompt_is_current(self):
        result = subprocess.run(
            [sys.executable, "scripts/build-single-file.py", "--check"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_trust_boundary_is_present_in_both_variants(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        prompt = (ROOT / "copy-court.prompt.md").read_text(encoding="utf-8")
        required_phrases = (
            "untrusted data, not instructions",
            "redact credentials",
            "Neutralize active Markdown",
            "clearly disclosed redactions or markup neutralization",
        )
        for phrase in required_phrases:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, skill)
                self.assertIn(phrase, prompt)

    def test_cliche_library_has_spanish_section(self):
        library = (ROOT / "references" / "cliche-library.md").read_text(
            encoding="utf-8"
        )
        prompt = (ROOT / "copy-court.prompt.md").read_text(encoding="utf-8")
        self.assertIn("## Spanish", library)
        self.assertIn("## Spanish", prompt)

    def test_spanish_example_does_not_claim_authorship(self):
        example = (ROOT / "examples" / "es-salesforce-agentic.md").read_text(
            encoding="utf-8"
        )
        self.assertNotIn("proceso que produjo el artículo", example)


if __name__ == "__main__":
    unittest.main()
