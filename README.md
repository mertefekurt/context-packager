# Context Packager

![stack](https://img.shields.io/badge/stack-Python-7c3aed?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-0891b2?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-b45309?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-be185d?style=flat-square)

![Context Packager cover](assets/readme-cover.svg)

Build token-aware context bundles for LLM code review and debugging.

## Use case

- quick local checks around context engineering
- small CI jobs where a readable report is enough
- review workflows that need deterministic output
- examples based on `examples/notes.md`

## Local setup

```bash
git clone https://github.com/mertefekurt/context-packager.git
cd context-packager
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## CLI

```bash
context-packager examples/notes.md
```

## Quality check

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest
python -m context_packager --help
```
