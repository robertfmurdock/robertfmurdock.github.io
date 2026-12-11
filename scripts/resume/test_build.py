#!/usr/bin/env python3
"""Integration checks for successful and rejected resume builds."""
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SOURCE = (ROOT / '_career_sections/Resume.md').read_text()


class BuildTest(unittest.TestCase):
    def test_build_and_reject_bad_layouts(self):
        with tempfile.TemporaryDirectory() as directory:
            temp = Path(directory)
            source = temp / 'source.md'
            env = dict(os.environ, RESUME_SOURCE=str(source), RESUME_OUTPUT_DIR=str(temp))

            def build(text):
                source.write_text(text)
                return subprocess.run(['sh', str(ROOT / 'scripts/resume/build.sh')],
                                      env=env, capture_output=True, text=True)

            good = build(SOURCE)
            self.assertEqual(good.returncode, 0, good.stdout + good.stderr)
            files = [temp / 'Resume.pdf', temp / 'Resume.docx']
            hashes = [hashlib.sha256(path.read_bytes()).hexdigest() for path in files]

            changes = {
                'left column overflow': SOURCE.replace('### My primary work passions are',
                    ('Additional experience in many systems and teams. ' * 350) + '\n\n### My primary work passions are'),
                'right column overflow': SOURCE.replace('### Career History',
                    ('Additional experience in many systems and teams. ' * 350) + '\n\n### Career History'),
                'third page': SOURCE.replace('### More',
                    ('Additional career history in many systems and teams. ' * 1000) + '\n\n### More'),
                'missing layout marker': SOURCE.replace('### Proficiencies', '### Skills'),
                'unbreakable overflowing word': SOURCE.replace('### My primary work passions are',
                    ('X' * 1000) + '\n\n### My primary work passions are'),
            }
            for name, text in changes.items():
                with self.subTest(name=name):
                    result = build(text)
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertEqual(hashes, [hashlib.sha256(path.read_bytes()).hexdigest() for path in files])


if __name__ == '__main__':
    unittest.main()
