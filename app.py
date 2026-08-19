import tempfile
import streamlit as st
from dotenv import load_dotenv

from agent import create_my_agent

# =========================
# Page Configuration
# =========================

st.set_page_config(
    page_title="Academic Learning Assistant",
    page_icon="🤖",
    layout="wide"
)

# =========================
# Load Environment Variables
# =========================

load_dotenv()

# =========================
# Session State
# =========================

if "agent" not in st.session_state:
    st.session_state.agent = None

if "pdf_loaded" not in st.session_state:
    st.session_state.pdf_loaded = False

if "current_pdf" not in st.session_state:
    st.session_state.current_pdf = None

# =========================
# Create Default Agent
# =========================

if st.session_state.agent is None:
    try:
        st.session_state.agent = create_my_agent()
    except Exception as e:
        st.error(f"Agent initialization failed: {e}")

# =========================
# Title
# =========================

st.title("🤖 Academic Learning Assistant")

st.markdown("""
This AI Assistant supports:

- 📄 PDF Question Answering (RAG)
- 🌦 Weather Information
- 📰 Latest News
- 📚 Wikipedia Search
- 🧮 Calculator
- 🤖 Groq LLM + LangGraph Agent
""")

# =========================
# Sidebar
# =========================

with st.sidebar:

    st.header("📄 Upload PDF")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if uploaded_file is not None:

        if st.session_state.current_pdf != uploaded_file.name:

            try:

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as tmp_file:

                    tmp_file.write(uploaded_file.read())
                    temp_pdf_path = tmp_file.name

                with st.spinner("Processing PDF..."):

                    st.session_state.agent = create_my_agent(
                        temp_pdf_path
                    )

                st.session_state.pdf_loaded = True
                st.session_state.current_pdf = uploaded_file.name

                st.success("PDF loaded successfully!")

            except Exception as e:

                st.error(
                    f"Failed to process PDF:\n{e}"
                )

    st.divider()

    st.subheader("System Status")

    if st.session_state.pdf_loaded:
        st.success("✅ RAG System Active")
    else:
        st.warning("⚠️ No PDF Uploaded")

# =========================
# User Query
# =========================

query = st.text_input(
    "Ask a question",
    placeholder="Example: What is the paper about?"
)

# =========================
# Ask Agent Button
# =========================

if st.button("Ask Agent", use_container_width=True):

    if not query.strip():

        st.warning(
            "Please enter a question."
        )

    else:

        try:

            with st.spinner("Thinking..."):

                response = st.session_state.agent.invoke(
                    {
                        "messages": [
                            {
                                "role": "user",
                                "content": query
                            }
                        ]
                    }
                )

            answer = response["messages"][-1].content

            st.subheader("Agent Response")

            st.write(answer)

            st.success(
                "Request completed successfully."
            )

        except Exception as e:

            st.error(
                f"Agent Error:\n{e}"
            )

# =========================
# Footer
# =========================

st.divider()

st.caption(
    "Built using Streamlit, LangChain, LangGraph, Groq, FAISS, and RAG."
)