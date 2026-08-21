# sortwords-cli

A small command-line tool that reads words from a text file and prints them
sorted by length, then alphabetically. Blank lines are ignored.

```text
python sortwords.py words.txt
```

Use `--reverse` to print the longest words first:

```text
python sortwords.py words.txt --reverse
```

Run the tests with:

```text
python -m unittest discover -s tests
```
