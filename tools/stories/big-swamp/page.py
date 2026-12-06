#!/usr/bin/env python3
"""Write the Big Swamp page, pages/big-swamp.md, from story.md and the Henrico coal research.

    python3 tools/stories/big-swamp/page.py

{{places}} lists the gazetteer entries inside the first box (`first_box`), and {{sources}} the
research sources plus those opened for this page. Shares its helpers with
tools/stories/henrico-coal/page.py. Made with Claude.
"""
import importlib.util
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
spec = importlib.util.spec_from_file_location('coal', os.path.join(ROOT, 'tools/stories/henrico-coal/page.py'))
coal = importlib.util.module_from_spec(spec); spec.loader.exec_module(coal)

EXTRA = [
    ('Henrico, names', 'County of Henrico, "Names and Places in Henrico" (Broad Street Road, Short Pump, Tuckahoe, Gayton Road)', '<https://henrico.gov/history/names-places-in-henrico>', 'County page; cited briefly'),
    ('Henrico, Nuckols Farm', 'County of Henrico, "Nuckols Farm" (HP 33, formerly Locust Grove), location and timeline pages', '<https://henrico.gov/locations/nuckols>; <https://henrico.us/locations/nuckols/>', 'County page; cited briefly'),
    ('HCHS, Nuckols House', 'Henrico County Historical Society, "Three Chopt District Historic Sites: Nuckols House"', '<https://henricohistoricalsociety.org/threechopt.nuckolshouse.html>', 'Cited briefly; photographs not used'),
    ('Henrico parcels', 'County of Henrico, Tax Parcels and CAMA Data (External), FeatureServer layer 0: YEAR_BUILT, SUBDIVISION_NAME, BUILDING_NAME, queried December 6, 2026 for the parcels inside the four roads (each parcel counted once; the layer returns some twice)', '<https://portal.henrico.gov/mapping/rest/services/Layers/Tax_Parcels_and_CAMA_Data_External/FeatureServer/0>', 'County data; counts only'),
    ('Henrico, Tuckahoe Creek Park', 'County of Henrico, "Tuckahoe Creek Park" project page', '<https://henrico.gov/projects/tuckahoe-creek-park/>', 'County page; cited briefly'),
    ('Henrico, Tuckahoe Creek Park study 2024', 'County of Henrico, "Tuckahoe Creek Park Study for Potential Boardwalk/Trail Extension, Phase 2", map sheets, 2024 (label "Big Swamp")', '<https://henrico.gov/assets/TuckahoeCreekProposals2024-FullMap.pdf>', 'County map; not reproduced'),
    ('Henrico 2023', 'County of Henrico, "Honoring the \'O\'Bannon Way,\' Tuckahoe Creek boardwalk named for Supervisor Pat O\'Bannon", June 2023', '<https://henrico.us/news/2023/06/honoring-the-obannon-way-tuckahoe-creek-boardwalk-named-for-supervisor-pat-obannon/>', 'Cited briefly'),
    ('Henrico Citizen 2025', '"Henrico\'s Tuckahoe Creek Park to expand thanks to land donations", Henrico Citizen, April 2025', '<https://henricocitizen.com/henricos-tuckahoe-creek-park-to-expand-thanks-to-land-donations>', 'Cited briefly'),
    ('Henrico, rezoning C-109C-86', 'County of Henrico, rezoning case C-109C-86, 1986 ("proposed Lauderdale Drive extended")', '<https://henrico.gov/pdfs/planning/proffers/1986/c-109c-86.pdf>', 'County record; cited briefly'),
    ('Henrico, rezoning C-79C-88', 'County of Henrico, rezoning case C-79C-88, 1988 ("proposed Lauderdale Drive")', '<https://henrico.gov/pdfs/planning/proffers/1988/c-79c-88.pdf>', 'County record; cited briefly'),
    ('Roads to the Future', 'Scott M. Kozel, "Route VA-288 Construction" pages (December 2003, January 2004)', '<https://roadstothefuture.com/VA288_Construction_Dec03.html>; <https://roadstothefuture.com/VA288_Construction_Jan04.html>', 'Cited briefly; photographs not used'),
    ('Baptist News', '"Lakewood Manor Baptist Retirement Community ... will celebrate its 30 year anniversary", Religious Herald / Baptist News Global', '<https://baptistnews.com/?p=17783>', 'Cited briefly'),
    ('Timmons, Lakewood', 'Timmons Group, "Lakewood Manor" project page', '<https://www.timmons.com/?p=6238>', 'Cited briefly'),
    ('RichmondBizSense 2018', '"Bill Goodwin\'s firm eyes 400-plus homes in Goochland", RichmondBizSense, May 2, 2018', '<https://richmondbizsense.com/2018/05/02/bill-goodwins-firm-eyes-400-plus-homes-goochland/>', 'Cited briefly'),
    ('RichmondBizSense 2015', '"Hardywood deal marks big win for office park", RichmondBizSense, July 21, 2015', '<https://richmondbizsense.com/2015/07/21/hardywood-deal-marks-big-win-for-office-park-2/>', 'Cited briefly'),
]


def main():
    coal.EXTRA = coal.EXTRA + EXTRA
    pl, n = coal.places(only=lambda p: bool(p.get('first_box')))
    so, k = coal.sources()
    text = open(os.path.join(HERE, 'story.md')).read()
    text = re.sub(r'<!--.*?-->\n?', '', text, flags=re.S)
    # List only the sources this page cites, in its text or its places table.
    cited = {re.sub(r'\s+', ' ', x) for x in re.findall(r'\[([^\[\]]+)\]\(#sources\)', text)}
    so_lines = [l for l in so.split('\n') if any(l.startswith(f'- **{c}**') for c in cited) or re.match(r'- \*\*(.+?)\*\*', l) and re.match(r'- \*\*(.+?)\*\*', l)[1] in pl]
    so, k = '\n'.join(so_lines), len(so_lines)
    text = text.replace('{{places}}', pl).replace('{{sources}}', so)
    assert not re.findall(r'\{\{(\w+)\}\}', text)
    names = {re.sub(r'\s+', ' ', x) for x in re.findall(r'\[([^\[\]]+)\]\(#sources\)', text)}
    known = set(coal.LABEL.values()) | {e[0] for e in coal.EXTRA}
    missing = sorted(names - known)
    assert not missing, f'cited but not in sources: {missing}'
    open(os.path.join(ROOT, 'pages/big-swamp.md'), 'w').write(text)
    words = len(re.findall(r"[A-Za-z][A-Za-z'’-]*", text.split('## Every place')[0].split('\n---\n', 1)[-1]))
    print(f'wrote pages/big-swamp.md: {n} places, {k} sources, about {words} words before the table')


if __name__ == '__main__':
    main()
