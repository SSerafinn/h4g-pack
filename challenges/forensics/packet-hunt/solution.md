# Packet Hunt — Solution

**Category:** Forensics  |  **Points:** 150  |  **Difficulty:** medium

**Flag:** `H4G{f0ll0w_th3_tcp_str34m_h0m3}`

## Walkthrough

Open capture.pcap in Wireshark. Filter `http.request.method == "POST"`, follow the HTTP/TCP stream of the POST to /login. The exfiltrated `password=` field is the flag. CLI alt: `strings capture.pcap | grep password`.
