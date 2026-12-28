# Streaming Endpoint — FastAPI + Server-Sent Events

## Project Overview

This project demonstrates real-time text streaming using **FastAPI**, **StreamingResponse**, and **Server-Sent Events (SSE)**.

The application implements a `POST /chat/stream` endpoint that sends text progressively, one chunk at a time, rather than waiting for the entire response to finish.

A minimal HTML interface uses JavaScript `fetch()` and a stream reader to receive and display incoming text gradually in the browser.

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
│   ├── streaming_browser_demo.png
│   └── streaming_browser_demo 1.png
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
- HTML5
- JavaScript
- Fetch API
- ReadableStream
- Pytest
- HTTPX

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

Activate the virtual environment:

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

Application URL:

http://127.0.0.1:8000/

FastAPI Swagger documentation:

http://127.0.0.1:8000/docs

## 4. API Endpoint

### POST /chat/stream

The endpoint returns a streaming response using FastAPI's `StreamingResponse`.

**Response media type:**

```text
text/event-stream
```

**HTTP method:** POST

**Endpoint:**

```text
http://127.0.0.1:8000/chat/stream
```

Each response chunk follows the Server-Sent Events format:

```text
data: "Hello! "

data: "This "

data: "response "

data: "is "

data: [DONE]
```

Each event is terminated by a blank line (`\n\n`).

## 5. Streaming Implementation

The application uses FastAPI's `StreamingResponse` with an asynchronous generator.

The `generate_chunks()` function performs the following operations:

1. Divides the demonstration message into individual words.
2. Checks whether the client has disconnected.
3. Generates an individual SSE event for each word.
4. Yields each chunk progressively.
5. Waits briefly between chunks to demonstrate gradual streaming.
6. Sends the final `[DONE]` event after successful completion.
7. Handles cancellation when the client disconnects.

The response includes the following headers:

- `Cache-Control: no-cache`
- `Connection: keep-alive`
- `X-Accel-Buffering: no`

These headers help prevent unnecessary buffering by intermediaries.

## 6. Test Using curl

Keep the FastAPI server running.

Open another VS Code terminal and execute:

```powershell
curl.exe -N -X POST http://127.0.0.1:8000/chat/stream -H "Accept: text/event-stream"
```

The `-N` option disables curl output buffering so incoming chunks appear progressively.

### Expected Output

```text
data: "Hello! "

data: "This "

data: "response "

data: "is "

data: "being "

data: "sent "

data: "from "

data: "FastAPI "

...

data: [DONE]
```

**Test Result:** Successfully verified.

The curl output confirmed that individual chunks were received progressively and the final `[DONE]` event was delivered.

## 7. Browser Streaming Demonstration

Open the browser:

http://127.0.0.1:8000/

Click the **Start streaming** button.

The browser interface uses:

- JavaScript `fetch()` to send a POST request.
- `response.body.getReader()` to read incoming stream chunks.
- `TextDecoder` to decode incoming bytes.
- SSE event parsing to identify individual data events.
- DOM updates to display incoming text progressively.
- `[DONE]` detection to identify successful completion.

### Browser Screenshot

The following screenshot demonstrates the FastAPI streaming application in the browser.

![Streaming Browser Demonstration](screenshots/streaming_browser_demo.png)

**Screenshot file:** `screenshots/streaming_browser_demo.png`

## 8. Automated Testing

The project includes automated tests using Pytest and FastAPI TestClient.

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

### Test Execution Results

```text
collected 3 items

tests/test_main.py::test_health_endpoint PASSED

tests/test_main.py::test_home_page PASSED

tests/test_main.py::test_stream_endpoint_returns_sse_and_done PASSED

==============================
3 passed, 1 warning
==============================
```

**Testing Summary:**

- Total tests: 3
- Passed: 3
- Failed: 0
- Warnings: 1

All three automated tests passed successfully.

The Starlette HTTPX deprecation warning did not affect the test results.

## 9. Client Disconnect Handling

The asynchronous generator checks the client's connection using:

```python
await request.is_disconnected()
```

If the client disconnects, the generator stops producing additional chunks.

The implementation also handles:

```python
asyncio.CancelledError
```

This allows the application to handle streaming task cancellation when a client disconnects.

## 10. Why Streaming Improves User Experience

1. Users see the first words immediately instead of waiting for the complete response.
2. Progressive output makes the application feel faster and more responsive.
3. Users can read the generated content while the server continues processing.
4. Streaming allows the client to detect completion or connection interruption as the response progresses.

## 11. Concepts Demonstrated

### StreamingResponse

FastAPI's `StreamingResponse` sends response content incrementally rather than returning the entire response at once.

### Server-Sent Events (SSE)

SSE provides a standard format for sending server-to-client events using `data:` fields separated by blank lines.

### Async Generators

Asynchronous generators use `async def` and `yield` to generate and deliver chunks progressively.

### Fetch API and ReadableStream

JavaScript `fetch()` and `ReadableStream` allow the browser to receive and display incoming response data progressively.

## 12. Limitations

- This demonstration uses a fixed text response rather than a live LLM response.
- A short delay between chunks is included to make streaming visible.
- The browser uses fetch with a stream reader because the native EventSource API does not support POST requests.
- Production applications should include authentication, input validation, rate limiting and appropriate error handling.

## 13. GitHub Submission

**GitHub Repository:**

https://github.com/kalyanasundar66/Week5_Day1_SecondHalf-Task-1-Streaming-Endpoint

To commit and push subsequent changes:

```powershell
git add .
git commit -m "Finalize Task 1 Streaming Endpoint"
git push origin main
```

Verify repository status:

```powershell
git status
```

Expected:

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

## 14. Final Conclusion

The Streaming Endpoint project successfully demonstrates real-time text streaming using FastAPI and Server-Sent Events.

The implementation includes:

- FastAPI POST streaming endpoint.
- StreamingResponse with SSE media type.
- Individual SSE data chunks.
- Asynchronous generators.
- Final `[DONE]` event.
- Client disconnect handling.
- curl streaming verification.
- Browser-based progressive text rendering.
- Automated testing using Pytest.
- Browser demonstration screenshot.

All three automated tests passed successfully.

**Task 1 — Streaming Endpoint: Implementation and testing completed.**