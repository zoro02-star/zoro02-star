#!/usr/bin/env bash
set -eu
dir=$(mktemp -d)
trap 'rm -rf -- "$dir"' EXIT
bash snapshot.sh "$dir/catalog.json" printf '%s' '[1]'
if bash snapshot.sh "$dir/catalog.json" printf malformed 2>"$dir/errors"; then exit 1; fi
test "$(cat "$dir/catalog.json")" = '[1]'
test "$(grep -c 'attempt .* failed' "$dir/errors")" = 3
echo 'Verified: valid output published; failed refresh tried three times and preserved previous JSON.'
