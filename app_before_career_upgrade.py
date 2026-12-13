import streamlit as st
import fitz
import io
from docx import Document
from resume_scorer import calculate_resume_score
from application_assistant import render_application_assistant

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="CareerMate AI",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: #f4f7fb;
}

[data-testid="stSidebar"] {
    background: #102a43;
}

[data-testid="stSidebar"] * {
    color: white;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #123c69, #2563a6);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 35px;
}

.hero p {
    color: #e5efff;
    font-size: 16px;
}

.section-title {
    color: #173b63;
    font-size: 24px;
    font-weight: 700;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e2e8f0;
    padding: 18px;
    border-radius: 14px;
}

div[data-testid="stFileUploader"] {
    background: white;
    border: 2px dashed #7ba7d9;
    border-radius: 14px;
    padding: 15px;
}

.stButton button {
    border-radius: 9px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "resume_text": "",
    "resume_name": "",
    "resume_analyzed": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# RESUME EXTRACTION FUNCTION
# ==========================================

def extract_resume(uploaded_file):

    resume_text = ""

    if uploaded_file.name.lower().endswith(".pdf"):

        pdf = fitz.open(
            stream=uploaded_file.getvalue(),
            filetype="pdf"
        )

        for page in pdf:
            resume_text += page.get_text() + "\n"

        pdf.close()

    elif uploaded_file.name.lower().endswith(".docx"):

        doc = Document(
            io.BytesIO(uploaded_file.getvalue())
        )

        for paragraph in doc.paragraphs:
            resume_text += paragraph.text + "\n"

        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    resume_text += cell.text + "\n"

    return resume_text


# ==========================================
# RESUME UPLOAD COMPONENT
# ==========================================

def resume_upload():

    st.markdown("### 📄 Upload Your Resume")

    st.write(
        "Upload your existing resume in PDF or DOCX format "
        "to begin your career analysis."
    )

    uploaded_file = st.file_uploader(
        "Choose your resume",
        type=["pdf", "docx"],
        key="resume_upload"
    )

    if uploaded_file:

        st.success(f"Selected: {uploaded_file.name}")

        if st.button(
            "🚀 Analyze My Resume",
            type="primary",
            use_container_width=True
        ):

            try:

                text = extract_resume(uploaded_file)

                if not text.strip():

                    st.warning(
                        "No readable text found. "
                        "Please upload a text-based PDF or DOCX."
                    )

                    st.session_state.resume_analyzed = False

                else:

                    st.session_state.resume_text = text
                    st.session_state.resume_name = uploaded_file.name
                    st.session_state.resume_analyzed = True

                    st.success("Resume analyzed successfully!")

                    st.rerun()

            except Exception as error:

                st.error(f"Error: {error}")


# ==========================================
# CAREER ROLE DATA
# ==========================================

career_roles = {

    "Python Developer": [
        "python", "django", "flask", "api", "oop", "git"
    ],

    "Data Analyst": [
        "python", "excel", "statistics",
        "pandas", "numpy", "data visualization"
    ],

    "Data Scientist": [
        "python", "machine learning",
        "statistics", "pandas", "numpy", "scikit-learn"
    ],

    "Machine Learning Engineer": [
        "python", "machine learning",
        "tensorflow", "pytorch", "deep learning"
    ],

    "AI / GenAI Engineer": [
        "python", "machine learning",
        "llm", "generative ai", "langchain", "nlp"
    ],

    "Software Developer": [
        "python", "java", "c++",
        "javascript", "data structures", "algorithms"
    ],

    "Backend Developer": [
        "python", "django", "flask",
        "api", "database", "rest api"
    ],

    "Data Engineer": [
        "python", "etl", "data pipeline",
        "pandas", "spark", "data engineering"
    ],

    "BI Analyst": [
        "excel", "data visualization",
        "data analysis", "statistics", "reporting", "tableau"
    ]
}

# ==========================================
# RESUME SCORE DISPLAY
# ==========================================

def display_resume_score(resume_text):

    result = calculate_resume_score(resume_text)

    score = result["total_score"]

    st.markdown("## Your Overall Resume Score")

    st.markdown(
        f"""
        <div style="display:flex; justify-content:center; margin:25px;">
            <div style="
                width:180px;
                height:180px;
                border-radius:50%;
                background:conic-gradient(
                    #2563eb 0% {score}%,
                    #e5e7eb {score}% 100%
                );
                display:flex;
                align-items:center;
                justify-content:center;
            ">
                <div style="
                    width:145px;
                    height:145px;
                    background:white;
                    border-radius:50%;
                    display:flex;
                    flex-direction:column;
                    align-items:center;
                    justify-content:center;
                ">
                    <span style="
                        font-size:42px;
                        font-weight:bold;
                        color:#173b63;
                    ">{score}</span>
                    <span style="color:#64748b;">
                        OUT OF 100
                    </span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if score >= 80:
        st.success("Excellent resume foundation!")

    elif score >= 60:
        st.info("Good progress! Some improvements can strengthen your resume.")

    elif score >= 40:
        st.warning("Your resume needs some improvements.")

    else:
        st.warning("Let's work together to improve your resume.")

    st.markdown("### Category-wise Score")

    maximum_scores = {
        "Structure and Completeness": 20,
        "Technical Skills": 20,
        "Projects and Practical Work": 25,
        "Education": 15,
        "Readability and Formatting": 10,
        "Achievements and Certifications": 10
    }

    for category, marks in result["category_scores"].items():

        maximum = maximum_scores[category]

        st.write(f"**{category}: {marks}/{maximum}**")

        st.progress(marks / maximum)

    st.markdown("### Improvement Suggestions")

    if result["suggestions"]:

        for suggestion in result["suggestions"]:
            st.info(suggestion)

    else:
        st.success("No major suggestions from this basic assessment.")

    st.caption(
        "This is a rule-based resume quality assessment, "
        "not an ATS score or hiring prediction."
    )

    return result
# ==========================================
# ANALYSIS FUNCTION
# ==========================================

def analyze_resume():

    original_text = st.session_state.resume_text

    text = original_text.lower()

    display_resume_score(original_text)

    sections = {

        "Education": ["education", "academic background"],
        "Technical Skills": ["technical skills", "skills", "programming languages"],
        "Projects": ["projects", "academic projects"],
        "Internships": ["internship", "internships"],
        "Certifications": ["certifications", "certificates"],
        "Achievements": ["achievements", "awards"]

    }

    found = []
    missing = []

    for section, keywords in sections.items():

        if any(keyword in text for keyword in keywords):
            found.append(section)
        else:
            missing.append(section)

    important = ["Education", "Technical Skills", "Projects"]

    score = round(
        sum(section in found for section in important) / 3 * 100
    )

    st.markdown("## 📊 Resume Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric("Section Completeness", f"{score}%")
    c2.metric("Sections Found", len(found))
    c3.metric("Sections to Review", len(missing))

    st.progress(score / 100)

    st.caption(
        "This is a basic section-completeness indicator, "
        "not an ATS score or hiring prediction."
    )

    st.markdown("### ✅ Identified Sections")

    for section in found:
        st.success(section)

    st.markdown("### 💡 Improvement Suggestions")

    for section in missing:

        if section in ["Internships", "Certifications", "Achievements"]:
            st.info(f"{section} is optional for freshers.")

        else:
            st.warning(f"Consider adding a {section} section if relevant.")

    st.info(
        "Professional work experience is not compulsory "
        "for fresh graduates."
    )

    st.divider()

    st.markdown("## 🎯 Career Recommendations")

    recommendations = []

    for role, skills in career_roles.items():

        matched = [skill for skill in skills if skill in text]
        missing_skills = [skill for skill in skills if skill not in text]

        percentage = round(len(matched) / len(skills) * 100)

        recommendations.append({
            "role": role,
            "score": percentage,
            "matched": matched,
            "missing": missing_skills
        })

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    for item in recommendations[:3]:

        with st.container(border=True):

            st.subheader(item["role"])

            st.metric(
                "Keyword Alignment",
                f'{item["score"]}%'
            )

            st.progress(item["score"] / 100)

            st.write(
                "**Matched skills:**",
                ", ".join(item["matched"]) if item["matched"] else "No matching keywords found"
            )

            st.write(
                "**Skills to explore:**",
                ", ".join(item["missing"]) if item["missing"] else "No missing keywords in this list"
            )

    st.caption(
        "Career recommendations use basic keyword matching. "
        "They are not hiring probabilities or proof of actual skill level."
    )

    with st.expander("View Extracted Resume Text"):
        st.text_area(
            "Resume content",
            st.session_state.resume_text,
            height=250
        )


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("# 🧭 CareerMate AI")

    st.caption("YOUR AI CAREER COMPANION")

    st.divider()

    selected_page = st.radio(
        "MAIN MENU",
        [
            "🏠 Dashboard",
            "📄 Resume Analyzer",
            "🎯 Career Recommendations",
            "📈 Skill Gap Analysis",
            "✉️ Application Assistant",
            "ℹ️ About"
            
        ],
        label_visibility="visible"
    )

    st.divider()

    st.caption("Helping freshers build their careers.")


# ==========================================
# DASHBOARD
# ==========================================

if selected_page == "🏠 Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to CareerMate AI 👋</h1>
        <p>
        Your intelligent career companion.
        Analyze your resume, discover suitable IT careers
        and build the skills needed for your future.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Your Career Dashboard")

    c1, c2, c3 = st.columns(3)

    c1.metric("Career Roles", "9")

    c2.metric("Resume Status",
              "Completed" if st.session_state.resume_analyzed else "Pending")

    c3.metric("Resume Uploaded",
              "Yes" if st.session_state.resume_analyzed else "No")

    st.divider()

    # Resume upload directly on dashboard
    st.markdown("## 🚀 Start Your Career Journey")

    with st.container(border=True):
        resume_upload()
        
    if st.session_state.resume_analyzed:
     st.divider()
     analyze_resume()

    st.divider()

    st.markdown("## Explore Your Career Tools")

    c1, c2 = st.columns(2)

    with c1:

        with st.container(border=True):

            st.markdown("### 📄 Resume Analyzer")

            st.write(
                "Understand your resume structure "
                "and discover areas for improvement."
            )

            st.info("Upload and analyze your resume.")

    with c2:

        with st.container(border=True):

            st.markdown("### 🎯 Career Recommendations")

            st.write(
                "Discover IT career paths that match "
                "your current skills."
            )

            st.info("Explore suitable career options.")

    c3, c4 = st.columns(2)

    with c3:

        with st.container(border=True):

            st.markdown("### 📈 Skill Gap Analysis")

            st.write(
                "Understand the skills you can learn "
                "to prepare for your target career."
            )

    with c4:

        with st.container(border=True):

            st.markdown("### 🤖 AI Career Assistant")

            st.write(
                "Advanced AI-powered career support "
                "will be added in the next development stage."
            )


# ==========================================
# RESUME ANALYZER PAGE
# ==========================================

elif selected_page == "📄 Resume Analyzer":

    st.title("📄 Resume Analyzer")

    st.write(
        "Upload your resume to analyze its structure "
        "and identify opportunities for improvement."
    )

    st.divider()

    with st.container(border=True):
        resume_upload()

    if st.session_state.resume_analyzed:

        st.divider()

        st.success(
            f"Analyzing: {st.session_state.resume_name}"
        )

        analyze_resume()


# ==========================================
# CAREER RECOMMENDATIONS PAGE
# ==========================================

elif selected_page == "🎯 Career Recommendations":

    st.title("🎯 Explore IT Career Paths")

    st.write(
        "Explore popular technology careers "
        "and the skills commonly associated with them."
    )

    for role, skills in career_roles.items():

        with st.expander(role):

            st.write("**Important skills:**")

            st.write(", ".join(skills))

            st.info(
                "These are example skill requirements. "
                "Actual job requirements vary by company."
            )

    if st.session_state.resume_analyzed:

        st.divider()

        st.subheader("Your Resume-Based Recommendations")

        analyze_resume()


# ==========================================
# SKILL GAP ANALYSIS PAGE
# ==========================================

elif selected_page == "📈 Skill Gap Analysis":

    st.title("📈 Skill Gap Analysis")

    st.write(
        "Compare the skills found in your resume "
        "with the skills commonly associated with a career role."
    )

    if not st.session_state.resume_analyzed:

        st.warning(
            "Please upload and analyze your resume first "
            "using the Dashboard or Resume Analyzer."
        )

    else:

        selected_role = st.selectbox(
            "Choose your target career",
            list(career_roles.keys())
        )

        resume_lower = st.session_state.resume_text.lower()

        required = career_roles[selected_role]

        matched = [
            skill for skill in required
            if skill in resume_lower
        ]

        missing = [
            skill for skill in required
            if skill not in resume_lower
        ]

        score = round(
            len(matched) / len(required) * 100
        )

        st.divider()

        st.metric("Keyword Alignment", f"{score}%")

        st.progress(score / 100)

        c1, c2 = st.columns(2)

        with c1:

            st.subheader("✅ Skills Found")

            if matched:

                for skill in matched:
                    st.success(skill)

            else:

                st.info("No matching keywords found.")

        with c2:

            st.subheader("📚 Skills to Explore")

            if missing:

                for skill in missing:
                    st.warning(skill)

            else:

                st.success("All listed skill keywords were found.")

        st.caption(
            "A missing keyword does not necessarily mean "
            "you lack that skill. It may simply not appear in your resume."
        )


# ==========================================
# ABOUT PAGE
# ==========================================
elif selected_page == "✉️ Application Assistant":

    render_application_assistant()
    
elif selected_page == "ℹ️ About":

    st.title("ℹ️ About CareerMate AI")

    st.write(
        "CareerMate AI is an AI-powered career assistance "
        "platform designed to support IT freshers."
    )

    st.divider()

    st.subheader("Project Features")

    features = [
        "Resume upload and analysis",
        "Resume section identification",
        "Career role recommendations",
        "Skill gap analysis",
        "AI-powered career guidance (planned)",
        "Job matching and application assistance (planned)"
    ]

    for feature in features:
        st.success(feature)

    st.subheader("Technology Stack")

    st.write("""
    - Python
    - Streamlit
    - PyMuPDF
    - python-docx
    - Plotly (planned)
    - Ollama and LangChain (planned)
    - ChromaDB (planned)
    """)

    st.info(
        "CareerMate AI is under development as a final-year project."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "© 2026 CareerMate AI | Your career journey starts here."
)