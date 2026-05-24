# 💼 AI Resume-to-Job Gap Analyzer

A customized AI Agent designed to help job seekers bypass Applicant Tracking Systems (ATS) by instantly identifying missing keywords and skills in their resumes.

Built using **Python**, **Streamlit**, and the newly released **Google Gemini 2.5 Flash API**.

##  Features
*   **Intelligent Keyword Matching:** Acts as an expert Technical Recruiter, comparing candidate resumes against targeted Job Descriptions.
*   **Strict RAG Guardrails:** Includes programmatic length-validation to prevent API compute waste on empty or fragment inputs.
*   **Privacy-First Architecture:** No hardcoded data. Resumes disappear when the session ends, and the application requires a dynamic API key input from the user, ensuring the host's credentials remain secure. 

##  Technology Stack
*   Python 3
*   Streamlit (Frontend Framework)
*   Google GenAI SDK (gemini-2.5-flash)

##  How to Run Locally
1. Clone this repository to your local machine.
2. Ensure you have Python installed.
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt