import tempfile
import unittest
from pathlib import Path

import sortwords


class BlankLineTest(unittest.TestCase):
    def test_blank_lines_are_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('\npear\n\n  \nfig\n', encoding='utf-8')
            self.assertEqual(sortwords.load_words(path), ['pear', 'fig'])

    def test_empty_file_produces_no_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'empty.txt'
            path.write_text('\n\n', encoding='utf-8')
            self.assertEqual(sortwords.run(path), '')


if __name__ == '__main__':
    unittest.main()
