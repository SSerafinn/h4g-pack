# Brittle Keys — Solution

**Category:** Crypto  |  **Points:** 150  |  **Difficulty:** medium

**Flag:** `H4G{sm4ll_pr1m3s_br34k_rs4}`

## Walkthrough

n is a product of two primes that are extremely close together, so Fermat factorization recovers p and q in one step. Then d = e^-1 mod (p-1)(q-1) and m = c^d mod n. Easiest: `RsaCtfTool --attack fermat -n <n> -e <e> --uncipher <c>`, or paste n into factordb.
