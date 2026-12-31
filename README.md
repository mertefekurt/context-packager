# context-packager

Collects project files into one Markdown document that fits a token budget, ready to paste into an LLM.

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/context-packager.git
cd context-packager
python -m pip install .
```

## Example

```bash
context-packager build examples
```

````text
# Context Pack

root: `examples`
tokens: `11/1600`

## Files

### notes.md
estimated tokens: `11`

```text
# Incident note

API returns 502 after deploy.
```
````

## Details

- `--max-tokens` sets the budget. Files that do not fit are listed as skipped.
- `--ext` chooses which file extensions to include.
- `--json` prints structured output.
- Token counts are estimated from words and characters.
- Point it at a directory, not a single file, and check the result for secrets before sharing it.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
```

## License

[MIT](LICENSE)
