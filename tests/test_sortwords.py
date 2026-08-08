import tempfile
import unittest
from pathlib import Path

import sortwords


class SortWordsTest(unittest.TestCase):
    def test_sorts_by_length_then_alphabetically(self):
        words = ['pear', 'fig', 'apple', 'kiwi', 'date']
        self.assertEqual(
            sortwords.sort_words(words),
            ['fig', 'date', 'kiwi', 'pear', 'apple'],
        )

    def test_reverse_sorts_longest_first(self):
        words = ['pear', 'fig', 'apple', 'kiwi', 'date']
        self.assertEqual(
            sortwords.sort_words(words, reverse=True),
            ['apple', 'pear', 'kiwi', 'date', 'fig'],
        )


class LoadWordsTest(unittest.TestCase):
    def test_loads_non_empty_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('pear\n\n  fig  \napple\n', encoding='utf-8')
            self.assertEqual(
                sortwords.load_words(path),
                ['pear', 'fig', 'apple'],
            )


if __name__ == '__main__':
    unittest.main()
