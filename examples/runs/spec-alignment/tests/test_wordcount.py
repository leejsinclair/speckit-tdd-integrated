import subprocess
import sys
import tempfile
import unittest


def run(*args):
    return subprocess.run([sys.executable, "-B", "wordcount.py", *args], capture_output=True, text=True)


class WordCountTest(unittest.TestCase):
    def test_counts_words(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt") as handle:
            handle.write("the quick brown fox")
            handle.flush()
            self.assertEqual(run(handle.name).returncode, 0)

    def test_missing_file(self):
        self.assertEqual(run("no-such-file.txt").returncode, 1)

    def test_help(self):
        self.assertEqual(run("--help").returncode, 0)
