# Locked Archive — Solution

**Category:** Misc  |  **Points:** 100  |  **Difficulty:** medium

**Flag:** `H4G{w34k_p4ssw0rds_cr4ck_f4st}`

## Walkthrough

Password-protected ZIP. Crack with `fcrackzip -u -D -p /usr/share/wordlists/rockyou.txt secret.zip` or zip2john + john. Password is `sunshine`; unzip to read flag.txt.
