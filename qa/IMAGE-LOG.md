# IMAGE LOG - Rocky Mount Water Damage (Astro rebuild)

All images are real Pexels photographs (no AI/generated, no watermarks), downloaded from
images.pexels.com, viewed at full size before install, and every final crop viewed again
full-size. Alt text is scene-only; no stock photo is claimed to be a real Rocky Mount job.
Variants re-encoded with PIL (metadata stripped; verified 0 EXIF, 0 XMP on all 63 files).

## Reuse nets (fresh disk reads, 2026-12-12)

- **Pexels-ID net:** single-pass word-boundary ripgrep over ~/workspace text files
  (.md/.txt/.csv/.json/.php/.html/.ts/.tsx/.astro, excluding node_modules and this
  build's qa/imgwork scratch) + filename net over the whole workspace. Every hit was
  context-adjudicated: candidate-pool/corpus-only hits are OK; any installed use on
  another site = reject. Rejected on this net include 3616735, 40440109, 6419128,
  8293746, 15206136 (Plano 3 installed), 29239244, 6474129 (live old Apopka),
  4176298 (Plano pool), 12641333 (Tulsa Sperry hero), 11427444 + 9305070 (old Rocky
  Mount PHP manifest), 17301209 (live Cape Coral), 94927 (Tulsa mold hero).
- **Hash net:** md5 + aHash 8x8/16x16 of each chosen photo vs 13,115 unique image
  files (90,189 paths before basename+size dedupe) from other site dirs including
  export dirs (*/out*/, */export*/, */dist*/, *gh-pages*, public/images, assets/img)
  and the old Rocky Mount PHP images, excluding this build and node_modules.
  Flags = aHash8 <= 8 or aHash16 <= 25; every flag adjudicated by side-by-side
  viewing. Same-photo rejects: 38325 (a8=0/a16=0, Plano 3 + Stockbridge),
  4098322 (a8=1/a16=1, Biohazard Oklahoma), 5493652 (Belleville drywall hero),
  7506161 (Lancaster/Elyria/Midvale mold wall), 9127236 (Plano 3 mold wall).
  All remaining flags are different photos (closest kept flag d16=33).
- **Pixel rejects after full-size viewing:** hero-crawl-space 5484744 (attic roof
  trusses, not a crawl space), hero-structural-drying 416423 (legible German sign)
  and 17875903 (B&W industrial fans, not room drying), section-crawl-house
  18326884 + 12700529 (legible signs / house numbers).

## Installed (25/27 slots, 63 files, 4,418,963 bytes total)

### hero-home - Pexels 4176223
- Files: `hero-home.webp` 1200x900 56,788 B, `hero-home-768.webp` 768x576 31,122 B, `hero-home.jpg` 1200x900 118,345 B
- Source: https://www.pexels.com/photo/4176223/
- Alt: "Worker in white protective coveralls using an extraction wand on a living-room carpet"
- Shows: Restoration extraction in a home interior, no flood water; same PPE shoot family as Elyria installs but this frame itself is not installed anywhere (ID + hash nets clear).
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### hero-emergency - Pexels 4176411
- Files: `hero-emergency.webp` 1200x900 33,276 B, `hero-emergency-768.webp` 768x576 17,830 B, `hero-emergency.jpg` 1200x900 83,906 B
- Source: https://www.pexels.com/photo/4176411/
- Alt: "Worker in protective coveralls holding a steaming extraction wand indoors"
- Shows: Emergency extraction equipment in use indoors; steam fog rather than visible standing water - borderline, flagged.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### hero-flood - Pexels 28447761
- Files: `hero-flood.webp` 1200x900 131,058 B, `hero-flood-768.webp` 768x576 74,798 B, `hero-flood.jpg` 1200x900 218,063 B
- Source: https://www.pexels.com/photo/28447761/
- Alt: "Car standing in brown flood water on a tree-lined street"
- Shows: Flooded residential street; plate illegible, no legible signage or wrong-country architecture.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### hero-sewage - Pexels 4098187
- Files: `hero-sewage.webp` 1200x900 75,096 B, `hero-sewage-768.webp` 768x576 38,722 B, `hero-sewage.jpg` 1200x900 146,598 B
- Source: https://www.pexels.com/photo/4098187/
- Alt: "Worker in white protective coveralls cleaning beside a toilet in a tiled bathroom"
- Shows: Protective-gear bathroom cleanup, exact sewage slot subject.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### hero-burst-pipe - Pexels 8486975
- Files: `hero-burst-pipe.webp` 1200x900 50,274 B, `hero-burst-pipe-768.webp` 768x576 27,456 B, `hero-burst-pipe.jpg` 1200x900 106,684 B
- Source: https://www.pexels.com/photo/8486975/
- Alt: "Worker in a yellow hard hat and hi-vis vest holding a large pipe wrench"
- Shows: Plumbing worker with pipe wrench; not an under-sink repair scene - borderline, flagged. Crop refocused to keep the wrench in frame.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### hero-ceiling-roof - Pexels 33501308
- Files: `hero-ceiling-roof.webp` 1200x900 145,922 B, `hero-ceiling-roof-768.webp` 768x576 73,278 B, `hero-ceiling-roof.jpg` 1200x900 205,158 B
- Source: https://www.pexels.com/photo/33501308/
- Alt: "Roofing crew working on a Southern house with a wraparound porch, ladder to the roof"
- Shows: US roof replacement on a porch house, strong Eastern NC feel. NOTE: repeated roof-underlayment brand printing is legible at full size (product printing, not signage/location).
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### hero-mold - Pexels 4565375
- Files: `hero-mold.webp` 1200x900 148,640 B, `hero-mold-768.webp` 768x576 69,286 B, `hero-mold.jpg` 1200x900 227,578 B
- Source: https://www.pexels.com/photo/4565375/
- Alt: "Heavy black mold growth covering a deteriorating wall surface"
- Shows: Mold close-up, exact subject.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### hero-mobile-home - Pexels 20266634
- Files: `hero-mobile-home.webp` 1200x900 152,088 B, `hero-mobile-home-768.webp` 768x576 71,544 B, `hero-mobile-home.jpg` 1200x900 215,837 B
- Source: https://www.pexels.com/photo/20266634/
- Alt: "Older single-wide mobile home raised on supports with steps to the door"
- Shows: Manufactured/mobile home exterior; open undercarriage (no skirting) and visible wheels - borderline, flagged.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### hero-repair - Pexels 5493663
- Files: `hero-repair.webp` 1200x900 30,674 B, `hero-repair-768.webp` 768x576 13,868 B, `hero-repair.jpg` 1200x900 90,754 B
- Source: https://www.pexels.com/photo/5493663/
- Alt: "Worker in a hard hat measuring a green drywall sheet with a tape measure"
- Shows: Drywall rebuild work, exact repair subject.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### hero-commercial - Pexels 7534210
- Files: `hero-commercial.webp` 1200x900 67,966 B, `hero-commercial-768.webp` 768x576 36,344 B, `hero-commercial.jpg` 1200x900 139,096 B
- Source: https://www.pexels.com/photo/7534210/
- Alt: "Small office interior with desks, blue chairs and exposed ceiling ducts"
- Shows: Small commercial interior, no high-rise, no legible text.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### hero-what-to-do - Pexels 5238130
- Files: `hero-what-to-do.webp` 1200x900 45,874 B, `hero-what-to-do-768.webp` 768x576 27,254 B, `hero-what-to-do.jpg` 1200x900 96,608 B
- Source: https://www.pexels.com/photo/5238130/
- Alt: "Woman at a kitchen table holding a phone to her ear with a hand on her forehead"
- Shows: Stressed homeowner on the phone at home, first-steps feel.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### hero-about - Pexels 7937360
- Files: `hero-about.webp` 1200x900 23,108 B, `hero-about-768.webp` 768x576 13,690 B, `hero-about.jpg` 1200x900 63,842 B
- Source: https://www.pexels.com/photo/7937360/
- Alt: "Inspector in a white hard hat holding a clipboard inside a home"
- Shows: Home inspection scene; crop refocused to include the clipboard.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### hero-contact - Pexels 9052866
- Files: `hero-contact.webp` 1200x900 58,418 B, `hero-contact-768.webp` 768x576 24,298 B, `hero-contact.jpg` 1200x900 129,920 B
- Source: https://www.pexels.com/photo/9052866/
- Alt: "Man sitting on a sofa at home talking on a phone"
- Shows: Person on the phone at home, distinct from hero-what-to-do.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### card-emergency - Pexels 4176303
- Files: `card-emergency.webp` 800x533 25,810 B, `card-emergency-480.webp` 480x320 11,784 B
- Source: https://www.pexels.com/photo/4176303/
- Alt: "Worker in protective coveralls using an extraction wand on a rug in a living room"
- Shows: Extraction wand on carpet, exact card subject; same shoot as hero-home/hero-emergency, different frame.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### card-burst-pipe - Pexels 36787115
- Files: `card-burst-pipe.webp` 800x533 18,932 B, `card-burst-pipe-480.webp` 480x320 9,630 B
- Source: https://www.pexels.com/photo/36787115/
- Alt: "Water dripping from a worn outdoor tap connected to a pipe"
- Shows: Leaking pipe/tap close-up. NOTE: small moulded brand text on the tap is legible at full size.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### card-sewage - Pexels 4098764
- Files: `card-sewage.webp` 800x533 30,156 B, `card-sewage-480.webp` 480x320 15,448 B
- Source: https://www.pexels.com/photo/4098764/
- Alt: "Worker in protective coveralls and respirator disinfecting a bathroom"
- Shows: Bathroom cleanup in protective gear; rejected as a candidate on Lancaster, never installed (verified context).
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### card-ceiling-roof - Pexels 674668
- Files: `card-ceiling-roof.webp` 800x533 50,226 B, `card-ceiling-roof-480.webp` 480x320 29,424 B
- Source: https://www.pexels.com/photo/674668/
- Alt: "Damaged and displaced asphalt roof shingles exposing the roof deck"
- Shows: Roof-leak damage close-up.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### card-mold - Pexels 26811660
- Files: `card-mold.webp` 800x533 50,766 B, `card-mold-480.webp` 480x320 28,324 B
- Source: https://www.pexels.com/photo/26811660/
- Alt: "Dark mold speckling across a peeling painted wall"
- Shows: Mold close-up on a wall surface.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### card-mobile-home - Pexels 13197459
- Files: `card-mobile-home.webp` 800x533 45,514 B, `card-mobile-home-480.webp` 480x320 28,510 B
- Source: https://www.pexels.com/photo/13197459/
- Alt: "Aerial view of manufactured homes and RVs along curved dirt roads"
- Shows: Manufactured-home community from above.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### card-drying-repair - Pexels 18707513
- Files: `card-drying-repair.webp` 800x533 19,386 B, `card-drying-repair-480.webp` 480x320 7,288 B
- Source: https://www.pexels.com/photo/18707513/
- Alt: "Sunlight falling across an empty room with a dark hardwood floor"
- Shows: Hardwood floor after drying/repair.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### card-commercial - Pexels 7534172
- Files: `card-commercial.webp` 800x533 32,446 B, `card-commercial-480.webp` 480x320 15,642 B
- Source: https://www.pexels.com/photo/7534172/
- Alt: "Small office interior with desks, chairs and large windows"
- Shows: Small office interior, differs from hero-commercial.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### section-crawl-house - Pexels 5900824
- Files: `section-crawl-house.webp` 1080x810 129,742 B, `section-crawl-house-640.webp` 640x480 69,818 B
- Source: https://www.pexels.com/photo/5900824/
- Alt: "Two-storey brick Southern house with a raised front porch and brick walkway"
- Shows: Raised-porch brick house of the crawl-space housing stock; no legible number or signage. Two earlier candidates rejected for legible signs/house numbers.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### section-river - Pexels 17262575
- Files: `section-river.webp` 1080x810 126,062 B, `section-river-640.webp` 640x480 70,684 B
- Source: https://www.pexels.com/photo/17262575/
- Alt: "Shallow rocky creek flowing through green summer woods"
- Shows: Eastern US creek scene, scene only.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### section-inspection - Pexels 11917912
- Files: `section-inspection.webp` 1080x810 98,430 B, `section-inspection-640.webp` 640x480 42,988 B
- Source: https://www.pexels.com/photo/11917912/
- Alt: "Round humidity gauge mounted on a wood panel"
- Shows: Moisture/humidity measurement close-up; a wall gauge, not a pin meter pressed to wood - borderline, flagged. Gauge brand text legible.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

### section-packout - Pexels 7203889
- Files: `section-packout.webp` 1080x810 57,688 B, `section-packout-640.webp` 640x480 23,204 B
- Source: https://www.pexels.com/photo/7203889/
- Alt: "Two people packing household belongings into cardboard boxes"
- Shows: Pack-out into cardboard boxes, exact subject.
- Nets: ID CLEAR (no installed use; candidate/corpus hits only where present), hash CLEAR (no same-photo flag).

## Honestly empty (2/27)

- **hero-crawl-space** - no genuinely relevant real Pexels photo found after honest
  searching (worker under a house / joists / piers / vapor barrier). Best candidates
  were a Plano 3-installed basement (40440109, ID reject), an attic-truss photo
  (5484744, pixel reject) and a stone cellar (5369180). Left empty, not faked.
- **hero-structural-drying** - no clear air-mover/dehumidifier room-drying photo that
  passed the nets: 17301209 live on Cape Coral, 6926600 installed on Pleasant Grove,
  416423 legible German signage, 17875903 B&W industrial fans (wrong scene).
  Left empty, not faked. (card-drying-repair hardwood floor is installed.)

## Borderline flags for the parent/owner call

- hero-emergency: steam extraction wand, no visible standing water.
- hero-burst-pipe: worker holding a pipe wrench, not repairing under a sink.
- hero-mobile-home: older trailer, open undercarriage, no skirting.
- section-inspection: humidity wall gauge, not a pin moisture meter.
- hero-ceiling-roof: legible repeated underlayment brand printing.
- card-burst-pipe: small moulded brand text on the tap.
- hero-home / hero-emergency / card-emergency are three different frames from the
  same PPE extraction shoot (4176223 / 4176411 / 4176303); none is installed elsewhere.

## Relevance round 2026-12-12 (user order: "1000001 images relevant" + "water damage home service")

Strict audit of all 25 installed slots at full size against page+section+service.
Only 3 passed untouched. 10 replaced with exact-scene photos, 14 slots left
honestly empty (clean text hero / no card media / plain section) because no
freely-licensed photo passed relevance + both reuse nets + licence. Content
untouched; images + alt text only. Page.astro gained empty-slot guards for
card/section media (no broken img emitted). Installed now: 13 slots, 33 files,
~2.9 MB, all under KB caps, 0 EXIF/XMP verified.

### Kept (3)
- hero-mold: Pexels 4565375, heavy black mold on deteriorating wall.
- card-ceiling-roof: Pexels 674668, damaged/displaced shingles, exposed deck.
- card-mold: Pexels 26811660, mold speckling on peeling painted wall.

### Replaced (10) - source, licence, verdict
- hero-home: Wikimedia Commons FEMACorps Eagle Team gutting a flood-damaged
  home, Baton Rouge (DPLA df252f50...), public domain, 1828x1372. Masked/
  goggled/gloved worker pulling down damaged ceiling inside a gutted home,
  exposed studs. Reads instantly as restoration crew inside a home (gutting,
  not extraction equipment - no true extraction-in-home photo exists in the
  free pools searched). Replaces PPE steam-wand frame that read as steam
  cleaning/disinfection.
- hero-emergency: Commons File:FEMA - 41443 - Americorps assisted Hanover
  residents in cleaning up flood damage, public domain. Masked worker carrying
  flood-damaged wall panel out of a home. Small AmeriCorps chest logo visible.
- hero-flood: Commons File:FEMA - 146 - Photograph by Dave Gatley taken on
  09-16-1999 in North Carolina, public domain, 1650x1238. NC houses standing
  in brown flood water. Replaces European street/car flood scene.
- hero-burst-pipe: Commons File:Rohrbruch 001.jpg, CC0 (Pictureme), 4000x3000.
  Bathroom wall opened beside sink after pipe burst, exposed damaged pipework;
  crop excludes a legible bottle label at left edge.
- hero-mobile-home: Commons File:FEMA - 45595 - T.S. Nicole PDA's continue in
  North Carolina, public domain, 4256x2832. Real NC single-wide manufactured
  home, torn skirting/debris, assessors measuring. Replaces older trailer with
  exposed wheels and no skirting.
- hero-repair: Pexels 5493667, worker in hard hat + respirator finishing a
  repaired interior wall. Replaces generic drywall measuring with legible brand.
- card-burst-pipe: Commons File:Rohrbruch 006.jpg, CC0 (Pictureme), 4000x3000.
  Opened wall corner, corroded pipes, water staining. Replaces outdoor tap
  with moulded brand text.
- section-inspection: Commons File:Holzfeuchtemessung.jpg, CC0 (HansESchmidt),
  2400x1600. Pin moisture meter reading 96.6 in moldy wood; crop excludes the
  legible brand strip. Replaces humidity wall gauge with legible brand.
- section-river: Commons File:Tar River next to East Carolina University in
  Greenville, North Carolina, public domain (USDA), 8054x5369. The actual Tar
  River, Eastern NC. Replaces unidentifiable rocky forest creek.
- section-packout: Pexels 7218597, couple wrapping a living-room sofa in
  plastic sheeting. Replaces cardboard-box packing that read as house moving.

### Honestly empty (14) - no passing photo found
- hero-crawl-space: DOE weatherization (677) worker in real crawl space was
  the exact photo but hash net proved it installed on the state site + Tulsa
  (a16=16, side-by-side identical). Crawlspace under house / Crawlspace.jpg
  (CC BY-SA) likewise installed state site + Tulsa. Stays empty.
- hero-structural-drying: XPOWER air-mover tile photo installed state site +
  Tulsa (a16=0); XPOWER corner photo source/licence unrecoverable; green drum
  fan 160701-A-XX000-023 is CC BY 2.0 (attribution cannot go in visible
  content). Stays empty.
- hero-sewage + card-sewage: no toilet/septic backup + PPE + extraction photo
  under licence; PPE stock is pandemic disinfection of dry pristine floors.
- hero-ceiling-roof: peeling-ceiling CC0 installed Fort Myers + Texas;
  ceiling stain/mold Commons photos installed Texas/Tulsa/Plano.
- hero-commercial + card-commercial: flooded-office photo installed state
  site/Fort Myers (same shoot); no clean commercial drying/cleanup photo.
- hero-what-to-do, hero-contact, hero-about: no shutoff/bucket/phone-call/
  crew photo that reads as water-damage home service; FEMA 41266 kitchen
  tear-out installed Tulsa + Texas (a16=0).
- card-emergency, card-mobile-home, card-drying-repair: no exact-scene photo
  passing nets/licence (manufactured-home Commons options are CC BY/BY-SA
  construction or Oregon-plate scenes).
- section-crawl-house: exact crawl-space photos installed elsewhere (above).

### Reuse nets this round (fresh disk reads)
- ID net: word-boundary ripgrep over ~/workspace text files (excl.
  node_modules, agents, backups, call-recordings, this build's scratch).
  Zero hits: DOE_weatherization_services, Rohrbruch, Holzfeuchtemessung,
  7218597, df252f50, Tar_River_next_to_East_Carolina, Ceiling_sheetrock,
  Rohrbruch_006, FEMA_-_146, 7415106. Candidate/corpus-only hits adjudicated
  OK: 45061, 41266, 45595, 41443, 5493667. Installed-use rejects: 34475,
  34658, 35886, 41326 (state-site hero assignments), 18644891 + 13865772
  (Lancaster).
- Hash net: md5 + aHash8/16 vs 19,459 unique image files from other site
  dirs including export dirs (images/heroes/assets/dist/out/gh-pages/public/
  static/media/uploads segments; excl. this build, your_files, goals,
  screenshots, candidate dirs). Flags a8<=8 or a16<=25 adjudicated
  side-by-side. Same-photo rejects caught by this net: FEMA 45061 (Tulsa),
  FEMA 41266 (Tulsa + Texas), DOE crawl 677 (state + Tulsa), ceiling
  sheetrock (Fort Myers + Texas), Pexels 6474308 (Plano + Texas), XPOWER
  tile air mover (state + Tulsa), crawl-under-house + crawl-crawlspace
  (state + Tulsa), Refuge Office (state + Fort Myers), FEMA 39029 (Texas),
  ceiling stain/mold Commons set (Texas/Tulsa/Plano), wood moisture meter
  (High Desert + Tulsa), Pexels 4981812 (Plano). All 10 installs clear:
  closest flags are different photos (a16>=36).
- Licence rule applied: public domain / CC0 / Pexels only. CC BY/BY-SA
  exact-subject photos were NOT installed because attribution cannot be
  placed in visible content (content untouched) and a log-only credit is
  not compliance. Filling sewage/drying/commercial/contact to this standard
  needs an attribution decision, paid stock, or the user's own job photos.

### Late addition from child B report (same round)
- card-drying-repair FILLED: Commons File:XPower air mover sits in the
  corner.jpg, CC0, 2448x3264. Teal air mover on wood floor in a home corner,
  US outlet; small XPOWER text on control panel, unit unplugged. Hash net
  0 flags. Installed slots now 14, honestly empty 13.
- Child B flagged Pexels 5493667 as Midvale-installed; verified by viewed
  pixels: Midvale heroes/cards water-damage-repair.webp are different photos
  (empty room / baseboard). 5493667 stays. Child B also confirmed XPOWER
  tile photo is CC BY-SA 4.0 (in addition to state/Tulsa reuse) - reject stands.
