import streamlit as st
import numpy as np
import joblib
import os

# 1. Page Configuration
st.set_page_config(page_title="Customer Segmentation App", page_icon="🛍️", layout="centered")

st.title("🛍️ Customer Segmentation App")
st.write("Enter annual income and spending score below to classify the customer segment.")
st.markdown("---")

# 2. Load Saved Model and Scaler using joblib
@st.cache_resource
def load_artifacts():
    model_path = os.path.join('Model', 'kmeans_model.pkl')
    scaler_path = os.path.join('Model', 'scaler.pkl')
    
    model = joblib.load(model_path)
    scaler = joblib.load(scaler_path)
        
    return model, scaler

try:
    kmeans, scaler = load_artifacts()
except Exception as e:
    st.error(f"Error loading model files: {e}. Please check your 'Model' folder.")

# 3. Main Screen Inputs (2 Columns for Clean Layout)
st.subheader("📊 Customer Details")
col1, col2 = st.columns(2)

with col1:
    income = st.number_input("Annual Income (k$)", min_value=1, max_value=200, value=50, step=1)

with col2:
    spending = st.number_input("Spending Score (1-100)", min_value=1, max_value=100, value=50, step=1)

st.write("") # Blank space for layout spacing

# 4. Cluster Business Name Mapping
segment_info = {
    0: {
        "title": "Standard Spenders (Average Income, Average Spending)",
        "desc": "Regular shoppers with moderate earning and balanced spending habits."
    },
    1: {
        "title": "VIP / Target Customers (High Income, High Spending) 🌟",
        "desc": "High earners who spend heavily. Prime targets for luxury offers and loyalty programs."
    },
    2: {
        "title": "Careless Spenders (Low Income, High Spending) ⚠️",
        "desc": "Low earners with high spending scores. Responsive to flash sales and impulse purchases."
    },
    3: {
        "title": "Careful / Savers (High Income, Low Spending) 💰",
        "desc": "High earners who spend conservatively. Target them with value deals and premium offers."
    },
    4: {
        "title": "Sensible / Frugal (Low Income, Low Spending) 🛡️",
        "desc": "Budget-conscious shoppers with low spending and low income."
    }
}

# 5. Prediction Button & Result Display
if st.button("Classify Customer Segment", use_container_width=True):
    # Scale input
    user_input = np.array([[income, spending]])
    scaled_input = scaler.transform(user_input)
    
    # Predict Cluster
    cluster_id = int(kmeans.predict(scaled_input)[0])
    details = segment_info.get(cluster_id, {"title": f"Cluster {cluster_id}", "desc": ""})
    
    # Output Display
    st.markdown("---")
    st.success(f"**Assigned Persona:** {details['title']}")
    st.info(f"**Business Insight:** {details['desc']}")