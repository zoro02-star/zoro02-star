# Verification · 2026-12-04

Linux sandbox; Python 3.13.18.

```text
$ bash -ec base64 -d loopback.pcap.b64 > replay.pcap; tcpdump -nn -r replay.pcap 2>/dev/null | head -3
10:59:54.825372 IP 127.0.0.1.41440 > 127.0.0.1.35359: Flags [S], seq 2012786265, win 65495, options [mss 65495,sackOK,TS val 90702099 ecr 0,nop,wscale 7], length 0
10:59:54.825381 IP 127.0.0.1.35359 > 127.0.0.1.41440: Flags [S.], seq 2599411002, ack 2012786266, win 65483, options [mss 65495,sackOK,TS val 90702099 ecr 90702099,nop,wscale 7], length 0
10:59:54.825414 IP 127.0.0.1.41440 > 127.0.0.1.35359: Flags [.], ack 1, win 512, options [nop,nop,TS val 90702099 ecr 90702099], length 0

$ python -c import json; assert any(r['name']=='zoro02-star' for r in json.load(open('catalog.json'))); print('catalog retrieval verified')
catalog retrieval verified
```
