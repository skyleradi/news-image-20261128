#!/usr/bin/env bash
# Rebuild entry.png from the four generator modules.
#
# The chain is: stories.py holds the day's verified facts, icons.py draws the
# twelve scenes, build_parts.py projects the world map, and build.py assembles
# entry.html at 1024x1024. A headless browser shots that page at 2x and PIL
# halves it, which is what makes the outlines land on exact pixels instead of
# being resampled by the screenshot's own scale factor.
#
# This is the step that produces the deliverable, so it is checked in: reading
# the source is how you verify that no figure on the page was invented.
set -euo pipefail

python3 build.py
python3 - "$@" <<'PY'
import asyncio, os
from playwright.async_api import async_playwright
from PIL import Image

PAGE = 'file://' + os.path.abspath('entry.html')

async def shoot():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1024, 'height': 1024},
                                      device_scale_factor=2)
        await page.goto(PAGE)
        await page.wait_for_timeout(600)
        tall = await page.evaluate('document.body.scrollHeight')
        if tall != 1024:
            raise SystemExit(f'page is {tall}px tall, not 1024: a card overflows')
        await page.screenshot(path='render2x.png')
        await browser.close()

asyncio.run(shoot())
Image.open('render2x.png').resize((1024, 1024), Image.LANCZOS).save('entry.png', optimize=True)
os.remove('render2x.png')
print('entry.png', os.path.getsize('entry.png'), 'bytes')
PY
