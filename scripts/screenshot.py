"""Web 視口 before/after 截圖＋紅框標註（證據硬步⑤）。
用法：python scripts/screenshot.py <before|after> [url]
需：pip install playwright pillow && playwright install chromium
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "evidence"
VIEWPORTS = [(1280, 800), (1024, 768)]


def capture(tag: str, url: str, role: str = "guest"):
    OUT.mkdir(exist_ok=True)
    origin = url.split("/?")[0].rstrip("/")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for w, h in VIEWPORTS:
            page = browser.new_page(viewport={"width": w, "height": h})
            page.goto(origin + "/login/" + role)
            page.goto(url)
            page.wait_for_selector("#list")
            raw = OUT / f"{tag}_{w}.png"
            page.screenshot(path=str(raw))
            box = page.locator("#list").bounding_box()
            page.close()
            im = Image.open(raw).convert("RGB")
            d = ImageDraw.Draw(im)
            if box:
                d.rectangle(
                    [box["x"] - 4, box["y"] - 4, box["x"] + box["width"] + 4, box["y"] + box["height"] + 4],
                    outline=(255, 0, 0),
                    width=4,
                )
            im.save(OUT / f"{tag}_{w}_redbox.png")
        browser.close()
    print(f"saved {tag} screenshots to {OUT}")


if __name__ == "__main__":
    tag = sys.argv[1] if len(sys.argv) > 1 else "before"
    url = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:5000/?sort=asc"
    role = sys.argv[3] if len(sys.argv) > 3 else "guest"
    capture(tag, url, role)