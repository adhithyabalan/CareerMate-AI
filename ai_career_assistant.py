
import streamlit as st
import requests
import os

from database import (
    save_chat_message,
    get_chat_history,
    clear_chat_history
)


# ==========================================
# GEMINI API CONFIGURATION
# ==========================================

MODEL = "gemini-3.5-flash-lite"

GEMINI_URL = (
    f"https://generativelanguage.googleapis.com/v1beta/"
    f"models/{MODEL}:generateContent"
)


# ==========================================
# GET GEMINI API KEY
# ==========================================

def get_gemini_api_key():

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        try:
            api_key = st.secrets.get("GEMINI_API_KEY")
        except Exception:
            api_key = None

    return api_key


# ==========================================
# AI RESPONSE GENERATOR
# ==========================================


def get_ai_response(messages, resume_context=""):

    api_key = get_gemini_api_key()

    if not api_key:
        return (
            "Gemini API key is missing. "
            "Please configure GEMINI_API_KEY in your secrets."
        )

    system_prompt = f"""
You are CareerMate AI, a professional career guidance
assistant for IT students and fresh graduates.

ONLY answer questions related to:

1. IT career guidance and planning.
2. Job roles and opportunities.
3. Technical and soft skills.
4. Resume improvement.
5. Skill gap analysis.
6. Learning roadmaps and certifications.
7. Interview preparation.
8. Job applications and cover letters.
9. IT projects and professional development.
10. Career-related education and training.

If a question is unrelated, reply exactly:

"I'm CareerMate AI, your career guidance assistant.
I can only help with career-related questions such as
resumes, skills, job opportunities, and interview preparation."

Keep answers professional, clear and beginner-friendly.

Resume information:
{resume_context}
"""

    contents = []

    for message in messages:
        role = message.get("role")
        content = message.get("content", "")

        if role not in ["user", "assistant"]:
            continue

        contents.append({
            "role": "user" if role == "user" else "model",
            "parts": [{"text": content}]
        })

    if not contents:
        return "Please enter a question."

    payload = {
        "systemInstruction": {
            "parts": [{"text": system_prompt}]
        },
        "contents": contents,
       "generationConfig": {
    "maxOutputTokens": 2048
} 
    }

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key
    }

    try:
        response = requests.post(
            GEMINI_URL,
            headers=headers,
            json=payload,
            timeout=(15, 240)
        )

        print("Gemini HTTP Status:", response.status_code)
        print("Gemini Response:", response.text[:1500])

        response.raise_for_status()

        data = response.json()
        candidates = data.get("candidates", [])

        if not candidates:
            return "Gemini could not generate a response. Please try again."

        parts = candidates[0].get("content", {}).get("parts", [])

        answer = "\n".join(
            part["text"]
            for part in parts
            if "text" in part
        )

        return answer or "No response was generated. Please try again."

    except requests.exceptions.Timeout:
        return "Career Coach timed out. Please try again."

   
    except requests.exceptions.HTTPError:

        try:
            error_data = response.json()
            error_message = error_data.get(
                "error", {}
            ).get("message", "Unknown API error")

            status_code = response.status_code

        except Exception:
            error_message = "Unknown API error"
            status_code = response.status_code

        if status_code == 503:
            return (
                "Career Coach is temporarily experiencing "
                "high demand. Please try again shortly."
            )

        if status_code == 429:
            return (
                "Gemini API usage limit reached. "
                "Please check your API quota."
            )

        return f"Gemini API error: {error_message}"


    except requests.exceptions.RequestException:
        return (
            "Unable to connect to Gemini. "
            "Please check your internet connection."
        )

    except Exception as e:
        print("Career Coach unexpected error:", str(e))
        return "An unexpected error occurred. Please try again."



# ==========================================
# MAIN CAREER COACH PAGE
# ==========================================

def render_ai_career_assistant():

    st.markdown(
        """
        <div class="hero">
            <h1>Career Coach</h1>
            <p>
                Your personal AI-powered career advisor.
                Get personalized career guidance, resume advice
                and interview preparation.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # USER IDENTIFICATION

    user_id = st.session_state.get("user_id")

    if user_id is None:
        st.error("Please log in to use Career Coach.")
        return

    # RESUME STATUS

    if st.session_state.get("resume_analyzed", False):
        st.success("Your analyzed resume is connected.")
    else:
        st.info(
            "Upload and analyze your resume to receive "
            "personalized career recommendations."
        )

    st.divider()

    # LOAD CHAT HISTORY

    if st.session_state.get("career_chat_user_id") != user_id:

        records = get_chat_history(user_id)

        st.session_state.career_chat = [
            {
                "role": role,
                "content": message
            }
            for role, message, created_at in records
        ]

        st.session_state.career_chat_user_id = user_id

    # CHAT HEADER

    col1, col2 = st.columns([4, 1])

    with col1:
        st.subheader("Chat with Career Coach")
        st.caption("Your conversations are saved automatically.")

    with col2:

        if st.button("Clear Chat", use_container_width=True):

            clear_chat_history(user_id)

            st.session_state.career_chat = []

            st.session_state.pop("pending_question", None)

            st.rerun()

    # SUGGESTED QUESTIONS

    if not st.session_state.career_chat:

        st.markdown("### Suggested Questions")

        suggestions = [
            "Suggest an IT career for a fresher.",
            "Create a 3-month Python learning roadmap.",
            "Give me 10 Python interview questions.",
            "Suggest beginner-friendly IT projects.",
            "How can I improve my technical skills?",
            "What skills are required to become a data analyst?"
        ]

        cols = st.columns(2)

        for index, question in enumerate(suggestions):

            with cols[index % 2]:

                if st.button(
                    question,
                    key=f"career_suggestion_{index}",
                    use_container_width=True
                ):

                    st.session_state.pending_question = question
                    st.rerun()

    # DISPLAY CHAT HISTORY

    for message in st.session_state.career_chat:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # USER INPUT

    prompt = st.chat_input("Ask your career question...")

    if "pending_question" in st.session_state:
        prompt = st.session_state.pop("pending_question")

    # GENERATE RESPONSE

    if prompt:

        st.session_state.career_chat.append({
            "role": "user",
            "content": prompt
        })

        save_chat_message(user_id, "user", prompt)

        with st.chat_message("user"):
            st.markdown(prompt)

        # RESUME CONTEXT

        resume_context = ""

        if st.session_state.get("resume_analyzed", False):

            resume_context = st.session_state.get(
                "resume_text",
                ""
            )[:10000]

        # GEMINI RESPONSE

        with st.chat_message("assistant"):

            with st.spinner(
                "Career Coach is preparing your response..."
            ):

                answer = get_ai_response(
                    st.session_state.career_chat,
                    resume_context
                )

                st.markdown(answer)

        # SAVE ASSISTANT RESPONSE

        save_chat_message(user_id, "assistant", answer)

        st.session_state.career_chat.append({
            "role": "assistant",
            "content": answer
        })

