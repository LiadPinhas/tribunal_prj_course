"""Load the versioned agent prompts from the prompts/ folder.

Each prompt file is named ``<id>.v<N>.md`` and starts with a front-matter block:

    ---
    id: jon_snow
    version: 1
    role: advocate
    ...
    ---

The rest of the file is the agent's system prompt.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

PROMPTS_DIR = Path(__file__).resolve().parent.parent / "prompts"

ADVOCATE_IDS = ("jon_snow", "tyrion_lannister", "daenerys_targaryen", "grey_worm")
JUDGE_IDS = ("judge_a_duty", "judge_b_harm", "judge_c_power")

_FILE_RE = re.compile(r"^(?P<id>[a-z_]+)\.v(?P<version>\d+)\.md$")
_FRONT_RE = re.compile(r"\A---\n(?P<meta>.*?)\n---\n(?P<body>.*)\Z", re.DOTALL)


@dataclass(frozen=True)
class Prompt:
    id: str
    version: int
    role: str
    name: str
    text: str
    path: Path
    meta: dict[str, str] = field(default_factory=dict)


def parse(path: Path) -> Prompt:
    match = _FILE_RE.match(path.name)
    if not match:
        raise ValueError(f"Bad prompt file name: {path.name} (want <id>.v<N>.md)")
    raw = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    front = _FRONT_RE.match(raw)
    if not front:
        raise ValueError(f"{path.name}: missing front-matter block")
    meta = {}
    for line in front["meta"].splitlines():
        key, sep, value = line.partition(":")
        if not sep:
            raise ValueError(f"{path.name}: bad front-matter line: {line!r}")
        meta[key.strip()] = value.strip()
    for key in ("id", "version", "role", "name"):
        if key not in meta:
            raise ValueError(f"{path.name}: front matter lacks '{key}'")
    if meta["id"] != match["id"] or meta["version"] != match["version"]:
        raise ValueError(f"{path.name}: file name and front matter disagree")
    return Prompt(
        id=meta["id"],
        version=int(meta["version"]),
        role=meta["role"],
        name=meta["name"],
        text=front["body"].strip(),
        path=path,
        meta=meta,
    )


def load_all(prompts_dir: Path = PROMPTS_DIR) -> list[Prompt]:
    """Every prompt file, all versions."""
    return [parse(p) for p in sorted(prompts_dir.glob("*/*.md")) if p.name != "README.md"]


def load(agent_id: str, version: int | None = None, prompts_dir: Path = PROMPTS_DIR) -> Prompt:
    """One agent's prompt: the given version, or the latest if version is None."""
    candidates = [p for p in load_all(prompts_dir) if p.id == agent_id]
    if version is not None:
        candidates = [p for p in candidates if p.version == version]
    if not candidates:
        raise FileNotFoundError(f"No prompt for {agent_id!r} (version={version})")
    return max(candidates, key=lambda p: p.version)
