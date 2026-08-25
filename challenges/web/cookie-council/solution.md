# Cookie Council — Solution

**Category:** Web  |  **Points:** 100  |  **Difficulty:** easy-medium

**Flag:** `H4G{tr4v3l1ng_c00k13s_gr4nt_4dm1n}`

## Walkthrough

Load the page to receive a `role=guest` cookie. Edit the cookie (DevTools > Application > Cookies, or Burp) to `role=admin` and reload. The admin dashboard reveals the flag.
