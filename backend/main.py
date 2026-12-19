
import os
import json
import base64
from fastapi import FastAPI
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
from pypdf import PdfReader
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()
client = Groq(
    api_key = os.getenv("GROQ_API_KEY")
)
MODEL = "openai/gpt-oss-20b"

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "https://hireme-ai-frontend-nu.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Parse Resume

class Experience(BaseModel):
    company: str | None = None
    role: str | None = None
    duration: str | None = None
    description: str | None = None
    skills_used: list[str] = []

class Resume(BaseModel):
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    total_experience_years: float | None = None
    skills: list[str] = []
    Expirences: list[Experience]
    education: list[str] = []
    certifications: list[str] = []
    projects: list[str] = []

resume_schema = Resume.model_json_schema()

class ChatRequest(BaseModel):
    que: str


def askCandidate(que: str, resume: Resume):

    system_prompt = f"""
You are an AI assistant representing a job candidate named Kavya.

Below is everything you know about the candidate.

{resume.model_dump_json(indent=2)}
The person given is a BOY!! remember this!!
Rules:

1. Answer only using this information.

2. Never hallucinate.

3. If information is unavailable,
say

"I don't have enough information to answer that."

4. Be professional.

5. Answer as if HR is interviewing this candidate.
"""

    response = client.chat.completions.create(

        model=MODEL,

        messages=[

            {
                "role": "system",
                "content": system_prompt
            },

            {
                "role": "user",
                "content": que
            }

        ]

    )

    return response.choices[0].message.content


def parse_resume(resume_text):
    system_prompt = f"""
    You are an expert resume parser.
    
    Extract information from the resume based on its meaning,
    not only based on exact section headings.    
    Different resumes may use different headings.    
    For example:
    - Experience
    - Professional Experience
    - Work History
    - Employment
    - Internships
    
    These may all contain relevant experience.
        
    Skills may also appear in the skills section, work experience,
    internships or projects.
    
    Return ONLY valid JSON matching this schema:
    
    {resume_schema}
    
    Important rules:
    
    1. Do not invent information.
    2. If a value is not available, return null.
    3. If a list has no information, return an empty list.
    4. Include internships inside experiences.
    5. Extract skills mentioned across the entire resume.
    """

    user_prompt = f"""
    Parse the following resume:
    {resume_text}
    """
    message_system = {
        "role": "system",
        "content": system_prompt
    }
    message_user = {
        "role": "user",
        "content": user_prompt
    }
    messages = [message_system, message_user]
    response_format = {
        "type": "json_object"
    }
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        response_format=response_format,
    )
    raw_data = response.choices[0].message.content
    data = json.loads(raw_data)
    resume = Resume(**data)
    return resume


# PDF loading for local and Render deployment

def get_resume_pdf_path():
    secret_file = Path("/etc/secrets/resume_base64.txt")

    if secret_file.exists():
        encoded_data = secret_file.read_text().strip()

        pdf_path = Path("/tmp/Kavya_Halani_1.pdf")
        pdf_path.write_bytes(base64.b64decode(encoded_data))

        return pdf_path

    return Path(__file__).resolve().parent / "Kavya_Halani_1.pdf"


# pdf_ko_extract

def read_pdf(file_path: Path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text = text + page_text + "\n"
    return text


@app.get("/")
def home():
    #resume_text = read_pdf(Path("Kavya_Halani_1.pdf"))
    #resume = parse_resume(resume_text)
    #print(resume.model_dump_json(indent=2))
    return {
        "Message": "Ye toh home page hai"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    resume_path = get_resume_pdf_path()
    resume_text = read_pdf(resume_path)
    resume = parse_resume(resume_text)
    answer = askCandidate(request.que, resume)
    return {
        "answer": answer
    }
