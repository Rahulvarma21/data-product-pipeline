"""Minimal OpenAI-compatible chat completion client with logging and error handling."""

import json
import logging
import os
import sys
from dotenv import load_dotenv
from openai import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    OpenAI,
    RateLimitError,
)


def configure_logging(log_file: str = "chat_completion.log") -> logging.Logger:
    """Configure console and file logging for request/response inspection."""
    logger = logging.getLogger("chat_client")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()

    formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")

    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)

    return logger


def load_config() -> tuple[str, str, str]:
    """Load base URL, API key, and model name from environment (.env)."""
    load_dotenv()

    base_url = os.getenv("OPENAI_BASE_URL", "").strip()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    model = os.getenv("OPENAI_MODEL", "").strip()

    missing = [
        name
        for name, val in [
            ("OPENAI_BASE_URL", base_url),
            ("OPENAI_API_KEY", api_key),
            ("OPENAI_MODEL", model),
        ]
        if not val
    ]
    if missing:
        raise ValueError(
            f"Missing required environment variable(s): {', '.join(missing)}. "
            "Copy .env.example to .env and fill in your values."
        )

    return base_url, api_key, model


def run_chat_completion(
    system_prompt: str,
    user_prompt: str,
    logger: logging.Logger,
) -> str | None:
    """Send a chat completion request, log payloads, and handle common errors."""
    try:
        base_url, api_key, model = load_config()
    except ValueError as exc:
        logger.error("Configuration error: %s", exc)
        return None

    client = OpenAI(base_url=base_url, api_key=api_key)

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    logger.info("Sending request to %s (model=%s)", base_url, model)
    logger.info("Outgoing messages: %s", json.dumps(messages, ensure_ascii=False))

    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
        )
    except AuthenticationError:
        logger.error(
            "Authentication failed (HTTP 401): Your OPENAI_API_KEY is invalid, "
            "expired, or missing. Check your .env file and try again."
        )
        return None
    except RateLimitError:
        logger.error(
            "Rate limit exceeded (HTTP 429): Too many requests or quota exhausted. "
            "Wait a moment before retrying or check your API plan."
        )
        return None
    except APIConnectionError:
        logger.error(
            "Connection error: Could not reach %s. Verify OPENAI_BASE_URL and "
            "ensure the server is running.",
            base_url,
        )
        return None
    except APIStatusError as exc:
        logger.error(
            "API returned HTTP %s: %s",
            exc.status_code,
            exc.message,
        )
        return None

    reply = response.choices[0].message.content or ""
    full_response = response.model_dump()
    usage = (
        response.usage.model_dump()
        if getattr(response, "usage", None) is not None
        else "unavailable"
    )

    logger.info("Incoming response: %s", json.dumps(full_response, ensure_ascii=False))
    logger.info("Token usage: %s", json.dumps(usage))

    return reply


def main() -> int:
    logger = configure_logging()
    reply = run_chat_completion(
        system_prompt="You are a concise, helpful RAG assistant.",
        user_prompt="In one sentence, what is Retrieval-Augmented Generation?",
        logger=logger,
    )
    if reply is None:
        return 1

    print("\n--- Model Reply ---")
    print(reply)
    return 0


if __name__ == "__main__":
    sys.exit(main())

