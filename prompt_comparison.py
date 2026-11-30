"""Compare vague vs. constrained system prompts for a staff-answering assistant."""

import os
from dotenv import load_dotenv
from openai import OpenAI

VAGUE_SYSTEM_PROMPT = "You are a helpful assistant."

CONSTRAINED_SYSTEM_PROMPT = (
    "You are an internal workplace assistant for company staff. "
    "Scope: Answer general workflow questions clearly, but do NOT invent "
    "company-specific numbers, dates, or internal URLs. "
    "Constraints: Keep your answer to 2-3 sentences, using a professional and direct tone. "
    "Fallback: If the question requires specific internal policy details you do not have, "
    'say: "I don\'t have access to your internal policy document—please check the HR portal or contact HR."'
)

STAFF_QUESTION = "How many days of parental leave do we get, and how do I apply for it?"


def run_prompt(client: OpenAI, model: str, system_prompt: str, user_question: str) -> str:
    """Send a chat completion request with distinct system and user roles."""
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_question},
        ],
    )
    return response.choices[0].message.content or ""


def main() -> None:
    load_dotenv()
    client = OpenAI(
        base_url=os.getenv("OPENAI_BASE_URL", "http://localhost:11434/v1"),
        api_key=os.getenv("OPENAI_API_KEY", "ollama"),
    )
    model = os.getenv("OPENAI_MODEL", "phi3:latest")

    vague_reply = run_prompt(client, model, VAGUE_SYSTEM_PROMPT, STAFF_QUESTION)
    constrained_reply = run_prompt(client, model, CONSTRAINED_SYSTEM_PROMPT, STAFF_QUESTION)

    report = (
        f"Model: {model}\n"
        f"Staff Question: {STAFF_QUESTION}\n\n"
        f"=== Variation 1: Vague System Prompt ===\n"
        f"System: {VAGUE_SYSTEM_PROMPT}\n\n"
        f"Output:\n{vague_reply}\n\n"
        f"=== Variation 2: Constrained System Prompt (Chosen) ===\n"
        f"System: {CONSTRAINED_SYSTEM_PROMPT}\n\n"
        f"Output:\n{constrained_reply}\n"
    )

    with open("prompt_comparison_output.txt", "w", encoding="utf-8") as f:
        f.write(report)

    print(report)


if __name__ == "__main__":
    main()
