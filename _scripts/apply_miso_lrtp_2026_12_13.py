"""Add a MISO long-range plan (LRTP Tranche 1 + 2.1) Michigan lines layer to index.html.
Run from the pact-planner-map folder: python apply_miso_lrtp_2026_12_13.py
"""
import sys, re

PATH = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
src = open(PATH, encoding='utf-8').read()
if 'toggle-miso-lrtp' in src:
    sys.exit('Already applied (toggle-miso-lrtp present). Nothing changed.')

def once(old, new):
    global src
    n = src.count(old)
    assert n == 1, f'expected 1 match, found {n}: {old[:80]!r}'
    src = src.replace(old, new)

# 1. Toggle row, right after the Copperton row
once('''            <span class="layer-row-label" style="color:#fb923c">⚡ ITC Copperton 345 kV proposed routes (mid-MI)</span>
          </label>''',
'''            <span class="layer-row-label" style="color:#fb923c">⚡ ITC Copperton 345 kV proposed routes (mid-MI)</span>
          </label>
          <label class="layer-row">
            <input type="checkbox" id="toggle-miso-lrtp" />
            <span class="layer-row-label" style="color:#60a5fa">🗼 MISO long-range plan lines (other MI projects)</span>
          </label>''')

# 2. Legend row, right after the Copperton legend row
once('''(ITC's own GIS, loaded live; options, not final routes)</span></div>''',
'''(ITC's own GIS, loaded live; options, not final routes)</span></div>
    <div class="legend-row"><div class="legend-line" style="border-top:3px solid #60a5fa;width:18px"></div><span class="legend-label">MISO long-range plan lines: <span style="color:#34d399">Helix-Hiple</span> · <span style="color:#2dd4bf">Nelson Rd-Oneida</span> (approved; schematic) · <span style="color:#60a5fa">Oneida-Sabine Lake</span> (proposed + dashed alternates) · <span style="color:#a3e635">Horizon 765 kV</span> (possible segments). Live from ITC's GIS where published</span></div>''')

# 3. Layer code, inserted just before the gas pipeline block
LAYER_JS = r'''
// ═══════════════════════════════════════════════════════════════
//  MISO LONG-RANGE TRANSMISSION PLAN (LRTP) — OTHER MICHIGAN LINES — added 2026-12-13
//  MISO's "Futures" (misoenergy.org/planning/futures-development/) are the planning scenarios;
//  the lines that came out of them are the LRTP tranches. Michigan has five LRTP projects:
//    Tranche 1  #17 Helix-Hiple, #18 Nelson Road-Oneida (MPSC-approved July 10, 2025)
//    Tranche 2.1 #32 Copperton (own toggle above), #33 Horizon 765 kV, #34 Oneida-Sabine Lake
//  Oneida-Sabine Lake and Horizon routes load LIVE from ITC's consultant GIS (Burns & McDonnell,
//  the services behind ITC's public interactive maps). ITC publishes no GIS for the two approved
//  Tranche 1 lines, so those are drawn as straight schematic lines between their endpoints.
// ═══════════════════════════════════════════════════════════════
const LRTP_SVC = 'https://services5.arcgis.com/sAIkusr49a4Rnevi/arcgis/rest/services';
const LRTP_MISO = 'https://www.misoenergy.org/planning/long-range-transmission-planning/';
const LRTP_SRC = {
  HH:  { page: 'https://www.mifuturegrid.com/helix-hiple/', map: 'https://www.mifuturegrid.com/wp-content/uploads/2025/07/Helix-Hiple-Map.pdf', mapLabel: 'approved route map (PDF)' },
  NRO: { page: 'https://www.mifuturegrid.com/nelson-road-oneida/', map: 'https://www.mifuturegrid.com/wp-content/uploads/2025/07/NelsonRd-Oneida-Map.pdf', mapLabel: 'approved route map (PDF)' },
  OSL: { page: 'https://www.mifuturegrid.com/oneida-sabine-lake/', map: 'https://experience.arcgis.com/experience/5eabcecd0a9847c9bee7713e338baa2f', mapLabel: 'ITC interactive map' },
  HZ:  { page: 'https://www.mifuturegrid.com/horizon-project/', map: 'https://experience.arcgis.com/experience/d5963ffa8d414b2fb9749eb1cd685ab1', mapLabel: 'ITC interactive map' }
};
function lrtpLinks(k, note) {
  const s = LRTP_SRC[k];
  return `<div style="margin-top:5px;padding-top:4px;border-top:1px solid #334155;font-size:10.5px;color:#94a3b8">` +
    `Source: <a href="${s.page}" target="_blank" rel="noopener" style="color:#60a5fa">mifuturegrid.com (ITC)</a> · ` +
    `<a href="${s.map}" target="_blank" rel="noopener" style="color:#60a5fa">${s.mapLabel}</a> · ` +
    `<a href="${LRTP_MISO}" target="_blank" rel="noopener" style="color:#60a5fa">MISO LRTP</a><br>` +
    `Added Dec 13, 2026.${note ? ' ' + note : ''}</div>`;
}
const LRTP_INFO = {
  HH: ['Helix-Hiple (345 kV)', 'MISO LRTP Tranche 1, project 17 · METC (ITC)', [
    ['CONFIRMED', 'Route', 'About 55 mi of new 345 kV double-circuit line from the Indiana border in Gilead Twp (Branch Co.) to a new Helix substation in Clarence Twp (Calhoun Co.). Indiana segment to NIPSCO\'s Hiple substation is built by Republic Transmission.'],
    ['CONFIRMED', 'Approved', 'MPSC approved METC\'s proposed route July 10, 2025 (Case U-21472).'],
    ['CONFIRMED', 'Schedule', 'Helix substation construction from Q2 2027; line construction Q1 2029 to Q3 2030 (ITC, Dec 2026).']]],
  NRO: ['Nelson Road-Oneida (345 kV)', 'MISO LRTP Tranche 1, project 18 · METC (ITC)', [
    ['CONFIRMED', 'Route', 'About 39-40 mi of new 345 kV double-circuit line from Nelson Road substation (Gratiot Co.) to Oneida substation (Oneida Twp, Eaton Co.), through Gratiot, Ionia, Clinton and Eaton counties.'],
    ['CONFIRMED', 'Approved', 'MPSC approved METC\'s ALTERNATE route July 10, 2025 (Case U-21471), citing an existing utility right of way.'],
    ['CONFIRMED', 'Schedule', 'Construction Q3 2028 to Q3 2029 (ITC, Dec 2026).'],
    ['CONFIRMED', 'Connects to', 'Copperton-Nelson Road (Tranche 2.1) extends north from Nelson Road; Oneida-Sabine Lake extends east from Oneida.']]],
  OSL: ['Oneida-Sabine Lake (345 kV)', 'MISO LRTP Tranche 2.1, project 34 · METC (ITC)', [
    ['CONFIRMED', 'Route', 'About 50-55 mi of 345 kV line from the existing Oneida station (Eaton Co.) to a new Sabine Lake station (Livingston Co.). Study area touches Eaton, Clinton, Ingham, Shiawassee and Livingston counties.'],
    ['CONFIRMED', 'Status', 'NOT approved. METC has a proposed route and alternates A, B and C. Public meetings Jan 5-14, 2027; METC plans to file with the MPSC in Q3 2027 (Case U-22269).'],
    ['CONFIRMED', 'Also in project 34', 'Work at Blackfoot and Majestic substations (ITC reports to MPSC).']]],
  HZ: ['Horizon Project (765 kV)', 'MISO LRTP Tranche 2.1, project 33 · ITCTransmission', [
    ['CONFIRMED', 'Route', 'About 68 mi of 765 kV line from the Lulu substation in Ida Twp (Monroe Co.), renamed Horizon, to the Indiana/Michigan border. ITC\'s first 765 kV line in Michigan.'],
    ['CONFIRMED', 'Status', 'Early routing. Segments are possible options across Monroe, Lenawee, Hillsdale and Branch counties; no route chosen, nothing filed with the MPSC.'],
    ['CONFIRMED', 'Border', 'ITC\'s GIS marks two possible state-line crossing points (AEP Site A and Site B).']]]
};
function lrtpPopup(k, extra) {
  const [t, sub, items] = LRTP_INFO[k];
  return itcCpPopup(t, sub, items.concat(extra || [])) + lrtpLinks(k);
}
const misoLrtpLayer = L.layerGroup();
let misoLrtpLoaded = false;
// Endpoints. Oneida, Sabine Lake, Horizon and the AEP crossing points are from ITC's GIS;
// Nelson Road matches the Copperton layer; Helix and the Gilead Twp border point are approximate.
const LRTP_PTS = {
  'Nelson Road':  { ll: [43.2108, -84.8301], k: ['NRO'], sub: 'Existing 345 kV · Gratiot Co.' },
  'Oneida':       { ll: [42.68581, -84.78508], k: ['NRO', 'OSL'], sub: 'Existing · Oneida Twp, Eaton Co. (ITC GIS)' },
  'Sabine Lake':  { ll: [42.74831, -84.02026], k: ['OSL'], sub: 'New 345 kV station · Livingston Co. (ITC GIS)' },
  'Helix':        { ll: [42.38, -84.84], k: ['HH'], sub: 'New 345 kV substation · Clarence Twp, Calhoun Co. (location approximate)', approx: true },
  'Horizon (Lulu)': { ll: [41.88375, -83.62184], k: ['HZ'], sub: 'Existing Lulu substation, 765 kV added · Ida Twp, Monroe Co. (ITC GIS)' }
};
Object.entries(LRTP_PTS).forEach(([name, p]) => {
  const html = `<div style="width:13px;height:13px;border-radius:2px;transform:rotate(45deg);background:#60a5fa;border:2px solid #f8fafc;box-shadow:0 0 0 2px #111827${p.approx ? ';opacity:.75' : ''}"></div>`;
  const mk = L.marker(p.ll, { icon: dtefIcon(html, 14), zIndexOffset: 850 });
  const items = [['CONFIRMED', 'Substation', p.sub]];
  if (p.approx) items.push(['WATCH', 'Location', 'Placed by township, not an exact site. See the approved route map.']);
  mk.bindPopup(p.k.map(k => lrtpPopup(k, items)).join('<hr style="border-color:#334155">'), { className: 'dark-tooltip', maxWidth: 380 });
  mk.bindTooltip(name + ' substation (MISO long-range plan)', { direction: 'top', className: 'dark-tooltip' });
  mk.addTo(misoLrtpLayer);
});
[['AEP Site A', [41.72428, -84.80579]], ['AEP Site B', [41.75990, -84.87869]]].forEach(([n, ll]) => {
  L.circleMarker(ll, { radius: 5, color: '#a3e635', weight: 2, fillColor: '#111827', fillOpacity: 1 })
    .bindPopup(lrtpPopup('HZ', [['CONFIRMED', 'Point', n + ': one of two possible state-line crossing locations in ITC\'s Horizon GIS.']]), { className: 'dark-tooltip', maxWidth: 380 })
    .bindTooltip('Horizon possible border crossing · ' + n, { direction: 'top', className: 'dark-tooltip' })
    .addTo(misoLrtpLayer);
});
// Approved Tranche 1 lines: schematic (no public GIS)
const LRTP_SCHEMATIC_NOTE = ['WATCH', 'Line shown', 'Straight schematic line between endpoints. The MPSC-approved route is not straight; open the approved route map for the real alignment.'];
L.polyline([LRTP_PTS['Nelson Road'].ll, LRTP_PTS['Oneida'].ll], { color: '#2dd4bf', weight: 3.5, opacity: 0.85, dashArray: '10, 6' })
  .bindPopup(lrtpPopup('NRO', [LRTP_SCHEMATIC_NOTE]), { className: 'dark-tooltip', maxWidth: 380 })
  .bindTooltip('Nelson Road-Oneida 345 kV (approved; schematic)', { sticky: true, className: 'dark-tooltip' })
  .addTo(misoLrtpLayer);
L.polyline([LRTP_PTS['Helix'].ll, [41.7597, -85.13]], { color: '#34d399', weight: 3.5, opacity: 0.85, dashArray: '10, 6' })
  .bindPopup(lrtpPopup('HH', [LRTP_SCHEMATIC_NOTE, ['WATCH', 'Border point', 'State-line end placed in Gilead Twp, Branch Co.; exact crossing is on the approved route map.']]), { className: 'dark-tooltip', maxWidth: 380 })
  .bindTooltip('Helix-Hiple 345 kV (approved; schematic)', { sticky: true, className: 'dark-tooltip' })
  .addTo(misoLrtpLayer);
async function lrtpGeo(url) {
  const r = await fetch(url);
  const gj = await r.json();
  if (!gj || !gj.features) throw new Error('no features');
  return gj;
}
async function loadMisoLrtp() {
  if (misoLrtpLoaded) return;
  misoLrtpLoaded = true;
  // Oneida-Sabine Lake: proposed route + alternates A/B/C
  try {
    const gj = await lrtpGeo(`${LRTP_SVC}/182109_ITC_MI_ONEIDASABINELK_ProposedAlignment_PH4/FeatureServer/0/query?where=1%3D1&outFields=FeatureTypeOther,Length_MI&outSR=4326&geometryPrecision=5&maxAllowableOffset=0.0003&f=geojson`);
    const styleOf = t => t === 'Proposed Route' ? { color: '#60a5fa', weight: 3.5, opacity: 0.95 }
      : { color: t === 'Alternate Route A' ? '#93c5fd' : t === 'Alternate Route B' ? '#a5b4fc' : '#bae6fd', weight: 2, opacity: 0.8, dashArray: '6, 5' };
    L.geoJSON(gj, {
      style: f => styleOf((f.properties || {}).FeatureTypeOther),
      onEachFeature: (f, lyr) => {
        const pr = f.properties || {};
        const t = pr.FeatureTypeOther || 'Route option';
        const len = pr.Length_MI ? ' (' + Math.round(pr.Length_MI * 10) / 10 + ' mi in ITC\'s data)' : '';
        lyr.bindPopup(lrtpPopup('OSL', [['CONFIRMED', 'This line', t + len + '. From ITC\'s current public route map; not approved.']]), { className: 'dark-tooltip', maxWidth: 380 });
        lyr.bindTooltip('Oneida-Sabine Lake · ' + t, { sticky: true, className: 'dark-tooltip' });
      }
    }).addTo(misoLrtpLayer);
  } catch (e) {
    L.polyline([LRTP_PTS['Oneida'].ll, LRTP_PTS['Sabine Lake'].ll], { color: '#60a5fa', weight: 3, opacity: 0.85, dashArray: '6, 6' })
      .bindPopup(lrtpPopup('OSL', [['WATCH', 'Line shown', 'ITC\'s live route data could not be loaded, so a straight schematic line is shown. Open ITC\'s interactive map for the real routes.']]), { className: 'dark-tooltip', maxWidth: 380 })
      .addTo(misoLrtpLayer);
  }
  // Horizon 765 kV: project area + possible route segments
  try {
    const area = await lrtpGeo(`${LRTP_SVC}/201631_ITC_MI_Horizon765kV_Routing/FeatureServer/10/query?where=1%3D1&outFields=OBJECTID&outSR=4326&geometryPrecision=4&maxAllowableOffset=0.002&f=geojson`);
    L.geoJSON(area, { style: { color: '#a3e635', weight: 1, opacity: 0.5, dashArray: '3, 5', fillColor: '#a3e635', fillOpacity: 0.04 }, interactive: false }).addTo(misoLrtpLayer);
  } catch (e) { /* project area optional */ }
  try {
    const gj = await lrtpGeo(`${LRTP_SVC}/201631_ITC_MI_Horizon765kV_Routing/FeatureServer/9/query?where=1%3D1&outFields=SegmentName,Length_MI&outSR=4326&geometryPrecision=5&maxAllowableOffset=0.0005&f=geojson`);
    L.geoJSON(gj, {
      style: { color: '#a3e635', weight: 2.5, opacity: 0.85 },
      onEachFeature: (f, lyr) => {
        const pr = f.properties || {};
        lyr.bindPopup(lrtpPopup('HZ', [['CONFIRMED', 'Segment', 'Segment ' + (pr.SegmentName || '?') + ', one of ' + gj.features.length + ' possible route segments in ITC\'s current network. Not a chosen route.']]), { className: 'dark-tooltip', maxWidth: 380 });
        lyr.bindTooltip('Horizon 765 kV · segment ' + (pr.SegmentName || ''), { sticky: true, className: 'dark-tooltip' });
      }
    }).addTo(misoLrtpLayer);
  } catch (e) {
    L.polyline([LRTP_PTS['Horizon (Lulu)'].ll, [41.74, -84.84]], { color: '#a3e635', weight: 3, opacity: 0.85, dashArray: '6, 6' })
      .bindPopup(lrtpPopup('HZ', [['WATCH', 'Line shown', 'ITC\'s live segment data could not be loaded, so a straight schematic line is shown. Open ITC\'s interactive map for the real segment network.']]), { className: 'dark-tooltip', maxWidth: 380 })
      .addTo(misoLrtpLayer);
  }
}
'''
GAS_MARK = '''// ═══════════════════════════════════════════════════════════════
//  NATURAL GAS PIPELINES + MISO GAS PIPELINE NOTICES'''
once(GAS_MARK, LAYER_JS.lstrip('\n') + '\n' + GAS_MARK)

# 4. Toggle listener after the Copperton listener
once('''document.getElementById('toggle-gas-pipelines').addEventListener('change', e => {''',
'''document.getElementById('toggle-miso-lrtp').addEventListener('change', e => {
  if (e.target.checked) {
    misoLrtpLayer.addTo(map);
    loadMisoLrtp();
    map.flyTo([42.45, -84.6], 8, { duration: 1.2 });
  } else {
    misoLrtpLayer.remove();
  }
});

document.getElementById('toggle-gas-pipelines').addEventListener('change', e => {''')

# 5. LAST_UPDATED
src, n = re.subn(r'const LAST_UPDATED = "\d{4}-\d{2}-\d{2}";', 'const LAST_UPDATED = "2026-12-13";', src)
assert n == 1, n

open(PATH, 'w', encoding='utf-8', newline='').write(src)
print('OK: MISO long-range plan layer added; LAST_UPDATED set to 2026-12-13')
