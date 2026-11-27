
# Employee Handbook RAG Chatbot

An AI-powered chatbot that answers employee-related questions using information extracted from an Employee Handbook PDF.

## Features

- PDF document processing
- Text cleaning and preprocessing
- Text chunking with overlap
- Semantic embeddings using Sentence Transformers
- Vector storage and similarity search using ChromaDB
- Context-aware answer generation using Llama 3.2
- Interactive chatbot interface using Streamlit
- Retrieval evaluation using Hit Rate@K

## Tech Stack

- Python
- Streamlit
- Sentence Transformers
- ChromaDB
- Ollama
- Llama 3.2
- PyPDF

## Project Structure

```text
Gen-AI-Chatbot-RAG/
│
├── data/
│   └── Employee-Handbook-for-Nonprofits-and-Small-Businesses.pdf
│
├── app.py
├── pdf_loader.py
├── text_cleaner.py
├── text_chunker.py
├── embedding_generator.py
├── vector_store.py
├── retrieval.py
├── llm.py
├── evaluation.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/karkichtn/Gen-AI-Chatbot-RAG.git
cd Gen-AI-Chatbot-RAG
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS/Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and configure Ollama

Install Ollama from https://ollama.com/

Download the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Make sure Ollama is running before starting the chatbot.

### 5. Process the PDF

```bash
python pdf_loader.py
```

This extracts text, cleans it, creates chunks, generates embeddings and stores them in ChromaDB.

### 6. Run the chatbot

```bash
streamlit run app.py
```

## Evaluation

The project includes an evaluation module that measures retrieval performance using:

- Hit Rate@3
- Hit Rate@5

Run the evaluation:

```bash
python evaluation.py
```

## How It Works

1. The employee handbook PDF is loaded.
2. Extracted text is cleaned and divided into overlapping chunks.
3. Sentence Transformers generates embeddings.
4. ChromaDB stores the embeddings and document chunks.
5. User questions are converted into embeddings.
6. Relevant chunks are retrieved through semantic similarity search.
7. Llama 3.2 generates answers using the retrieved context.

## Author

Chetan Singh

GitHub: https://github.com/karkichtn
