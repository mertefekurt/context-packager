from __future__ import annotations

import argparse
from pathlib import Path

from context_packager.core import build_context_pack, render_json, render_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Build token-aware context bundles.")
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build", help="build a context bundle")
    build.add_argument("path", type=Path)
    build.add_argument("--max-tokens", type=int, default=1600)
    build.add_argument("--ext", action="append", default=[".py", ".md", ".toml"])
    build.add_argument("--json", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "build":
        pack = build_context_pack(args.path, args.max_tokens, tuple(dict.fromkeys(args.ext)))
        print(render_json(pack) if args.json else render_markdown(pack))
    return 0
