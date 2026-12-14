# CareerMate AI

### AI-Powered Career Development Platform for IT Students and Fresh Graduates

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Open%20CareerMate%20AI-blue?style=for-the-badge)](https://careermate-ai-sh5gsjfrwekaf52hdf6kmh.streamlit.app/)

**Try the application:** https://careermate-ai-sh5gsjfrwekaf52hdf6kmh.streamlit.app/

CareerMate AI is an AI-powered career development platform designed to help IT students and fresh graduates analyse their resumes, explore career opportunities, identify skill gaps and prepare for job applications.

## Features

- **Dashboard:** Centralized career development dashboard.
- **Resume Intelligence:** Upload and analyse PDF and DOCX resumes.
- **Career Path Explorer:** Explore nine IT career roles and their required skills.
- **Skills & Development:** Identify existing skills and areas for improvement.
- **Application Studio:** Generate cover letters, application emails and interview questions.
- **Career Coach:** Gemini-powered AI career guidance.
- **User Authentication:** Registration and login using bcrypt.
- **Resume History:** Track previous resume analyses.
- **Chat History:** Save and review Career Coach conversations.

## Application Screenshots

### Login Page
![Login Page](screenshots/login.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Resume Intelligence
![Resume Analysis](screenshots/resume.png)

### Career Explorer
![Career Explorer](screenshots/career-explorer.png)

### Skills & Development
![Skills](screenshots/skills.png)

### Application Studio
![Application Studio](screenshots/application-studio.png)

### Career Coach
![Career Coach](screenshots/career-coach.png)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Web interface |
| SQLite / PostgreSQL | Database |
| bcrypt | Password hashing |
| PyMuPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| Google Gemini API | AI-powered career guidance |
| Requests | API integration |
| Pandas, NumPy | Data processing |
| Plotly | Visualizations |
| Pytest | Testing |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/adhithyabalan/CareerMate-AI.git
```

### 2. Navigate to the project folder

```bash
cd CareerMate-AI
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.streamlit/secrets.toml` file:

```toml
GEMINI_API_KEY = "your_gemini_api_key"
```

Never upload your API key or secrets file to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

## Project Structure

```text
CareerMate_AI/
│
├── app.py
├── auth.py
├── database.py
├── ai_career_assistant.py
├── application_assistant.py
├── resume_scorer.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    ├── login.png
    ├── dashboard.png
    ├── resume.png
    ├── career-explorer.png
    ├── skills.png
    ├── application-studio.png
    └── career-coach.png
```

## Future Enhancements

- Semantic resume matching using AI embeddings.
- OCR support for scanned resumes.
- Live job listing integration.
- Advanced personalized career recommendations.
- Improved interview preparation.

## Developer

**Adhithya Balan**

GitHub: [adhithyabalan](https://github.com/adhithyabalan)

## Project Status

CareerMate AI is an actively developed career development platform featuring resume intelligence, career exploration, skills assessment, application assistance and Gemini-powered career guidance.

---

**Explore CareerMate AI:** [Launch Live Application](https://careermate-ai-sh5gsjfrwekaf52hdf6kmh.streamlit.app/)