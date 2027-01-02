# Budget — Case TRB-JS-001

- Run: `2027-01-02_142555_split`
- Profile: `split` (backend: `openrouter`)

Tokens and cost include every call, also retries after a format error.

| Agent | Role | Model | Calls | Prompt tokens | Completion tokens | Total tokens | Cost (USD) | Latency (s) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Jon Snow | advocate | `nvidia/nemotron-3.5-super-vl:free` | 1 | 3,030 | 5,717 | 8,747 | 0.000000 | 48.7 |
| Tyrion Lannister | advocate | `nvidia/nemotron-3.5-super-vl:free` | 1 | 3,055 | 5,122 | 8,177 | 0.000000 | 37.8 |
| Daenerys Targaryen | advocate | `nvidia/nemotron-3.5-super-vl:free` | 1 | 3,039 | 6,717 | 9,756 | 0.000000 | 43.7 |
| Grey Worm | advocate | `nvidia/nemotron-3.5-super-vl:free` | 1 | 2,981 | 6,117 | 9,098 | 0.000000 | 42.7 |
| Judge A | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 6,479 | 1,549 | 8,028 | 0.000000 | 24.5 |
| Judge B | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 6,605 | 1,557 | 8,162 | 0.000000 | 36.7 |
| Judge C | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 6,497 | 4,166 | 10,663 | 0.000000 | 99.9 |
| **Total** | | | **7** | **31,686** | **30,945** | **62,631** | **0.000000** | **334.0** |
