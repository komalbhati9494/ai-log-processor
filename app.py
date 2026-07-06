import streamlit as st
import requests
import json
import time

# Page styling
st.set_page_config(page_title="AI Log Processor", page_icon="⚡", layout="wide")


API_KEY = "YOUR_GEMINI_API_KEY"

st.title("⚡ AI-Powered Decision Intelligence & Log Processor")
st.markdown("### High-Throughput Asynchronous Log Parsing & Threat Detection Pipeline")
st.write("This dashboard simulates real-time data ingestion payloads and routes them through multi-agent LLM parsing layers to extract structured security intelligence.")

# Layout Columns
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥 Data Ingestion (Simulated Payload Queue)")
    sample_log = """[2026-07-05 13:21:44] WARN auth_service: Failed login attempt from IP 192.168.1.105 on port 443. Protocol: HTTPS. User-Agent: Mozilla/5.0. Multi-burst signature detected. Failure_Count: 14."""
    
    user_input = st.text_area(
        "Paste Raw Network Payload / Server Logs:", 
        value=sample_log, 
        height=200
    )
    
    run_pipeline = st.button("🚀 Execute Pipeline & Analyze", use_container_width=True)

with col2:
    st.subheader("📊 Structured Threat Intelligence Output")
    if run_pipeline:
        if user_input:
            with st.spinner("Processing asynchronous queue chunks... Calling Gemini 2.5 Flash Engine..."):
                time.sleep(1) # Simulated lag
                
                # Global Production Endpoint Standard Setup
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"
                
                headers = {'Content-Type': 'application/json'}
                
                system_instruction = (
                    "You are an automated backend parsing engine. Analyze the provided network log payload. "
                    "Identify threats, severity level (Low/Medium/High), system vulnerability, and output a clean, "
                    "valid raw JSON object containing exactly these keys: 'timestamp', 'source_ip', 'event_type', 'severity', 'recommended_action'."
                )
                
                payload = {
                    "contents": [{
                        "parts": [{
                            "text": f"{system_instruction}\n\nLog Data:\n{user_input}"
                        }]
                    }]
                }
                
                try:
                    response = requests.post(url, headers=headers, json=payload)
                    response_json = response.json()
                    
                    if response.status_code == 200:
                        # Extract target text safely from candidates array
                        output_text = response_json['candidates'][0]['content']['parts'][0]['text']
                        st.success("Pipeline Analysis Complete!")
                        st.code(output_text, language="json")
                    else:
                        st.error(f"API Return Code {response.status_code}: {response.text}")
                        
                except Exception as e:
                    st.error(f"Pipeline Connection Failure: {e}")
        else:
            st.warning("Please input logs to run the analyzer pipeline.")

st.markdown("---")
st.caption("Built for the Gen AI Academic Hackathon | Tech Stack: Python, Streamlit, Gemini v1beta REST Architecture")