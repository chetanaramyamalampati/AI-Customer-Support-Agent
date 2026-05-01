# AI-Customer-Support-Agent

## Project Overview
Classify customer tickets, retrieve FAQ answers, draft support responses, and escalate complex issues.

## Features
- Clean Streamlit user interface
- Modular Python source code
- Sample data and reusable project structure
- Ready for GitHub upload
- Easy to extend with OpenAI, Gemini, Claude, or local models

## Tech Stack
streamlit, pandas, scikit-learn, python-dotenv, openai

## Folder Structure
```text
AI-Customer-Support-Agent/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
├── src/
├── data/sample/
├── docs/
├── notebooks/
└── screenshots/
```

## Installation
```bash
git clone <your-repo-url>
cd AI-Customer-Support-Agent
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

For Mac/Linux:
```bash
source venv/bin/activate
```

## Run the App
```bash
streamlit run app.py
```

## Environment Variables
Create a `.env` file using `.env.example`.

## Future Improvements
- Add authentication
- Add database storage
- Add better LLM integration
- Add Docker deployment
- Add unit tests
- Add cloud deployment on AWS/Azure/GCP

## Resume Bullet Point
Built `AI-Customer-Support-Agent`, an AI-powered application using Python, Streamlit, NLP/ML workflows, and modular backend services to automate real-world business tasks.
