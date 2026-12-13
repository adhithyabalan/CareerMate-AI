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

##  Project Status

Developed as a final-year academic project.

````

Save using `Ctrl + S`.

---

## Step 2 – Add screenshots

Now let's make your GitHub repository visually attractive.

### 1. Create a folder

Inside your `CareerMate_AI` folder, create:

`screenshots`

### 2. Take screenshots of your application

Run your application:

```powershell
streamlit run app.py
````

Capture these seven screens:

| Screenshot | What to capture        |
| ---------- | ---------------------- |
| 1          | Login and registration |
| 2          | Dashboard              |
| 3          | Resume Intelligence    |
| 4          | Career Path Explorer   |
| 5          | Skills & Development   |
| 6          | Application Studio     |
| 7          | Career Coach           |

On Windows, press `Win + Shift + S` to capture screenshots.

Save them inside the screenshots folder with these names:

```text
screenshots/
    login.png
    dashboard.png
    resume.png
    career-explorer.png
    skills.png
    application-studio.png
    career-coach.png
```

### 3. Display screenshots in README

After uploading the screenshots, add this section to your README:

```markdown
## 📸 Application Screenshots

### Login Page
![Login](screenshots/login.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Resume Intelligence
![Resume](screenshots/resume.png)

### Career Path Explorer
![Career Explorer](screenshots/career-explorer.png)

### Skills & Development
![Skills](screenshots/skills.png)

### Application Studio
![Application Studio](screenshots/application-studio.png)

### Career Coach
![Career Coach](screenshots/career-coach.png)
```

---

## Step 3 – Upload README and screenshots to GitHub

Open VS Code terminal.

Run:

```powershell
git add README.md screenshots
```

Then:

```powershell
git commit -m "Add project documentation and screenshots"
```

Then:

```powershell
git push origin main
```

Open your repository:

[CareerMate AI on GitHub](https://github.com/adhithyabalan/CareerMate-AI?utm_source=chatgpt.com)

You should now see your README and screenshots.

---

## Step 4 – Deploy your live application

We'll use Community Cloud.



1. Open [Streamlit Community Cloud](https://share.streamlit.io/?utm_source=chatgpt.com).
2. Sign in using GitHub.
3. Click **Create app**.
4. Select your repository: `CareerMate-AI`.
5. Select branch: `main`.
6. Main file path: `app.py`.
7. Click **Deploy**.

### Important: Career Coach deployment

Your current Career Coach connects to:

```python
OLLAMA_URL = "http://localhost:11434/api/chat"
```

This works on your computer, but not directly on Streamlit Cloud.

You'll need to configure a hosted AI model API or separately host Ollama before Career Coach can work online.

Also, your SQLite database is local, so we'll need persistent cloud database storage for reliable multi-user accounts.

---

## Your next task

Complete these three things first:

1. Create `README.md`.
2. Create the `screenshots` folder.
3. Capture and save your seven screenshots.

**Then tell me when they're ready.** I'll guide you through uploading them and deploying the live application.

Your final portfolio will have:

- GitHub repository link.
- Professional project documentation.
- Application screenshots.
- Live application link.

These will make CareerMate AI much more presentable on your CV.
## 📸 Application Screenshots

### Login Page
![Login](screenshots/login.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Resume Intelligence
![Resume](screenshots/resume.png)

### Career Path Explorer
![Career Explorer](screenshots/career-explorer.png)

### Skills & Development
![Skills](screenshots/skills.png)

### Application Studio
![Application Studio](screenshots/application-studio.png)

### Career Coach
![Career Coach](screenshots/career-coach.png)