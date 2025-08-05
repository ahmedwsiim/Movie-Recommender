import streamlit as st
import requests

# --- Streamlit page config ---
st.set_page_config(page_title="Movie Recommender", page_icon="🎬", layout="centered")

# --- API URL (backend service from docker-compose) ---
API_URL = "http://backend:8000"

# --- Header ---
st.markdown("<h1 style='text-align: center;'>🎬 Movie Recommender App</h1>", unsafe_allow_html=True)
st.write("Get instant movie recommendations based on your favorite film 🍿")

# --- Input Section ---
st.markdown("### 🔍 Search for a Movie")
movie = st.text_input("Enter a movie name:", "Inception")

# --- Recommendation Button ---
if st.button("✨ Get Recommendations"):
    try:
        with st.spinner("Fetching recommendations... 🎥"):
            response = requests.get(f"{API_URL}/recommend", params={"movie": movie}, timeout=5)
            if response.status_code == 200:
                data = response.json()
                recs = data.get("recommendations", [])
            else:
                st.error("❌ Failed to fetch recommendations")
                recs = []
        
        # --- Show results ---
        st.markdown("### 🎯 Recommended Movies")
        if recs:
            cols = st.columns(len(recs))
            for col, rec in zip(cols, recs):
                with col:
                    st.markdown(
                        f"""
                        <div style="padding:15px; border-radius:12px; background-color:#f5f5f5; text-align:center; box-shadow: 2px 2px 10px rgba(0,0,0,0.1);">
                            <h3 style="color:#2E86C1;">{rec}</h3>
                            <p>🎥 A must-watch!</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
        else:
            st.warning("No recommendations found. Try another movie 🎬")

    except Exception as e:
        st.error(f"⚠️ Error: {e}")

# --- Footer ---
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align: center; color: gray;'>Built with ❤️ by @ahmedwsiim</p>",
    unsafe_allow_html=True
)
