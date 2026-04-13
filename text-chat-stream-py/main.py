from __future__ import annotations

import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

EXAMPLE_DIR = Path(__file__).resolve().parent
REPO_ROOT = EXAMPLE_DIR.parent


def get_config() -> dict[str, str]:
    load_dotenv(EXAMPLE_DIR / ".env")
    load_dotenv(REPO_ROOT / ".env")

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "sk-your-openai-api-key-here":
        raise RuntimeError(
            "Missing OPENAI_API_KEY. Update the root or local .env file before running this example."
        )

    return {
        "base_url": os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        "api_key": api_key,
        "model": os.getenv("TEXT_CHAT_MODEL", "gpt-4.1-mini"),
    }


def main() -> None:
    config = get_config()
    client = OpenAI(api_key=config["api_key"], base_url=config["base_url"])
    prompt = "Explain why carrots are healthy."

    stream = client.chat.completions.create(
        model=config["model"],
        temperature=0,
        stream=True,
        messages=[{"role": "user", "content": prompt}],
    )

    saw_content = False

    print("Text chat stream example")
    print("------------------------")
    print(f"Base URL: {config['base_url']}")
    print(f"Model: {config['model']}")
    print(f"Prompt: {prompt}")
    print("Response: ", end="", flush=True)

    for chunk in stream:
        delta = chunk.choices[0].delta if chunk.choices else None

        content = delta.content if delta is not None else None
        if content:
            saw_content = True
            print(content, end="", flush=True)

    if not saw_content:
        print("(empty)", end="")

    print()


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        try:
            sys.stdout.close()
        finally:
            raise SystemExit(0)
