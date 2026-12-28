
"""FastAPI Server-Sent Events streaming endpoint."""

import asyncio
import json
import logging
from pathlib import Path
from typing import AsyncGenerator

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(
    title="Streaming Endpoint",
    description="Server-Sent Events demonstration",
    version="1.0.0",
)

app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static"
)

DEMO_MESSAGE = (
    "Hello! This response is being sent from FastAPI as a stream. "
    "Each part arrives separately, allowing the browser to display text "
    "progressively instead of waiting for the entire response. "
    "Server-Sent Events make this experience simple and efficient."
)


def format_sse(data: str) -> str:
    """Format a text chunk as an SSE event."""
    return f"data: {json.dumps(data)}\n\n"


async def generate_chunks(
    request: Request
) -> AsyncGenerator[str, None]:

    words = DEMO_MESSAGE.split()

    try:
        for index, word in enumerate(words):

            if await request.is_disconnected():
                logger.info("Client disconnected.")
                return

            chunk = word + (
                " " if index < len(words) - 1 else ""
            )

            yield format_sse(chunk)

            await asyncio.sleep(0.25)

        if not await request.is_disconnected():
            yield "data: [DONE]\n\n"

    except asyncio.CancelledError:
        logger.info("Streaming task cancelled.")
        raise

    except Exception:
        logger.exception("Streaming error occurred.")
        raise


@app.get("/", response_class=HTMLResponse)
async def home():

    html_path = STATIC_DIR / "index.html"

    return HTMLResponse(
        html_path.read_text(encoding="utf-8")
    )


@app.post("/chat/stream")
async def chat_stream(request: Request):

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
async def health():

    return {"status": "ok"}
