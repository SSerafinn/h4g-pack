# Hack4Gov Toolkit — one image with the CTF tools this pack needs.
# Base: Kali rolling (its repos carry zsteg, stegseek, sherlock, ffuf, etc. out of the box).
FROM kalilinux/kali-rolling

LABEL org.opencontainers.image.title="h4g-toolkit" \
      org.opencontainers.image.description="Beginner CTF toolkit for the SPUP SITE Hack4Gov team"

ENV DEBIAN_FRONTEND=noninteractive

# tshark asks a debconf question on install; answer it ahead of time so the build never blocks.
RUN echo "wireshark-common wireshark-common/install-setuid boolean false" | debconf-set-selections

RUN apt-get update && apt-get install -y --no-install-recommends \
      # --- general ---
      python3 python3-pip python3-venv git curl wget vim nano less \
      file xxd unzip zip p7zip-full jq ca-certificates ruby ruby-dev build-essential \
      sqlite3 dnsutils netcat-traditional \
      # --- forensics ---
      binwalk foremost steghide stegseek zsteg exiftool tshark bsdmainutils \
      # --- crypto ---
      john hashcat \
      # --- web ---
      sqlmap gobuster ffuf whatweb nikto \
      # --- osint ---
      sherlock \
      # --- wordlists ---
      wordlists \
    && rm -rf /var/lib/apt/lists/*

# rockyou ships gzipped; unpack it so it's ready to use.
RUN [ -f /usr/share/wordlists/rockyou.txt.gz ] && gunzip -f /usr/share/wordlists/rockyou.txt.gz || true

# Python CTF libraries (system-wide; Kali marks the env external so allow the override).
RUN pip3 install --no-cache-dir --break-system-packages \
      pwntools requests pycryptodome sympy gmpy2 && \
    pip3 install --no-cache-dir --break-system-packages \
      git+https://github.com/RsaCtfTool/RsaCtfTool.git || true

# Offline CyberChef (best-effort — build still succeeds if the download hiccups).
RUN mkdir -p /opt/cyberchef && cd /opt/cyberchef && \
    url="$(curl -s https://api.github.com/repos/gchq/CyberChef/releases/latest \
         | jq -r '.assets[].browser_download_url | select(endswith(".zip"))' | head -1)" && \
    if [ -n "$url" ]; then wget -q "$url" -O cyberchef.zip && unzip -q cyberchef.zip && rm cyberchef.zip; fi \
    || echo "CyberChef download skipped"

# A short welcome banner so students know what they've got.
RUN printf '%s\n' \
  '===============================================' \
  '  Hack4Gov Toolkit — you are ready to play.' \
  '  Wordlist: /usr/share/wordlists/rockyou.txt' \
  '  Offline CyberChef: /opt/cyberchef/*/index.html' \
  '  Mount challenges into /ctf and get to work.' \
  '===============================================' \
  > /etc/motd && echo 'cat /etc/motd' >> /root/.bashrc

WORKDIR /ctf
CMD ["/bin/bash"]
