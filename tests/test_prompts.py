"""Verification gate: the 7 agent prompts are present, versioned and complete."""

import pytest

from tribunal.prompts import ADVOCATE_IDS, JUDGE_IDS, load, load_all

ADVOCATE_SECTIONS = [
    "## Position",
    "## Argument",
    "## Strongest point against you",
    "## Doubt",
    "## Closing",
]
JUDGE_SECTIONS = [
    "## Verdict",
    "## Main principle",
    "## Reasons",
    "## Strongest objection",
    "## Doubt",
]


def output_format(text):
    """The part of a prompt after its '## Output format' heading."""
    head, sep, tail = text.partition("## Output format")
    assert sep, "prompt has no '## Output format' section"
    return tail


def test_exactly_seven_agents():
    ids = {p.id for p in load_all()}
    assert ids == set(ADVOCATE_IDS) | set(JUDGE_IDS)


def test_all_prompts_parse():
    # load_all raises if any file name or front matter is malformed.
    assert len(load_all()) >= 7


@pytest.mark.parametrize("agent_id", ADVOCATE_IDS)
def test_advocate_prompt(agent_id):
    p = load(agent_id)
    assert p.role == "advocate"
    assert p.meta["side"] in ("defense", "prosecution")
    fmt = output_format(p.text)
    positions = [fmt.index(s) for s in ADVOCATE_SECTIONS]
    assert positions == sorted(positions), "sections out of order"
    assert "120 words or fewer" in fmt


@pytest.mark.parametrize("agent_id", JUDGE_IDS)
def test_judge_prompt(agent_id):
    p = load(agent_id)
    assert p.role == "judge"
    fmt = output_format(p.text)
    positions = [fmt.index(s) for s in JUDGE_SECTIONS]
    assert positions == sorted(positions), "sections out of order"
    assert "`JUSTIFIED` or `NOT JUSTIFIED`" in fmt


def test_two_advocates_per_side():
    sides = [load(a).meta["side"] for a in ADVOCATE_IDS]
    assert sides.count("defense") == 2
    assert sides.count("prosecution") == 2


@pytest.mark.parametrize("agent_id", JUDGE_IDS)
def test_judges_rule_independently(agent_id):
    assert "must not guess at, any other judge's" in load(agent_id).text


def test_judges_have_distinct_principles():
    principles = {load(j).meta["principle"] for j in JUDGE_IDS}
    assert len(principles) == 3


def test_latest_version_is_chosen(tmp_path):
    folder = tmp_path / "advocates"
    folder.mkdir()
    for v in (1, 2):
        (folder / f"jon_snow.v{v}.md").write_text(
            f"---\nid: jon_snow\nversion: {v}\nrole: advocate\nname: Jon Snow\n---\nv{v} body\n",
            encoding="utf-8",
        )
    assert load("jon_snow", prompts_dir=tmp_path).version == 2
    assert load("jon_snow", version=1, prompts_dir=tmp_path).text == "v1 body"


def test_mismatched_version_is_rejected(tmp_path):
    folder = tmp_path / "judges"
    folder.mkdir()
    (folder / "judge_a_duty.v2.md").write_text(
        "---\nid: judge_a_duty\nversion: 1\nrole: judge\nname: Judge A\n---\nbody\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="disagree"):
        load_all(tmp_path)


def test_judge_b_v2_is_used_and_v1_is_kept():
    """Versioning rule: a changed prompt is a new file; the old one stays, so
    earlier runs can still be traced to the exact prompt they used."""
    assert load("judge_b_harm").version == 2
    assert load("judge_b_harm", version=1).version == 1
    v2 = load("judge_b_harm")
    assert v2.meta.get("no_casualty_counts") == "true"
    assert "Never state a number or count of people" in v2.text
