# Budget — Case TRB-JS-001

- Run: `2026-12-23_100415_multi`
- Profile: `multi` (backend: `openrouter`)

Tokens and cost include every call, also retries after a format error.

| Agent | Role | Model | Calls | Prompt tokens | Completion tokens | Total tokens | Cost (USD) | Latency (s) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Jon Snow | advocate | `nvidia/nemotron-3.5-lightning:free` | 2 | 6,093 | 9,020 | 15,113 | 0.000000 | 120.5 |
| Tyrion Lannister | advocate | `recursive/flint-v1.1:free` | 1 | 2,884 | 11,278 | 14,162 | 0.000000 | 559.2 |
| Daenerys Targaryen | advocate | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` | 1 | 3,039 | 2,288 | 5,327 | 0.000000 | 32.1 |
| Grey Worm | advocate | `liquid/lfm-3-1.7b:free` | 1 | 2,965 | 5,966 | 8,931 | 0.000000 | 22.5 |
| Judge A | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 2 | 5,361 | 1,291 | 6,652 | 0.000000 | 356.9 |
| Judge B | judge | `nvidia/nemotron-3.5-super-vl:free` | 1 | 5,487 | 3,803 | 9,290 | 0.000000 | 71.1 |
| Judge C | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 5,379 | 2,030 | 7,409 | 0.000000 | 43.4 |
| **Total** | | | **9** | **31,208** | **35,676** | **66,884** | **0.000000** | **1205.9** |
