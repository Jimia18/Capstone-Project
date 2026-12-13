import re

import joblib
import numpy as np
import streamlit as st
from huggingface_hub import hf_hub_download

REPO_ID = "jimiakiden/Scam-message-detector"
FILENAME = "smishing_model.joblib"
MIN_CHARS, MAX_CHARS = 10, 500
MIN_KNOWN_TERMS = 3   # fewer recognised words than this = not enough to decide

st.set_page_config(page_title="Scam SMS Checker", page_icon="📱", layout="centered")


@st.cache_resource
def load_model():
    path = hf_hub_download(repo_id=REPO_ID, filename=FILENAME)
    bundle = joblib.load(path)
    return bundle["vectorizer"], bundle["model"]


def validate(text):
    """Return an error message, or None if the input is acceptable."""
    text = text.strip()
    if not text:
        return "Please paste an SMS message to check."
    if len(text) < MIN_CHARS:
        return f"That message is too short. Please paste the full SMS (at least {MIN_CHARS} characters)."
    if len(text) > MAX_CHARS:
        return f"That message is too long for an SMS. Please paste up to {MAX_CHARS} characters."
    if len(re.findall(r"[A-Za-z]", text)) < 5:
        return "This does not look like a text message. Please paste the words of the SMS."
    return None


def predict(text, vectorizer, model):
    cleaned = re.sub(r"\d+", "", text)           # same cleaning as training
    X = vectorizer.transform([cleaned])
    prob_scam = float(model.predict_proba(X)[0, 1])

    # Words that pushed the score towards scam or legitimate
    contrib = X.multiply(model.coef_[0]).tocoo()
    names = np.array(vectorizer.get_feature_names_out())
    pairs = sorted(zip(names[contrib.col], contrib.data), key=lambda p: p[1])
    legit_words = [w for w, v in pairs if v < 0][:3]
    scam_words = [w for w, v in reversed(pairs) if v > 0][:3]
    return prob_scam, scam_words, legit_words, X.nnz


st.title("📱 Scam SMS Checker")
st.write("Paste a text message you received to see whether it looks like a scam.")

message = st.text_area("SMS message", height=150,
                       placeholder="Paste the message here...")

if st.button("Check message", type="primary", use_container_width=True):
    error = validate(message)
    if error:
        st.warning(error)
    else:
        try:
            vectorizer, model = load_model()
            prob, scam_words, legit_words, known = predict(message, vectorizer, model)
        except Exception:
            st.error("Sorry, the checker could not load. Please try again in a moment.")
            st.stop()

        if known < MIN_KNOWN_TERMS:
            st.info("🤔 **Not enough to decide.** This message has too few words the "
                    "checker recognises, so it cannot give a reliable answer. "
                    "Be careful with any link or request for money or a PIN.")
            st.stop()

        if prob >= 0.80:
            st.error(f"⚠️ **Likely a scam** ({prob:.0%} sure)")
            st.write("Do not click any link, call any number, or share your PIN, "
                     "password or card details.")
        elif prob <= 0.30:
            st.success(f"✅ **Looks legitimate** ({1 - prob:.0%} sure)")
            st.write("Even so, if the message asks for money or a PIN, "
                     "contact your bank or provider using a number you already trust.")
        else:
            st.warning(f"❓ **Not sure** ({prob:.0%} chance of scam)")
            st.write("Be careful. Check with your bank or provider before acting on it.")

        if scam_words:
            st.caption("Words that look like scams: " + ", ".join(f"`{w}`" for w in scam_words))
        if legit_words:
            st.caption("Words that look genuine: " + ", ".join(f"`{w}`" for w in legit_words))

st.divider()
st.caption(
    "This tool was trained on synthetic (generated) messages and can make mistakes. "
    "It can miss scams, especially new styles such as some loan offers. "
    "It is a warning aid, not a guarantee. Never share your PIN."
)
