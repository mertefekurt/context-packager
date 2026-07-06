# Context Packager

Build token-aware context bundles for code review, debugging, and handoff prompts.

![Context Packager cover](assets/readme-cover.svg)

## The habit

Instead of pasting a whole repo into a prompt, package the files that fit the budget and keep the bundle readable.

```bash
git clone https://github.com/mertefekurt/context-packager.git
cd context-packager
python -m pip install -e ".[dev]"
context-packager build examples --max-tokens 1200
context-packager build examples --max-tokens 1200 --json
```
