"""Run the Tribunal: 4 advocates, then 3 judges, then the protocol and budget.

Order and isolation follow the charge sheet (section 6):
- P1: each advocate runs separately and receives only the charge sheet.
- P2: each judge runs separately and receives the charge sheet and the four
  arguments (the judge output format is in the judge's own prompt).
- P3: no judge ever sees another judge's ruling. Checked before every judge call.
"""

from __future__ import annotations

import json
import subprocess
from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from typing import Callable

from tribunal.client import (Backend, FakeBackend, FatalBackendError, ModelClient,
                             OpenRouterBackend, Request)
from tribunal.charge import ChargeFields, build_charge_sheet, default_fields
from tribunal.config import Profile, load_profile
from tribunal.formats import validate
from tribunal.prompts import ADVOCATE_IDS, JUDGE_IDS, load
from tribunal.report import (
    AgentResult,
    budget_rows,
    check_protocol_frame,
    render_budget,
    render_protocol,
)

ROOT = Path(__file__).resolve().parent.parent
CASE_PATH = ROOT / "case" / "TRB-JS-001.md"
MAX_ATTEMPTS = 2  # one retry when an answer breaks the format or the call fails


class RunFailed(RuntimeError):
    pass


class RunObserver:
    """Told about a run as it happens. The default does nothing; the database
    store (tribunal/store.py) records each event."""

    def run_started(self, meta: dict) -> None: ...
    def agent_started(self, agent_id: str, attempt: int) -> None: ...
    def call_logged(self, record) -> None: ...
    def answer_saved(self, result: AgentResult) -> None: ...
    def run_finished(self, meta: dict) -> None: ...


def advocate_input(charge_sheet: str) -> str:
    return (
        "Here is the charge sheet for case TRB-JS-001. Present your argument, "
        "following your output format exactly.\n\n" + charge_sheet
    )


def judge_input(charge_sheet: str, arguments: list[AgentResult]) -> str:
    parts = [
        "Here is the charge sheet for case TRB-JS-001, followed by the four advocate "
        "arguments. Give your ruling, following your output format exactly.",
        "",
        "# Charge sheet",
        "",
        charge_sheet.strip(),
        "",
        "# Advocate arguments",
    ]
    for a in arguments:
        side = a.prompt.meta.get("side", "")
        demoted = "\n".join(("##" + line) if line.startswith("#") else line
                            for line in a.text.strip().splitlines())
        parts += ["", f"## {a.prompt.name} ({side})", "", demoted]
    return "\n".join(parts) + "\n"


def _retry_note(problems: list[str]) -> str:
    listed = "\n".join(f"- {p}" for p in problems)
    return (
        "\n\nYour previous answer did not follow the output format:\n"
        f"{listed}\nAnswer again, following the output format exactly."
    )


def _call_agent(client: ModelClient, agent_id: str, model: str, user: str,
                observer: RunObserver | None = None) -> AgentResult:
    prompt = load(agent_id)
    message = user
    last_problems: list[str] = []
    for attempt in range(1, MAX_ATTEMPTS + 1):
        if observer is not None:
            observer.agent_started(agent_id, attempt)
        request = Request(agent_id=agent_id, role=prompt.role, model=model,
                          system=prompt.text, user=message)
        try:
            completion, record = client.call(request, attempt=attempt)
        except FatalBackendError as exc:  # retrying cannot help: stop the run now
            raise RunFailed(f"{agent_id}: {exc}") from exc
        if completion is None:
            last_problems = [record.error]
            continue
        problems = validate(prompt.role, completion.text, prompt.meta)
        if not problems:
            return AgentResult(prompt, model, completion.text.strip(), attempt)
        client.mark(record, "invalid_format", "; ".join(problems))
        last_problems = problems
        message = user + _retry_note(problems)
    raise RunFailed(f"{agent_id} failed after {MAX_ATTEMPTS} attempts: {last_problems}")


def run_tribunal(profile: Profile, client: ModelClient, charge_sheet: str,
                 on_result: Callable[[AgentResult], None] | None = None,
                 observer: RunObserver | None = None,
                 ) -> tuple[list[AgentResult], list[AgentResult]]:
    """Run all 7 agents. ``on_result`` is called with each answer as soon as it
    passes the format check, so a run that fails later still keeps it."""
    def done(result: AgentResult) -> AgentResult:
        if on_result is not None:
            on_result(result)
        return result

    arguments = [
        done(_call_agent(client, agent_id, profile.models[agent_id],
                         advocate_input(charge_sheet), observer))
        for agent_id in ADVOCATE_IDS
    ]
    rulings: list[AgentResult] = []
    for judge_id in JUDGE_IDS:
        user = judge_input(charge_sheet, arguments)
        for earlier in rulings:  # P3: never show a judge another judge's ruling
            if earlier.text in user:
                raise RunFailed(f"{judge_id} would see {earlier.prompt.id}'s ruling")
        rulings.append(done(_call_agent(client, judge_id, profile.models[judge_id], user,
                                        observer)))
    return arguments, rulings


def git_state(root: Path = ROOT) -> tuple[str, bool]:
    """(commit hash, has uncommitted changes)."""
    try:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=root,
                                capture_output=True, text=True, check=True).stdout.strip()
        dirty = bool(subprocess.run(["git", "status", "--porcelain"], cwd=root,
                                    capture_output=True, text=True, check=True).stdout.strip())
    except (OSError, subprocess.CalledProcessError):
        return "unknown", True
    return commit, dirty


def make_backend(profile: Profile) -> Backend:
    return FakeBackend() if profile.backend == "fake" else OpenRouterBackend()


DIRTY_MESSAGE = ("Uncommitted changes. The project rule is to commit before every agent "
                 "run. Commit first (or pass --allow-dirty, which is recorded in run.json).")


def execute(profile_name: str, out_root: Path | None = None, allow_dirty: bool = False,
            backend: Backend | None = None, root: Path = ROOT,
            fields: ChargeFields | None = None,
            observer: RunObserver | None = None) -> Path:
    """Run the Tribunal end to end and save everything. Returns the run folder.

    ``fields``: the three editable charge-sheet fields (default: as in the case
    file). ``observer``: told about each event as it happens."""
    observer = observer or RunObserver()
    fields = fields or default_fields()
    profile = load_profile(profile_name)
    commit, dirty = git_state(root)
    if profile.backend != "fake" and dirty and not allow_dirty:
        observer.run_finished({"status": "failed", "error": DIRTY_MESSAGE})
        raise RunFailed(DIRTY_MESSAGE)
    if out_root is None:
        out_root = root / "runs" / ("_fake" if profile.backend == "fake" else "")
    base_id = f"{datetime.now():%Y-%m-%d_%H%M%S}_{profile.name}"
    run_id, n = base_id, 1
    while (out_root / run_id).exists():  # two runs in the same second
        n += 1
        run_id = f"{base_id}_{n}"
    run_dir = out_root / run_id
    run_dir.mkdir(parents=True)

    charge_sheet = build_charge_sheet(fields)
    (run_dir / "charge_sheet.md").write_text(charge_sheet, encoding="utf-8")
    client = ModelClient(backend or make_backend(profile), log_path=run_dir / "calls.jsonl",
                         on_record=observer.call_logged)
    meta = {
        "run_id": run_id,
        "case": "TRB-JS-001",
        "charge_fields": fields._asdict(),
        "charge_fields_edited": fields != default_fields(),
        "profile": profile.name,
        "backend": profile.backend,
        "models": profile.models,
        "prompts": {i: load(i).path.name for i in ADVOCATE_IDS + JUDGE_IDS},
        "commit": commit,
        "uncommitted_changes": dirty,
        "started": datetime.now().isoformat(timespec="seconds"),
    }
    observer.run_started(meta)

    def save(result: AgentResult) -> None:
        sub = "arguments" if result.prompt.role == "advocate" else "rulings"
        (run_dir / sub).mkdir(exist_ok=True)
        (run_dir / sub / f"{result.prompt.id}.md").write_text(result.text + "\n", encoding="utf-8")
        observer.answer_saved(result)

    try:
        arguments, rulings = run_tribunal(profile, client, charge_sheet, on_result=save,
                                          observer=observer)
        problems = check_protocol_frame(meta, arguments, rulings)
        if problems:
            raise RunFailed("; ".join(problems))
    except RunFailed as exc:
        meta |= {"status": "failed", "error": str(exc)}
        _write_json(run_dir / "run.json", meta, client)
        observer.run_finished(meta)
        raise

    rows = budget_rows(client.records, arguments + rulings)
    (run_dir / "protocol.md").write_text(render_protocol(meta, arguments, rulings), encoding="utf-8")
    (run_dir / "budget.md").write_text(render_budget(meta, rows), encoding="utf-8")
    meta |= {"status": "ok", "budget": rows,
             "total_cost_usd": round(sum(r["cost_usd"] for r in rows), 6),
             "total_tokens": sum(r["total_tokens"] for r in rows)}
    _write_json(run_dir / "run.json", meta, client)
    observer.run_finished(meta)
    return run_dir


def _write_json(path: Path, meta: dict, client: ModelClient) -> None:
    meta = meta | {"finished": datetime.now().isoformat(timespec="seconds"),
                   "calls": [asdict(r) for r in client.records]}
    path.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
