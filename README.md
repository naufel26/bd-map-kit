# বাংলাদেশ মানচিত্র কিট · Bangladesh map kit

The 64 districts and 8 divisions of Bangladesh as SVGs, JSON data, GeoJSON, a dependency-free JS
module and a React component. Bangla names include the spelling variants found in news text.
Taken from the reel infographics of [Matra News](https://matra365.com).

![preview](preview.png)

## Licence: credit the data

Boundaries: **geoBoundaries BGD ADM2** (Bangladesh Bureau of Statistics / OCHA ROAP),
**CC BY 3.0 IGO**. You may use, modify and redistribute them commercially, but show this credit
wherever the map appears:

- English: `Map data: Bangladesh Bureau of Statistics / OCHA ROAP via geoBoundaries (CC BY 3.0 IGO)`
- বাংলা: `মানচিত্র: BBS/OCHA, geoBoundaries (CC BY 3.0 IGO)`

Both are in `data/map.json` and in `BD_MAP.creditEn` / `BD_MAP.creditBn`. The maps are simplified
for graphics: don't use them for legal or survey boundaries.

## Contents

| Path | What |
| --- | --- |
| `svg/bd-districts.svg` | 64 districts, each `<path id="dhaka" class="district" data-division="dhaka">`, restyle with CSS |
| `svg/bd-divisions.svg`, `bd-divisions-nolabels.svg` | 8 divisions in colour (with/without Bangla labels) |
| `svg/bd-outline.svg` | Country silhouette |
| `svg/districts/{light,dark}/<key>.svg` | One district highlighted in yellow (64 × 2 themes) |
| `svg/divisions/{light,dark}/<key>.svg` | One division highlighted (8 × 2) |
| `data/districts.json` | key, en, bn, bnAliases, division, SVG path, centroid, bbox, lonLat |
| `data/divisions.json` | key, en, bn, bnAliases, districts, bbox, centroid |
| `data/map.json` | map size (1000 × 1414 units), projection, credits |
| `geojson/bd-districts.geojson` | Simplified lon/lat polygons (~300 m) for Leaflet, Mapbox, d3, QGIS |
| `js/bd-map.js` + `.d.ts` | ESM module: data + `findPlaces`, `bboxOf`, `viewBoxFor`, `district`, `division` |
| `react/BdMap.tsx` | `<BdMap/>` component: highlight, zoom, pin, label, light/dark, click |
| `scripts/build.py` | Rebuilds everything from `source/` (Python 3 standard library only) |

Keys are lowercase current spellings: `chattogram`, `cumilla`, `bogura`, `jashore`, `barishal`,
`moulvibazar`, `coxsbazar`, `chapainawabganj`, `netrokona`, `brahmanbaria`, `jhalokathi` …

## Use

Plain HTML: `<img src="svg/districts/light/sylhet.svg" alt="সিলেট">`, or inline
`bd-districts.svg` and style it:

```css
.district { fill: #ddd; }
#moulvibazar, [data-division="khulna"] { fill: #F2C924; }
```

JavaScript:

```js
import { findPlaces, viewBoxFor, BD_DISTRICTS } from './js/bd-map.js'

findPlaces('মৌলভীবাজারের শ্রীমঙ্গলে… খুলনা বিভাগে')
// → { districts: ['khulna', 'moulvibazar'], divisions: ['khulna'] }
```

React:

```tsx
import { BdMap } from './react/BdMap'

<BdMap highlight={['moulvibazar']} zoom pin label="শ্রীমঙ্গল" />
<BdMap division="sylhet" theme="dark" />
<BdMap onSelect={(d) => alert(d.bn)} credit="en" />
```

Map units are a 1000 × 1414 box (equirectangular, x scaled by cos 23.8°). To place a lon/lat
point on the SVG, use the GeoJSON with your own projection, or the same transform as `build.py`.

## Rebuild

```
python3 -I scripts/build.py source/geoBoundaries-BGD-ADM2_simplified.geojson
```

Change `TOLERANCE` (SVG detail), `GEO_TOLERANCE` (GeoJSON detail), the colours or the Bangla aliases
in `build.py`.
