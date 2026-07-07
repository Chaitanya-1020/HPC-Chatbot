"""
components.py

Reusable UI Components
C-DAC HPC AI Assistant
"""

from __future__ import annotations

from datetime import datetime
from typing import List, Dict

import streamlit as st


# ============================================================
# SOURCE BADGES
# ============================================================

def source_badges(sources: List[str]):

    if not sources:
        return

    st.markdown("### 📚 Sources")

    cols = st.columns(min(3, len(sources)))

    for i, source in enumerate(sources):

        with cols[i % len(cols)]:

            st.info(source)


# ============================================================
# RETRIEVED DOCUMENT CARD
# ============================================================

def document_card(index: int, doc: Dict):

    metadata = doc.get("metadata", {})
    content = doc.get("content", "")

    title = metadata.get(
        "system_name",
        f"Document {index}"
    )

    year = metadata.get("year", "Unknown")

    country = metadata.get("country", "Unknown")

    manufacturer = metadata.get("manufacturer", "Unknown")

    with st.expander(f"📄 {title}", expanded=False):

        c1, c2 = st.columns(2)

        with c1:

            st.markdown(f"**Country**")

            st.write(country)

            st.markdown("**Manufacturer**")

            st.write(manufacturer)

        with c2:

            st.markdown("**Year**")

            st.write(year)

            st.markdown("**Dataset**")

            st.write(
                metadata.get(
                    "source",
                    "TOP500"
                )
            )

        st.divider()

        st.markdown("### Retrieved Chunk")

        st.markdown(content)

        st.divider()

        st.markdown("### Metadata")

        st.json(metadata)


# ============================================================
# DOCUMENT PANEL
# ============================================================

def retrieved_documents_panel(
    retrieved_docs: List[Dict]
):

    st.subheader("📄 Retrieved Documents")

    if not retrieved_docs:

        st.info("No retrieved documents.")

        return

    st.caption(
        f"{len(retrieved_docs)} document(s) retrieved"
    )

    for i, doc in enumerate(
        retrieved_docs,
        start=1
    ):

        document_card(i, doc)


# ============================================================
# METRICS PANEL
# ============================================================

def metrics_panel(metrics: Dict):

    st.subheader("📊 Performance")

    c1, c2 = st.columns(2)

    with c1:

        st.metric(
            "Retrieval",
            f"{metrics.get('retrieval_time',0):.3f}s"
        )

        st.metric(
            "Documents",
            metrics.get("documents",0)
        )

    with c2:

        st.metric(
            "LLM",
            f"{metrics.get('llm_time',0):.3f}s"
        )

        st.metric(
            "Total",
            f"{metrics.get('total_time',0):.3f}s"
        )


# ============================================================
# SYSTEM STATUS
# ============================================================

def system_status():

    st.subheader("🟢 System Status")

    st.success("Retriever Ready")

    st.success("Vector Database Connected")

    st.success("Knowledge Base Loaded")

    st.success("Hybrid RAG Enabled")


# ============================================================
# QUICK QUESTIONS
# ============================================================

def quick_questions():

    st.subheader("⚡ Quick Questions")

    questions = [

        "Which country has the fastest supercomputer?",

        "Compare Frontier and El Capitan.",

        "Explain HPL Benchmark.",

        "Explain Slingshot Interconnect.",

        "Show NVIDIA based systems."

    ]

    for q in questions:

        if st.button(q, use_container_width=True):

            st.session_state.quick_question = q


# ============================================================
# CHAT EXPORT
# ============================================================

def export_markdown(messages):

    text = "# C-DAC HPC Chat Export\n\n"

    text += f"Generated : {datetime.now()}\n\n"

    for message in messages:

        if message["role"] == "user":

            text += f"## 👤 User\n"

        else:

            text += f"## 🤖 Assistant\n"

        text += message["content"]

        text += "\n\n"

    return text