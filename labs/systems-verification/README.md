# Verify a local service and a scheduled catalog refresh
## Connection
The test started an ephemeral HTTP server bound to loopback, captured only TCP port 35359 on lo, sent GET /health, and observed HTTP 204. In trace.txt the client sends SYN, the server replies SYN/ACK and the client's ACK completes the handshake. Data follows and FIN closes the connection. Both addresses are loopback; the ports distinguish client and server. TCP flags alone do not establish HTTP status.
Decode and replay: base64 -d loopback.pcap.b64 > loopback.pcap; tcpdump -nn -r loopback.pcap
## Linux CLI
The service account check used id -un; umask 077 and stat established owner-only log permissions; grep retrieved the recorded health result. pgrep checked the foreground cron process. This container uses cron without systemd.
## Schedule
A temporary /etc/cron.d entry ran the existing scheduled-snapshot/snapshot.sh wrapper and repo-catalog/catalog.py every minute. The job fetched 5 public records. The temporary registration was removed after verifying the output. Reuse the daily example in ../scheduled-snapshot/README.md.
