#!/usr/bin/env python3
"""
Direct CTFd importer for the Hack4Gov mock pack.
Does NOT use ctfcli — talks to the CTFd REST API with your admin token, so it
sidesteps ctfcli's project-config discovery entirely.

Usage (from anywhere):
    python import_challenges.py --url http://localhost:8000 --token <ADMIN_TOKEN>
    python import_challenges.py --url http://localhost:8000 --token <T> --host-ip 192.168.1.50

Get the token in CTFd: Settings > Access Tokens > Generate.
--host-ip sets where the 3 web challenges are reachable (default: localhost).
"""
import argparse, os, sys, glob, io, zipfile
try:
    import yaml, requests
except ImportError:
    sys.exit("Need pyyaml and requests:  pip install pyyaml requests")

def find_pack_root(start):
    # walk up until we find a 'challenges' dir with category subfolders
    d = os.path.abspath(start)
    for _ in range(6):
        if os.path.isdir(os.path.join(d, "challenges", "web")):
            return d
        d = os.path.dirname(d)
    # also try: script is in hosting/, pack root is parent
    guess = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if os.path.isdir(os.path.join(guess, "challenges", "web")):
        return guess
    sys.exit("Could not locate the pack's challenges/ folder. Run from inside the pack.")

class CTFd:
    def __init__(self, url, token):
        self.url = url.rstrip("/")
        self.s = requests.Session()
        self.s.headers.update({"Authorization": f"Token {token}",
                               "Content-Type": "application/json"})
    def _post(self, path, json):
        r = self.s.post(self.url + path, json=json)
        return r
    def create_challenge(self, payload):
        r = self._post("/api/v1/challenges", payload)
        r.raise_for_status()
        return r.json()["data"]["id"]
    def add_child(self, path, base, cid):
        # try 'challenge_id' then 'challenge' (field name varies by CTFd version)
        for key in ("challenge_id", "challenge"):
            body = dict(base); body[key] = cid
            r = self._post(path, body)
            if r.ok:
                return True
        return False
    def upload_file(self, cid, filename, data_bytes):
        # multipart; drop the JSON content-type for this call
        for key in ("challenge_id", "challenge"):
            files = {"file": (filename, io.BytesIO(data_bytes))}
            data = {key: str(cid), "type": "challenge"}
            r = self.s.post(self.url + "/api/v1/files",
                            files=files, data=data,
                            headers={"Authorization": self.s.headers["Authorization"]})
            if r.ok:
                return True
        return False

def dist_files(challenge_dir):
    """Return list of (filename, bytes) to give players. Zips any subdirectory
    (e.g. git-leak's webapp/ with its .git history)."""
    dist = os.path.join(challenge_dir, "dist")
    out = []
    if not os.path.isdir(dist):
        return out
    for entry in sorted(os.listdir(dist)):
        p = os.path.join(dist, entry)
        if os.path.isfile(p):
            with open(p, "rb") as f:
                out.append((entry, f.read()))
        elif os.path.isdir(p):
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
                for root, _, fnames in os.walk(p):
                    for fn in fnames:
                        full = os.path.join(root, fn)
                        arc = os.path.relpath(full, dist)
                        z.write(full, arc)
            out.append((entry + ".zip", buf.getvalue()))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default=os.environ.get("CTFD_URL", "http://localhost:8000"))
    ap.add_argument("--token", default=os.environ.get("CTFD_TOKEN"))
    ap.add_argument("--host-ip", default=os.environ.get("HOST_IP", "localhost"))
    ap.add_argument("--dry-run", action="store_true", help="parse and print, upload nothing")
    args = ap.parse_args()
    if not args.token and not args.dry_run:
        args.token = input("CTFD_TOKEN: ").strip()

    root = find_pack_root(os.getcwd())
    ymls = sorted(glob.glob(os.path.join(root, "challenges", "*", "*", "challenge.yml")))
    if not ymls:
        sys.exit("No challenge.yml files found under challenges/*/*/")

    api = None if args.dry_run else CTFd(args.url, args.token)
    ok = 0
    for yml in ymls:
        cdir = os.path.dirname(yml)
        with open(yml, encoding="utf-8") as f:
            c = yaml.safe_load(f)
        is_web = str(c.get("category", "")).lower() == "web"
        desc = c.get("description", "")
        if is_web:
            desc = desc.replace("CHANGE_ME", args.host_ip)
        payload = {
            "name": c["name"], "category": c["category"], "description": desc,
            "value": int(c.get("value", 100)), "type": "standard", "state": "visible",
        }
        # connection_info for web challenges (field supported in CTFd 3.x)
        conn = c.get("connection_info")
        if conn:
            payload["connection_info"] = conn.replace("CHANGE_ME", args.host_ip)

        files = [] if is_web else dist_files(cdir)
        flags = c.get("flags", [])
        hints = c.get("hints", [])

        if args.dry_run:
            fl = ", ".join(fn for fn, _ in files) or "(none)"
            print(f"[{c['category']:9}] {c['name']:22} {c['value']:>3}pts | "
                  f"flags:{len(flags)} hints:{len(hints)} files:{fl}")
            ok += 1
            continue

        try:
            cid = api.create_challenge(payload)
        except Exception as e:
            print(f"FAIL create {c['name']}: {e}")
            continue
        for fl in flags:
            api.add_child("/api/v1/flags", {"content": fl, "type": "static", "data": ""}, cid)
        for h in hints:
            if isinstance(h, dict):
                api.add_child("/api/v1/hints", {"content": h.get("content",""),
                              "cost": int(h.get("cost", 0))}, cid)
            else:
                api.add_child("/api/v1/hints", {"content": str(h), "cost": 0}, cid)
        for fn, data in files:
            if not api.upload_file(cid, fn, data):
                print(f"   warn: file upload failed for {c['name']} / {fn}")
        print(f"OK  {c['category']:9} {c['name']} (id {cid})")
        ok += 1

    print(f"\n{'Would import' if args.dry_run else 'Imported'} {ok}/{len(ymls)} challenges.")
    if not args.dry_run:
        print(f"Web challenges point at {args.host_ip}:8001-8003. "
              f"Make sure `docker compose up -d` is running them.")

if __name__ == "__main__":
    main()
