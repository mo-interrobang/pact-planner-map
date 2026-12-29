# Dec 1-29, 2026 catch-up sweep. Run from anywhere: edits the pages in the parent folder of _scripts.
import re, json, shutil, sys, os
R = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D = '2026-12-29'; TAG = 'UPDATE 2026-12-29: '
def rd(f): return open(os.path.join(R, f), encoding='utf-8', newline='').read()
OUT = {}
def wr(f, s): OUT[f] = s
def flush(f, s):
    p = os.path.join(R, f); shutil.copyfile(p, p + '.bak_sweep1229'); open(p, 'w', encoding='utf-8', newline='').write(s)
def esc(x): return json.dumps(x, ensure_ascii=False)[1:-1]
def one(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
DDC = 'https://dataondatacenters.com/resource/'
LP = 'https://www.citylp.com/AgendaCenter/ViewFile/Agenda/_12282026-345'
GAN = 'https://gandernewsroom.com/news/politics/how-many-ai-data-centers-are-planned-in-michigan-we-counted/'
SR = 'https://sitingradar.com/data-center-moratoria'
N = [  # municipality, county, note, sources
('Lincoln Park','Wayne',"MORATORIUM ON THE DEC 28 COUNCIL AGENDA, RESULT NOT YET CONFIRMED. Item VII.c of the Dec 28, 2026 regular meeting put a data center zoning moratorium up for first and second reading the same night. The text amends Sec. 1286.02 (General Industrial District): the city's ability to approve a data center as a 'similar use' is suspended until Nov 23, 2027, or until amended or repealed. Planning Commission recommended a one-year moratorium 7-0 on Nov 18 after a public hearing (six residents spoke in support). No minutes, video or news report of the council vote found as of Dec 29. No data center proposal is known. Planning consultant is Giffels Webster (Andy Aamodt, Eric Kudla), which advises finishing the city's zoning rewrite first and making data center rules its first amendment.",[LP,'https://www.citylp.com/AgendaCenter/ViewFile/Agenda/_12092026-336']),
('Allen Park','Wayne',"At the Dec 22, 2026 council meeting, State Rep.-elect Joanna Whaley said she is working with other representatives and the governor-elect's office to write a statewide data center moratorium (meeting recording, public comment). Next regular Planning Commission meeting is Jan 7, 2027, 7 PM. The city moratorium runs through June 9, 2027.",[]),
('Saline Township','Washtenaw',"STATE TAX BREAK APPROVED. The State Tax Commission voted unanimously on Dec 15, 2026 to approve a 50% property tax abatement for the $43.1B Oracle/OpenAI data center, plus a $188.7M state education tax break (WXYZ). Reports differ on the length: 14 years (WXYZ) or 12 years (Michigan Gander). Separately, EGLE approved the wastewater discharge permit to the Saline River (WEMU, Dec 3); opponents had 60 days to contest it.",['https://www.wxyz.com/news/saline-township-residents-frustrated-after-state-approves-major-tax-break-for-43-billion-data-center','https://www.wemu.org/wemu-news/2026-12-03/egle-approves-wastewater-treatment-permit-for-saline-data-center']),
('Ypsilanti Township','Washtenaw',"Board approved $600,000 on Dec 15, 2026, within its 2027 budget, for a legal challenge to the U-M/Los Alamos computing center, plus a letter of intent to retain Carson Fischer alongside township attorney Doug Winters (MLive via Yahoo, Dec 28). A resident donation fund for the case was also approved. No suit filed yet. U-M construction expected to start in late 2027.",['https://www.yahoo.com/news/us/articles/michigan-township-vows-everything-legally-183149939.html']),
('Augusta Township','Washtenaw',"PROJECT NAMOR. Panattoni confirmed a second Michigan data center proposal here: four buildings, about 1M sq ft on roughly 290 acres northwest of Gooding and Milan-Oakville Rds, next to the former Arkona Road Landfill; no end user named (Michigan Advance, Dec 19). Planning Commission voted Dec 16 to recommend a 6-month moratorium (4 yes, 2 abstained, 1 absent). The Board has not acted; its next scheduled meeting is Jan 26, 2027.",['https://michiganadvance.com/2026/12/19/project-namor-data-center-proposed-in-augusta-township-covers-1-million-square-feet/']),
('Lenox Township','Macomb',"REZONING HEARING MOVED TO FEBRUARY 2027. A second restraining order stopped the Dec 4 hearing over improper notice. At the Dec 21 Planning Commission meeting, members deadlocked 3-3 three times, then voted unanimously to postpone the 1,402-acre hearing to February; the application is to be formally accepted in January (MLive). A motion to set a hearing on the township's own data center ordinance (Sec. 719.744) reportedly failed 3-3 (AI-generated meeting summary; check against minutes).",['https://www.mlive.com/business/2026/12/1400-acre-rezoning-in-michigan-township-delayed-as-data-center-concern-persists.html','https://www.mlive.com/news/2026/12/judge-again-delays-rezoning-meeting-in-michigan-township-beset-by-data-center-worries.html']),
('Van Buren Township','Wayne',"Wayne County's November stop-work order was still in place in the latest report found (Michigan Gander, late Dec 2026); work resumes once permits are issued. No MPSC ruling found on the Attorney General's Oct 30 rehearing petition.",[GAN]),
('Southfield','Oakland',"EGLE is preparing a modified draft wetland permit for the Metrobloks site next to Pebble Creek, a Rouge River tributary: 0.45 acre of regulated wetland, 0.68 acre of mitigation credits (Planet Detroit, Dec 16, 2026). No final permit issued. The mayor says Metrobloks has not contacted the city since the Dec 2025 approval. This report gives the building as 217,030 sq ft; the earlier figure here was about 109,700.",['https://planetdetroit.org/2026/12/southfield-data-center-wetland-rouge-watershed/']),
('Springfield Township','Oakland',"The first public hearing on the CWA-drafted data center and High Resource Demand Facility amendments was on the Planning Commission's Dec 15, 2026 agenda; outcome not posted. Resolution 2026-19, extending the moratorium through Mar 11, 2027, was on the Dec 10 Board consent agenda; adoption not yet confirmed by minutes.",['https://okoenv.com/documents/2026/12/springfield-township-planning-commission-meeting-agenda-with-data-center-ordinance-amendments-december-15-2026.pdf/']),
('Groveland Township','Oakland',"Board voted 5-0 on Dec 14, 2026 to extend the data center moratorium from Feb 2027 to June 14, 2027, and will rewrite the Planning Commission's draft ordinance itself. State Sen. Ruth Johnson said the draft used only two of the resident committee's 41 recommendations (The Citizen, Dec 19). Vote date inferred from the article's 'Monday'.",['https://thecitizenonline.com/articles/news/groveland-extends-moratorium-pc-ordinance-reworked/']),
('Orion Township','Oakland',"Board extended the moratorium, due to end Dec 17, 2026, to at least June 15, 2027 while staff write an ordinance (Lake Orion Review, Dec 9).",['https://lakeorionreview.com/articles/news/orion-twp-board-extends-moratorium-on-data-centers/']),
('White Lake Township','Oakland',"Planning Commission had a public hearing on its Dec 3, 2026 agenda for Zoning Amendment 26-003: a Data Center Overlay District of about 230 acres in the northeast corner near the Mack Industries site, with separation from homes raised from 300 to 500 ft. Outcome not found. Moratorium ends Feb 12, 2027.",[DDC+'white-lake-township-planning-commission-packet-december-3-2026-public-hearing-on-zoning-ordinance-amendment-26-003-data-centers-data-center-overlay-district']),
('Lyon Township','Oakland',"Residents protested Project Flex at a December Planning Commission meeting though it was not on the agenda, and an effort to recall board members was reported as failed on Dec 17, 2026 (Michigan Gander). The sixth site plan is dated Oct 13, 2026; no vote on it has been found.",[GAN]),
('Howell Township','Livingston',"New overlay proposal would make 124 parcels around I-96 and M-59, including the outlet mall, the township's only zone for stand-alone data centers. Planning Commission public hearing Jan 26, 2027; written comments due Jan 20 (Livingston Post, Dec 23).",['https://thelivingstonpost.com/howell-township-proposes-data-center-district-that-includes-outlet-mall/']),
('Howell','Livingston',"City Council was scheduled to consider adopting Ordinance 975 on Dec 14, 2026: closed-loop cooling, a 400 ft buffer from homes, and annual power and water reports for large data centers (Livingston Post, Dec 11). Outcome not confirmed.",['https://thelivingstonpost.com/howell-could-adopt-data-center-rules-on-monday/']),
('Brighton Township','Livingston',"Draft rules on noise, water and power under review; no vote was scheduled for the Dec 14, 2026 meeting.",[DDC+'brighton-township-weighs-data-center-rules-on-noise-water-and-power-2']),
('Lyndon Township','Washtenaw',"ORDINANCE ADOPTED Dec 8, 2026 covering high resource demand facilities, data centers and power generation. Data centers allowed only in the LI district; setbacks 200 to 1,500 ft by property size (Sun Times News).",['https://thesuntimesnews.com/lyndon-township-adopts-ordinance-to-address-high-resource-demand-facilities-data-centers-and-power-generation-facilities/']),
('Dexter Township','Washtenaw',"Moratorium still in effect; hearing on a High Resource Demand Facility ordinance planned for January 2027.",[DDC+'in-the-loop-in-dexter-township-from-data-centers-to-local-roads-2']),
('Saline','Washtenaw',"City Council is to vote Jan 11, 2027 on a 90-day extension of its data center moratorium, which expires Jan 12.",[DDC+'saline-discusses-data-center-moratorium-extension-2']),
('Windsor Township','Eaton',"Related Digital's open house drew more than 300 people (Lansing State Journal, Dec). The landowners said they will submit an alternate industrial park plan alongside the data center proposal. No vote yet.",['https://yahoo.com/news/articles/related-digital-officials-pitch-proposed-020445059.html',DDC+'landowners-to-submit-industrial-park-plan-alongside-data-center-proposal-in-windsor-township-2']),
('Sunfield Township','Eaton',"Board adopted a data center moratorium Dec 7, 2026 (Siting Radar; single tracker, unverified).",[SR]),
('Lansing','Ingham',"Council plans to take up data center zoning in January 2027, before the moratorium expires late that month. The draft would make every data center a conditional use decided case by case (WKAR, Dec 22, 2026).",['https://www.wkar.org/politics/2026-12-22/lansing-to-consider-data-center-zoning-in-january-as-moratorium-nears-expiration']),
('Delhi Township','Ingham',"LEAP said it has no plans to pursue hyperscale projects in mid-Michigan after the backlash here (WKAR, Dec 9, 2026). Township moratorium runs through April 2027.",['https://www.wkar.org/wkar-news/2026-12-09/listen-leap-backs-away-from-hyperscale-data-center-projects-in-mid-michigan']),
('Mason','Ingham',"Annexation hearings on the Vevay Township data center site are set for Jan 4, Feb 2 and Feb 11, 2027 (Michigan Gander).",[GAN]),
('City of Dowagiac','Cass',"City approved Alliance Cloud Services' site plan and permit on Dec 18, 2026, with noise limits, independent sound testing and closed-loop cooling that uses no city water (WNDU). Parent company Hyperscale Data says it needs $74.8M by March 2027 and has warned of substantial doubt about staying in business (Michigan Gander).",['https://www.wndu.com/2026/12/18/dowagiac-approves-data-center-site-permit-application/',GAN]),
('Solon Township','Kent',"Dec 16, 2026 hearing on ordinance Draft 7 was called off when the crowd exceeded the building's limit, then held Dec 18. No vote; residents asked for 1,000 ft setbacks and fewer acres. Moratorium runs to Feb 10, 2027.",[DDC+'solon-township-residents-demand-fewer-acres-wider-setbacks-for-data-centers-2']),
('Lowell Township','Kent',"Planning Commission reviewed its first draft ordinance in December 2026, no action. The attorney warned that restricting 'hyperscale' without findings could invite an exclusionary zoning suit (MLive). Recall elections are set for May 2027 (Michigan Gander).",['https://www.mlive.com/news/grand-rapids/2026/12/lowell-townships-draft-data-center-ordinance-raises-legal-questions.html',GAN]),
('Alpine Township','Kent',"Planning Commission hearing on a 10-month moratorium was noticed for Dec 17, 2026. Outcome not found.",[DDC+'alpine-township-notice-of-public-hearing-on-a-10-month-moratorium-on-electronic-data-processing-centers-new-zoning-ordinance-section-2-12']),
('Algoma Township','Kent',"Planning Commission discussed a draft use table with data center uses on Dec 15, 2026. No ordinance or moratorium vote found.",[DDC+'algoma-township-planning-commission-agenda-packet-tuesday-december-15-2026-7-00-pm-169-pages-includes-approved-nov-17-pc-minutes-and-draft-chapter-5-use-table-with-data-center-uses']),
('Dorr Township','Allegan',"Planning Commission had a data center moratorium draft on its Dec 15, 2026 agenda (Siting Radar). Michigan Gander lists a temporary moratorium as already enacted; not confirmed against township records.",[SR,GAN]),
('Oshtemo Township','Kalamazoo',"Board adopted second readings on Dec 8, 2026 of Ordinance 699 (data centers) and Ordinance 700 (commercial energy facilities). Both moratoriums run to Dec 31, 2027.",['https://publicmedianet.org/news/neighborhoods/oshtemo-township-extends-moratoriums-on-data-centers-and-commercial-energy-facilities-through-2027/']),
('Green Township','Mecosta',"Green Charter Township extended its moratorium six months by resolution on Dec 8, 2026, and passed a separate resolution opposing proposed transmission routes through the township.",['https://www.yahoo.com/news/us/articles/michigan-township-extends-data-center-190000455.html']),
('Hamilton Township','Clare',"Board adopted a data center moratorium Dec 3, 2026 (Siting Radar; single tracker, unverified).",[SR]),
('Evergreen Township','Sanilac',"Board adopted a data center moratorium Dec 2, 2026 (Siting Radar; single tracker, unverified).",[SR]),
('Owosso Township','Shiawassee',"Planning Commission is drafting data center rules that would keep them in the M1 and M2 districts, with a 40 dB noise cap discussed. A six-month moratorium renewal was expected Dec 14, 2026; outcome not confirmed.",[DDC+'owosso-twp-planning-commission-drafting-ordinance-to-regulate-and-restrict-data-centers-2']),
('Grand Blanc Township','Genesee',"Town hall on proposed data center regulations Jan 5, 2027. Moratorium ends Jan 20, 2027.",[DDC+'town-hall-planned-to-discuss-proposed-data-centers-regulations-in-grand-blanc-township-2']),
('Alpena Township','Alpena',"Board approved a one-year moratorium on new data center applications Nov 23, 2026 while it updates zoning (Alpena News). The township already has one small data center, 23 North, in a former bank building.",['https://www.thealpenanews.com/news/local-news/2026/11/alpena-township-approves-one-year-data-center-moratorium/']),
('Alpena','Alpena',"Alpena Intergovernmental Council hosts a public data center learning and Q&A session Thu Jan 21, 2027, 6 PM, Granum Theatre, Alpena Community College.",['https://michiganadvance.com/2026/12/14/michigan-data-centers-the-weekly-download-12-7/']),
('Forsyth Township','Marquette',"Planning Commission voted unanimously for a data center zoning ordinance (WZMQ, Dec 15, 2026). It would likely steer any project toward K.I. Sawyer. County planners review it in January.",['https://wzmq19.com/news/372307/forsyth-township-unanimously-passes-data-center-zoning-ordinance/']),
]
def upd(s, need):
    done = 0
    for m, c, note, src in N:
        ms = list(re.finditer(r'municipality:\s*"' + re.escape(m) + r'",\s*county:\s*"' + re.escape(c) + '"', s))
        if not ms and not need: continue
        assert len(ms) == 1, (m, c, len(ms))
        a = ms[0].start(); z = s.find('municipality:', a + 20); z = len(s) if z < 0 else z
        e = s[a:z]; assert TAG not in e, m
        e = re.sub(r'data_center_notes: null', 'data_center_notes: ""', e)
        if 'data_center_notes:' not in e: e = re.sub(r'(data_center_case:\s*\w+,)', r'\1\n        data_center_notes: "",', e, count=1)
        assert e.count('data_center_notes: "') == 1, m
        old = 'data_center_notes: "'; tail = e.split(old)[1]
        e = e.replace(old, old + esc(TAG + note) + ('' if tail.startswith('"') else ' | '))
        e, k = re.subn(r'data_center_case:\s*(true|false)', 'data_center_case: true', e); assert k == 1, m
        if src:
            q = re.search(r'sources:\s*\[', e); assert q, m
            new = [u for u in src if u not in e[q.end():]]
            rest = e[q.end():].lstrip()
            e = e[:q.end()] + ', '.join(json.dumps(u) for u in new) + ('' if rest.startswith(']') or not new else ', ') + e[q.end():]
        s = s[:a] + e + s[z:]; done += 1
    return s, done
# index
s = rd('index.html'); s, n = upd(s, True)
s, k = re.subn(r'const LAST_UPDATED = "[\d-]+"', 'const LAST_UPDATED = "%s"' % D, s); assert k == 1
wr('index.html', s); print('index', n)
# oakland
s = rd('oakland.html'); s, n = upd(s, False)
note = {m: t for m, c, t, x in N}; srcs = {m: x for m, c, t, x in N}
def ev(date, typ, label, detail, src, sl, alert=None):
    q = lambda x: json.dumps(x, ensure_ascii=False)
    return ('      {\n        date: %s, type: %s, isNew: true,\n        label: %s,\n        detail: %s,\n' % (q(date), q(typ), q(label), q(detail))
      + ('        alertNote: %s,\n' % q(alert) if alert else '') + '        source: %s, sourceLabel: %s\n      }' % (q(src), q(sl)))
EV = {
'Springfield Township': [ev('2026-12-15','meeting','PC public hearing on CWA-drafted data center / HRDF amendments',note['Springfield Township'],srcs['Springfield Township'][0],'Springfield Twp PC agenda, Dec 15, 2026 (copy)','First public hearing was on the Dec 15 agenda; outcome not posted.'),
   ev('2027-03-11','future','Moratorium end date under Res. 2026-19','Resolution 2026-19 on the Dec 10, 2026 Board consent agenda extends the moratorium through March 11, 2027. Adoption not yet confirmed by minutes.','https://www.springfield-twp.us/departments/clerk/public_notices.php','Springfield Township')],
'Groveland Township': [ev('2026-12-14','protection','Board extends moratorium 5-0 to June 14, 2027; will rewrite draft ordinance',note['Groveland Township'],srcs['Groveland Township'][0],'The Citizen, Dec 19, 2026')],
'Orion Township': [ev('2026-12-09','protection','Moratorium extended to at least June 15, 2027',note['Orion Township']+' Shown on the report date; exact vote date not found.',srcs['Orion Township'][0],'Lake Orion Review, Dec 9, 2026')],
'White Lake Township': [ev('2026-12-03','cwa-action','PC public hearing: Data Center Overlay District (26-003)',note['White Lake Township']+' SUPERSEDES the Sept 2026 entry that found no activity here.',srcs['White Lake Township'][0],'White Lake PC packet summary, Dec 3, 2026'),
   ev('2027-02-12','future','Data center moratorium ends','Resolution 26-004 as extended (tracker sourced).',srcs['White Lake Township'][0],'White Lake PC packet summary')],
'Southfield': [ev('2026-12-16','developer','EGLE preparing modified draft wetland permit for Metrobloks site',note['Southfield'],srcs['Southfield'][0],'Planet Detroit, Dec 16, 2026')],
'Lyon Township': [ev('2026-12-17','community','Project Flex protest at PC; board recall effort reported failed',note['Lyon Township'],GAN,'Michigan Gander, Dec 2026')],
}
for m, evs in EV.items():
    ms = list(re.finditer(r'\n    name: "' + re.escape(m) + r'",', s)); assert len(ms) == 1, (m, len(ms))
    i = s.index('events: [', ms[0].end()) + len('events: ['); assert i - ms[0].end() < 1500, m
    s = s[:i] + '\n' + ',\n'.join(evs) + ',' + s[i:]
s = one(s, 'label: "⚠ Extended moratorium expires",\n        detail: "The extended moratorium runs out December 10, 2026.', 'label: "Previous moratorium end date (extension on Dec 10 agenda)",\n        detail: "SUPERSEDED 2026-12-29: Resolution 2026-19 on the Dec 10 Board consent agenda extends it through Mar 11, 2027 (adoption not yet confirmed by minutes). Earlier text: The extended moratorium runs out December 10, 2026.')
s = one(s, 'statusLabel: "CWA — WATCH (no DC activity found)",\n    events: [\n' + EV['White Lake Township'][0][:60], 'statusLabel: "CWA: DATA CENTER OVERLAY PENDING",\n    events: [\n' + EV['White Lake Township'][0][:60])
s = one(s, 'Compiled 2026-08-24, updated 2026-12-11', 'Compiled 2026-08-24, updated ' + D)
wr('oakland.html', s); print('oakland', n)
# timeline
s = rd('timeline.html')
def tl(date, typ, label, detail, src, sl):
    o = {"date":date,"type":typ,"isNew":True,"label":label,"detail":detail,"source":src,"sourceLabel":sl}
    return '\n   ' + json.dumps(o, ensure_ascii=False, indent=1).replace('\n', '\n   ') + ','
T = {
'Saline Township': [tl('2026-12-15','legal','State Tax Commission approves 50% abatement, unanimous',note['Saline Township'],srcs['Saline Township'][0],'WXYZ, Dec 16, 2026')],
'Ypsilanti Township': [tl('2026-12-15','legal','Board sets aside $600,000 to challenge U-M computing center',note['Ypsilanti Township'],srcs['Ypsilanti Township'][0],'Yahoo/MLive, Dec 28, 2026')],
'Saline (City)': [tl('2027-01-11','future','Council vote on 90-day moratorium extension',note['Saline'],srcs['Saline'][0],'Data on Data Centers summary, Dec 22, 2026')],
'Lenox Township': [tl('2026-12-21','legal','Rezoning hearing postponed to February 2027',note['Lenox Township'],srcs['Lenox Township'][0],'MLive, Dec 2026')],
'Howell Township': [tl('2027-01-26','future','PC public hearing on data center overlay district',note['Howell Township'],srcs['Howell Township'][0],'Livingston Post, Dec 23, 2026')],
}
for m, evs in T.items():
    ms = list(re.finditer(r'\n  "name": "' + re.escape(m) + r'",', s)); assert len(ms) == 1, (m, len(ms))
    i = s.index('"events": [', ms[0].end()) + len('"events": ['); assert i - ms[0].end() < 1500, m
    s = s[:i] + ''.join(evs) + s[i:]
s = one(s, '"label": "Special PC meeting, 6 PM: 1,402-acre rezoning hearing",\n    "detail": "', '"label": "Dec 4 rezoning hearing blocked by second court order",\n    "detail": "UPDATE 2026-12-29: did not happen. Judge Servitto granted a second restraining order Dec 2 over improper notice and denied reconsideration Dec 4. Earlier text: ')
s = one(s, '"label": "⚠ Emergency moratorium (Ordinance #04-2026E) expires",\n    "detail": "', '"label": "Original moratorium end date (since extended to June 9, 2027)",\n    "detail": "SUPERSEDED: Council extended the moratorium Nov 10, 2026; it now runs through June 9, 2027. Earlier text: ') if '"label": "⚠ Emergency moratorium (Ordinance #04-2026E) expires",\n    "detail": "' in s else s
s = one(s, "const TODAY = '2026-12-05';", "const TODAY = '%s';" % D)
s = one(s, 'letter-spacing:0.04em;">Updated 2026-12-05 (', 'letter-spacing:0.04em;">Updated %s (Saline state tax break; Ypsilanti Twp legal fund; Lenox hearing moved to February; Howell Twp overlay hearing Jan 26; City of Saline extension vote Jan 11); 2026-12-05 (' % D)
wr('timeline.html', s); print('timeline')
# developers
s = rd('developers.html'); i = s.index('const ROWS=') + 11
rows, e = json.JSONDecoder().raw_decode(s[i:])
n = 0
for m, c, t, x in N:
    for r in rows:
        if r['muni'] == m and r['county'] == c:
            r['status'] = TAG + t + (' | ' + r['status'] if r['status'] else '')
            if r['mapnotes']: r['mapnotes'] = TAG + t + ' | ' + r['mapnotes']
            n += 1
for r in rows:
    if r['muni'] == 'Augusta Township' and r['county'] == 'Washtenaw':
        r['dev'] += '; Panattoni (Project Namor, separate Dec 2026 proposal)'
wr('developers.html', s[:i] + json.dumps(rows, ensure_ascii=False) + s[i+e:]); print('developers', n)

for f, c in OUT.items(): flush(f, c)
print('written', list(OUT))
