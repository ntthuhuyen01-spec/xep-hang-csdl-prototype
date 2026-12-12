import asyncio, os
from playwright.async_api import async_playwright
# Đường dẫn file index.html của repo (mặc định: thư mục gốc repo, 2 cấp trên thư mục script)
REPO_INDEX = os.environ.get("XH_INDEX", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "index.html")))
URL = "file://" + REPO_INDEX
async def login(p):
    exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
    b = await p.chromium.launch(executable_path=exe, args=["--no-sandbox"]) if exe else await p.chromium.launch()
    pg = await b.new_page(viewport={"width":1440,"height":900})
    await pg.goto(URL)
    await pg.wait_for_timeout(1500)
    await pg.get_by_text("Quản trị hệ thống (superadmin)").click()
    await pg.wait_for_timeout(300)
    await pg.get_by_role("button", name="Đăng nhập").click()
    await pg.wait_for_timeout(2000)
    return b, pg
