# app.py
import streamlit as st
from dotenv import load_dotenv
import os
from openai import OpenAI
from pypdf import PdfReader

# 🔹 Step 1: Load .env file
load_dotenv()

# 🔹 Step 2: Check API key
api_key = os.getenv("OPENAI_API_KEY")
st.write("Your OpenAI API key is loaded:", bool(api_key))  # Will show True if key is loaded
print("OPENAI_API_KEY:", api_key)  # Optional: shows key in terminal for debugging

if not api_key:
    st.error("OpenAI API key not found. Check your .env file!")
    st.stop()

# 🔹 Step 3: Initialize OpenAI client
client = OpenAI(api_key=api_key)

# 🔹 Step 4: Streamlit UI
st.title("📊 BI RAG Assistant")
st.write("Upload your BI Dashboard PDF and ask questions about it.")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")
question = st.text_input("Ask a question")

if st.button("Get Answer"):
    if uploaded_file and question:
        # 🔹 Extract text from PDF
        reader = PdfReader(uploaded_file)
        text = ""
        for page in reader.pages:
            text += page.extract_text()

        # 🔹 Send to OpenAI LLM
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a BI dashboard assistant."},
                    {"role": "user", "content": f"Here is dashboard data:\n{text}\n\nQuestion: {question}"}
                ]
            )

            st.write("### Answer:")
            st.write(response.choices[0].message.content)

        except Exception as e:
            st.error(f"Error from OpenAI API: {e}")

    else:
        st.warning("Please upload a PDF and enter a question.")
