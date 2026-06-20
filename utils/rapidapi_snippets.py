import json
import os
import re
from pathlib import Path

import requests


NOTEBOOK_PATH = Path("notebooks/data_fetching.ipynb")
API_KEY_PATTERN = re.compile(r'"x-rapidapi-key"\s*:\s*"[^"]*"')
URL_PATTERN = re.compile(r'url\s*=\s*"([^"]+)"')


def load_notebook_snippets() -> list[dict]:
    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    snippets = []

    for cell in notebook.get("cells", []):
        if cell.get("cell_type") != "code":
            continue

        source = "".join(cell.get("source", [])).strip()
        if not source:
            continue

        first_line = source.splitlines()[0].strip()
        if not first_line.startswith("#"):
            continue

        url_match = URL_PATTERN.search(source)
        if not url_match:
            continue

        title = first_line.lstrip("#").strip()
        snippets.append(
            {
                "title": title,
                "comment": first_line,
                "url": url_match.group(1),
                "code": sanitize_snippet(source),
            }
        )

    return snippets


def sanitize_snippet(source: str) -> str:
    return API_KEY_PATTERN.sub('"x-rapidapi-key": os.getenv("CRICBUZZ_API_KEY", "")', source)


def fetch_snippet(url: str) -> dict:
    api_key = os.getenv("CRICBUZZ_API_KEY", "")
    if not api_key or api_key == "your_cricbuzz_api_key":
        raise ValueError("Add CRICBUZZ_API_KEY in `.env` before running API requests.")

    response = requests.get(
        url,
        headers={
            "x-rapidapi-key": api_key,
            "x-rapidapi-host": os.getenv("CRICBUZZ_API_HOST", "cricbuzz-cricket.p.rapidapi.com"),
            "Content-Type": "application/json",
        },
        timeout=25,
    )
    response.raise_for_status()
    return response.json()
