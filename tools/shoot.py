#!/usr/bin/env python3
"""Screenshot every page: desktop 1440 (viewport + full) and mobile 390 (viewport + full)."""
import os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8417"
OUT = Path.home() / "workspace/rockymountwaterdamage-astro/qa/screenshots"
PAGES = ["", "emergency-water-removal-rocky-mount-nc", "crawl-space-water-damage-rocky-mount-nc",
         "flood-damage-restoration-rocky-mount-nc", "sewage-backup-cleanup-rocky-mount-nc",
         "burst-pipe-water-damage-rocky-mount-nc", "ceiling-roof-leak-water-damage-rocky-mount-nc",
         "mold-remediation-rocky-mount-nc", "mobile-home-water-damage-rocky-mount-nc",
         "structural-drying-rocky-mount-nc", "water-damage-repair-rocky-mount-nc",
         "commercial-water-damage-rocky-mount-nc", "what-to-do-after-water-damage-rocky-mount-nc",
         "about", "contact"]
only = sys.argv[1:] or None

def shoot(browser, slug, width, height, tag):
    name = slug or "home"
    page = browser.new_page(viewport={"width": width, "height": height})
    page.goto(f"{BASE}/{slug}", wait_until="networkidle")
    page.wait_for_timeout(600)
    # scroll through to trigger reveals, then back to top
    page.evaluate("""async () => {
      const h = document.body.scrollHeight;
      for (let y = 0; y < h; y += 700) { scrollTo(0, y); await new Promise(r => setTimeout(r, 90)); }
      scrollTo(0, 0);
    }""")
    page.wait_for_timeout(700)
    page.evaluate("Promise.race([Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; }))), new Promise(r => setTimeout(r, 4000))])")
    page.wait_for_timeout(400)
    page.screenshot(path=str(OUT / f"{name}-{tag}.png"))
    page.screenshot(path=str(OUT / f"{name}-{tag}-full.png"), full_page=True)
    page.close()
    print("shot", name, tag)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("TMPDIR", str(OUT.parent / "tmp-chrome"))
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for slug in PAGES:
            if only and (slug or "home") not in only:
                continue
            shoot(browser, slug, 1440, 900, "desktop")
            shoot(browser, slug, 390, 844, "mobile")
        browser.close()

if __name__ == "__main__":
    main()
