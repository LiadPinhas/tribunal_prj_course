"""Command line: py -m tribunal run --profile <name>"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from tribunal.run import RunFailed, execute


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tribunal", description="Run the Tribunal, case TRB-JS-001.")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="run the 7 agents and write the protocol and budget")
    run.add_argument("--profile", default="fake", help="model profile from config/models.toml")
    run.add_argument("--out", type=Path, default=None, help="folder for run output")
    run.add_argument("--allow-dirty", action="store_true",
                     help="allow a real run with uncommitted changes (recorded in run.json)")
    args = parser.parse_args(argv)

    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass

    try:
        run_dir = execute(args.profile, out_root=args.out, allow_dirty=args.allow_dirty)
    except RunFailed as exc:
        print(f"Run failed: {exc}", file=sys.stderr)
        return 1

    meta = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    try:  # short relative path; also avoids garbled non-ASCII folder names in consoles
        shown = run_dir.relative_to(Path.cwd())
    except ValueError:
        shown = run_dir
    print(f"Run saved to {shown}")
    print(f"  protocol: {shown / 'protocol.md'}")
    print(f"  budget:   {shown / 'budget.md'}")
    print(f"  tokens: {meta['total_tokens']:,}   cost: ${meta['total_cost_usd']:.6f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
