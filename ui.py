import streamlit as st
import httpx
import asyncio

st.set_page_config(page_title="Autonomous Coder", layout="wide")
st.title("Autonomous Agentic Debugger")

task= st.text_area("What should I build/solve?", placeholder="e.g. Generate a prime number list up to 100 and find the sum.")

if st.button("Initialise Agent"):
    if task:
        with st.status("Agent is working...", expanded=True) as status:
            with httpx.Client() as client:
                response= client.post("http://127.0.0.1:8000/solve", data={"task": task}, timeout=120.0)
                data= response.json()

                for i, attempt in enumerate(data['history']):
                    st.subheader(f"Attempt {i+1} ({attempt['status']})")
                    st.code(attempt['code'], language='python')
                    if attempt['status']=='error':
                        st.error(F"Error encountered: {attempt['output']}")
                    else:
                        st.success(f"Execution Output: {attempt['output']}")

                status.update(label="Task Completed!", state="complete", expanded=False)

    else:
        st.warning("Please enter a task.")