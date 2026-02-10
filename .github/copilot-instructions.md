# Copilot Instructions

## Project Overview

This is a Python project using the `github-copilot-sdk` library to interact with GitHub Copilot programmatically. It demonstrates creating sessions, sending prompts, and handling async event-driven responses.

## Setup & Running

```bash
# Install dependencies (using uv)
uv sync

# Run scripts
uv run python main.py
uv run python multi.py
```

## Architecture

The project uses an async event-driven pattern with the Copilot SDK:

1. Create a `CopilotClient` and call `await client.start()`
2. Create a session with `await client.create_session({"model": "..."})`
3. Register event handlers with `session.on(callback)` to handle:
   - `assistant.message` - Contains the response content
   - `session.idle` - Signals the response is complete
4. Send prompts with `await session.send({"prompt": "..."})`
5. Clean up with `await session.destroy()` and `await client.stop()`

## Key Conventions

- Use `asyncio.Event()` to wait for `session.idle` before proceeding
- Always wrap session logic in try/finally to ensure `client.stop()` is called
- Event type values are accessed via `event.type.value` (string comparison)
- Response content is in `event.data.content`
