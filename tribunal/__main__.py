"""Command line.

    py -m tribunal run   [--profile fake|single|split|multi]   run the 7 agents once
    py -m tribunal serve [--port 8000]                         start the local web app
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from tribunal.run import RunFailed, execute


def _load_env() -> None:
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass


def _store(path: Path | None):
    from tribunal.store import DEFAULT_PATH, Store
    return Store(path or Path(os.environ.get("TRIBUNAL_DB", DEFAULT_PATH)))


def cmd_run(args) -> int:
    from tribunal.charge import default_fields
    from tribunal.config import load_profile

    store = _store(args.db)
    running = store.running_case()
    if running is not None:  # pitfall P-13: one run at a time
        print(f"Run refused: case {running} is still running (web app).", file=sys.stderr)
        return 1
    fields = default_fields()
    case_id = store.create_case(fields, load_profile(args.profile))
    try:
        run_dir = execute(args.profile, out_root=args.out, allow_dirty=args.allow_dirty,
                          fields=fields, observer=store.observer(case_id))
    except RunFailed as exc:
        print(f"Run failed: {exc}", file=sys.stderr)
        return 1

    meta = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    try:  # short relative path; also avoids garbled non-ASCII folder names in consoles
        shown = run_dir.relative_to(Path.cwd())
    except ValueError:
        shown = run_dir
    print(f"Run saved to {shown} (case {case_id} in the database)")
    print(f"  protocol: {shown / 'protocol.md'}")
    print(f"  budget:   {shown / 'budget.md'}")
    print(f"  tokens: {meta['total_tokens']:,}   cost: ${meta['total_cost_usd']:.6f}")
    return 0


def cmd_serve(args) -> int:
    import uvicorn

    from tribunal.web import create_app

    app = create_app(store=_store(args.db))
    print(f"Tribunal web app: http://127.0.0.1:{args.port}  (Ctrl+C to stop)")
    uvicorn.run(app, host="127.0.0.1", port=args.port, log_level="warning")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tribunal", description="The Tribunal, case TRB-JS-001.")
    parser.add_argument("--db", type=Path, default=None,
                        help="SQLite database file (default: data/tribunal.sqlite, or $TRIBUNAL_DB)")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="run the 7 agents and write the protocol and budget")
    run.add_argument("--profile", default="fake", help="model profile from config/models.toml")
    run.add_argument("--out", type=Path, default=None, help="folder for run output")
    run.add_argument("--allow-dirty", action="store_true",
                     help="allow a real run with uncommitted changes (recorded in run.json)")
    serve = sub.add_parser("serve", help="start the local web app (127.0.0.1 only)")
    serve.add_argument("--port", type=int, default=8000)
    args = parser.parse_args(argv)
    _load_env()
    return cmd_serve(args) if args.command == "serve" else cmd_run(args)


if __name__ == "__main__":
    sys.exit(main())
