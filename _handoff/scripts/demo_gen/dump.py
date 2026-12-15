import sys, asyncio, json
sys.path.insert(0,'/home/user/xep-hang-csdl-prototype/_handoff/scripts')
from lib import *
async def main():
    async with async_playwright() as p:
        b,pg = await login(p)
        d=await pg.evaluate("()=>{let o={};for(let i=0;i<localStorage.length;i++){let k=localStorage.key(i);o[k]=localStorage.getItem(k)};return o}")
        json.dump(d,open('/tmp/w/ls.json','w'),ensure_ascii=False)
        await b.close()
asyncio.run(main())
