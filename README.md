# ExtractAI – Structured LLM Prompt Pipeline & JSON Extractor

**Transform unstructured documents into structured, validated JSON using Large Language Models.**

ExtractAI is an AI-powered document information extraction application that uses Large Language Models (LLMs), prompt engineering, and Pydantic validation to convert unstructured text into structured JSON data.

The application currently supports **Resume Information Extraction** and **Invoice Information Extraction**, using the Groq API for LLM-powered processing.

## 🚀 Project Overview

ExtractAI demonstrates how an LLM-based extraction pipeline can transform raw document content into structured, machine-readable information.

Instead of manually identifying and organizing information, users can upload a text document, select its category, and let the application extract relevant fields into a predefined data structure.

### Key Features

- **Resume Extraction:** Extract personal details, education, skills, work experience, and certifications.
- **Invoice Extraction:** Extract structured invoice information.
- **LLM Integration:** Use the Groq API to process unstructured text.
- **Prompt Engineering:** Manage reusable prompts using Jinja2 templates.
- **Structured Output:** Generate JSON responses using the LLM.
- **Data Validation:** Validate extracted information using Pydantic models.
- **Streamlit Interface:** Interactive web application for document uploads and extraction.
- **Extraction History:** Review previous extractions within the current application session.
- **JSON Export:** Download extracted information as JSON files.
- **CLI Support:** Run document extraction directly from the terminal.

## 🏗️ System Architecture

```text
              Input Document (.txt)
                       |
                       v
                Document Upload
                       |
                       v
                 Prompt Manager
                  (Jinja2)
                       |
                       v
                  Groq API
                (LLM Processing)
                       |
                       v
                JSON Response
                       |
                       v
              Pydantic Validation
                       |
                       v
              Structured JSON Output
                       |
             +---------+---------+
             |                   |
             v                   v
        Streamlit UI         JSON Export
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Groq API | LLM inference |
| Large Language Models | Information extraction |
| Pydantic | Structured data validation |
| Jinja2 | Dynamic prompt templates |
| Streamlit | Interactive web interface |
| JSON | Structured output format |
| python-dotenv | Environment variable management |

## 📂 Project Structure

```text
structured-llm-extractor/
│
├── src/
│   ├── __init__.py
│   ├── extractor.py
│   ├── llm_client.py
│   ├── prompt_manager.py
│   └── schemas.py
│
├── prompts/
│   ├── resume_prompt.txt
│   └── invoice_prompt.txt
│
├── data/
│   ├── input/
│   │   └── resume.txt
│   │
│   └── output/
│       └── result.json
│
├── app.py
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/structured-llm-extractor.git

cd structured-llm-extractor
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from the [Groq Console](https://console.groq.com/).

**Important:** Never commit your actual API key or `.env` file to GitHub.

## ▶️ Running the Application

### Option 1: Streamlit Web Application

Start the interactive application:

```bash
streamlit run app.py
```

Open the local application in your browser:

```text
http://localhost:8501
```

**Application workflow:**

1. Open the ExtractAI dashboard.
2. Select Resume or Invoice.
3. Upload a `.txt` document.
4. Click **Extract Information**.
5. Review the structured extraction results.
6. Download the generated JSON file.
7. Review previous extractions in the history section.

### Option 2: Command-Line Interface

Extract information from a resume:

```bash
python main.py --type resume --input data/input/resume.txt
```

Extract information from an invoice:

```bash
python main.py --type invoice --input data/input/invoice.txt
```

The extracted information is validated and can be saved as a JSON output file.

## 🧠 Core Concepts Implemented

### 1. Prompt Engineering

Designed structured prompts to guide the LLM in extracting specific information from unstructured documents.

### 2. LLM Integration

Integrated the Groq API to send document content and receive structured JSON responses.

### 3. Pydantic Validation

Implemented Pydantic models to validate the LLM-generated output against predefined schemas.

This helps identify missing fields, unexpected fields, and data structure inconsistencies.

### 4. Modular Architecture

Separated application responsibilities into different modules:

- `llm_client.py` – Handles LLM API communication.
- `prompt_manager.py` – Loads and renders prompt templates.
- `schemas.py` – Defines structured data models.
- `extractor.py` – Coordinates the extraction pipeline.
- `main.py` – Provides the command-line interface.
- `app.py` – Provides the Streamlit user interface.

## 🔒 Security

- API credentials are stored in environment variables.
- The `.env` file should be excluded from version control.
- Extracted information is validated before being returned as structured data.

## 🔮 Future Enhancements

- Support PDF and DOCX document uploads.
- Add OCR-based extraction from scanned documents and images.
- Implement persistent extraction history using SQLite.
- Add batch document processing.
- Improve extraction accuracy through prompt evaluation.
- Add automated testing and extraction quality metrics.
- Support additional document categories.

## 👨‍💻 Author

**Abhijith A B**

Aspiring AI Engineer | Data Scientist

- GitHub: [abhijith00710-coder](https://github.com/abhijith00710-coder)
- LinkedIn: [Abhijith A B](https://linkedin.com/in/abhijith-a-b-tvm)

---

**ExtractAI – Turning unstructured information into structured intelligence.**
