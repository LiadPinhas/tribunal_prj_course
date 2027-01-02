# Budget — Case TRB-JS-001

- Run: `2027-01-02_142235_single`
- Profile: `single` (backend: `openrouter`)

Tokens and cost include every call, also retries after a format error.

| Agent | Role | Model | Calls | Prompt tokens | Completion tokens | Total tokens | Cost (USD) | Latency (s) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Jon Snow | advocate | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 3,030 | 910 | 3,940 | 0.000000 | 21.4 |
| Tyrion Lannister | advocate | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 3,055 | 1,253 | 4,308 | 0.000000 | 19.1 |
| Daenerys Targaryen | advocate | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 3,039 | 971 | 4,010 | 0.000000 | 21.5 |
| Grey Worm | advocate | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 2,981 | 876 | 3,857 | 0.000000 | 18.0 |
| Judge A | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 5,416 | 2,289 | 7,705 | 0.000000 | 41.2 |
| Judge B | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 5,542 | 1,663 | 7,205 | 0.000000 | 26.4 |
| Judge C | judge | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 5,434 | 2,581 | 8,015 | 0.000000 | 46.3 |
| **Total** | | | **7** | **28,497** | **10,543** | **39,040** | **0.000000** | **193.8** |
