
"""
chat.py

Professional Chat Components
C-DAC HPC AI Assistant
"""

from __future__ import annotations

import time
from datetime import datetime
from typing import List

import streamlit as st


# ==========================================================
# Session State
# ==========================================================

def initialize_chat():

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "chat_started" not in st.session_state:
        st.session_state.chat_started = False


# ==========================================================
# Timestamp
# ==========================================================

def current_timestamp():

    return datetime.now().strftime("%H:%M")


# ==========================================================
# Add User Message
# ==========================================================

def add_user_message(text: str):

    st.session_state.messages.append(

        {
            "role": "user",

            "content": text,

            "timestamp": current_timestamp()

        }

    )


# ==========================================================
# Add Assistant Message
# ==========================================================

def add_assistant_message(

    text: str,

    sources: List[str] | None = None,

    retrieved_docs: List[str] | None = None,

    latency: float | None = None,

):

    st.session_state.messages.append(

        {

            "role": "assistant",

            "content": text,

            "timestamp": current_timestamp(),

            "sources": sources or [],

            "retrieved_docs": retrieved_docs or [],

            "latency": latency

        }

    )


# ==========================================================
# Clear Chat
# ==========================================================

def clear_chat():

    st.session_state.messages = []

    st.session_state.chat_started = False

# ==========================================================
# User Bubble
# ==========================================================

def render_user_message(message):

    with st.chat_message("user", avatar="👤"):

        st.markdown(message["content"])

        st.caption(f"🕒 {message['timestamp']}")


# ==========================================================
# Assistant Bubble
# ==========================================================

def render_assistant_message(message, idx):

    with st.chat_message("assistant", avatar="🤖"):

        st.markdown(message["content"])

        # ---------------------------------------
        # Timestamp + Response Time
        # ---------------------------------------

        col1, col2 = st.columns([4, 1])

        with col1:

            st.caption(f"🕒 {message['timestamp']}")

        with col2:

            latency = message.get("latency")

            if latency is not None:

                st.caption(f"⚡ {latency:.2f}s")

        # ---------------------------------------
        # Sources
        # ---------------------------------------

        sources = message.get("sources", [])

        if sources:

            with st.expander("📚 Sources", expanded=False):

                for source in sorted(set(sources)):

                    st.markdown(f"- **{source}**")

        # ---------------------------------------
        # Retrieved Documents
        # ---------------------------------------

        docs = message.get("retrieved_docs", [])

        if docs:

            with st.expander("📄 Retrieved Documents"):

                for index, doc in enumerate(docs, start=1):

                    st.markdown(f"### {index}")

                    st.write(doc)

                    st.divider()

        # ---------------------------------------
        # Feedback + Copy
        # ---------------------------------------

        c1, c2, c3 = st.columns([1, 1, 6])

        with c1:

            st.button(

                "👍",

                key=f"up_{idx}"

            )

        with c2:

            st.button(

                "👎",

                key=f"down_{idx}"

            )

        with c3:

            st.code(

                message["content"],

                language=None

            )
# ==========================================================
# Render Chat History
# ==========================================================

def render_chat():

    if len(st.session_state.messages) == 0:

        st.info(

            "👋 Welcome to the C-DAC HPC AI Assistant.\n\n"
            "Try asking:\n"
            "- What processor does Frontier use?\n"
            "- Compare Frontier and El Capitan.\n"
            "- Which country has the fastest supercomputer?"

        )

        return

    for idx, message in enumerate(st.session_state.messages):

        if message["role"] == "user":

            render_user_message(message)

        else:

            render_assistant_message(message, idx)
# ==========================================================
# Streaming Effect
# ==========================================================

def stream_text(text: str, speed: float = 0.015):

    placeholder = st.empty()

    output = ""

    cursor = "▌"

    words = text.split()

    for word in words:

        output += word + " "

        placeholder.markdown(output + cursor)

        time.sleep(speed)

    placeholder.markdown(output)

    return output
# ==========================================================
# Streaming Assistant
# ==========================================================

def stream_assistant_response(

    answer,

    sources=None,

    retrieved_docs=None,

    latency=None

):

    with st.chat_message("assistant", avatar="🤖"):

        final_answer = stream_text(answer)

        # -----------------------------
        # Time
        # -----------------------------

        c1, c2 = st.columns([4, 1])

        with c1:

            st.caption(f"🕒 {current_timestamp()}")

        with c2:

            if latency:

                st.caption(f"⚡ {latency:.2f}s")

        # -----------------------------
        # Sources
        # -----------------------------

        if sources:

            with st.expander("📚 Sources"):

                for source in sorted(set(sources)):

                    st.markdown(f"- **{source}**")

        # -----------------------------
        # Retrieved Docs
        # -----------------------------

        if retrieved_docs:

            with st.expander("📄 Retrieved Documents"):

                for i, doc in enumerate(retrieved_docs):

                    st.markdown(f"### Document {i+1}")

                    st.write(doc)

                    st.divider()

        # -----------------------------
        # Copy Answer
        # -----------------------------

        st.code(

            final_answer,

            language=None

        )

        # -----------------------------
        # Feedback
        # -----------------------------

        c1, c2 = st.columns(2)

        with c1:

            st.button(

                "👍 Helpful",

                key=f"helpful_{hash(final_answer)}"

            )

        with c2:

            st.button(

                "👎 Needs Improvement",

                key=f"bad_{hash(final_answer)}"

            )
# ==========================================================
# Thinking
# ==========================================================

def thinking():

    return st.spinner("🤔 Thinking...")

# ==========================================================
# Welcome Screen
# ==========================================================

def welcome():

    st.markdown("""

# 👋 Welcome

Ask anything about

- TOP500
- Green500
- Frontier
- Fugaku
- HPC Architecture
- Interconnects
- Benchmarks

### Example Questions

- Which country has the fastest supercomputer?

- Compare Frontier and El Capitan.

- Explain Slingshot Interconnect.

- What processor does Frontier use?

""")