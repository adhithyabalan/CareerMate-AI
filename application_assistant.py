import streamlit as st


# ==========================================
# SKILLS DATABASE
# ==========================================

SKILLS = [
    "python", "java", "sql", "machine learning",
    "deep learning", "pandas", "numpy",
    "tensorflow", "pytorch", "django", "flask",
    "html", "css", "javascript", "excel",
    "statistics", "tableau", "power bi",
    "data analysis", "data visualization",
    "langchain", "generative ai", "nlp",
    "git", "rest api", "aws", "docker"
]


# ==========================================
# SKILL MATCHING
# ==========================================

def find_matching_skills(resume, job_description):

    resume = resume.lower()
    job_description = job_description.lower()

    required = [
        skill for skill in SKILLS
        if skill in job_description
    ]

    matched = [
        skill for skill in required
        if skill in resume
    ]

    not_mentioned = [
        skill for skill in required
        if skill not in resume
    ]

    return matched, not_mentioned


# ==========================================
# COVER LETTER GENERATOR
# ==========================================

def generate_cover_letter(
    name, company, role, resume, matched
):

    skill_text = (
        ", ".join(matched)
        if matched
        else "[Add relevant skills from your resume]"
    )

    project_text = ""

    if "project" in resume.lower():

        project_text = (
            "My resume also highlights project work "
            "that demonstrates my practical learning "
            "and technical abilities. "
        )

    return f"""
Dear Hiring Manager,

I am writing to express my interest in the
{role} position at {company}.

I am an aspiring IT professional interested in
developing my skills and contributing to your team.

My resume highlights my knowledge of {skill_text}.
{project_text}
I am enthusiastic about learning, solving problems,
and applying my technical knowledge in a professional
environment.

I would appreciate the opportunity to discuss how
my background and interests align with this role.

Thank you for your time and consideration.

Sincerely,
{name.strip() or "[Your Name]"}
"""


# ==========================================
# APPLICATION EMAIL GENERATOR
# ==========================================

def generate_application_email(name, company, role):

    return f"""
Subject: Application for {role} Position

Dear Hiring Team,

I hope you are doing well.

I am writing to apply for the {role} position
at {company}.

I am interested in this opportunity and believe
it aligns with my career interests and technical
background.

Please find my resume attached for your review.

I would appreciate the opportunity to discuss
my application further.

Thank you for your time and consideration.

Best regards,
{name.strip() or "[Your Name]"}
"""


# ==========================================
# RESUME CUSTOMIZATION
# ==========================================

def generate_resume_suggestions(resume, job_description):

    matched, not_mentioned = find_matching_skills(
        resume, job_description
    )

    result = []

    result.append("RESUME CUSTOMIZATION REPORT")
    result.append("=" * 40)

    result.append("\nSKILLS MATCHING THE JOB DESCRIPTION")

    if matched:

        for skill in matched:
            result.append(f"- {skill}")

    else:

        result.append("- No matching skills identified.")

    result.append("\nSKILLS NOT MENTIONED IN YOUR RESUME")

    if not_mentioned:

        for skill in not_mentioned:
            result.append(f"- {skill}")

    else:

        result.append("- All identified keywords were found.")

    result.append("\nIMPROVEMENT SUGGESTIONS")

    result.append(
        "- Highlight relevant skills already present in your resume."
    )

    result.append(
        "- Include relevant academic and personal projects."
    )

    result.append(
        "- Explain your contribution and technologies used in projects."
    )

    result.append(
        "- Use relevant keywords naturally where they accurately "
        "describe your experience."
    )

    result.append(
        "- Never add skills or experience you do not actually have."
    )

    return "\n".join(result)


# ==========================================
# INTERVIEW QUESTION GENERATOR
# ==========================================

def generate_interview_questions(role, job_description):

    matched, _ = find_matching_skills(
        "", job_description
    )

    questions = [

        f"Tell me about yourself and why you are interested in {role}.",

        f"What interests you about working as a {role}?",

        "Describe an academic or personal project you have completed.",

        "What technical challenges have you faced and how did you solve them?",

        "How do you approach learning a new technology?",

        "Describe a situation where you worked as part of a team.",

        "What are your strengths and areas for improvement?",

        "Where do you see yourself professionally in the next three years?"
    ]

    for skill in matched[:5]:

        questions.append(
            f"Explain your understanding of {skill} "
            "and how you have used or studied it."
        )

    return questions


# ==========================================
# MAIN APPLICATION STUDIO PAGE
# ==========================================

def render_application_assistant():

    # PAGE HEADER

    st.markdown(
        """
        <div class="hero">
            <h1>Application Studio</h1>
            <p>
                Prepare for your next career opportunity.
                Create professional application documents,
                customize your resume and practise for interviews.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # RESUME CONNECTION

    resume = st.session_state.get("resume_text", "")

    if resume:

        st.success(
            "Your uploaded resume is connected successfully."
        )

    else:

        st.warning(
            "No analyzed resume found. You can still create "
            "basic application drafts."
        )

    st.divider()

    # JOB INFORMATION

    st.subheader("Job Information")

    st.write(
        "Enter the details of the position you are applying for."
    )

    col1, col2 = st.columns(2)

    with col1:

        name = st.text_input(
            "Your Name",
            placeholder="Enter your full name"
        )

        company = st.text_input(
            "Company Name",
            placeholder="Example: Infosys"
        )

    with col2:

        role = st.text_input(
            "Job Position",
            placeholder="Example: Python Developer"
        )

    job_description = st.text_area(
        "Job Description",
        height=180,
        placeholder="Paste the job description here..."
    )

    st.divider()

    # APPLICATION TOOLS

    st.subheader("Application Tools")

    tool = st.selectbox(
        "Choose an application tool",
        [
            "Cover Letter Generator",
            "Application Email Writer",
            "Resume Customizer",
            "Interview Question Generator"
        ]
    )

    tool_descriptions = {

        "Cover Letter Generator":
            "Create a professional cover letter for your target position.",

        "Application Email Writer":
            "Prepare a formal email to send with your resume.",

        "Resume Customizer":
            "Compare your resume skills with the job requirements.",

        "Interview Question Generator":
            "Generate interview questions based on your target role."
    }

    st.info(tool_descriptions[tool])

    # GENERATE RESULT

    if st.button(
        "Generate Result",
        type="primary",
        use_container_width=True
    ):

        if not company.strip() or not role.strip():

            st.error(
                "Please enter the company name and job position."
            )

        elif tool in [
            "Cover Letter Generator",
            "Resume Customizer",
            "Interview Question Generator"
        ] and not job_description.strip():

            st.error(
                "Please paste the job description first."
            )

        else:

            if tool == "Cover Letter Generator":

                matched = find_matching_skills(
                    resume,
                    job_description
                )[0]

                output = generate_cover_letter(
                    name,
                    company,
                    role,
                    resume,
                    matched
                )

            elif tool == "Application Email Writer":

                output = generate_application_email(
                    name,
                    company,
                    role
                )

            elif tool == "Resume Customizer":

                output = generate_resume_suggestions(
                    resume,
                    job_description
                )

            else:

                questions = generate_interview_questions(
                    role,
                    job_description
                )

                output = "\n".join(
                    f"{i}. {question}"
                    for i, question in enumerate(
                        questions,
                        start=1
                    )
                )

            st.session_state["application_output"] = output

            st.session_state["application_tool"] = tool

            st.session_state.pop(
                "editable_application_output",
                None
            )

    # GENERATED RESULT

    if (
        st.session_state.get("application_output")
        and st.session_state.get("application_tool") == tool
    ):

        st.divider()

        st.subheader("Generated Result")

        st.caption(
            st.session_state.get("application_tool", "")
        )

        output = st.session_state["application_output"]

        edited_output = st.text_area(
            "Review and edit your content",
            value=output,
            height=350,
            key="editable_application_output"
        )

        st.download_button(
            "Download Result",
            data=edited_output,
            file_name="career_application_draft.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.caption(
            "Review all generated content before sending. "
            "Verify that every statement accurately represents you."
        )