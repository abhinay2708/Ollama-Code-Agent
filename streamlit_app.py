import streamlit as st
from agent import create_agent

st.title("Ollama Code Agent 🦙")
st.sidebar.success("Running locally with Ollama — no API key required!")

# Select task type
task_type = st.radio("Select task type", ("Write code", "Explain code"))
language = st.text_input("Programming language (e.g. python, javascript, c++)")

if task_type == "Write code":
    user_input = st.text_area("Describe the programming task you want the agent to perform")
else:
    user_input = st.text_area("Paste the code you want explained")

if st.button("Submit"):
    if not language or not user_input:
        st.warning("Please provide both the programming language and the task/code.")
    else:
        agent = create_agent()
        if task_type == "Write code":
            prompt = f"Write {language} code to: {user_input}"
        else:
            prompt = f"Explain the following {language} code:\n{user_input}"

        with st.spinner("Processing with Ollama..."):
            try:
                response = agent.invoke({"input": prompt})
                result = response.content if hasattr(response, "content") else str(response)

                tab1, tab2 = st.tabs(["🔧 Code", "📘 Explanation"])

                if "```" in result:
                    parts = result.split("```")
                    code_lang = parts[1].split("\n")[0] if "\n" in parts[1] else language
                    code_block = "\n".join(parts[1].split("\n")[1:])
                    explanation = "\n".join(parts[2:]) if len(parts) > 2 else ""

                    with tab1:
                        st.code(code_block, language=code_lang)
                    with tab2:
                        st.markdown(explanation.strip(), unsafe_allow_html=True)
                else:
                    with tab2:
                        st.markdown(result, unsafe_allow_html=True)

            except Exception as e:
                st.error(f"Error invoking the agent: {e}")
                
st.markdown("""
    <hr style="margin-top: 3em;"/>
    <div style='text-align: center; font-size: 0.9em; color: #7f8c8d;'>
        Built by Abhinay | Powered by LangChain & Ollama<br>
        <a href='https://github.com/yourusername' target='_blank'>GitHub</a> • 
        <a href='https://www.linkedin.com/in/yourprofile' target='_blank'>LinkedIn</a>
    </div>
""", unsafe_allow_html=True)