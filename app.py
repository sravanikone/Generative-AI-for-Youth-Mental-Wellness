import streamlit as st

st.title("🌱 Generative AI for Youth Mental Wellness")

# Mood Check-In
mood = st.radio("How are you feeling today?", ["😊 Happy", "😞 Sad", "😰 Anxious", "😡 Stressed"])

if mood:
    if "Happy" in mood:
        st.success("That’s great! ✨ Here's a journaling prompt: *What made you smile today?*")
    elif "Sad" in mood:
        st.info("It’s okay to feel sad 💙 Try writing your feelings down or listening to calming music.")
    elif "Anxious" in mood:
        st.warning("Take a deep breath 🌬️. Try: Inhale 4 sec, Hold 4 sec, Exhale 4 sec.")
    elif "Stressed" in mood:
        st.error("Stress can be tough 💭 Maybe take a short walk or practice 5 minutes of mindfulness.")

# Simple Chatbot
st.subheader("🧠 Chat with AI")
user_input = st.text_input("You:")
if user_input:
    st.write("🤖 AI: I hear you. Stay strong 💪 You’re not alone.")
