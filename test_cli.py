import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-file-magic.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_regression(self):
        import tempfile
        import zipfile
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / 'empty.zip'
            with zipfile.ZipFile(path, 'w'):
                pass
            self.check([str(path)], '', str(path) + ' zip')

    def test_input_boundaries(self):
        result = subprocess.run(
            [sys.executable, SCRIPT, *[]], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')
        result = subprocess.run(
            [sys.executable, SCRIPT, *['missing.zz', 'linux-file-magic.py']], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), 'linux-file-magic.py unknown')

    def test_json_lines(self):
        args = ['--jsonl', 'README.md']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'path': 'README.md', 'format': 'unknown'}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check(['linux-file-magic.py'], '', 'linux-file-magic.py unknown')
        self.check(['missing.zz'], '', None)

if __name__ == '__main__':
    unittest.main()
