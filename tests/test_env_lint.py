import tempfile, unittest
from pathlib import Path
from env_lint import lint_env

class TestEnvLint(unittest.TestCase):
    def test_lint_detects_missing_and_empty(self):
        with tempfile.TemporaryDirectory() as d:
            env = Path(d) / ".env"
            ex = Path(d) / ".env.example"
            env.write_text("A=1\nB=\nEXTRA=x\n")
            ex.write_text("A=\nB=\nC=\n")
            res = lint_env(env, ex)
            self.assertEqual(res["missing"], ["C"])
            self.assertEqual(res["empty"], ["B"])
            self.assertEqual(res["extra"], ["EXTRA"])
