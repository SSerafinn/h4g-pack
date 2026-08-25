# Hack4Gov Mock Competition — Challenge Pack

A 14-challenge beginner-to-medium jeopardy set for a first-time CTF team's practice round.
Built for the SPUP SITE Hack4Gov team. Flag format: `H4G{...}`.

**Categories:** Web (3) · Forensics (3) · Crypto (3) · OSINT (2) · Misc (3)
**Total:** 14 challenges, 1325 points

> The flags use the `H4G{}` wrapper as a stand-in. Once DICT confirms the real
> flag format for your event, find-and-replace `H4G` across the pack so your
> team practices submitting the exact format they'll see on the day.

---

## What's in the box

```
challenges/
  <category>/<challenge-id>/
    challenge.yml     <- CTFd import (ctfcli format): name, value, flag, hints
    solution.md       <- full walkthrough (instructor)
    dist/             <- the files/apps handed to players
  BOARD.md            <- player-facing board (no flags)
answer-key.md         <- every flag in one table (INSTRUCTOR ONLY — do not share)
README.md             <- this file
```

Each challenge is self-contained. The 11 file-based challenges need no internet.
The 3 web challenges run as local Docker containers.

---

## Option A — Standalone (fastest, no server)

Hand teams the files directly and collect flags on paper or a shared sheet.

1. For each challenge, give players **only** the contents of its `dist/` folder.
   (Never the `challenge.yml`, `solution.md`, or `answer-key.md`.)
2. Print `challenges/BOARD.md` as the challenge list.
3. Grade against `answer-key.md`.

The three **web** challenges still need to run — see "Running the web challenges" below.
For a purely offline mock, you can skip the web three and run an 11-challenge board.

---

## Option B — CTFd (real scoreboard)

The `challenge.yml` files follow the **ctfcli** format.

1. Stand up CTFd (Docker): `git clone https://github.com/CTFd/CTFd && cd CTFd && docker compose up -d` → http://localhost:8000, finish setup.
2. Install the CLI: `pip install ctfcli`, then `ctf init` pointed at your CTFd URL + admin token.
3. From the pack root, for each challenge folder:
   `ctf challenge install challenges/<category>/<id>/`
   (or script a loop over all folders).
4. For the **web** challenges, edit each `challenge.yml`'s `connection_info`
   to the real host:port before installing, and deploy the container (below).

Non-file challenges (crypto/osint/misc/forensics) upload their `dist/` files automatically.

---

## Running the web challenges

Each of `robots-recon` (8001), `login-bypass` (8002), `cookie-council` (8003)
has an `app.py`, `requirements.txt`, and `Dockerfile` in its `dist/` folder.

```bash
cd challenges/web/login-bypass/dist
docker build -t h4g-login .
docker run -d -p 8002:8002 h4g-login
```

Give teams the URL (e.g. `http://<your-laptop-ip>:8002`). Repeat per app.
These apps are **intentionally vulnerable** — run them only on your local lab
network, never on the public internet.

---

## Difficulty & scoring notes

- Point values scale with difficulty (25–150). The board totals 1325.
- Every challenge has tiered hints in its `challenge.yml` with small point costs —
  in CTFd these deduct automatically; on paper, decide your own hint penalty.
- Recommended for a 6-hour mock: release the whole board at once and let the
  team practice triage (the 25-minute abandon rule from the roadmap).

## Retire or reuse

These flags are now "burned" for your team. For the real event you'll get fresh
challenges. Reuse this pack to onboard the *next* cohort, or as a warm-up the
week before — just regenerate flags if any player has seen the answer key.
