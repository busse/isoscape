# Data layers (WGS84 GeoJSON), fetched December 6, 2026

| File | From | License |
|---|---|---|
| box.geojson | OpenStreetMap road centerlines of US 250, Lauderdale Dr, VA 6, VA 288 via Overpass; enclosed face computed by `../tools/box.py` | ODbL 1.0, (c) OpenStreetMap contributors |
| tiger-counties-henrico-goochland.geojson | US Census TIGERweb State_County layer 1, GEOID 51087 and 51075 | public domain (US Government) |
| va-energy-aml-points-box-1500m.geojson | Virginia Energy AML MapServer layer 1 (Point Features), every point inside the box or within 1.5 km of it, full precision, all attributes; `_box` says inside or the distance outside | none stated (Commonwealth of Virginia); service disclaimer: "presented for representational use only" |
| va-energy-aml-areas-box-1500m.geojson | same service, layer 3 (Area Features) | as above |
| va-energy-aml-projects-box-1500m.geojson | layer 5 (Project Sites) | as above |
| va-energy-aml-problem-areas-box-1500m.geojson | layer 6 (Problem Areas) | as above |
| va-energy-aml-lines-box-1500m.geojson | layer 2 (Linear Features): none within 1.5 km | as above |

Queries: `query?where=1=1&geometry=-77.75,37.54,-77.55,37.70&geometryType=esriGeometryEnvelope&inSR=4326&outFields=*&outSR=4326&f=geojson`, then clipped to the box plus 1.5 km.
