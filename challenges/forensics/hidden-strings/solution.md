# Hidden In Plain Sight — Solution

**Category:** Forensics  |  **Points:** 50  |  **Difficulty:** easy

**Flag:** `H4G{str1ngs_r3v34ls_th3_s3cr3t}`

## Walkthrough

Run `strings recovered.bin | grep H4G` (or `strings -n 8 recovered.bin`). The flag sits in a NOTE_TO_SELF string among decoys.
