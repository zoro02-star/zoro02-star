# Verification · 2026-12-04

Linux sandbox; Python 3.13.18.

```text
$ bash -n triage.sh


$ bash triage.sh events.csv
09:00:01 dc01 alex 192.0.2.10 logon failed
09:00:05 dc01 alex 192.0.2.10 logon failed
09:00:12 dc01 alex 192.0.2.10 logon succeeded
09:01:30 dc01 alex 192.0.2.10 global security group membership changed

$ bash -c test "$(bash triage.sh | wc -l)" -eq 4 && bash triage.sh | grep -F '09:01:30 dc01 alex 192.0.2.10 global security group membership changed'
09:01:30 dc01 alex 192.0.2.10 global security group membership changed
```
