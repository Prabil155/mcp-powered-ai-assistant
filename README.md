
# MCP-Powered AI Assistant

An AI-powered assistant that uses Large Language Models (LLMs) and Model Context Protocol (MCP) to interact with external tools and services.

## Features

- AI-powered conversational assistant using Groq.
- Conversation memory for contextual interactions.
- Browser automation using Playwright MCP.
- Web search using DuckDuckGo MCP.
- Airbnb accommodation search using Airbnb MCP.
- Tool integration through the Model Context Protocol.

## Tech Stack

- Python
- LangChain
- Groq
- MCP (Model Context Protocol)
- mcp-use
- Playwright
- uv

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/mcp-powered-ai-assistant.git
cd mcp-powered-ai-assistant
```

### 2. Install dependencies

Install uv if you haven't already.

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

### 4. Run the assistant

```bash
uv run python app.py
```

Make sure Node.js is installed for the configured MCP servers.

## MCP Servers

| Server | Function |
|---|---|
| Playwright | Browser automation |
| DuckDuckGo | Web search |
| Airbnb | Accommodation search |

## Learning Objectives

- Understanding Model Context Protocol.
- Connecting LLMs with external tools.
- Building tool-using AI assistants.
- Implementing conversational memory.
- Integrating multiple MCP servers.

## License

MIT License
