# Blog Generator with Language Translation using LangGraph

This project generates a blog on a given topic and optionally translates it into another language using a graph-based workflow. It leverages **LangGraph** to define modular nodes such as title creation, content generation, and translation — making the system both extensible and maintainable.

---

![Graph](images/graph.png)

## 🚀 Features

- Generate a blog post based on a given topic  
- Translate the blog into a selected language  
- Modular graph-based flow powered by [LangGraph](https://github.com/langchain-ai/langgraph)  
- Fast and lightweight API using [FastAPI](https://fastapi.tiangolo.com/)  
- Pluggable LLM backend (e.g., [Groq](https://console.groq.com/))  

---

## 📦 Requirements

- Python 3.11+
- `uv` (ultra-fast Python package manager) – [Install guide](https://github.com/astral-sh/uv)

---

## 🔧 Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/blog-generator.git
cd blog-generator 
```
### create virtual environment
```bash
uv venv .venv
source .venv/bin/activate
```
###  Install dependencies
```bash
uv pip install -r requirements.txt
```
### Configure environment variables

create a .env file

```bash
LANGCHAIN_API_KEY=your_langchain_or_langsmith_key
OPENAI_API_KEY = your_openapi_key
LANGCHAIN_PROJECT = project_name_for_tracing_in_langsmith
GROQ_API_KEY = your_groq_api_key
```
