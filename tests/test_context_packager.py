from __future__ import annotations

import json

from context_packager.cli import main
from context_packager.core import (
    build_context_pack,
    discover_files,
    estimate_tokens,
    render_json,
    render_markdown,
)


def test_token_estimate_is_positive() -> None:
    assert estimate_tokens("short text") > 0


def test_discovers_matching_files(tmp_path) -> None:
    (tmp_path / "a.py").write_text("print('x')", encoding="utf-8")
    (tmp_path / "a.txt").write_text("skip", encoding="utf-8")
    assert [p.name for p in discover_files(tmp_path, (".py",))] == ["a.py"]


def test_budget_skips_large_file(tmp_path) -> None:
    (tmp_path / "big.md").write_text("word " * 200, encoding="utf-8")
    pack = build_context_pack(tmp_path, max_tokens=10, extensions=(".md",))
    assert not pack.files
    assert pack.skipped


def test_markdown_mentions_files(tmp_path) -> None:
    (tmp_path / "small.md").write_text("hello", encoding="utf-8")
    pack = build_context_pack(tmp_path, 100, (".md",))
    assert "small.md" in render_markdown(pack)


def test_json_is_machine_readable(tmp_path) -> None:
    (tmp_path / "small.py").write_text("x = 1", encoding="utf-8")
    data = json.loads(render_json(build_context_pack(tmp_path, 100, (".py",))))
    assert data["used_tokens"] > 0


def test_cli_help(capsys) -> None:
    try:
        main(["--help"])
    except SystemExit as exc:
        assert exc.code == 0
    assert "context" in capsys.readouterr().out.lower()
