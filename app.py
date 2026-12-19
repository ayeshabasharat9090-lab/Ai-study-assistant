import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI Study Assistant", page_icon="📚")
st.title("📚 AI Study Assistant")
st.write("Apna topic likho, AI tumhe samjhayega, summarize karega aur MCQs banayega.")

try:
    api_key = st.secrets["GROQ_API_KEY"]
except:
    api_key = st.sidebar.text_input("Groq API Key dalo:", type="password")

if not api_key:
    st.warning("Pehle Groq API Key dalo. Sidebar me hai.")
    st.stop()

client = Groq(api_key=api_key)
MODEL = "openai/gpt-oss-20b"

def ask_ai(prompt):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

tab1, tab2, tab3, tab4 = st.tabs(["Explain Topic", "Summarize", "MCQs", "AI Chat"])

with tab1:
    st.subheader("1. Koi bhi Topic Samjho")
    topic = st.text_input("Topic likho, e.g. Photosynthesis, Banker's Algorithm")
    level = st.selectbox("Level:", ["School", "College", "Beginner - Bilkul Easy"])
    if st.button("Explain Karo"):
        if topic:
            with st.spinner("AI soch raha hai..."):
                prompt = f"Explain {topic} in very simple easy English for {level} student. Use examples, bullet points. Keep it short."
                st.write(ask_ai(prompt))
        else:
            st.error("Pehle topic likho")

with tab2:
    st.subheader("2. Lamba Text Chota Karo")
    text = st.text_area("Yahan apna text / notes paste karo", height=200)
    if st.button("Summarize Karo"):
        if text:
            with st.spinner("Summarize ho raha hai..."):
                prompt = f"Summarize this text in simple bullet points, keep main ideas only:\n\n{text}"
                st.write(ask_ai(prompt))
        else:
            st.error("Pehle text paste karo")

with tab3:
    st.subheader("3. 5 MCQs Banao")
    content = st.text_area("Topic ya notes yahan likho, MCQs isi se banenge", height=150)
    if st.button("MCQs Banao"):
        if content:
         with st.spinner("MCQs ban rahe hain..."):
                prompt = f"Make exactly 5 MCQs from this content. Each MCQ has 4 options A, B, C, D and at the end give Answer Key. Content: {content}"
                st.write(ask_ai(prompt))
        else:
            st.error("Pehle content likho")

with tab4:
    st.subheader("4. AI se Puchho")
    if "messages" not in st.session_state:
        st.session_state.messages = []
    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])
    q = st.chat_input("Koi bhi sawal pucho...")
    if q:
        st.session_state.messages.append({"role": "user", "content": q})
        st.chat_message("user").write(q)
        with st.spinner("AI jawab likh raha hai..."):
            ans = ask_ai(f"You are a helpful study assistant. Answer in simple easy language: {q}")
            st.session_state.messages.append({"role": "assistant", "content": ans})
            st.chat_message("assistant").write(ans)
