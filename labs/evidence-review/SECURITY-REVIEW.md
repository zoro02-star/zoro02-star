# Browser output boundary and refactor review
Before: [67679d3e](https://github.com/zoro02-star/zoro02-star/blob/67679d3efd6471af571718625bfe315aa76b8660/labs/evidence-review/review.py) resolved citations in a standalone function for terminal output. It did not promise HTML safety. At the new browser boundary raw summaries and observation lines must never become markup. This defensive review found both fields need context-specific escaping. EvidenceNote now validates and resolves references once, then renders either plain text or escaped HTML. The old review function remains compatible.

Test protocol: run python -m unittest -v; compare the default CLI output against the baseline; open note.html and inspect the static document. The parser test independently checks the element names and the recovered text. The normal fixture gave identical text before/after, and the generated HTML contained no active content. No exploit or external target was used.

Verification on 2026-12-04:
```
test_invalid_references (test_review.ReviewTest.test_invalid_references) ... ok
test_observations_and_summary_stay_text (test_web.BrowserReview.test_observations_and_summary_stay_text) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
```
