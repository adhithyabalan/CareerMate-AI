# CareerMate AI
### AI-Powered Career Development Platform for IT Students and Fresh Graduates

CareerMate AI is a career development platform designed to help IT students and fresh graduates analyse their resumes, explore career opportunities, identify skill gaps and prepare for job applications using intelligent career assistance.

## Features

- **Dashboard:** Centralized career development dashboard.
- **Resume Intelligence:** Upload and analyse PDF and DOCX resumes.
- **Career Path Explorer:** Explore nine IT career roles and their required skills.
- **Skills & Development:** Identify existing skills and areas for improvement.
- **Application Studio:** Generate professional cover letters, application emails, resume customization reports and interview questions.
- **AI Career Coach:** Personalized career guidance powered by Google Gemini API.
- **User Authentication:** Secure registration and login with bcrypt password hashing.
- **Resume History:** Track previous resume analyses.
- **Chat History:** Save and revisit previous Career Coach conversations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Web application interface |
| Google Gemini API | AI-powered career guidance |
| SQLite | Local database |
| PostgreSQL | Cloud database |
| bcrypt | Password hashing |
| PyMuPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| Requests | Gemini API integration |
| Pandas, NumPy | Data processing |
| Plotly | Data visualization |
| Pytest | Testing |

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
├── .streamlit/
│   └── secrets.toml
│
└── screenshots/
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/adhithyabalan/CareerMate-AI.git
```

### 2. Navigate to the Project Folder

```bash
cd CareerMate-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create a `.streamlit` folder in your project directory and create a `secrets.toml` file inside it.

Add your API key:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Keep your API key private. Never upload `secrets.toml` to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

`http://localhost:8501`

## Database

CareerMate AI supports:

- **SQLite:** Used for local development.
- **PostgreSQL:** Supported for cloud deployment through the `DATABASE_URL` environment variable or Streamlit Secrets.

## Deployment

The application is being prepared for deployment using **Streamlit Community Cloud**.

The cloud version uses Google Gemini API for AI-powered career assistance and PostgreSQL for persistent cloud database storage.

## Future Enhancements

- Semantic resume matching using AI embeddings.
- OCR support for scanned resumes.
- Live job listing integration.
- Advanced personalized career recommendations.
- Improved interview preparation.
- Additional resume analysis capabilities.

## Application Screenshots

<<<<<<< HEAD
CareerMate AI provides an intuitive interface for career development, resume analysis and AI-powered career guidance.

### 1. Login & Registration
![Login](screenshots/login.png)

### 2. Dashboard
![Dashboard](screenshots/dashboard.png)

### 3. Resume Intelligence
![Resume Analysis](screenshots/resume.png)

### 4. Career Explorer
![Career Explorer](screenshots/career-explorer.png)

### 5. Skills & Development
![Skills](screenshots/skills.png)

### 6. Application Studio
![Application Studio](screenshots/application-studio.png)

### 7. AI Career Coach
![Career Coach](screenshots/career-coach.png)
=======
Screenshots of the CareerMate AI application will be added here.
>>>>>>> 425c9ba (Update README and integrate Gemini Career Coach)


## Developer

**Adhithya Balan**

GitHub: [adhithyabalan](https://github.com/adhithyabalan)
<<<<<<< HEAD

## Project Status

CareerMate AI is an actively developed career development platform featuring resume intelligence, career exploration, skills assessment, application assistance and Gemini-powered career guidance.
=======
>>>>>>> 425c9ba (Update README and integrate Gemini Career Coach)

## Project Status

CareerMate AI is an actively developed career development platform featuring resume intelligence, career exploration, skills assessment, application assistance and Gemini-powered career guidance.

