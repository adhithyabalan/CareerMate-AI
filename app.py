import streamlit as st
import fitz
import io
from docx import Document
from resume_scorer import calculate_resume_score
from application_assistant import render_application_assistant
from ai_career_assistant import render_ai_career_assistant
from auth import show_auth_page
from database import save_resume_history, get_resume_history

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="CareerMate AI | Career Development Platform",
    layout="wide",
    initial_sidebar_state="expanded"
)
# ==========================================
# AUTHENTICATION
# ==========================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    show_auth_page()

    st.stop()

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background: #F5F7FB; color: #172B4D; }
.block-container { max-width: 1250px; padding-top: 2rem; padding-bottom: 3rem; }
[data-testid="stSidebar"] { background: #14213D; }
[data-testid="stSidebar"] * { color: #FFFFFF; }
[data-testid="stSidebar"] hr { border-color: #34445F; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { font-size: 14px; font-weight: 500; }
h1, h2, h3 { color: #14213D; letter-spacing: -0.5px; }
.dashboard-hero {
    background: linear-gradient(120deg, #14213D 0%, #23456F 100%);
    padding: 48px 45px; border-radius: 18px; color: white;
    margin-bottom: 30px; box-shadow: 0 12px 30px rgba(20,33,61,.12);
}
.hero-label { color: #5EEAD4; font-size: 12px; font-weight: 700;
    letter-spacing: 2px; text-transform: uppercase; margin-bottom: 15px; }
.dashboard-hero h1 { color: white !important; font-size: 38px;
    font-weight: 800; line-height: 1.25; margin-bottom: 12px; }
.dashboard-hero p { color: #DCE7F5; font-size: 16px; line-height: 1.8; max-width: 720px; }
.section-heading { font-size: 23px; font-weight: 700; color: #14213D;
    margin-top: 28px; margin-bottom: 5px; }
.section-description { color: #64748B; font-size: 14px; margin-bottom: 20px; }
div[data-testid="stMetric"] { background: white; border: 1px solid #E5EAF2;
    border-radius: 14px; padding: 22px; box-shadow: 0 4px 14px rgba(15,23,42,.03); }
div[data-testid="stMetricLabel"] { color: #64748B; font-weight: 600; }
div[data-testid="stMetricValue"] { color: #14213D; font-weight: 800; }
div[data-testid="stVerticalBlockBorderWrapper"] { background: white;
    border: 1px solid #E5EAF2; border-radius: 15px; padding: 15px; }
.stButton > button { background: #14B8A6; color: white; border: none;
    border-radius: 9px; padding: 11px 18px; font-weight: 600; transition: all .2s ease; }
.stButton > button:hover { background: #0F9488; color: white; border: none;
    box-shadow: 0 5px 15px rgba(20,184,166,.2); }
div[data-testid="stFileUploader"] { background: #F8FAFC;
    border: 1.5px dashed #94A3B8; border-radius: 12px; padding: 18px; }
.stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] { border-radius: 9px; }
hr { border-color: #E2E8F0; }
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

    st.markdown("### Upload Your Resume")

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
            "Analyze My Resume",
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
# CAREER EXPLORER INFORMATION
# ==========================================

career_details = {

    "Python Developer": {
        "description": "Develop applications, backend systems and automation tools using Python.",
        "responsibilities": [
            "Develop Python applications",
            "Create backend services and APIs",
            "Debug and maintain applications",
            "Work with databases",
            "Write clean and reusable code"
        ],
        "tools": ["Python", "Django", "Flask", "Git", "VS Code"],
        "soft_skills": ["Problem Solving", "Logical Thinking", "Communication"],
        "roadmap": [
            "Learn Python fundamentals",
            "Understand OOP and data structures",
            "Learn Django or Flask",
            "Understand APIs and databases",
            "Build real-world Python projects"
        ],
        "projects": [
            "Student Management System",
            "Weather Forecast Application",
            "Job Portal using Django"
        ]
    },

    "Data Analyst": {
        "description": "Analyze data to discover trends and help organizations make better decisions.",
        "responsibilities": [
            "Collect and clean data",
            "Analyze datasets",
            "Identify patterns and trends",
            "Create reports and visualizations",
            "Communicate business insights"
        ],
        "tools": ["Python", "Excel", "Pandas", "NumPy", "Power BI", "Tableau"],
        "soft_skills": ["Analytical Thinking", "Communication", "Attention to Detail"],
        "roadmap": [
            "Learn statistics fundamentals",
            "Learn Excel for data analysis",
            "Learn Python",
            "Practice Pandas and NumPy",
            "Learn data visualization",
            "Build analytical projects"
        ],
        "projects": [
            "Sales Data Analysis",
            "Student Performance Analysis",
            "Customer Behavior Analysis"
        ]
    },

    "Data Scientist": {
        "description": "Use statistics, programming and machine learning to extract insights and build predictive models.",
        "responsibilities": [
            "Analyze complex datasets",
            "Perform statistical analysis",
            "Build predictive models",
            "Evaluate machine learning models",
            "Communicate findings"
        ],
        "tools": ["Python", "Pandas", "NumPy", "Scikit-learn", "Jupyter"],
        "soft_skills": ["Critical Thinking", "Research", "Problem Solving"],
        "roadmap": [
            "Learn Python",
            "Study statistics and probability",
            "Learn data analysis",
            "Understand machine learning",
            "Practice model evaluation",
            "Build predictive projects"
        ],
        "projects": [
            "House Price Prediction",
            "Customer Churn Prediction",
            "Student Result Prediction"
        ]
    },

    "Machine Learning Engineer": {
        "description": "Design, develop and deploy machine learning models for real-world applications.",
        "responsibilities": [
            "Prepare training datasets",
            "Develop machine learning models",
            "Evaluate model performance",
            "Deploy models",
            "Monitor model behavior"
        ],
        "tools": ["Python", "Scikit-learn", "TensorFlow", "PyTorch", "Git"],
        "soft_skills": ["Problem Solving", "Research", "Analytical Thinking"],
        "roadmap": [
            "Learn Python programming",
            "Study mathematics and statistics",
            "Understand machine learning algorithms",
            "Learn model evaluation",
            "Explore deep learning",
            "Build and deploy ML projects"
        ],
        "projects": [
            "Spam Email Classifier",
            "Movie Recommendation System",
            "Image Classification System"
        ]
    },

    "AI / GenAI Engineer": {
        "description": "Build applications powered by artificial intelligence and generative AI models.",
        "responsibilities": [
            "Integrate large language models",
            "Develop AI-powered applications",
            "Build prompt-based workflows",
            "Work with document search systems",
            "Evaluate AI-generated responses"
        ],
        "tools": ["Python", "Ollama", "LangChain", "LLMs", "ChromaDB", "Streamlit"],
        "soft_skills": ["Creativity", "Problem Solving", "Research"],
        "roadmap": [
            "Learn Python",
            "Understand AI and machine learning fundamentals",
            "Explore generative AI and LLMs",
            "Practice prompt engineering",
            "Learn LangChain and embeddings",
            "Build RAG applications"
        ],
        "projects": [
            "AI Resume Assistant",
            "PDF Question Answering Chatbot",
            "Personal AI Career Assistant"
        ]
    },

    "Software Developer": {
        "description": "Design, develop, test and maintain software applications.",
        "responsibilities": [
            "Develop software applications",
            "Write and test code",
            "Debug software issues",
            "Collaborate with development teams",
            "Maintain existing applications"
        ],
        "tools": ["Python", "Java", "C++", "JavaScript", "Git"],
        "soft_skills": ["Teamwork", "Communication", "Logical Thinking"],
        "roadmap": [
            "Learn one programming language",
            "Understand data structures",
            "Practice algorithms",
            "Learn software development concepts",
            "Understand Git and version control",
            "Build software projects"
        ],
        "projects": [
            "Library Management System",
            "Online Shopping Application",
            "Task Management Application"
        ]
    },

    "Backend Developer": {
        "description": "Build the server-side logic, APIs and database systems that power applications.",
        "responsibilities": [
            "Develop server-side applications",
            "Create REST APIs",
            "Manage databases",
            "Implement authentication",
            "Maintain application performance"
        ],
        "tools": ["Python", "Django", "Flask", "REST API", "PostgreSQL", "Git"],
        "soft_skills": ["Problem Solving", "Debugging", "Teamwork"],
        "roadmap": [
            "Learn Python or Java",
            "Understand backend programming",
            "Learn a backend framework",
            "Understand APIs",
            "Learn database fundamentals",
            "Build backend applications"
        ],
        "projects": [
            "User Authentication API",
            "E-commerce Backend",
            "Employee Management API"
        ]
    },

    "Data Engineer": {
        "description": "Build and maintain systems that collect, process and organize large amounts of data.",
        "responsibilities": [
            "Build data pipelines",
            "Collect and transform data",
            "Maintain data workflows",
            "Manage data storage",
            "Ensure data quality"
        ],
        "tools": ["Python", "Pandas", "Apache Spark", "ETL", "Git"],
        "soft_skills": ["Analytical Thinking", "Problem Solving", "Attention to Detail"],
        "roadmap": [
            "Learn Python",
            "Understand data formats",
            "Learn data processing",
            "Understand ETL pipelines",
            "Explore Apache Spark",
            "Build data pipeline projects"
        ],
        "projects": [
            "Automated Data Pipeline",
            "Weather Data Processing System",
            "Real-Time Data Processing Project"
        ]
    },

    "BI Analyst": {
        "description": "Transform business data into reports and dashboards that support decision-making.",
        "responsibilities": [
            "Analyze business performance",
            "Prepare reports",
            "Build interactive dashboards",
            "Identify business trends",
            "Present insights to stakeholders"
        ],
        "tools": ["Excel", "Power BI", "Tableau", "Python", "Statistics"],
        "soft_skills": ["Communication", "Business Thinking", "Presentation"],
        "roadmap": [
            "Learn Excel fundamentals",
            "Understand statistics",
            "Practice data analysis",
            "Learn dashboard development",
            "Explore Power BI or Tableau",
            "Build business dashboards"
        ],
        "projects": [
            "Sales Performance Dashboard",
            "HR Analytics Dashboard",
            "Business Revenue Analysis"
        ]
    }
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

    # Determine which common resume sections appear in the extracted text.
    sections = {
        "Education": ["education", "academic background"],
        "Technical Skills": ["technical skills", "skills", "programming languages"],
        "Projects": ["projects", "academic projects"],
        "Internships": ["internship", "internships"],
        "Certifications": ["certifications", "certificates"],
        "Achievements": ["achievements", "awards"]
    }

    found = [
        section for section, keywords in sections.items()
        if any(keyword in text for keyword in keywords)
    ]
    missing = [section for section in sections if section not in found]

    important_sections = ["Education", "Technical Skills", "Projects"]
    completeness = round(
        sum(section in found for section in important_sections) / len(important_sections) * 100
    )

    # Career suggestions are based on keyword overlap only.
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
    recommendations.sort(key=lambda item: item["score"], reverse=True)

    st.markdown("## Resume analysis")
    st.caption(
        f"Analysis of **{st.session_state.resume_name}**. "
        "Choose a section below to review each part of the assessment."
    )

    overview_tab, score_tab, career_tab, text_tab = st.tabs([
        "Resume overview", "Score breakdown", "Career matches", "Extracted text"
    ])

    with overview_tab:
        st.markdown("### Resume section overview")
        st.caption(
            "This section checks whether common resume headings appear in the extracted text. "
            "It does not extract or verify your personal profile details."
        )

        c1, c2, c3 = st.columns(3)
        c1.metric("Core sections present", f"{sum(s in found for s in important_sections)}/3")
        c2.metric("Sections detected", len(found))
        c3.metric("Sections to review", len(missing))

        st.progress(completeness / 100)
        st.caption(f"Core section coverage: {completeness}% (Education, Technical Skills and Projects).")

        left, right = st.columns(2)
        with left:
            st.markdown("#### Sections detected")
            if found:
                for section in found:
                    st.success(section)
            else:
                st.info("No common resume section headings were detected.")
        with right:
            st.markdown("#### Sections to review")
            if missing:
                for section in missing:
                    if section in ["Internships", "Certifications", "Achievements"]:
                        st.info(f"{section} — optional, depending on your background.")
                    else:
                        st.warning(f"{section} — consider adding this section if relevant.")

        st.caption(
            "Work experience, internships, certifications and achievements are not compulsory "
            "for every fresher. Include them when they apply to you."
        )

    with score_tab:
        st.markdown("### Resume quality score")
        st.caption(
            "A rule-based checklist score based on the categories and rules in this project. "
            "It is not an ATS score, hiring prediction or guarantee of interview selection."
        )
        score_result = display_resume_score(original_text)

        if not st.session_state.get("history_saved", False):

            save_resume_history(
                st.session_state.user_id,
                st.session_state.resume_name,
                score_result["total_score"]
            )

            st.session_state.history_saved = True
        
        maximum_scores = {
            "Structure and Completeness": 20,
            "Technical Skills": 20,
            "Projects and Practical Work": 25,
            "Education": 15,
            "Readability and Formatting": 10,
            "Achievements and Certifications": 10
        }
        st.markdown("### What each category measures")
        category_explanations = {
            "Structure and Completeness": "Checks for common resume sections and a detectable email address.",
            "Technical Skills": "Checks for the technical skill keywords listed in the scoring rules.",
            "Projects and Practical Work": "Checks for project-related terms, action words, tools and outcome language.",
            "Education": "Checks for education wording and common degree or institution terms.",
            "Readability and Formatting": "Uses extracted word count and line breaks as simple text-based indicators.",
            "Achievements and Certifications": "Checks for achievement and certification-related keywords."
        }
        for category, marks in score_result["category_scores"].items():
            maximum = maximum_scores.get(category, 100)
            with st.container(border=True):
                st.write(f"**{category}**")
                st.write(f"{marks} / {maximum} points")
                st.progress(marks / maximum if maximum else 0)
                st.caption(category_explanations.get(category, ""))

    with career_tab:
        st.markdown("### Career keyword matches")
        st.caption(
            "These are the three roles with the highest keyword overlap against the resume text. "
            "A missing keyword does not prove that you lack that skill."
        )
        for item in recommendations[:3]:
            with st.container(border=True):
                st.subheader(item["role"])
                st.metric("Keyword alignment", f'{item["score"]}%')
                st.progress(item["score"] / 100)
                matched_col, missing_col = st.columns(2)
                with matched_col:
                    st.markdown("**Keywords found**")
                    st.write(", ".join(item["matched"]) if item["matched"] else "No matching keywords detected.")
                with missing_col:
                    st.markdown("**Keywords to consider**")
                    st.write(", ".join(item["missing"]) if item["missing"] else "All listed keywords were detected.")
        st.caption(
            "Career recommendations use basic keyword matching, not semantic analysis "
            "or a measure of actual skill proficiency."
        )

    with text_tab:
        st.markdown("### Extracted resume text")
        st.caption("Review the text extracted from your uploaded PDF or DOCX file.")
        st.text_area(
            "Extracted content",
            original_text,
            height=350,
            label_visibility="collapsed"
        )


# ==========================================
# PROFESSIONAL SIDEBAR NAVIGATION
# ==========================================

def navigate_to(page):
    st.session_state["main_navigation"] = page


# ==========================================
# PROFESSIONAL SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        "## CareerMate AI"
    )

    st.caption("CAREER DEVELOPMENT PLATFORM")

    st.divider()

    # Keep your existing navigation code below this line

    # USER INFORMATION
    st.markdown("##### ACCOUNT")

    st.markdown(
        f"""
        <div style="
            background-color: #1E293B;
            padding: 13px;
            border-radius: 10px;
            margin-bottom: 20px;
        ">
            <div style="
                color: #FFFFFF;
                font-size: 15px;
                font-weight: 600;
            ">
                {st.session_state.user_name}
            </div>
            <div style="
                color: #94A3B8;
                font-size: 12px;
                margin-top: 5px;
                word-break: break-word;
            ">
                {st.session_state.user_email}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # NAVIGATION
    st.markdown("##### MAIN MENU")

    navigation_pages = [
        "Dashboard",
        "Resume Intelligence",
        "Career Path Explorer",
        "Skills & Development",
        "Application Studio",
        "Career Coach",
        "My Profile",
        "About"
    ]

    if st.session_state.get("main_navigation") not in navigation_pages:
        st.session_state["main_navigation"] = "Dashboard"

    selected_page = st.radio(
        "Navigation",
        navigation_pages,
        key="main_navigation",
        label_visibility="collapsed"
    )

    st.divider()

    # LOGOUT
    st.markdown("##### ACCOUNT SETTINGS")

    if st.button(
        "Logout",
        use_container_width=True,
        type="secondary",
        key="sidebar_logout"
    ):

        for key in [
            "logged_in",
            "user_id",
            "user_name",
            "user_email",
            "resume_text",
            "resume_name",
            "resume_analyzed",
            "career_chat",
            "career_chat_user_id",
            "pending_question"
        ]:

            st.session_state.pop(key, None)

        st.session_state.logged_in = False

        st.rerun()

    st.markdown("""
        <div style="
            padding-top: 15px;
            text-align: center;
            color: #94A3B8;
            font-size: 11px;
        ">
            CareerMate AI<br>
            Your Career Development Companion
        </div>
    """, unsafe_allow_html=True)


# ==========================================
# PROFESSIONAL DASHBOARD
# ==========================================

if selected_page == "Dashboard":

    # Dashboard welcome section
    st.markdown("""
    <div class="dashboard-hero">
        <div class="hero-label">CAREERMATE AI | CAREER DEVELOPMENT</div>
        <h1>Build Your Career With Confidence.</h1>
        <p>
            Your career journey starts here. Analyse your resume, discover
            suitable IT career paths and develop the skills needed to move forward.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Dashboard overview
    st.markdown("## Your Career Overview")
    st.caption("A quick look at your career development activity.")

    history = get_resume_history(st.session_state.user_id)

    total_analyses = len(history)
    latest_score = history[0][1] if history else 0
    resume_status = "Analysed" if st.session_state.resume_analyzed else "Not uploaded"

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric("Resume Status", resume_status)

    with metric2:
        st.metric("Latest Resume Score", f"{latest_score}/100" if history else "N/A")

    with metric3:
        st.metric("Total Resume Reviews", total_analyses)

    st.divider()

    # Main actions
    st.markdown("## Get Started")
    st.caption("Choose a tool to continue your career development.")

    resume_col, career_col = st.columns(2, gap="large")

    with resume_col:
        with st.container(border=True):
            st.markdown("### Resume Intelligence")
            st.write(
                "Review your resume structure, scoring breakdown, "
                "career keyword matches and improvement opportunities."
            )

            if st.session_state.resume_analyzed:
                st.success(f"Resume analysed: {st.session_state.resume_name}")
                button_label = "View Resume Review"
            else:
                st.info("Your resume has not been analysed yet.")
                button_label = "Start Resume Review"

            st.button(
                button_label,
                key="dashboard_resume_review",
                width="stretch",
                on_click=navigate_to,
                args=("Resume Intelligence",)
            )

    with career_col:
        with st.container(border=True):
            st.markdown("### Career Path Explorer")
            st.write(
                f"Explore {len(career_details)} IT career paths. "
                "Compare responsibilities, required skills, tools and projects."
            )

            st.caption("Discover career opportunities that match your interests.")

            st.button(
                "Explore Career Paths",
                key="dashboard_explore_careers",
                width="stretch",
                on_click=navigate_to,
                args=("Career Path Explorer",)
            )

    # Additional tools
    st.markdown("## Your CareerMate Tools")
    st.caption("Explore the other tools available on your career development journey.")

    tool_col1, tool_col2, tool_col3 = st.columns(3, gap="medium")

    with tool_col1:
        with st.container(border=True):
            st.markdown("### Skills & Development")
            st.write("Identify skill gaps and plan your professional growth.")

    with tool_col2:
        with st.container(border=True):
            st.markdown("### Application Studio")
            st.write("Prepare application documents and interview questions.")

    with tool_col3:
        with st.container(border=True):
            st.markdown("### Career Coach")
            st.write("Get AI-powered guidance for IT career development.")

    st.divider()

    # Resume history
    st.markdown("## Resume Analysis History")
    st.caption("Review your previous resume analysis results.")

    if history:

        for resume_name, score, analysis_date in history:

            with st.container(border=True):

                col1, col2, col3 = st.columns([2, 1, 2])

                col1.write(f"**{resume_name}**")
                col2.metric("Score", f"{score}/100")
                col3.write(str(analysis_date))

    else:
        st.info(
            "No previous resume analyses found. "
            "Upload your resume in Resume Intelligence to get started."
        )

# ==========================================
# RESUME ANALYZER PAGE
# ==========================================

elif selected_page == "Resume Intelligence":

    # ==========================================
    # PAGE HEADER
    # ==========================================

    st.markdown("""
    <div class="dashboard-hero">
        <div class="hero-label">CAREERMATE AI | RESUME ANALYSIS</div>
        <h1>Resume Intelligence</h1>
        <p>
            Evaluate your resume, identify improvement opportunities
            and understand how effectively your professional experience
            is presented.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # ==========================================
    # RESUME UPLOAD
    # ==========================================

    st.markdown("## Upload Your Resume")

    st.caption(
        "Upload your resume to receive a structured review "
        "of its content, sections and career readiness."
    )

    with st.container(border=True):

        resume_upload()

    # ==========================================
    # RESUME ANALYSIS
    # ==========================================

    if st.session_state.get("resume_analyzed", False):

        st.divider()

        st.markdown("## Analysis Results")

        st.success(
            f"Successfully analysed: {st.session_state.resume_name}"
        )

        analyze_resume()

    else:

        st.divider()

        st.markdown("## What You Will Receive")

        col1, col2, col3 = st.columns(3)

        with col1:
            with st.container(border=True):
                st.markdown("### Resume Score")
                st.write(
                    "Evaluate the overall quality and completeness "
                    "of your resume."
                )

        with col2:
            with st.container(border=True):
                st.markdown("### Section Overview")
                st.write(
                    "Identify the sections present in your resume "
                    "and those requiring attention."
                )

        with col3:
            with st.container(border=True):
                st.markdown("### Improvement Areas")
                st.write(
                    "Discover opportunities to improve your "
                    "resume presentation."
                )

        st.info(
            "Upload and analyse your resume to view your "
            "personalized results."
        )



elif selected_page == "Career Path Explorer":

    # ==========================================
    # PAGE HEADER
    # ==========================================

    st.markdown("""
    <div class="dashboard-hero">
        <div class="hero-label">CAREERMATE AI | CAREER DISCOVERY</div>
        <h1>Explore Your Career Path</h1>
        <p>
            Discover IT career opportunities, understand the skills
            required and build a roadmap towards your professional goals.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # ==========================================
    # CAREER SELECTION
    # ==========================================

    st.markdown("## Discover Career Opportunities")

    st.caption(
        "Select an IT career role to explore its responsibilities, "
        "technical requirements and learning opportunities."
    )

    selected_role = st.selectbox(
        "Select your target career",
        list(career_details.keys())
    )

    details = career_details[selected_role]
    required_skills = career_roles[selected_role]

    st.divider()

    # ==========================================
    # ROLE OVERVIEW
    # ==========================================

    st.markdown("## Career Overview")

    with st.container(border=True):

        st.subheader(selected_role)

        st.write(details["description"])

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Required Technical Skills",
                len(required_skills)
            )

        with col2:
            st.metric(
                "Recommended Projects",
                len(details["projects"])
            )

    # ==========================================
    # JOB RESPONSIBILITIES
    # ==========================================

    st.markdown("## Job Responsibilities")

    with st.container(border=True):

        for index, item in enumerate(details["responsibilities"], start=1):

            st.markdown(f"**{index}.** {item}")

    # ==========================================
    # TECHNICAL SKILLS
    # ==========================================

    st.markdown("## Required Technical Skills")

    st.caption(
        "Core technical competencies associated with this career role."
    )

    cols = st.columns(3)

    for index, skill in enumerate(required_skills):

        with cols[index % 3]:

            st.success(skill.title())

    # ==========================================
    # SOFT SKILLS
    # ==========================================

    st.markdown("## Important Soft Skills")

    with st.container(border=True):

        soft_cols = st.columns(2)

        for index, skill in enumerate(details["soft_skills"]):

            with soft_cols[index % 2]:

                st.write(f"**{skill}**")

    st.divider()

    # ==========================================
    # TOOLS AND TECHNOLOGIES
    # ==========================================

    st.markdown("## Tools & Technologies")

    st.caption(
        "Technologies and platforms commonly used in this career."
    )

    tool_cols = st.columns(3)

    for index, tool in enumerate(details["tools"]):

        with tool_cols[index % 3]:

            with st.container(border=True):

                st.markdown(f"**{tool}**")

    st.divider()

    # ==========================================
    # LEARNING ROADMAP
    # ==========================================

    st.markdown("## Your Learning Roadmap")

    st.caption(
        "Follow these learning stages to gradually develop "
        "the skills required for your selected career."
    )

    for index, step in enumerate(details["roadmap"], start=1):

        with st.container(border=True):

            col1, col2 = st.columns([1, 10])

            with col1:
                st.markdown(f"### {index:02d}")

            with col2:
                st.write(step)

    st.divider()

    # ==========================================
    # PRACTICAL PROJECTS
    # ==========================================

    st.markdown("## Recommended Practical Projects")

    st.caption(
        "Build practical experience through projects related "
        "to your selected career."
    )

    project_cols = st.columns(2)

    for index, project in enumerate(details["projects"]):

        with project_cols[index % 2]:

            with st.container(border=True):

                st.markdown(f"**Project {index + 1}**")

                st.write(project)

    st.divider()

    # ==========================================
    # RESUME MATCHING
    # ==========================================

    st.markdown("## Your Resume Match")

    st.caption(
        "Compare your resume keywords with the technical "
        "skills required for this career."
    )

    if st.session_state.get("resume_analyzed", False):

        resume_text = st.session_state.get(
            "resume_text", ""
        ).lower()

        matched = [
            skill for skill in required_skills
            if skill.lower() in resume_text
        ]

        not_found = [
            skill for skill in required_skills
            if skill.lower() not in resume_text
        ]

        match_score = (
            round(len(matched) / len(required_skills) * 100)
            if required_skills else 0
        )

        with st.container(border=True):

            st.metric(
                "Resume Keyword Alignment",
                f"{match_score}%"
            )

            st.progress(match_score / 100)

            st.caption(
                f"{len(matched)} out of {len(required_skills)} "
                "required skill keywords found."
            )

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### Skills Found")

            if matched:

                for skill in matched:
                    st.success(skill.title())

            else:

                st.info("No matching keywords found.")

        with col2:

            st.markdown("### Skills to Explore")

            if not_found:

                for skill in not_found:
                    st.warning(skill.title())

            else:

                st.success("All listed skill keywords were found.")

        st.info(
            "This is a basic keyword comparison, not an ATS score. "
            "A missing keyword does not necessarily mean you lack "
            "the corresponding skill."
        )

    else:

        with st.container(border=True):

            st.info(
                "Upload and analyse your resume in Resume Intelligence "
                "to view your career keyword alignment."
            )




elif selected_page == "Skills & Development":

    # ==========================================
    # PAGE HEADER
    # ==========================================

    st.markdown("""
    <div class="dashboard-hero">
        <div class="hero-label">CAREERMATE AI | SKILL DEVELOPMENT</div>
        <h1>Skills & Development</h1>
        <p>
            Identify your existing technical strengths, discover
            skill gaps and understand what you need to develop
            for your chosen IT career.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # ==========================================
    # RESUME VALIDATION
    # ==========================================

    if not st.session_state.get("resume_analyzed", False):

        with st.container(border=True):

            st.warning(
                "Resume analysis is required before performing "
                "skill gap analysis."
            )

            st.info(
                "Please visit Resume Intelligence, upload your resume "
                "and complete the analysis first."
            )

    else:

        # ==========================================
        # CAREER SELECTION
        # ==========================================

        st.markdown("## Select Your Target Career")

        st.caption(
            "Choose a career role to compare your resume "
            "against its required technical skills."
        )

        selected_role = st.selectbox(
            "Target career",
            list(career_roles.keys())
        )

        resume_lower = st.session_state.get(
            "resume_text", ""
        ).lower()

        required = career_roles[selected_role]

        # ==========================================
        # SKILL MATCHING
        # ==========================================

        matched = [
            skill for skill in required
            if skill.lower() in resume_lower
        ]

        missing = [
            skill for skill in required
            if skill.lower() not in resume_lower
        ]

        score = (
            round(len(matched) / len(required) * 100)
            if required else 0
        )

        st.divider()

        # ==========================================
        # SKILL ALIGNMENT OVERVIEW
        # ==========================================

        st.markdown("## Your Skill Alignment")

        with st.container(border=True):

            metric1, metric2, metric3 = st.columns(3)

            with metric1:
                st.metric(
                    "Skill Alignment",
                    f"{score}%"
                )

            with metric2:
                st.metric(
                    "Skills Found",
                    len(matched)
                )

            with metric3:
                st.metric(
                    "Skills to Explore",
                    len(missing)
                )

            st.markdown("**Overall Skill Alignment**")

            st.progress(score / 100)

            st.caption(
                f"You have {len(matched)} matching skills "
                f"out of {len(required)} required skills for "
                f"the {selected_role} role."
            )

        # ==========================================
        # SKILLS COMPARISON
        # ==========================================

        st.markdown("## Technical Skills Comparison")

        st.caption(
            "Review the skills identified in your resume "
            "and the skills you may want to develop."
        )

        col1, col2 = st.columns(2, gap="large")

        with col1:

            with st.container(border=True):

                st.markdown("### Skills Found")

                st.caption(
                    "Skills identified through resume keyword matching."
                )

                if matched:

                    for skill in matched:

                        st.success(skill.title())

                else:

                    st.info(
                        "No matching skill keywords were found."
                    )

        with col2:

            with st.container(border=True):

                st.markdown("### Skills to Explore")

                st.caption(
                    "Required skill keywords not detected in your resume."
                )

                if missing:

                    for skill in missing:

                        st.warning(skill.title())

                else:

                    st.success(
                        "All listed skill keywords were found."
                    )

        st.divider()

        # ==========================================
        # DEVELOPMENT RECOMMENDATIONS
        # ==========================================

        st.markdown("## Your Development Focus")

        if missing:

            st.info(
                "Consider developing the following skills "
                "to strengthen your preparation for this career."
            )

            for index, skill in enumerate(missing, start=1):

                with st.container(border=True):

                    st.markdown(
                        f"**Development Area {index}**"
                    )

                    st.write(
                        f"Focus on learning and practising {skill.title()}."
                    )

        else:

            st.success(
                "Your resume contains all the required skill keywords "
                "for this selected role."
            )

        # ==========================================
        # IMPORTANT NOTE
        # ==========================================

        st.divider()

        st.caption(
            "Note: This analysis uses keyword matching. "
            "A missing keyword does not necessarily mean you lack "
            "that skill. It may simply not be mentioned in your resume. "
            "The alignment percentage is not an ATS score."
        )


# ==========================================
# ABOUT PAGE
# ==========================================

elif selected_page == "Application Studio":

    st.markdown("""
    <div class="dashboard-hero">
        <div class="hero-label">CAREERMATE AI | JOB APPLICATIONS</div>
        <h1>Application Studio</h1>
        <p>
            Prepare professional application documents and strengthen
            your interview preparation with career-focused assistance.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("## Application Assistance")

    st.caption(
        "Create and improve the documents needed for your job applications."
    )

    render_application_assistant()


elif selected_page == "Career Coach":

    st.markdown("""
    <div class="dashboard-hero">
        <div class="hero-label">CAREERMATE AI | PERSONAL CAREER GUIDANCE</div>
        <h1>Your AI Career Coach</h1>
        <p>
            Get personalized guidance on IT careers, technical skills,
            learning roadmaps and interview preparation.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    render_ai_career_assistant()


elif selected_page == "My Profile":

    st.markdown("""
    <div class="dashboard-hero">
        <div class="hero-label">CAREERMATE AI | ACCOUNT</div>
        <h1>My Profile</h1>
        <p>
            View your account information and track your
            resume analysis activity.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # PERSONAL INFORMATION

    st.markdown("## Personal Information")

    with st.container(border=True):

        st.write(f"**Full Name:** {st.session_state.user_name}")

        st.write(f"**Email Address:** {st.session_state.user_email}")

    # RESUME STATISTICS

    history = get_resume_history(st.session_state.user_id)

    total_resumes = len(history)

    average_score = round(
        sum(row[1] for row in history) / total_resumes, 1
    ) if total_resumes else 0

    highest_score = max(
        (row[1] for row in history), default=0
    )

    st.markdown("## Resume Performance Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Resumes Analysed", total_resumes)

    with col2:
        st.metric("Average Score", f"{average_score}/100")

    with col3:
        st.metric("Highest Score", f"{highest_score}/100")

    st.divider()

    # RESUME HISTORY

    st.markdown("## Recent Resume Activity")

    if history:

        for resume_name, score, analysis_date in history:

            with st.container(border=True):

                col1, col2 = st.columns([2, 1])

                with col1:
                    st.write(f"**{resume_name}**")
                    st.caption(str(analysis_date))

                with col2:
                    st.metric("Resume Score", f"{score}/100")

    else:

        st.info(
            "No resume analysis activity found. "
            "Upload your resume to get started."
        )


elif selected_page == "About":

    st.markdown("""
    <div class="dashboard-hero">
        <div class="hero-label">CAREERMATE AI | PROJECT INFORMATION</div>
        <h1>About CareerMate AI</h1>
        <p>
            An AI-powered career development platform designed
            to support IT students and fresh graduates.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # PROJECT OVERVIEW

    st.markdown("## Project Overview")

    with st.container(border=True):

        st.write(
            "CareerMate AI is a career assistance platform that helps "
            "IT students and fresh graduates analyse their resumes, "
            "explore career opportunities, identify skill gaps and "
            "prepare for job applications."
        )

        st.write(
            "The platform combines Python-based application logic, "
            "resume analysis techniques and a locally running language "
            "model to provide career-related assistance."
        )

    # PROJECT FEATURES

    st.markdown("## Key Features")

    features = [
        (
            "Resume Intelligence",
            "Resume upload, text extraction, section identification "
            "and rule-based resume scoring."
        ),
        (
            "Career Path Explorer",
            "Information about nine IT career roles, responsibilities, "
            "technical skills and learning roadmaps."
        ),
        (
            "Skills & Development",
            "Keyword-based comparison of resume skills with "
            "career requirements."
        ),
        (
            "Application Studio",
            "Assistance with cover letters, application emails "
            "and interview preparation."
        ),
        (
            "Career Coach",
            "AI-powered career guidance using a locally running "
            "Llama 3.2 model."
        )
    ]

    for title, description in features:

        with st.container(border=True):

            st.markdown(f"**{title}**")

            st.write(description)

    # TECHNOLOGY STACK

    st.markdown("## Technology Stack")

    technologies = [
        ("Python", "Core application logic"),
        ("Streamlit", "Web application interface"),
        ("PyMuPDF", "PDF text extraction"),
        ("python-docx", "DOCX text extraction"),
        ("SQLite", "Database management"),
        ("bcrypt", "Password hashing"),
        ("Ollama", "Local language model execution"),
        ("Llama 3.2 3B", "AI-powered career conversations"),
        ("Requests", "Communication with Ollama API")
    ]

    tech_cols = st.columns(3)

    for index, (technology, purpose) in enumerate(technologies):

        with tech_cols[index % 3]:

            with st.container(border=True):

                st.markdown(f"**{technology}**")

                st.caption(purpose)

    st.divider()

    st.caption(
        "CareerMate AI | AI-Powered Career Development Platform"
    )

    st.info(
        "Developed as a final-year academic project."
    )



# ==========================================
# FOOTER
# ==========================================
st.divider()

st.caption(
    "© 2026 CareerMate AI | Your career journey starts here."
)