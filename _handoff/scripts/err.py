import sys, asyncio
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *
async def main():
    routes=[l.strip() for l in open(sys.argv[1])]
    async with async_playwright() as p:
        b,pg = await login(p)
        errs=[]
        pg.on("pageerror", lambda e: errs.append(str(e)[:120]))
        for r in routes:
            await pg.goto(URL+"#"+r); await pg.wait_for_timeout(1200)
        print(len(errs), errs[:5])
        await b.close()
asyncio.run(main())
