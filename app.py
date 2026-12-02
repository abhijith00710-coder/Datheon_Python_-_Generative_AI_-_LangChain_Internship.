
import streamlit as st
import json
import logging
from datetime import datetime
from pathlib import Path

from src.extractor import DocumentExtractor


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ExtractAI | Document Intelligence",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F8FAFC;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E5E7EB;
}

.hero {
    background: linear-gradient(120deg, #172554, #2563EB);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 32px;
    font-weight: 800;
    color: white;
}

.hero p {
    color: #DBEAFE;
    font-size: 15px;
}

.metric-card {
    background: white;
    border: 1px solid #E5E7EB;
    padding: 20px;
    border-radius: 14px;
}

.metric-label {
    color: #64748B;
    font-size: 13px;
}

.metric-value {
    color: #172554;
    font-size: 25px;
    font-weight: 800;
    margin-top: 5px;
}

.section-card {
    background: white;
    border: 1px solid #E5E7EB;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 20px;
}

.stButton > button {
    background: #2563EB;
    color: white;
    border-radius: 9px;
    border: none;
    padding: 10px 20px;
    font-weight: 600;
    width: 100%;
}

.stButton > button:hover {
    background: #1D4ED8;
    color: white;
}

div[data-testid="stFileUploader"] {
    background: #F8FAFC;
    border: 1px dashed #94A3B8;
    border-radius: 12px;
    padding: 15px;
}

div[data-testid="stDownloadButton"] button {
    border-radius: 9px;
    font-weight: 600;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "current_result" not in st.session_state:
    st.session_state.current_result = None


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
    <div style="padding:10px 0 25px 0;">
        <h2 style="color:#1E40AF;margin-bottom:0;">
            📄 ExtractAI
        </h2>
        <p style="color:#64748B;font-size:12px;">
            Document Intelligence Platform
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Choose a page",
        ["Dashboard", "Extraction History", "About Project"],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### System Information")

    st.markdown("""
    **LLM Provider:** Groq

    **Framework:** Python + Streamlit

    **Validation:** Pydantic

    **Output:** Structured JSON
    """)

    st.divider()

    st.caption("ExtractAI v1.0 | Internship Project")


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Document Intelligence Platform</h1>
        <p>
            Transform unstructured documents into accurate,
            structured and validated information using AI.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Metrics

    total = len(st.session_state.history)
    successful = sum(
        1 for item in st.session_state.history
        if item["status"] == "Success"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Extractions</div>
            <div class="metric-value">{total}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Successful Extractions</div>
            <div class="metric-value">{successful}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">LLM Provider</div>
            <div class="metric-value">Groq API</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    # Upload section

    st.markdown("## New Document Extraction")

    with st.container(border=True):

        col1, col2 = st.columns([1, 1])

        with col1:
            document_type = st.selectbox(
                "Select document category",
                ["Resume", "Invoice"]
            )

        with col2:
            st.markdown("#### Supported format")
            st.info("TXT documents currently supported")

        uploaded_file = st.file_uploader(
            "Upload your document",
            type=["txt"],
            help="Upload a text file containing resume or invoice information."
        )

        if uploaded_file:

            st.success(
                f"Document uploaded: {uploaded_file.name}"
            )

            with st.expander("Preview document"):
                try:
                    preview = uploaded_file.getvalue().decode("utf-8")
                    st.text_area(
                        "Document content",
                        preview,
                        height=180,
                        disabled=True
                    )
                except UnicodeDecodeError:
                    st.error("Please upload a UTF-8 encoded text file.")

        extract_button = st.button(
            "🚀 Extract Information",
            disabled=uploaded_file is None,
            use_container_width=True
        )

    # Extraction logic

    if extract_button and uploaded_file:

        try:
            document_text = uploaded_file.getvalue().decode("utf-8")

            if not document_text.strip():
                st.error("The uploaded document is empty.")

            else:
                with st.spinner(
                    "AI is analyzing your document. Please wait..."
                ):

                    extractor = DocumentExtractor()

                    if document_type == "Resume":
                        result = extractor.extract_resume(
                            document_text
                        )
                    else:
                        result = extractor.extract_invoice(
                            document_text
                        )

                    result_dict = result.model_dump()

                    result_json = json.dumps(
                        result_dict,
                        indent=4,
                        ensure_ascii=False
                    )

                    st.session_state.current_result = {
                        "filename": uploaded_file.name,
                        "type": document_type,
                        "json": result_json,
                        "data": result_dict,
                        "time": datetime.now().strftime(
                            "%d %b %Y, %I:%M:%S %p"
                        )
                    }

                    st.session_state.history.insert(
                        0,
                        {
                            "filename": uploaded_file.name,
                            "type": document_type,
                            "status": "Success",
                            "time": datetime.now().strftime(
                                "%d %b %Y, %I:%M %p"
                            ),
                            "json": result_json
                        }
                    )

        except UnicodeDecodeError:
            st.error("Unable to read the file. Please use UTF-8 text.")

        except Exception as error:
            logging.exception("Document extraction failed")

            st.error(
                f"Extraction failed: {str(error)}"
            )

    # Results

    if st.session_state.current_result:

        result = st.session_state.current_result

        st.divider()

        st.markdown("## Extraction Results")

        st.success("Document successfully processed and validated!")

        st.caption(
            f"File: {result['filename']} | "
            f"Type: {result['type']} | "
            f"Time: {result['time']}"
        )

        tab1, tab2 = st.tabs(
            ["📋 Structured Data", "{ } JSON Output"]
        )

        with tab1:

            st.json(result["data"], expanded=True)

        with tab2:

            st.code(
                result["json"],
                language="json"
            )

        st.download_button(
            label="⬇️ Download JSON Result",
            data=result["json"],
            file_name=f"{Path(result['filename']).stem}_extracted.json",
            mime="application/json",
            use_container_width=True
        )


# --------------------------------------------------
# EXTRACTION HISTORY
# --------------------------------------------------

elif page == "Extraction History":

    st.title("Extraction History")

    st.caption(
        "Review documents processed during this application session."
    )

    if not st.session_state.history:

        st.info("No extraction history available yet.")

    else:

        for index, item in enumerate(st.session_state.history):

            with st.expander(
                f"{item['filename']} — {item['type']} — {item['time']}"
            ):

                st.success(item["status"])

                st.code(
                    item["json"],
                    language="json"
                )

                st.download_button(
                    "Download JSON",
                    data=item["json"],
                    file_name=f"extraction_{index}.json",
                    mime="application/json",
                    key=f"download_{index}"
                )


# --------------------------------------------------
# ABOUT PROJECT
# --------------------------------------------------

elif page == "About Project":

    st.title("About ExtractAI")

    st.markdown("""
    ### Structured LLM Prompt Pipeline & JSON Extractor

    ExtractAI is an AI-powered document processing application
    designed to convert unstructured information into
    machine-readable JSON.

    ### Technology Stack

    - Python
    - Groq API
    - Large Language Models
    - Pydantic
    - Jinja2 Prompt Templates
    - Streamlit

    ### Main Capabilities

    - Resume information extraction
    - Invoice information extraction
    - Prompt engineering
    - Structured JSON generation
    - Schema validation
    - JSON export

    ### Processing Architecture

    Document Upload → Prompt Manager → Groq LLM →
    JSON Response → Pydantic Validation → JSON Export
    """)

    st.info(
        "This project demonstrates structured information extraction "
        "using Large Language Models."
    )
