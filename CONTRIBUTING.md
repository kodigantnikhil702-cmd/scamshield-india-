# Contributing to ScamShield India

Thank you for helping protect people from scams! The easiest ways to contribute:

1. **Add scam / safe messages** to `data/sample_messages.csv` (`text,label`; label is `scam` or `safe`).
   - Remove or replace real phone numbers, names, UPI IDs and account numbers with fake ones.
   - Messages in Hindi, Telugu, Tamil, Kannada, Marathi, Bengali etc. (native script or romanized) are very welcome.
2. **Add a new rule** in `scamshield/rules.py` (a regex, a weight and a plain-English reason) and a test in `tests/`.
3. **Fix bugs / improve docs.**

## Workflow
```bash
git checkout -b feat/my-change
pip install -r requirements.txt
pytest -q                      # tests must pass
python -m scamshield --train   # if you changed the dataset
git commit -m "feat: describe your change"
git push origin feat/my-change # then open a Pull Request
```
