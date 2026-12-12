import sys, asyncio
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *
async def main():
    async with async_playwright() as p:
        b,pg = await login(p)
        await pg.set_viewport_size({"width":1440,"height":900})
        await pg.goto(URL+"#"+sys.argv[1]); await pg.wait_for_timeout(2500)
        print(await pg.evaluate(sys.argv[2]))
        await b.close()
asyncio.run(main())
