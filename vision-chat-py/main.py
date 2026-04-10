from __future__ import annotations

import base64
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

EXAMPLE_DIR = Path(__file__).resolve().parent
REPO_ROOT = EXAMPLE_DIR.parent


def get_mime_type(file_path: Path) -> str:
    extension = file_path.suffix.lower()
    mime_type = {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".webp": "image/webp",
    }.get(extension)
    if mime_type is None:
        raise RuntimeError(
            f'Unsupported image extension "{extension or "(none)"}". Supported: .jpg, .jpeg, .png, .webp'
        )
    return mime_type


def get_config() -> dict[str, str]:
    load_dotenv(EXAMPLE_DIR / ".env")
    load_dotenv(REPO_ROOT / ".env")

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "sk-your-openai-api-key-here":
        raise RuntimeError(
            "Missing OPENAI_API_KEY. Update the root or local .env file before running this example."
        )

    image_path = os.getenv("VISION_IMAGE_PATH", "sample-cat.jpg")
    image_url = image_path

    if not image_path.startswith("http://") and not image_path.startswith("https://"):
        image_file_path = EXAMPLE_DIR / image_path
        if not image_file_path.exists():
            raise RuntimeError(f"Image file not found: {image_file_path}")
        image_bytes = image_file_path.read_bytes()
        mime_type = get_mime_type(image_file_path)
        image_path = str(image_file_path)
        image_url = (
            f"data:{mime_type};base64,{base64.b64encode(image_bytes).decode('utf-8')}"
        )

    return {
        "base_url": os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        "api_key": api_key,
        "model": os.getenv("VISION_CHAT_MODEL", "gpt-4.1-mini"),
        "image_label": image_path,
        "image_url": image_url,
    }


def main() -> None:
    config = get_config()
    client = OpenAI(api_key=config["api_key"], base_url=config["base_url"])
    prompt = "What animal is in this image? Answer with one short sentence."

    response = client.chat.completions.create(
        model=config["model"],
        temperature=0,
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": config["image_url"]}},
                ],
            }
        ],
    )

    message = response.choices[0].message
    reasoning = getattr(message, "reasoning", None)

    print("Vision chat example")
    print("-------------------")
    print(f"Base URL: {config['base_url']}")
    print(f"Model: {response.model}")
    print(f"Image input: {config['image_label']}")
    print(f"Prompt: {prompt}")
    print(f"Response: {message.content.strip() if message.content else '(empty)'}")
    if isinstance(reasoning, str) and reasoning.strip():
        print(f"Reasoning: {reasoning.strip()}")


if __name__ == "__main__":
    main()
