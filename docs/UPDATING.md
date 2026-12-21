# How to update this repo in the future

## 0. One-time setup (first upload to GitHub)
1. Create an empty repo on github.com named `scamshield-india` (no README, no license).
2. In this folder run:
```bash
git init
git add .
git commit -m "feat: initial release v0.1.0"
git branch -M main
git remote add origin https://github.com/<your-username>/scamshield-india.git
git push -u origin main
```
3. On GitHub: add the description, website (your Streamlit link) and topics
   (`scam-detection`, `machine-learning`, `nlp`, `cybersecurity`, `india`, `python`, `streamlit`).

## 1. Everyday update loop
```bash
git pull                      # get the latest
# ...edit code / data...
pytest -q                     # make sure tests pass
git add .
git commit -m "feat: add Tamil scam examples"
git push
```
Commit message prefixes: `feat:` new feature, `fix:` bug fix, `data:` dataset change, `docs:` README/docs, `test:` tests.

## 2. Adding more data (the best way to improve accuracy)
1. Append rows to `data/sample_messages.csv` (`text,label`).
2. Retrain and check accuracy: `python -m scamshield --train`
3. Update the accuracy number in README, then commit with `data: add N new messages`.

## 3. Adding a new scam rule
1. Add `(regex, weight, "reason")` to `PHRASES` in `scamshield/rules.py`.
2. Add a test in `tests/test_detector.py`, run `pytest -q`.

## 4. Releasing a new version
1. Update the version in `scamshield/__init__.py` and add an entry to `CHANGELOG.md`.
2. ```bash
   git commit -am "chore: release v0.2.0"
   git tag v0.2.0
   git push && git push --tags
   ```
3. GitHub -> Releases -> "Draft a new release" -> choose the tag -> publish.
   Each release shows up in followers' feeds, which helps get new stars.

## 5. Keeping the repo growing
- Commit something small every week (a few new messages, a new rule, a README fix).
- Reply to issues and PRs within a day or two; label easy ones `good first issue`.
- Post each release (with a demo GIF) on LinkedIn / Reddit / X.
- Keep the Streamlit demo link alive.

## Roadmap ideas
- [ ] Telegram bot (forward a message, get a verdict)
- [ ] Telugu / Hindi native-script support
- [ ] Browser extension for link checking
- [ ] Larger public dataset + proper evaluation
- [ ] REST API (FastAPI)
