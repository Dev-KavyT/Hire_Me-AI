# HireMeAI 🤖

### Your Resume. Your AI. Your Story.

**HireMeAI** is an AI-powered resume chatbot that transforms a traditional resume into an interactive conversation. Instead of simply reading a candidate's resume, users can ask questions in natural language and receive relevant answers powered by Large Language Models (LLMs).

---

## ✨ Overview

HireMeAI makes candidate information more accessible through an intelligent conversational interface.

Upload or configure a candidate's resume, ask questions about their skills, education, experience, and background, and let the AI generate answers based on the available resume information.


## 🚀 Features

- **AI-Powered Conversations:** Ask questions about a candidate in natural language.
- **Resume Parsing:** Extract and structure information from PDF resumes.
- **Context-Aware Responses:** Generate answers using the candidate's resume as context.
- **Structured Resume Data:** Organize candidate details using Pydantic models.
- **Interactive Chat Interface:** Clean, responsive frontend with a conversational experience.
- **FastAPI Backend:** Handle chat requests and AI processing through REST APIs.

---

## 🛠️ Tech Stack

| Layer | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| AI / LLM | Groq API, GPT-OSS-20B |
| Data Validation | Pydantic |
| PDF Processing | pypdf |
| Environment Management | uv, python-dotenv |

---

## 🏗️ Architecture

```text
                 USER
                   |
                   v
          Frontend Chat Interface
             (HTML, CSS, JS)
                   |
                   v
             FastAPI Backend
                   |
                   v
             PDF Processing
                (pypdf)
                   |
                   v
             Resume Parsing
              (Groq LLM)
                   |
                   v
           Structured Resume Data
                   |
                   v
          Context-Aware AI Chat
                   |
                   v
             Response to User
```

---

## 📂 Project Structure

```text
HireMeAI/
│
├── backend/
│   ├── main.py
│   └── Kavya_Halani_1.pdf
│
├── frontend/
│   └── index.html
│
├── main.py
├── pyproject.toml
├── uv.lock
├── .python-version
├── .gitignore
└── README.md
```

---

## ⚙️ Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Dev-KavyT/Hire_Me-AI.git
cd Hire_Me-AI
```

### 2. Install Dependencies

Make sure Python and [uv](https://docs.astral.sh/uv/) are installed.

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file inside the `backend/` directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

**Important:** Never commit your `.env` file or expose your API key publicly.

### 4. Configure the Resume

Place the candidate's PDF resume inside the `backend/` directory and configure the backend to read its path.

The actual resume is intentionally excluded from this repository for privacy.

### 5. Start the Backend

From the project root:

```bash
uv run --directory backend uvicorn main:app --reload
```

Backend runs at:

`http://127.0.0.1:8000`

Explore the API documentation at:

`http://127.0.0.1:8000/docs`

### 6. Start the Frontend

Open another terminal:

```bash
cd frontend
python -m http.server 5500
```

Open the application at:

`http://localhost:5500`

---

## 🔌 API Endpoint

### `POST /chat`

Accepts a user's question and returns an AI-generated answer based on the configured resume.

**Request Body**

```json
{
  "que": "What are the candidate's technical skills?"
}
```

**Response**

```json
{
  "answer": "The candidate has experience with ..."
}
```

---

## 🔐 Privacy & Security

- API credentials are stored in environment variables.
- Personal resume files are excluded from version control.
- The chatbot is designed to answer using information available in the configured resume.

---

## 🔮 Future Improvements

- Support for uploading multiple resumes.
- Dynamic resume selection.
- Recruiter dashboard for candidate evaluation.
- Conversation history and session management.
- Deployment with a cloud-hosted backend and frontend.
- Improved resume analysis and candidate insights.

---

## 👩‍💻 Author

**Developed by [Dev-KavyT](https://github.com/Dev-KavyT)**

---

⭐ If you find this project interesting, consider giving it a star!
