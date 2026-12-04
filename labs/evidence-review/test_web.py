import unittest
from html.parser import HTMLParser
from review import EvidenceNote

class TextParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.text = []
    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
    def handle_data(self, data):
        self.text.append(data)

class BrowserReview(unittest.TestCase):
    def test_observations_and_summary_stay_text(self):
        note = EvidenceNote.resolve(["<b>sample</b>"], {"summary":"A & B <i>note</i>", "citations":[1]})
        parser = TextParser()
        parser.feed(note.as_html())
        self.assertNotIn("b", parser.tags)
        self.assertNotIn("i", parser.tags)
        self.assertIn("A & B <i>note</i>", parser.text)
        self.assertIn("[1] <b>sample</b>", parser.text)
