# 📚 AI Study Assistant
A simple AI-powered Study Assistant that helps students learn more effectively. Built with Python, Streamlit and Groq API.

## Features
1. Explain Topic in simple language
2. Summarize long text
3. Generate 5 MCQs from content
4. AI Chat for questions

## Tech Stack
- Python, Streamlit, Groq API (openai/gpt-oss-20b), Prompt Engineering

## How AI is Integrated
App uses Groq API to connect to LLM. User ka topic ek smart prompt ban ke Groq ko jata hai, Groq jawab bhejta hai, Streamlit usko screen pe dikhata hai. API key Streamlit Secrets me safe rehti hai.

## How to Run
pip install -r requirements.txt
streamlit run app.py