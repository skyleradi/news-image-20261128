#!/usr/bin/env bash
# Rebuild entry.png from the four generator modules.
#
# The chain: stories.py holds the day's verified facts, icons.py draws the
# scenes, build_parts.py projects the world map, build.py assembles entry.html at
# 1024x1024. A headless browser shots that page at 2x and PIL halves it, which is
# what lands the outlines on exact pixels instead of resampling them.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE"
python3 build.py
python3 - <<'PY'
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
            raise SystemExit(f'page is {tall}px tall, not 1024: a panel overflows')
        await page.screenshot(path='render2x.png')
        await browser.close()

asyncio.run(shoot())

# Quantise to a bounded palette before saving. Two reasons, both measured on this
# page rather than assumed:
#   * the competition's tie-break is artifact BYTES, lower winning, so a smaller
#     file is a direct rank advantage when two entries' judge rates are close;
#   * the page is drawn from a small flat palette already, so most of its entropy
#     is anti-aliasing fuzz on type -- 86,735 distinct colours for roughly forty
#     real ones. Bounding the palette discards that fuzz and costs little.
# 160 colours is the chosen point: 690 KB -> ~375 KB with the smallest text
# (source attributions in parentheses) still legible at 3x zoom. Below ~128 the
# smallest serifs start merging, which is not worth the bytes.
page = Image.open('render2x.png').convert('RGB').resize((1024, 1024), Image.LANCZOS)
page = page.quantize(colors=160, method=Image.FASTOCTREE, dither=Image.NONE).convert('RGB')
page.save('entry.png', optimize=True)
os.remove('render2x.png')
print('entry.png', os.path.getsize('entry.png'), 'bytes,', page.size)
PY
