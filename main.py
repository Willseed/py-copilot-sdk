import asyncio
from datetime import datetime
from copilot import CopilotClient

async def main():
    # Create and start client
    client = CopilotClient()
    await client.start()

    # Create a session
    session = await client.create_session({
        "model": "gpt-5-mini",
        "streaming": True
    })

    # Wait for response using session.idle event
    done = asyncio.Event()

    def on_event(event):
        if event.type.value == "assistant.message":
            print(event.data.content)
        elif event.type.value == "session.idle":
            done.set()

    session.on(on_event)

    prompt = f"""幫我蒐集台北股市今天交易量最大的股票代號，並列出前三名，時間是 {datetime.now().strftime('%Y-%m-%d')}。"""
    await session.send({"prompt": prompt})
    await done.wait()

    # Clean up
    await session.destroy()
    await client.stop()

asyncio.run(main())