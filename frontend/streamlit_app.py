import streamlit as st
import requests

# -----------------------------------
# Page Configuration
# -----------------------------------
st.set_page_config(
    page_title="Healthcare Chatbot",
    page_icon="🩺",
    layout="centered"
)

# -----------------------------------
# Custom Styling
# -----------------------------------
st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #0b1120;
    color: #e2e8f0;
}

/* Main Title */
.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #f8fafc;
    margin-bottom: 5px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #94a3b8;
    margin-bottom: 25px;
    font-size: 16px;
}

/* Chat Input Container */
.stChatInputContainer {
    background-color: #111827;
    border-top: 1px solid #1e293b;
}

/* Chat Input Box */
textarea {
    background-color: #1e293b !important;
    color: white !important;
    border-radius: 10px !important;
}

/* User Avatar */
[data-testid="stChatMessageAvatarUser"] {
    background-color: #0f766e !important;
}

/* Assistant Avatar */
[data-testid="stChatMessageAvatarAssistant"] {
    background-color: #334155 !important;
}

/* Expander */
.streamlit-expanderHeader {
    color: #cbd5e1 !important;
}

/* Divider */
hr {
    border-color: #1e293b;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# Title
# -----------------------------------
st.markdown(
    '<div class="title">🩺 Healthcare Support Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-powered intent-based healthcare assistant</div>',
    unsafe_allow_html=True
)

# -----------------------------------
# Chat History
# -----------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Previous Messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# -----------------------------------
# Chat Input
# -----------------------------------
user_input = st.chat_input(
    "Describe your symptoms..."
)

# -----------------------------------
# Disclaimer
# -----------------------------------
st.caption(
    "⚠️ This chatbot provides basic healthcare assistance and is not a substitute for professional medical advice."
)

# -----------------------------------
# New User Message
# -----------------------------------
if user_input:

    # Display User Message
    with st.chat_message("user"):
        st.write(user_input)

    # Save User Message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Loading Spinner
    with st.spinner("Analyzing symptoms..."):

        # Backend API Request
        response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={"message": user_input}
        )

        data = response.json()

    # Bot Reply
    bot_reply = data["bot_response"]

    # Display Assistant Message
    with st.chat_message("assistant"):

        # Emergency Response
        if data["intent"] == "emergency":
            st.error(bot_reply)

        else:
            st.write(bot_reply)

        # NLP Analysis Section
        with st.expander("View NLP Analysis"):

            # Symptoms
            st.subheader("🩺 Detected Symptoms")

            if data["detected_symptoms"]:

                for symptom in data["detected_symptoms"]:
                    st.write(f"• {symptom}")

            else:
                st.write("No symptoms detected.")

            # Processed Tokens
            st.subheader("🧠 Processed Tokens")
            st.write(data["processed_tokens"])

            # Intent
            st.subheader("🎯 Detected Intent")
            st.info(data["intent"])

    # Save Assistant Message
    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_reply
    })