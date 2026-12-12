#!/usr/bin/env python3
"""Parse the 15 pasted pages into structured JSON for the Astro build.

Fidelity rules enforced here:
- Every paste body word is accounted for (coverage check vs paste text).
- Link anchors are hand-mapped and asserted to sit immediately before
  their bracket annotation in the paste.
- Headings are hand-listed exact strings; parser fails on any drift.
Output: src/data/pages.json
"""
import json, re, sys
from collections import Counter
from pathlib import Path

PASTES = Path.home() / "workspace/rockymount-water-damage/paste-updates"
OUT = Path.home() / "workspace/rockymountwaterdamage-astro/src/data/pages.json"
DOMAIN = "https://rockymountwaterdamage.site"

# section: (heading, treatment, opts)  treatment: prose|cards|steps|checklist|split-image|faq|final|form-section
# opts: eyebrow, dark, cols, image, split (split header w/ intro right)
PAGES = [
 dict(file="01-homepage.md", slug="", hero="hero-home", accent="Rocky Mount, NC",
      eyebrow="Water damage restoration", badge=("24/7 live answer", "Nash & Edgecombe counties"),
      trust=True, intro_paras=1,
      sections=[
        ("What does water damage restoration in Rocky Mount involve?", "prose", dict(eyebrow="The work", split=True)),
        ("Why Water Behaves Differently in Rocky Mount Homes", "cards", dict(eyebrow="Local conditions", cols=3, cards=3)),
        ("What Our Crew Handles", "services", dict(eyebrow="Services", cols=4)),
        ("How a Job Runs", "steps", dict(eyebrow="Our process", dark=True, cols=5)),
        ("Insurance in North Carolina, in Plain Words", "split-image", dict(eyebrow="Insurance", image="section-inspection")),
        ("Where We Work", "split-image", dict(eyebrow="Service area", image="section-river", flip=True)),
        ("Questions Rocky Mount Homeowners Ask", "faq", dict(eyebrow="FAQ")),
        ("Water in Your Rocky Mount Home Right Now?", "final", dict()),
      ],
      leads=["The crawl space.", "The humidity.", "The river.",
             "Standing water, any hour.", "Pipes and water heaters.", "Sewer and septic backups.",
             "Storms, roofs and AC leaks.", "Mold.", "Manufactured homes.", "Drying and rebuild.",
             "Businesses, churches and rentals."],
      anchors=["crawl space water damage", "flood damage restoration", "Emergency water removal",
               "Burst pipe water damage", "Sewage and septic backup cleanup",
               "Ceiling and roof leak water damage", "Mold remediation", "Mobile home water damage",
               "Structural drying", "water damage repair", "Commercial water damage",
               "what to do after water damage"]),
 dict(file="02-emergency-water-removal.md", slug="emergency-water-removal-rocky-mount-nc", hero="hero-emergency",
      accent="Rocky Mount, NC", eyebrow="Emergency water removal", badge=("Live answer, 24 hours", "Rooms and crawl space extracted"),
      trust=True, intro_paras=1,
      sections=[
        ("How fast does the water need to come out?", "prose", dict(eyebrow="Speed matters", split=True)),
        ("Slab Home or Crawl Space Home?", "cards", dict(eyebrow="Your foundation", cols=2, cards=2)),
        ("What the Crew Does on Arrival", "checklist", dict(eyebrow="On arrival", cols=2)),
        ("While You Wait", "checklist", dict(eyebrow="First steps", cols=2)),
        ("The Calls We Get Every Week", "checklist", dict(eyebrow="Common calls", cols=2)),
        ("Storm Nights", "prose", dict(eyebrow="Storm response", dark=True, split=True)),
        ("Emergency Water Removal FAQs", "faq", dict(eyebrow="FAQ")),
        ("Standing Water Right Now?", "final", dict()),
      ],
      leads=["Crawl space home.", "Slab home."],
      anchors=["crawl space water damage", "structural drying", "burst pipe water damage",
               "ceiling and roof leak water damage", "water damage restoration in Rocky Mount"]),
 dict(file="03-crawl-space-water-damage.md", slug="crawl-space-water-damage-rocky-mount-nc", hero="hero-crawl-space",
      accent="Rocky Mount, NC", eyebrow="Crawl space water damage", badge=("Pumped, dried and measured", "Subfloor and joist repair"),
      trust=True, intro_paras=1,
      sections=[
        ("Is water in a crawl space an emergency?", "prose", dict(eyebrow="First question", split=True)),
        ("Signs of Water Under Your House", "checklist", dict(eyebrow="Warning signs", cols=2)),
        ("Where the Water Comes From", "prose", dict(eyebrow="Sources", split=True)),
        ("How We Dry a Crawl Space", "steps", dict(eyebrow="Our process", cols=4)),
        ("Soft Floors: Saving the Subfloor and Joists", "checklist", dict(eyebrow="Floor repair", cols=2, image="section-crawl-house")),
        ("Rot, Termites or Both?", "prose", dict(eyebrow="Diagnosis", split=True)),
        ("Keeping It Dry: What Your Crawl Space Actually Needs", "checklist", dict(eyebrow="Moisture control", cols=2)),
        ("After a Tar River Flood", "prose", dict(eyebrow="Flood cleanup", split=True)),
        ("Crawl Space FAQs", "faq", dict(eyebrow="FAQ")),
        ("Water Under Your House? Call Today", "final", dict()),
      ],
      leads=[],
      anchors=["water damage repair", "mold remediation", "flood damage restoration",
               "water damage restoration in Rocky Mount"]),
 dict(file="04-flood-damage.md", slug="flood-damage-restoration-rocky-mount-nc", hero="hero-flood",
      accent="Rocky Mount, NC", eyebrow="Flood damage restoration", badge=("Mud-out and sanitizing", "Crawl space cleaned, not skipped"),
      trust=True, intro_paras=1,
      sections=[
        ("Is flood water in my house dangerous?", "prose", dict(eyebrow="Health first", split=True)),
        ("The River Crests After the Rain Stops", "prose", dict(eyebrow="The Tar River", split=True)),
        ("Flash Floods Count Too", "prose", dict(eyebrow="Flash floods", split=True)),
        ("Before You Go Back In", "checklist", dict(eyebrow="Safety", cols=2)),
        ("What We Do on a Flood Job", "steps", dict(eyebrow="Our process", cols=4)),
        ("What Usually Stays and What Usually Goes", "cards", dict(eyebrow="Materials", cols=2, cards=4)),
        ("Flood Insurance in North Carolina", "prose", dict(eyebrow="Insurance", split=True)),
        ("Flood FAQs", "faq", dict(eyebrow="FAQ")),
        ("Start Your Flood Recovery", "final", dict()),
      ],
      leads=["Cleaned and kept:", "Removed:", "Depends:", "Ducts that were under water:"],
      anchors=["structural drying", "water damage repair", "crawl space water damage",
               "mold remediation", "sewage and septic backup cleanup",
               "water damage restoration in Rocky Mount"]),
 dict(file="05-sewage-septic-backup.md", slug="sewage-backup-cleanup-rocky-mount-nc", hero="hero-sewage",
      accent="Rocky Mount, NC", eyebrow="Sewage & septic backup", badge=("Full protective gear", "Crawl space checked for sewage"),
      trust=True, intro_paras=1,
      sections=[
        ("Is it safe to clean up sewage yourself?", "prose", dict(eyebrow="Health first", split=True)),
        ("A Main Sewer Line Backup Inside the City", "checklist", dict(eyebrow="City sewer", cols=2)),
        ("A Septic Backup Out in the County", "prose", dict(eyebrow="Septic systems", split=True)),
        ("Sewage Under the House", "prose", dict(eyebrow="Crawl spaces", split=True)),
        ("Our Cleanup Process", "steps", dict(eyebrow="Our process", cols=4)),
        ("What Goes and What Stays", "cards", dict(eyebrow="Materials", cols=2, cards=2)),
        ("Insurance", "prose", dict(eyebrow="Coverage", split=True)),
        ("Stopping the Next One", "checklist", dict(eyebrow="Prevention", cols=2)),
        ("Sewage FAQs", "faq", dict(eyebrow="FAQ")),
        ("Sewage in Your Home? Call Now", "final", dict()),
      ],
      leads=["Signs:", "Removed:", "Cleaned and kept:"],
      anchors=["crawl space water damage", "water damage repair", "mold remediation",
               "flood damage restoration", "water damage restoration in Rocky Mount"]),
 dict(file="06-burst-pipe-water-heater.md", slug="burst-pipe-water-damage-rocky-mount-nc", hero="hero-burst-pipe",
      accent="Rocky Mount, NC", eyebrow="Burst pipe & water heater", badge=("Room and crawl space dried together", "Well systems and city water"),
      trust=True, intro_paras=1,
      sections=[
        ("What do I do the moment a pipe bursts?", "prose", dict(eyebrow="First steps", split=True)),
        ("Where Did It Break?", "cards", dict(eyebrow="Common places", cols=3, cards=6)),
        ("Your Pipes and How They Fail", "checklist", dict(eyebrow="Pipe types", cols=2)),
        ("How We Clean It Up", "steps", dict(eyebrow="Our process", cols=3)),
        ("The Night Before a Hard Freeze", "checklist", dict(eyebrow="Freeze prep", cols=2)),
        ("Burst Pipe FAQs", "faq", dict(eyebrow="FAQ")),
        ("Pipe or Tank Let Go? Call Now", "final", dict()),
      ],
      leads=["Under the house.", "In the water heater closet.", "In the kitchen.", "In the laundry room.",
             "Outside and at the well.", "Under a slab."],
      anchors=["crawl space water damage", "structural drying", "water damage repair",
               "mobile home water damage", "water damage restoration in Rocky Mount"]),
 dict(file="07-ceiling-roof-storm-ac.md", slug="ceiling-roof-leak-water-damage-rocky-mount-nc", hero="hero-ceiling-roof",
      accent="Rocky Mount, NC", eyebrow="Ceiling, roof, storm & AC", badge=("Emergency roof tarping", "Attic dried, not just the room"),
      trust=True, intro_paras=1,
      sections=[
        ("When does the stain show up? That tells you a lot.", "cards", dict(eyebrow="Reading the stain", cols=3, cards=5)),
        ("If the Ceiling Is Sagging", "prose", dict(eyebrow="Safety", dark=True, split=True)),
        ("Storm Season: June 1 to November 30", "checklist", dict(eyebrow="Storm season", cols=2)),
        ("The AC Leak Most People Miss", "checklist", dict(eyebrow="Attic AC", cols=2)),
        ("How We Fix a Water-Damaged Ceiling", "steps", dict(eyebrow="Our process", cols=3)),
        ("Insurance: Wind, Flood and the Hurricane Deductible", "prose", dict(eyebrow="Insurance", split=True)),
        ("Ceiling and Roof FAQs", "faq", dict(eyebrow="FAQ")),
        ("Stain, Drip or Storm Damage? Call Now", "final", dict()),
      ],
      leads=["Right after a storm,", "In July or August,", "Under an upstairs bathroom,",
             "Weeks after a hailstorm:", "After a windy night,", "Storm safety:"],
      anchors=["crawl space water damage", "structural drying", "water damage repair",
               "mold remediation", "flood damage restoration",
               "water damage restoration in Rocky Mount"]),
 dict(file="08-mold-remediation.md", slug="mold-remediation-rocky-mount-nc", hero="hero-mold",
      accent="Rocky Mount, NC", eyebrow="Mold remediation", badge=("Containment with HEPA negative air", "Crawl space and attic specialists"),
      trust=True, intro_paras=1,
      sections=[
        ("Do I need a professional?", "prose", dict(eyebrow="First question", split=True)),
        ("Answer Three Questions First", "cards", dict(eyebrow="Before we start", cols=3, cards=3)),
        ("Crawl Space Mold: The Most Common Call Here", "prose", dict(eyebrow="Under the house", split=True)),
        ("Attic Mold", "prose", dict(eyebrow="In the attic", split=True)),
        ("Inside the House", "checklist", dict(eyebrow="Where it hides", cols=2)),
        ("How We Remediate", "steps", dict(eyebrow="Our process", cols=4)),
        ("Testing: When It Helps", "prose", dict(eyebrow="Testing", split=True)),
        ("Keeping It Gone", "checklist", dict(eyebrow="Prevention", cols=2)),
        ("Mold FAQs", "faq", dict(eyebrow="FAQ")),
        ("See It or Smell It? Call Today", "final", dict()),
      ],
      leads=["Where is the moisture coming from?", "How much is there?", "Who lives in the house?"],
      anchors=["crawl space water damage", "ceiling and roof leak water damage",
               "structural drying", "water damage repair",
               "water damage restoration in Rocky Mount"]),
 dict(file="09-mobile-manufactured-home.md", slug="mobile-home-water-damage-rocky-mount-nc", hero="hero-mobile-home",
      accent="Rocky Mount, NC", eyebrow="Mobile & manufactured homes", badge=("Belly wrap opened, drained and resealed", "Decking tested before tear-out"),
      trust=True, intro_paras=1,
      sections=[
        ("Why is water damage different in a manufactured home?", "prose", dict(eyebrow="The difference", split=True)),
        ("Know the Parts of Your Home", "checklist", dict(eyebrow="Under the floor", cols=2)),
        ("Signs of Hidden Water", "checklist", dict(eyebrow="Warning signs", cols=2)),
        ("Where the Leaks Start", "checklist", dict(eyebrow="Sources", cols=2)),
        ("How We Dry a Manufactured Home", "steps", dict(eyebrow="Our process", cols=4)),
        ("After a Storm or a Hard Freeze", "cards", dict(eyebrow="Seasonal checks", cols=2, cards=2)),
        ("Insurance for Manufactured Homes", "prose", dict(eyebrow="Insurance", split=True)),
        ("Manufactured Home FAQs", "faq", dict(eyebrow="FAQ")),
        ("Water Under Your Manufactured Home? Call Today", "final", dict()),
      ],
      leads=["After a storm:", "Before a freeze:"],
      anchors=["burst pipe water damage", "structural drying", "water damage repair",
               "mold remediation", "water damage restoration in Rocky Mount"]),
 dict(file="10-structural-drying.md", slug="structural-drying-rocky-mount-nc", hero="hero-structural-drying",
      accent="Rocky Mount, NC", eyebrow="Structural drying", badge=("Dry baselines measured first", "Drying log you keep"),
      trust=True, intro_paras=1,
      sections=[
        ('What does "dry" actually mean?', "prose", dict(eyebrow="Measured, not guessed", split=True)),
        ("Why Fans, Open Windows and the AC Are Not Enough", "cards", dict(eyebrow="The humidity fight", cols=3, cards=3)),
        ("Lessons From Floyd and Matthew", "prose", dict(eyebrow="After the floods", dark=True, split=True)),
        ("Hardwood Floors: Dry From Both Sides", "checklist", dict(eyebrow="Hardwood", cols=2)),
        ("What We Dry", "checklist", dict(eyebrow="Materials", cols=2)),
        ("The Equipment You Will See", "prose", dict(eyebrow="Equipment", split=True)),
        ("Living With It", "checklist", dict(eyebrow="While drying runs", cols=2)),
        ("Signs an Earlier Job Was Not Dried Properly", "checklist", dict(eyebrow="Red flags", cols=2)),
        ("Structural Drying FAQs", "faq", dict(eyebrow="FAQ")),
        ("Still Wet Underneath? Call Now", "final", dict()),
      ],
      leads=["Open windows:", "Box fans alone:", "The home AC:"],
      anchors=["flood damage restoration", "crawl space water damage", "mold remediation",
               "water damage repair", "water damage restoration in Rocky Mount"]),
 dict(file="11-water-damage-repair.md", slug="water-damage-repair-rocky-mount-nc", hero="hero-repair",
      accent="Rocky Mount, NC", eyebrow="Repair & rebuild", badge=("Repairs start under the floor", "One crew, one schedule, one scope"),
      trust=True, intro_paras=1,
      sections=[
        ("When can repairs start?", "prose", dict(eyebrow="Timing", split=True)),
        ("Step One: Get the Belongings Out", "checklist", dict(eyebrow="Pack-out", cols=2, image="section-packout")),
        ("Step Two: Build the Claim File", "checklist", dict(eyebrow="Insurance claim", cols=2)),
        ("Step Three: Rebuild From the Bottom Up", "steps", dict(eyebrow="Rebuild", cols=3)),
        ("Rebuild Smarter for the Next One", "checklist", dict(eyebrow="Upgrades", cols=2)),
        ("Permits", "prose", dict(eyebrow="Permits", split=True)),
        ("Final Walk-Through", "prose", dict(eyebrow="Handover", split=True)),
        ("Repair FAQs", "faq", dict(eyebrow="FAQ")),
        ("Ready to Put It Back Together?", "final", dict()),
      ],
      leads=["After a hurricane:", "If you cannot stay home:", "If a claim is denied or underpaid:"],
      anchors=["structural drying", "flood damage restoration", "crawl space water damage",
               "mobile home water damage", "water damage restoration in Rocky Mount"]),
 dict(file="12-commercial-rental.md", slug="commercial-water-damage-rocky-mount-nc", hero="hero-commercial",
      accent="Rocky Mount, NC", eyebrow="Commercial & rental property", badge=("Work scheduled around your hours", "Separate records for each unit"),
      trust=True, intro_paras=1,
      sections=[
        ("What should a business or landlord do first?", "prose", dict(eyebrow="First steps", split=True)),
        ("Businesses", "checklist", dict(eyebrow="Commercial", cols=2)),
        ("Churches", "prose", dict(eyebrow="Churches", split=True)),
        ("Rentals and Landlords", "cards", dict(eyebrow="Rentals", cols=2, cards=6)),
        ("Our Process", "steps", dict(eyebrow="Our process", cols=4)),
        ("FAQs", "faq", dict(eyebrow="FAQ")),
        ("Business, Church or Rental Hit? Call Now", "final", dict()),
      ],
      leads=["For landlords:", "Duplexes and shared buildings:", "Turnover check between tenants:",
             "Vacant units:", "Landlord and tenant basics:", "How we keep you open:"],
      anchors=["structural drying", "sewage and septic backup cleanup", "water damage repair",
               "water damage restoration in Rocky Mount"]),
 dict(file="13-what-to-do.md", slug="what-to-do-after-water-damage-rocky-mount-nc", hero="hero-what-to-do",
      accent="Rocky Mount, NC", eyebrow="First 24 hours", badge=("Call first, read while we drive", "Live person answers, any hour"),
      trust=False, intro_paras=1,
      sections=[
        ("The short version", "prose", dict(eyebrow="In short", split=True)),
        ("The First Hour", "steps", dict(eyebrow="Hour one", cols=4)),
        ("The First Day", "checklist", dict(eyebrow="Day one", cols=2)),
        ("The First Week", "checklist", dict(eyebrow="Week one", cols=2)),
        ("Where Did Your Water Come From?", "checklist", dict(eyebrow="Find your page", cols=2)),
        ("Six Mistakes That Make It Worse Here", "checklist", dict(eyebrow="Avoid these", cols=2)),
        ("Who to Call, in Order", "steps", dict(eyebrow="Call list", cols=3)),
        ("Can I Handle It Myself?", "prose", dict(eyebrow="DIY or crew", split=True)),
        ("Need Help Right Now?", "final", dict()),
      ],
      leads=[],
      anchors=["emergency water removal", "structural drying", "mold remediation",
               "burst pipe water damage", "crawl space water damage",
               "ceiling and roof leak water damage", "flood damage restoration",
               "sewage and septic backup cleanup", "mobile home water damage",
               "water damage restoration in Rocky Mount"]),
 dict(file="14-about.md", slug="about", hero="hero-about",
      accent="Rocky Mount", eyebrow="About our crew", badge=("Local to the Twin Counties", "Live answer, any hour"),
      trust=False, intro_paras=1,
      sections=[
        ("Built Around How Homes Here Are Built", "split-image", dict(eyebrow="Local by design", image="section-inspection")),
        ("What We Do on Every Job", "cards", dict(eyebrow="Every job", cols=3, cards=6)),
        ("What We Hand Off", "checklist", dict(eyebrow="Other trades", cols=2)),
        ("What We Handle", "prose", dict(eyebrow="Services", split=True)),
        ("Where We Work", "prose", dict(eyebrow="Service area", split=True)),
        ("Questions People Ask Before They Call", "faq", dict(eyebrow="FAQ")),
        ("Talk to Us", "final", dict()),
      ],
      leads=["We go under the house.", "We dry with the weather in mind.", "We measure, not guess.",
             "We explain before we remove anything.", "We document for your claim.", "We respect the house."],
      anchors=["water damage restoration in Rocky Mount", "contact page"]),
 dict(file="15-contact.md", slug="contact", hero="hero-contact",
      accent="Rocky Mount", eyebrow="Contact us", badge=("Live person answers", "24 hours a day, 7 days a week"),
      trust=False, intro_paras=2,
      sections=[
        ("Request a Callback", "form-section", dict(eyebrow="Callback form")),
        ("What to Tell Us When You Call", "checklist", dict(eyebrow="On the call", cols=2)),
        ("What Happens Next", "steps", dict(eyebrow="Next steps", cols=4)),
        ("Our Details", "details", dict(eyebrow="Details")),
        ("While You Wait", "final", dict()),
      ],
      leads=[],
      anchors=["what to do after water damage", "water damage restoration in Rocky Mount"]),
]

LINK_RE = re.compile(r"\[https://rockymountwaterdamage\.site(/[^\]]*)?\]")

def words(text):
    text = LINK_RE.sub(" ", text)
    text = text.replace("—", " ").replace("–", " ")
    return Counter(re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text.lower()))

class Linker:
    def __init__(self, anchors):
        self.anchors = list(anchors); self.i = 0
    def segments(self, text):
        """Split text into segments, turning 'anchor [url]' into a link segment."""
        segs = []
        while True:
            m = LINK_RE.search(text)
            if not m:
                if text: segs.append({"t": text})
                break
            assert self.i < len(self.anchors), f"more links than anchors mapped: {text[:80]}"
            anchor = self.anchors[self.i]; self.i += 1
            before = text[:m.start()]  # includes anchor + trailing space
            assert before.rstrip().endswith(anchor), \
                f"anchor mismatch: expected ...{anchor!r} before bracket, got ...{before[-90:]!r}"
            pre = before.rstrip()[: -len(anchor)]
            if pre: segs.append({"t": pre})
            href = m.group(1) or "/"
            segs.append({"a": anchor, "href": href})
            text = text[m.end():]
        return segs
    def done(self):
        assert self.i == len(self.anchors), f"anchors unused: {self.anchors[self.i:]}"

def apply_lead(segs, leads):
    """Bold a lead phrase at the start of the first text segment."""
    if not segs or "t" not in segs[0]:
        return segs
    text = segs[0]["t"]
    for lead in leads:
        if text.startswith(lead):
            rest = text[len(lead):]
            return [{"b": lead}] + ([{"t": rest}] if rest else []) + segs[1:]
    # auto colon lead for list items handled by caller flag
    return segs

def colon_lead(segs):
    if not segs or "t" not in segs[0]:
        return segs
    text = segs[0]["t"]
    m = re.match(r"^([^:]{2,60}:)(\s.*)?$", text, re.S)
    if m and len(m.group(1).split()) <= 8:
        rest = m.group(2) or ""
        return [{"b": m.group(1)}] + ([{"t": rest}] if rest else []) + segs[1:]
    return segs

def parse_page(cfg):
    raw = (PASTES / cfg["file"]).read_text(encoding="utf-8")
    lines = raw.split("\n")
    meta = {}
    body_start = None
    for i, ln in enumerate(lines):
        for key in ("URL:", "Title:", "Meta:", "H1:"):
            if ln.startswith(key):
                meta[key[:-1].lower()] = ln[len(key):].strip()
        if ln.startswith("H1:"):
            body_start = i + 1
    assert body_start is not None and len(meta) == 4, (cfg["file"], meta)
    body = lines[body_start:]
    # homepage footer builder note
    footer_note = None
    body = [ln for ln in body]
    for i, ln in enumerate(body):
        if ln.startswith("Footer:"):
            footer_note = ln; body = body[:i]; break
    # chunks of non-empty lines separated by blank lines
    chunks, cur = [], []
    for ln in body:
        if ln.strip() == "":
            if cur: chunks.append(cur); cur = []
        else:
            cur.append(ln.strip())
    if cur: chunks.append(cur)

    linker = Linker(cfg["anchors"])
    leads = cfg["leads"]

    def para(text):
        return {"type": "p", "segs": apply_lead(linker.segments(text), leads)}
    def listblock(items):
        return {"type": "list", "items": [colon_lead(apply_lead(linker.segments(it), leads)) for it in items]}

    # intro paragraphs
    intro = []
    for _ in range(cfg["intro_paras"]):
        chunk = chunks.pop(0)
        assert len(chunk) == 1, (cfg["file"], "intro chunk", chunk)
        intro.append(para(chunk[0]))
    # trust lines: next chunk should be 4 short lines (may be glued to first heading chunk)
    trust = []
    if cfg["trust"]:
        first_heading = cfg["sections"][0][0]
        # trust lines may share a chunk with the first heading (no blank line in paste)
        chunk = chunks[0]
        if first_heading in chunk:
            idx = chunk.index(first_heading)
            trust = chunk[:idx]
            chunks[0] = chunk[idx:]
        else:
            trust = chunks.pop(0)
        assert len(trust) == 4, (cfg["file"], "trust", trust)
        assert all(len(t) < 70 for t in trust), (cfg["file"], trust)

    sections = []
    for heading, treatment, opts in cfg["sections"]:
        assert chunks, (cfg["file"], "ran out of chunks at", heading)
        chunk = chunks.pop(0)
        # heading may share chunk with following list lines (no blank after heading),
        # and the NEXT heading may be glued to the end of that same chunk
        assert chunk[0] == heading, (cfg["file"], "expected heading", heading, "got", chunk[0])
        rest = chunk[1:]
        all_headings = [s[0] for s in cfg["sections"]]
        for j, ln in enumerate(rest):
            if ln in all_headings:
                chunks.insert(0, rest[j:])
                rest = rest[:j]
                break
        blocks = []
        if rest:
            # lines glued under heading: a list (or form marker)
            if rest == ["[callback form]"]:
                blocks.append({"type": "form"})
            else:
                blocks.append(listblock(rest))
        # consume chunks until next heading (a heading may be glued to the
        # end of a list chunk with no blank line before it in the paste)
        next_headings = [s[0] for s in cfg["sections"]]
        while chunks:
            nxt = chunks[0]
            if nxt[0] in next_headings:
                break
            chunks.pop(0)
            # split chunk at any embedded heading line
            for j, ln in enumerate(nxt):
                if j > 0 and ln in next_headings:
                    chunks.insert(0, nxt[j:])
                    nxt = nxt[:j]
                    break
            if nxt == ["[callback form]"]:
                blocks.append({"type": "form"})
            elif len(nxt) == 1:
                blocks.append(para(nxt[0]))
            else:
                blocks.append(listblock(nxt))
        if treatment == "faq":
            faqs = []
            for b in blocks:
                assert b["type"] == "list" and len(b["items"]) >= 2, (cfg["file"], heading, b)
                # items were segmented line by line; Q = first item text, A = rest joined
                # Rebuild plain Q/A from segments to keep links (FAQ answers contain links)
                q_segs = b["items"][0]
                a_items = b["items"][1:]
                # join answer items with a space segment between
                a_segs = []
                for j, it in enumerate(a_items):
                    if j: a_segs.append({"t": " "})
                    a_segs.extend(it)
                faqs.append({"q": q_segs, "a": a_segs})
            blocks = [{"type": "faq", "items": faqs}]
        sections.append({"heading": heading, "treatment": treatment, "opts": opts, "blocks": blocks})
    assert not chunks, (cfg["file"], "leftover chunks", chunks[:2])
    linker.done()

    page = {
        "file": cfg["file"], "slug": cfg["slug"], "url": meta["url"],
        "title": meta["title"], "meta": meta["meta"], "h1": meta["h1"],
        "accent": cfg["accent"], "eyebrow": cfg["eyebrow"], "badge": cfg["badge"],
        "hero": cfg["hero"], "intro": intro, "trust": trust, "sections": sections,
        "footer_note": footer_note,
    }
    # coverage: paste body words == structured words (intro+trust+headings+blocks)
    paste_body = "\n".join(body).replace("[callback form]", " ")
    struct_text = []
    def seg_text(segs):
        return " ".join(s.get("t") or s.get("a") or s.get("b") or "" for s in segs)
    for b in intro: struct_text.append(seg_text(b["segs"]))
    struct_text.extend(trust)
    for s in sections:
        struct_text.append(s["heading"])
        for b in s["blocks"]:
            if b["type"] == "p": struct_text.append(seg_text(b["segs"]))
            elif b["type"] == "list":
                for it in b["items"]: struct_text.append(seg_text(it))
            elif b["type"] == "faq":
                for f in b["items"]:
                    struct_text.append(seg_text(f["q"])); struct_text.append(seg_text(f["a"]))
    pw, sw = words(paste_body), words(" ".join(struct_text))
    if pw != sw:
        print(f"COVERAGE FAIL {cfg['file']}")
        print(" missing:", dict((pw - sw)))
        print(" extra:  ", dict((sw - pw)))
        sys.exit(1)
    page["word_count"] = sum(pw.values())
    return page

def main():
    pages = [parse_page(c) for c in PAGES]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"pages": pages}, indent=1, ensure_ascii=False), encoding="utf-8")
    for p in pages:
        links = sum(1 for s in p["sections"] for b in s["blocks"]
                    for segs in ([b["segs"]] if b["type"] == "p" else
                                 b["items"] if b["type"] == "list" else
                                 [f["q"] for f in b["items"]] + [f["a"] for f in b["items"]] if b["type"] == "faq" else [])
                    for s in segs if "a" in s)
        faqs = sum(len(b["items"]) for s in p["sections"] for b in s["blocks"] if b["type"] == "faq")
        print(f"{p['file']}: {p['word_count']} words, {len(p['sections'])} sections, {links} links, {faqs} FAQs, trust={len(p['trust'])}")
    print("TOTAL words:", sum(p["word_count"] for p in pages))

if __name__ == "__main__":
    main()
