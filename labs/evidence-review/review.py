import argparse
from dataclasses import dataclass
from html import escape
import json
from pathlib import Path


@dataclass(frozen=True)
class EvidenceNote:
    summary: str
    references: tuple

    @classmethod
    def resolve(cls, lines, record):
        if not isinstance(record, dict):
            raise ValueError("Expected a note object")
        summary = record.get("summary")
        refs = record.get("citations")
        if not isinstance(summary, str) or not summary.strip():
            raise ValueError("Missing summary")
        if not isinstance(refs, list) or not refs:
            raise ValueError("Missing citations")
        for ref in refs:
            if type(ref) is not int or not 1 <= ref <= len(lines):
                raise ValueError("Invalid citation")
        return cls(summary, tuple((ref, lines[ref - 1]) for ref in refs))

    def text_lines(self):
        return [self.summary] + [f"[{ref}] {line}" for ref, line in self.references]

    def as_html(self):
        items = "".join(f"<li>[{ref}] {escape(line)}</li>" for ref, line in self.references)
        return f'<!doctype html><meta charset="utf-8"><title>Evidence note</title><p>{escape(self.summary)}</p><ul>{items}</ul>'


def review(lines, note):
    return EvidenceNote.resolve(lines, note).text_lines()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("observations", type=Path)
    parser.add_argument("note", type=Path)
    parser.add_argument("--html", action="store_true")
    args = parser.parse_args()
    lines = args.observations.read_text(encoding="utf-8").splitlines()
    record = json.loads(args.note.read_text(encoding="utf-8"))
    note = EvidenceNote.resolve(lines, record)
    if args.html:
        print(note.as_html())
    else:
        for line in note.text_lines():
            print(line)
