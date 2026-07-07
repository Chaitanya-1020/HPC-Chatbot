"""
streamlit_app.py

Professional Streamlit UI
C-DAC HPC AI Assistant
"""

# ===========================================================
# Standard Library
# ===========================================================

import sys
import time
from pathlib import Path

# ===========================================================
# Project Root
# ===========================================================

ROOT = Path(__file__).resolve().parents[1]

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# ===========================================================
# Third Party
# ===========================================================

import streamlit as st

# ===========================================================
# UI Imports
# ===========================================================

from ui.styles import (
    load_css,
    header,
    footer
)

from ui.sidebar import render_sidebar

from ui.chat import (
    initialize_chat,
    render_chat,
    welcome,
    clear_chat,
    add_user_message,
    add_assistant_message,
    stream_assistant_response
)

from ui.components import (
    retrieved_documents_panel,
    source_badges,
    export_markdown
)

# ===========================================================
# Backend
# ===========================================================

from rag.chatbot import ask

# ===========================================================
# Page Config
# ===========================================================

st.set_page_config(
    page_title="C-DAC HPC AI Assistant",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===========================================================
# Load UI
# ===========================================================

load_css()

header()

# ===========================================================
# Sidebar
# ===========================================================

settings = render_sidebar()

# ===========================================================
# Session
# ===========================================================

initialize_chat()

if "last_result" not in st.session_state:
    st.session_state.last_result = None

# ===========================================================
# Clear Chat
# ===========================================================

if settings["clear"]:
    clear_chat()
    st.rerun()

# ===========================================================
# Layout
# ===========================================================

chat_column = st.container()

# ===========================================================
# Chat Panel
# ===========================================================

with chat_column:

    if len(st.session_state.messages) == 0:
        welcome()

    render_chat()

    if st.session_state.last_result:

        st.divider()

        retrieved_documents_panel(
            st.session_state.last_result["retrieved_docs"]
        )

    question = st.chat_input(
        "Ask anything about HPC, TOP500, Green500..."
    )

    if question:

        # -------------------------------
        # User Message
        # -------------------------------

        add_user_message(question)

        with st.chat_message("user", avatar="👤"):
            st.markdown(question)

        # -------------------------------
        # Ask RAG
        # -------------------------------

        start = time.perf_counter()

        with st.spinner("🤔 Thinking..."):

            result = ask(question)

        elapsed = round(
            time.perf_counter() - start,
            2
        )

        answer = result["answer"]
        sources = result["sources"]
        retrieved_docs = result["retrieved_docs"]
        metrics = result["metrics"]

        metrics["total_time"] = elapsed

        # -------------------------------
        # Streaming Response
        # -------------------------------

        stream_assistant_response(
            answer,
            sources,
            retrieved_docs,
            elapsed
        )

        add_assistant_message(
            answer,
            sources,
            retrieved_docs,
            elapsed
        )

        st.session_state.last_result = result

        st.rerun()



# ===========================================================
# Export Chat
# ===========================================================

if st.session_state.messages:

    md = export_markdown(
        st.session_state.messages
    )

    st.download_button(
        "📄 Export Markdown",
        md,
        file_name="chat.md",
        mime="text/markdown"
    )

# ===========================================================
# Footer
# ===========================================================

footer()




