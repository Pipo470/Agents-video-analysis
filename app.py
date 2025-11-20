import os
from dotenv import load_dotenv
import streamlit as st
from agno.agent import Agent
from agno.models.google import Gemini
from agno.media import Video, Image
from agno.tools.duckduckgo import DuckDuckGoTools
from pathlib import Path
import tempfile

# Load environment variables from .env file
load_dotenv()

# Read the API key from environment variables
gemini_api_key = os.getenv("GEMINI_API_KEY")

# Set page title and icon
st.set_page_config(
    page_title='u_agent',
    page_icon="👀",
    layout="centered"
)

st.title("Multimodal Search Agent 🔍")

# ---- Initialize Agent -----
# Cache the agent to preserve its state across user interactions
@st.cache_resource
def initialize_agent(api_key):
    """Initializes and returns the Agno agent."""
    return Agent(
        name="Multimodal Analyst",
        model=Gemini(id="gemini-2.5-flash", api_key=api_key), # Using 1.5-flash for better performance
        markdown=True,
        tools=[DuckDuckGoTools()]
    )

# Main application logic
if not gemini_api_key:
    st.error("⚠️ GEMINI_API_KEY not found in .env file")
else:
    agent = initialize_agent(gemini_api_key)

    st.header("Upload a video or image for analysis")

    # File uploader for videos and images
    uploaded_file = st.file_uploader(
        "Upload a file", type=['mp4', 'mov', 'avi', 'png', 'jpg', 'jpeg']
    )

    # Initialize chat history in session state if it doesn't exist
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display media if a file has been uploaded
    if uploaded_file is not None:
        # Store the file in session state to persist it across reruns
        st.session_state.uploaded_file = uploaded_file
        file_type = uploaded_file.type
        if 'video' in file_type:
            st.video(uploaded_file)
        elif 'image' in file_type:
            st.image(uploaded_file)

    # Display past chat messages from history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Handle user input via chat interface
    if prompt := st.chat_input("Ask a question about the uploaded file..."):
        # Add user message to history and display it
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Check if a file has been uploaded before processing
        if "uploaded_file" not in st.session_state:
            st.warning("Please upload a video or image file first.")
            st.stop()

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                media_object = None
                media_kwargs = {}
                
                # Only pass the media object on the first message of a chat session
                if len(st.session_state.messages) == 1:
                    file = st.session_state.uploaded_file
                    
                    if 'video' in file.type:
                        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
                            tmp_file.write(file.getvalue())
                            media_object = Video(filepath=tmp_file.name)
                        media_kwargs['videos'] = [media_object]
                    elif 'image' in file.type:
                        media_object = Image(content=file.getvalue())
                        media_kwargs['images'] = [media_object]

                try:
                    result = agent.run(prompt, **media_kwargs)
                    response = result.content
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    st.error(f"An error occurred: {e}")
                finally:
                    # Clean up temporary video file if it exists
                    if isinstance(media_object, Video) and Path(media_object.filepath).exists():
                        Path(media_object.filepath).unlink()