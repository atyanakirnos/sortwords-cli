import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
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

    def test_duplicates_are_kept(self):
        words = ['bb', 'aa', 'bb']
        self.assertEqual(sortwords.sort_words(words), ['aa', 'bb', 'bb'])

    def test_sort_key_uses_length_and_word(self):
        self.assertEqual(sortwords.sort_key('cat'), (3, 'cat'))
        self.assertEqual(sortwords.sort_key('a'), (1, 'a'))

    def test_empty_input_returns_empty_list(self):
        self.assertEqual(sortwords.sort_words([]), [])


class LoadWordsTest(unittest.TestCase):
    def test_loads_non_empty_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('pear\n\n  fig  \napple\n', encoding='utf-8')
            self.assertEqual(
                sortwords.load_words(path),
                ['pear', 'fig', 'apple'],
            )

    def test_blank_file_loads_no_words(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'empty.txt'
            path.write_text('\n  \n\n', encoding='utf-8')
            self.assertEqual(sortwords.load_words(path), [])

    def test_missing_file_raises_clear_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'missing.txt'
            with self.assertRaises(FileNotFoundError) as ctx:
                sortwords.load_words(path)
            self.assertIn('could not find input file', str(ctx.exception))


class FormatWordsTest(unittest.TestCase):
    def test_formats_one_word_per_line(self):
        self.assertEqual(
            sortwords.format_words(['fig', 'date']),
            'fig\ndate\n',
        )

    def test_empty_input_formats_to_empty_string(self):
        self.assertEqual(sortwords.format_words([]), '')


class RunTest(unittest.TestCase):
    def test_run_sorts_file_contents(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('pear\nfig\napple\n', encoding='utf-8')
            self.assertEqual(
                sortwords.run(path),
                'fig\npear\napple\n',
            )


class CliTest(unittest.TestCase):
    def test_main_prints_sorted_words(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('pear\nfig\napple\n', encoding='utf-8')
            output = io.StringIO()
            with redirect_stdout(output):
                code = sortwords.main([str(path)])
            self.assertEqual(code, 0)
            self.assertEqual(output.getvalue(), 'fig\npear\napple\n')

    def test_main_reverse_flag(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('pear\nfig\napple\n', encoding='utf-8')
            output = io.StringIO()
            with redirect_stdout(output):
                code = sortwords.main([str(path), '--reverse'])
            self.assertEqual(code, 0)
            self.assertEqual(output.getvalue(), 'apple\npear\nfig\n')

    def test_main_reports_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'missing.txt'
            err = io.StringIO()
            with redirect_stderr(err):
                code = sortwords.main([str(path)])
            self.assertEqual(code, 2)
            self.assertIn('could not find input file', err.getvalue())

    def test_parser_accepts_reverse(self):
        parser = sortwords.build_parser()
        args = parser.parse_args(['words.txt', '--reverse'])
        self.assertTrue(args.reverse)
        self.assertEqual(args.path, Path('words.txt'))


if __name__ == '__main__':
    unittest.main()
