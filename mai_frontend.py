import streamlit as st
import requests

st.set_page_config(page_title="MAi Gpt", layout="centered")
# -------------------- CUSTOM CSS (Gradient + Header Fix + Button + Divider) --------------------

gradient_bg = """
<style>

    /* Top neon scroll divider */
    .top-divider {
        width: 100%;
        height: 6px;
        background: linear-gradient(90deg, #00ff55, #003300, #00ff55);
        background-size: 300% 100%;
        animation: scrollBar 6s linear infinite;
        position: fixed;
        top: 0;
        left: 0;
        z-index: 9999;
    }

    @keyframes scrollBar {
        0% { background-position: 0% 0%; }
        50% { background-position: 200% 0%; }
        100% { background-position: 0% 0%; }
    }

    /* Remove Streamlit default white header */
    header[data-testid="stHeader"] {
        background: linear-gradient(to bottom, #00ff55, #009933, #004d1a) !important;
        height: 80px;
        box-shadow: none !important;
    }

    /* Full page gradient background */
    .stApp {
        background: linear-gradient(to bottom, #00ff55, #009933, #006622, #003300, #000000);
        min-height: 100vh !important;
        height: auto;
    }

    /* Title section container */
    .title-container {
        display: flex;
        justify-content: center;
        margin-top: -10px;
        margin-bottom: 20px;
    }

    /* Chat response box */
    .response-box {
        background-color: #0c0f0a;
        color: #39ff14;
        padding: 15px;
        border-radius: 10px;
        font-size: 17px;
        border: 1px solid #39ff14;
        white-space: pre-wrap;
    }

    /* Make text white */
    label, .stMarkdown, .stTextInput, .stTextArea, .stSelectbox, .stRadio {
        color: white !important;
    }

    /* Cute neon button */
    .stButton > button {
        background: radial-gradient(circle at top left, #00ff88, #007a33);
        color: black;
        border: none;
        padding: 12px 28px;
        font-size: 18px;
        font-weight: 700;
        border-radius: 15px;
        box-shadow:
            0px 0px 8px rgba(0, 255, 100, 0.8),
            0px 0px 15px rgba(0, 255, 100, 0.5);
        transition: all 0.2s ease-in-out;
        cursor: pointer;
    }

    .stButton > button:hover {
        transform: scale(1.07);
        background: radial-gradient(circle at bottom right, #00ffcc, #00aa55);
        box-shadow:
            0px 0px 14px rgba(0, 255, 150, 0.9),
            0px 0px 25px rgba(0, 255, 120, 0.7);
    }

    .stButton > button:active {
        transform: scale(0.96);
    }
</style>
"""
# Render CSS
st.markdown(gradient_bg, unsafe_allow_html=True)
# Render the top divider bar
st.markdown('<div class="top-divider"></div>', unsafe_allow_html=True)
# -------------------- CENTERED TYPING ANIMATION --------------------
typing_html = """
<div class="title-container">
    <h1 id="typing-text" style="color:white; font-size: 55px; font-weight: 700;"></h1>
</div>

<script>
 let text = "MAi GPT";
 let index = 0;

function typeEffect() {
    if (index <= text.length) {
        document.getElementById("typing-text").innerHTML =
            text.substring(0, index) + "<span style='color:#39ff14;'>|</span>";
        index++;
        setTimeout(typeEffect, 150);
    } else {
        setInterval(function() {
            let content = document.getElementById("typing-text").innerHTML;
            if (content.endsWith("|</span>")) {
                document.getElementById("typing-text").innerHTML =
                    text + "<span style='color:transparent;'>|</span>";
            } else {
                document.getElementById("typing-text").innerHTML =
                    text + "<span style='color:#39ff14;'>|</span>";
            }
        }, 400);
    }
}
typeEffect();
</script>
"""
st.components.v1.html(typing_html, height=120)
# -------------------- UI --------------------
st.write("Make me Yours!")

system_prompt = st.text_area("Define your AI Agent:", height=70, placeholder="Type your prompt here...")

MODEL_NAMES_GROQ = ["llama-3.3-70b-versatile"]
MODEL_NAMES_OPENAI = ["gpt-4o-mini"]

provider = st.radio("Select Provider:", ("Groq", "OpenAI"))

if provider == "Groq":
    selected_model = st.selectbox("Select Groq Model:", MODEL_NAMES_GROQ)
else:
    selected_model = st.selectbox("Select OpenAI Model:", MODEL_NAMES_OPENAI)

allow_web_search = st.checkbox("Allow Web Search")
user_query = st.text_area("Enter your query:", height=150, placeholder="Ask Anything!")
API_URL = "http://127.0.0.1:9999/chat"

# -------------------- SUBMIT BUTTON --------------------
if st.button("Ask Agent!"):
    if not user_query.strip():
        st.error("Please enter a query!")
    else:
        payload = {
            "model_name": selected_model,
            "model_provider": provider.lower(),
            "system_prompt": system_prompt,
            "messages": [user_query],
            "allow_search": allow_web_search
        }

        try:
            response = requests.post(API_URL, json=payload)
            response_data = response.json()

            st.subheader("Agent Response")

            if "error" in response_data:
                st.error(response_data["error"])
            else:
                st.markdown(
                    f"<div class='response-box'>{response_data}</div>",
                    unsafe_allow_html=True
                )
        except Exception as e:
            st.error(f"Error: {e}")
