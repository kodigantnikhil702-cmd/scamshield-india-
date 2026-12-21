from scamshield import rules
from scamshield.detector import analyze


def test_fake_kyc_link_is_flagged():
    r = analyze("Your SBI account will be blocked today. Update KYC now: http://sbi-kyc-update.xyz", use_model=False)
    assert r["verdict"] == "SCAM"
    assert r["reasons"]


def test_normal_message_is_safe():
    r = analyze("Hi, are you coming to college tomorrow? Practical exam is at 10 AM", use_model=False)
    assert r["verdict"] == "LIKELY SAFE"


def test_official_domain_not_flagged_as_lookalike():
    score, reasons = rules.check_url("https://www.onlinesbi.sbi/")
    assert not any("imitates" in x for x in reasons)


def test_lookalike_domain_flagged():
    _, reasons = rules.check_url("http://hdfc-rewards.click")
    assert any("imitates" in x for x in reasons)


def test_otp_warning_message_not_scam():
    r = analyze("Your OTP for login is 483920. Do not share it with anyone.", use_model=False)
    assert r["verdict"] != "SCAM"
