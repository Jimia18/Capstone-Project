import re
import joblib
import streamlit as st
from huggingface_hub import hf_hub_download

# ---------------------------------------------------------
# Africa Smishing Detection System
# ---------------------------------------------------------
REPO_ID = "jimiakiden/Scam-message-detector"
MODEL_FILE = "smishing_model.joblib"
MIN_CHARS = 10
MAX_CHARS = 500
MIN_KNOWN_TERMS = 3
SCAM_THRESHOLD = 0.80
LEGIT_THRESHOLD = 0.30

st.set_page_config(
    page_title="Africa SMS Shield | Scam Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
:root { --navy:#0b1220; --panel:#111c2e; --blue:#4f8cff; --muted:#9aabc2; }
.stApp { background: radial-gradient(circle at 15% 0%, #162b4a 0, #0b1220 38%, #080e19 100%); color:#edf4ff; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.block-container { max-width:1200px; padding-top:2rem; padding-bottom:3rem; }
[data-testid="stSidebar"] { background:#0c1728; border-right:1px solid #20314b; }
.hero { padding:28px 30px; border:1px solid #263b5b; border-radius:22px; background:linear-gradient(115deg,rgba(30,58,95,.88),rgba(17,28,46,.92)); box-shadow:0 18px 55px rgba(0,0,0,.22); margin-bottom:24px; }
.eyebrow { color:#8fb8ff; text-transform:uppercase; letter-spacing:2px; font-size:11px; font-weight:800; }
.hero h1 { font-family:'Space Grotesk',sans-serif; font-size:clamp(30px,4vw,46px); line-height:1.08; margin:10px 0 8px; color:#f7faff; }
.hero p { color:#b7c7dd; font-size:15px; margin:0; max-width:720px; }
.pill { display:inline-block; border:1px solid #355783; color:#b9d3ff; background:#142b49; padding:6px 11px; border-radius:30px; font-size:11px; font-weight:700; margin-bottom:10px; }
.panel { background:rgba(17,28,46,.88); border:1px solid #263b5b; border-radius:18px; padding:22px; }
.metric { background:#111c2e; border:1px solid #263b5b; border-radius:15px; padding:15px 17px; }
.metric-label { color:#9aabc2; font-size:12px; font-weight:700; text-transform:uppercase; letter-spacing:1px; }
.metric-value { color:#f4f8ff; font-family:'Space Grotesk',sans-serif; font-size:22px; font-weight:700; margin-top:5px; }
.small-muted { color:#9aabc2; font-size:13px; }
.result { padding:20px; border-radius:16px; margin-top:16px; border:1px solid; }
.result-danger { background:rgba(127,29,29,.22); border-color:#a83d4a; }
.result-safe { background:rgba(20,83,55,.22); border-color:#25865c; }
.result-review { background:rgba(120,75,20,.22); border-color:#a97932; }
.result h3 { margin:0 0 6px; font-family:'Space Grotesk',sans-serif; }
.stTextArea textarea { background:#0b1627 !important; color:#f1f6ff !important; border:1px solid #344967 !important; border-radius:13px !important; }
.stTextArea textarea:focus { border-color:#4f8cff !important; box-shadow:0 0 0 1px #4f8cff !important; }
.stButton>button { border-radius:12px; min-height:46px; font-weight:800; border:1px solid #4f8cff; background:linear-gradient(90deg,#3478ee,#5b9bff); color:white; }
.stButton>button:hover { border-color:#8db8ff; background:linear-gradient(90deg,#2867d5,#4f8cff); color:white; }
hr { border-color:#263b5b; }
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

@st.cache_resource(show_spinner="Connecting to the Hugging Face model...")
def load_model():
    path = hf_hub_download(repo_id=REPO_ID, filename=MODEL_FILE, repo_type="model")
    bundle = joblib.load(path)
    return bundle["vectorizer"], bundle["model"]

def validate_message(message):
    message = message.strip()
    if not message:
        return "Paste an SMS message to begin."
    if len(message) < MIN_CHARS:
        return f"Please enter the full message (at least {MIN_CHARS} characters)."
    if len(message) > MAX_CHARS:
        return f"This checker accepts messages up to {MAX_CHARS} characters."
    if len(re.findall(r"[A-Za-z]", message)) < 5:
        return "Please include the words in the SMS message."
    return None

def analyse_message(message):
    vectorizer, model = load_model()
    cleaned = re.sub(r"\d+", "", message)
    features = vectorizer.transform([cleaned])
    if features.nnz < MIN_KNOWN_TERMS:
        return None, "There is not enough familiar message content for a useful estimate. Treat it cautiously."
    probability = float(model.predict_proba(features)[0, 1])
    return probability, None

# Sidebar
with st.sidebar:
    st.markdown("## 🛡️ Africa SMS Shield")
    st.markdown("<p class='small-muted'>A research prototype for identifying potentially fraudulent SMS messages.</p>", unsafe_allow_html=True)
    st.divider()
    st.markdown("**How to use**")
    st.markdown("1. Copy the SMS you received.\n2. Paste it into the checker.\n3. Select **Analyse message**.\n4. Read the result and safety advice.")
    st.divider()
    st.markdown("**Detection guide**")
    st.markdown("🔴 High scam likelihood\n\n🟠 Uncertain — verify first\n\n🟢 Lower scam likelihood")
    st.divider()
    st.caption("Research prototype • NLP • TF-IDF + Logistic Regression")

# Hero header
st.markdown("""
<div class="hero">
  <div class="pill">🛡️ DIGITAL SAFETY • NLP-POWERED</div>
  <div class="eyebrow">AFRICA SMS SHIELD</div>
  <h1>Think before you<br>tap that message.</h1>
  <p>Check suspicious mobile money and banking SMS messages for scam-like patterns. Paste a message below to receive an estimated risk assessment.</p>
</div>
""", unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)
for col, label, value in [
    (m1, "INPUT", "SMS message only"),
    (m2, "AI METHOD", "TF-IDF + Logistic Regression"),
    (m3, "PURPOSE", "Scam awareness"),
]:
    with col:
        st.markdown(f"<div class='metric'><div class='metric-label'>{label}</div><div class='metric-value'>{value}</div></div>", unsafe_allow_html=True)

st.write("")
left, right = st.columns([1.25, .75], gap="large")
with left:
    st.markdown("### 🔍 Analyse an SMS")
    st.markdown("<p class='small-muted'>Paste the message exactly as you received it. Avoid adding your own explanation.</p>", unsafe_allow_html=True)
    message = st.text_area("SMS message", height=190, max_chars=MAX_CHARS, placeholder="Example: Your mobile money account has been suspended. Verify now using this link...")
    st.caption(f"{len(message)} / {MAX_CHARS} characters")
    c1, c2 = st.columns([3, 1])
    with c1:
        analyse = st.button("🛡️  Analyse message", type="primary", use_container_width=True)
    with c2:
        clear = st.button("Clear", use_container_width=True)
    if clear:
        st.rerun()
    if analyse:
        error = validate_message(message)
        if error:
            st.warning(error)
        else:
            try:
                with st.spinner("Analysing message patterns..."):
                    probability, note = analyse_message(message)
                if note:
                    st.info(note)
                else:
                    st.markdown("### Assessment")
                    st.progress(probability, text=f"Estimated scam likelihood: {probability:.1%}")
                    if probability >= SCAM_THRESHOLD:
                        st.markdown(f"<div class='result result-danger'><h3>🚨 High scam likelihood</h3><b>{probability:.1%} estimated scam probability</b><p>Do not click links, send money, or share your PIN, password or OTP. Contact your bank or mobile money provider using an official channel.</p></div>", unsafe_allow_html=True)
                    elif probability <= LEGIT_THRESHOLD:
                        st.markdown(f"<div class='result result-safe'><h3>🟢 Lower scam likelihood</h3><b>{1-probability:.1%} estimated legitimate-class confidence</b><p>This message resembles legitimate examples in the training data. Still verify unexpected requests independently.</p></div>", unsafe_allow_html=True)
                    else:
                        st.markdown(f"<div class='result result-review'><h3>⚠️ Uncertain — verify first</h3><b>{probability:.1%} estimated scam probability</b><p>The model is not sufficiently confident. Do not act on payment or account instructions until you verify them through an official channel.</p></div>", unsafe_allow_html=True)
            except Exception:
                st.error("The model could not be loaded or used. Check the Hugging Face repository and deployment logs.")

with right:
    st.markdown("### 🚩 Common warning signs")
    st.markdown("<div class='panel'><p>🔗 <b>Unexpected links</b><br><span class='small-muted'>A message asks you to open an unfamiliar website.</span></p><hr><p>🔐 <b>Requests for secret details</b><br><span class='small-muted'>Someone asks for your PIN, password or OTP.</span></p><hr><p>⏳ <b>Urgent threats</b><br><span class='small-muted'>You are pressured to act immediately or risk losing access.</span></p><hr><p>🎁 <b>Surprise rewards</b><br><span class='small-muted'>You are told you won money or a prize you did not enter.</span></p></div>", unsafe_allow_html=True)
    st.write("")
    st.markdown("### 💡 Stay protected")
    st.info("Your bank or mobile money provider should never need you to disclose your PIN or OTP in an SMS reply or through an unfamiliar link.")

st.divider()
with st.expander("About this project and its limitations"):
    st.write("Africa SMS Shield is an academic NLP research prototype. It uses a TF-IDF vectorizer and Logistic Regression classifier trained on the Africa-Smishing dataset.")
    st.warning("The training dataset contains synthetic messages. Results may not reflect real-world SMS scams, local language variations, or every mobile money and banking provider. The model can make mistakes and must not be treated as proof that a message is safe or fraudulent.")
    st.write("Do not enter real PINs, passwords, OTPs, account numbers or other private information into this demonstration.")

st.markdown("<p class='small-muted' style='text-align:center;margin-top:20px'>AFRICA SMS SHIELD • Academic project • Built for safer digital awareness</p>", unsafe_allow_html=True)
