# Multimodal Video and Image Analysis Agent 🔍

An interactive web application built with Streamlit that allows users to upload a video or an image and have a conversation about it. The application uses a powerful AI agent, powered by Google's Gemini model, to analyze the media, answer questions, and perform web searches for additional context.

 
<table>
    <tr>
        <td><img src="image1_running.png" width="200"></td>
        <td><img src="image2_running.png" width="200"></td>
    </tr>
    <tr>
        <td>Streamlit ScreenShot 1</td>
        <td>Streamlit ScreenShot 2</td>
    </tr>
</table>



---

## ✨ Features

- **Multimodal Input:** Supports both video (`.mp4`, `.mov`, `.avi`) and image (`.png`, `.jpg`, `.jpeg`) uploads.
- **Conversational Interface:** Engage in a conversation with the AI agent, which remembers the chat history for the current session.
- **Web Search Integration:** The agent can use DuckDuckGo to search the web for up-to-date information to supplement its analysis.
- **Interactive UI:** Built with Streamlit for a clean, modern, and user-friendly experience.

---

## 🛠️ Setup and Installation

Follow these steps to get the application running on your local machine.

### Prerequisites

- Python 3.8+
- A Google Gemini API Key. You can get one from Google AI Studio.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Create a Virtual Environment

It's highly recommended to use a virtual environment to manage project dependencies.

```bash
# For macOS/Linux
python3 -m venv .venv
source .venv/bin/activate

# For Windows
python -m venv .venv
.venv\Scripts\activate
```

### 3. Create a `requirements.txt` File

Create a file named `requirements.txt` in the root of your project and add the following lines:

```txt
streamlit
python-dotenv
agno
google-genai
ddgs
```

### 4. Install Dependencies

Install all the required packages using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 5. Set Up Environment Variables

Create a file named `.env` in the root of your project. Add your Google Gemini API key to this file.

```
GEMINI_API_KEY="YOUR_API_KEY_HERE"
```

---

## 🚀 Running the Application

Once the setup is complete, you can run the Streamlit app with the following command:

```bash
streamlit run app.py
```

The application will open in a new tab in your web browser. You can now upload a file and start asking questions!