![context-packager banner](assets/banner.svg)

# context-packager

`context-packager` builds small, reviewable context bundles for LLM-assisted debugging, code review, and
handoff notes. Point it at a folder and it chooses readable files until the token budget is full.

**Why it exists.** AI tools get worse when the prompt contains everything. This CLI creates a deliberately
bounded context pack with a manifest, skipped-file notes, and a clear token estimate.

```bash
pip install -e ".[dev]"
context-packager build src --max-tokens 900 --ext .py --ext .md
```

The output is Markdown by default, so it can be pasted into an issue, PR comment, or LLM session.

### Workflow

```mermaid
flowchart LR
    A[project folder] --> B[file filter]
    B --> C[token estimate]
    C --> D[ranked bundle]
    D --> E[markdown or json]
```

### CLI

| option | purpose |
| --- | --- |
| `build PATH` | scan a directory and emit a context bundle |
| `--max-tokens` | stop adding files once the budget is reached |
| `--ext` | include one or more extensions |
| `--json` | return machine-readable manifest data |

### Tests

```bash
ruff check .
pytest
python -m context_packager --help
```

MIT licensed.
