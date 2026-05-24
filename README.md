#  AI Resume-to-Job Gap Analyzer

**👉 [CLICK HERE TO TRY THE LIVE APP!](https://ai-resume-to-job-gap-analyzer-app-xjwqz8ehtdvzy59ze468ly.streamlit.app/)**

A customized AI Agent designed to help job seekers bypass Applicant Tracking Systems (ATS) by instantly identifying missing keywords and skills in their resumes.

Built using **Python**, **Streamlit**, and the **Google Gemini 2.5 Flash API**.

##  Features
*   **Intelligent Keyword Matching:** Acts as an expert Technical Recruiter, comparing candidate resumes against targeted Job Descriptions.
*   **Strict AI Guardrails:** Includes programmatic length-validation to prevent API compute waste on empty or fragmented inputs.
*   **Privacy-First Architecture:** No hardcoded data. Resumes disappear when the session ends, and the application requires a dynamic API key input from the user, ensuring credentials and private data remain completely secure. 

##  Technology Stack
*   **Backend and LLM:** Python 3, Google GenAI SDK (gemini-2.5-flash)
*   **Frontend and Hosting:** Streamlit, Streamlit Community Cloud

##  How to Run Locally
1. Clone this repository to your local machine.
2. Ensure you have Python installed.
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
