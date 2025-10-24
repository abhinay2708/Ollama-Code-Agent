# 🧠 Ollama Code Agent App

## 📘 Project Overview

The **Ollama Code Agent App** is an intelligent coding assistant built using **LangChain**, **Streamlit**, and **Ollama models**.
It allows users to interact with a local LLM (Large Language Model) to **generate, debug, and explain Python code** directly from a web interface.
The app provides a simple chat-based interface to communicate with the LLM, making it easy to explore AI-assisted development without relying on cloud APIs.

---

## 📊 Dataset Information

This project doesn’t rely on a structured dataset.
Instead, it uses **natural language prompts** provided by the user to generate responses through the Ollama model.
You can fine-tune or expand functionality by connecting local documents, knowledge bases, or APIs.

---

## 🧰 Tools & Technologies Used

| Category                         | Tools / Libraries                                                             |
| -------------------------------- | ----------------------------------------------------------------------------- |
| **Language**               | Python 3.10+                                                                  |
| **Framework**              | Streamlit                                                                     |
| **LLM Framework**          | LangChain, LangGraph                                                          |
| **Model Runtime**          | Ollama                                                                        |
| **Core Libraries**         | `langchain`, `langchain-ollama`, `langgraph`, `pandas`, `streamlit` |
| **Environment Management** | Virtualenv / venv                                                             |

---

## ⚙️ Project Workflow

1. **User Input:**The user enters a query or code-related request in the Streamlit interface.
2. **LLM Processing:**The input is sent to the **Ollama model** through LangChain’s `ChatOllama` integration.
3. **Agent Execution:**A custom LangChain agent interprets the user’s request and executes the required reasoning or coding steps.
4. **Response Display:**
   The model’s structured output (code, explanation, or answer) is displayed instantly in the Streamlit app.

---

## 📈 Dashboard / Visualization

The **Streamlit dashboard** includes:

- 💬 **Chat Interface:** for interacting with the local Ollama LLM.
- 🧠 **Real-time code generation:** Python snippets, debugging tips, or explanations.
- 📜 **History Panel (optional):** shows previous prompts and responses.

You can further enhance it by integrating:

- Code execution sandbox
- Chat memory
- Local document retrieval (RAG)

---

## 💡 Key Learnings

- Understanding how **LangChain Agents** and **Ollama models** can be integrated for offline AI development.
- Managing **dependencies and version compatibility** between `langchain`, `langgraph`, and `ollama`.
- Building and deploying an interactive **LLM-powered app** using Streamlit.
- Using virtual environments to isolate complex AI dependencies.

---

## 🚀 Future Improvements

- Add support for **multiple LLM models** (e.g., Mistral, Llama 3).
- Include **RAG (Retrieval-Augmented Generation)** to enhance code context understanding.
- Implement **multi-turn conversation memory**.
- Add **voice input and text-to-speech** integration.
- Deploy as a local desktop app using `Streamlit Cloud` or `Docker`.

---

## 📬 Contact

**👤 Author:** Abhinay Mahato

- **Email**: abhinaymahato10@gmail.cm
- **LinkedIn**: [linkedin.com/in/abhinay-mahato-a23b6b367](https://www.linkedin.com/in/abhinay-mahato-a23b6b367)
- **GitHub**: https://github.com/abhinay2708

> ⚡ *Run local, think global — build your own AI Code Assistant with open-source power.*
>
