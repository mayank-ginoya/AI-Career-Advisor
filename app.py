import streamlit as st
import pandas as pd
import google.generativeai as genai
import os
import time
from dotenv import load_dotenv
from run_recorder import CapstoneRunRecorder

# Load environment variables
load_dotenv()

# Configure Gemini AI
genai.configure(api_key="YOUR_GEMINI_API_KEY_HERE")  # Replace with your actual API key or use os.getenv

# Initialize run recorder
if 'recorder' not in st.session_state:
    st.session_state['recorder'] = CapstoneRunRecorder()

def get_career_advice(skills, goals):
    """
    Generate career advice using Gemini AI.
    """
    # model = genai.GenerativeModel('gemini-pro')
    model = genai.GenerativeModel('gemini-2.5-flash-lite')  # Fastest & Free
    # model = genai.GenerativeModel('gemini-1.5-flash')  # ✅ Free & Fast
    prompt = f"Given the skills: {skills} and career goals: {goals}, provide a detailed roadmap for an AI Engineer role."
    
    start_time = time.time()
    response = model.generate_content(prompt)
    execution_time = time.time() - start_time
    
    # Log the execution
    st.session_state['recorder'].log_metric("gemini_response_time", execution_time)
    
    return response.text

# --- UI Layout ---
st.set_page_config(page_title="AI Career Advisor", layout="wide")

st.title("🚀 Smart Career Advisor AI")
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.header("Assess Your Skills")
    skills_input = st.text_area("Enter your skills (comma separated):", placeholder="e.g. Python, SQL, Machine Learning")
    goals_input = st.text_input("What is your dream role?", placeholder="e.g. Senior MLE, Data Scientist")
    
    if st.button("Generate Roadmap"):
        if skills_input and goals_input:
            # Start recording run
            st.session_state['recorder'].start_run()
            st.session_state['recorder'].log_input("skills", skills_input)
            st.session_state['recorder'].log_input("goals", goals_input)
            
            with st.spinner("Analyzing your profile..."):
                try:
                    advice = get_career_advice(skills_input, goals_input)
                    st.session_state['advice'] = advice
                    st.session_state['recorder'].log_output(advice, stage="career_advice")
                except Exception as e:
                    st.session_state['recorder'].log_error(e, "get_career_advice")
                    st.error(f"Error: {str(e)}")
            
            # End recording run
            st.session_state['recorder'].end_run()
            st.success("✅ Run recorded!")
        else:
            st.warning("Please fill in both fields!")

with col2:
    st.header("Your AI Roadmap")
    if 'advice' in st.session_state:
        st.write(st.session_state['advice'])
    else:
        st.info("Your personalized roadmap will appear here.")

st.markdown("---")
st.caption("Powered by GenAI Mastery - Day 30 Capstone")

# --- Run History Section ---
if st.checkbox("📊 View Run History"):
    st.subheader("Recorded Runs")
    runs = st.session_state['recorder'].get_all_runs()
    
    if runs:
        for run in runs[-5:]:  # Show last 5 runs
            with st.expander(f"Run {run['run_id']}"):
                col_a, col_b = st.columns(2)
                with col_a:
                    st.write(f"**Start Time:** {run['timestamp_start']}")
                    st.write(f"**Inputs:** {len(run['inputs'])}")
                    if run['inputs']:
                        for key, val in run['inputs'].items():
                            st.write(f"  - {key}: {val['value'][:100]}")
                
                with col_b:
                    st.write(f"**Outputs:** {len(run['outputs'])}")
                    st.write(f"**Metrics:** {len(run['metrics'])}")
                    if run['metrics']:
                        for key, val in run['metrics'].items():
                            st.write(f"  - {key}: {val['value']:.2f}")
                
                if run['outputs']:
                    st.write("**Output Preview:**")
                    for output in run['outputs']:
                        st.write(f"*({output['stage']})*: {output['content'][:200]}...")
                
                if run['errors']:
                    st.warning(f"**Errors:** {len(run['errors'])}")
                    for error in run['errors']:
                        st.write(f"- {error['type']}: {error['message']}")
        
        # Export button
        if st.button("📥 Export Runs to CSV"):
            st.session_state['recorder'].export_csv_summary("capstone_run_summary.csv")
            st.success("Runs exported to capstone_run_summary.csv")
    else:
        st.info("No runs recorded yet.")
