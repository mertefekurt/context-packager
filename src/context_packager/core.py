from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path

SKIP_DIRS = {".git", ".venv", "__pycache__", ".pytest_cache", ".ruff_cache", "node_modules"}


@dataclass(frozen=True)
class PackedFile:
    path: str
    tokens: int
    text: str


@dataclass(frozen=True)
class ContextPack:
    root: str
    token_budget: int
    used_tokens: int
    files: list[PackedFile]
    skipped: list[str]


def estimate_tokens(text: str) -> int:
    words = len(text.split())
    chars = len(text)
    return max(1, math.ceil(max(words * 1.35, chars / 4.2)))


def discover_files(root: Path, extensions: tuple[str, ...]) -> list[Path]:
    files: list[Path] = []
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix in extensions:
            files.append(path)
    return sorted(files, key=lambda item: (len(item.parts), str(item)))


def build_context_pack(root: Path, max_tokens: int, extensions: tuple[str, ...]) -> ContextPack:
    if not root.exists():
        raise FileNotFoundError(f"path does not exist: {root}")
    used = 0
    packed: list[PackedFile] = []
    skipped: list[str] = []
    for path in discover_files(root, extensions):
        text = path.read_text(encoding="utf-8", errors="replace").strip()
        tokens = estimate_tokens(text)
        relative = str(path.relative_to(root))
        if used + tokens > max_tokens:
            skipped.append(f"{relative}: over budget")
            continue
        packed.append(PackedFile(relative, tokens, text))
        used += tokens
    return ContextPack(str(root), max_tokens, used, packed, skipped)


def render_markdown(pack: ContextPack) -> str:
    lines = [
        "# Context Pack",
        "",
        f"root: `{pack.root}`",
        f"tokens: `{pack.used_tokens}/{pack.token_budget}`",
        "",
        "## Files",
    ]
    for item in pack.files:
        lines.extend(
            [
                "",
                f"### {item.path}",
                f"estimated tokens: `{item.tokens}`",
                "",
                "```text",
                item.text,
                "```",
            ]
        )
    if pack.skipped:
        lines.extend(["", "## Skipped", *[f"- {reason}" for reason in pack.skipped]])
    return "\n".join(lines) + "\n"


def render_json(pack: ContextPack) -> str:
    return json.dumps(asdict(pack), indent=2, sort_keys=True)
