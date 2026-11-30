# Chat Completion Client

A minimal, resilient OpenAI-compatible chat completion client (`chat_client.py`) configured via `.env`, with full request/response logging and human-readable error handling.

## Quick Start

```bash
cp .env.example .env
# Fill in OPENAI_BASE_URL, OPENAI_API_KEY, and OPENAI_MODEL in .env
pip install -r requirements.txt
python3 chat_client.py
```

`chat_client.py` logs outgoing messages, the **complete response object** (`response.model_dump()`), and token usage to both stdout and `chat_completion.log`.

---

## 1. API Request–Response Lifecycle

1. **Configuration Loading**: `load_dotenv()` reads `OPENAI_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL` from `.env` and validates that none are missing.
2. **Client Initialization**: `OpenAI(base_url=..., api_key=...)` configures an HTTP client with the target endpoint and `Authorization: Bearer <key>` header.
3. **Request Dispatch**: `client.chat.completions.create(model=..., messages=...)` sends an HTTP `POST` to `/chat/completions` with a JSON payload containing the `model` and `messages` array (`system` + `user`).
4. **Inference & Response**: The server authenticates the key, routes the prompt to the model, generates tokens, and returns an HTTP `200 OK` JSON response.
5. **Logging & Output**: `chat_client.py` logs the complete response object and token usage, then prints `choices[0].message.content`.

---

## 2. Model Selection & Important Response Fields

- **`model`**: Selects which LLM serves the request (e.g., `gpt-4o-mini`, `gemini-3.8-flash`, or `llama3.2` on local Ollama), balancing capability, latency, and cost.
- **`id` / `created` / `model`**: Unique request identifier, Unix timestamp, and the exact model version that generated the reply.
- **`choices`**: List of generated completions:
  - `choices[0].message.content` — the assistant's text reply.
  - `choices[0].finish_reason` — why generation stopped (e.g., `stop` for natural completion, `length` if max tokens was reached).
- **`usage`**: Token accounting (`prompt_tokens`, `completion_tokens`, `total_tokens`) used for cost tracking and context-window monitoring.

---

## 3. API Key Security & `401` / `429` Errors

- **API Key Security**:
  - Secrets are stored in `.env`, which is listed in `.gitignore` so it is never committed to Git.
  - `.env.example` documents the required environment variables without real credentials.
- **HTTP `401` (`AuthenticationError`)**:
  - **Meaning**: The API key is missing, invalid, or revoked.
  - **Handling**: Caught explicitly and reported with a clear message telling the user to check `OPENAI_API_KEY` in `.env` (no raw stack trace).
- **HTTP `429` (`RateLimitError`)**:
  - **Meaning**: Too many requests in a short window or exhausted quota/credits.
  - **Handling**: Caught explicitly and reported with a clear message advising the user to wait before retrying or check their API plan.

---

## 4. What "OpenAI-Compatible API" Means

An **OpenAI-compatible API** is any LLM server or provider (such as Gemini's OpenAI-compatible endpoint, Ollama, vLLM, Groq, or Together) that implements the same HTTP endpoints (`POST /v1/chat/completions`), request schema (`model`, `messages`), and response schema (`choices[0].message.content`, `usage`) as OpenAI.

Because of this shared contract, switching providers only requires updating `OPENAI_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL` in `.env`—no application code changes are needed.
