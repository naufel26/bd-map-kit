#!/usr/bin/env python3
"""
Builds every file of the Bangladesh map kit from the geoBoundaries district file.

Data: geoBoundaries BGD ADM2 (Bangladesh Bureau of Statistics / OCHA ROAP), CC BY 3.0 IGO.

    python3 -I scripts/build.py source/geoBoundaries-BGD-ADM2_simplified.geojson
"""
import json
import math
import sys
from pathlib import Path

DISTRICTS = {
    "Dhaka": ("dhaka", "dhaka", ["ঢাকা"]),
    "Faridpur": ("faridpur", "dhaka", ["ফরিদপুর"]),
    "Gazipur": ("gazipur", "dhaka", ["গাজীপুর", "গাজিপুর"]),
    "Gopalganj": ("gopalganj", "dhaka", ["গোপালগঞ্জ"]),
    "Kishoreganj": ("kishoreganj", "dhaka", ["কিশোরগঞ্জ"]),
    "Madaripur": ("madaripur", "dhaka", ["মাদারীপুর", "মাদারিপুর"]),
    "Manikganj": ("manikganj", "dhaka", ["মানিকগঞ্জ"]),
    "Munshiganj": ("munshiganj", "dhaka", ["মুন্সীগঞ্জ", "মুন্সিগঞ্জ"]),
    "Narayanganj": ("narayanganj", "dhaka", ["নারায়ণগঞ্জ", "নারায়ণগঞ্জ"]),
    "Narsingdi": ("narsingdi", "dhaka", ["নরসিংদী", "নরসিংদি"]),
    "Rajbari": ("rajbari", "dhaka", ["রাজবাড়ী", "রাজবাড়ি", "রাজবাড়ী"]),
    "Shariatpur": ("shariatpur", "dhaka", ["শরীয়তপুর", "শরিয়তপুর", "শরীয়তপুর"]),
    "Tangail": ("tangail", "dhaka", ["টাঙ্গাইল"]),
    "Jamalpur": ("jamalpur", "mymensingh", ["জামালপুর"]),
    "Mymensingh": ("mymensingh", "mymensingh", ["ময়মনসিংহ", "ময়মনসিংহ"]),
    "Netrakona": ("netrokona", "mymensingh", ["নেত্রকোনা", "নেত্রকোণা"]),
    "Sherpur": ("sherpur", "mymensingh", ["শেরপুর"]),
    "Bandarban": ("bandarban", "chattogram", ["বান্দরবান"]),
    "Brahamanbaria": ("brahmanbaria", "chattogram", ["ব্রাহ্মণবাড়িয়া", "ব্রাহ্মণবাড়িয়া"]),
    "Chandpur": ("chandpur", "chattogram", ["চাঁদপুর"]),
    "Chittagong": ("chattogram", "chattogram", ["চট্টগ্রাম", "চট্টগ্রাম"]),
    "Comilla": ("cumilla", "chattogram", ["কুমিল্লা"]),
    "Cox's Bazar": ("coxsbazar", "chattogram", ["কক্সবাজার"]),
    "Feni": ("feni", "chattogram", ["ফেনী", "ফেনি"]),
    "Khagrachhari": ("khagrachhari", "chattogram", ["খাগড়াছড়ি", "খাগড়াছড়ি"]),
    "Lakshmipur": ("lakshmipur", "chattogram", ["লক্ষ্মীপুর"]),
    "Noakhali": ("noakhali", "chattogram", ["নোয়াখালী", "নোয়াখালী", "নোয়াখালি"]),
    "Rangamati": ("rangamati", "chattogram", ["রাঙামাটি", "রাঙ্গামাটি"]),
    "Bogra": ("bogura", "rajshahi", ["বগুড়া", "বগুড়া"]),
    "Joypurhat": ("joypurhat", "rajshahi", ["জয়পুরহাট", "জয়পুরহাট"]),
    "Naogaon": ("naogaon", "rajshahi", ["নওগাঁ"]),
    "Natore": ("natore", "rajshahi", ["নাটোর"]),
    "Nawabganj": ("chapainawabganj", "rajshahi", ["চাঁপাইনবাবগঞ্জ", "চাঁপাই নবাবগঞ্জ"]),
    "Pabna": ("pabna", "rajshahi", ["পাবনা"]),
    "Rajshahi": ("rajshahi", "rajshahi", ["রাজশাহী"]),
    "Sirajganj": ("sirajganj", "rajshahi", ["সিরাজগঞ্জ"]),
    "Bagerhat": ("bagerhat", "khulna", ["বাগেরহাট"]),
    "Chuadanga": ("chuadanga", "khulna", ["চুয়াডাঙ্গা", "চুয়াডাঙ্গা"]),
    "Jessore": ("jashore", "khulna", ["যশোর"]),
    "Jhenaidah": ("jhenaidah", "khulna", ["ঝিনাইদহ"]),
    "Khulna": ("khulna", "khulna", ["খুলনা"]),
    "Kushtia": ("kushtia", "khulna", ["কুষ্টিয়া", "কুষ্টিয়া"]),
    "Magura": ("magura", "khulna", ["মাগুরা"]),
    "Meherpur": ("meherpur", "khulna", ["মেহেরপুর"]),
    "Narail": ("narail", "khulna", ["নড়াইল", "নড়াইল"]),
    "Satkhira": ("satkhira", "khulna", ["সাতক্ষীরা"]),
    "Barguna": ("barguna", "barishal", ["বরগুনা"]),
    "Barisal": ("barishal", "barishal", ["বরিশাল"]),
    "Bhola": ("bhola", "barishal", ["ভোলা"]),
    "Jhalokati": ("jhalokathi", "barishal", ["ঝালকাঠি", "ঝালকাঠী"]),
    "Patuakhali": ("patuakhali", "barishal", ["পটুয়াখালী", "পটুয়াখালী"]),
    "Pirojpur": ("pirojpur", "barishal", ["পিরোজপুর"]),
    "Habiganj": ("habiganj", "sylhet", ["হবিগঞ্জ"]),
    "Maulvibazar": ("moulvibazar", "sylhet", ["মৌলভীবাজার"]),
    "Sunamganj": ("sunamganj", "sylhet", ["সুনামগঞ্জ"]),
    "Sylhet": ("sylhet", "sylhet", ["সিলেট"]),
    "Dinajpur": ("dinajpur", "rangpur", ["দিনাজপুর"]),
    "Gaibandha": ("gaibandha", "rangpur", ["গাইবান্ধা"]),
    "Kurigram": ("kurigram", "rangpur", ["কুড়িগ্রাম", "কুড়িগ্রাম"]),
    "Lalmonirhat": ("lalmonirhat", "rangpur", ["লালমনিরহাট"]),
    "Nilphamari": ("nilphamari", "rangpur", ["নীলফামারী"]),
    "Panchagarh": ("panchagarh", "rangpur", ["পঞ্চগড়", "পঞ্চগড়"]),
    "Rangpur": ("rangpur", "rangpur", ["রংপুর"]),
    "Thakurgaon": ("thakurgaon", "rangpur", ["ঠাকুরগাঁও"]),
}

DIVISIONS = {
    "dhaka": ["ঢাকা"],
    "chattogram": ["চট্টগ্রাম", "চট্টগ্রাম"],
    "rajshahi": ["রাজশাহী"],
    "khulna": ["খুলনা"],
    "barishal": ["বরিশাল"],
    "sylhet": ["সিলেট"],
    "rangpur": ["রংপুর"],
    "mymensingh": ["ময়মনসিংহ", "ময়মনসিংহ"],
}

DIVISION_EN = {
    "dhaka": "Dhaka", "chattogram": "Chattogram", "rajshahi": "Rajshahi", "khulna": "Khulna",
    "barishal": "Barishal", "sylhet": "Sylhet", "rangpur": "Rangpur", "mymensingh": "Mymensingh",
}
# muted, distinct division colours for bd-divisions.svg
DIVISION_FILL = {
    "dhaka": "#E9C46A", "chattogram": "#8AB17D", "rajshahi": "#E76F51", "khulna": "#2A9D8F",
    "barishal": "#90BEDE", "sylhet": "#B5838D", "rangpur": "#F4A261", "mymensingh": "#A3A380",
}
CREDIT_EN = "Map data: Bangladesh Bureau of Statistics / OCHA ROAP via geoBoundaries (CC BY 3.0 IGO)"
CREDIT_BN = "মানচিত্র: BBS/OCHA, geoBoundaries (CC BY 3.0 IGO)"

W = 1000  # SVG viewBox width; height follows the country's shape
TOLERANCE = 1.6  # Douglas-Peucker tolerance in viewBox units
GEO_TOLERANCE = 0.003  # in degrees (~300 m) for the simplified GeoJSON

ROOT = Path(__file__).resolve().parent.parent


def rings(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    return [ring for poly in polys for ring in poly[:1]]  # outer rings only (no lakes)


def dp(pts, tol):
    if len(pts) < 3:
        return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    dx, dy = x2 - x1, y2 - y1
    norm = math.hypot(dx, dy) or 1e-9
    i, dmax = 0, 0.0
    for k in range(1, len(pts) - 1):
        x, y = pts[k]
        d = abs(dy * x - dx * y + x2 * y1 - y2 * x1) / norm
        if d > dmax:
            i, dmax = k, d
    if dmax <= tol:
        return [pts[0], pts[-1]]
    return dp(pts[: i + 1], tol)[:-1] + dp(pts[i:], tol)


def simplify_ring(pts, tol):
    # a closed ring starts and ends on the same point: split it at the point farthest from the start
    far = max(range(len(pts)), key=lambda k: math.hypot(pts[k][0] - pts[0][0], pts[k][1] - pts[0][1]))
    return dp(pts[: far + 1], tol)[:-1] + dp(pts[far:], tol)


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


def svg_doc(H, body, style="", title=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
        f"<title>{title}</title>\n<desc>{CREDIT_EN}</desc>\n"
        + (f"<style>{style}</style>\n" if style else "")
        + body
        + "\n</svg>\n"
    )


def outlined(paths, fill, edge, edge_w=6):
    """A group drawn twice: a thick stroke under, then fill + same-colour stroke on top, which
    hides the seams between districts so only the group's outer edge shows."""
    under = "".join(f'<path d="{d}"/>' for d in paths)
    return (
        f'<g fill="{edge}" stroke="{edge}" stroke-width="{edge_w}" stroke-linejoin="round">{under}</g>'
        f'<g fill="{fill}" stroke="{fill}" stroke-width="1.2" stroke-linejoin="round">{under}</g>'
    )


def main(src):
    gj = json.loads(Path(src).read_text())
    allpts = [p for f in gj["features"] for r in rings(f["geometry"]) for p in r]
    lat0 = sum(p[1] for p in allpts) / len(allpts)
    kx = math.cos(math.radians(lat0))
    xs = [p[0] * kx for p in allpts]
    ys = [-p[1] for p in allpts]
    minx, miny = min(xs), min(ys)
    scale = W / (max(xs) - minx)
    H = round((max(ys) - miny) * scale)

    def proj(p):
        return ((p[0] * kx - minx) * scale, (-p[1] - miny) * scale)

    districts, features = [], []
    for f in gj["features"]:
        name = f["properties"]["shapeName"]
        key, division, bn = DISTRICTS[name]
        parts, geo_polys = [], []
        cx = cy = n = 0.0
        x0 = y0 = 1e9
        x1 = y1 = -1e9
        lon = lat = 0.0
        for ring in rings(f["geometry"]):
            pts = simplify_ring([proj(p) for p in ring], TOLERANCE)
            if len(pts) >= 4:
                parts.append("M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + "Z")
                for x, y in pts:
                    cx, cy, n = cx + x, cy + y, n + 1
                    x0, y0, x1, y1 = min(x0, x), min(y0, y), max(x1, x), max(y1, y)
            g = simplify_ring([tuple(p[:2]) for p in ring], GEO_TOLERANCE)
            if len(g) >= 4:
                g = [[round(a, 4), round(b, 4)] for a, b in g]
                if g[0] != g[-1]:
                    g.append(g[0])
                geo_polys.append([g])
                for a, b in g:
                    lon, lat = lon + a, lat + b
        npts = sum(len(p[0]) for p in geo_polys)
        d = {
            "key": key,
            "en": name.replace("Brahamanbaria", "Brahmanbaria").replace("Chittagong", "Chattogram")
            .replace("Comilla", "Cumilla").replace("Bogra", "Bogura").replace("Jessore", "Jashore")
            .replace("Barisal", "Barishal").replace("Nawabganj", "Chapainawabganj").replace("Netrakona", "Netrokona")
            .replace("Jhalokati", "Jhalokathi").replace("Maulvibazar", "Moulvibazar"),
            "enGeoBoundaries": name,
            "bn": bn[0],
            "bnAliases": bn,
            "division": division,
            "path": "".join(parts),
            "centroid": [round(cx / n), round(cy / n)],
            "bbox": [round(x0), round(y0), round(x1), round(y1)],
            "lonLat": [round(lon / npts, 4), round(lat / npts, 4)],
        }
        districts.append(d)
        features.append({
            "type": "Feature",
            "properties": {k: d[k] for k in ("key", "en", "bn", "division")}
            | {"divisionEn": DIVISION_EN[division], "divisionBn": DIVISIONS[division][0]},
            "geometry": {"type": "MultiPolygon", "coordinates": geo_polys},
        })
    districts.sort(key=lambda d: d["key"])
    features.sort(key=lambda f: f["properties"]["key"])

    divisions = []
    for key, bn in DIVISIONS.items():
        ds = [d for d in districts if d["division"] == key]
        box = [min(d["bbox"][0] for d in ds), min(d["bbox"][1] for d in ds),
               max(d["bbox"][2] for d in ds), max(d["bbox"][3] for d in ds)]
        divisions.append({
            "key": key, "en": DIVISION_EN[key], "bn": bn[0], "bnAliases": bn,
            "districts": [d["key"] for d in ds], "bbox": box,
            "centroid": [round(sum(d["centroid"][0] for d in ds) / len(ds)),
                         round(sum(d["centroid"][1] for d in ds) / len(ds))],
        })

    meta = {"width": W, "height": H, "projection": f"equirectangular, x scaled by cos({lat0:.3f}°)",
            "creditEn": CREDIT_EN, "creditBn": CREDIT_BN,
            "source": "https://www.geoboundaries.org (BGD ADM2, simplified)", "license": "CC BY 3.0 IGO"}

    # ---- data
    write("data/districts.json", json.dumps(districts, ensure_ascii=False, indent=1))
    write("data/divisions.json", json.dumps(divisions, ensure_ascii=False, indent=1))
    write("data/map.json", json.dumps(meta, ensure_ascii=False, indent=1))
    write("geojson/bd-districts.geojson", json.dumps(
        {"type": "FeatureCollection", "name": "bd-districts", "attribution": CREDIT_EN, "features": features},
        ensure_ascii=False, separators=(",", ":")))

    # ---- SVGs
    style = (".district{fill:#D9D6CE;stroke:#fff;stroke-width:1.5;stroke-linejoin:round}"
             ".district:hover{fill:#F2C924}")
    body = "\n".join(
        f'<path id="{d["key"]}" class="district" data-division="{d["division"]}" d="{d["path"]}">'
        f'<title>{d["bn"]} · {d["en"]}</title></path>' for d in districts)
    write("svg/bd-districts.svg", svg_doc(H, body, style, "Bangladesh: 64 districts"))

    labels = "".join(
        f'<text x="{v["centroid"][0]}" y="{v["centroid"][1]}" text-anchor="middle" '
        f'font-family="Hind Siliguri, Noto Sans Bengali, sans-serif" font-weight="700" font-size="34" '
        f'fill="#191919">{v["bn"]}</text>' for v in divisions)
    body = "".join(
        f'<g id="{v["key"]}">' + outlined([d["path"] for d in districts if d["division"] == v["key"]],
                                          DIVISION_FILL[v["key"]], "#ffffff") + "</g>" for v in divisions)
    inner = "".join(f'<path d="{d["path"]}"/>' for d in districts)
    body += f'<g fill="none" stroke="#000" stroke-opacity=".12" stroke-width="1">{inner}</g>' + labels
    write("svg/bd-divisions.svg", svg_doc(H, body, "", "Bangladesh: 8 divisions"))
    write("svg/bd-divisions-nolabels.svg", svg_doc(H, body.replace(labels, ""), "", "Bangladesh: 8 divisions"))

    allp = [d["path"] for d in districts]
    write("svg/bd-outline.svg", svg_doc(H, outlined(allp, "#191919", "#191919", 1.5), "", "Bangladesh"))

    def highlight(lit, title, dark):
        base, hi, edge = ("#2B2B2B", "#F2C924", "#0D0D0D") if dark else ("#D9D6CE", "#F2C924", "#FFFFFF")
        body = "\n".join(
            f'<path id="{d["key"]}" d="{d["path"]}" fill="{hi if d["key"] in lit else base}" '
            f'stroke="{edge}" stroke-width="1.5" stroke-linejoin="round"/>' for d in districts)
        return svg_doc(H, body, "", title)

    for theme, dark in (("light", False), ("dark", True)):
        for d in districts:
            write(f"svg/districts/{theme}/{d['key']}.svg", highlight({d["key"]}, f"{d['bn']} · {d['en']}", dark))
        for v in divisions:
            write(f"svg/divisions/{theme}/{v['key']}.svg",
                  highlight(set(v["districts"]), f"{v['bn']} বিভাগ · {v['en']} Division", dark))

    # ---- JS module (ESM, no dependencies)
    js = (
        "// Generated by scripts/build.py: do not edit. Bangladesh map kit.\n"
        f"// {CREDIT_EN}. Credit it wherever the map is shown.\n"
        f"export const BD_MAP = {json.dumps(meta, ensure_ascii=False)}\n"
        f"export const BD_DIVISIONS = {json.dumps(divisions, ensure_ascii=False)}\n"
        f"export const BD_DISTRICTS = {json.dumps(districts, ensure_ascii=False, separators=(',', ':'))}\n"
        + JS_HELPERS
    )
    write("js/bd-map.js", js)
    print(f"{W}x{H}", len(districts), "districts", len(divisions), "divisions")


JS_HELPERS = r"""
const byKey = new Map(BD_DISTRICTS.map((d) => [d.key, d]))
export const district = (key) => byKey.get(key)
export const division = (key) => BD_DIVISIONS.find((v) => v.key === key)

/** Districts and divisions named in a Bangla (or English) text, e.g. a news story. */
export function findPlaces(text) {
  const lower = text.toLowerCase()
  const districts = BD_DISTRICTS.filter(
    (d) => d.bnAliases.some((n) => text.includes(n)) || new RegExp(`\\b${d.en.toLowerCase()}\\b`).test(lower),
  ).map((d) => d.key)
  const divisions = BD_DIVISIONS.filter(
    (v) => v.bnAliases.some((n) => text.includes(`${n} বিভাগ`)) || lower.includes(`${v.en.toLowerCase()} division`),
  ).map((v) => v.key)
  return { districts, divisions }
}

/** Bounding box [x0, y0, x1, y1] of some districts (map units). */
export function bboxOf(keys) {
  const ds = keys.map((k) => byKey.get(k)).filter(Boolean)
  if (!ds.length) return [0, 0, BD_MAP.width, BD_MAP.height]
  return [
    Math.min(...ds.map((d) => d.bbox[0])),
    Math.min(...ds.map((d) => d.bbox[1])),
    Math.max(...ds.map((d) => d.bbox[2])),
    Math.max(...ds.map((d) => d.bbox[3])),
  ]
}

/** An SVG viewBox string that zooms on some districts with padding (fraction of their size). */
export function viewBoxFor(keys, pad = 0.6) {
  const [x0, y0, x1, y1] = bboxOf(keys)
  const w = (x1 - x0) * (1 + 2 * pad)
  const h = (y1 - y0) * (1 + 2 * pad)
  const s = Math.max(w, h)
  const r = (n) => Math.round(n * 10) / 10
  return `${r((x0 + x1) / 2 - s / 2)} ${r((y0 + y1) / 2 - s / 2)} ${r(s)} ${r(s)}`
}
"""

if __name__ == "__main__":
    main(sys.argv[1])
