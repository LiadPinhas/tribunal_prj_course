# Budget — Case TRB-JS-001

- Run: `2027-01-02_143136_split`
- Profile: `split` (backend: `openrouter`)

Tokens and cost include every call, also retries after a format error.

| Agent | Role | Model | Calls | Prompt tokens | Completion tokens | Total tokens | Cost (USD) | Latency (s) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Jon Snow | advocate | `nvidia/nemotron-3.5-super-vl:free` | 1 | 3,030 | 4,767 | 7,797 | 0.000000 | 34.2 |
| Tyrion Lannister | advocate | `nvidia/nemotron-3.5-super-vl:free` | 1 | 3,055 | 5,430 | 8,485 | 0.000000 | 38.4 |
| Daenerys Targaryen | advocate | `nvidia/nemotron-3.5-super-vl:free` | 1 | 3,039 | 4,259 | 7,298 | 0.000000 | 39.6 |
| Grey Worm | advocate | `nvidia/nemotron-3.5-super-vl:free` | 1 | 2,981 | 4,492 | 7,473 | 0.000000 | 33.7 |
| Judge A | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 6,449 | 1,907 | 8,356 | 0.000000 | 33.6 |
| Judge B | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 6,575 | 1,920 | 8,495 | 0.000000 | 35.6 |
| Judge C | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 6,467 | 4,277 | 10,744 | 0.000000 | 82.0 |
| **Total** | | | **7** | **31,596** | **27,052** | **58,648** | **0.000000** | **297.2** |
