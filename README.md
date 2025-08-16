# Website Summarizer with LangChain & Groq

This app summarizes the content of any website URL using LangChain and Groq LLM.

## Features
- Enter any website URL and get a concise summary (300 words)
- Powered by LangChain and Groq's Gemma2-9b-it model
- Simple Streamlit interface

## Setup
1. **Clone the repository**
2. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```
3. **Set your GROQ API key**:
   - Create a `.env` file in the project folder
   - Add:
     ```
     GROQ_API_KEY=your_groq_api_key_here
     ```
4. **Run the app**:
   ```powershell
   streamlit run app.py
   ```

## Usage
- Enter a valid website URL in the input box
- Click "Summarize Website"
- View the summary below

## Requirements
- Python 3.8+
- See `requirements.txt` for all dependencies

## Notes
- Only website summarization is supported (YouTube support removed)
- For best results, use public, accessible URLs

---
Made with LangChain, Groq, and Streamlit.
