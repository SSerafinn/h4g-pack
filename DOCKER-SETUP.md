# Hack4Gov Mock — Docker Setup Guide

Two pieces, use either or both:

1. **Toolkit image** — the environment students *solve in* (all CTF tools preinstalled).
2. **Hosting stack** — the CTFd scoreboard that *serves* the 14 challenges.

Everything here builds on the student's / instructor's own machine. Nothing needs
an internet connection at competition time once the images are built.

> **Note on "pullable":** I can't publish images to a registry for you. But once
> you build the toolkit image once, pushing it to *your* Docker Hub or GitHub
> Container Registry is two commands (see "Make it pullable" below). After that,
> students run a single `docker pull` and skip the whole Day-0 setup.

---

## 1. Toolkit image (for students)

Build it once:

```bash
cd toolkit
docker build -t h4g-toolkit .
```

Students run it, mounting the challenge files so they can work on them:

```bash
docker run -it --rm -v "$(pwd)/challenges:/ctf" h4g-toolkit
```

Inside they get: python3 + pwntools + pycryptodome + sympy, RsaCtfTool, binwalk,
foremost, steghide, stegseek, zsteg, exiftool, tshark, john, hashcat, sqlmap,
gobuster, ffuf, whatweb, nikto, sherlock, the rockyou wordlist at
`/usr/share/wordlists/rockyou.txt`, and an offline copy of CyberChef under
`/opt/cyberchef`. Burp Suite is GUI software and isn't in the image — students
install that on their host separately.

### Make it pullable (do this once, then students just pull)

```bash
# Docker Hub
docker login
docker tag h4g-toolkit <your-dockerhub-user>/h4g-toolkit:latest
docker push <your-dockerhub-user>/h4g-toolkit:latest
# students then run:  docker pull <your-dockerhub-user>/h4g-toolkit
```

Or GitHub Container Registry (ghcr.io): `docker login ghcr.io`, tag as
`ghcr.io/<your-gh-user>/h4g-toolkit:latest`, push.

---

## 2. Hosting stack (for the instructor)

One command brings up the scoreboard and the three web challenges:

```bash
cd hosting
cp .env.example .env      # then edit .env and change the passwords/secret
docker compose up -d
```

- Scoreboard: **http://localhost:8000** (or your machine's IP for remote teams)
- Web challenges come up on ports **8001, 8002, 8003**

### Load the 14 challenges (recommended: direct importer)

`ctfcli` can be fussy about its project config on some Python/OS setups
(it may throw `KeyError: 'challenges'`). The included **`import_challenges.py`**
skips ctfcli entirely and uploads straight to CTFd's API:

```bash
cd hosting
pip install pyyaml requests
python import_challenges.py --url http://localhost:8000 --token <ADMIN_TOKEN>
# remote teams: add  --host-ip <your-LAN-ip>   so the web challenges resolve
```

Get `<ADMIN_TOKEN>` from CTFd: **Settings > Access Tokens > Generate**.
Preview without uploading anything: add `--dry-run`.
It creates all 14 challenges with flags, hints, and files (git-leak's repo is
zipped automatically), and points the 3 web challenges at your host.

---

### Load the 14 challenges (alternative: ctfcli)

1. Open http://localhost:8000 and complete the CTFd **setup wizard** once
   (event name, create the admin account). ~1 minute.
2. In CTFd, go to **Settings → Access Tokens** and generate a token.
3. Back in the terminal:

```bash
# from the hosting/ folder
HOST_IP=<your-LAN-ip> ./deploy-challenges.sh
```

It installs every challenge from the pack and rewrites the web challenges'
connection info to your IP so remote teams can reach them. Leave `HOST_IP` unset
if everyone plays on the same machine.

### Reset between runs

```bash
docker compose down -v      # wipes the scoreboard and all data
docker compose up -d        # fresh board
```

---

## Which to give whom

| Audience | Give them | They run |
|----------|-----------|----------|
| Students (solving) | `h4g-toolkit` image (pulled or built) | `docker run -it ... h4g-toolkit` |
| You (hosting the mock) | the `hosting/` stack | `docker compose up -d` + `deploy-challenges.sh` |

For the Day-18 full mock in the roadmap: run the hosting stack, hand students the
toolkit, give them the scoreboard URL, and enforce the 25-minute rule.

---

## What I couldn't test

These files are written and syntax-checked, not test-built (no Docker in the
environment I generated them in). First build, expect to possibly:
- bump the CyberChef step if GitHub's latest release asset name changes (it's
  marked non-fatal, so the image still builds either way),
- adjust `ctfd/ctfd:latest` to a pinned tag if a future CTFd changes its import
  format — pin to a known-good version like `ctfd/ctfd:3.7.x` if `latest` misbehaves.

Build the toolkit image first and shell into it to confirm your tools are present
before competition day.
