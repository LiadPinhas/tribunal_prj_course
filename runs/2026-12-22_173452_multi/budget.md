# Budget — Case TRB-JS-001

- Run: `2026-12-22_173452_multi`
- Profile: `multi` (backend: `openrouter`)

Tokens and cost include every call, also retries after a format error.

| Agent | Role | Model | Calls | Prompt tokens | Completion tokens | Total tokens | Cost (USD) | Latency (s) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Jon Snow | advocate | `nvidia/nemotron-3.5-lightning:free` | 1 | 3,030 | 2,025 | 5,055 | 0.000000 | 26.6 |
| Tyrion Lannister | advocate | `recursive/flint-v1.1:free` | 1 | 2,884 | 12,787 | 15,671 | 0.000000 | 857.4 |
| Daenerys Targaryen | advocate | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` | 1 | 3,039 | 2,645 | 5,684 | 0.000000 | 29.5 |
| Grey Worm | advocate | `liquid/lfm-3-1.7b:free` | 1 | 2,965 | 7,175 | 10,140 | 0.000000 | 47.4 |
| Judge A | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 5,488 | 1,530 | 7,018 | 0.000000 | 175.8 |
| Judge B | judge | `nvidia/nemotron-3.5-super-vl:free` | 1 | 5,503 | 4,905 | 10,408 | 0.000000 | 127.7 |
| Judge C | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 5,506 | 2,381 | 7,887 | 0.000000 | 58.9 |
| **Total** | | | **7** | **28,415** | **33,448** | **61,863** | **0.000000** | **1323.3** |
