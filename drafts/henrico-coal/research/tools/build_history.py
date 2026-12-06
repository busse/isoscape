"""Write history/henrico-coal.json: the dated series for the Henrico coal set (working draft d1).

Run from the repo root: python3 drafts/henrico-coal/research/tools/build_history.py

Every line and landmark here says where it comes from and how sure it is (measured, inferred,
guessed), as the research files do. Points are lon/lat (WGS84).
"""
import json, math

GARLOCK = 'https://www.energy.virginia.gov/mineral-mining/images/MidlothianMinePark/Garlock_CoalMiningHistory_2ndEdition.pdf'
BRYMER = 'Library of Virginia, Special Collections, G3883.H4H9 1896 .B79: G. W. Brymer, Gayton, Va., March 10, 1896 (Rosetta IE4173533)'
USGS1890 = 'https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/GeoTIFF/VA/VA_Goochland_188956_1890_125000_geo.tif'
USGS1943M = 'https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/GeoTIFF/VA/VA_Midlothian_8031310_1943_24000_geo.tif'
USGS1943J = 'https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/GeoTIFF/VA/VA_Johnsons_Springs_185525_1943_24000_geo.tif'
USGS1936G = 'https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/GeoTIFF/VA/VA_Glen_Allen_185138_1936_24000_geo.tif'
USGS1964B = 'https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/GeoTIFF/VA/VA_Bon_Air_184168_1964_24000_geo.tif'
USGS1963G = 'https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/GeoTIFF/VA/VA_Glen_Allen_185141_1963_24000_geo.tif'
LIDAR = 'https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer'
HC4 = 'https://henrico.gov/locations/old-coal-pit-railroad-bed/'
REDD1916 = 'https://www.loc.gov/item/2011586687/'
AML = 'https://energy.virginia.gov/'

# The research gazetteer, for points already placed and sourced there.
gaz = {f['properties']['id']: f for f in json.load(open('drafts/henrico-coal/research/gazetteer.geojson'))['features']}
def pt(i):
    c = gaz[i]['geometry']['coordinates']
    return [round(c[0], 7), round(c[1], 7)]

def rect(lon, lat, w, d, bearing=0.0):
    """A w x d meter rectangle (w east-west before turning) centered on lon/lat, turned by bearing degrees."""
    kx = 111320 * math.cos(math.radians(lat)); ky = 110574
    b = math.radians(bearing); out = []
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        x, y = sx * w / 2, sy * d / 2
        xr, yr = x * math.cos(b) + y * math.sin(b), -x * math.sin(b) + y * math.cos(b)
        out.append([round(lon + xr / kx, 7), round(lat + yr / ky, 7)])
    return out

r7 = lambda pts: [[round(a, 7), round(b, 7)] for a, b in pts]

# --- The Tuckahoe and James River Railroad, Carbon Hill to Lorraine, assembled. ---
line1890 = gaz['tjrr-1890-line']['geometry']['coordinates']
lidar = gaz['tjrr-grade-lidar']['geometry']['coordinates']
LORRAINE_JCT = [-77.620558, 37.568101]  # on the C&O (today's CSX Rivanna Subdivision) at the foot of South Gaskins Road; set from OSM
tjrr = r7(
    [[-77.63720, 37.63090]]          # up to the Saunders Shaft (Brymer 1896 fit), guessed short run
    + line1890[:5]                   # USGS 1890: Carbon Hill shafts south to above Coalbrook (map trace)
    + [[-77.63880, 37.60900]]        # down to the Coalbrook works (Brymer 1896 fit: slope head, coke ovens)
    + lidar                          # the measured bank and ditch, 940 m (lidar)
    + line1890[8:]                   # USGS 1890 again, south toward Patterson Avenue
    + [[-77.61960, 37.58300], LORRAINE_JCT]  # Patterson Avenue to Lorraine: guessed straight run, no map opened draws it
)
tjrr_note = (
    'The Tuckahoe and James River Railroad: chartered 1837, a mule tramway of 19 lb rail from 1839-40, '
    'rebuilt to standard gauge with a wye at Lorraine about 1893-94 and worked by one 0-6-0 switcher '
    '(Board of Public Works reports 1897-1901, via Garlock), out of use by 1915. Assembled from pieces of '
    'different certainty: the 940 m bank southeast of Coalbrook is measured in the 2014 lidar; the line '
    'north to the Carbon Hill shafts and south toward Patterson Avenue follows the USGS Goochland sheet of '
    '1890 (1:125,000, placement about +/-100 m); the run from Patterson Avenue down to Lorraine is guessed, '
    'a straight line along Tuckahoe Creek, because no map opened so far draws it.'
)

# --- The Henrico Railroad (Coal Pit Railroad), 1881-1884. ---
hrr = r7([
    [-77.57010, 37.63950],          # toward the Springfield and Deep Run pits, off the frame: guessed
    *gaz['henrico-rr-grade-deep-run-park']['geometry']['coordinates'],  # the cut at marker HC-4 (lidar)
    *gaz['henrico-rr-grade-raintree']['geometry']['coordinates'],       # the bank past the Raintree pond (lidar; USGS 1963-64 'OLD RAILROAD GRADE')
    [-77.60300, 37.59500],          # south of Patterson Avenue to Lorraine: guessed
    [-77.61200, 37.57400],
    [-77.615469, 37.566014],
])
hrr_note = (
    "The Henrico Railroad, also called the Coal Pit Railroad: Senator W. H. Barnum's Henrico Coal Company "
    '(formed 1881) built it south from the Springfield and Deep Run pits to meet the Richmond and Alleghany '
    'at Lorraine; the company stopped in September 1884 and the R&A gave up working the line (Garlock, '
    'citing Bruce 2018). The cut in Deep Run Park (county marker HC-4) and the 1.36 km bank past the Raintree '
    'pond are measured in the lidar; the 1963-64 USGS sheets label the second OLD RAILROAD GRADE. North of '
    'the park and south of the Raintree bank the line is guessed.'
)

features = [
    {'id': 'tjrr', 'name': 'Tuckahoe and James River Railroad', 'kind': 'rail', 'from': 1839, 'to': 1915,
     'width': 3.0, 'line': tjrr, 'note': tjrr_note, 'sources': [GARLOCK, USGS1890, BRYMER, LIDAR]},
    {'id': 'henrico-rr', 'name': 'Henrico Railroad (Coal Pit Railroad)', 'kind': 'rail', 'from': 1881, 'to': 1885,
     'width': 3.0, 'line': hrr, 'note': hrr_note, 'sources': [GARLOCK, HC4, USGS1963G, USGS1964B, LIDAR]},
    # Trains. Each stands on a short piece of its line; the engine leads toward the piece's start.
    {'id': 'coalbrook-switcher', 'name': 'Coalbrook: the 0-6-0 switcher and coal cars', 'kind': 'rail',
     'from': 1894, 'to': 1915, 'width': 3.0,
     'line': r7([[-77.63880, 37.60900], lidar[0], lidar[1]]),
     'train': {'cars': 5, 'at': 20, 'power': 'steam', 'kind': 'freight'},
     'note': 'The T&JR owned one freight locomotive (Board of Public Works reports 1897, 1898, 1901), '
             'thought from two faded photographs to be an old 0-6-0 switcher, sold with the mine assets in 1914 '
             '(Garlock). The reports list one coal car; the five cars drawn are illustrative, and so is where it stands.',
     'sources': [GARLOCK]},
    {'id': 'henrico-rr-train', 'name': 'Henrico Railroad coal train', 'kind': 'rail', 'from': 1882, 'to': 1885,
     'width': 3.0, 'line': r7(gaz['henrico-rr-grade-raintree']['geometry']['coordinates'][::-1]),
     'train': {'cars': 8, 'at': 200, 'power': 'steam', 'kind': 'freight'},
     'note': 'A loaded train bound for Lorraine on the bank past the Raintree pond. No record opened describes '
             "the Henrico Railroad's engines or cars: the train is illustrative.",
     'sources': [GARLOCK, HC4]},
    {'id': 'lorraine-co-train', 'name': 'A C&O train at Lorraine', 'kind': 'rail', 'from': 1889, 'to': 1922,
     'width': 3.0, 'line': r7([(-77.611, 37.565866), (-77.613602, 37.565877), (-77.615469, 37.566014), (-77.617188, 37.566337), (-77.618969, 37.567122), (-77.620558, 37.568101), (-77.622289, 37.568834), (-77.624489, 37.569258), (-77.62899, 37.569288)]),  # on the OSM line (way 169734074), east end first: the engine leads toward Richmond
     'train': {'cars': 10, 'at': 620, 'power': 'steam', 'kind': 'freight'},
     'note': 'The Richmond and Alleghany laid its line on the canal towpath in 1880; the C&O bought the R&A in '
             '1889 (virginiaplaces.org). Lorraine Station stood at the foot of today’s South Gaskins Road and was still in the '
             'Official Guide of June 1918; the west leg of the wye was taken up in January 1922 (Garlock). '
             'The train and its place on the line are illustrative.',
     'sources': [GARLOCK, 'https://www.virginiaplaces.org/rail/richmondalleghany.html']},
]

# --- What the Brymer map of 1896 draws at the works: buildings and shafts, as fitted (about +/-40-120 m). ---
B = 'Placed from the Brymer map of 1896, fitted to three shafts in the state AML inventory (residuals 40-120 m); size and height illustrative.'
for gid, name, w, d, h in [
    ('brymer1896-commissary', 'Commissary', 18, 10, 6),
    ('brymer1896-locomotive-house', 'Locomotive House', 24, 8, 6),
    ('brymer1896-hotel', 'Hotel', 20, 12, 8),
    ('brymer1896-eggette-plant', 'Eggette Plant', 30, 15, 9),
    ('brymer1896-coke-ovens', 'Coke ovens', 40, 8, 3),
    ('brymer1896-shaft-by-fan-house-coalbrook', 'Fan house, Coalbrook', 10, 8, 6),
]:
    lon, lat = pt(gid)
    features.append({'id': gid.replace('brymer1896-', 'b96-'), 'name': name, 'kind': 'landmark', 'from': 1882, 'to': 1915,
                     'ring': rect(lon, lat, w, d), 'height': h, 'note': B, 'sources': [BRYMER]})
for gid, name in [
    ('brymer1896-saunders-shaft', 'Saunders Shaft'), ('brymer1896-gayton-shaft', 'Gayton Shaft'),
    ('brymer1896-deep-shaft', 'Deep Shaft'), ('brymer1896-air-shaft', 'Air Shaft'),
    ('brymer1896-coalbrook-slope-head', 'Coalbrook Slope'),
]:
    lon, lat = pt(gid)
    features.append({'id': gid.replace('brymer1896-', 'b96-'), 'name': name + ' head house', 'kind': 'landmark',
                     'from': 1882, 'to': 1915, 'ring': rect(lon, lat, 8, 8), 'height': 12, 'note': B, 'sources': [BRYMER]})

# Today's map with the lost works over it: the same lines and works, switched on by `--with lost`.
for f in [f for f in features if 'train' not in f]:
    g = dict(f); g['id'] = f['id'] + '-today'; g['from'] = 2026; g.pop('to', None); g['switch'] = 'lost'
    g['note'] = 'Drawn over today\'s map where it stood (built with --with lost). ' + f['note']
    features.append(g)

OLD_ROADS = ['Broad Street', 'Three Chopt Road', 'Patterson Avenue', 'Quioccasin Road', 'Gayton Road', 'Pump Road', 'Church Road',
             'Cox Road', 'Gaskins Road', 'Pemberton Road', 'Sadler Road', 'River Road', 'Ashland Road']
rules = [
    {'where': {'tag': 'highway', 'is': ['motorway', 'motorway_link', 'trunk', 'trunk_link', 'primary_link', 'secondary_link', 'tertiary_link']}, 'eras': [[1944, None]],
     'note': 'Interstates, Route 288 and every ramp: not on the USGS sheets of 1936 and 1943 (approximate year).',
     'sources': [USGS1943M, USGS1943J, USGS1936G]},
    {'where': {'tag': 'amenity', 'is': ['parking']}, 'eras': [[1944, None]], 'note': 'Parking: later than the 1943 sheets (approximate).'},
    {'where': {'tag': 'natural', 'is': ['sand']}, 'eras': [[1944, None]], 'note': 'Sand in OSM here is golf bunkers and ball fields (approximate).'},
    {'where': {'tag': 'landuse', 'is': ['grass', 'recreation_ground', 'retail', 'commercial', 'industrial', 'residential']}, 'eras': [[1944, None]], 'note': 'Suburban land use: approximate.'},
    *[{'where': {'name': n}, 'eras': [[None, None]],
       'note': 'A road on the USGS sheets of 1936 and 1943; drawn in every scene, though some may be later than 1896 (approximate).',
       'sources': [USGS1943M, USGS1943J, USGS1936G]} for n in OLD_ROADS],
    {'where': {'tag': 'highway'}, 'eras': [[1944, None]],
     'note': 'Every other road: not on the USGS sheets of 1936 and 1943, so drawn from 1944 (the suburbs came after 1950; the year is approximate).',
     'sources': [USGS1943M, USGS1943J, USGS1936G]},
    {'where': {'tag': 'railway', 'is': ['abandoned', 'disused', 'razed', 'dismantled']}, 'eras': [],
     'note': 'Lines out of use today: today only.'},
    {'where': {'tag': 'railway'}, 'eras': [[1880, None]],
     'note': 'The Richmond and Alleghany laid its line along the James on the canal towpath in 1880 (Garlock).',
     'sources': [GARLOCK]},
    {'where': {'name': 'James River'}, 'eras': [[None, None]]},
    {'where': {'tag': 'water', 'is': ['river', 'stream']}, 'eras': [[None, None]]},
    {'where': {'tag': 'natural', 'is': ['water']}, 'eras': [[1944, None]],
     'note': 'Ponds and lakes: nearly all are later dams (the 1943 sheets show a few farm ponds); approximate.',
     'sources': [USGS1943M, USGS1943J, USGS1936G]},
    {'where': {'tag': 'leisure', 'is': ['golf_course', 'park', 'pitch', 'sports_centre', 'stadium', 'playground', 'garden', 'track', 'swimming_pool']}, 'eras': [[1944, None]],
     'note': 'Parks and courses of the suburbs: approximate.'},
]

hist = {
    'title': 'Coal in the west end, 1896 and today',
    'present': 2026,
    'railScale': 4,
    'about': 'Coal was mined along Tuckahoe Creek from the 1700s to 1914, and carried to the James at Lorraine.',
    'method': ('Buildings in Henrico are dated by the county assessor’s YEAR_BUILT; Goochland gives no year, so its '
               'buildings appear in today’s scene only. The coal works are placed from the Brymer map of 1896 fitted to '
               'the state abandoned-mine inventory, the railroads from the 2014 lidar and the USGS sheets of 1890 and '
               '1963-64, with guessed runs said so. Roads are those on the USGS sheets of 1936 and 1943. '
               'The map and its parts were made in code, in Claude sessions run by Chris Busse.'),
    'epochs': [
        {'year': 1896, 'title': 'The Carbon Hill mines', 'note': 'The year of the Brymer map: Gayton and Coalbrook working, the T&JR on standard gauge to Lorraine.'},
        {'year': 1883, 'title': 'The Henrico Railroad', 'note': "Barnum's line from the Deep Run pits to Lorraine, worked 1882-84."},
    ],
    'switches': {'lost': {'note': 'The coal railroads and the 1896 works drawn over today\'s map.'}},
    'features': features,
    'rules': rules,
    'dates': [
        {'id': 'w710602976', 'name': 'Nuckols Farm house (Locust Grove)', 'year': 1750,
         'source': 'Henrico County assessor, 3501 Gayton Hills Lane: YEAR_BUILT 1750; Henrico County Historical Society: "circa 1750 home of Israel Richmond Nuckols and Jane W. Nuckols who purchased it in 1849"',
         'note': "The county's own page (HP 33) gives the family's years, 1849 to 1972, and no date for the house; the year is the assessor's and the Society's, not confirmed. The farm's outbuildings share the parcel and are left undated."},
    ],
    'traced': [],
}
json.dump(hist, open('history/henrico-coal.json', 'w'), indent=1)
print(len(features), 'features,', len(rules), 'rules; tjrr', len(tjrr), 'points')
