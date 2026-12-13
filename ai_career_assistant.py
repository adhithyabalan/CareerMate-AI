
import streamlit as st
import requests

from database import (
    save_chat_message,
    get_chat_history,
    clear_chat_history
)

# ==========================================
# OLLAMA CONFIGURATION
# ==========================================

OLLAMA_URL = "https://ollama.com/api/chat"
MODEL = "gemma4:31b"


# ==========================================
# AI RESPONSE GENERATOR
# ==========================================


def get_ai_response(messages, resume_context=""):

    import streamlit as st
    import requests

    api_key = st.secrets.get("OLLAMA_API_KEY")

    if not api_key:
        return "Ollama API key is missing. Check Streamlit Cloud Secrets."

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

    conversation = [
        {
            "role": "system",
            "content": system_prompt
        }
    ] + messages

    try:

        response = requests.post(
            "https://ollama.com/api/chat",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "gemma4:31b",
                "messages": conversation,
                "stream": False
            },
            timeout=180
        )

        response.raise_for_status()

        return response.json()["message"]["content"]

    except requests.exceptions.Timeout:
        return "Career Coach timed out. Please try again."

    except requests.exceptions.RequestException as error:
        return f"Career Coach connection error: {error}"

    except Exception as error:
        return f"An error occurred: {error}"


# ==========================================
# MAIN CAREER COACH PAGE
# ==========================================

def render_ai_career_assistant():

    # PAGE HEADER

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

    # ======================================
    # USER IDENTIFICATION
    # ======================================

    user_id = st.session_state.get("user_id")

    if user_id is None:

        st.error("Please log in to use Career Coach.")
        return

    # ======================================
    # RESUME STATUS
    # ======================================

    if st.session_state.get("resume_analyzed", False):

        st.success("Your analyzed resume is connected.")

    else:

        st.info(
            "Upload and analyze your resume to receive "
            "personalized career recommendations."
        )

    st.divider()

    # ======================================
    # LOAD CHAT HISTORY
    # ======================================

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

    # ======================================
    # CHAT HEADER
    # ======================================

    col1, col2 = st.columns([4, 1])

    with col1:

        st.subheader("Chat with Career Coach")

        st.caption(
            "Your conversations are saved automatically."
        )

    with col2:

        if st.button("Clear Chat", use_container_width=True):

            clear_chat_history(user_id)

            st.session_state.career_chat = []

            st.session_state.pop("pending_question", None)

            st.rerun()

    # ======================================
    # SUGGESTED QUESTIONS
    # ======================================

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

    # ======================================
    # DISPLAY CHAT HISTORY
    # ======================================

    for message in st.session_state.career_chat:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # ======================================
    # USER INPUT
    # ======================================

    prompt = st.chat_input("Ask your career question...")

    if "pending_question" in st.session_state:

        prompt = st.session_state.pop("pending_question")

    # ======================================
    # GENERATE AI RESPONSE
    # ======================================

    if prompt:

        # Save user message

        save_chat_message(
            user_id,
            "user",
            prompt
        )

        st.session_state.career_chat.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):

            st.markdown(prompt)

        # RESUME CONTEXT

        resume_context = ""

        if st.session_state.get("resume_analyzed", False):

            resume_context = st.session_state.get(
                "resume_text",
                ""
            )[:10000]

        # GENERATE RESPONSE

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

        save_chat_message(
            user_id,
            "assistant",
            answer
        )

        st.session_state.career_chat.append({
            "role": "assistant",
            "content": answer
        })
