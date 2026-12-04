import unittest
from review import review

class ReviewTest(unittest.TestCase):
    def test_invalid_references(self):
        for refs in ([True], [0], [2], []):
            with self.subTest(refs=refs), self.assertRaises(ValueError):
                review(["Fact"], {"summary":"Note","citations":refs})
