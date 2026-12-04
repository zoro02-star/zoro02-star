# Scheduled JSON snapshots
From this directory on Linux run `bash snapshot.sh catalog.json python3 ../repo-catalog/catalog.py zoro02-star`. Requires Bash, GNU coreutils, Python 3 and a writable output directory. Failed refreshes log to stderr. A temporary file beside the destination makes replacement atomic. Parallel successful runs are last-writer-wins.

For a daily 07:15 refresh, adapt this crontab entry to your checkout:
```cron
15 7 * * * cd /absolute/path/to/labs/scheduled-snapshot && bash snapshot.sh catalog.json python3 ../repo-catalog/catalog.py zoro02-star >> snapshot.log 2>&1
```
Cron uses the scheduler's local timezone. Run `bash verify.sh` for the deterministic failure drill. The included cron entry is an example; verification exercises the job, not an installed timer.
