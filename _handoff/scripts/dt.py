import sys, asyncio
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *
async def main():
    async with async_playwright() as p:
        b,pg = await login(p)
        await pg.set_viewport_size({"width":1440,"height":900})
        for i,r in enumerate(sys.argv[1].split(',')):
            await pg.goto(URL+"#"+r); await pg.wait_for_timeout(2000)
            if len(sys.argv)>2:
                await pg.click(sys.argv[2]); await pg.wait_for_timeout(1500); print(pg.url)
            await pg.screenshot(path=f"/tmp/dt{i}.png")
        await b.close()
asyncio.run(main())
