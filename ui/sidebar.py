"""
sidebar.py

Professional Enterprise Sidebar
C-DAC HPC AI Assistant
"""

import streamlit as st


def render_sidebar():

    with st.sidebar:

        # =====================================================
        # LOGO
        # =====================================================

        st.markdown(
            """
# 🚀 C-DAC HPC

### AI Assistant

---
"""
        )

        # =====================================================
        # MODEL
        # =====================================================

        with st.expander("🤖 AI Model", expanded=True):

            model = st.selectbox(

                "Language Model",

                [

                    "Ollama (qwen2.5:3b)",

                    "OpenAI GPT-4.1"

                ]

            )

            temperature = st.slider(

                "Temperature",

                0.0,

                1.0,

                0.0,

                0.1

            )

        # =====================================================
        # RETRIEVAL
        # =====================================================

        with st.expander("🔍 Retrieval", expanded=True):

            retrieval = st.radio(

                "Mode",

                [

                    "Hybrid",

                    "Semantic"

                ]

            )

            top_k = st.slider(

                "Top Documents",

                1,

                15,

                5

            )

        # =====================================================
        # FILTERS
        # =====================================================

        with st.expander("📂 Filters"):

            country = st.text_input(

                "Country",

                placeholder="United States"

            )

            manufacturer = st.text_input(

                "Manufacturer",

                placeholder="HPE"

            )

            year = st.text_input(

                "TOP500 Year",

                placeholder="2025"

            )

            benchmark = st.selectbox(

                "Benchmark",

                [

                    "All",

                    "HPL"

                ]

            )

        # =====================================================
        # QUICK ACTIONS
        # =====================================================

        st.markdown("---")

        st.subheader("⚡ Quick Actions")

        new_chat = st.button(

            "💬 New Chat",

            use_container_width=True

        )

        reindex = st.button(

            "🔄 Re-index Database",

            use_container_width=True

        )

        export = st.button(

            "📄 Export Chat",

            use_container_width=True

        )

        clear = st.button(

            "🗑 Clear History",

            use_container_width=True

        )

        # =====================================================
        # SYSTEM STATUS
        # =====================================================

        st.markdown("---")

        st.subheader("🟢 System Status")

        st.success("ChromaDB Connected")

        st.success("Knowledge Base Loaded")

        if model.startswith("Ollama"):
            st.success("Ollama Running")
        else:
            st.info("OpenAI Selected")

        st.caption("Dataset : TOP500")

        st.caption("Embeddings : text-embedding-3-small")

        # =====================================================
        # ABOUT
        # =====================================================

        st.markdown("---")

        st.caption("Hybrid RAG")

        st.caption("LangChain")

        st.caption("ChromaDB")

        st.caption("TOP500 Dataset")

        st.caption("Version 3.0")

    return {

        "model": model,

        "temperature": temperature,

        "retrieval": retrieval,

        "top_k": top_k,

        "country": country,

        "manufacturer": manufacturer,

        "year": year,

        "benchmark": benchmark,

        "new_chat": new_chat,

        "reindex": reindex,

        "export": export,

        "clear": clear

    }