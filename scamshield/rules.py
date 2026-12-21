"""Rule-based scam signals (explainable, works without any ML model)."""
import re
from urllib.parse import urlparse

URL_RE = re.compile(
    r"(https?://[^\s]+|www\.[^\s]+|\b(?:bit\.ly|tinyurl\.com|t\.co|cutt\.ly|rb\.gy)/[^\s]+)",
    re.I,
)

SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "cutt.ly", "rb.gy", "is.gd"}
SUSPICIOUS_TLDS = {"xyz", "top", "click", "live", "icu", "cc", "info", "buzz", "link", "online", "site"}

# brand keyword -> official domains. A lookalike domain containing the brand
# but NOT ending in an official domain is a strong phishing signal.
BRANDS = {
    "sbi": ["sbi.co.in", "onlinesbi.sbi", "sbi.bank.in"],
    "hdfc": ["hdfcbank.com"],
    "icici": ["icicibank.com"],
    "axis": ["axisbank.com"],
    "paytm": ["paytm.com"],
    "phonepe": ["phonepe.com"],
    "amazon": ["amazon.in", "amazon.com"],
    "flipkart": ["flipkart.com"],
    "incometax": ["incometax.gov.in"],
    "uidai": ["uidai.gov.in"],
    "irctc": ["irctc.co.in"],
    "fastag": ["npci.org.in", "netc.org.in"],
    "jio": ["jio.com"],
    "airtel": ["airtel.in"],
}

# (regex, weight, reason)
PHRASES = [
    (r"\bkyc\b.*(update|expire|block|suspend|verify)|(update|verify).*\bkyc\b", 0.35,
     "Asks you to update/verify KYC urgently (banks don't do this over SMS links)"),
    (r"\b(otp|upi pin|cvv|atm pin)\b.*\b(share|send|enter|tell|confirm)\b|\b(share|send|enter|tell|confirm)\b.*\b(otp|upi pin|cvv|atm pin)\b", 0.40,
     "Asks for OTP / PIN / CVV - never share these with anyone"),
    (r"\b(lottery|lucky draw|lucky winner|jackpot|you (have )?won|kbc|jeeta|gelicharu)\b", 0.35,
     "Prize / lottery claim - classic advance-fee scam"),
    (r"(processing|registration|delivery|claim|release) (fee|charge)|fee .*to (claim|receive|release)|pay .*(fee|charge)", 0.35,
     "Asks for an upfront fee to release money, prize or goods"),
    (r"\b(immediately|urgent|urgently|tonight|within \d+ hours?|last warning|final notice|expires? today|expire today|turant|ippude)\b", 0.15,
     "Creates artificial urgency"),
    (r"\b(blocked|suspended|disconnected|deactivated|will be cancelled|band ho jayega|block ho jayega|block avutundi|will expire)\b", 0.25,
     "Threatens to block / disconnect / cancel something"),
    (r"\b(cbi|police notice|money laundering|digital arrest|narcotics|customs)\b|\bunder arrest\b|\bface arrest\b", 0.45,
     "Impersonates police / agencies (digital arrest scam pattern)"),
    (r"work from home|part[- ]time job|daily income|earn rs\.? ?[\d,]+.*(daily|per day)|\bliking (youtube )?videos\b", 0.30,
     "Too-good-to-be-true job offer"),
    (r"double your money|guaranteed returns?|\d{3,4}% profit|crypto trading|trading signals", 0.40,
     "Guaranteed-profit investment claim"),
    (r"anydesk|teamviewer|quicksupport|remote access|share your screen", 0.45,
     "Asks for remote access to your phone/computer"),
    (r"(refund|cashback).*(upi pin|card details|click|link)|enter your upi pin", 0.35,
     "Refund/cashback bait that asks for payment details"),
    (r"sent? you rs.* by mistake|by mistake.*(return|qr|scan)|scan this qr", 0.40,
     "'Sent money by mistake' / QR scam pattern"),
    (r"\b(click|tap)\b.*\b(link|here|now)\b|\bclick (here|now)\b|link par click", 0.20,
     "Pushes you to click a link"),
    (r"join (our )?telegram|message on whatsapp|contact on whatsapp|contact officer on whatsapp", 0.20,
     "Moves the conversation to Telegram/WhatsApp"),
    (r"free (iphone|gift|trip|vacation)|gift voucher|free vacation", 0.25,
     "Free gift / voucher bait"),
]

SAFE_HINTS = ["do not share", "don't share", "never ask", "never share", "no action is needed", "stay alert"]


def extract_urls(text):
    return URL_RE.findall(text)


def _host(url):
    if not url.lower().startswith("http"):
        url = "http://" + url
    return (urlparse(url).hostname or "").lower()


def check_url(url):
    """Return (score, reasons) for a single URL."""
    host = _host(url)
    score, reasons = 0.0, []
    if not host:
        return score, reasons
    if host in SHORTENERS:
        score += 0.30
        reasons.append(f"Shortened link hides the real destination ({host})")
    tld = host.rsplit(".", 1)[-1]
    if tld in SUSPICIOUS_TLDS:
        score += 0.35
        reasons.append(f"Link uses a suspicious domain ending .{tld}")
    if re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", host):
        score += 0.40
        reasons.append("Link points to a raw IP address")
    for brand, official in BRANDS.items():
        if brand in host and not any(host == d or host.endswith("." + d) for d in official):
            score += 0.40
            reasons.append(f"Link imitates '{brand}' but is not an official {brand} domain ({host})")
            break
    if url.lower().startswith("http://"):
        score += 0.10
        reasons.append("Link is not using HTTPS")
    return score, reasons


def score(text):
    """Rule-based risk score in [0, 1] plus human-readable reasons."""
    lowered = text.lower()
    total, reasons = 0.0, []
    is_warning = any(h in lowered for h in SAFE_HINTS)
    for pattern, weight, reason in PHRASES:
        if is_warning and reason.startswith("Asks for OTP"):
            continue  # "do not share your OTP" is a warning, not a scam
        if re.search(pattern, lowered):
            total += weight
            reasons.append(reason)
    for url in extract_urls(text):
        s, r = check_url(url)
        total += s
        reasons.extend(r)
    if is_warning:
        total -= 0.40
    return max(0.0, min(1.0, total)), reasons
