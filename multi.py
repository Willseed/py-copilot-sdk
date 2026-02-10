#!/usr/bin/env python3

import asyncio
from copilot import CopilotClient


async def main():
    # Create and start client
    client = CopilotClient()
    await client.start()

    try:
        session = await client.create_session({
            "model": "gpt-5-mini",
        })

        # Wait for response using session.idle event
        done = asyncio.Event()
        response = None

        def on_event(event):
            nonlocal response
            if event.type.value == "assistant.message":
                response = event.data.content
            elif event.type.value == "session.idle":
                done.set()

        session.on(on_event)
        await session.send({"prompt": "Hello!"})
        await done.wait()

        if response:
            print(response)

        # Clean up session
        await session.destroy()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        await client.stop()


asyncio.run(main())
