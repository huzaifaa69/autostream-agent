"""
agent/rag.py
Simple RAG pipeline over the local AutoStream knowledge base JSON.
No vector DB needed — we embed the full KB as context for the LLM.
"""

import json
from pathlib import Path


_KB_PATH = Path(__file__).parent.parent / "knowledge_base" / "autostream_kb.json"


def load_knowledge_base() -> dict:
    with open(_KB_PATH, "r") as f:
        return json.load(f)


def format_kb_as_context(kb: dict) -> str:
    """
    Converts the knowledge base JSON into a clean markdown-style
    text block that can be injected directly into the system prompt.
    """
    lines = [
        f"# AutoStream Knowledge Base\n",
        f"**About**: {kb['description']}\n",
        "## Pricing Plans\n",
    ]

    for plan in kb["plans"]:
        lines.append(f"### {plan['name']} — {plan['price']}")
        for feat in plan["features"]:
            lines.append(f"  - {feat}")
        lines.append("")

    lines.append("## Policies\n")
    for policy in kb["policies"]:
        lines.append(f"**{policy['topic']}**: {policy['detail']}")

    lines.append(f"\n## Supported Creator Platforms")
    lines.append(", ".join(kb["supported_platforms"]))

    return "\n".join(lines)


# Pre-load once at import time
KB = load_knowledge_base()
KB_CONTEXT = format_kb_as_context(KB)
