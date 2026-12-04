# Verification · 2026-12-04

Linux sandbox; Python 3.13.18.

```text
$ python -c from catalog import Repository; assert Repository.from_record({'name':'test','html_url':'example'}).language=='Unclassified'; print('missing language: passed')
missing language: passed

$ python -c from catalog import catalog; rows=list(catalog('zoro02-star')); assert any(x.name=='zoro02-star' for x in rows); print(len(rows),'public repositories returned')
5 public repositories returned
```
