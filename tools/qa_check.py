#!/usr/bin/env python3
"""QA gate for the Rocky Mount Astro rebuild. Verifies dist/ against the pastes.

Word-diff method (documented): visible words inside <main>, after removing
design-chrome elements (breadcrumb, eyebrows, hero badge, call words/buttons,
step numbers, form labels), must equal the paste body word multiset exactly.
Chrome is itemized in the findings, never hidden.
"""
import html as htmlmod
import json, re, sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path.home() / "workspace/rockymountwaterdamage-astro"
DIST = ROOT / "dist"
PASTES = Path.home() / "workspace/rockymount-water-damage/paste-updates"
LINK_RE = re.compile(r"\[https://rockymountwaterdamage\.site(/[^\]]*)?\]")
CHROME_CLASSES = {"breadcrumb", "eyebrow", "hero-badge", "call-word", "btn-call", "num"}

def words(text):
    return Counter(re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text.lower()))

class MainExtractor(HTMLParser):
    """Collect visible text + anchors inside <main>, skipping chrome elements."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_main = 0
        self.skip_stack = []   # tags being skipped (chrome / script / style / form)
        self.text = []
        self.anchors = []      # (text, href) inside main, outside chrome
        self._a = None
        self.h1 = []
        self._in_h1 = False
        self.faq_q = []
        self.faq_a = []
        self._faq_mode = None
        self._faq_buf = []
        self._in_faq_item = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = set((a.get("class") or "").split())
        if tag == "main":
            self.in_main += 1
        if not self.in_main:
            return
        if tag in ("script", "style", "form") or classes & CHROME_CLASSES:
            self.skip_stack.append(tag)
            return
        if self.skip_stack:
            if tag not in ("br", "img", "input", "hr", "meta", "link"):
                self.skip_stack.append(tag)
            return
        if tag == "h1":
            self._in_h1 = True
        if "faq-item" in classes:
            self._in_faq_item += 1
        if self._in_faq_item and tag == "h3":
            self._faq_mode = "q"; self._faq_buf = []
        elif self._in_faq_item and tag == "p":
            self._faq_mode = "a"; self._faq_buf = []
        if tag == "a":
            self._a = [a.get("href", ""), []]
    def handle_endtag(self, tag):
        if tag == "main" and self.in_main:
            self.in_main -= 1
            return
        if not self.in_main:
            return
        if self.skip_stack:
            if self.skip_stack and self.skip_stack[-1] == tag:
                self.skip_stack.pop()
            elif tag in self.skip_stack:
                while self.skip_stack and self.skip_stack[-1] != tag:
                    self.skip_stack.pop()
                if self.skip_stack:
                    self.skip_stack.pop()
            return
        if tag == "h1":
            self._in_h1 = False
        if self._faq_mode == "q" and tag == "h3":
            self.faq_q.append(" ".join("".join(self._faq_buf).split()))
            self._faq_mode = None
        elif self._faq_mode == "a" and tag == "p":
            self.faq_a.append(" ".join("".join(self._faq_buf).split()))
            self._faq_mode = None
        if tag == "div" and self._in_faq_item:
            self._in_faq_item -= 1
        if tag == "a" and self._a is not None:
            self.anchors.append((" ".join("".join(self._a[1]).split()), self._a[0]))
            self._a = None
    def handle_data(self, data):
        if not self.in_main or self.skip_stack:
            return
        self.text.append(data)
        if self._in_h1:
            self.h1.append(data)
        if self._faq_mode:
            self._faq_buf.append(data)
        if self._a is not None:
            self._a[1].append(data)

def paste_body_words(fname):
    raw = (PASTES / fname).read_text(encoding="utf-8")
    lines = raw.split("\n")
    start = next(i for i, ln in enumerate(lines) if ln.startswith("H1:"))
    h1 = lines[start][3:].strip()
    body = lines[start + 1:]
    body = [ln for ln in body if not ln.startswith("Footer:")]
    text = "\n".join(body).replace("[callback form]", " ")
    text = LINK_RE.sub(" ", text)
    return h1, words(h1 + " " + text)

def expected_links(page):
    out = []
    def walk(segs):
        for s in segs:
            if "a" in s:
                out.append((s["a"], s["href"]))
    for b in page["intro"]:
        walk(b["segs"])
    for s in page["sections"]:
        for b in s["blocks"]:
            if b["type"] == "p":
                walk(b["segs"])
            elif b["type"] == "list":
                for it in b["items"]:
                    walk(it)
            elif b["type"] == "faq":
                for f in b["items"]:
                    walk(f["q"]); walk(f["a"])
    return out

def main():
    pages = json.loads((ROOT / "src/data/pages.json").read_text())["pages"]
    fails = []
    total_links = 0
    total_faqs = 0
    for p in pages:
        slug = p["slug"]
        f = DIST / ("index.html" if slug == "" else f"{slug}.html")
        if not f.exists():
            fails.append(f"{slug or '/'}: dist file missing")
            continue
        html = f.read_text(encoding="utf-8")
        label = slug or "/"
        # title / meta byte-equal
        m = re.search(r"<title>(.*?)</title>", html, re.S)
        if not m or htmlmod.unescape(m.group(1)) != p["title"]:
            fails.append(f"{label}: title mismatch {m.group(1) if m else None!r}")
        m = re.search(r'<meta name="description" content="(.*?)"', html, re.S)
        if not m or htmlmod.unescape(m.group(1)) != p["meta"]:
            fails.append(f"{label}: meta mismatch")
        # canonical / og / twitter / theme-color
        canon = "https://rockymountwaterdamage.site/" if slug == "" else f"https://rockymountwaterdamage.site/{slug}"
        if f'<link rel="canonical" href="{canon}"' not in html:
            fails.append(f"{label}: canonical wrong")
        for needle in ('property="og:title"', 'property="og:image"', 'property="og:locale"',
                       'name="twitter:card"', 'name="theme-color"'):
            if needle not in html:
                fails.append(f"{label}: missing {needle}")
        if 'name="robots" content="noindex' in html:
            fails.append(f"{label}: unexpected noindex")
        # extract main
        ex = MainExtractor()
        ex.feed(html)
        h1_text = " ".join("".join(ex.h1).split())
        paste_h1, paste_words = paste_body_words(p["file"])
        if h1_text != paste_h1:
            fails.append(f"{label}: H1 mismatch {h1_text!r} vs {paste_h1!r}")
        if html.count("<h1") != 1:
            fails.append(f"{label}: H1 count {html.count('<h1')}")
        rendered_words = words(" ".join(ex.text))
        if rendered_words != paste_words:
            fails.append(f"{label}: WORD-DIFF missing={dict(paste_words - rendered_words)} "
                         f"extra={dict(rendered_words - paste_words)}")
        # links: body anchors == expected, in order
        exp = expected_links(p)
        total_links += len(exp)
        if ex.anchors != exp:
            fails.append(f"{label}: link mismatch\n  expected {exp}\n  got      {ex.anchors}")
        # self-links in body
        self_href = "/" if slug == "" else f"/{slug}"
        for text, href in ex.anchors:
            if href == self_href:
                fails.append(f"{label}: body self-link {text!r}")
        # FAQ visible == schema
        schemas = [json.loads(s) for s in
                   re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]
        faq_schema = next((s for s in schemas if s.get("@type") == "FAQPage"), None)
        total_faqs += len(ex.faq_q)
        if ex.faq_q:
            if not faq_schema:
                fails.append(f"{label}: FAQs visible but no FAQPage schema")
            else:
                sq = [q["name"] for q in faq_schema["mainEntity"]]
                sa = [q["acceptedAnswer"]["text"] for q in faq_schema["mainEntity"]]
                if sq != ex.faq_q or sa != ex.faq_a:
                    fails.append(f"{label}: FAQ visible != schema")
        elif faq_schema:
            fails.append(f"{label}: FAQPage schema but no visible FAQs")
        # dashes / AI word / phone
        visible = " ".join(ex.text)
        if "—" in visible or "–" in visible:
            fails.append(f"{label}: em/en dash in rendered text")
        if re.search(r"\bAI\b", visible):
            fails.append(f"{label}: 'AI' word present")
        tels = set(re.findall(r'href="tel:([^"]+)"', html))
        if tels != {"+12523582834"}:
            fails.append(f"{label}: tel links {tels}")
        # images referenced exist
        seen_imgs = set()
        for src in re.findall(r'(?:src|srcset)="(/images/[^"]+)"', html):
            for part in src.split(","):
                path = part.strip().split(" ")[0]
                if path.startswith("/images/") and path not in seen_imgs:
                    seen_imgs.add(path)
                    if not (DIST / path.lstrip("/")).exists():
                        fails.append(f"{label}: missing image {path}")
        print(f"{label}: {sum(paste_words.values())} words, {len(exp)} links, {len(ex.faq_q)} FAQs")

    # sitewide files
    sm = (DIST / "sitemap.xml").read_text()
    if sm.count("<loc>") != 15:
        fails.append(f"sitemap locs {sm.count('<loc>')} != 15")
    if "<changefreq>" in sm or "<priority>" in sm:
        fails.append("sitemap has changefreq/priority (loc+lastmod only)")
    robots = (DIST / "robots.txt").read_text()
    if "Sitemap: https://rockymountwaterdamage.site/sitemap.xml" not in robots:
        fails.append("robots.txt sitemap line missing")
    redir = [ln for ln in (DIST / "_redirects").read_text().splitlines()
             if ln.strip() and not ln.startswith("#")]
    if len(redir) != 18:
        fails.append(f"_redirects rules {len(redir)} != 18")
    for ln in redir:
        target = ln.split()[1]
        tf = DIST / (target.lstrip("/") + ".html")
        if not tf.exists():
            fails.append(f"redirect target missing: {ln}")
    nf = (DIST / "404.html").read_text()
    if 'name="robots" content="noindex' not in nf:
        fails.append("404 missing noindex")
    contact = (DIST / "contact.html").read_text()
    for needle in ('action="https://formsubmit.co/noorullahchhachher3@gmail.com"',
                   'name="_subject"', 'name="_template"', 'name="_captcha"'):
        if needle not in contact:
            fails.append(f"contact form missing {needle}")
    # internal hrefs resolve (all pages, incl chrome)
    for f in DIST.glob("*.html"):
        html = f.read_text(encoding="utf-8")
        for href in re.findall(r'href="(/[^"#]*)"', html):
            if href == "/":
                continue
            if href.startswith(("/images/", "/_astro/")) or "." in href.rsplit("/", 1)[-1]:
                if not (DIST / href.lstrip("/")).exists():
                    fails.append(f"{f.name}: dead asset href {href}")
            elif not (DIST / (href.lstrip("/") + ".html")).exists():
                fails.append(f"{f.name}: dead internal href {href}")

    print(f"\nTOTAL: {len(pages)} pages, {total_links} body links, {total_faqs} FAQs")
    if fails:
        print(f"\nFAIL ({len(fails)}):")
        for x in fails:
            print(" -", x)
        sys.exit(1)
    print("QA ALL PASS")

if __name__ == "__main__":
    main()
