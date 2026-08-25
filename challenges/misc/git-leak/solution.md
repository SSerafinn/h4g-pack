# Version Control Leak — Solution

**Category:** Misc  |  **Points:** 150  |  **Difficulty:** medium

**Flag:** `H4G{c0mm1t_h1st0ry_n3v3r_f0rg3ts}`

## Walkthrough

The current app.py loads the key from env, but `git log -p` (or `git log` then `git show <first-commit>`) reveals the original commit that hard-coded API_KEY = the flag.
