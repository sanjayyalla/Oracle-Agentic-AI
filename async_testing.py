# import asyncio, time

# async def call_api(name, delay):
#     await asyncio.sleep(delay)
#     return f"{name} done"

# async def main():
#     start = time.time()
#     r1, r2, r3 = await asyncio.gather(
#         call_api("API-1", 2),
#         call_api("API-2", 2),
#         call_api("API-3", 2),
#     )
#     # print(r1, r2, r3)
#     print(time.time() - start)   # ~2 seconds — all ran concurrently!

# asyncio.run(main())

import asyncio

async def fetch_data():
    print("Fetching...")
    
    print("Done fetching")
    return "data"

async def main():
    result = await fetch_data()
    print(result)

asyncio.run(main())
