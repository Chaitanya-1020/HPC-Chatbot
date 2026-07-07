"""
styles.py

Professional Enterprise Theme
C-DAC HPC AI Assistant
"""

import streamlit as st


def load_css():

    st.markdown("""
<style>

/* ==============================================
   IMPORT FONT
============================================== */

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');


/* ==============================================
   GLOBAL
============================================== */

html,
body,
[class*="css"]{

    font-family:'Inter',sans-serif;

    background:#0F172A;

    color:#F8FAFC;

}

.stApp{

    background:#0F172A;

}

.block-container{

    padding-top:2rem;

    padding-left:2rem;

    padding-right:2rem;

    padding-bottom:2rem;

}


/* ==============================================
   SIDEBAR
============================================== */

section[data-testid="stSidebar"]{

    background:#111827;

    border-right:1px solid #334155;

}

section[data-testid="stSidebar"] *{

    color:#F8FAFC !important;

}

section[data-testid="stSidebar"] hr{

    border-color:#334155;

}


/* ==============================================
   HEADER
============================================== */

.header{

    background:linear-gradient(
    135deg,
    #2563EB,
    #3B82F6
    );

    border-radius:20px;

    padding:30px;

    margin-bottom:25px;

    box-shadow:0px 10px 35px rgba(0,0,0,.35);

}

.header h1{

    color:white;

    margin-bottom:8px;

    font-size:38px;

    font-weight:700;

}

.header p{

    color:#DBEAFE;

    font-size:16px;

}


/* ==============================================
   CHAT INPUT
============================================== */

.stChatInput{

    margin-top:15px;

}

.stChatInput textarea{

    border-radius:15px !important;

    background:#1E293B !important;

    color:white !important;

    border:1px solid #334155 !important;

}


/* ==============================================
   CHAT MESSAGES
============================================== */

[data-testid="stChatMessage"]{

    border-radius:16px;

    padding:14px;

    margin-bottom:14px;

    animation:fadeIn .35s ease;

}

[data-testid="stChatMessage"][data-testid*="user"]{

    background:#1E3A8A;

}

[data-testid="stChatMessage"][data-testid*="assistant"]{

    background:#1E293B;

    border-left:5px solid #2563EB;

}


/* ==============================================
   BUTTONS
============================================== */

.stButton>button{

    width:100%;

    height:46px;

    border:none;

    border-radius:12px;

    background:#2563EB;

    color:white;

    font-weight:600;

    transition:.25s;

}

.stButton>button:hover{

    background:#3B82F6;

    transform:translateY(-2px);

    box-shadow:0px 8px 18px rgba(37,99,235,.35);

}


/* ==============================================
   METRICS
============================================== */

div[data-testid="metric-container"]{

    background:#1E293B;

    border:1px solid #334155;

    border-radius:15px;

    padding:16px;

    box-shadow:0px 4px 12px rgba(0,0,0,.18);

}

div[data-testid="metric-container"] label{

    color:#CBD5E1;

}

div[data-testid="metric-container"] div{

    color:white;

}


/* ==============================================
   INPUTS
============================================== */

.stTextInput input{

    background:#1E293B;

    color:white;

    border:1px solid #334155;

    border-radius:10px;

}

.stSelectbox div[data-baseweb="select"]{

    background:#1E293B;

    border-radius:10px;

}

.stSlider{

    padding-top:10px;

}


/* ==============================================
   EXPANDERS
============================================== */

.streamlit-expanderHeader{

    background:#1E293B;

    border-radius:10px;

}

.streamlit-expanderContent{

    background:#111827;

}


/* ==============================================
   TABS
============================================== */

.stTabs [role="tab"]{

    color:white;

}

.stTabs [aria-selected="true"]{

    color:#3B82F6;

}


/* ==============================================
   CODE BLOCK
============================================== */

pre{

    border-radius:12px !important;

}


/* ==============================================
   SCROLLBAR
============================================== */

::-webkit-scrollbar{

    width:9px;

}

::-webkit-scrollbar-track{

    background:#111827;

}

::-webkit-scrollbar-thumb{

    background:#2563EB;

    border-radius:25px;

}


/* ==============================================
   FOOTER
============================================== */

.footer{

    text-align:center;

    color:#94A3B8;

    padding-top:25px;

    padding-bottom:10px;

    font-size:13px;

}


/* ==============================================
   ANIMATION
============================================== */

@keyframes fadeIn{

from{

opacity:0;

transform:translateY(8px);

}

to{

opacity:1;

transform:translateY(0px);

}

}

</style>

""", unsafe_allow_html=True)


def header():

    st.markdown("""

<div class="header">

<h1>🚀 C-DAC HPC AI Assistant</h1>

<p>

Hybrid RAG • LangChain • ChromaDB • OpenAI • Ollama

</p>

</div>

""", unsafe_allow_html=True)


def footer():

    st.markdown("""

<div class="footer">

Built with ❤️ during C-DAC Pune Internship

</div>

""", unsafe_allow_html=True)