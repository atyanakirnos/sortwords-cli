'''Sort words by length and then alphabetically.'''

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Iterable, Optional, Sequence

SortKey = tuple[int, str]


def normalize_word(line: str) -> Optional[str]:
    '''Return a stripped word or None for a blank line.'''
    word = line.strip()
    if not word:
        return None
    return word


def load_words(path: Path) -> list[str]:
    '''Load non-empty lines from path.'''
    try:
        text = path.read_text(encoding='utf-8')
    except FileNotFoundError as exc:
        raise FileNotFoundError(f'could not find input file: {path}') from exc
    except OSError as exc:
        raise OSError(f'could not read input file: {path}: {exc}') from exc

    words: list[str] = []
    for line in text.splitlines():
        word = normalize_word(line)
        if word is not None:
            words.append(word)
    return words


def sort_key(word: str) -> SortKey:
    '''Return the length-then-alphabetical key for one word.'''
    return (len(word), word)


def sort_words(words: Iterable[str], reverse: bool = False) -> list[str]:
    '''Sort words by length, then alphabetically.

    Python's sort is stable, so equal words keep their original order.
    '''
    return sorted(words, key=sort_key, reverse=reverse)


def format_words(words: Iterable[str]) -> str:
    '''Format words as one line per word.'''
    items = list(words)
    if not items:
        return ''
    return '\n'.join(items) + '\n'


def build_parser() -> argparse.ArgumentParser:
    '''Create the argument parser for the sortwords command.'''
    parser = argparse.ArgumentParser(
        prog='sortwords',
        description='Sort words by length, then alphabetically.',
    )
    parser.add_argument(
        'path',
        type=Path,
        help='text file containing one word per line',
    )
    parser.add_argument(
        '--reverse',
        action='store_true',
        help='sort longest first and reverse alphabetical ties',
    )
    return parser


def run(path: Path, reverse: bool = False) -> str:
    '''Load, sort, and format words from path.'''
    words = load_words(path)
    ordered = sort_words(words, reverse=reverse)
    return format_words(ordered)


def main(argv: Optional[Sequence[str]] = None) -> int:
    '''Run the command and return a process exit code.'''
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        output = run(args.path, reverse=args.reverse)
    except (FileNotFoundError, OSError) as exc:
        print(f'sortwords: {exc}', file=sys.stderr)
        return 2
    sys.stdout.write(output)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
