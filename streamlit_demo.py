from langchain_groq import ChatGroq
import streamlit as st

st.title("Ask Anything")

with st.sidebar:
    st.title("Provide your API Key")
    API_KEY = st.text_input("Enter your API Key", type="password")
if not API_KEY:
    st.info("Please enter your API key to continue")
    st.stop()


llm=ChatGroq(model="llama-3.3-70b-versatile", api_key=API_KEY)


question = st.text_input("Enter the question:")

if question:
    response = llm.invoke(question)
    st.write(response.content)