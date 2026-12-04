# Review a generated incident note
Use the prompt: Summarize the observations, label uncertainty and cite numbered lines. Save a JSON object with summary and citations. Run python review.py observations.txt note.json. Review printed lines manually: the checker confirms references exist, not factual entailment. The example is synthetic. No live model call is required.

## Browser view
Run python review.py observations.txt note.json --html > note.html, then open the saved page. See SECURITY-REVIEW.md.
