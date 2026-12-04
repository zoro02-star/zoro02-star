# Verification · 2026-12-04

Linux sandbox; Python 3.13.18.

```text
$ bash verify.sh
2026-12-04T10:46:40Z snapshot saved: /tmp/tmp.ixXENGcfjg/catalog.json
Verified: valid output published; failed refresh tried three times and preserved previous JSON.

$ bash snapshot.sh sample.json python3 ../repo-catalog/catalog.py zoro02-star
2026-12-04T10:46:44Z snapshot saved: sample.json
```
