#!/usr/bin/env bash
# Load all 14 challenges into a running CTFd instance using ctfcli.
# Run this AFTER: (1) docker compose up -d, and (2) you finished the CTFd
# setup wizard in the browser (created the admin account).
set -euo pipefail

CTFD_URL="${CTFD_URL:-http://localhost:8000}"
PACK_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
HOST_IP="${HOST_IP:-localhost}"   # IP students will use to reach the web challenges

command -v ctf >/dev/null 2>&1 || { echo "Installing ctfcli..."; pip install ctfcli; }

if [ -z "${CTFD_TOKEN:-}" ]; then
  echo "Create an admin API token in CTFd (Settings > Access Tokens) and paste it here."
  read -r -p "CTFD_TOKEN: " CTFD_TOKEN
fi

# Point ctfcli at the instance. NOTE: the [challenges] section is REQUIRED even
# when empty — ctfcli's Config() raises KeyError: 'challenges' without it.
mkdir -p "$PACK_ROOT/.ctf"
cat > "$PACK_ROOT/.ctf/config" <<CFG
[config]
url = ${CTFD_URL}
access_token = ${CTFD_TOKEN}

[challenges]
CFG

cd "$PACK_ROOT"

# Set the real host in the web challenges' connection_info before install.
for y in challenges/web/*/challenge.yml; do
  sed -i.bak "s#http://CHANGE_ME:PORT#http://${HOST_IP}#g" "$y" && rm -f "$y.bak"
done

installed=0
for yml in challenges/*/*/challenge.yml; do
  dir="$(dirname "$yml")"
  echo ">> installing $dir"
  if ctf challenge install "$dir"; then
    installed=$((installed+1))
  else
    echo "   (skipped/failed: $dir)"
  fi
done
echo "Done. Installed $installed challenges into ${CTFD_URL}."
echo "Web challenges are reachable at http://${HOST_IP}:8001-8003 (set HOST_IP=<your-ip> if students are remote)."
