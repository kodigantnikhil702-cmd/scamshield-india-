<div align="center">

# 🛡️ ScamShield India

**Paste a suspicious SMS, WhatsApp message or link - get an instant verdict and the reasons why.**

Built for Indian scams: fake KYC, UPI refund traps, KBC lottery, digital arrest, job and investment frauds.

![Python](https://img.shields.io/badge/python-3.9%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)

</div>

<!-- TODO: add demo GIF here:  ![demo](docs/demo.gif) -->
<!-- TODO: add live link:      👉 **[Try it live](https://your-app.streamlit.app)** -->

## Why this exists
Every day people in India lose money to scam messages. Most tools are closed-source or built for Western scams. ScamShield is open, explainable and tuned for Indian patterns including **Hinglish** and **Telugu-romanized** text.

## How it works
```
message ──► rule engine (KYC, OTP, urgency, fake links...) ─┐
        └─► ML model (TF-IDF + Logistic Regression)  ───────┴─► risk score + reasons
```
- **Rules** give explainable reasons ("link imitates sbi but isn't an official domain").
- **ML model** catches wording the rules miss. Both scores are blended into one verdict: `SCAM`, `SUSPICIOUS` or `LIKELY SAFE`.

## Quick start
```bash
git clone https://github.com/kodigantnikhil702-cmd/scamshield-india-.git
cd scamshield-india-
pip install -r requirements.txt
streamlit run app.py
```
Or use the command line:
```bash
python -m scamshield "Your SBI account will be blocked. Update KYC at http://sbi-kyc.xyz"
```
Use it in Python:
```python
from scamshield import analyze
print(analyze("You won Rs 25 lakh in KBC lottery, pay fee to claim"))
```

## Example output
```
Verdict : SCAM  (risk score 0.97)
 - Asks you to update/verify KYC urgently (banks don't do this over SMS links)
 - Threatens to block / disconnect / cancel something
 - Link uses a suspicious domain ending .xyz
 - Link imitates 'sbi' but is not an official sbi domain
```

## Current performance (honest numbers)
| Metric | Value |
|---|---|
| Dataset | 81 hand-written starter messages (`data/sample_messages.csv`) |
| 5-fold CV accuracy | ~89% |

This is a **starter dataset**. Accuracy will change as the dataset grows - please contribute messages (see below).

## Project structure
```
scamshield/   rules.py (rule engine) · model.py (ML) · detector.py (combines both)
data/         sample_messages.csv
tests/        pytest tests
app.py        Streamlit demo
docs/         UPDATING.md (maintainer guide)
```

## Roadmap
- [ ] Telegram bot
- [ ] Telugu / Hindi native-script support
- [ ] Browser extension for link checking
- [ ] Larger dataset and proper evaluation
- [ ] REST API

## Contributing
Contributions are very welcome - especially **new scam examples in Indian languages**. See [CONTRIBUTING.md](CONTRIBUTING.md). Look for `good first issue`.

## Disclaimer
ScamShield is an educational project and can make mistakes. Never share your OTP/PIN. Verify with your bank's official app. Report cyber fraud at **cybercrime.gov.in** or call **1930** (India).

## Author
**Mr Super**

GitHub: [@kodigantnikhil702-cmd](https://github.com/kodigantnikhil702-cmd)

## License
MIT - see [LICENSE](LICENSE).

⭐ If this project helps you, please star the repo!

