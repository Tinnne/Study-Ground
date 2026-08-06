from playwright.async_api import async_playwright
import asyncio

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch_persistent_context(user_data_dir="/user_data", headless=False)
        page = await browser.new_page()

        await page.goto("https://olx.co.id/mobil-bekas_c198")

        await page.pause()


asyncio.run(main())