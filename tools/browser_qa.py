#!/usr/bin/env python3
"""Browser QA: overflow (line-rect), console errors, menu bbox, typography,
reveal safety at 390px with zero scrolling, first-paint text visibility."""
import json, sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8417"
PAGES = ["", "emergency-water-removal-rocky-mount-nc", "crawl-space-water-damage-rocky-mount-nc",
         "flood-damage-restoration-rocky-mount-nc", "sewage-backup-cleanup-rocky-mount-nc",
         "burst-pipe-water-damage-rocky-mount-nc", "ceiling-roof-leak-water-damage-rocky-mount-nc",
         "mold-remediation-rocky-mount-nc", "mobile-home-water-damage-rocky-mount-nc",
         "structural-drying-rocky-mount-nc", "water-damage-repair-rocky-mount-nc",
         "commercial-water-damage-rocky-mount-nc", "what-to-do-after-water-damage-rocky-mount-nc",
         "about", "contact"]

MEASURE = """() => {
  const vw = innerWidth;
  const out = {vw, scrollW: document.documentElement.scrollWidth, badLines: [], hiddenText: 0};
  // line-rect overflow: any text line extending past viewport
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const range = document.createRange();
  let node;
  while (node = walker.nextNode()) {
    if (!node.textContent.trim()) continue;
    const parent = node.parentElement;
    if (!parent || parent.closest('.callpill-wrap')) continue;
    range.selectNodeContents(node);
    for (const r of range.getClientRects()) {
      if (r.width && (r.right > vw + 1 || r.left < -1)) {
        out.badLines.push({text: node.textContent.trim().slice(0, 60),
                           left: Math.round(r.left), right: Math.round(r.right)});
        if (out.badLines.length >= 5) break;
      }
    }
    if (out.badLines.length >= 5) break;
  }
  // reveal-hidden content check (opacity 0 elements with text)
  document.querySelectorAll('.reveal').forEach(el => {
    const cs = getComputedStyle(el);
    if (parseFloat(cs.opacity) < 0.05 && el.textContent.trim()) out.hiddenText++;
  });
  const h1 = document.querySelector('h1');
  const h2 = document.querySelector('main h2');
  const p = document.querySelector('main .lede, main .prose p');
  out.h1 = h1 ? parseFloat(getComputedStyle(h1).fontSize) : null;
  out.h2 = h2 ? parseFloat(getComputedStyle(h2).fontSize) : null;
  out.body = parseFloat(getComputedStyle(document.body).fontSize);
  out.p = p ? parseFloat(getComputedStyle(p).fontSize) : null;
  const toggle = document.querySelector('.nav-toggle');
  if (toggle) {
    const r = toggle.getBoundingClientRect();
    out.toggle = {left: Math.round(r.left), right: Math.round(r.right),
                  visible: r.width > 0 && r.left >= 0 && r.right <= vw};
  }
  out.title = document.title;
  return out;
}"""

def main():
    fails = []
    typo = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width, label in [(1440, "desktop"), (390, "mobile")]:
            for slug in PAGES:
                page = browser.new_page(viewport={"width": width, "height": 900})
                errors = []
                page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                page.on("pageerror", lambda e: errors.append(str(e)))
                failed = []
                page.on("requestfailed", lambda r: failed.append(r.url))
                page.goto(f"{BASE}/{slug}", wait_until="networkidle")
                # zero-scroll reveal check first (before any waiting beyond load)
                m0 = page.evaluate(MEASURE)
                if width == 390 and m0["hiddenText"]:
                    # safety timer is 2.5s; wait and re-measure
                    page.wait_for_timeout(2800)
                    m1 = page.evaluate(MEASURE)
                    if m1["hiddenText"]:
                        fails.append(f"{label} /{slug}: {m1['hiddenText']} reveal blocks still hidden after safety timer")
                m = page.evaluate(MEASURE)
                name = slug or "home"
                if m["scrollW"] > width + 1:
                    fails.append(f"{label} {name}: scrollW {m['scrollW']} > {width}")
                if m["badLines"]:
                    fails.append(f"{label} {name}: line overflow {m['badLines']}")
                if errors:
                    fails.append(f"{label} {name}: console errors {errors}")
                real_failed = [u for u in failed if "fonts.g" not in u]
                if real_failed:
                    fails.append(f"{label} {name}: failed requests {real_failed}")
                if width == 390 and not m["toggle"]["visible"]:
                    fails.append(f"mobile {name}: menu toggle off-screen {m['toggle']}")
                typo.setdefault(label, {})[name] = (m["h1"], m["h2"], m["p"], m["body"])
                page.close()
        browser.close()
    for label, data in typo.items():
        h1s = {v[0] for v in data.values()}
        h2s = {v[1] for v in data.values()}
        ps = {v[2] for v in data.values()}
        bodies = {v[3] for v in data.values()}
        print(f"{label}: H1 sizes {sorted(h1s)} H2 sizes {sorted(h2s)} p sizes {sorted(ps)} body {sorted(bodies)}")
        if len(h1s) != 1:
            fails.append(f"{label}: H1 sizes differ across pages {data}")
        if len(h2s) != 1:
            fails.append(f"{label}: H2 sizes differ across pages")
        if bodies != {20.0}:
            fails.append(f"{label}: body font not 20px {bodies}")
    if fails:
        print(f"\nBROWSER QA FAIL ({len(fails)}):")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    print("\nBROWSER QA ALL PASS")

if __name__ == "__main__":
    main()
