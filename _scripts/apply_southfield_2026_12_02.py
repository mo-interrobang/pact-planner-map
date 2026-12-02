"""Southfield (City) update, 2026-12-02.
Run from anywhere:  python apply_southfield_2026_12_02.py <path-to-pact-planner-map>
Backs up every file it touches, asserts each find string matches exactly once,
keeps old notes (relabeled SUPERSEDED), and bumps the page date stamps.
"""
import sys, os, re, shutil, time, json

REPO = sys.argv[1] if len(sys.argv) > 1 else "."
TS = time.strftime("%Y%m%d_%H%M%S")
TODAY = "2026-12-02"

SRC_DN = "https://wrif.com/2026/12/02/southfield-data-center-approved-in-2025-lacks-financing-and-customer-mayor-says/"
SRC_JULY = "https://www.cityofsouthfield.com/sites/default/files/inline-files/pc-min-07202026.pdf"
SRC_STMT = "https://www.cityofsouthfield.com/news/city-southfield-statement-regarding-proposed-data-center"
SRC_PD = "https://planetdetroit.org/2025/12/southfield-data-center-approval/"
SRC_CG = "https://www.candgnews.com/news/southfield-city-council-approves-data-center-site-plan-9861"

OLD_NOTE = ("NEW (2026-08-19, cross-referenced from MLive's statewide data center tracking map): developer Metrobloks "
            "proposed a 100-megawatt data center on a vacant parcel near I-696. Status: Pending")

NEW_NOTE = (
    "UPDATED 2026-12-02: STALLED. Metrobloks LLC's 100 MW data center (two stories, ~109,700 sq ft, ~12.2 ac, "
    "east side of Inkster Rd between 11 Mile and I-696, on the Farmington Hills line) has no financing and no customer, "
    "per Mayor Ken Siver in the Detroit News (Nov 30, 2026). He called it 'in limbo' and 'somewhat in doubt.' "
    "The company says it is close to a deal; the mayor says nothing has materialized. Metrobloks has 18 months from the "
    "Dec 15, 2025 council vote to submit full building plans (about mid-June 2027, computed, not a published date). "
    "History: Planning Commission favorable recommendation Nov 19, 2025; City Council approved the site plan 5-2 on "
    "Dec 15, 2025 after ~6 hours of comment. Data centers are a by-right use in the Regional Center (RC) district, so no "
    "formal public hearing was required; the plan went to Council only because it triggered a community impact statement. "
    "July 20, 2026 joint Council/Planning Commission meeting: Councilwoman Houge asked for a moratorium, Councilman "
    "Mandelbaum opposed one, the city administrator compared public concern to 1990s cell-tower fears; no motion, staff "
    "told to prepare a data center fact sheet. No moratorium or data center ordinance adopted as of Dec 2, 2026. "
    "A resident-run opposition group (~644 members as of Nov 25) wants the site rezoned as a nature preserve. "
    "Sources: " + SRC_DN + " ; " + SRC_JULY + " ; " + SRC_STMT + " ; " + SRC_PD +
    " | EARLIER NOTE, SUPERSEDED by the 2026-12-02 update: "
)

def load(p):
    return open(os.path.join(REPO, p), encoding="utf-8").read()

def save(p, s):
    full = os.path.join(REPO, p)
    shutil.copy(full, full + f".bak_southfield_{TS}")
    open(full, "w", encoding="utf-8", newline="").write(s)
    print("wrote", p)

def rep(s, old, new, n=1, label=""):
    c = s.count(old)
    assert c == n, f"{label}: expected {n} match(es), found {c}"
    return s.replace(old, new)

def bump(s, pattern, label):
    s2, c = re.subn(pattern, lambda m: m.group(1) + TODAY + m.group(2), s)
    assert c == 1, f"{label}: date stamp matched {c} times"
    return s2

# ---------- oakland.html ----------
p = "oakland.html"; s = load(p)
s = rep(s, 'data_center_notes: "' + OLD_NOTE, 'data_center_notes: "' + NEW_NOTE + OLD_NOTE, 1, "oakland map note")

sept13 = ('      {\n        date: "2026-09-13", type: "community",\n'
          '        label: "Logged in the Sept 13, 2026 completeness sweep",\n'
          '        detail: "' + OLD_NOTE)
approval = '''      {
        date: "2025-12-15", type: "meeting",
        label: "City Council approves Metrobloks site plan 5-2",
        detail: "After roughly six hours of public comment, Council approved Metrobloks LLC's site plan for a 100 MW, ~109,700 sq ft, two-story data center on ~12.2 vacant acres on Inkster Rd between 11 Mile and I-696. The Planning Commission had recommended it Nov 19, 2025. The city says data centers are permitted by right in the Regional Center (RC) district, so no formal public hearing was required.",
        source: "''' + SRC_PD + '''", sourceLabel: "Planet Detroit, Dec 2025",
        packet: "''' + SRC_STMT + '''"
      },
'''
july = '''      {
        date: "2026-07-20", type: "meeting",
        label: "Joint Council/Planning Commission: moratorium raised, no action",
        detail: "Councilwoman Houge asked for a moratorium so officials could educate themselves. Councilman Mandelbaum said one was not necessary and floated a compromise. Councilwoman Haynes backed data centers but asked for a city-wide review of possible locations and incentives. The city administrator said smaller 100,000-200,000 sq ft facilities were more likely than Saline-scale ones and compared public concern to 1990s cell-tower fears. Planner Croad said the Metrobloks plan went to Council only because it triggered a community impact statement. No motion or vote; Economic Development to prepare a data center fact sheet for officials (minutes pp. 2-3).",
        source: "''' + SRC_JULY + '''", sourceLabel: "City of Southfield, July 20, 2026 joint meeting minutes"
      },
'''
stall = '''      {
        date: "2026-11-30", type: "developer", isNew: true,
        label: "Mayor: Metrobloks project 'in limbo,' no financing or customer",
        detail: "Mayor Ken Siver told the Detroit News the approved 100 MW Metrobloks project has no financing and no customer and is 'somewhat in doubt.' The company says it is close to a deal; the mayor says nothing has materialized. Metrobloks has 18 months from the Dec 15, 2025 vote to submit full building plans (about mid-June 2027, computed). A resident-run opposition group (~644 members as of Nov 25) has been leafleting the adjoining Farmington Hills neighborhood and wants the site rezoned as a nature preserve. No moratorium or data center ordinance has been adopted.",
        alertNote: "Approved Southfield data center stalled: no financing or customer per the mayor (Nov 30). Building-plan deadline about mid-June 2027.",
        source: "''' + SRC_DN + '''", sourceLabel: "Detroit News via DetroitNewsroom, Dec 2, 2026"
      },
'''
s = rep(s, sept13, approval + july + sept13.replace('detail: "', 'detail: "SUPERSEDED by the 2026-11-30 entry below: '), 1, "oakland sept13 + inserts")
flock_tail = '''        source: "https://www.fox2detroit.com/news/metro-detroit-police-accused-using-flock-cameras-help-ice-make-arrests",
        sourceLabel: "FOX 2, Oct 7, 2026"
      }
    ]
  },
  {
    name: "Troy",'''
s = rep(s, flock_tail, flock_tail.replace("      }\n    ]\n", "      },\n" + stall.rstrip(",\n") + "\n    ]\n", 1), 1, "oakland stall insert")
s = bump(s, r"(Compiled 2026-08-24, updated )\d{4}-\d{2}-\d{2}( from official minutes)", "oakland footer")
save(p, s)

# ---------- index.html ----------
p = "index.html"; s = load(p)
s = rep(s, 'data_center_notes: "' + OLD_NOTE, 'data_center_notes: "' + NEW_NOTE + OLD_NOTE, 1, "index map note")
old_src = '''        notes: "Terry Croad has served as Southfield's Director of Planning since 2010. AICP and ASLA credentials. In-house position.",
        work_history: null,
        sources: ["City of Southfield"]'''
new_src = old_src.replace('sources: ["City of Southfield"]',
    'sources: ["City of Southfield", "' + SRC_DN + '", "' + SRC_JULY + '", "' + SRC_STMT + '", "' + SRC_PD + '"]')
s = rep(s, old_src, new_src, 1, "index sources")
c06_old = '"status": "Site plan approved by city council", "lat": 42.481, "lng": -83.3189'
c06_new = ('"status": "Site plan approved 5-2 (Dec 15, 2025); stalled as of Nov 30, 2026, no financing or customer per the mayor", '
           '"lat": 42.481, "lng": -83.3189')
s = rep(s, c06_old, c06_new, 1, "index C06 status")
s = rep(s, '"links": ["https://gandernewsroom.com/2026/03/02/how-many-ai-data-centers-are-planned-in-michigan-we-counted"], "notes": "", "seen": "Oct 8, 2026"',
        '"links": ["https://gandernewsroom.com/2026/03/02/how-many-ai-data-centers-are-planned-in-michigan-we-counted", "' + SRC_DN + '", "' + SRC_CG + '"], '
        '"notes": "Building plans due about mid-June 2027 (18 months from approval). Updated Dec 2, 2026.", "seen": "Oct 8, 2026"',
        1, "index C06 links")
s = bump(s, r'(const LAST_UPDATED = ")\d{4}-\d{2}-\d{2}(")', "index LAST_UPDATED")
save(p, s)

# ---------- developers.html ----------
p = "developers.html"; s = load(p)
s = rep(s, '"id": 59, "muni": "Southfield", "county": "Oakland", "region": "Metro Detroit", "project": "", "dev": "", "parent": ""',
        '"id": 59, "muni": "Southfield", "county": "Oakland", "region": "Metro Detroit", "project": "Metrobloks Southfield (Inkster Rd & I-696), 100 MW", "dev": "Metrobloks LLC", "parent": ""',
        1, "developers row 59 project/dev")
dev_old = '"status": "NEW (2026-08-19, cross-referenced from MLive\'s statewide data center tracking map): developer Metrobloks'
dev_new = ('"status": "UPDATED 2026-12-02: site plan approved 5-2 Dec 15, 2025; stalled, no financing or customer per Mayor Siver '
           '(Detroit News, Nov 30, 2026). Building plans due about mid-June 2027. No moratorium or ordinance. ' + SRC_DN +
           ' | EARLIER: NEW (2026-08-19, cross-referenced from MLive\'s statewide data center tracking map): developer Metrobloks')
s = rep(s, dev_old, dev_new, 1, "developers row 59 status")
save(p, s)

# ---------- cross-municipality-patterns.html ----------
p = "cross-municipality-patterns.html"; s = load(p)
cm_old = ('<td class="st">NEW (2026-08-19, cross-referenced from MLive&#x27;s statewide data center tracking map): developer Metrobloks '
          'proposed a 100-megawatt data center on a vacant parcel near I-696. Status: Pending, Southfield...</td>')
cm_new = ('<td class="st">Metrobloks 100 MW approved 5-2 (Dec 15, 2025, by-right RC use); stalled as of Nov 30, 2026, no financing or customer per the mayor. '
          'Building plans due about mid-June 2027. <a href="' + SRC_DN + '" target="_blank" rel="noopener">source</a></td>')
s = rep(s, cm_old, cm_new, 1, "cross-muni Southfield row")
s = rep(s, '<td><span class=muted>Not named</span></td><td></td><td></td>' + cm_new,
        '<td>Metrobloks LLC (Los Angeles)</td><td></td><td></td>' + cm_new, 1, "cross-muni developer cell")
s = bump(s, r"(Updated )\d{4}-\d{2}-\d{2}(\. Items marked)", "cross-muni footer")
save(p, s)

print("Done. Southfield update applied.")
