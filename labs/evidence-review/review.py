import json
import sys
from pathlib import Path

def review(lines, note):
    summary = note["summary"]
    refs = note["citations"]
    if not isinstance(summary, str) or not summary.strip():
        raise ValueError("Missing summary")
    if not isinstance(refs, list) or not refs:
        raise ValueError("Missing citations")
    for ref in refs:
        if type(ref) is not int or not 1 <= ref <= len(lines):
            raise ValueError("Invalid citation")
    return [summary] + [f"[{ref}] {lines[ref-1]}" for ref in refs]

if __name__ == "__main__":
    observations = Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
    note = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    for line in review(observations, note):
        print(line)
