"""Streamlit web demo:  streamlit run app.py"""
import streamlit as st

from scamshield import analyze

st.set_page_config(page_title="ScamShield India", page_icon="🛡️")
st.title("🛡️ ScamShield India")
st.caption("Paste an SMS / WhatsApp message / link and check if it looks like a scam.")

EXAMPLES = {
    "— pick an example —": "",
    "Fake KYC": "Dear customer your SBI account will be blocked today. Update KYC now: http://sbi-kyc-update.xyz/login",
    "Digital arrest": "This is CBI. A parcel in your name contains illegal items. You are under digital arrest, join video call now",
    "Job scam": "Part time job: earn Rs 5000 daily from home by liking YouTube videos. Message on WhatsApp now",
    "Normal message": "Hi, are you coming to college tomorrow? Practical exam is at 10 AM",
}
choice = st.selectbox("Try an example", list(EXAMPLES))
text = st.text_area("Message", value=EXAMPLES[choice], height=150)

if st.button("Check message", type="primary") and text.strip():
    r = analyze(text)
    icon = {"SCAM": "🚨", "SUSPICIOUS": "⚠️", "LIKELY SAFE": "✅"}[r["verdict"]]
    st.subheader(f"{icon} {r['verdict']}")
    st.progress(min(1.0, r["score"]), text=f"Risk score: {r['score']:.0%}")
    if r["reasons"]:
        st.markdown("**Why:**")
        for reason in r["reasons"]:
            st.markdown(f"- {reason}")
    st.info("Never share OTP/PIN. Report cyber fraud at cybercrime.gov.in or call 1930 (India).")

st.divider()
st.caption("Demo only - not a guarantee. Always verify with your bank/official app.")
