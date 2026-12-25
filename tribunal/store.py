"""The SQLite store: every case, its answers and every model call (spec S15).

Tables:
- cases:  one row per run request: the three fields, profile, status, run id.
- agents: seven rows per case: model, prompt, state, attempts, answer text.
- calls:  one row per model call, as logged by ModelClient.

There is deliberately no way to delete or edit a case (spec S14): the record
stays as it happened. The database file is local and git-ignored; each run's
committed ``runs/`` folder is the shared record (spec S16).
"""

from __future__ import annotations

import sqlite3
import threading
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

from tribunal.charge import ChargeFields
from tribunal.client import CallRecord
from tribunal.config import Profile
from tribunal.formats import clean_verdict, sections
from tribunal.prompts import ADVOCATE_IDS, JUDGE_IDS, load
from tribunal.report import AgentResult
from tribunal.run import RunObserver

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "data" / "tribunal.sqlite"

SCHEMA = """
CREATE TABLE IF NOT EXISTS cases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created TEXT NOT NULL,
    profile TEXT NOT NULL,
    defendant TEXT NOT NULL,
    act TEXT NOT NULL,
    question TEXT NOT NULL,
    status TEXT NOT NULL,          -- queued, running, ok, failed
    error TEXT NOT NULL DEFAULT '',
    run_id TEXT NOT NULL DEFAULT '',
    commit_hash TEXT NOT NULL DEFAULT '',
    finished TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS agents (
    case_id INTEGER NOT NULL REFERENCES cases(id),
    position INTEGER NOT NULL,
    agent_id TEXT NOT NULL,
    role TEXT NOT NULL,
    name TEXT NOT NULL,
    label TEXT NOT NULL,
    model TEXT NOT NULL,
    prompt_file TEXT NOT NULL,
    state TEXT NOT NULL,           -- waiting, running, done, retried, failed
    attempts INTEGER NOT NULL DEFAULT 0,
    text TEXT NOT NULL DEFAULT '',
    PRIMARY KEY (case_id, agent_id)
);
CREATE TABLE IF NOT EXISTS calls (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id INTEGER NOT NULL REFERENCES cases(id),
    agent_id TEXT NOT NULL,
    role TEXT NOT NULL,
    model TEXT NOT NULL,
    attempt INTEGER NOT NULL,
    outcome TEXT NOT NULL,
    prompt_tokens INTEGER NOT NULL,
    completion_tokens INTEGER NOT NULL,
    cost_usd REAL NOT NULL,
    latency_s REAL NOT NULL,
    error TEXT NOT NULL,
    timestamp TEXT NOT NULL
);
"""

ACTIVE = ("queued", "running")


def _now() -> str:
    return datetime.now().isoformat(timespec="seconds")


def _label(prompt) -> str:
    if prompt.role == "judge":
        return f"{prompt.name} — {prompt.meta.get('principle', '')}"
    return f"{prompt.name} ({prompt.meta.get('side', '')})"


class Store:
    def __init__(self, path: Path = DEFAULT_PATH):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        with self._db() as db:
            db.executescript(SCHEMA)

    def recover_interrupted(self) -> None:
        """Mark cases left queued or running as failed. Call only when the web
        server starts: another process (a command-line run) may be using the
        database, and its live run must not be marked failed."""
        with self._db() as db:
            db.execute(
                "UPDATE cases SET status='failed', finished=?, "
                "error='The server stopped during the run.' WHERE status IN (?, ?)",
                (_now(), *ACTIVE),
            )
            db.execute("UPDATE agents SET state='failed' WHERE state='running'")

    @contextmanager
    def _db(self):
        with self._lock:
            db = sqlite3.connect(self.path)
            db.row_factory = sqlite3.Row
            try:
                yield db
                db.commit()
            finally:
                db.close()

    # ---- writing -----------------------------------------------------------

    def create_case(self, fields: ChargeFields, profile: Profile) -> int:
        with self._db() as db:
            cur = db.execute(
                "INSERT INTO cases (created, profile, defendant, act, question, status) "
                "VALUES (?, ?, ?, ?, ?, 'queued')",
                (_now(), profile.name, *fields),
            )
            case_id = cur.lastrowid
            for position, agent_id in enumerate(ADVOCATE_IDS + JUDGE_IDS):
                prompt = load(agent_id)
                db.execute(
                    "INSERT INTO agents (case_id, position, agent_id, role, name, label, "
                    "model, prompt_file, state) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'waiting')",
                    (case_id, position, agent_id, prompt.role, prompt.name, _label(prompt),
                     profile.models[agent_id], prompt.path.name),
                )
        return case_id

    def observer(self, case_id: int) -> StoreObserver:
        return StoreObserver(self, case_id)

    def fail_case(self, case_id: int, error: str) -> None:
        """Mark a case failed when its run could not start at all."""
        with self._db() as db:
            db.execute("UPDATE cases SET status='failed', error=?, finished=? "
                       "WHERE id=? AND status IN (?, ?)", (error, _now(), case_id, *ACTIVE))

    # ---- reading -----------------------------------------------------------

    def running_case(self) -> int | None:
        with self._db() as db:
            row = db.execute("SELECT id FROM cases WHERE status IN (?, ?) ORDER BY id LIMIT 1",
                             ACTIVE).fetchone()
        return row["id"] if row else None

    def list_cases(self) -> list[dict]:
        with self._db() as db:
            cases = [dict(r) for r in db.execute("SELECT * FROM cases ORDER BY id DESC")]
            judges = db.execute(
                "SELECT case_id, agent_id, text FROM agents WHERE role='judge'").fetchall()
        verdicts: dict[int, dict[str, str]] = {}
        for j in judges:
            verdicts.setdefault(j["case_id"], {})[j["agent_id"]] = _verdict(j["text"])
        for c in cases:
            c["verdicts"] = {j: verdicts.get(c["id"], {}).get(j, "") for j in JUDGE_IDS}
        return cases

    def get_case(self, case_id: int) -> dict | None:
        with self._db() as db:
            row = db.execute("SELECT * FROM cases WHERE id=?", (case_id,)).fetchone()
            if row is None:
                return None
            agents = [dict(r) for r in db.execute(
                "SELECT * FROM agents WHERE case_id=? ORDER BY position", (case_id,))]
            calls = [dict(r) for r in db.execute(
                "SELECT * FROM calls WHERE case_id=? ORDER BY id", (case_id,))]
        case = dict(row)
        case["agents"] = agents
        case["calls"] = calls
        case["arguments"] = [a for a in agents if a["role"] == "advocate"]
        case["rulings"] = [
            a | {"verdict": _verdict(a["text"]), "sections": sections(a["text"])}
            for a in agents if a["role"] == "judge"
        ]
        case["budget"] = _budget(agents, calls)
        return case


def _verdict(text: str) -> str:
    return clean_verdict(dict(sections(text)).get("Verdict", "")) if text else ""


def _budget(agents: list[dict], calls: list[dict]) -> dict:
    rows = []
    for a in agents:
        mine = [c for c in calls if c["agent_id"] == a["agent_id"]]
        rows.append({
            "agent_id": a["agent_id"], "agent": a["name"], "role": a["role"],
            "model": a["model"], "calls": len(mine),
            "prompt_tokens": sum(c["prompt_tokens"] for c in mine),
            "completion_tokens": sum(c["completion_tokens"] for c in mine),
            "total_tokens": sum(c["prompt_tokens"] + c["completion_tokens"] for c in mine),
            "cost_usd": round(sum(c["cost_usd"] for c in mine), 6),
            "latency_s": round(sum(c["latency_s"] for c in mine), 3),
        })
    return {
        "rows": rows,
        "total_tokens": sum(r["total_tokens"] for r in rows),
        "total_cost_usd": round(sum(r["cost_usd"] for r in rows), 6),
        "total_latency_s": round(sum(r["latency_s"] for r in rows), 3),
    }


class StoreObserver(RunObserver):
    """Writes a run's events into the store as they happen."""

    def __init__(self, store: Store, case_id: int):
        self.store = store
        self.case_id = case_id
        self.current: str | None = None
        self._call_rows: dict[int, int] = {}  # id(CallRecord) -> calls.id

    def run_started(self, meta: dict) -> None:
        with self.store._db() as db:
            db.execute("UPDATE cases SET status='running', run_id=?, commit_hash=? WHERE id=?",
                       (meta.get("run_id", ""), meta.get("commit", ""), self.case_id))

    def agent_started(self, agent_id: str, attempt: int) -> None:
        self.current = agent_id
        with self.store._db() as db:
            db.execute("UPDATE agents SET state='running', attempts=? "
                       "WHERE case_id=? AND agent_id=?", (attempt, self.case_id, agent_id))

    def call_logged(self, record: CallRecord) -> None:
        values = (record.outcome, record.prompt_tokens, record.completion_tokens,
                  record.cost_usd, record.latency_s, record.error)
        with self.store._db() as db:
            row = self._call_rows.get(id(record))
            if row is None:
                cur = db.execute(
                    "INSERT INTO calls (case_id, agent_id, role, model, attempt, outcome, "
                    "prompt_tokens, completion_tokens, cost_usd, latency_s, error, timestamp) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (self.case_id, record.agent_id, record.role, record.model,
                     record.attempt, *values, record.timestamp))
                self._call_rows[id(record)] = cur.lastrowid
            else:
                db.execute("UPDATE calls SET outcome=?, prompt_tokens=?, completion_tokens=?, "
                           "cost_usd=?, latency_s=?, error=? WHERE id=?", (*values, row))

    def answer_saved(self, result: AgentResult) -> None:
        state = "done" if result.attempts == 1 else "retried"
        with self.store._db() as db:
            db.execute("UPDATE agents SET state=?, attempts=?, text=? "
                       "WHERE case_id=? AND agent_id=?",
                       (state, result.attempts, result.text, self.case_id, result.prompt.id))
        self.current = None

    def run_finished(self, meta: dict) -> None:
        with self.store._db() as db:
            db.execute("UPDATE cases SET status=?, error=?, finished=? WHERE id=?",
                       (meta.get("status", "failed"), meta.get("error", ""), _now(),
                        self.case_id))
            if meta.get("status") != "ok" and self.current:
                db.execute("UPDATE agents SET state='failed' WHERE case_id=? AND agent_id=?",
                           (self.case_id, self.current))
