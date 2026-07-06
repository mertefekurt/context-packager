# Context Packager

Token-aware context bundles for review and debugging.

![Context Packager cover](assets/readme-cover.svg)

## Processing path

![Workflow diagram](assets/readme-diagram.svg)

## Reading notes

A few choices worth keeping in mind:

- Designed as a focused model evaluation repo.
- Keeps setup short.
- Prioritizes readable output over infrastructure.

## Try the sample

```bash
git clone https://github.com/mertefekurt/context-packager.git
cd context-packager
python -m pip install -e ".[dev]"
context-packager build examples --max-tokens 1200
```

## Code trail

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
```
