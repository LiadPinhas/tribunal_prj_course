# Budget — Case TRB-JS-001

- Run: `2027-01-02_143637_multi`
- Profile: `multi` (backend: `openrouter`)

Tokens and cost include every call, also retries after a format error.

| Agent | Role | Model | Calls | Prompt tokens | Completion tokens | Total tokens | Cost (USD) | Latency (s) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Jon Snow | advocate | `nvidia/nemotron-3.5-lightning:free` | 2 | 6,093 | 5,039 | 11,132 | 0.000000 | 105.7 |
| Tyrion Lannister | advocate | `recursive/flint-v1.1:free` | 1 | 2,884 | 16,539 | 19,423 | 0.000000 | 500.4 |
| Daenerys Targaryen | advocate | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` | 1 | 3,039 | 3,018 | 6,057 | 0.000000 | 41.9 |
| Grey Worm | advocate | `liquid/lfm-3-1.7b:free` | 1 | 2,965 | 4,623 | 7,588 | 0.000000 | 19.1 |
| Judge A | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 5,432 | 1,909 | 7,341 | 0.000000 | 36.0 |
| Judge B | judge | `nvidia/nemotron-3.5-super-vl:free` | 1 | 5,558 | 4,863 | 10,421 | 0.000000 | 33.6 |
| Judge C | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 5,450 | 1,221 | 6,671 | 0.000000 | 27.4 |
| **Total** | | | **8** | **31,421** | **37,212** | **68,633** | **0.000000** | **764.3** |
