# Budget — Case TRB-JS-001

- Run: `2027-01-01_150319_single`
- Profile: `single` (backend: `openrouter`)

Tokens and cost include every call, also retries after a format error.

| Agent | Role | Model | Calls | Prompt tokens | Completion tokens | Total tokens | Cost (USD) | Latency (s) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Jon Snow | advocate | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 3,030 | 843 | 3,873 | 0.000000 | 9.5 |
| Tyrion Lannister | advocate | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 3,055 | 1,113 | 4,168 | 0.000000 | 17.4 |
| Daenerys Targaryen | advocate | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 3,039 | 1,060 | 4,099 | 0.000000 | 11.2 |
| Grey Worm | advocate | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 2,981 | 911 | 3,892 | 0.000000 | 12.8 |
| Judge A | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 5,434 | 1,232 | 6,666 | 0.000000 | 25.7 |
| Judge B | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 5,560 | 1,538 | 7,098 | 0.000000 | 17.5 |
| Judge C | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 5,452 | 2,244 | 7,696 | 0.000000 | 26.0 |
| **Total** | | | **7** | **28,551** | **8,941** | **37,492** | **0.000000** | **120.2** |
