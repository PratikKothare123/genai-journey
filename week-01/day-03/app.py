import asyncio


async def get_data():
    print("Fetching data...")

    await asyncio.sleep(2)

    print("Data received!")


asyncio.run(get_data())