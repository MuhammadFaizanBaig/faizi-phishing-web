import streamlit as st
import pickle
import numpy as np
import pandas as pd

# --- PAGE CONFIG ---
st.set_page_config(page_title="Fraud Detector Pro 2.0", page_icon="💳")

# --- LOAD MODEL & SCALER ---
@st.cache_resource
def load_assets():
    model = pickle.load(open('fraud_model_v2.pkl', 'rb'))
    scaler = pickle.load(open('scaler_v2.pkl', 'rb'))
    return model, scaler

model, scaler = load_assets()

# --- HEADER ---
st.title("🛡️ Credit Card Fraud Detection")
st.write("Real-time AI Fraud Detection System (Powered by Random Forest & SMOTE)")
st.divider()

# --- INPUT FIELDS ---
col1, col2 = st.columns(2)

with col1:
    amt = st.number_input("Transaction Amount ($)", min_value=0.0, value=100.0)
    gender = st.selectbox("Gender", ["Female", "Male"])
    category = st.selectbox("Shopping Category", [
        "entertainment", "food_dining", "gas_transport", "grocery_net", 
        "grocery_pos", "health_fitness", "home", "kids_pets", 
        "misc_net", "misc_pos", "personal_care", "shopping_net", 
        "shopping_pos", "travel"
    ])
    city_pop = st.number_input("City Population", min_value=1, value=5000)

with col2:
    lat = st.number_input("Your Latitude", value=34.0, format="%.4f")
    long = st.number_input("Your Longitude", value=-118.0, format="%.4f")
    m_lat = st.number_input("Merchant Latitude", value=34.1, format="%.4f")
    m_long = st.number_input("Merchant Longitude", value=-118.1, format="%.4f")

st.divider()

# --- PREDICTION LOGIC ---
if st.button("Analyze Transaction Risk", use_container_width=True):
    
    # 1. Base Dictionary (Notebook ke EXACT sequence ke mutabik)
    # Order: amt -> gender -> lat -> long -> city_pop -> merch_lat -> merch_long
    input_dict = {
        'amt': amt,
        'gender': 0 if gender == "Female" else 1,
        'lat': lat,
        'long': long,
        'city_pop': city_pop,
        'merch_lat': m_lat,
        'merch_long': m_long
    }
    
    # 2. One-Hot Encoding Columns (drop_first=True ke mutabik alphabetical order)
    all_categories = [
        "entertainment", "food_dining", "gas_transport", "grocery_net", 
        "grocery_pos", "health_fitness", "home", "kids_pets", 
        "misc_net", "misc_pos", "personal_care", "shopping_net", 
        "shopping_pos", "travel"
    ]
    
    # Alphabetical list se columns add karte hain taakay sequence 100% Notebook jaisa ho
    sorted_categories = sorted(all_categories)
    
    for cat in sorted_categories: 
        if cat == "entertainment": # Kyunke ye drop_first=True ki wajah se drop ho gayi thi
            continue
        col_name = f"category_{cat}"
        input_dict[col_name] = 1 if category == cat else 0
        
    # DataFrame mein convert karte hain taakay model ko sahi format mile
    input_df = pd.DataFrame([input_dict])
    
    # 3. Scaling
    input_scaled = scaler.transform(input_df)
    
    # 4. Predict
    prediction = model.predict(input_scaled)
    probability = model.predict_proba(input_scaled)
    
    fraud_chance = probability[0][1] * 100
    safe_chance = probability[0][0] * 100

    # 5. Display Results
    if prediction[0] == 1:
        st.error(f"🚨 **FRAUD DETECTED!**")
        st.write(f"Model is **{fraud_chance:.2f}%** sure this transaction is fraudulent.")
        st.warning("Action Required: Block this transaction immediately.")
    else:
        st.success(f"✅ **TRANSACTION SAFE**")
        st.write(f"Model is **{safe_chance:.2f}%** sure this transaction is normal.")

st.caption("Model Version: 2.0 | Columns Sequence Fixed")