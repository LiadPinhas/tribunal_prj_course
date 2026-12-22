# Budget — Case TRB-JS-001

- Run: `2026-12-22_170200_split`
- Profile: `split` (backend: `openrouter`)

Tokens and cost include every call, also retries after a format error.

| Agent | Role | Model | Calls | Prompt tokens | Completion tokens | Total tokens | Cost (USD) | Latency (s) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Jon Snow | advocate | `nvidia/nemotron-3.5-super-vl:free` | 1 | 3,030 | 3,482 | 6,512 | 0.000000 | 66.5 |
| Tyrion Lannister | advocate | `nvidia/nemotron-3.5-super-vl:free` | 1 | 3,055 | 4,672 | 7,727 | 0.000000 | 93.5 |
| Daenerys Targaryen | advocate | `nvidia/nemotron-3.5-super-vl:free` | 1 | 3,039 | 4,180 | 7,219 | 0.000000 | 81.4 |
| Grey Worm | advocate | `nvidia/nemotron-3.5-super-vl:free` | 1 | 2,981 | 5,668 | 8,649 | 0.000000 | 130.7 |
| Judge A | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 6,145 | 2,027 | 8,172 | 0.000000 | 40.3 |
| Judge B | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 6,160 | 2,329 | 8,489 | 0.000000 | 66.0 |
| Judge C | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 6,163 | 2,873 | 9,036 | 0.000000 | 81.3 |
| **Total** | | | **7** | **30,573** | **25,231** | **55,804** | **0.000000** | **559.6** |
