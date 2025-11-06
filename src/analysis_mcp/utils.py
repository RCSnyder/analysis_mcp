"""Orchestrator utilities for trace logging and prompt compilation."""

import json
import time
from pathlib import Path
from typing import Any
from uuid import uuid4

# Trace storage (in production, use a real DB)
TRACE_DIR = Path.home() / ".analysis_mcp" / "traces"
TRACE_DIR.mkdir(parents=True, exist_ok=True)


def generate_trace_id(prefix: str = "analysis") -> str:
    """Generate a unique trace ID."""
    timestamp = int(time.time() * 1000)
    unique = str(uuid4())[:8]
    return f"{prefix}-{timestamp}-{unique}"


def log_trace(trace_id: str, data: dict[str, Any]) -> None:
    """Log trace data to disk."""
    trace_file = TRACE_DIR / f"{trace_id}.json"
    trace_data = {
        "trace_id": trace_id,
        "timestamp": time.time(),
        **data
    }
    trace_file.write_text(json.dumps(trace_data, indent=2))


def get_trace(trace_id: str) -> dict[str, Any] | None:
    """Retrieve trace data by ID."""
    trace_file = TRACE_DIR / f"{trace_id}.json"
    if not trace_file.exists():
        return None
    return json.loads(trace_file.read_text())


def build_structured_prompt(
    task: str,
    content: str,
    instructions: list[str],
    output_format: str | None = None
) -> str:
    """Build a structured prompt for the calling LLM to execute."""
    prompt_parts = [
        f"TASK: {task}",
        f"\nCONTENT:\n{content}",
        "\nINSTRUCTIONS:",
    ]

    for i, instruction in enumerate(instructions, 1):
        prompt_parts.append(f"{i}. {instruction}")

    if output_format:
        prompt_parts.append(f"\nOUTPUT FORMAT:\n{output_format}")

    return "\n".join(prompt_parts)
