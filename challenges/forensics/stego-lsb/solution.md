# Quiet Pixels — Solution

**Category:** Forensics  |  **Points:** 100  |  **Difficulty:** medium

**Flag:** `H4G{l34st_s1gn1f1c4nt_b1g_d34l}`

## Walkthrough

The message is hidden in the least significant bit of the red channel, row-major. Use `zsteg quiet_pixels.png`, StegSolve's bit-plane viewer, or a short PIL script reading `(r & 1)` per pixel, grouping into bytes until a null terminator.
