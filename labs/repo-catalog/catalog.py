"""Print a JSON directory of a user's public GitHub repositories."""
import json
import re
import sys
from dataclasses import asdict, dataclass
from urllib.request import urlopen

@dataclass(frozen=True)
class Repository:
    name: str
    language: str
    link: str

    @classmethod
    def from_record(cls, row):
        return cls(row["name"], row.get("language") or "Unclassified", row["html_url"])

def catalog(owner):
    if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", owner):
        raise ValueError("Invalid account name")
    page = 1
    while True:
        with urlopen(f"https://api.github.com/users/{owner}/repos?per_page=100&page={page}", timeout=12) as stream:
            records = json.load(stream)
        for row in records:
            yield Repository.from_record(row)
        if len(records) < 100:
            return
        page += 1

if __name__ == "__main__":
    print(json.dumps([asdict(repo) for repo in catalog(sys.argv[1])], indent=2))
