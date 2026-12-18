import asyncio

async def gemini_responce():
    print("Connecting to Gemini...")
    
    await asyncio.sleep(2)
    
    print("Gemini response received")
    
    
asyncio.run(gemini_responce())