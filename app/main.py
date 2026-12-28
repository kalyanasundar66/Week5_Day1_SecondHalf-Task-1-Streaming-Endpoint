"""FastAPI Server-Sent Events streaming endpoint."""

import asyncio
import json
import logging
from pathlib import Path
from typing import AsyncGenerator

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Streaming Endpoint",
    description="A demonstration of Server-Sent Events (SSE) with FastAPI.",
    version="1.0.0",
)

DEMO_MESSAGE = (
    "Hello! This response is being sent from FastAPI as a stream. "
    "Each part arrives separately, allowing the browser to display text "
    "progressively instead of waiting for the entire response. "
    "Server-Sent Events make this experience simple and efficient."
)


def format_sse(data: str) -> str:
    """Format one SSE event, JSON-encoding its text payload safely."""
    return f"data: {json.dumps(data, ensure_ascii=False)}\n\n"


async def generate_chunks(request: Request) -> AsyncGenerator[str, None]:
    """Yield response text in small pieces and stop on client disconnect."""
    words = DEMO_MESSAGE.split()

    try:
        for index, word in enumerate(words):
            if await request.is_disconnected():
                logger.info("Client disconnected; stopping the stream.")
                return

            chunk = word + (" " if index < len(words) - 1 else "")
            yield format_sse(chunk)
            await asyncio.sleep(0.25)

        if not await request.is_disconnected():
            yield "data: [DONE]\n\n"

    except asyncio.CancelledError:
        logger.info("Streaming task was cancelled because the client disconnected.")
        raise
    except Exception:
        logger.exception("Unexpected error while generating the stream.")
        raise


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
async def home() -> HTMLResponse:
    """Return the browser streaming demonstration."""
    html_path = Path(__file__).resolve().parent.parent / "static" / "index.html"
    return HTMLResponse(html_path.read_text(encoding="utf-8"))


@app.post("/chat/stream")
async def chat_stream(request: Request) -> StreamingResponse:
    """Stream a demo assistant response using Server-Sent Events."""
    return StreamingResponse(
        generate_chunks(request),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
