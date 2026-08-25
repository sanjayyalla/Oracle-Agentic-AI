import httpx
import asyncio

# async def get_joke():
#     async with httpx.AsyncClient() as client:          # opens connection pool (async)
#         response = await client.get("https://official-joke-api.appspot.com/random_joke")
#         print(response.json())
#         return response.json()

# asyncio.run(get_joke())

# async def get_joke(client, n):
#     response = await client.get("https://official-joke-api.appspot.com/random_joke")
#     return f"Joke {n}: {response.json()['setup']}"

# async def main():
#     async with httpx.AsyncClient() as client:
#         jokes = await asyncio.gather(*[get_joke(client, i) for i in range(5)])
#         for j in jokes:
#             print(j)

# asyncio.run(main())


# async def token_stream():
#     """Simulates an LLM streaming tokens back one at a time."""
#     tokens = ["The", " sky", " is", " blue", " today", "."]
#     for token in tokens:
#         await asyncio.sleep(0.3)   # simulates network delay before EACH token arrives
#         yield token                # this makes it an async generator

# async def main():
#     async for token in token_stream():   # note: async for, not for
#         print(token, end="", flush=True)

# asyncio.run(main())

async def slow_tool_call():
    try:
        print("Tool call started...")
        await asyncio.sleep(10)
        return "tool result"
    except asyncio.CancelledError:
        print("Tool call was cancelled — cleaning up")
        raise   # important: re-raise so the cancellation actually propagates

async def main():
    task = asyncio.create_task(slow_tool_call())
    await asyncio.sleep(2)     # give it 2 seconds
    task.cancel()              # then give up on it
    try:
        await task
    except asyncio.CancelledError:
        print("Confirmed: task is cancelled")

asyncio.run(main())
