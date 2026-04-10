from __future__ import annotations

import os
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
        "model": os.getenv("TEXT_COMPLETION_MODEL", "gpt-3.5-turbo-instruct"),
    }


def main() -> None:
    config = get_config()
    client = OpenAI(api_key=config["api_key"], base_url=config["base_url"])
    prompt = "I like soup because"

    response = client.completions.create(
        model=config["model"],
        prompt=prompt,
        temperature=0,
        max_tokens=1024,
    )

    completion = (
        response.choices[0].text.strip() if response.choices[0].text else "(empty)"
    )

    print("Text completion example")
    print("-----------------------")
    print(f"Base URL: {config['base_url']}")
    print(f"Model: {response.model}")
    print(f"Prompt: {prompt}")
    print(f"Completion: {completion}")


if __name__ == "__main__":
    main()
