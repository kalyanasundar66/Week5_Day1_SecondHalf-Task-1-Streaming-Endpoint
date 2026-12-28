# Streaming Endpoint — FastAPI + Server-Sent Events

A beginner-friendly implementation of `POST /chat/stream` using FastAPI's `StreamingResponse` and Server-Sent Events (SSE). It includes a browser page that reads the response with `fetch()` and a stream reader.

## Project structure

```text
Streaming Endpoint/
├── app/
│   ├── __init__.py
│   └── main.py
├── static/
│   └── index.html
├── tests/
│   └── test_main.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## 1. Create and activate a virtual environment (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this in the current terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 2. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Start the FastAPI server

Run from the project root (`Streaming Endpoint`):

```powershell
uvicorn app.main:app --reload
```

Open **http://127.0.0.1:8000/** and click **Start streaming**. The text should appear gradually. API documentation is available at **http://127.0.0.1:8000/docs**.

## 4. Test with curl

Keep Uvicorn running and open a second terminal:

```powershell
curl.exe -N -X POST http://127.0.0.1:8000/chat/stream -H "Accept: text/event-stream"
```

`-N` disables curl's output buffering so each incoming event is shown as it arrives. Expected output resembles:

```text
data: "Hello! "

data: "This "

data: "response "
...
data: [DONE]
```

## 5. Run tests

```powershell
pytest -v
```

## How the endpoint works

- `POST /chat/stream` returns a `StreamingResponse` with `media_type="text/event-stream"`.
- `generate_chunks()` is an asynchronous generator. It yields one SSE event at a time.
- Each text chunk is sent as `data: <payload>` followed by a blank line (`\n\n`). The text payload is JSON-encoded so spaces, quotes, and Unicode are handled safely.
- The final event is `data: [DONE]` followed by a blank line.
- The generator checks `request.is_disconnected()` and exits if the client has disconnected. It also handles ASGI task cancellation without suppressing it.
- The response sets `Cache-Control: no-cache` and `X-Accel-Buffering: no` to discourage buffering by intermediaries.

## Why streaming improves user experience (4 lines)

1. Users see the first words immediately instead of waiting for the full response.
2. Progressive output makes the application feel faster and more responsive.
3. Users can start reading while the server is still generating the remaining text.
4. The client can detect completion or a connection interruption as the stream progresses.

## Notes and limitations

- This task uses a fixed demo message so you can learn streaming without needing an LLM API key.
- The demo intentionally waits 0.25 seconds between chunks so gradual rendering is easy to observe. Remove or reduce the delay in a production implementation.
- This is an SSE response carried over a `POST` request. The browser uses `fetch()` with `ReadableStream`; the native browser `EventSource` API is not used because it only supports GET connections.
- In a production app, validate request input, implement authentication/rate limits as needed, and return structured error events where appropriate.

## Suggested Git commands

```powershell
git init
git add .
git commit -m "Build FastAPI streaming endpoint with SSE demo"
git branch -M main
git remote add origin https://github.com/kalyanasundar66/Week5_Day1_SecondHalf-Task-1-Streaming-Endpoint.git
git push -u origin main
```
