# MCP Demo with LangChain

A small demo that connects **LangChain agents** to multiple **MCP (Model Context Protocol)** servers. An LLM powered by Groq can call tools from a local math server and a weather server through a single unified client.

## What This Project Does

This project demonstrates **multi-server MCP integration with LangChain**:

1. **Math MCP server** (`mathserver.py`) — runs as a subprocess over **stdio** and exposes `add` and `multiply` tools.
2. **Weather MCP server** (`weather.py`) — runs as an HTTP service over **streamable-http** and exposes a `get_weather` tool.
3. **LangChain agent client** (`client.py`) — uses `MultiServerMCPClient` from `langchain-mcp-adapters` to load tools from both servers, then runs a Groq-backed ReAct-style agent that can answer math and weather questions.

```
┌─────────────────┐     stdio      ┌──────────────┐
│                 │◄──────────────►│ mathserver.py│
│   client.py     │                │  (add, mul)  │
│  (LangChain     │  streamable    ├──────────────┤
│   agent + Groq) │◄─── HTTP ─────►│  weather.py  │
│                 │                │ (get_weather)│
└─────────────────┘                └──────────────┘
```

When you run the client, it:

- Connects to the math server via stdio (spawns `mathserver.py` as a child process).
- Connects to the weather server at `http://localhost:8000/mcp`.
- Loads all MCP tools into LangChain-compatible tool objects.
- Invokes the agent with sample prompts for a math calculation and a weather lookup.

## Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- A [Groq API key](https://console.groq.com/)

## Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/MCP_Demo_Langchain.git
   cd MCP_Demo_Langchain
   ```

2. **Create and activate a virtual environment**

   ```bash
   uv venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   uv sync
   # or: pip install -r requirements.txt
   ```

4. **Configure environment variables**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and set your Groq API key:

   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Running the Demo

You need **two terminals** — one for the weather server, one for the client.

**Terminal 1 — start the weather MCP server:**

```bash
python weather.py
```

The server listens on `http://localhost:8000/mcp`.

**Terminal 2 — run the LangChain agent client:**

```bash
python client.py
```

Expected output (approximate):

```
96
The weather in Tokyo is sunny
```

The client first asks the agent to compute `(3+5) x 12`, then asks for the weather in Tokyo.

## Project Structure

| File | Description |
|------|-------------|
| `client.py` | LangChain agent that connects to both MCP servers via `MultiServerMCPClient` |
| `mathserver.py` | MCP math tools server (stdio transport) |
| `weather.py` | MCP weather tools server (streamable-http transport) |
| `pyproject.toml` | Project metadata and dependencies (managed with uv) |
| `requirements.txt` | Minimal pip-compatible dependency list |
| `.env.example` | Template for required environment variables |

## Key Dependencies

- [`mcp`](https://github.com/modelcontextprotocol/python-sdk) — Model Context Protocol SDK
- [`langchain-mcp-adapters`](https://github.com/langchain-ai/langchain-mcp-adapters) — bridges MCP servers to LangChain tools
- [`langchain`](https://python.langchain.com/) / [`langchain-groq`](https://python.langchain.com/docs/integrations/chat/groq) — agent framework and Groq LLM integration

## Notes

- Import `MultiServerMCPClient` from `langchain_mcp_adapters.client`, not from the package root.
- The math server is launched as a subprocess; use the same Python interpreter as your virtual environment (the client uses `sys.executable`).
- The weather server must be running before you start the client, or tool loading will fail with a connection error.

## License

MIT
