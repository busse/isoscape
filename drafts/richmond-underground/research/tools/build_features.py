"""Build research/features.json and research/features.geojson for Richmond Underground.

Run from drafts/richmond-underground:  python3 -I research/tools/build_features.py
Reads geometry from research/data/ (City, USGS, OSM extracts) and from the repository's
history/richmond-downtown.json (lines traced earlier from Sanborn sheets). Every number in a
feature carries a source id from SOURCES; research/sources.md lists them in full.
Confidence words follow pages/how-its-made.md: measured, inferred, guessed.
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(RES, '..', '..', '..'))
ACC = '2026-12-03'
FT = 0.3048

def m(ft):
    return round(ft * FT, 1)

# ---------------------------------------------------------------- sources
# id: (holder, citation, url, rights)
SOURCES = {
 'dpu-final-plan-2024': ('City of Richmond DPU', 'Richmond Department of Public Utilities, Combined Sewer System Final Plan Report, May 30, 2024 (Brown and Caldwell), 86 pp.', 'https://www.rva.gov/sites/default/files/2024-08/Final%20Plan%20Report%202024%200530.pdf', 'City document; no license stated. Quote and cite; do not reproduce figures without asking.'),
 'dpu-integrated-2025': ('City of Richmond DPU', 'Richmond DPU, Integrated CSS and MS4 2025 Annual Report (posted April 2026)', 'https://www.rva.gov/sites/default/files/2026-04/2025%20Integrated%20Permit%20Annual%20Report.pdf', 'City document; no license stated.'),
 'dpu-ga-2022': ('City of Richmond DPU', 'City of Richmond 2022 General Assembly Report on the Combined Sewer System, November 2022 (RD880)', 'https://rga.lis.virginia.gov/Published/2022/RD880/PDF', 'Public report to the General Assembly; no license stated.'),
 'dpu-slides-2022': ('City of Richmond DPU', "DPU's Plan to Manage the Combined Sewer System, slides, January 2022", 'https://rva.gov/sites/default/files/2022-01/CSS%20Slides%20January%202022.pdf', 'City document; no license stated.'),
 'city-tunnel-layer': ('City of Richmond (ArcGIS Online org k3vhq11XkBNeeOfM)', 'City of Richmond, feature service "Tunnel", layer "CSO4-5" (CAD import; last data edit Nov. 4, 2019)', 'https://services1.arcgis.com/k3vhq11XkBNeeOfM/arcgis/rest/services/Tunnel/FeatureServer/0', 'Public service; no license stated. Geometry kept in research only.'),
 'city-streams': ('City of Richmond', 'City of Richmond, feature service "Stream_Lines"', 'https://services1.arcgis.com/k3vhq11XkBNeeOfM/arcgis/rest/services/Stream_Lines/FeatureServer/0', 'Public service; no license stated.'),
 'city-cso-outfalls': ('City of Richmond', 'City of Richmond, feature service "CSO_Outfalls" (2013 overflow volumes)', 'https://services1.arcgis.com/k3vhq11XkBNeeOfM/arcgis/rest/services/CSO_Outfalls/FeatureServer/0', 'Public service; no license stated.'),
 'city-shbg-layer': ('City of Richmond', 'City of Richmond, feature service "ShockoeHillBuryingGroundHistoricDistrict" (2022)', 'https://services1.arcgis.com/k3vhq11XkBNeeOfM/arcgis/rest/services/ShockoeHillBuryingGroundHistoricDistrict/FeatureServer/44', 'Public service; no license stated.'),
 'city-trolley-1930': ('City of Richmond', 'City of Richmond, feature service "Richmond_Trolley_Map_1930"', 'https://services1.arcgis.com/k3vhq11XkBNeeOfM/arcgis/rest/services/Richmond_Trolley_Map_1930/FeatureServer/0', 'Public service; no license stated.'),
 'riverfront-plan-2012': ('City of Richmond Planning', 'Richmond Riverfront Plan, Nov. 26, 2012, Section 2, Chapel Island, pp. 78-79 and 81', 'https://rva.gov/sites/default/files/Planning/PDFDocuments/MasterPlan/RiverfrontPlan/Plan/9_Chapel_Island.pdf', 'City plan; historic images in it are credited to VCU and others; do not reproduce.'),
 'hmdb-water-quality': ('Historical Marker Database (transcribing a City DPU marker)', '"Water Quality in the James" marker, Shockoe Bottom (HMdb 92634)', 'https://www.hmdb.org/m.asp?m=92634', 'Transcription of a public marker; HMdb photos are its contributors\'.'),
 'haer-va23': ('Library of Congress / National Park Service (HAER)', 'Historic American Engineering Record VA-23, James River and Kanawha Canal Locks 1-5 (Tidewater Connection Locks): data pages (Fishburne and Hill, May 9, 1969) and 8 measured drawings (Prycer and Steenhusen, 1971)', 'https://www.loc.gov/item/va0894/', 'US government work, public domain; LOC: no known restrictions. Drawings may be reproduced with credit.'),
 'haer-va67': ('Library of Congress / National Park Service (HAER)', 'Historic American Engineering Record VA-67, Fifth Street Viaduct, data pages', 'https://www.loc.gov/item/va1668/', 'US government work, public domain.'),
 'hd-richmond-downtown': ('isoscape repository', 'history/richmond-downtown.json, features great-basin, kanawha-canal-west, shockoe-creek, church-hill-tunnel-approach (traced from the 1886 and 1924-25 Sanborn sheets at the Library of Congress; sources inside)', 'https://github.com/busse/isoscape/blob/main/history/richmond-downtown.json', 'Project data; the Sanborn sheets are public domain (LOC).'),
 'hmdb-lock-plaza': ('Historical Marker Database', 'Lock footprint plaza marker, James Center (HMdb 26569)', 'https://www.hmdb.org/m.asp?m=26569', 'Transcription of a public marker.'),
 'hmdb-great-ship-lock': ('Historical Marker Database', '"Great Ship Lock" marker (HMdb 23672)', 'https://www.hmdb.org/m.asp?m=23672', 'Transcription of a public marker.'),
 'richmond-mag-2013': ('Richmond magazine', '"Otherwise Known As \'Chyinek\'," Richmond magazine, Sept. 27, 2013', 'https://richmondmagazine.com/news/shockoe-creek-history/', 'Copyright the publisher; facts only.'),
 'nr-shbg-2022': ('Virginia DHR / National Park Service', 'National Register nomination, Shockoe Hill Burying Ground Historic District (DHR 127-7231), 2022', 'https://www.dhr.virginia.gov/wp-content/uploads/2022/03/127-7231_Shockoe_Hill_Burying_Ground_2022_NRHP_FINAL.pdf', 'Government record; text quotable; figures inside have their own credits.'),
 'dhr-bgn-report': ('Virginia DHR', 'Virginia Department of Historic Resources, "Burial Ground for Negroes, Richmond, Virginia: Validation and Assessment" (undated; cites June 2008 sources)', 'https://www.dhr.virginia.gov/pdf_files/SlaveCemeteryReport.pdf', 'State agency report; quotable.'),
 'dhr-marker-2024': ('Virginia DHR', 'DHR press release, "Virginia Dedicates Historical Marker for Richmond\'s First Municipal African Cemetery," Oct. 2, 2024', 'https://www.dhr.virginia.gov/press-release-posts/historical-marker-for-richmonds-first-municipal-african-cemetery', 'State agency text.'),
 'emsw-vcu': ('Virginia Commonwealth University, East Marshall Street Well Project', 'VCU East Marshall Street Well Project, "About"', 'https://emsw.vcu.edu/about', 'University page; facts only; no images.'),
 'emsw-frc-2018': ('VCU EMSW Family Representative Council', 'Recommendations for Research, Memorialization and Interment of the East Marshall Street Well Ancestral Remains, Aug. 21, 2018, p. 6', 'https://emsw.vcu.edu/media/emsw/pdfs/EMSW-FRC-Report.pdf', 'Report of the descendant-community council; quote only with care and credit.'),
 'emsw-memorial': ('VCU Master Plan', 'East Marshall Street Well Project Memorial Burial Interment (planning page)', 'https://masterplan.vcu.edu/implementation/planning-phase-projects/east-marshall-street-well-project-memorial-burial-interment/', 'University page.'),
 'jria-lumpkin': ('James River Institute for Archaeology / Virginia DHR', 'M. R. Laird, Archaeological Data Recovery Investigation of the Lumpkin\'s Slave Jail Site (44HE1053), vol. 1, Aug. 2010 (abstract as shown in search; PDF timed out here) and JRIA project page', 'https://dhr.am.virginia.gov/pdf_files/SpecialCollections/Lumpkin\'s%20Jail%20data%20recovery%20report%20vol.%201%20(research).pdf', 'Report; quotable; photos not to be reproduced.'),
 'nr-brewery-2013': ('Virginia DHR / National Park Service', 'National Register nomination, James River Steam Brewery Cellars (DHR 043-5313), 2013, Section 7 pp. 4-5, Section 10', 'https://www.dhr.virginia.gov/VLR_to_transfer/PDFNoms/043-5313_JamesRiverSteamBreweryCellars_2013_NRHP_FINAL.pdf', 'Government record; quotable.'),
 'frb-ar-1975': ('Federal Reserve Bank of Richmond (via FRASER, St. Louis Fed)', 'Federal Reserve Bank of Richmond, Annual Report 1975, "New Building Program," pp. 17-18', 'https://fraser.stlouisfed.org/docs/historical/frbrich/1975_frb_richmond.pdf', 'Bank publication; FRASER terms; quote, do not reproduce photos.'),
 'frb-ar-1976': ('Federal Reserve Bank of Richmond (via FRASER)', 'Federal Reserve Bank of Richmond, Annual Report 1976, "New Building Program," p. 20', 'https://fraser.stlouisfed.org/docs/historical/frbrich/1976_frb_richmond.pdf', 'As above.'),
 'frb-ar-1977': ('Federal Reserve Bank of Richmond (via FRASER)', 'Federal Reserve Bank of Richmond, Annual Report 1977, "New Building Program"', 'https://fraser.stlouisfed.org/docs/historical/frbrich/1977_frb_richmond.pdf', 'As above.'),
 'vacapitol-tour': ('Virginia State Capitol (General Assembly)', 'Virginia State Capitol virtual tour, "Extension: Bank Street Entrance"', 'https://virginiacapitol.gov/virtualtours/Virtualtours508/Interior508.html', 'State page.'),
 'vga-architecture': ('Virginia General Assembly', 'Capitol Architecture page', 'https://vga.virginia.gov/?p=75', 'State page.'),
 'archrecord-2007': ('Architectural Record (BNP Media)', '"A Revered Jeffersonian Landmark Renewed," Architectural Record, June 2007 (continuing-education reprint)', 'https://continuingeducation.bnpmedia.com/courses/areditorial/a-revered-jeffersonian-landmark-renewed/3/', 'Copyright the publisher; facts only.'),
 'vga-gab-2023': ('Virginia General Assembly', 'News release on the new General Assembly Building, 2023 (publication 303)', 'https://publications.virginiageneralassembly.gov/display_publication/303', 'State release.'),
 'vga-closure-2022': ('Virginia General Assembly / DGS', 'News release, Capitol Visitor Center closing for waterproofing and tunnel projects, 2022 (publication 252)', 'https://publications.virginiageneralassembly.gov/display_publication/252', 'State release.'),
 'axios-2023': ('Axios Richmond', '"General Assembly\'s new downtown Richmond digs," Oct. 11, 2023 (citing the Times-Dispatch)', 'https://www.axios.com/local/richmond/2023/10/11/virginia-general-assembly-tour-inside-new-building', 'Copyright the publisher; lead only.'),
 'tclf-kanawha': ('The Cultural Landscape Foundation', 'Kanawha Plaza landscape entry', 'https://www.tclf.org/landscapes/kanawha-plaza', 'Copyright TCLF; facts only.'),
 'planet-1925': ('Library of Congress, Chronicling America (Library of Virginia batch)', 'Richmond Planet, Oct. 10, 1925, p. 1 ("The Chesapeake and Ohio Tunnel under Church Hill ... caved in") and p. 5 continuation; OCR', 'https://www.loc.gov/resource/sn84025841/1925-10-10/ed-1/?sp=1', 'Public domain (1925). Photos in it are credited to the News-Leader: check before reuse.'),
 'richmonder-2025': ('The Richmonder', '"Exactly 100 years ago, the Church Hill train tunnel collapsed...," Oct. 2, 2025', 'https://www.richmonder.org/exactly-100-years-ago-the-church-hill-train-tunnel-collapsed-as-men-worked-inside-the-true-death-toll-will-never-be-known/', 'Copyright the publisher; facts only.'),
 'osm': ('OpenStreetMap contributors', 'OpenStreetMap, ways cited by id (from isoscape caches data/richmond-downtown and data/richmond-i195-rocketts)', 'https://www.openstreetmap.org/', 'ODbL 1.0; credit "(c) OpenStreetMap contributors".'),
 '3dep': ('USGS', 'USGS 3DEP bare-earth elevation as cached by isoscape (data/richmond-i195-rocketts/dem.bin.gz, 2 m)', 'https://www.usgs.gov/3d-elevation-program', 'Public domain.'),
 'va-energy-aml': ('Virginia Department of Energy', 'Virginia Abandoned Mined Land Features map service, layer 1 (Point Features)', 'https://energy.virginia.gov/gis/rest/services/AML/AML/MapServer/1', 'State data; no license stated; disclaimer on the service.'),
 'va-energy-grove': ('Virginia Department of Energy', 'DMME presentation on Mid-Lothian Mines Park reclamation (NAAMLP 2011)', 'https://www.energy.virginia.gov/mineral-mining/images/MidlothianMinePark/NAAMLP2011Presentation.pdf', 'State document.'),
 'va-energy-chesterfield': ('Virginia Department of Energy', 'Geology and mineral resources of Chesterfield County page', 'https://www.energy.virginia.gov/geology/chesterfield.shtml', 'State page.'),
 'garlock-2025': ('Virginia Department of Energy (host); compiled by Garlock', 'A Compilation of the History of Coal Mining in Goochland and Henrico Counties, VA, 2nd ed., March 2025 (a compilation quoting earlier sources)', 'https://www.energy.virginia.gov/mineral-mining/images/MidlothianMinePark/Garlock_CoalMiningHistory_2ndEdition.pdf', 'Compiler\'s text hosted by the state; quotes earlier authors; treat numbers as secondary.'),
 'wilkes-1988': ('Virginia Division of Mineral Resources', 'G. P. Wilkes, Mining History of the Richmond Coalfield of Virginia, Publication 85, 1988 (cited, not opened here)', 'https://www.energy.virginia.gov/geology/chesterfield.shtml', 'State publication.'),
 'virginiaplaces-cht': ('Virginia Places (Charles Grymes) - lead only', 'Church Hill Tunnel page', 'https://virginiaplaces.org/rail/churchhilltunnel.html', 'Education site; used as a lead, never as the source of a number.'),
 'virginiaplaces-cso': ('Virginia Places (Charles Grymes) - lead only', 'Combined Sewer Overflow (CSO) in Richmond', 'https://virginiaplaces.org/waste/csorichmond.html', 'Lead only.'),
 'dhr-blue-ridge-marker': ('Virginia DHR', 'DHR page on the Blue Ridge Tunnel marker', 'https://www.dhr.virginia.gov/?p=28253', 'State page.'),
 'pbs-2026': ('PBS (Hidden History with Brian Bullock)', '"Church Hill Tunnel," Aug. 12, 2026', 'https://www.pbs.org/video/church-hill-tunnel-kbxh0o/', 'Copyright; lead only.'),
 'floods-research': ('isoscape repository', 'Richmond floods series research, drafts/richmond-floods/casestudy/2026-11-23-03-research-gaston-and-the-weather/gaston-mechanism.md and 2026-11-23-04-fema-profiles-and-second-read/fis.md', 'https://github.com/busse/isoscape/tree/main/drafts/richmond-floods/casestudy', 'Project research; see its own sources.'),
 'fema-fis-2025': ('FEMA', 'Flood Insurance Study, City of Richmond (510129V000C, Volume 1 of 1), revised July 8, 2025: Table 9 notes, the SWMM model description (pp. 26-27), and flood profiles 37P-40P (PDF pp. 126-129, scanned); on the Mac at ISO-TEST/isoscape-work/richmond-floods/sources/fema-fis/', 'https://msc.fema.gov/portal', 'Public domain.'),
 'hmdb-chapel': ('Historical Marker Database', '"Richmond Dock / Chapel Island" marker (Virginia Capital Trail, 2011), HMdb 47430', 'https://www.hmdb.org/marker.asp?MarkerID=47430', 'Transcription of a public marker.'),
 'accesswater-srb': ('Water Environment Federation (Access Water)', '"Sampling, Cleaning and Disposal of Accumulated Debris in the Shockoe CSO Retention Basin" (abstract)', 'https://www.accesswater.org/?id=-297481', 'Abstract only.'),
 'structurae-hm': ('Structurae (abstract of a 2004 journal article)', '"Light at the end of the tunnel" (abstract)', 'https://structurae.net/en/literature/journal-article/light-at-the-end-of-the-tunnel', 'Abstract; lead.'),
 'vcu-nursing-2023': ('VCU School of Nursing', '"Beneath these crowded streets," VCU School of Nursing news, July 12, 2023', 'https://blogs.vcu.edu/nursing/2023/07/12/beneath-these-crowded-streets/', 'University page; its photos are not for reuse without asking.'),
 'wtvr-2017-tunnels': ('WTVR CBS 6', '"Discover the long and storied history of the Capitol Square tunnel," June 8, 2017', 'https://wtvr.com/2017/06/08/capitol-square-tunnel', 'Copyright; facts only.'),
 'trc-vcu-steam': ('TRC Companies', 'VCU Adult Outpatient Pavilion project page', 'https://trccompanies.com/projects/vcu-adult-outpatient-pavilion-project', 'Contractor page; facts only.'),
 'vcu-maps-steam': ('VCU', 'VCU maps: MCV Campus Steam Plant', 'https://www.maps.vcu.edu/mcv/steamplant/index.html', 'University page.'),
 'dpu-byrd-park': ('City of Richmond DPU', 'Byrd Park Reservoir Rehabilitation Project page (rva.gov/node/5521) and news release on water returning to the west basin', 'https://www.rva.gov/node/5521', 'City pages; no license stated.'),
 'tylin-byrd-park': ('TYLin (Greeley and Hansen)', 'Byrd Park Reservoir project page', 'https://c-4310-20160525-www-tylin-com.i.icims.com/ar/node/1048', 'Firm page; facts only.'),
 'city-downtown-nodes': ('City of Richmond Planning (Richmond 300)', 'Richmond 300, Downtown Nodes', 'https://www.rva.gov/sites/default/files/2021-03/Downtown%20Nodes.pdf', 'City plan.'),
 'bizsense-2020-jw': ('Richmond BizSense', '"Bridging the gap: Richmond 300 plan envisions reconnecting Jackson Ward," July 6, 2020', 'https://richmondbizsense.com/2020/07/06/bridging-the-gap-richmond-300-plan-envisions-reconnecting-jackson-ward/', 'Copyright; facts only.'),
 'riverfront-reynolds': ('City of Richmond Planning', 'Richmond Riverfront Plan 2012, Reynolds North / Canal Walk, pp. 52-53', 'https://www.rva.gov/sites/default/files/Planning/PDFDocuments/MasterPlan/RiverfrontPlan/Plan/6_Reynolds_North_Canal_Walk.pdf', 'City plan.'),
 'tclf-ojrp': ('The Cultural Landscape Foundation', 'One James River Plaza landscape entry', 'https://www.tclf.org/landscapes/one-james-river-plaza', 'Copyright TCLF; facts only.'),

}

# ---------------------------------------------------------------- geometry helpers
def load(p):
    return json.load(open(os.path.join(RES, 'data', p)))

def osm_way(wid):
    d = load('osm-below-grade-from-caches.geojson')
    for f in d['features']:
        if f['properties']['osm'] == f'way/{wid}':
            return f['geometry']
    raise KeyError(wid)

def cache_way(wid):
    for f in ('data/richmond-i195-rocketts/osm.json', 'data/richmond-downtown/osm.json'):
        for e in json.load(open(os.path.join(REPO, f)))['elements']:
            if e['type'] == 'way' and e['id'] == wid:
                cs = [[round(q['lon'], 7), round(q['lat'], 7)] for q in e['geometry']]
                return {'type': 'Polygon', 'coordinates': [cs]} if cs[0] == cs[-1] else {'type': 'LineString', 'coordinates': cs}
    raise KeyError(wid)

def downtown(fid, key):
    d = json.load(open(os.path.join(REPO, 'history', 'richmond-downtown.json')))
    for f in d['features']:
        if f['id'] == fid:
            return f[key]
    raise KeyError(fid)

def pt(lon, lat):
    return {'type': 'Point', 'coordinates': [lon, lat]}

tun = load('city-tunnel-cso4-5-centerline.geojson')
hm_lines = [f['geometry']['coordinates'] for f in tun['features']]
streams = load('city-stream-lines-shockoe-cannons-gillies-almond.geojson')
shockoe_open = [f['geometry']['coordinates'] for f in streams['features'] if f['properties']['StreamName'] == 'Shockoe Creek']
cannons = [f['geometry']['coordinates'] for f in streams['features'] if f['properties']['StreamName'] == "Cannon's Branch"]
shbg = load('city-shockoe-hill-burying-ground-district.geojson')['features'][0]['geometry']

def c(conf_loc, conf_depth, conf_dim):
    return {'location': conf_loc, 'depth': conf_depth, 'dimensions': conf_dim}

def ref(src, where, quote):
    return {'source': src, 'where': where, 'quote_or_figure': quote}

F = []
def add(**k):
    k.setdefault('sensitive', False)
    k.setdefault('pictures', [])
    F.append(k)

# ---------------------------------------------------------------- features
add(id='hampton-mccloy-tunnel', name='Hampton/McCloy CSO storage tunnel', kind='storage tunnel (combined sewer)',
 description='A deep storage tunnel that holds combined sewage and stormwater from the Hampton and McCloy outfalls during storms and drains it to the treatment plant afterward. It runs under the riverside between the Hampton Street area and a shaft site off Douglasdale Road (Randolph/Maymont edge). The City publishes its centerline on its open ArcGIS org.',
 dates={'built': 'completed 2003 per a secondary source; the 2024 Final Plan places it in the 2000s phase', 'covered': None, 'altered': 'sediment cleaning procured 2024-2025', 'abandoned': None, 'rediscovered': None},
 geometry={'type': 'MultiLineString', 'coordinates': hm_lines}, geometry_source=[ref('city-tunnel-layer', 'layer CSO4-5, entities "TUN-CL"', 'three polylines/arcs, total about 1,906 m (6,252 ft) as drawn')],
 size={'length': {'value': '5,400 ft', 'm': m(5400), 'refs': [ref('dpu-final-plan-2024', 'Section 4 text box beside Figure 4-x, PDF text line ~1533', '"5,400-ft long and has a 14-foot diameter (7.2 MG of storage)"')]},
       'diameter': {'value': '14 ft', 'm': m(14), 'refs': [ref('dpu-final-plan-2024', 'same', '14-foot diameter'), ref('dpu-ga-2022', 'Figure 6 caption', "Richmond's 14-ft Diameter Hampton-McCloy Tunnel")]},
       'volume': {'value': '7.2 million gallons', 'refs': [ref('dpu-integrated-2025', 'Section 3.2.1, p. 3-2', '"comprises a 7.2 MG retention tunnel"; serves about 1,012 acres')]},
       'depth_below_grade': None, 'invert': None, 'shape': 'circular', 'material': 'not given'},
 now='Invisible from the surface along its line; its end structures are City utility sites. Two published lengths disagree with the drawn centerline (5,400 ft City; 5,900 ft in a 2004 article abstract; about 6,250 ft as drawn in the City layer).',
 visible_from_public='no (the line); fenced utility structures only',
 confidence=c('measured (City CAD centerline; how it was surveyed is not stated)', 'unknown', 'measured (City figures)'),
 sources=['dpu-final-plan-2024', 'dpu-integrated-2025', 'dpu-ga-2022', 'city-tunnel-layer', 'structurae-hm', 'virginiaplaces-cso'],
 open_questions=[{'q': 'Depth and invert elevations; which way it slopes; shaft depths.', 'record': 'Contract drawings and the technical specifications attached to the 2024-25 "Shockoe Retention Facility and Hampton-McCloy Tunnel Sediment Cleaning" bid (City of Richmond Procurement / DPU)'},
                 {'q': 'Why 5,400 vs 5,900 vs about 6,250 ft.', 'record': 'Same drawings; the 2004 journal article behind the Structurae abstract'}],
 sensitive=True, sensitive_why='Live utility. Only the centerline the City publishes is kept; shaft and structure entities in the same layer were deliberately left out.')

add(id='shockoe-retention-basin', name='Shockoe Retention Basin (SRB)', kind='covered storage basin (combined sewer)',
 description='A roofed concrete basin on Chapel Island, just below the old mouth of Shockoe Creek, that stores the first flush of combined sewage from the Shockoe Arch and Box sewers until the treatment plant can take it. Its flat roof is the large pale rectangle seen from Church Hill and Libby Hill.',
 dates={'built': '1980s (placed into service in the mid-1980s per a WEF abstract; a 2011 trail marker says completed 1979; a secondary source says 1983)', 'covered': 'roofed from the start (Riverfront Plan describes its roof)', 'altered': 'sludge removal; 2025 gate and trash-rake work; expansion and a high-rate disinfection facility planned', 'abandoned': None, 'rediscovered': None},
 geometry=pt(-77.4235, 37.5282), geometry_source=[ref('riverfront-plan-2012', 'p. 79 plan', 'center of Chapel Island; point placed by eye between the Dock and the river, NOT traced')],
 size={'volume': {'value': '35 million gallons, plus about 15 MG in-line in diversion structures and the arch and box sewers', 'refs': [ref('dpu-integrated-2025', 'Section 3.2.1, p. 3-2', '"a 35-million-gallon (MG) retention basin with upstream in-line storage of approximately 15 MG"')]},
       'area': {'value': 'greater than 5.5 acres (roof), 7 to 8 acres if expanded', 'm2': round(5.5 * 4046.86), 'refs': [ref('riverfront-plan-2012', 'p. 79 and p. 81', '"a greater than 5.5-acre Shockoe Combined Sewer Retention Basin"; "the 5.5-acre and eventually 7 to 8-acre rooftop"')]},
       'depth_below_grade': {'value': 'about 19 ft average if 35 MG filled 5.5 acres (calculation, not a published figure)', 'm': m(19.5), 'refs': [ref('dpu-integrated-2025', 'calc', '35 MG = 4.68 million cu ft; / 239,580 sq ft = 19.5 ft')]},
       'invert': None, 'shape': 'rectangular basin', 'material': 'concrete (not stated in an opened source)'},
 now='Roof visible from public ground (Libby Hill, the Capital Trail, Great Shiplock Park). Interior not public.',
 visible_from_public='roof only',
 confidence=c('guessed (point only)', 'inferred (volume / area)', 'measured (City figures)'),
 sources=['dpu-integrated-2025', 'dpu-final-plan-2024', 'riverfront-plan-2012', 'hmdb-chapel', 'accesswater-srb', 'dpu-slides-2022', 'floods-research'],
 open_questions=[{'q': 'Outline, floor elevation and wall height; 35 vs 50 MG (the City itself has used both: 50 MG in its January 2022 slides, 35 MG in 2024-25 reports).', 'record': 'DPU record drawings of the SRB; the Final Plan report Section 4 alternatives (HRD in SRB) design memo'},
                 {'q': 'Built 1979 or mid-1980s.', 'record': 'City Council ordinances and DPU construction records, 1977-1985'}],
 sensitive=True, sensitive_why='Live utility, continuously staffed. Outline only, if traced from public imagery/plan; nothing about its access.')

add(id='shockoe-arch-and-box', name='Shockoe Creek arch and box sewers (buried Shockoe Creek)', kind='buried stream / trunk sewer',
 description="Shockoe Creek, which once ran open down the valley between Shockoe Hill and Church Hill, was put into large underground conduits in the early twentieth century. Today two parallel conduits carry it to the river at the foot of the valley: the Shockoe Arch Sewer (a pressure conduit) and the Shockoe Box Sewer. In dry weather the flow is diverted to the 96-inch Shockoe Creek Interceptor and the treatment plant; in rain it goes to the retention basin and, when that is full, to outfall 006, the city's largest. The City's own stream layer stops the open creek near Hospital Street, where the conduit begins.",
 dates={'built': 'sources disagree: "constructed in 1917" (NR 2022); work Sept. 4, 1923 to Aug. 14, 1928 (Richmond magazine 2013); a "major Shockoe Creek Sewer system" completed while Saville was Director of Public Works, 1921-1925 (HAER VA-67); 1926-27 for the Arch per a 2009 lawsuit (floods research)', 'covered': 'see built; an 1877 culvert covered part of the lower creek (repo history file)', 'altered': 'crest gates and emergency gate rebuilt 2025', 'abandoned': None, 'rediscovered': None},
 geometry={'type': 'MultiLineString', 'coordinates': [downtown('shockoe-creek', 'line'), [[-77.4246535, 37.5536486], downtown('shockoe-creek', 'line')[0]]]},
 geometry_source=[ref('hd-richmond-downtown', 'feature shockoe-creek', 'course of the open creek, Broad St to the Dock, midway between 15th and 16th Streets (approximate) - the conduits are assumed to follow it'),
                  ref('city-streams', 'StreamName "Shockoe Creek", downstream end', 'open stream ends at -77.42465, 37.55365; joined to the Broad St end by a straight GUESSED line')],
 size={'section': {'value': 'Box 17 ft x 12 ft (secondary, unconfirmed)', 'm': f'{m(17)} x {m(12)}', 'refs': [ref('virginiaplaces-cso', 'lead only', '"a 17-foot by 12-foot concrete sewer known as the Shockoe Box"')]},
       'in_line_storage': {'value': 'about 15 MG together with diversion structures', 'refs': [ref('dpu-integrated-2025', '3.2.1', 'upstream in-line storage of approximately 15 MG')]},
       'interceptor': {'value': '96-inch Shockoe interceptor; 2,700 ft of it lies below the lowest overflow elevation', 'm': m(8), 'refs': [ref('dpu-integrated-2025', 'Table 3-4', 'Shockoe 96 in, 2,700 ft, 1.02 MG')]},
       'flood_1pct_main_st': {'value': '1% annual chance flood about 25 ft NAVD near Main and Franklin Streets; overland bed about 18-20 ft there', 'm': f'{m(25)}; {m(18)}-{m(20)}', 'refs': [ref('fema-fis-2025', 'profile 37P, 700-1,500 ft above the Kanawha Canal confluence', 'read from the chart; overland path, not the conduit')]},
       'depth_below_grade': None, 'invert': None, 'shape': 'arch and box', 'material': 'concrete (box), not stated for the arch'},
 now='Under Shockoe Valley: rail yards, I-95/I-64, Main Street Station, the 17th Street Market. Square drains on the valley floor are the only surface sign. Over its lower course the ground was raised many feet by fill (see shockoe-valley-fill).',
 visible_from_public='no; outfall structures at the river are visible from the Capital Trail',
 confidence=c('guessed (follows the old creek; no published plan opened)', 'unknown', 'guessed (secondary)'),
 sources=['nr-shbg-2022', 'richmond-mag-2013', 'haer-va67', 'hmdb-water-quality', 'dpu-integrated-2025', 'floods-research', 'fema-fis-2025', 'city-streams', 'hd-richmond-downtown', 'virginiaplaces-cso'],
 open_questions=[{'q': 'True alignment, section and invert of the Arch and the Box. (Checked Dec. 4: the FIS profiles 37P-40P do NOT give them. Their stream bed follows the overland flow path at street level: about 20 ft NAVD at Main St against 18.8 ft lidar ground at Main and 17th, about 19 ft at Franklin against 21.8 ft. FEMA says flooding was mapped along overland flow reaches.)', 'record': 'The SWMM model input files for the 2021 Shockoe study, which the FIS calls "archived project documentation" (FEMA Engineering Library / Region 3; City DPU); City Sewer Atlas sheets held by DPU'},
                 {'q': 'Which year: 1917, 1921-25, or 1923-28.', 'record': 'Annual Reports of the Richmond Department of Public Works 1915-1929 (Library of Virginia); Engineering News-Record 1917 article with the photograph (HathiTrust refused this session)'}],
 sensitive=True, sensitive_why='Live combined sewer; only alignment at street scale is recorded.')

add(id='bacons-quarter-and-cannons', name="Bacon's Quarter Branch and Cannon's Branch in sewers", kind='buried stream',
 description="Bacon's Quarter Branch, the main tributary of Shockoe Creek, runs along the valley under the Fifth Street Viaduct and the Seaboard tracks. It was put into a sewer as part of the same Shockoe Creek sewer program; a culvert around 1900 rerouted it underground beside the Seaboard Air Line embankment, which itself sits on fill over part of the Shockoe Hill African Burying Ground. Cannon's Branch, further north, is still mapped by the City as open stream for part of its course.",
 dates={'built': 'about 1900 culvert (NR 2022); sewered with Shockoe Creek, 1917 per NR 2022 or early 1920s per HAER VA-67', 'covered': 'same', 'altered': None, 'abandoned': None, 'rediscovered': None},
 geometry={'type': 'MultiLineString', 'coordinates': cannons}, geometry_source=[ref('city-streams', "StreamName \"Cannon's Branch\"", 'open reaches only; the buried Bacon\'s Quarter Branch has no published line')],
 size={'depth_below_grade': None},
 now='Under the CSX/VPRA embankment, Valley Road and the I-64/I-95 ramps.', visible_from_public='no',
 confidence=c('measured for the open Cannon\'s Branch reaches only; buried course unknown', 'unknown', 'unknown'),
 sources=['haer-va67', 'nr-shbg-2022', 'city-streams', 'fema-fis-2025'],
 open_questions=[{'q': "Line and size of the Bacon's Quarter Branch conduit.", 'record': 'FEMA FIS 2025 SWMM (Bacons Quarter / Cannon Creek branch, PDF p. 56); DPU sewer atlas'}])

add(id='shockoe-valley-fill', name='Fill over Shockoe Bottom (the raised valley floor)', kind='buried ground surface',
 description="The floor of Shockoe Valley near Broad and 15th Streets is far higher than it was in 1800. The state's historic-resources agency found about 8 to 10 feet of fill laid down since the mid-1800s, then another 7 to 10 feet placed for I-95, over the area where it locates the Burial Ground for Negroes. Two blocks south, archaeologists reached the Lumpkin's Jail complex under 8 to 15 feet of fill. This is the reverse of Jackson Ward's trench, already researched.",
 dates={'built': 'fill from the mid-1800s; I-95 (Richmond-Petersburg Turnpike) fill 1950s', 'covered': 'same', 'altered': None, 'abandoned': None, 'rediscovered': 'test excavations 2005-2008'},
 geometry=pt(-77.4287, 37.5371), geometry_source=[ref('dhr-bgn-report', 'p. 1', 'point placed by eye at Broad and 15th; GUESSED')],
 size={'fill_19th_c': {'value': '8 to 10 ft', 'm': f'{m(8)} to {m(10)}', 'refs': [ref('dhr-bgn-report', 'p. 1', '"an area already covered with 8-10 feet of fill deposited since the middle 19th century"')]},
       'fill_I95': {'value': '7 to 10 ft', 'm': f'{m(7)} to {m(10)}', 'refs': [ref('dhr-bgn-report', 'p. 1', '"I-95 which deposited between 7-10 feet of fill"')]},
       'fill_at_lumpkin': {'value': '8 to 15 ft; jail remains nearly 15 ft below the modern surface', 'm': f'{m(8)} to {m(15)}', 'refs': [ref('jria-lumpkin', 'abstract', '"at a depth of nearly 15 feet below the modern ground surface"; JRIA page: "buried beneath 8-15 feet of fill material"')]}},
 now='Interstate, parking lots, the African Burial Ground memorial site, Main Street Station.', visible_from_public='The level difference can be read at the Lumpkin\'s Jail site and in the valley\'s street grades.',
 confidence=c('guessed (no outline)', 'measured at points (archaeology, soil borings cited by DHR)', 'n/a'),
 sources=['dhr-bgn-report', 'jria-lumpkin'],
 open_questions=[{'q': 'A fill-thickness surface for the whole Bottom.', 'record': 'VDOT and City soil-boring logs (DHR used them; held in DHR archives, open to inspection); Schnabel geotechnical work for the Shockoe Project (City, 2023-24)'}],
 sensitive=True, sensitive_why='Overlaps burial grounds and slave-trade sites; see for-chris.md.')

add(id='burial-ground-for-negroes', name='Burial Ground for Negroes / First Municipal African Cemetery (Shockoe Bottom)', kind='burial ground (buried)',
 description="Richmond's first city burial ground for enslaved and free Black people, in use from about 1750 (DHR) or 1799 (DHR marker, the date the city acquired the land) until 1816, and also the site of the city gallows, where men executed after Gabriel's planned rebellion of 1800 were buried. Frequent flooding disturbed burials, and free Black Richmonders petitioned for a new ground, which the city opened on Shockoe Hill in 1816. By the 1950s much of the old ground lay under I-95 and parking lots. Descendant and community advocates led its reclamation from the early 2000s; it is now memorialized.",
 dates={'built': 'about 1750 (DHR report) or 1799 (DHR marker 2024)', 'covered': 'fill from the mid-1800s; I-95 in the 1950s', 'altered': 'parking lot; memorial', 'abandoned': '1816', 'rediscovered': 'campaign from the early 2000s; DHR validation about 2008'},
 geometry=pt(-77.4283, 37.5374), geometry_source=[ref('dhr-bgn-report', 'p. 1', 'DHR places the ground under the northbound and southbound I-95 lanes; point by eye; NO boundary was ever recorded')],
 size={'depth_below_grade': {'value': 'under 15 to 20 ft of fill (8-10 ft historic plus 7-10 ft I-95), if intact', 'm': f'{m(15)} to {m(20)}', 'refs': [ref('dhr-bgn-report', 'p. 1', 'fill figures as quoted under shockoe-valley-fill')]}},
 now='Memorial ground beside I-95 at Broad Street; part under the interstate.', visible_from_public='the memorial is public',
 confidence=c('guessed (no recorded boundary)', 'inferred', 'n/a'),
 sources=['dhr-bgn-report', 'dhr-marker-2024'],
 open_questions=[{'q': 'Any boundary; whether graves survive under the interstate.', 'record': 'DHR archives (the maps and borings cited in its report); the Shockoe Project archaeology by JRIA for the City'}],
 sensitive=True, sensitive_why='Human burials of enslaved and free Black people; descendant community. Needs Chris\'s judgment on whether and how it appears.')

add(id='shockoe-hill-african-burying-ground', name='Shockoe Hill African Burying Ground and Shockoe Hill Burying Ground Historic District', kind='burial ground (partly buried under fill, rail and road)',
 description="The city's main burying ground for enslaved and free people of color from 1816 to 1879. Documentary research counts more than 22,000 burials. It grew from two acres at Fifth and Hospital Streets east to Shockoe Creek and north to Bacon's Quarter Branch. The Seaboard Air Line embankment (1900) and a culvert for Bacon's Quarter Branch were built through it; the railway and part of Seventh Street stand on fill over it, and burials may survive beneath the berm. An abandoned service station stands in the oldest part. The district (43 acres) also holds the Hebrew and Shockoe Hill cemeteries, the City Hospital and Colored Almshouse site, and the City Powder Magazine site.",
 dates={'built': '1816', 'covered': 'rail embankment and culvert about 1900; I-64/I-95 bridges 1950s-60s', 'altered': 'gas station about 1960', 'abandoned': '1879 (closed to burials)', 'rediscovered': 'NR listing 2022; city ordinance 2024 redesignating 1305 N. 5th St as a cemetery'},
 geometry=shbg, geometry_source=[ref('city-shbg-layer', 'polygon', 'district boundary as the City publishes it (2022); part of the burying ground lies OUTSIDE it')],
 size={'burials': {'value': 'more than 22,000', 'refs': [ref('nr-shbg-2022', 'Section 7', '"more than 22,000 African American men, women, and children were buried here"')]},
       'area': {'value': 'district 43 acres; original core 2 acres', 'refs': [ref('nr-shbg-2022', 'Section 7', '"occupies 43 acres"; "encompassed two acres"')]}},
 now='Hospital Street, Fifth Street, CSX/VPRA tracks on a berm, I-64 bridges, the vacant station lot.', visible_from_public='yes, the ground surface',
 confidence=c('measured (City polygon of the district)', 'unknown', 'measured (counts from documents)'),
 sources=['nr-shbg-2022', 'city-shbg-layer'],
 open_questions=[{'q': 'Extent outside the district under the railway berm.', 'record': 'Future archaeology; the 1848-1905 city maps listed in the NR bibliography (Library of Virginia, City Engineer records)'}],
 sensitive=True, sensitive_why='Burials of enslaved and free Black people; descendant community and Friends groups. Chris decides.')

add(id='city-powder-magazine-site', name='City Powder Magazine site (Shockoe Hill)', kind='buried site (Civil War-era magazine)',
 description='South of Hospital Street lie the archaeological remains of the city powder magazine, which exploded in 1865; the gully south of it was later partly filled. The NR nomination says remains may survive at depth under later fill. Over one hundred burials of the African Burying Ground were reportedly disturbed by commercial magazines built nearby after the war.',
 dates={'built': 'early 19th century', 'covered': 'filled after the 1865 explosion', 'altered': None, 'abandoned': '1865', 'rediscovered': 'NR 2022 (untested)'},
 geometry=None, geometry_source=[], size={'depth_below_grade': {'value': '"at depth below subsequent urban fill" (no number)', 'refs': [ref('nr-shbg-2022', 'Section 7, DHR 44HE1228', '"may survive at depth below subsequent urban fill"')]}},
 now='Under 501 Hospital Street and a partly filled gully.', visible_from_public='no',
 confidence=c('unknown (inside the district polygon)', 'unknown', 'unknown'), sources=['nr-shbg-2022'],
 open_questions=[{'q': 'Exact location and depth.', 'record': 'DHR site file 44HE1228 (VCRIS, restricted for archaeology)'}],
 sensitive=True, sensitive_why='Archaeological site with restricted location; adjacent to burials.')

add(id='east-marshall-street-well', name='East Marshall Street Well', kind='buried well with human remains',
 description="In April 1994, excavation for VCU's Kontos Medical Sciences Building uncovered a mid-19th-century well holding the remains of more than 50 people, at least 44 adults and 9 children, mostly African and African American, whose bodies had been used in medical teaching at the college that became the Medical College of Virginia and then discarded. Construction workers dug the feature by backhoe; remains went to the Smithsonian and artifacts to DHR. The descendant-community Family Representative Council says more remains are likely still beneath the building in the unexcavated part of the well. VCU's project, guided by the Council, is working toward memorialization and reburial; a memorial interment of about 2,700 square feet is planned in the plaza between the Kontos and Egyptian Buildings.",
 dates={'built': 'mid-19th century', 'covered': 'unknown; the site lay under East Marshall Street', 'altered': '1994 construction', 'abandoned': None, 'rediscovered': 'April 1994'},
 geometry=pt(-77.4299, 37.5394), geometry_source=[ref('osm', 'way 224530983 (Kontos Medical Sciences Building) centroid', 'the well is said to be beneath the building; exact spot not published; GUESSED')],
 size={'depth_below_grade': {'value': 'found 25 ft below East Marshall Street; dug to 30 ft; about 10 ft left unexcavated', 'm': f'{m(25)}; {m(30)}; {m(10)}', 'refs': [ref('emsw-vcu', 'About', '"25 feet below East Marshall Street"'), ref('emsw-frc-2018', 'p. 6', '"dug the well feature by backhoe to a depth of 30 feet"; "estimated ten-foot unexcavated portion"')]},
       'people': {'value': 'over 50 individuals: at least 44 adults and 9 children', 'refs': [ref('emsw-frc-2018', 'p. 6', 'as quoted')]}},
 now='Under or beside the Kontos Building, 1200 E. Marshall St.; panels inside the building since 2021.', visible_from_public='panels; planned memorial',
 confidence=c('guessed', 'measured (reported)', 'n/a'), sources=['emsw-vcu', 'emsw-frc-2018', 'emsw-memorial', 'osm'],
 open_questions=[{'q': 'Exact location of the well relative to the building footprint.', 'record': 'VCU construction records and the 1994 recovery notes (VCU; Smithsonian NMNH)'}],
 sensitive=True, sensitive_why='Human remains of people taken for dissection; descendant council speaks for them. Chris decides; follow the FRC\'s language.')

add(id='lumpkins-jail-site', name="Lumpkin's Jail site (Devil's Half Acre)", kind='buried archaeological site',
 description="Robert Lumpkin's slave-trading complex in Shockoe Bottom, used as a jail for enslaved people awaiting sale until 1865. Archaeologists found it in 2006-2008 under a parking lot beside I-95, with the jail building's remains nearly 15 feet below today's ground; the excavation was reburied. A memorial and interpretive site are planned by the City.",
 dates={'built': '1830s-1840s', 'covered': 'razed 1870s-80s, then filled', 'altered': 'western part destroyed by I-95 (1950s)', 'abandoned': '1865 as a jail', 'rediscovered': '2006-2008 (reburied)'},
 geometry=pt(-77.42853, 37.53660), geometry_source=[ref('jria-lumpkin', 'marker location', 'N 37 32.196, W 77 25.712 (marker coordinates); GUESSED for the jail')],
 size={'depth_below_grade': {'value': 'nearly 15 ft (jail); complex under 8 to 15 ft of fill', 'm': f'{m(15)}; {m(8)} to {m(15)}', 'refs': [ref('jria-lumpkin', 'abstract; JRIA page', 'as quoted under shockoe-valley-fill')]}},
 now='Parking lot and green; I-95 on the west.', visible_from_public='site is public',
 confidence=c('guessed', 'measured (archaeology)', 'unknown'), sources=['jria-lumpkin'],
 open_questions=[{'q': 'Plan of the excavated features with elevations.', 'record': 'JRIA data recovery report vols. 1-2 (DHR; the PDF timed out from here twice)'}],
 sensitive=True, sensitive_why='Site of the domestic slave trade; descendant interest. Ties to the board item story-slave-trade.')

add(id='church-hill-tunnel', name='Church Hill Tunnel', kind='railroad tunnel (collapsed, sealed)',
 description="The Chesapeake and Ohio dug this single-track tunnel under Church Hill in 1872-73 to carry its line from Shockoe Valley to the river docks. It was little used after a river viaduct opened around 1901. During repairs on October 2, 1925, the western end caved in on a work train; engineer Tom Mason and fireman Benjamin Mosby died, and at least two laborers, probably Black day laborers named in news accounts as Richard Lewis and H. Smith, were never recovered. The C&O filled the tunnel with sand and sealed both ends in 1926; locomotive 231 and its flatcars remain inside. A 2006 attempt to reach the train was stopped.",
 dates={'built': '1872-1873 (ground broken Feb. 1, 1872)', 'covered': None, 'altered': 'east end extended 241 ft in 1913 for Grace Street (lead, virginiaplaces)', 'abandoned': 'collapse Oct. 2, 1925; sealed 1926', 'rediscovered': '2006 recovery attempt halted'},
 geometry=osm_way(6036486), geometry_source=[ref('osm', 'way 6036486', '5 vertices; portals 37.53614,-77.42325 (west) and 37.52719,-77.41489 (east); straight segments between, so the curve is approximate')],
 size={'length': {'value': 'about 3,927 to 4,000 ft; 4,077 ft along the OSM line', 'm': '1,197 to 1,219; 1,243 (OSM)', 'refs': [ref('richmonder-2025', '', '"4,000 feet"'), ref('virginiaplaces-cht', 'lead', '3,927 feet'), ref('osm', 'computed', '1,243 m')]},
       'cover_over_tunnel': {'value': 'ground rises to about 51 m NAVD88 over the middle against about 24 and 26 m at the portals: roughly 25 m (82 ft) of hill above the portal line at its highest; NOT a depth to the crown', 'refs': [ref('3dep', 'profile in casestudy/2026-12-03-03-feature-research/church-hill-tunnel-ground-profile.json', 'computed with Claude in code')]},
       'engine_position': {'value': 'about 75 ft from the 18th Street (west) entrance', 'm': m(75), 'refs': [ref('planet-1925', 'p. 1', '"The engine was located about 75 feet from the 18th Street entrance."')]},
       'collapse': {'value': 'almost 200 ft of roof at the western end under about 70 ft of earth (lead only)', 'refs': [ref('virginiaplaces-cht', 'lead', 'needs Griggs 1976 or a 1925 paper to confirm')]},
       'section': None, 'material': 'brick-lined (lead); concrete arches added 1925 (lead)'},
 now='Both portals sealed; the west portal can be seen from public ground near 18th and Marshall; Jefferson Park and Church Hill houses above.', visible_from_public='west portal face',
 confidence=c('inferred (OSM line between known portals)', 'inferred (ground only; rail grade unknown)', 'measured for length (several sources agree within 2%)'),
 sources=['planet-1925', 'richmonder-2025', 'osm', '3dep', 'hd-richmond-downtown', 'virginiaplaces-cht', 'dhr-blue-ridge-marker', 'pbs-2026'],
 open_questions=[{'q': 'Rail grade and section; exact curve.', 'record': 'C&O engineering plans and the 1925-26 repair/sealing drawings (Chesapeake & Ohio Historical Society archives, Clifton Forge); Virginia State Corporation Commission report of October 1925 (Library of Virginia)'},
                 {'q': 'How far in the collapse began and how much was filled.', 'record': 'W. S. Griggs Jr., "The Church Hill Tunnel," Railroad History 135 (1976); Times-Dispatch and News-Leader, Oct. 3-17, 1925 (Library of Virginia, Virginia Chronicle)'}],
 sensitive=True, sensitive_why='Human remains of at least two men are presumed inside; a site of a recent illegal-access history. Nothing about access recorded.')

add(id='tidewater-connection-locks', name='Tidewater Connection Locks (James River and Kanawha Canal Locks 1-5)', kind='canal locks (partly buried, partly restored)',
 description='A flight of five granite locks, finished in 1854, that let canal boats down from the Great Basin to the Richmond Dock and the tidal river. Each lock is about 15 feet wide and 100 feet long with a lift of 13.8 feet. In 1969 parts were buried under dirt and a railroad trestle, and the Downtown Expressway was due to remove the upper three; two survive in Tidewater Connection Locks Park at 12th and Byrd Streets. HAER measured the flight in 1971 (8 sheets, including a site plan and a section-elevation).',
 dates={'built': '1850-1854', 'covered': 'partly buried by 1969; upper locks removed for the Downtown Expressway (1970s)', 'altered': 'canal towpath taken by the railroad 1880', 'abandoned': '1880', 'rediscovered': 'HAER 1969-71; park'},
 geometry=None,
 geometry_source=[ref('haer-va23', 'sheet 2 (site plan, section-elevation)', 'measured plan exists; not yet georeferenced')],
 size={'lock': {'value': 'about 15 ft wide, 100 ft long, lift 13.8 ft each (5 x 13.8 = 69 ft total)', 'm': f'{m(15)} x {m(100)}, lift {m(13.8)}', 'refs': [ref('haer-va23', 'data pages p. 4-5', '"each lock is approximately fifteen feet wide and one hundred feet long"; "a lift of 13.8 feet at each of the five locks"')]},
       'measured_lengths': {'value': 'lock 2 100 ft 6 in; lock 3 to lock 4 354 ft 0 in; lock 4 100 ft 6 in; lock 5 148 ft 6 in (as drawn)', 'refs': [ref('haer-va23', 'sheet 2, section-elevation', 'dimension strings read from the drawing')]},
       'basin': {'value': 'turning basin about 190 x 100 ft', 'refs': [ref('haer-va23', 'data p. 4', '"approximately one hundred and ninety feet by one hundred feet"')]},
       'walls': {'value': 'granite ashlar, courses 16 in high, blocks to 79 in long; coping 12 in high, 36 in deep; wooden floor planking on sills', 'refs': [ref('haer-va23', 'data p. 4', 'as quoted')]}},
 now='Two locks in the park; the rest under the expressway and later buildings.', visible_from_public='yes (park)',
 confidence=c('measured (HAER plan, once georeferenced)', 'measured (lift)', 'measured'),
 sources=['haer-va23', 'hmdb-lock-plaza'],
 open_questions=[{'q': 'Floor elevations on a datum.', 'record': 'HAER field records (FN) at the Library of Congress; Reynolds Metals 1971 survey notes'}],
 pictures=[{'what': 'HAER VA-23 measured drawings, 8 sheets', 'url': 'https://www.loc.gov/item/va0894/', 'rights': 'public domain; credit "Historic American Engineering Record, HAER VA-23"'}])

add(id='great-turning-basin', name='Great Turning Basin, James River and Kanawha Canal', kind='filled canal basin',
 description="The canal's harbor below Shockoe Hill, three blocks long between Cary and Canal Streets from 8th to 11th/12th Streets, opened about 1800 and was filled by the railroads in stages, completely by the 1920s. Building the James Center in 1983-85 exposed it, and canal-history volunteers recovered batteaux and canal boats from its silt.",
 dates={'built': 'about 1800', 'covered': 'half by the 1880s, all by the 1920s', 'altered': 'rail yards', 'abandoned': '1880s', 'rediscovered': '1983-1985 James Center excavation'},
 geometry={'type': 'Polygon', 'coordinates': [downtown('great-basin', 'ring') + [downtown('great-basin', 'ring')[0]]]},
 geometry_source=[ref('hd-richmond-downtown', 'great-basin', '4-corner outline, approximate, from the 1886 Sanborn and markers')],
 size={'depth_below_grade': None, 'area': {'value': 'three blocks by one', 'refs': [ref('hmdb-lock-plaza', '', '"three blocks long, from what is now 8th Street to 11t[h]"')]}},
 now='James Center towers, Omni hotel, parking deck; plaza outline of a lock.', visible_from_public='no',
 confidence=c('inferred', 'unknown', 'inferred'), sources=['hd-richmond-downtown', 'hmdb-lock-plaza', 'haer-va23'],
 open_questions=[{'q': 'Floor depth and the boats\' find depth.', 'record': 'Records of the 1983-85 dig (Virginia Canals and Navigations Society; DHR site file); James Center foundation drawings'}])

add(id='great-ship-lock-and-dock', name='Great Ship Lock and the Richmond Dock', kind='canal / ship lock (open)',
 description='The granite ship lock of 1854 that lifted ocean-going vessels into the Richmond Dock, a ship canal from Rocketts west to 14th Street. Open and visible today; included as the downstream end of the buried canal system.',
 dates={'built': '1816 (first), 1850-54 (present lock)', 'covered': None, 'altered': None, 'abandoned': None, 'rediscovered': None},
 geometry=None, geometry_source=[],
 size={'vessels': {'value': 'ships to 180 ft long, 35 ft wide', 'refs': [ref('hmdb-great-ship-lock', '', '"as large as 180 feet long by 35 feet wide"')]}},
 now='Great Shiplock Park.', visible_from_public='yes', confidence=c('measured (OSM)', 'unknown', 'measured (marker, secondary)'), sources=['hmdb-great-ship-lock', 'riverfront-plan-2012'],
 open_questions=[{'q': 'Lock chamber dimensions and floor.', 'record': 'James River and Kanawha Company reports 1854 (Library of Virginia)'}])

add(id='federal-reserve-bank', name='Federal Reserve Bank of Richmond, 701 E. Byrd St.', kind='building with deep basement',
 description="The Bank's own annual reports describe the building as a 26-story tower with a below-grade garage and three more levels below grade. Excavating for it removed about 320,000 cubic yards of earth and 20,000 cubic yards of granite, leaving a four-acre hole 40 to 50 feet deep; the concrete for the three below-grade levels and garage took about 53,000 cubic yards. The reports name vault doors among the interior work. That is as far as the published record goes.",
 dates={'built': 'ground broken April 18, 1975; topped out Oct. 29, 1976; occupied 1978', 'covered': None, 'altered': None, 'abandoned': None, 'rediscovered': None},
 geometry=pt(-77.4402, 37.5367), geometry_source=[ref('osm', 'by eye from Federal Reserve Parking Deck way 225274677', 'tower footprint not in the cache; GUESSED point')],
 size={'levels_below': {'value': 'a below-grade garage and three additional levels below grade', 'refs': [ref('frb-ar-1975', 'p. 17-18', '"a 26-story tower, a below-grade garage, and three additional levels below grade"'), ref('frb-ar-1976', 'p. 20', '"Concrete work for the three below-grade levels and garage ... 53,000 cubic yards"')]},
       'excavation': {'value': 'four-acre hole, 40 to 50 ft deep; 320,000 cu yd earth and 20,000 cu yd granite', 'm': f'{m(40)} to {m(50)} deep; about 16,200 m2', 'refs': [ref('frb-ar-1975', 'p. 18', '"left a four-acre hole, 40 to 50 feet deep"')]},
       'gross_area': {'value': '1,046,000 gross sq ft (whole project)', 'refs': [ref('frb-ar-1975', 'p. 17', '"a total project size of 1,046,000 gross square feet"')]}},
 now='Bank headquarters; plaza and parking deck.', visible_from_public='exterior only',
 confidence=c('guessed (point)', 'measured (excavation depth range)', 'measured (Bank figures)'),
 sources=['frb-ar-1975', 'frb-ar-1976', 'frb-ar-1977'],
 open_questions=[{'q': 'How the four-acre hole relates to the tower and plaza footprint.', 'record': 'The Bank\'s own published histories; Yamasaki office drawings (Minoru Yamasaki Associates papers, Archives of American Art / Cranbrook) - outline only, nothing inside'}],
 sensitive=True, sensitive_why='Secured federal facility. Record only what the Bank published (done); no layout, no inference about the vault.')

add(id='capitol-extension', name='Virginia State Capitol underground extension and the General Assembly Building tunnel', kind='below-grade public building and tunnels',
 description="Between 2004 and 2007 the state built a 27,000-square-foot extension under the Capitol's south lawn, entered from Bank Street, with meeting rooms, a visitor center, cafe and support tunnels. Its builders stabilized the ground with soil columns reaching 21 feet below grade. In 2021-2023 the state dug a further tunnel, reported as about 600 feet long, from the extension to the new General Assembly Building on the northwest corner of Capitol Square; the building also connects by tunnel to the parking deck at Broad and Ninth.",
 dates={'built': 'excavation began Oct. 2004; reopened May 1, 2007; GAB tunnel dug from 2021, opening before the 2024 session', 'covered': None, 'altered': '2022 roofing/waterproofing', 'abandoned': None, 'rediscovered': None},
 geometry=pt(-77.4335, 37.5381), geometry_source=[ref('osm', 'south of the Capitol (way 45088494)', 'point by eye on the south lawn; GUESSED')],
 size={'area': {'value': '27,000 sq ft', 'm2': round(27000 * 0.0929), 'refs': [ref('vacapitol-tour', 'Bank Street Entrance', '"a 27,000-square-foot underground extension"')]},
       'ground_treatment_depth': {'value': 'soil columns to 21 ft below grade', 'm': m(21), 'refs': [ref('archrecord-2007', 'p. 3', '"columns of stable, solidified soil extending 21 feet below grade"')]},
       'gab_tunnel_length': {'value': 'about 600 ft (news, citing the Times-Dispatch)', 'm': m(600), 'refs': [ref('axios-2023', '', '"a 600-foot-long tunnel"')]}},
 now='Public visitor entrance on Bank Street.', visible_from_public='entrance and interior are public',
 confidence=c('guessed', 'inferred (soil columns are not the floor depth)', 'measured (state) / secondary (tunnel length)'),
 sources=['vacapitol-tour', 'vga-architecture', 'archrecord-2007', 'vga-gab-2023', 'vga-closure-2022', 'axios-2023'],
 open_questions=[{'q': 'Floor level and plan outline of the extension.', 'record': 'DGS published project summaries; architect Hartman-Cox / Commonwealth Architects publications'}],
 sensitive=True, sensitive_why='Seat of government with police security; only public-facing facts kept, no tunnel routes.')

add(id='kanawha-plaza-deck', name='Kanawha Plaza deck over the Downtown Expressway', kind='plaza built over a highway trench',
 description='Planned in 1972 and built with the Downtown Expressway (opened 1976), the plaza\'s middle rests on a roof deck spanning the expressway, which runs here in the old canal corridor. OSM maps the covered expressway as tunnel ways at layer -1.',
 dates={'built': 'conceived 1972; expressway opened 1976', 'covered': '1970s', 'altered': 'renovated 2015-', 'abandoned': None, 'rediscovered': None},
 geometry={'type': 'MultiLineString', 'coordinates': [osm_way(w)['coordinates'] for w in (37961317, 37961320, 185937427, 185937434)]},
 geometry_source=[ref('osm', 'ways 37961317, 37961320, 185937427, 185937434 (Downtown Expressway, tunnel=yes, layer=-1)', 'covered sections')],
 size={'depth_below_grade': None}, now='Park over traffic.', visible_from_public='yes',
 confidence=c('measured (OSM)', 'unknown', 'unknown'), sources=['tclf-kanawha', 'osm'],
 open_questions=[{'q': 'Deck span and clearance.', 'record': 'Richmond Metropolitan Authority (RMA/RMTA) as-built plans; VDOT bridge inventory'}])

add(id='brewery-cellars-rocketts', name='James River Steam Brewery Cellars ("beer caves"), Rocketts', kind='brewery cellars (vaulted tunnels in a hill)',
 description="The brick-vaulted fermentation and storage cellars of D. G. Yuengling Jr.'s James River Steam Brewery (1866-1879), cut into the hill above the river just east of the city line in Henrico County. The five-story brewery burned in 1891; the cellars survive behind a granite facade. Four vaulted tunnels run 45 to 95 feet; the largest is 146 feet long and 10 to 17 feet wide, and a vented tunnel extends another 84 feet.",
 dates={'built': '1866', 'covered': None, 'altered': 'brewery building burned 1891', 'abandoned': '1879 (brewery); vacant since 1891', 'rediscovered': 'NR 2014'},
 geometry=pt(-77.416092, 37.516376), geometry_source=[ref('nr-brewery-2013', 'Section 10', 'Latitude 37.516376, Longitude -77.416092')],
 size={'tunnels': {'value': 'four vaulted tunnels 45 to 95 ft; largest 146 ft long, 10 to 17 ft wide; vented tunnel extends 84 ft', 'm': f'{m(45)}-{m(95)}; {m(146)} x {m(10)}-{m(17)}; {m(84)}', 'refs': [ref('nr-brewery-2013', 'Section 7 pp. 4-5', '"At 146 feet long and 10-17 feet wide, the largest tunnel"; "lengths range from 45 to 95 feet long"; "extends another 84 feet"')]},
       'material': 'granite block walls, brick piers (2 x 3 ft) and brick vaults'},
 now='Fenced; facade visible from the Virginia Capital Trail; owned by the Rocketts Landing developer.', visible_from_public='facade',
 confidence=c('measured (NR point)', 'unknown (in a hillside)', 'measured'), sources=['nr-brewery-2013', 'osm'],
 open_questions=[{'q': 'Plan of the vaults.', 'record': 'Sketch plan in the NR nomination figures (DHR 043-5313 file)'}],
 pictures=[{'what': 'DHR photographs on the register page', 'url': 'https://www.dhr.virginia.gov/?p=16777', 'rights': 'DHR; ask before reuse'}])

add(id='richmond-coal-basin', name='Richmond coal basin: Midlothian, Carbon Hill/Gayton, Deep Run and others', kind='coal mines (shafts, slopes, pits)',
 description="West of the city, the Triassic Richmond basin was mined for coal from the 1700s into the 1900s, in Chesterfield (Midlothian, Clover Hill) and Henrico and Goochland (Carbon Hill and Gayton, Deep Run/Springfield, Tuckahoe). Virginia Energy's abandoned-mine inventory holds 842 point features in and around the basin, many of them vertical openings. The Grove Shaft at Midlothian was sunk about 1836 to about 621 to 625 feet; Henrico shafts recorded in a compilation the state hosts run from under 150 feet to 935 feet, with slopes reaching 900 feet below the surface.",
 dates={'built': '1700s-1920s', 'covered': 'many filled, capped or grouted (Grove Shaft capped with mesh in park works)', 'altered': 'reclamation 1990 (Deep Run), 2011-12 (Midlothian park)', 'abandoned': 'mostly by the 1920s', 'rediscovered': 'state inventory about 2010-2012'},
 geometry=None, geometry_source=[ref('va-energy-aml', 'layer 1', 'summarized as counts per 0.02-degree cell in research/data/va-energy-aml-summary-grid-0.02deg.geojson; point positions NOT copied')],
 size={'grove_shaft': {'value': 'about 621-625 ft (also 622 ft)', 'm': f'{m(621)}-{m(625)}', 'refs': [ref('va-energy-grove', 'slide text', '"dug the Grove Shaft to a depth of approx. 621ft in 1836"'), ref('va-energy-chesterfield', '', '"the nearby Grove shaft, dug to a depth of 622 feet"')]},
       'henrico_shafts_examples': {'value': 'Eureka 228 ft; Edge Hill 264 ft; Sneed\'s or Deep 350 ft; Gayton 325 ft; Gayton slope 2,200 ft long to 900 ft deep; one shaft 935 ft, 10 ft diameter', 'refs': [ref('garlock-2025', 'pp. on Carbon Hill and Gayton (text lines 2870-2875, 3082, 3486, 1002)', 'figures as listed; compilation quoting earlier reports')]},
       'aml_features': {'value': '842 inventory points in the box -77.75 to -77.35, 37.35 to 37.70 (285 MO, 258 VO, 130 SP, 91 PI, others)', 'refs': [ref('va-energy-aml', 'query 2026-12-03', 'counts computed')]}},
 now='Suburbs, Mid-Lothian Mines Park, Route 288 corridor; many sites on private land.', visible_from_public='Mid-Lothian Mines Park (Grove Shaft ruins)',
 confidence=c('measured (state GPS inventory), kept only as a grid here', 'measured for a few shafts (reported)', 'mixed'),
 sources=['va-energy-aml', 'va-energy-grove', 'va-energy-chesterfield', 'garlock-2025', 'wilkes-1988'],
 open_questions=[{'q': 'Mine workings plans (galleries, slopes) to draw underground.', 'record': 'Virginia Energy AML attachments (the service notes "files may show old mine workings"); Wilkes 1988, Publication 85 (state webstore); DeBow 1860-62 maps (Library of Virginia)'}],
 sensitive=True, sensitive_why='Open vertical openings on private land are a hazard; precise points not copied. Chris decides whether to show sites at all.')

add(id='gillies-creek-culverts', name='Gillies Creek culverts and the Fulton outfalls', kind='culverted stream reaches',
 description="Gillies Creek, east of Church Hill, is mostly open but runs through culverts under rail and roads near Fulton; it receives combined sewer overflows, and the City is building a new outfall (CSO 004) into it. Included as a lower-priority buried-water item.",
 dates={'built': 'various', 'covered': None, 'altered': 'CSO 004 project 2023-2025', 'abandoned': None, 'rediscovered': None},
 geometry={'type': 'MultiLineString', 'coordinates': [osm_way(273392319)['coordinates'], osm_way(273392402)['coordinates']]},
 geometry_source=[ref('osm', 'ways 273392319, 273392402 (tunnel=culvert)', '')], size={}, now='Under rail and Williamsburg Avenue area.', visible_from_public='culvert mouths',
 confidence=c('measured (OSM)', 'unknown', 'unknown'), sources=['osm', 'city-cso-outfalls', 'fema-fis-2025'],
 open_questions=[{'q': 'Sizes.', 'record': 'VDOT/CSX culvert inventories; FEMA FIS 2025 Gillies profile 13P'}])

add(id='haxall-and-canal-culverts', name='Haxall Canal and Kanawha Canal culverts downtown', kind='canal under streets',
 description='Where today\'s streets and the railroad cross the restored canals downtown, the water runs through culverts and short tunnels mapped in OSM at layer -1. The 13th Street stone bridge of 1860 over the canal was half buried in 1969 (two of three arches), per HAER.',
 dates={'built': 'canal 1800-1854; bridge 1860', 'covered': 'buried by 1969', 'altered': 'Canal Walk 1999', 'abandoned': None, 'rediscovered': '1999 restoration'},
 geometry={'type': 'MultiLineString', 'coordinates': [osm_way(273392085)['coordinates'], osm_way(307765822)['coordinates'], osm_way(1467678743)['coordinates']]},
 geometry_source=[ref('osm', 'ways 273392085 (Haxall Canal, culvert), 307765822 and 1467678743 (Kanawha Canal, layer -1)', '')],
 size={'bridge': {'value': 'two of three arches of the 13th St bridge buried (1969)', 'refs': [ref('haer-va23', 'data p. 4', '"Two of the three arches of the bridge over the canal at Thirteenth Street have been buried."')]}},
 now='Canal Walk.', visible_from_public='yes', confidence=c('measured (OSM)', 'unknown', 'unknown'), sources=['osm', 'haer-va23', 'riverfront-plan-2012'],
 open_questions=[{'q': 'What was uncovered or rebuilt in 1999.', 'record': 'Canal Walk construction drawings (Richmond Riverfront Development Corp. / Venture Richmond; City DPW)'}])

add(id='cso-outfalls', name='Combined sewer overflow outfalls (31-32 points)', kind='outfalls where the buried system meets the river',
 description='The points where the combined system overflows to the James and its creeks; outfall 006 at Shockoe carries most of the volume (over 80% in 2022). Drawable as where the hidden network surfaces.',
 dates={'built': 'various', 'covered': None, 'altered': 'separations and regulators 2000s-2020s', 'abandoned': 'some closed', 'rediscovered': None},
 geometry=None, geometry_source=[ref('city-cso-outfalls', '32 points', 'research/data/city-cso-outfalls.geojson')],
 size={'share_006': {'value': 'more than 80% of CSO volume in 2022', 'refs': [ref('dpu-ga-2022', 'Figure 2 note', '"Outfall 06 in Shockoe has accounted for more than 80% of CSO volume in 2022"')]}},
 now='River edge.', visible_from_public='some', confidence=c('measured (City points)', 'n/a', 'n/a'), sources=['city-cso-outfalls', 'dpu-ga-2022'], open_questions=[])

add(id='streetcar-track', name='Streetcar track under pavement', kind='buried rails (unconfirmed)',
 description="Richmond's electric streetcars ran until 1949. Whether their rails survive under today's paving, and where, is not recorded in any source found. The City publishes a digitized 1930 trolley map (routes, not rails).",
 dates={'built': '1888-1930s', 'covered': 'after 1949', 'altered': None, 'abandoned': '1949', 'rediscovered': None},
 geometry=None, geometry_source=[ref('city-trolley-1930', 'one polyline', 'research/data/city-trolley-map-1930.geojson')],
 size={}, now='Unknown.', visible_from_public='unknown',
 confidence=c('measured for 1930 routes only', 'unknown', 'unknown'), sources=['city-trolley-1930'],
 open_questions=[{'q': 'Any record of rails left in place or removed.', 'record': 'City DPW paving records 1949-1960; Virginia Electric and Power Co. abandonment filings (State Corporation Commission)'}])

add(id='connection-railroad-tunnel-1867', name='Connection Railroad tunnel (1867), 3rd-4th Streets', kind='railroad tunnel (lost)',
 description='A lead only: a two-block tunnel said to have carried the 1867 Connection Railroad between the Byrd Street station and the RF&P depot near Broad Street, under 3rd and 4th Streets, in ground now taken by the Downtown Expressway. No primary source opened yet.',
 dates={'built': '1867 (lead)', 'covered': None, 'altered': None, 'abandoned': 'unknown', 'rediscovered': None},
 geometry=None, geometry_source=[], size={}, now='Downtown Expressway corridor.', visible_from_public='no',
 confidence=c('guessed', 'unknown', 'unknown'), sources=['virginiaplaces-cht'],
 open_questions=[{'q': 'Does it appear on Beers 1877 or Baist 1889 atlas plates?', 'record': 'Beers 1877 atlas (LOC g3884rm.gct00070, public domain); Baist 1889 (VCU)'}])

add(id='capitol-and-mcv-steam-tunnels', name='Steam and service tunnels: Capitol Square, state buildings and the MCV campus', kind='utility and pedestrian tunnels',
 description="A network of tunnels built between 1913 and 1940 links the Capitol, the Executive Mansion, other state buildings and buildings of the medical campus. It carried steam pipes and wiring from a shared plant and doubled as a passage for state workers, doctors, nurses and patients; most of it dates from 1937-1940. It is closed to the public. The MCV Campus Steam Plant still supplies steam to much of the medical campus and to state buildings nearby; in recent work a 30-inch tunnel was bored 15 feet under Leigh Street for steam and condensate lines.",
 dates={'built': '1913-1940 (most 1937-1940)', 'covered': None, 'altered': 'later additions; new bores (e.g. under Leigh St)', 'abandoned': 'closed to the public', 'rediscovered': None},
 geometry=None, geometry_source=[ref('vcu-nursing-2023', '', 'no route published')],
 size={'leigh_bore': {'value': '30-inch tunnel about 15 ft under Leigh Street', 'm': f"{m(2.5)} dia, {m(15)} deep", 'refs': [ref('trc-vcu-steam', '', '"a 30-inch diameter tunnel was bored fifteen feet under Leigh Street"')]}},
 now='In use for utilities; closed to the public.', visible_from_public='no',
 confidence=c('unknown (no route published)', 'one measured bore', 'unknown'),
 sources=['vcu-nursing-2023', 'wtvr-2017-tunnels', 'trc-vcu-steam', 'vcu-maps-steam'],
 open_questions=[{'q': 'Any published plan of the 1913-1940 network.', 'record': 'Virginia DGS and VCU facilities histories; Library of Virginia DGS records'}],
 sensitive=True, sensitive_why='Live utilities under the seat of government and a hospital; routes deliberately not sought.')

add(id='byrd-park-reservoir', name='Byrd Park Reservoir (covered finished-water tanks)', kind='covered reservoir',
 description='Built 1874-1876 to hold water lifted by the canal-driven Pump House, the reservoir now operates as two covered finished-water tanks east of Blanton Avenue. Its roof, about eight acres, is being replaced; water returned to the west basin in 2025. The City gives its capacity as 55 million gallons.',
 dates={'built': '1874-1876', 'covered': 'roofed; concrete roofs being replaced with aluminum (2020s)', 'altered': 'rehabilitation 2021-', 'abandoned': None, 'rediscovered': None},
 geometry=cache_way(264469784), geometry_source=[ref('osm', 'way 264469784, man_made=reservoir_covered, "City of Richmond Potable Water Reservoir"', 'outline from the isoscape cache')],
 size={'volume': {'value': '55 million gallons (City); 50 MG as built (firm page)', 'refs': [ref('dpu-byrd-park', 'project page', '"the 55 million gallon finished water reservoir"'), ref('tylin-byrd-park', '', 'built 1876 as a 50-million-gallon facility; "eight-acre reservoir roof"')]}},
 now='Roofed tanks in Byrd Park.', visible_from_public='roof and embankments',
 confidence=c('measured (OSM)', 'unknown', 'measured (City)'), sources=['dpu-byrd-park', 'tylin-byrd-park', 'osm'],
 open_questions=[{'q': 'Floor depth.', 'record': 'DPU condition assessment (redacted copy posted 2025 on rva.gov)'}],
 sensitive=True, sensitive_why='Live drinking-water facility.')

add(id='expressway-under-buildings', name='Downtown Expressway under buildings and plazas (beyond Kanawha Plaza)', kind='covered highway',
 description='Besides Kanawha Plaza, the Downtown Expressway tunnel also runs under the parking deck of the Williams Mullen tower between Ninth and Tenth Streets. Nearby, One James River Plaza (the Dominion Energy headquarters plaza) sits on a parking garage, and Riverfront Plaza has underground parking.',
 dates={'built': '1970s (expressway opened 1976)', 'covered': '1970s-1980s', 'altered': None, 'abandoned': None, 'rediscovered': None},
 geometry=None, geometry_source=[ref('osm', 'see kanawha-plaza-deck', '')], size={},
 now='In use.', visible_from_public='portals', confidence=c('measured (OSM tunnel ways)', 'unknown', 'unknown'),
 sources=['bizsense-2020-jw', 'tclf-ojrp', 'osm'], open_questions=[])

add(id='13th-street-tunnel-proposal', name='13th Street pedestrian tunnel (proposed) and the half-buried 13th Street bridge', kind='proposed tunnel; buried bridge',
 description="The City's plans propose a pedestrian tunnel under the Downtown Expressway embankment at 13th Street to reconnect Cary Street to the canal, and uncovering more of the canal near 13th Street, where HAER found two of the 1860 bridge's three arches buried in 1969. The Riverfront Plan gives the Haxall Canal's water as 3 to 5 feet deep and the Kanawha Canal's as 2 to 3 feet. A painted tunnel section of the Canal Walk runs near Virginia and 14th Streets.",
 dates={'built': 'bridge 1860; tunnel proposed 2012 and 2021', 'covered': 'bridge arches buried by 1969', 'altered': None, 'abandoned': None, 'rediscovered': None},
 geometry=None, geometry_source=[], size={'canal_depth': {'value': 'Haxall 3-5 ft of water; Kanawha 2-3 ft', 'refs': [ref('riverfront-reynolds', 'p. 53', '"The Haxall Canal water depth fluctuates between three and five feet"')]}},
 now='Embankment and canal.', visible_from_public='yes', confidence=c('unknown', 'measured (water)', 'unknown'),
 sources=['city-downtown-nodes', 'riverfront-reynolds', 'haer-va23'], open_questions=[])

# ---------------------------------------------------------------- write
for f in F:
    f['sources'] = [{'id': s, 'holder': SOURCES[s][0], 'citation': SOURCES[s][1], 'url': SOURCES[s][2], 'accessed': ACC, 'rights': SOURCES[s][3]} for s in f['sources']]

out = {'about': 'Richmond Underground research inventory (research stage; nothing here is drawn or published). Built by research/tools/build_features.py. Confidence words as in pages/how-its-made.md.', 'accessed': ACC, 'features': F}
json.dump(out, open(os.path.join(RES, 'features.json'), 'w'), indent=1, ensure_ascii=False)
gj = {'type': 'FeatureCollection', 'name': 'richmond-underground', 'crs_note': 'WGS84 (EPSG:4326) lon/lat',
      'features': [{'type': 'Feature', 'id': f['id'], 'geometry': f['geometry'],
                    'properties': {'name': f['name'], 'kind': f['kind'], 'confidence_location': f['confidence']['location'],
                                   'geometry_source': '; '.join(f"{g['source']}: {g['where']}" for g in f['geometry_source'])}}
                   for f in F if f.get('geometry')]}
json.dump(gj, open(os.path.join(RES, 'features.geojson'), 'w'), indent=0)
json.dump(SOURCES, open(os.path.join(HERE, 'sources.json'), 'w'), indent=1, ensure_ascii=False)
print(len(F), 'features;', len(gj['features']), 'with geometry')
