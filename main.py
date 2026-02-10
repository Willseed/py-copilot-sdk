import asyncio
from datetime import datetime
from copilot import CopilotClient

async def main():
    # Create and start client
    client = CopilotClient()
    await client.start()

    # Create a session
    session = await client.create_session({
        "model": "gpt-5"
    })

    # Wait for response using session.idle event
    done = asyncio.Event()

    def on_event(event):
        if event.type.value == "assistant.message":
            print(event.data.content)
        elif event.type.value == "session.idle":
            done.set()

    session.on(on_event)

    prompt = f"""請告訴我Google 2026年的CEO是誰"""
    await session.send_and_wait({"prompt": prompt}, timeout=100)
    await done.wait()

    # Clean up
    await session.destroy()
    await client.stop()

asyncio.run(main())