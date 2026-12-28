# Streaming Endpoint — FastAPI + Server-Sent Events

## Project Overview

This project demonstrates a real-time streaming endpoint using **FastAPI**, **StreamingResponse**, and **Server-Sent Events (SSE)**.

The application creates a `POST /chat/stream` endpoint that sends text progressively, one chunk at a time, instead of waiting for the complete response.

A minimal HTML interface uses JavaScript `fetch()` and a stream reader to display incoming text gradually in the browser.

## Project Structure

```text
Streaming Endpoint/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── static/
│   └── index.html
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_main.py
│
├── screenshots/
│   └── streaming_browser_demo.png
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Server-Sent Events (SSE)
- StreamingResponse
- Async Generators
- HTML
- JavaScript Fetch API
- ReadableStream
- Pytest

## Requirements

- Python 3
- Visual Studio Code
- FastAPI
- Uvicorn
- Pytest
- HTTPX

## 1. Virtual Environment Setup

Create a virtual environment:

```powershell
py -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 2. Install Dependencies

Upgrade pip:

```powershell
python -m pip install --upgrade pip
```

Install project dependencies:

```powershell
python -m pip install -r requirements.txt
```

## 3. Start the FastAPI Application

Run the following command from the project root:

```powershell
python -m uvicorn app.main:app --reload
```

The application runs at:

http://127.0.0.1:8000/

FastAPI Swagger documentation:

http://127.0.0.1:8000/docs

## 4. API Endpoint

### POST /chat/stream

Returns a streaming response using Server-Sent Events.

**Response media type:**

```text
text/event-stream
```

Each chunk is returned in SSE format:

```text
data: "Hello! "

data: "This "

data: "response "

data: [DONE]
```

Every event ends with a blank line, as required by the SSE format.

## 5. Streaming Implementation

The application uses FastAPI's `StreamingResponse` to return an asynchronous generator.

The `generate_chunks()` function:

1. Divides the demonstration message into individual words.
2. Checks whether the client is disconnected.
3. Generates an individual SSE event for each word.
4. Yields each chunk progressively.
5. Sends the final `[DONE]` event after successful completion.
6. Handles cancellation when the client disconnects.

The response also includes headers to discourage intermediary buffering.

## 6. Test Using curl

Keep the FastAPI server running.

Open another terminal and execute:

```powershell
curl.exe -N -X POST http://127.0.0.1:8000/chat/stream -H "Accept: text/event-stream"
```

The `-N` option disables curl output buffering.

**Expected behaviour:**

The response appears progressively, with individual SSE data events, followed by:

```text
data: [DONE]
```

**Test Result:** Successfully verified. Individual chunks and the final completion event were received.

## 7. Browser Streaming Demonstration

Open the application:

http://127.0.0.1:8000/

Click the **Start streaming** button.

The browser uses:

- JavaScript `fetch()` to send a POST request.
- `response.body.getReader()` to read incoming stream chunks.
- `TextDecoder` to decode the received bytes.
- SSE event parsing to identify individual data events.
- DOM updates to display text progressively.
- `[DONE]` detection to identify successful completion.

### Browser Screenshot

![Streaming Browser Demo](screenshots/streaming_browser_demo.png)

The screenshot demonstrates the streaming response displayed in the browser.

## 8. Automated Testing

Run the tests:

```powershell
python -m pytest -v
```

### Test Cases

| Test Case | Description | Result |
|---|---|---|
| Health endpoint | Checks application health | PASSED |
| Home page | Checks browser demonstration page | PASSED |
| Streaming endpoint | Checks SSE content type, chunks and DONE event | PASSED |

### Test Summary

```text
collected 3 items

tests/test_main.py::test_health_endpoint PASSED
tests/test_main.py::test_home_page PASSED
tests/test_main.py::test_stream_endpoint_returns_sse_and_done PASSED

==============================
3 passed, 1 warning
==============================
```

All three automated tests passed. The warning is a Starlette HTTPX deprecation warning and did not cause any test failures.

## 9. Client Disconnect Handling

The asynchronous generator checks the client's connection using:

```python
await request.is_disconnected()
```

If the client disconnects, the generator stops producing additional chunks.

The implementation also handles `asyncio.CancelledError` to manage streaming task cancellation cleanly.

This prevents unnecessary processing after a client disconnects.

## 10. Why Streaming Improves User Experience

1. Users see the first words immediately instead of waiting for the full response.
2. Progressive output makes the application feel faster and more responsive.
3. Users can read the generated content while the server continues processing.
4. Streaming allows the client to detect completion or connection interruption as the response progresses.

## 11. Concepts Demonstrated

### StreamingResponse

FastAPI's `StreamingResponse` sends response content incrementally instead of returning the complete response at once.

### Server-Sent Events (SSE)

SSE provides a standard format for sending server-to-client events using `data:` fields separated by blank lines.

### Async Generators

The asynchronous generator produces chunks using `yield`, allowing the server to stream content progressively.

### Fetch API and ReadableStream

JavaScript fetch and the response stream reader allow the browser to receive and display incoming data progressively.

## 12. Limitations

- This demonstration uses a fixed text response rather than a live LLM response.
- A short delay between chunks is included to make streaming visible.
- The browser uses fetch with a stream reader because the native EventSource API does not support POST requests.
- Production applications should include authentication, request validation, rate limiting and appropriate error handling.

## 13. GitHub Submission

Repository:

https://github.com/kalyanasundar66/Week5_Day1_SecondHalf-Task-1-Streaming-Endpoint

Commands for committing subsequent changes:

```powershell
git add .
git commit -m "Finalize streaming endpoint documentation and demo"
git push origin main
```

## 14. Final Conclusion

The Streaming Endpoint project successfully demonstrates real-time text streaming using FastAPI and Server-Sent Events.

The implementation includes an asynchronous generator, incremental SSE events, client disconnect handling, a final `[DONE]` event, curl testing and a browser-based streaming demonstration.

The automated test suite passed all three test cases.

**Task 1 — Streaming Endpoint: Implementation and testing completed.**