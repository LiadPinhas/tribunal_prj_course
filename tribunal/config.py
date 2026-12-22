"""Model profiles: which model each of the 7 agents uses in a run.

Profiles live in ``config/models.toml``. A profile names a backend and gives
models at three levels; the most specific one wins:

    [profiles.<name>]
    backend = "fake" | "openrouter"
    default = "<model>"          # every agent, unless overridden
    advocates = "<model>"        # all 4 advocates
    judges = "<model>"           # all 3 judges

    [profiles.<name>.agents]     # one agent
    jon_snow = "<model>"
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path

from tribunal.prompts import ADVOCATE_IDS, JUDGE_IDS

CONFIG_PATH = Path(__file__).resolve().parent.parent / "config" / "models.toml"
BACKENDS = ("fake", "openrouter")


@dataclass(frozen=True)
class Profile:
    name: str
    backend: str
    models: dict[str, str]  # agent_id -> model id, for all 7 agents


def load_profile(name: str, path: Path = CONFIG_PATH) -> Profile:
    with path.open("rb") as f:
        profiles = tomllib.load(f).get("profiles", {})
    if name not in profiles:
        raise KeyError(f"No profile {name!r} in {path.name}. Available: {sorted(profiles)}")
    raw = profiles[name]
    backend = raw.get("backend")
    if backend not in BACKENDS:
        raise ValueError(f"Profile {name!r}: backend must be one of {BACKENDS}, got {backend!r}")
    overrides = raw.get("agents", {})
    unknown = set(overrides) - set(ADVOCATE_IDS) - set(JUDGE_IDS)
    if unknown:
        raise ValueError(f"Profile {name!r}: unknown agents {sorted(unknown)}")
    models = {}
    for agent_id in ADVOCATE_IDS + JUDGE_IDS:
        group = "advocates" if agent_id in ADVOCATE_IDS else "judges"
        model = overrides.get(agent_id) or raw.get(group) or raw.get("default")
        if not model:
            raise ValueError(f"Profile {name!r}: no model for {agent_id}")
        models[agent_id] = model
    return Profile(name=name, backend=backend, models=models)
