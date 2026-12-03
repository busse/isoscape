# Small vector layers (WGS84 GeoJSON), fetched December 3, 2026

| File | From | License |
|---|---|---|
| osm-below-grade-from-caches.geojson | OpenStreetMap ways with tunnel=*, layer<0 or covered waterways, pulled from isoscape's caches data/richmond-downtown and data/richmond-i195-rocketts by `../tools/osm_below_grade.py` (Overpass was down) | ODbL 1.0, (c) OpenStreetMap contributors |
| city-tunnel-cso4-5-centerline.geojson | https://services1.arcgis.com/k3vhq11XkBNeeOfM/arcgis/rest/services/Tunnel/FeatureServer/0 (only TUN-CL lines; shaft entities dropped) | none stated (City of Richmond) |
| city-cso-outfalls.geojson | .../CSO_Outfalls/FeatureServer/0 | none stated |
| city-shockoe-hill-burying-ground-district.geojson | .../ShockoeHillBuryingGroundHistoricDistrict/FeatureServer/44 | none stated |
| city-5th-street-cemetery.geojson | .../5th_Street_Cemetery/FeatureServer/0 | none stated |
| city-trolley-map-1930.geojson | .../Richmond_Trolley_Map_1930/FeatureServer/0 | none stated |
| city-stream-lines-shockoe-cannons-gillies-almond.geojson | .../Stream_Lines/FeatureServer/0, four streams only | none stated |
| usgs-nhd-named-flowlines.geojson | https://hydro.nationalmap.gov/arcgis/rest/services/nhd/MapServer/6 (named Richmond streams; NHD has no underground-conduit flowlines here) | public domain |
| va-energy-aml-summary-grid-0.02deg.geojson | counts per 0.02-degree cell from https://energy.virginia.gov/gis/rest/services/AML/AML/MapServer/1; raw points not kept | none stated (state) |

City layers are queried with `query?where=1=1&outFields=*&outSR=4326&f=geojson`; their native CRS is EPSG:2284 (Virginia South, US ft) except where the service says 3857.
| city-tunnel-cso4-5-full-layer.geojson | the whole City "Tunnel" layer, shaft and structure entities included | none stated |
| va-energy-aml-points-raw.geojson | all 842 Virginia Energy AML points in the basin box, with their comments | none stated (state) |
| usgs-nhd-james-and-basin-streams.geojson | NHD flowlines for the James and basin creeks, simplified (maxAllowableOffset 0.0003) | public domain |

The two "raw" files were added on December 3, 2026 (15:47) at Chris's direction ("total coverage";
everything here is from public sources; redaction is decided later). They are what the agencies
publish. They are marked sensitive in the map and in `../for-chris.md`.
