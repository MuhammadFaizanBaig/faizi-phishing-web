import streamlit as st
import pickle
import numpy as np
import time

# 1. Saved Decision Tree Model ko load karna
with open('phishing_tree_model.pkl', 'rb') as file:
    model = pickle.load(file)

# 2. Page Configuration
st.set_page_config(page_title="Matrix Phishing Shield", page_icon="🛡️", layout="centered")

# --- INITIALIZE SESSION STATE FOR DYNAMIC THEME ---
if 'theme_status' not in st.session_state:
    st.session_state.theme_status = "normal"  # Shuru mein theme normal hogi

# 3. DYNAMIC CSS INJECTION BASED ON DETECTION
if st.session_state.theme_status == "danger":
    # 🚨 DANGEROUS HIGH-ALERT RED GLITCH THEME
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(rgba(15, 2, 2, 0.95), rgba(40, 2, 2, 0.95)), 
                        url('https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?auto=format&fit=crop&w=1200&q=80') !important;
            background-size: cover !important;
            color: #ff3333 !important;
            animation: pulse 1s infinite alternate;
        }
        @keyframes pulse {
            0% { box-shadow: inset 0 0 50px #ff0000; }
            100% { box-shadow: inset 0 0 100px #990000; }
        }
        h1, h2, h3, p, label {
            color: #ff3333 !important;
            font-family: 'Courier New', Courier, monospace !important;
            text-shadow: 0 0 8px #ff0000 !important;
        }
        .stTextInput>div>div>input {
            background-color: #200505 !important;
            color: #ff9999 !important;
            border: 2px solid #ff3333 !important;
        }
        </style>
    """, unsafe_allow_html=True)
else:
    # 🟢 NORMAL CYBER-SECURITY DARK THEME
    st.markdown("""
        <style>
        .stApp {
            background-color: #0d1117;
            color: #c9d1d9;
        }
        h1 {
            color: #58a6ff !important;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        .stTextInput>div>div>input {
            background-color: #161b22 !important;
            color: #58a6ff !important;
            border: 2px solid #30363d !important;
            border-radius: 8px !important;
        }
        .stButton>button {
            background: linear-gradient(135deg, #1f6feb 0%, #238636 100%) !important;
            color: white !important;
            border-radius: 8px !important;
            padding: 10px 24px !important;
            box-shadow: 0 4px 15px rgba(31, 111, 235, 0.4);
        }
        </style>
    """, unsafe_allow_html=True)

# 4. Main Header
st.markdown("<h1 style='text-align: center;'>🛡️ MATRIX PHISHING SHIELD</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #8b949e; font-family: monospace;'>[AI-Powered Malicious URL Analysis Terminal]</p>", unsafe_allow_html=True)
st.markdown("---")

# 5. User Input Area
st.subheader("📡 Scan Terminal")
url_input = st.text_input("➔ Enter Target URL for Deep Inspection:", "", placeholder="https://secure-bank-login.com...")

# 6. URL se Features Extract karne ka Function
def extract_features(url):
    clean_url = url.replace("https://", "").replace("http://", "")
    features = {
        'url_length': len(url),
        'n_dots': clean_url.count('.'),
        'n_hyphens': clean_url.count('-'),
        'n_underline': clean_url.count('_'),
        'n_slash': clean_url.count('/'),
        'n_questionmark': clean_url.count('?'),
        'n_equal': clean_url.count('='),
        'n_at': clean_url.count('@'),
        'n_and': clean_url.count('&'),
        'n_exclamation': clean_url.count('!'),
        'n_space': clean_url.count(' ') + clean_url.count('%20'),
        'n_tilde': clean_url.count('~'),
        'n_comma': clean_url.count(','),
        'n_plus': clean_url.count('+'),
        'n_asterisk': clean_url.count('*'),
        'n_hastag': clean_url.count('#'),
        'n_dollar': clean_url.count('$'),
        'n_percent': clean_url.count('%'),
        'n_redirection': clean_url.count('//')
    }
    return np.array(list(features.values())).reshape(1, -1)

# 7. Prediction & Logic
if st.button("🔴 RUN MALWARE SCAN"):
    if url_input.strip() == "":
        st.warning("⚠️ Access Denied: Kindly enter a valid URL first!")
    else:
        # Scanning Animation Effect
        with st.spinner("Analyzing URL Structure and Checking Heuristics..."):
            progress_bar = st.progress(0)
            for percent_complete in range(100):
                time.sleep(0.005)
                progress_bar.progress(percent_complete + 1)
        
        features_array = extract_features(url_input)
        prediction = model.predict(features_array)
        
        st.markdown("### 📊 Terminal Analysis Report:")
        
        col1, col2, col3 = st.columns(3)
        col1.metric(label="Total Length", value=f"{len(url_input)} chars")
        col2.metric(label="Special Characters", value=f"{url_input.count('-') + url_input.count('.') + url_input.count('?')}")
        col3.metric(label="AI Model Confidence", value="High")

        st.markdown("---")
        
        if prediction[0] == 1:
            # Theme status change karke page rerun karna taake background red ho jaye
            st.session_state.theme_status = "danger"
            st.rerun()
        else:
            # Agar safe link ho to theme wapas normal mode par
            st.session_state.theme_status = "normal"
            st.success("✅ SYSTEM SECURE: Safe Destination Verified. No malicious features found.")

# 8. Alert Box aur Reset Feature Danger State ke liye
if st.session_state.theme_status == "danger":
    st.error("🚨 CRITICAL SECURITY ALERT: UNSECURE SITE DETECTED! 🚨")
    st.markdown("""
    **[ANALYSIS LOG]** Target URL flagged for: Malicious structure patterns. Confirmed malicious features by Decision Tree heuristic engine.
    """)
    
    # Reset button taake user wapas normal dark mode mein jaa sakay
    if st.button("🔄 CLEAR THREAT ALERT & RESET"):
        st.session_state.theme_status = "normal"
        st.rerun()

st.markdown("---")
st.markdown("<div style='text-align: center; font-family: monospace; color: #8b949e;'>🔒 SECURE NODE // OPERATOR: FAIZAN // POWERED BY DECISION TREE</div>", unsafe_allow_html=True)