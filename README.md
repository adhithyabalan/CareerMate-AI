# CareerMate AI&#x20;

### AI-Powered Career Development Platform for IT Students and Fresh Graduates

CareerMate AI is an AI-powered career development platform designed to help IT students and fresh graduates analyse their resumes, explore career opportunities, identify skill gaps and prepare for job applications.

##  Features

- **Dashboard:** Centralized career development dashboard.
- **Resume Intelligence:** Upload and analyse PDF and DOCX resumes.
- **Career Path Explorer:** Explore nine IT career roles and their required skills.
- **Skills & Development:** Identify skills found and skills to improve.
- **Application Studio:** Generate cover letters, application emails and interview questions.
- **Career Coach:** AI-powered career guidance using Ollama and Llama 3.2 3B.
- **User Authentication:** Registration and login using SQLite and bcrypt.
- **Resume History:** Track previous resume analyses.

##  Technology Stack

| Technology    | Purpose                  |
| ------------- | ------------------------ |
| Python        | Core application logic   |
| Streamlit     | Web interface            |
| SQLite        | Database                 |
| bcrypt        | Password hashing         |
| PyMuPDF       | PDF text extraction      |
| python-docx   | DOCX text extraction     |
| Ollama        | Local AI model execution |
| Llama 3.2 3B  | Career Coach             |
| Pandas, NumPy | Data processing          |
| Plotly        | Visualizations           |
| Pytest        | Testing                  |

##  Project Structure

```text
CareerMate_AI/
│
├── app.py
├── auth.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── screenshots/
│
└── Other Python modules
```

##  Installation

### 1. Clone the repository

```bash
git clone https://github.com/adhithyabalan/CareerMate-AI.git
```

### 2. Enter the project folder

```bash
cd CareerMate-AI
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download Ollama from:

[https://ollama.com/](https://ollama.com/)

Pull the model:

```bash
ollama pull llama3.2:3b
```

### 5. Run the application

```bash
streamlit run app.py
```

## Future Enhancements

- Semantic resume matching using embeddings.
- OCR support for scanned resumes.
- Live job listing integration.
- Improved AI-powered career recommendations.
- Cloud deployment.
- Advanced resume analysis.

##  Developer

**Adhithya Balan**

GitHub: [https://github.com/adhithyabalan](https://github.com/adhithyabalan)

## Project Status

CareerMate AI is an AI-powered career development platform with resume analysis, career exploration, skill gap analysis, application assistance and AI-powered career guidance.

## 🔮 Future Enhancements

- Semantic resume matching using AI embeddings.
- OCR support for scanned resumes.
- Live job listing integration.
- Cloud-based deployment.
- Advanced personalized career recommendations.
- Improved interview preparation.
## 📸 Application Screenshots

### 1. Login and Registration
![Login Page](screenshots/login.png)

### 2. Dashboard
![Dashboard](screenshots/dashboard.png)

### 3. Resume Intelligence
![Resume Analysis](screenshots/resume.png)

### 4. Career Path Explorer
![Career Explorer](screenshots/career-explorer.png)

### 5. Skills & Development
![Skills Development](screenshots/skills.png)

### 6. Application Studio
![Application Studio](screenshots/application-studio.png)

### 7. Career Coach
![Career Coach](screenshots/career-coach.png)

## 👨‍💻 Developer

**Adhithya Balan**

GitHub: https://github.com/adhithyabalan

---

*CareerMate AI – Helping freshers build their careers with confidence.*
