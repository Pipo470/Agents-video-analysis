import os
from dotenv import load_dotenv

import streamlit as st
from agno.agent import Agent
from agno.models.google import Gemini
from agno.media import Video
from agno.tools.duckduckgo import DuckDuckGoTools
import time
from pathlib import Path
import tempfile


# Lets load the Gemini API Key
load_dotenv()

# Read the API key from .env file
gemini_api_key = os.getenv("GEMINI_API_KEY")


# set page title
st.set_page_config(
    page_title='u_agent',
    page_icon="👀",
    layout="centered"
)

st.title("Multimodal Search Agent 🔍")

# ---- Initialize Agent -----
@st.cache_resource
def initialize_agent(api_key):
    return Agent(
        name="Multimodal Analyst",
        model=Gemini(id="gemini-2.5-flash", api_key=api_key),
        markdown=True,
        tools=[DuckDuckGoTools()]
    )
# Check if key exists
if not gemini_api_key:
    st.error("⚠️ GEMINI_API_KEY not found in .env file")
else:
    agent = initialize_agent(gemini_api_key)

    st.header("Upload a video for analysis")

    # File uploader
    uploaded_file = st.file_uploader("Upload a video file", type=['mp4', 'mov', 'avi'])
    
    if uploaded_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
            tmp_file.write(uploaded_file.read())
            video_path = tmp_file.name
    
        st.video(video_path)
    
        user_prompt = st.text_area(
            "What would you like to know?",
            placeholder="Ask a question related to the video, and our AI agent will analyze it and search the web if needed",
            help="You can ask questions about the video content and get relevant information from the web"
        )
    
        if st.button("Analyze & Research"):
            if not user_prompt:
                st.warning("Please enter your question.")
            else:
                try:
                    with st.spinner("Processing video and researching...."):
                        video = Video(filepath=video_path)
    
                        prompt = f"""
                        First analyze this video and then answer the following question using both
                        the video analysis and web research: {user_prompt}
    
                        Provide a comprehensive response focusing on practical, actionable information.
                        """
    
                        result=agent.run(prompt, videos=[video])
    
                        st.subheader("Result")
                        st.markdown(result.content)
    
                except Exception as e:
                    st.error(f'An error occurred: {str(e)}')
                finally:
                    Path(video_path).unlink(missing_ok=True)
    else:
        st.info('Please upload a video to begin analysis.')

st.markdown("""
            <style>
            .stTextArea textarea {
                height:100px;
            }
            </style>
            """, unsafe_allow_html=True)                        