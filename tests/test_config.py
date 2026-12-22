"""Verification gate: model profiles give a model to each of the 7 agents."""

import pytest

from tribunal.config import load_profile
from tribunal.prompts import ADVOCATE_IDS, JUDGE_IDS


def write(tmp_path, text):
    path = tmp_path / "models.toml"
    path.write_text(text, encoding="utf-8")
    return path


def test_fake_profile_covers_all_agents():
    profile = load_profile("fake")
    assert profile.backend == "fake"
    assert set(profile.models) == set(ADVOCATE_IDS + JUDGE_IDS)


def test_most_specific_model_wins(tmp_path):
    path = write(tmp_path, """
[profiles.p]
backend = "openrouter"
default = "d"
judges = "j"
[profiles.p.agents]
grey_worm = "g"
""")
    m = load_profile("p", path).models
    assert m["grey_worm"] == "g"
    assert m["jon_snow"] == "d"
    assert all(m[j] == "j" for j in JUDGE_IDS)


def test_missing_model_is_rejected(tmp_path):
    path = write(tmp_path, '[profiles.p]\nbackend = "openrouter"\nadvocates = "a"\n')
    with pytest.raises(ValueError, match="no model for judge_a_duty"):
        load_profile("p", path)


def test_unknown_agent_is_rejected(tmp_path):
    path = write(tmp_path, '[profiles.p]\nbackend = "fake"\ndefault = "d"\n'
                           '[profiles.p.agents]\narya = "x"\n')
    with pytest.raises(ValueError, match="unknown agents"):
        load_profile("p", path)


def test_unknown_backend_is_rejected(tmp_path):
    path = write(tmp_path, '[profiles.p]\nbackend = "magic"\ndefault = "d"\n')
    with pytest.raises(ValueError, match="backend"):
        load_profile("p", path)
