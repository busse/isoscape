"""Build research/gazetteer.json and gazetteer.geojson for the Henrico coal box.

Run from the repository root:  python3 drafts/henrico-coal/research/tools/build_gazetteer.py
Inputs: research/data/*.geojson (AML, box, counties), research/lidar/candidates.json.
Every entry carries its sources by id (see research/sources.md) with page, sheet or record.
Confidence words follow pages/how-its-made.md: measured, inferred, guessed.
"""
import json, math, re, os
from shapely.geometry import shape, Point, LineString, mapping
from shapely.ops import transform
from pyproj import Transformer

R = os.path.join(os.path.dirname(__file__), '..')
D = os.path.join(R, 'data')
fw = Transformer.from_crs(4326, 26918, always_xy=True).transform
box = shape(json.load(open(f'{D}/box.geojson'))['features'][0]['geometry'])
box1m = transform(fw, box)   # the first box (US 250, Lauderdale, VA 6, VA 288)
boxm = transform(fw, shape(json.load(open(f'{D}/box-wide.geojson'))['features'][0]['geometry']))  # widened area (Gaskins Rd east edge), Chris 2026-12-06 11:01
counties = {f['properties']['NAME'].split()[0]: shape(f['geometry'])
            for f in json.load(open(f'{D}/tiger-counties-henrico-goochland.geojson'))['features']}
cands = json.load(open(f'{R}/lidar/candidates.json'))


FT = 0.3048
boxm_250 = box1m.buffer(250)
def where(geom):
    g = transform(fw, geom)
    if boxm.contains(g) or (geom.geom_type != 'Point' and boxm.intersects(g)):
        return 'inside'
    d = boxm.distance(g)
    return f'edge ({d:.0f} m outside)' if d <= 250 else f'context ({d:.0f} m outside)'
def first_box(geom):
    return bool(box1m.intersects(transform(fw, geom))) if geom is not None else None
def county(geom):
    c = geom.centroid if geom.geom_type != 'Point' else geom
    for k, v in counties.items():
        if v.contains(c): return k
    return 'unknown'
def ft(v):
    return {'value_ft': v, 'm': round(v * FT, 2)}

AMLKIND = {'VO': 'vertical opening (shaft or air shaft)', 'MO': 'mine opening', 'PI': 'pit',
           'SP': 'spoil pile', 'GO': 'gob or spoil pile', 'EF': 'equipment or facility (relict structure)',
           'O': 'other', 'S': 'subsidence area'}
SURVEYDATE = re.compile(r'^(\d{1,2})-(\d{1,2})-(\d{2}),?\s*')

def lidar_match(x, y, kind):
    best = None
    for c in cands:
        d = math.hypot(c['x'] - x, c['y'] - y)
        if d <= 15 and (best is None or d < best[0]): best = (d, c)
    return best

feats = []

# ---- 1. Virginia Energy AML points (every one inside the box or within 1.5 km) ----
CLUSTERS = [
    ('coalbrook', lambda lat, lon: 37.6084 <= lat <= 37.6092 and lon <= -77.637,
     'Coalbrook Slope works (Carbon Hill No. 1), behind Lakewood Manor'),
    ('lucy-white', lambda lat, lon, co=None: False, ''),
]
def cluster_name(fid, lat, lon, co, comment):
    fid = fid or ''
    if 37.6084 <= lat <= 37.6092 and -77.6390 <= lon <= -77.6370:
        return 'Coalbrook Slope works (Carbon Hill No. 1), behind Lakewood Manor', 'garlock-2025 p.94; wilkes-1988 p.13 loc. 8'
    if co == 'Goochland' and lat < 37.6015:
        return 'Lucy White tract pits (Woodward pits), east entrance of West Creek off Patterson Avenue', 'garlock-2025 pp.39-40; wilkes-1988 p.18 loc. 10'
    if co == 'Henrico' and 37.6020 <= lat <= 37.6062:
        return 'Pit field south of Copperas Creek (name not settled: Lucy White, Cottrell\'s or Crouch\'s)', 'wilkes-1988 Plate 1 inset loc. 9-10; garlock-2025 p.148 cluster 5'
    if fid in ('Cm 30',): return 'Deep Shaft (Snead\'s, Crouch and Snead\'s)', 'wilkes-1988 p.13 loc. 7; garlock-2025 pp.83-85'
    if fid in ('Cm 29',): return 'Shaft under the NOVA swim center (Deep Shaft group or Barbershop Shaft)', 'garlock-2025 p.53, p.83'
    if fid == 'Ch 2': return 'Gayton Shaft (the inventory calls it "Gayton emergency")', 'va-energy-aml Ch 2; wilkes-1988 p.12 loc. 4'
    if fid == 'Ch 1': return 'Shaft on California Drive (Garlock: probably a Saunders air shaft)', 'garlock-2025 p.70; wilkes-1988 p.11 loc. 1'
    if fid in ('Cm 31', 'Cm 32'): return 'Spoil pile along Gayton Road, Carbon Hill', 'va-energy-aml'
    if 'Cedarfield' in comment or fid == 'Dg 5': return 'Deep Run district shaft at Cedarfield (Three Chopt Road west of Gaskins)', 'va-energy-aml; garlock-2025 p.148 cluster 4'
    if fid and fid.startswith('Dg') and lat > 37.640: return 'Deep Run district shaft or pit by West Broad Street near Gaskins Road', 'va-energy-aml; garlock-2025 p.148 cluster 3'
    if fid and fid.startswith('Dg'): return 'Deep Run district feature', 'va-energy-aml; garlock-2025 pp.135-148'
    return 'Carbon Hill district feature', 'va-energy-aml'

for f in json.load(open(f'{D}/va-energy-aml-points-wide-1000m.geojson'))['features']:
    p = f['properties']; lon, lat = f['geometry']['coordinates']
    g = Point(lon, lat); co = county(g)
    fid = p['FeatureID'] or f"unnumbered {p['FeatureType']} (hand-drawn) {lat:.6f},{lon:.6f}"
    com = (p['Comment'] or '').strip()
    m = SURVEYDATE.match(com)
    sdate = f'20{m.group(3)}-{int(m.group(1)):02d}-{int(m.group(2)):02d}' if m else None
    if m: com = com[m.end():]
    sizes = {}
    dm = re.search(r"(\d+)'\s*(?:circular\s*)?diamet", com)
    if dm: sizes['diameter'] = ft(int(dm.group(1)))
    wh = re.search(r"(\d+)'\s*x\s*(\d+)'", com)
    if wh: sizes['plan'] = {'value_ft': f"{wh.group(1)} x {wh.group(2)}", 'm': f"{int(wh.group(1))*FT:.1f} x {int(wh.group(2))*FT:.1f}"}
    dp = re.search(r"(\d+)'\s*deep", com)
    if dp: sizes['depth_open'] = ft(int(dp.group(1)))
    wt = re.search(r"(\d+)'(?:\s*-\s*\d+')?\s*(?:to water|below ground)", com)
    if wt: sizes['depth_to_water'] = ft(int(wt.group(1)))
    x, y = fw(lon, lat)
    lm = lidar_match(x, y, p['FeatureType'])
    name, nsrc = cluster_name(p['FeatureID'], lat, lon, co, com) if True else None
    reclaimed = 'reclaimed' in com.lower()
    feats.append({
        'id': 'aml-' + (p['FeatureID'] or f"hd-{lat:.5f}-{lon:.5f}").replace(' ', '').lower(),
        'name': f"{name}: AML {fid}",
        'other_names': [],
        'kind': AMLKIND.get(p['FeatureType'], p['FeatureType']),
        'county': co, 'box': where(g), 'first_box': first_box(g),
        'dates': {'recorded': sdate or ('undated in the service' if p['DATA_COLLECTION'] == 'GPS' else 'undated (hand-drawn entry)'),
                  'inventory_survey': '2011-2012 field survey (dates in comments)' if sdate else None},
        'who': None, 'produced': None,
        'size': sizes or None,
        'location': {'lat': round(lat, 7), 'lon': round(lon, 7),
                     'how': f"Virginia Energy AML point, DATA_COLLECTION={p['DATA_COLLECTION']}" + ('' if p['DATA_COLLECTION'] == 'GPS' else '; the service gives no method for hand-drawn points'),
                     'confidence': 'measured' if p['DATA_COLLECTION'] == 'GPS' else 'inferred'},
        'lidar': ({'match': f"lidar {lm[1]['kind']} {lm[1]['id']}", 'distance_m': round(lm[0], 1),
                   'diameter_m': lm[1]['diam_m'], 'relief_m': lm[1]['lrm_m']} if lm else ({'match': 'none within 15 m'} if boxm_250.contains(transform(fw, g)) else {'match': 'candidate pass not run here (east extension reviewed by eye only)'})),
        'now': (com or 'no comment in the inventory') + (f" (state inventory, {sdate})" if sdate else ''),
        'reclaimed': reclaimed or bool(p.get('RECLAMATION_METHOD')),
        'water_present': p.get('WaterPresent'),
        'inventory_priority': p.get('Priority'),
        'confidence': {'location': 'measured' if p['DATA_COLLECTION'] == 'GPS' else 'inferred',
                       'identity': 'measured' if 'reclaimed Deep Shaft' in com or 'Coalbrook' in com else 'inferred',
                       'size': 'measured (field estimate in feet)' if sizes else 'unknown'},
        'sources': [{'id': 'va-energy-aml', 'where': f"layer 1, FeatureID {p['FeatureID']}, OBJECTID {p['OBJECTID']}"},
                    {'id': nsrc.split(';')[0].split(' ')[0], 'where': nsrc.split(';')[0].split(' ',1)[1] if ' ' in nsrc.split(';')[0] else ''}]
                   + ([{'id': nsrc.split(';')[1].strip().split(' ')[0], 'where': nsrc.split(';')[1].strip().split(' ',1)[1]}] if ';' in nsrc else []),
        'rights': 'Commonwealth of Virginia data; no license stated; may be reproduced as facts with credit',
        'open_questions': [] if p['FeatureID'] else [
            {'q': 'What is this hand-drawn vertical opening?', 'record': 'Virginia Energy AML attachments for problem area VA-0532; Fuller, Mossberger, Scott and May, Engineering Report for Richmond Shaft Project (1989)'}],
        'geometry': mapping(g),
    })

# ---- 2. AML area features (subsidence) ----
for f in json.load(open(f'{D}/va-energy-aml-areas-wide-1000m.geojson'))['features']:
    p = f['properties']; g = shape(f['geometry'])
    feats.append({'id': 'aml-' + p['FeatureID'].lower(), 'name': f"Subsidence area, AML {p['FeatureID']}",
        'other_names': [], 'kind': 'subsidence area', 'county': county(g), 'box': where(g), 'first_box': first_box(g),
        'dates': {'recorded': '2019-06-05 (created_date in the service)'}, 'who': None, 'produced': None,
        'size': {'area_m2': round(p.get('SHAPE.STArea()', 0), 1)},
        'location': {'lat': round(g.centroid.y, 7), 'lon': round(g.centroid.x, 7), 'how': 'AML area polygon (GPS)', 'confidence': 'measured'},
        'now': p.get('Comment'), 'confidence': {'location': 'measured', 'identity': 'measured', 'size': 'measured'},
        'sources': [{'id': 'va-energy-aml', 'where': f"layer 3, FeatureID {p['FeatureID']}"}],
        'rights': 'Commonwealth of Virginia data; no license stated', 'open_questions': [], 'geometry': mapping(g)})

# ---- 3. Features from the written record and the lidar ----
def pt(lat, lon): return Point(lon, lat)
def line(coords): return LineString([(lo, la) for la, lo in coords])
utm2wgs = Transformer.from_crs(26918, 4326, always_xy=True).transform
X0, Y0 = 264200, 4172250
def pxline(pxs):
    return LineString([utm2wgs(X0 + u + 0.5, Y0 - v - 0.5) for u, v in pxs])

REC = []
REC.append(dict(id='coalbrook-slope', name='Coalbrook Slope', other_names=['Trent Slope', 'Jos. R. Anderson and Company Mine', 'Carbon Hill Mine', 'Old Dominion Development Co. No. 1 Mine', 'Carbon Hill No. 1', 'Mule Shaft', 'Engine (Indian) Shaft', 'Little Incline (No. 3 Slope)'],
    kind='slope mine with shafts (main slope, Mule Shaft, Engine Shaft, No. 3 Slope)',
    dates={'opened': 'about 1848 (slope driven by T. and R. Crouch)', 'worked': '1848-1865; 1873-1914 with gaps; last attempt failed 1944', 'closed': '1923 per Wilkes (end of continuous mining in the Richmond coalfield)'},
    who='Thomas and Richard Crouch; Dr. William R. Trent (1852-73); Joseph R. Anderson and Co. for Tredegar (Civil War); C. Spaulding; O. H. Russell; Richmond Coal Mining and Manufacturing Co. (1887-93); Virginia Coal and Coke; Old Dominion Development Co. (1904-14); Herman J. Cook; Gayton Coal and Land Corp.',
    produced='A, B and C coals; small amounts of natural coke',
    size={'main_slope_length': {'value_ft': '1658, later 2400', 'm': '505, later 732'}, 'dip': '16 to 35 degrees west', 'main_level': {'value_ft': '1360 downslope', 'm': 414.5}, 'south_main_level': ft(1400), 'mule_shaft_meets_slope_at': ft(125), 'engine_shaft_depth': ft(185), 'slope_width': {'value_ft': '8-9', 'm': '2.4-2.7'}, 'gangway_width': ft(7), 'coal_mined_above': ft(1000), 'explosion_depth_1911': {'value_ft': 1300, 'm': 396.2, 'note': 'newspaper: "thirteen hundred feet below the surface"; probably distance along the slope'}},
    location=dict(lat=37.60876, lon=-77.63851, how='AML Cm 40 "reclaimed Coalbrook emergency, location approximate"; Wilkes Plate 1 inset loc. 8; Garlock places it behind Lakewood Manor near John Rolfe Parkway and Lauderdale Drive', confidence='inferred'),
    now='Reclaimed by the state as an emergency project (AML Cm 40, comment dated 2012-03-13: "location approximate, no markers"); a relict brick and concrete structure with clinker (Cm 37) and a possible slope entrance with a small open hole about 2 ft across (Cm 39) lie within 80 m. Workings run west under Tuckahoe Creek into Goochland.',
    sources=[('wilkes-1988', 'p.13, location 8; Figs. 12-14 (skeletal map of the slope, 1914)'), ('garlock-2025', 'pp.85-94, 99'), ('va-energy-aml', 'Cm 36-40')],
    open_questions=[('Exact portal positions of the main slope, Mule Shaft and Engine Shaft', 'Old Dominion Development Co. mine map (1914) in Wilkes Fig. 12, georeferenced against the lidar; LVA "Gayton VA - 15 miles from Richmond" map (June 1896), sheet 2'),
                    ('Underground extent under Tuckahoe Creek into Goochland', 'Wilkes Figs. 12-13; d\'Invilliers 1904 report (Davis and Evans 1938 compilation, LVA)')],
    geom=pt(37.60876, -77.63851)))
REC.append(dict(id='coalbrook-landing', name='Tuckahoe Canal landing south of the Engine Shaft', other_names=[], kind='canal landing',
    dates={'built': '1828 or after', 'disused': 'by about 1840'}, who='Tuckahoe Canal (Tuckahoe Creek Navigation) Company', produced=None, size=None,
    location=dict(lat=None, lon=None, how='Wilkes: "At least one landing is preserved just south of the Engine Shaft of the Coalbrook workings"; not located on any map opened', confidence='guessed'),
    now='Preserved in 1988 (Wilkes).', sources=[('wilkes-1988', 'p.6 (Transportation)')],
    open_questions=[('Where exactly is the landing?', 'Lidar crop south of AML Cm 36-40 against Wilkes Fig. 12; Trout 1964, Tuckahoe Creek Navigation (DHR)')], geom=None))
REC.append(dict(id='tjrr-watering-trough', name='Tuckahoe and James River Railroad trough (watering trough or ash pit), site 44HE665', other_names=['brick-lined pit', 'inspection pit'],
    kind='railroad structure: brick-lined trough on the grade', dates={'built': '1893-94 or later if for steam (standard gauge from 1893)', 'recorded': '1988 (Route 288 Phase I/II survey); 2012 (AML Cm 1)'},
    who='Tuckahoe and James River Railroad', produced=None, size=None,
    location=dict(lat=37.605988, lon=-77.637207, how='AML Cm 1 "Rail line with ground level, waterfilled brick walls" (GPS)', confidence='measured'),
    now='Brick walls at ground level, filled with water (AML Cm 1).',
    sources=[('va-energy-aml', 'Cm 1'), ('wilkes-1988', 'p.6: "watering trough" south of the Coalbrook Slope on the east side of Tuckahoe Creek'), ('garlock-2025', 'pp.94, 180-181 quoting Hoffman and others 1988 on 44HE665')],
    open_questions=[('Track pan for water, or ash pit?', 'Hoffman and others 1988, Phase II report (DHR library); a track pan needs a long trough, an ash pit a short one: measure it on site or in the DHR site form')], geom=pt(37.605988, -77.637207)))
REC.append(dict(id='tjrr-grade-lidar', name='Tuckahoe and James River Railroad grade, Copperas Creek to Lauderdale Drive', other_names=['Coal Pits Railroad', 'Tuckahoe Railroad', 'Henrico Railroad (shared roadbed, 1880s)'],
    kind='railroad grade (low embankment)', dates={'built': 'opened March 1839; whole line July 1840; rebuilt to standard gauge 1893-94', 'abandoned': 'by 1915 (Garlock); rails gone before the 1943 USGS sheet'},
    who='Tuckahoe and James River Rail Road Co. (Edward Anderson, John Barr, Richard Crouch, Joseph Mosby, Jesse Snead, William Detrick); later Richmond Coal Mining and Manufacturing Co.; Old Dominion Development Co.',
    produced='coal to the James River and Kanawha Canal at Lorraine, later to the Richmond and Alleghany (C&O) at Lorraine',
    size={'length_traced_m': 940, 'height_above_floodplain': {'m': 'about 0.1-0.3 averaged over 940 m (mean cross-profile at 10 m stations), up to 1.8 at single stations near the northwest end; a shallow ditch runs beside it', 'confidence': 'measured'}, 'line_length_whole': {'value': '4 5/8 miles', 'm': 7443}, 'rail_1872': '19 lb per yard, mule-drawn 2-ton cars'},
    location=dict(lat=None, lon=None, how='Traced from the 3DEP 1 m local relief model; AML Cm 57 "old railroad grade, standing water, extends E-W"; bearing matches the line on the USGS Goochland 1:125,000 sheet of 1890, which draws it about 300 m farther northeast', confidence='measured (as an earthwork); inferred (as the T&JR)'),
    now='Low embankment with standing water beside it, in woods and wet ground between Lakewood Manor and the West Creek ramps; fades southeast toward Lauderdale Drive.',
    sources=[('usgs-3dep', 'dynamic service, 1 m, fetched 2026-12-06'), ('va-energy-aml', 'Cm 57, Cm 1'), ('usgs-goochland-1890', 'sheet'), ('garlock-2025', 'pp.174-183'), ('wilkes-1988', 'p.6')],
    open_questions=[('Is this grade the 1840 tramway, the 1893 standard-gauge rebuild, or both on one bed?', 'Board of Public Works reports 1842, 1872-73, 1897-1901 (LVA); C&O valuation maps at Lorraine'),
                    ('Where does it run between here and Patterson Avenue?', 'Redd 1901 map (LOC g3883h.la002082) georeferenced; lidar under Lauderdale Drive is lost to development')],
    geom=pxline([(2890, 6802), (3550, 7192), (3700, 7280)])))
REC.append(dict(id='tjrr-1890-line', name='Tuckahoe and James River Railroad as drawn on the USGS Goochland sheet, 1890', other_names=[], kind='railroad line (map trace)',
    dates={'mapped': '1890 (survey 1888-89 per sheet series)'}, who='USGS', produced=None, size=None,
    location=dict(lat=None, lon=None, how='USGS GeoTIFF reprojected to UTM 18N; vertices read from the sheet at 1:125,000 (line weight alone is about 60 m on the ground)', confidence='inferred (+/- 150 m)'),
    now='Line runs from Gayton south along Gayton Road, enters the box near Copperas Creek and runs southeast beside the present line of Lauderdale Drive to Patterson Avenue.',
    sources=[('usgs-goochland-1890', 'sheet, reprojected')], open_questions=[], geom=pxline([(3120, 4300), (3040, 4700), (3000, 5300), (3000, 5820), (3060, 6100), (3260, 6420), (3580, 6820), (3980, 7140), (4300, 7380), (4480, 7700), (4500, 8220)])))
REC.append(dict(id='tuckahoe-navigation', name='Tuckahoe Canal: dredged creek navigation, Broad Branch to Patterson Avenue', other_names=['Tuckahoe Creek Navigation', 'Tuckahoe Creek Canal'],
    kind='creek navigation (dredged or sluiced channel) with landings', dates={'chartered': '1813 and 1820 (companies); Tuckahoe Canal Co. incorporated 1827', 'opened': '1828 (Wilkes) or 1829 to Cottrell\'s pits (Manarin and Dowdey via Hoffman 1988)', 'disused': 'about 1840'},
    who='Tuckahoe Canal Company (president Stephen DuVal); engineer Claudius Crozet per Manarin and Peple via Garlock', produced='coal by bateau and canal boat (200-300 bushels a boat) to the James River and Kanawha Canal',
    size={'whole_system_length': {'value': '6.5 miles', 'm': 10461}, 'canal_width': ft(22), 'canal_depth': ft(3), 'locks': '3, 30 x 12 ft, 2.5 ft deep (Trout)'},
    location=dict(lat=None, lon=None, how='Wilkes: dredged from the canal\'s origin at Broad Branch to the site of State Highway 6; the Broad Branch mouth is inside the box (OSM). Follows the Tuckahoe Creek channel; no separate cut has been found in the lidar yet', confidence='inferred'),
    now='The creek bottom in the box is swamp and park land, with the Tuckahoe Creek Trail along the county line.',
    sources=[('wilkes-1988', 'p.6'), ('garlock-2025', 'pp.155-166 quoting Trout 1964, Manarin and Peple 2011, Ryan in the Richmond Times-Dispatch 1975-02-03')],
    open_questions=[('Are any dredged straight reaches or landing cuts visible in the 1 m lidar of the creek bottom?', 'Close look at the floodplain between Broad Branch and Patterson Avenue in research/lidar; Trout 1964 for landing names'),
                    ('Where was the dam "just north of present State Highway 6"?', 'Trout 1964 (DHR); lidar at the creek above Patterson Avenue')],
    geom=None))
REC.append(dict(id='broad-branch-head', name='Head of the Tuckahoe Canal navigation at Broad Branch', other_names=[], kind='canal origin (creek mouth)',
    dates={'built': '1828'}, who='Tuckahoe Canal Company', produced=None, size=None,
    location=dict(lat=37.62294, lon=-77.66573, how='OSM Broad Branch way centroid near its mouth; Wilkes names Broad Branch as the canal origin', confidence='inferred'),
    now='Creek mouth in the West Creek area, Goochland.', sources=[('wilkes-1988', 'p.6'), ('osm', 'waterway Broad Branch')], open_questions=[], geom=pt(37.62294, -77.66573)))
REC.append(dict(id='county-line', name='Henrico-Goochland county line on Tuckahoe Creek', other_names=[], kind='land boundary',
    dates={'set': '1728, when Goochland was formed from Henrico'}, who='Virginia General Assembly', produced=None, size=None,
    location=dict(lat=None, lon=None, how='Census TIGER 2020s line; it follows the creek', confidence='measured'),
    now='Unchanged; the Tuckahoe Creek Trail follows it.', sources=[('tiger', 'counties 51087, 51075'), ('pawlett-goochland-roads', 'introduction')], open_questions=[], geom=None))
REC.append(dict(id='deep-run-turnpike', name='Deep Run Turnpike (now West Broad Street, US 250)', other_names=['Broad Street Road'], kind='coal road (turnpike)',
    dates={'chartered': '1802'}, who='Deep Run Turnpike Company', produced='wagon road for Deep Run coal to Richmond', size={'width': ft(40)},
    location=dict(lat=None, lon=None, how='Garlock (from Manarin and Peple): the turnpike is now Broad Street Road; it forms the north edge of the box', confidence='inferred'),
    now='US 250, the north edge of the box.', sources=[('garlock-2025', 'p.166')], open_questions=[('Toll houses and taverns on the box\'s stretch', 'Gilmer 1862 Henrico map (UNC); Redd 1887')], geom=None))
REC.append(dict(id='quioccasin-road-woodwards-bridge', name='Quioccasin Road to Woodward\'s Bridge over Tuckahoe Creek', other_names=['Carbon Hill Road (1887)', 'Gayton Road (part, 20th century)'], kind='coal road and creek crossing',
    dates={'mapped': '1850s (map reproduced by Garlock as Map 21)'}, who=None, produced=None, size=None,
    location=dict(lat=None, lon=None, how='Garlock: Quioccasin Road ran on to Woodward\'s Bridge over Tuckahoe Creek; the crossing point is not yet fixed', confidence='guessed'),
    now='Unknown; a straight linear feature crosses the floodplain in the lidar near 37.638 N (tile t10), not yet matched.', sources=[('garlock-2025', 'p.169, p.236')],
    open_questions=[('Where was Woodward\'s Bridge?', 'Gilmer 1862 (UNC); Redd 1887 (LOC 2011586685), georeferenced')], geom=None))
REC.append(dict(id='usgs-1943-mine-symbol', name='Mine symbol on the USGS Midlothian sheet of 1943', other_names=[], kind='map record of a mine',
    dates={'mapped': '1943'}, who='USGS', produced=None, size=None,
    location=dict(lat=37.61636, lon=-77.63835, how='Reprojected USGS GeoTIFF; symbol center read at 2 m', confidence='measured (map position, +/- 25 m)'),
    now='Within 40 m of AML Cm 29, the shaft reclaimed under the NOVA swim center.', sources=[('usgs-midlothian-1943', 'sheet')], open_questions=[], geom=pt(37.61636, -77.63835)))

# Carbon Hill mines just east of the box (named for context; positions from Garlock and AML)
EDGE = [
 ('saunders-shaft', 'Saunders Shaft', 'shaft', 'early 1800s?; worked after 1873; closed 1902', '220 ft shaft; Coke seam at 200 ft; 20 ft sump', 'Point from the Brymer blueprint of 1896 fitted to three AML shafts (+/- 120 m); it falls about 30 m from the center of the Discovery United Methodist Church footprint (OSM), where Garlock places the shaft from the founding pastor\'s account. DECISION (Chris Busse, 2026-12-06 11:42): he remembers it this way and accepts the point; more confirmation is wanted, from people connected with the church who may know the filled shafts and the slag pile', 37.63089, -77.638305, 'inferred (1896 map fit) and owner recollection; awaiting confirmation', 'brymer-1896 FL4173537; wilkes-1988 p.11 loc. 1; garlock-2025 pp.63-71; owner-2026-12-06 decision'),
 ('eureka-shaft', 'Eureka Shaft', 'shaft', '1853', '230 ft to the Coke seam (Wilkes); 288 ft (Kimball 1866)', 'near Lauderdale Drive and Sir Francis Drive, southeast of Saunders, northwest of Gayton Road and Ridgefield Parkway (Garlock); point set midway between AML Ch 1 and Ch 2, +/- 200 m', 37.6275, -77.6382, 'guessed', 'wilkes-1988 p.11 loc. 2; garlock-2025 p.71'),
 ('gayton-shaft', 'Gayton Shafts (Coke, Orchard, Twin, Double, Breaker)', 'shafts and slope', 'before 1819; 180 ft shaft about 1850; 325 ft shaft about 1887; last coal 1901', 'Breaker/Orchard shaft 180 ft; new shaft 325 ft; slope 1000 ft at 30 degrees; longest level 3000 ft', 'southwest of Gayton Road and Ridgefield Parkway; point is AML Ch 2, "reclaimed Gayton emergency"', 37.625371, -77.637601, 'measured (AML GPS)', 'wilkes-1988 p.12 loc. 4; garlock-2025 pp.73-78'),
 ('edge-hill-shaft', 'Edge Hill Shaft', 'shaft', 'worked 1842-1876 at least; boiler explosion 1876-10-17', 'B coal at 264 ft; Coke seam at 180 ft', 'Poplar Forest Drive and Taft Place (Garlock); point is that intersection (OSM), 95 m from AML spoil pile Cm 31', 37.618457, -77.636113, 'guessed', 'wilkes-1988 p.12 loc. 5; garlock-2025 pp.79-82'),
 ('barbershop-shaft', 'Barbershop Shaft (Railroad Shaft)', 'shaft', 'undated', 'depth not recorded', 'east of Gayton Road across from Milhaven Square (Garlock, from a 1950s county map); point set east of the road opposite Milhaven Square (OSM), +/- 100 m', 37.6184, -77.6385, 'guessed', 'wilkes-1988 p.13 loc. 6; garlock-2025 p.83'),
]
for i, (sid, nm, kind, dt, sz, desc, la, lo, conf, src) in enumerate(EDGE):
    g = pt(la, lo) if la else None
    REC.append(dict(id=sid, name=nm, other_names=[], kind=kind, dates={'worked': dt}, who=None, produced=None, size={'as_recorded': sz},
        location=dict(lat=la, lon=lo, how=desc , confidence=conf),
        now='Developed land; see the AML points along Gayton Road (Ch 1, Ch 2, Cm 29-32).', sources=[tuple(s.strip().split(' ', 1)) for s in src.split(';')],
        open_questions=([('Confirm the position on the church lot (Chris\'s decision of 2026-12-06 rests on the 1896 fit and his memory)', 'accounts from people connected with Discovery UMC (Chris to ask); the church\'s site plans and the core-drilling record Garlock mentions; Virginia Energy AML records for the shaft at the causeway')] if sid == 'saunders-shaft' else [('Exact shaft position', 'Brymer 1896 fit (see brymer1896 entries); Wilkes Plate 1 inset, georeferenced')]), geom=g))


# ---- widened area (Chris, 2026-12-06 11:01): Brymer 1896, the Henrico Railroad, Deep Run, Gayton village ----
fit = json.load(open(f'{D}/brymer-1896-fit.json'))
def bkind(n):
    n2 = n.lower()
    if 'slope' in n2: return 'slope mine head (1896 map)'
    if 'shaft' in n2: return 'shaft (1896 map)'
    if 'oven' in n2: return 'coke ovens (1896 map)'
    if 'plant' in n2: return 'works building (1896 map)'
    return 'building (1896 map)'
for name, la, lo in fit['points']:
    REC.append(dict(id='brymer1896-' + re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-'), name=f'{name}, on the Brymer map of 1896', other_names=[],
        kind=bkind(name), dates={'mapped': '1896-03-10 (surface); workings tracing dated 1896-06-16'}, who='Virginia Coal and Coke Co. (property); G. W. Brymer, engineer', produced=None, size=None,
        location=dict(lat=la, lon=lo, how=f"Brymer blueprint (LVA) at half resolution, fitted to AML Ch 2 (Gayton), Cm 30 (Deep Shaft) and Cm 40 (Coalbrook) by a similarity transform: {fit['m_per_px']:.4f} m/px against 0.258 from the stated scale; residuals 40-120 m", confidence='inferred (+/- 120 m)'),
        now='See the AML points nearby.', sources=[('brymer-1896', 'LVA map accession 5463, FL4173537')], open_questions=[], geom=pt(la, lo)))
REC.append(dict(id='henrico-rr-grade-deep-run-park', name='Railroad cut at the county marker in Deep Run Park', other_names=['Coal Pit Railroad', 'Henrico Railroad', 'New York and Richmond Railroad (to the north)'],
    kind='railroad grade (cut)', dates={'built': '1880s (Henrico Railroad) on or beside the 1838-56 coal line; marker erected 1996'}, who='Henrico Coal Mining Co. (W. H. Barnum); County of Henrico (marker HC-4)', produced='coal from the Deep Run and Springfield pits', size={'length_traced_m': 225},
    location=dict(lat=None, lon=None, how='Straight cut traced in the 3DEP 1 m local relief model through the marker site; marker coordinates through HMdb', confidence='measured (earthwork); inferred (identity, from the county marker)'),
    now='Inside Deep Run Park, beside marker HC-4 "Old Coal Pit Railroad Bed".', sources=[('henrico-marker-hc4', 'County of Henrico, 1996'), ('usgs-3dep', 'wide DEM'), ('garlock-2025', 'p.137')],
    open_questions=[('Which line is this: the 1838 RF&P coal branch, the 1856 New York and Richmond line, or the 1880s Henrico Railroad?', 'Redd 1887 (LOC) georeferenced; Board of Public Works reports; Hoffman 1988')], geom=pxline([(7700, 4690), (7580, 4880)])))
REC.append(dict(id='henrico-rr-grade-raintree', name='Old railroad grade past the Raintree pond (labeled on the 1963-64 USGS sheets)', other_names=['Henrico Railroad', 'Coal Pit Railroad'],
    kind='railroad grade (bank)', dates={'built': '1880s', 'mapped': 'USGS Glen Allen 1963 and Bon Air 1964: "OLD RAILROAD GRADE"'}, who='Henrico Coal Mining Co.; Henrico Railroad Co.', produced='coal to the R&A (C&O) at Lorraine',
    size={'length_traced_m': 1360}, location=dict(lat=None, lon=None, how='Straight bank traced in the 3DEP 1 m local relief model along the east side of the pond in Raintree; same line as the 1963-64 USGS label', confidence='measured (earthwork); inferred (identity)'),
    now='A straight bank in the woods and yards between Ridgefield Parkway and Patterson Avenue.', sources=[('usgs-3dep', 'wide DEM'), ('usgs-glen-allen-1963', 'sheet'), ('usgs-bon-air-1964', 'sheet'), ('garlock-2025', 'p.192 (Gregory\'s Pond)')],
    open_questions=[('Is the pond the "Gregory\'s Pond" Garlock names?', 'Henrico County GIS hydrography names; Redd 1916')], geom=pxline([(7364, 5645), (7109, 6100), (6655, 6536)])))
REC.append(dict(id='marker-hc4', name='County marker HC-4, "Old Coal Pit Railroad Bed", Deep Run Park', other_names=[], kind='historical marker',
    dates={'erected': '1996'}, who='County of Henrico', produced=None, size=None, location=dict(lat=37.62535, lon=-77.58603, how='Marker GPS as published by HMdb (37 37.521 N, 77 35.162 W); not visited', confidence='inferred'),
    now='Standing (as of HMdb\'s 2010 photographs).', sources=[('henrico-marker-hc4', '')], open_questions=[], geom=pt(37.62535, -77.58603)))
REC.append(dict(id='gayton-village', name='Village of Gayton (company houses, commissary, clubhouse, church, hotel)', other_names=['Gayton Town', 'Carbon Hill'], kind='miners\' village',
    dates={'built': '1880s-1900s', 'recorded': '1968 (E. F. Heite, Virginia Historic Landmarks Commission)'}, who='Richmond Coal Mining and Manufacturing Co.; Old Dominion Development Co.', produced=None, size={'as_recorded': 'about 40 duplex miners\' houses of 6-8 rooms (Garlock from period accounts)'},
    location=dict(lat=37.624, lon=-77.611, how='Garlock: the DHR area "off of present-day Gayton Road west of Pump Run in the current Kingsley neighborhood"; point is a guess at that neighborhood; the 1896 map puts the slate-roofed rows along the railroad and Gayton Road farther west (see brymer1896 entries)', confidence='guessed (+/- 400 m)'),
    now='Kingsley subdivision; no structures survive per Garlock.', sources=[('garlock-2025', 'pp.207-228'), ('heite-1968', 'through garlock-2025 p.213')],
    open_questions=[('The DHR site number and boundary', 'VCRIS (DHR) record for the Village of Gayton; Heite 1976 inventory')], geom=pt(37.624, -77.611)))
REC.append(dict(id='gilmer-1862-shafts', name='Coal Pits railroad terminus and three "Shaft" labels on the Gilmer map', other_names=[], kind='map record (Gilmer 1862)',
    dates={'mapped': 'about 1862 (UNC dates it 1861-12-31)'}, who='Confederate Engineers (J. F. Gilmer)', produced=None, size=None,
    location=dict(lat=None, lon=None, how='The map draws the railroad north along Copperas Creek to a terminus marked "Shaft" near T. Redd, with two more "Shaft" labels south of it beside "Mrs Werth" and opposite "Crouch"; not georeferenced', confidence='guessed'),
    now='Compare the Brymer 1896 shafts.', sources=[('gilmer-1862', 'UNC 00276_op0318_0001')], open_questions=[('Georeference the sheet', 'control points: Short Pump, Copperas Creek mouth, Quioccasin Road, Tuckahoe Creek bends')], geom=None))

for r in REC:
    g = r.pop('geom'); fb = r.pop('force_box', None)
    loc = r.pop('location')
    feats.append({'id': r['id'], 'name': r['name'], 'other_names': r['other_names'], 'kind': r['kind'],
        'county': county(g) if g else ('Henrico and Goochland' if r['id'] in ('tuckahoe-navigation', 'county-line') else 'Henrico'),
        'box': fb or (where(g) if g else 'inside (by description)'), 'first_box': first_box(g),
        'dates': r['dates'], 'who': r['who'], 'produced': r['produced'], 'size': r['size'],
        'location': loc, 'now': r['now'],
        'confidence': {'location': loc['confidence']},
        'sources': [{'id': s[0], 'where': s[1] if len(s) > 1 else ''} for s in r['sources']],
        'rights': 'facts from the cited sources; no pictures reproduced',
        'open_questions': [{'q': q, 'record': rec} for q, rec in r['open_questions']],
        'geometry': mapping(g) if g else None})

# ---- 4. Lidar earthworks in the mine ground with no AML point within 15 m ----
from shapely.ops import unary_union
amlpts = [(fw(f['location']['lon'], f['location']['lat']), f['id']) for f in feats if f['id'].startswith('aml-') and f['first_box'] and f['geometry']['type'] == 'Point']
zone = unary_union([Point(p).buffer(150) for p, _ in amlpts])
matched = {f['lidar']['match'].split()[-1] for f in feats if f.get('lidar', {}).get('match', '').startswith('lidar')}
for c in cands:
    if not c['tier'].startswith('strong (') or c['id'] in matched or not zone.contains(Point(c['x'], c['y'])): continue
    d, near = min((math.hypot(p[0] - c['x'], p[1] - c['y']), i) for p, i in amlpts)
    g = Point(c['lon'], c['lat'])
    cls = f'probably the same feature as {near} (offset {d:.0f} m)' if d < 40 else 'seen in lidar, not yet in any record'
    feats.append({'id': 'lidar-' + c['id'].lower(), 'name': f"Lidar {c['kind']} {c['id']} in the Carbon Hill mine ground", 'other_names': [],
        'kind': 'depression (pit or collapsed shaft)' if c['kind'] == 'pit' else 'mound (spoil heap)', 'county': county(g), 'box': where(g), 'first_box': first_box(g),
        'dates': {'recorded': 'lidar 2019-12 to 2020-01 (or 2014), read 2026-12-06'}, 'who': None, 'produced': None,
        'size': {'diameter_m': c['diam_m'], 'area_m2': c['area_m2'], 'relief_m': c['lrm_m'], 'note': 'relief against a 10 m-sigma smoothed surface, so true depth or height is greater'},
        'location': {'lat': c['lat'], 'lon': c['lon'], 'how': 'centroid of the lidar blob, 3DEP 1 m', 'confidence': 'measured'},
        'lidar': {'class': cls, 'nearest_aml_m': round(d, 1)}, 'now': 'visible in bare-earth lidar; ground not visited',
        'confidence': {'location': 'measured', 'identity': 'inferred' if d < 40 else 'guessed', 'size': 'measured'},
        'sources': [{'id': 'usgs-3dep', 'where': f"research/lidar/candidates.json {c['id']}"}], 'rights': 'USGS public domain',
        'open_questions': [{'q': 'Mine pit, spoil, or later earthwork?', 'record': 'field look from public ground or the Tuckahoe Creek Trail; 1943 and 1964 USGS sheets; county aerials of the 1930s-50s (if licensed)'}],
        'geometry': mapping(g)})

json.dump({'generated': '2026-12-06', 'box': 'research/data/box.geojson', 'count': len(feats), 'features': feats},
          open(f'{R}/gazetteer.json', 'w'), indent=1)
gj = {'type': 'FeatureCollection', 'features': [
    {'type': 'Feature', 'properties': {k: (json.dumps(v) if isinstance(v, (dict, list)) else v) for k, v in f.items() if k != 'geometry'},
     'geometry': f['geometry']} for f in feats if f['geometry']]}
json.dump(gj, open(f'{R}/gazetteer.geojson', 'w'))
from collections import Counter
print(len(feats), 'entries;', len(gj['features']), 'with geometry')
print(Counter(f['box'].split(' ')[0] for f in feats))
