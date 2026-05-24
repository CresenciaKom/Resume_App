import streamlit as st
from google import genai

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="AI Resume Analyzer", page_icon="💼", layout="centered")

# --- SIDEBAR  ---
with st.sidebar:
    st.header("⚙️ Configuration")
    st.write("To run this app locally, enter your Gemini API Key.")
    api_key_input = st.text_input("Gemini API Key", type="password")
    st.markdown("[Get a free API Key here](https://aistudio.google.com/app/apikey)")

# --- MAIN PAGE HEADER ---
st.title("💼 AI Resume-to-Job Gap Analyzer")
st.markdown("""
Welcome! This AI agent acts as a Technical Recruiter. 
Paste your resume and the target Job Description below. The AI will cross-reference 
them and give you 3-5 specific keywords/skills you need to add to beat ATS systems.
""")

# --- INPUT FIELDS (No hardcoded data!) ---
resume_text = st.text_area("📋 Paste Candidate Resume here:", height=200)
job_desc_text = st.text_area("🎯 Paste Job Description here:", height=200)

# --- CORE LOGIC & BUTTON ---
if st.button("🚀 Run ATS Gap Analysis", type="primary", use_container_width=True):
    
    # 1. Guardrail: Check for API Key
    if not api_key_input:
        st.error("🛑 GUARDRAIL TRIGGERED: Please enter a Google Gemini API key in the sidebar.")
    
    # 2. Guardrail: Check word counts (50+ words required)
    elif len(resume_text.split()) < 50:
        st.error("🛑 GUARDRAIL TRIGGERED: Resume is too short. Please paste a full resume.")
        
    elif len(job_desc_text.split()) < 50:
        st.error("🛑 GUARDRAIL TRIGGERED: Job Description is too short. Please paste a real JD.")
        
    # 3. All clear! Run the tool
    else:
        with st.spinner("🤖 AI is reading your resume and analyzing the job requirements..."):
            try:
                # Securely initialize client with the key entered in the UI
                client = genai.Client(api_key=api_key_input)
                
                # The AI Prompt
                ai_prompt = f"""
                Act as an expert technical recruiter and Resume Gap Analyzer. 
                Please scan the Job Description provided below for required skills and keywords, 
                and cross-reference them against the Candidate's Resume. 
                
                Give me a bulleted list of the top 3-5 missing keywords or skills the candidate 
                needs to add to their resume to beat the ATS software. Format cleanly and politely.

                JOB DESCRIPTION: \n{job_desc_text}\n
                CANDIDATE RESUME: \n{resume_text}
                """
                
                # Call Gemini
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=ai_prompt,
                )
                
                # Output success and results to the UI!
                st.success("Analysis Complete!")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"⚠️ API Error: Something went wrong trying to contact the AI: {e}")