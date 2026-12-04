# Verification · 2026-12-04

Linux sandbox; Python 3.13.18.

```text
$ python -c from pathlib import Path; log=Path('audit.txt').read_text(); assert 'Minimum password length: 7' in log and 'Minimum password length: 14' in log and 'listmembers CaseReview\ncase-reader' in log; print('policy and membership read-backs present')
policy and membership read-backs present
```
