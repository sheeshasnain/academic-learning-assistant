# Academic Learning Assistant using LangGraph, Groq, and RAG

## Project Overview

The Academic Learning Assistant is a multi-tool AI agent developed using Python, LangGraph, LangChain, Groq LLM, and Retrieval-Augmented Generation (RAG). The system can answer user queries by dynamically selecting appropriate tools, retrieving information from uploaded PDF documents, and accessing external APIs.

The project demonstrates the integration of Large Language Models (LLMs), tool calling, vector databases, document retrieval, and web-based user interfaces into a single intelligent assistant.

---

## Features

### AI Agent

* Built using LangGraph and LangChain
* Powered by Groq LLM
* Supports dynamic tool selection

### Integrated Tools

1. Calculator Tool

   * Performs mathematical calculations

2. Weather Tool

   * Retrieves current weather information using OpenWeather API

3. News Tool

   * Fetches latest news using News API

4. Wikipedia Search Tool

   * Retrieves summaries from Wikipedia

5. PDF Search Tool (RAG)

   * Answers questions based on uploaded PDF documents

### Retrieval-Augmented Generation (RAG)

* PDF document loading
* Text chunking and splitting
* Embedding generation
* FAISS vector database
* Semantic retrieval
* Context-aware question answering

### User Interface

* Built using Streamlit
* PDF upload support
* Interactive question-answering interface
* Real-time responses

---

## Technologies Used

### Programming Language

* Python 3.10+

### Frameworks and Libraries

* LangChain
* LangGraph
* Streamlit
* Groq API
* FAISS
* HuggingFace Embeddings
* Sentence Transformers
* PyPDF
* Requests
* Wikipedia
* Python Dotenv

---

## Project Structure

```text
Assignment2/
│
├── app.py                 # Streamlit UI
├── agent.py              # Agent creation and orchestration
├── tools.py              # Tool implementations
├── rag.py                # RAG pipeline
├── .env                  # API keys
├── requirements.txt      # Dependencies
├── README.md
│
└── upload/
    └── sample.pdf
```

---

## System Architecture

User Query
↓
LangGraph Agent
↓
Tool Selection
↓
Selected Tool Execution

Possible Tools:

* Calculator
* Weather API
* News API
* Wikipedia Search
* PDF Retrieval (RAG)

↓
Groq LLM
↓
Final Response

---

## RAG Workflow

### Step 1: Load PDF

The uploaded PDF is loaded using PyPDFLoader.

### Step 2: Split Text

The document is divided into smaller chunks using RecursiveCharacterTextSplitter.

### Step 3: Generate Embeddings

Sentence Transformer embeddings are generated using:

```python
sentence-transformers/all-MiniLM-L6-v2
```

### Step 4: Store in FAISS

Embeddings are stored in a FAISS vector database.

### Step 5: Retrieve Relevant Chunks

Relevant chunks are retrieved based on semantic similarity.

### Step 6: Generate Response

The retrieved context is provided to the LLM for answering user questions.

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd Assignment2
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

Linux/Mac:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
WEATHER_API_KEY=your_openweather_api_key
NEWS_API_KEY=your_news_api_key
```
The `.env` file is not included in this repository for security reasons.
---

## Running the Application

### Terminal Version

```bash
python agent.py
```

### Streamlit Interface

```bash
python -m streamlit run app.py
```

---

## Example Queries

### Calculator

```text
25 * 10 + 100
```

### Weather

```text
What is the weather in Islamabad?
```

### News

```text
Latest news about Artificial Intelligence
```

### Wikipedia

```text
What is Machine Learning?
```

### PDF (RAG)

```text
What is this paper about?
```

```text
Summarize the document.
```

```text
What are the main contributions discussed?
```

---

## Learning Outcomes

Through this project, the following concepts were implemented and demonstrated:

* Large Language Models (LLMs)
* LangGraph Agent Development
* Tool Calling
* API Integration
* Retrieval-Augmented Generation (RAG)
* Vector Databases (FAISS)
* Embeddings
* Semantic Search
* Streamlit Application Development
* Prompt-Based AI Systems

---

## Future Improvements

* Conversation Memory
* Chat History Support
* Multiple PDF Uploads
* Advanced Retrieval Strategies
* Hybrid Search
* Database Integration
* User Authentication
* Deployment on Cloud Platforms

---

## Author

Muhammad Shees Hasnain


---

## License

This project is developed for educational and academic purposes.
