# Fast-API-with-Generative-AI
An AI-powered application integrating FastAPI with LangChain AI Agents, Groq LLMs, and Google Serper API for real-time web search, intelligent query processing, and conversational AI through an interactive Chat UI.


# FastAPI with Generative AI 🤖

An AI-powered application built using **Python, FastAPI, LangChain, and Groq LLMs**, integrating AI Agents with external tools such as Google Serper API to retrieve real-time information and generate intelligent responses.

This project explores the integration of Generative AI with backend development, enabling users to interact with AI Agents through API endpoints and an interactive Chat UI.

## 🚀 Project Overview

Large Language Models (LLMs) are trained on datasets collected up to a specific point in time, which can limit their ability to answer questions about recent events or updated information.

To overcome this limitation, this project integrates **LangChain AI Agents with external tools**, allowing the agent to search the web using Google Serper API and retrieve relevant, up-to-date information.

FastAPI is used to expose AI Agent functionality through REST API endpoints, making the application accessible to external clients and frontend interfaces.

## ✨ Key Features

- **FastAPI Integration:** Building RESTful API endpoints to expose AI-powered functionality.
- **LangChain AI Agents:** Creating intelligent agents that can understand user queries and decide when to use external tools.
- **Groq LLM Integration:** Using Groq Cloud-hosted LLMs (`openai/gpt-oss-120b`) for natural language understanding and response generation.
- **Google Serper API:** Integrating Google Search capabilities to retrieve relevant and up-to-date information.
- **AI Agent and Tool Integration:** Connecting LLMs with external tools to extend their capabilities beyond static training data.
- **LangServe Integration:** Exposing LangChain Agent functionality through API routes.
- **Interactive Chat UI:** Providing a conversational interface for users to interact with the AI Agent.
- **Environment Variable Management:** Managing API keys and sensitive credentials using `.env` files.
- **API Testing:** Testing API endpoints and responses using Swagger UI and Postman.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend REST API development |
| LangChain | LLM orchestration and AI Agent development |
| Groq Cloud | LLM inference |
| GPT-OSS-120B | Language model |
| Google Serper API | Real-time Google Search integration |
| LangServe | Deploying LangChain functionality as API endpoints |
| LangGraph CLI | Local agent development and testing |
| Postman | API testing |
| Swagger UI | API documentation and testing |
| python-dotenv | Environment variable management |

## 🧠 AI Agent Architecture

The AI Agent consists of four major components:

1. **LLM:** Processes user queries and generates natural language responses.
2. **Tools:** External integrations such as Google Search through Serper API.
3. **System Prompt:** Defines the agent's role, behavior, and instructions.
4. **User Prompt:** Contains the user's question or query.

### Workflow

1. User submits a question through the Chat UI or API.
2. FastAPI receives the request.
3. LangChain AI Agent processes the query.
4. The agent determines whether an external search tool is required.
5. Google Serper API retrieves relevant search results when needed.
6. Groq LLM processes the available information.
7. The AI Agent generates a response and returns it to the user.

## 📁 Project Structure

```text
**Fast API with Generative AI/
│
├── fastenv/                  # Python virtual environment
│
├── GenAI/
│   ├── .env                  # API credentials
│   └── ChatBot.py            # LangChain AI Agent
│
├── src/
│   ├── controller/
│   ├── data/
│   ├── dtos/
│   ├── routes/
│   └── utils/
│
├── main.py                   # FastAPI application
├── requirements.txt
├── .gitignore
└── README.md**
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd "Fast API with Generative AI"
```

### 2. Create a virtual environment

```bash
python -m venv fastenv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\fastenv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file inside the `GenAI` directory.

```env
GROQ_API_KEY=your_groq_api_key
SERPER_API_KEY=your_serper_api_key
```


### 6. Run the FastAPI application

```bash
fastapi dev main.py
```

Access the API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Run the AI Agent independently

```bash
python GenAI/ChatBot.py
```

## 🎯 Learning Objectives

Through this project, I am exploring and implementing:

- Generative AI and Large Language Models (LLMs).
- AI Agent development using LangChain.
- Tool calling and external API integration.
- Real-time web search using Google Serper API.
- Integrating LLMs with FastAPI applications.
- Building REST APIs for AI-powered applications.
- Understanding the difference between traditional LLM responses, RAG pipelines, and AI Agents.
- Connecting backend AI services with conversational user interfaces.

## 🔮 Future Enhancements

- Implement Retrieval-Augmented Generation (RAG).
- Integrate vector databases for document retrieval.
- Add conversation memory and chat history.
- Implement authentication and authorization.
- Expand AI Agent capabilities with additional tools.
- Improve error handling, logging, and response validation.
- Containerize the application using Docker.

## 👨‍💻 Author

**Ankur Mishra**
