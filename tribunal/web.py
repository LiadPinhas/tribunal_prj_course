"""The backend: a local FastAPI app (spec part 3).

It checks the charge-sheet form, starts one run at a time in the background, and
serves the cases from the SQLite store. It reaches the models only through the
existing run logic (``tribunal.run.execute``) and so through ``ModelClient``.
The API key stays in the server's environment and never appears in a response.

Pages (HTML, rendered by ``tribunal.pages``):
- GET  /                 the form; POST / starts a run and opens its case page
- GET  /cases            past cases, newest first
- GET  /cases/{id}       one case: agents, rulings side by side, budget

Routes (JSON):
- GET  /api/defaults     the form's fields, limits, profiles, and any running case
- POST /api/cases        start a run: 202 with the case id; 422 bad form; 409 busy
- GET  /api/cases        past cases, newest first (no delete, no edit: spec S14)
- GET  /api/cases/{id}   one case: agents with states, rulings, budget
"""

from __future__ import annotations

import threading
import tomllib
from pathlib import Path
from typing import Callable
from urllib.parse import parse_qs

from fastapi import Body, FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse

from tribunal import pages
from tribunal.charge import FIELDS, LIMITS, ChargeFields, default_fields, validate_fields
from tribunal.client import Backend
from tribunal.config import CONFIG_PATH, Profile, load_profile
from tribunal.run import DIRTY_MESSAGE, ROOT, RunFailed, execute
from tribunal.run import git_state as real_git_state
from tribunal.store import Store

PROFILE_ORDER = ("fake", "single", "split", "multi")


def profile_names(path: Path = CONFIG_PATH) -> list[str]:
    with path.open("rb") as f:
        names = list(tomllib.load(f).get("profiles", {}))
    return sorted(names, key=lambda n: (PROFILE_ORDER.index(n) if n in PROFILE_ORDER else 99, n))


class Runner:
    """Runs one case at a time on a background thread (pitfall P-13)."""

    def __init__(self, store: Store, backend_factory: Callable[[Profile], Backend] | None,
                 out_root: Path | None, root: Path):
        self.store = store
        self.backend_factory = backend_factory
        self.out_root = out_root
        self.root = root
        self.lock = threading.Lock()
        self.thread: threading.Thread | None = None

    def start(self, case_id: int, profile: Profile, fields: ChargeFields) -> None:
        self.thread = threading.Thread(target=self._run, args=(case_id, profile, fields),
                                       name=f"tribunal-case-{case_id}", daemon=True)
        self.thread.start()

    def _run(self, case_id: int, profile: Profile, fields: ChargeFields) -> None:
        try:
            backend = self.backend_factory(profile) if self.backend_factory else None
            execute(profile.name, out_root=self.out_root, root=self.root, fields=fields,
                    backend=backend, observer=self.store.observer(case_id))
        except RunFailed:
            pass  # the observer has recorded the failure
        except Exception as exc:  # noqa: BLE001 - e.g. no API key: record it on the case
            self.store.fail_case(case_id, f"{type(exc).__name__}: {exc}")

    def wait(self, timeout: float = 60) -> None:
        """Block until the current run ends (used by tests and shutdown)."""
        if self.thread is not None:
            self.thread.join(timeout)


def create_app(store: Store | None = None,
               backend_factory: Callable[[Profile], Backend] | None = None,
               out_root: Path | None = None, root: Path = ROOT,
               git_state: Callable[[Path], tuple[str, bool]] = real_git_state) -> FastAPI:
    store = store or Store()
    store.recover_interrupted()  # runs left unfinished by a stopped server
    app = FastAPI(title="Tribunal", docs_url=None, redoc_url=None)
    runner = Runner(store, backend_factory, out_root, root)
    app.state.store = store
    app.state.runner = runner

    @app.get("/api/defaults")
    def defaults():
        return {"fields": default_fields()._asdict(), "limits": LIMITS,
                "profiles": profile_names(), "running_case": store.running_case()}

    def start_case(payload: dict) -> tuple[int, dict]:
        """Check the form and start a run. Returns (HTTP status, body):
        202 started, 422 wrong fields, 409 busy or uncommitted changes."""
        errors = validate_fields(payload)
        names = profile_names()
        profile_name = str(payload.get("profile") or "")
        if profile_name not in names:
            errors["profile"] = f"Choose one of: {', '.join(names)}."
        if errors:
            return 422, {"errors": errors}
        profile = load_profile(profile_name)
        fields = ChargeFields.from_form({f: payload[f] for f in FIELDS})
        with runner.lock:  # check and start atomically: one run at a time
            running = store.running_case()
            if running is not None:
                return 409, {"error": f"Case {running} is still running. Wait for it to finish.",
                             "case_id": running}
            if profile.backend != "fake" and git_state(root)[1]:
                return 409, {"error": DIRTY_MESSAGE}
            case_id = store.create_case(fields, profile)
            runner.start(case_id, profile, fields)
        return 202, {"id": case_id, "url": f"/api/cases/{case_id}"}

    @app.post("/api/cases", status_code=202)
    def create_case(payload: dict = Body(...)):
        status, body = start_case(payload)
        return body if status == 202 else JSONResponse(body, status_code=status)

    @app.get("/api/cases")
    def list_cases():
        keep = ("id", "created", "profile", "status", "defendant", "question", "run_id",
                "verdicts", "finished")
        return {"cases": [{k: c[k] for k in keep} for c in store.list_cases()]}

    @app.get("/api/cases/{case_id}")
    def get_case(case_id: int):
        case = store.get_case(case_id)
        if case is None:
            raise HTTPException(status_code=404, detail="No such case.")
        return case

    # ---- the pages (spec S7-S14) ----------------------------------------------

    def form(values: dict, status: int = 200, errors: dict | None = None,
             message: str = "") -> HTMLResponse:
        running = store.running_case()
        if message and running is not None and str(running) in message:
            message = ""  # the running-case notice already says it
        return HTMLResponse(pages.form_page(values, LIMITS, profile_names(),
                                            selected=str(values.get("profile") or "fake"),
                                            errors=errors, message=message,
                                            running_case=running), status_code=status)

    @app.get("/", response_class=HTMLResponse)
    def home():
        return form(default_fields()._asdict() | {"profile": "fake"})

    @app.post("/", response_class=HTMLResponse)
    async def submit(request: Request):
        raw = parse_qs((await request.body()).decode("utf-8"), keep_blank_values=True)
        payload = {k: v[0] for k, v in raw.items()}
        status, body = start_case(payload)
        if status == 202:
            return RedirectResponse(f"/cases/{body['id']}", status_code=303)
        return form(payload, status=status, errors=body.get("errors"),
                    message=body.get("error", ""))

    @app.get("/cases", response_class=HTMLResponse)
    def cases_page():
        return HTMLResponse(pages.list_page(store.list_cases()))

    @app.get("/cases/{case_id}", response_class=HTMLResponse)
    def case_page(case_id: int):
        case = store.get_case(case_id)
        if case is None:
            return HTMLResponse(pages.not_found_page(), status_code=404)
        return HTMLResponse(pages.case_page(case))

    return app
