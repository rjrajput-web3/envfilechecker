# envfilechecker

A small stdlib-only Python CLI that checks a `.env` file for common
mistakes — without ever printing the values, so it is safe to run in
CI logs.

It reports:

- duplicate keys (with the line where the key first appeared)
- empty values
- invalid key names
- unquoted values containing spaces
- unclosed quotes
- lines that are not `KEY=value` at all

## Usage

```bash
python3 envfilechecker.py .env
python3 envfilechecker.py .env .env.example
```

Exit codes: `0` clean, `1` problems found, `2` file could not be read
or no file was given.

## Example

```bash
$ python3 envfilechecker.py sample.env
OK: sample.env (4 keys, no problems)
```

A file with a duplicate key and an unquoted space:

```bash
$ python3 envfilechecker.py broken.env
line 2: duplicate key APP_PORT (first on line 1)
line 3: GREETING value contains spaces but is not quoted
2 problem(s) in broken.env
```

## Notes

- `export KEY=value` lines are understood.
- Comment lines and blank lines are skipped.
- Values are never echoed in the output, only key names and line numbers.
