import streamlit as st
from openai import OpenAI
import json

# ======== CONFIG ========
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

EXIT_KEYWORDS = ["exit", "quit", "bye", "done"]

st.set_page_config(page_title="TalentScout Hiring Assistant")
st.title("🤖 TalentScout Hiring Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "candidate_data" not in st.session_state:
    st.session_state.candidate_data = {}

def generate_questions(tech_stack):
    prompt = f"""
You are a technical interviewer.

Generate 3-5 interview questions for each of the following technologies:
{tech_stack}

Questions must test practical knowledge.
Return in numbered format.
"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


def save_data(data):
    with open("sample_data.json", "w") as f:
        json.dump(data, f)


# Greeting
if not st.session_state.messages:
    st.session_state.messages.append({
        "role": "assistant",
        "content": "Hello 👋 Welcome to TalentScout Hiring Assistant!\n\nI will collect your details and generate technical questions.\n\nType 'exit' anytime to stop."
    })


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


user_input = st.chat_input("Type here...")

if user_input:

    if user_input.lower() in EXIT_KEYWORDS:
        st.session_state.messages.append({
            "role": "assistant",
            "content": "Thank you! Our team will contact you soon. 😊"
        })
        st.stop()

    st.session_state.messages.append({"role": "user", "content": user_input})

    data = st.session_state.candidate_data

    if "Full Name" not in data:
        data["Full Name"] = user_input
        reply = "Please enter your Email Address:"

    elif "Email" not in data:
        data["Email"] = user_input
        reply = "Please enter your Phone Number:"

    elif "Phone" not in data:
        data["Phone"] = user_input
        reply = "Years of Experience?"

    elif "Experience" not in data:
        data["Experience"] = user_input
        reply = "Desired Position?"

    elif "Position" not in data:
        data["Position"] = user_input
        reply = "Current Location?"

    elif "Location" not in data:
        data["Location"] = user_input
        reply = "Declare your Tech Stack (languages, frameworks, tools):"

    elif "Tech Stack" not in data:
        data["Tech Stack"] = user_input
        questions = generate_questions(user_input)
        reply = f"Here are your technical questions:\n\n{questions}"

    else:
        reply = "Thank you for your responses."

    st.session_state.messages.append({"role": "assistant", "content": reply})
    save_data(data)
    st.rerun()