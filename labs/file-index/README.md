# Evidence retrieval drill
Paths follow labs/<project>/<artifact>; the manifest records skill, path, source commit and content digest. From the repo root at this snapshot run python labs/file-index/verify.py . labs/file-index/manifest.json. Look up a skill, open its path, and compare its digest. After intentional edits, retain the old commit as evidence before updating the index.

Verification on 2026-12-04:
```
OK Networking: labs/systems-verification/trace.txt
OK Directory policy: labs/directory-policy/audit.txt
OK Prompt engineering: labs/prompt-bench/results.jsonl
OK Secure output: labs/evidence-review/SECURITY-REVIEW.md
Modified-copy test: [1;35mValueError[0m: [35mChanged file: labs/evidence-review/SECURITY-REVIEW.md[0m
```