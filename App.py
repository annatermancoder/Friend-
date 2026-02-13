import streamlit as st
import pandas as pd
import datetime
import random

# Appearance
st.set_page_config(page_title="Gentle Coach", page_icon="🌿", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #fcfdf9; }
    .main-card { background: white; padding: 20px; border-radius: 15px; border: 1px solid #e6e9ef; }
    h1 { color: #4a6741; font-family: 'Helvetica'; }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR: The Connection ---
with st.sidebar:
    st.header("From Dad ❤️")
    st.info("Remember: One step at a time is still moving forward. I'm proud of you.")
    if st.button("Emergency: Call Dad"):
        st.write("📞 Dialing...") # Note: On mobile, you can use a link tel:
    
# --- MAIN UI ---
st.title("Gentle Coach 🌿")
today = datetime.date.today().strftime("%B %d, %Y")
st.caption(f"Today is {today}")

# 1. Advanced Check-in
with st.container():
    st.subheader("How does your heart feel right now?")
    vibe = st.selectbox("Current Vibe:", ["Heavy", "Restless", "Quiet", "Doing Okay"])
    energy = st.slider("Energy Level", 0, 10, 5)

# 2. Tailored Missions
missions = {
    "Heavy": ["Put on your favorite socks.", "Listen to one song with your eyes closed.", "Step onto the balcony/porch for 3 breaths."],
    "Restless": ["5-4-3-2-1: Name 5 things you see.", "Draw a circle and fill it with dots.", "Cold water on your face for 5 seconds."],
    "Quiet": ["Read one page of a book.", "Text Dad a '🌱' if you want a check-in later.", "Drink a full glass of water."],
    "Doing Okay": ["Stretch for 5 minutes.", "Write down one tiny win.", "Go for a 10-minute walk."]
}

if st.button("Get My Mission"):
    st.success(f"**Try this:** {random.choice(missions[vibe])}")
    st.balloons()

# 3. Reflection Log
st.divider()
st.subheader("The 'Tiny Win' Log")
win = st.text_input("What's one thing you did today? (Even if it was just waking up)")
if st.button("Save Win"):
    st.toast("Win recorded. You're doing great.")
    # In a more advanced version, we would save this to a database
