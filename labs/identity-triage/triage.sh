#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
file=${1:-events.csv}
test -r "$file"
awk -F, '
NR == 1 { if ($0 != "time,host,event,user,source") exit 2; next }
NF != 5 { print "Invalid event at line " NR > "/dev/stderr"; exit 2 }
{ print $1, $2, $4, $5, ($3 in meaning ? meaning[$3] : "unclassified") }
BEGIN { meaning["4625"]="logon failed"; meaning["4624"]="logon succeeded"; meaning["4728"]="global security group membership changed" }
' "$file"
