#!/usr/bin/env bash
# Run a JSON-producing command; publish only a validated snapshot.
set -eu
if (( $# < 2 )); then echo "usage: bash snapshot.sh OUTPUT COMMAND [ARG ...]" >&2; exit 2; fi
dest=$1
shift
tmp=$(mktemp -- "${dest}.XXXXXX")
trap 'rm -f -- "$tmp"' EXIT
for attempt in 1 2 3; do
    if "$@" > "$tmp" && python3 -m json.tool "$tmp" >/dev/null; then
        mv -- "$tmp" "$dest"
        echo "$(date -u +%FT%TZ) snapshot saved: $dest"
        exit 0
    fi
    echo "$(date -u +%FT%TZ) attempt $attempt failed" >&2
    if (( attempt < 3 )); then sleep "$attempt"; fi
done
exit 1
