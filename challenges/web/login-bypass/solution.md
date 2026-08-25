# Council Login — Solution

**Category:** Web  |  **Points:** 150  |  **Difficulty:** medium

**Flag:** `H4G{sql_1nj3ct10n_1s_st1ll_number_1}`

## Walkthrough

The username/password are concatenated straight into a SQL query. Enter username `' OR '1'='1' -- ` (note trailing space) and any password. The WHERE clause becomes always-true and returns the first row, granting access and printing the flag. `admin' -- ` also works.
