"""Makes src/cities.txt, the list of cities inside the page. Only needed to refresh the list.

    python3 src/cities.py cities15000.txt ne_10m_populated_places.geojson

- cities15000.txt: GeoNames, CC BY 4.0, https://download.geonames.org/export/dump/
- ne_10m_populated_places.geojson: Natural Earth, public domain, https://github.com/nvkelso/natural-earth-vector

It keeps every capital (GeoNames code PPLC), every city of about 500,000 people or more (alone or with its suburbs), the city that
each time zone is named after, and smaller cities in the countries listed in SMALLER. Largest first, one per line: English name|French name if different|country|latitude|longitude,
in tenths of a degree, which moves the sun by less than a minute.
"""
import collections, json, math, pathlib, sys, unicodedata
SMALLER = {"CH": 25e3, "LI": 5e3, "LU": 30e3, "FR": 1e5, "BE": 1e5}
plain = lambda s: "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).replace("ʻ", "'").replace("’", "'").lower().strip()
km = lambda a, b, c, d: 111 * math.hypot(a - c, ((b - d + 180) % 360 - 180) * math.cos(math.radians(a)))

near = [f["properties"] for f in json.load(open(sys.argv[2], encoding="utf-8"))["features"]]
grid = collections.defaultdict(list)
for p in near:
    grid[round(p["LATITUDE"]), round(p["LONGITUDE"])].append(p)
rows = []
for r in (l.rstrip("\n").split("\t") for l in open(sys.argv[1], encoding="utf-8")):
    name, alt, lat, lon, code, cc, pop = r[1], r[3], float(r[4]), float(r[5]), r[7], r[8], int(r[14])
    if code == "PPLX":
        continue
    known = {plain(a) for a in alt.split(",") + [name, r[2]]}
    # the same place in Natural Earth, for its English and French names; a name counts only if GeoNames knows it too
    same = [p for y in (-1, 0, 1) for x in (-1, 0, 1) for p in grid[round(lat) + y, round(lon) + x]
            if km(lat, lon, p["LATITUDE"], p["LONGITUDE"]) < 40 and {plain(p[k] or "") for k in ("NAME", "NAME_EN", "NAMEASCII")} & known]
    p = min(same, key=lambda p: km(lat, lon, p["LATITUDE"], p["LONGITUDE"]), default=None)
    en, fr, around = name, name, 0
    if p:
        en = p["NAME_EN"] if plain(p["NAME_EN"]) in known else name
        fr = p["NAME_FR"] if plain(p["NAME_FR"]) in known else en
        around = p["POP_MAX"]
    own = plain(r[17].split("/")[-1].replace("_", " ")) in (plain(name), plain(r[2]))   # the city its time zone is named after
    if code == "PPLC" or own or max(pop, around) >= 5e5 or pop >= SMALLER.get(cc, 9e9):
        rows.append([code == "PPLC" or own, max(pop, around), pop, en.replace("’", "'"), fr.replace("’", "'"), cc, lat, lon])
rows.sort(key=lambda r: (-r[1], -r[2], r[3]))
kept, seen = [], set()
for always, _, pop, en, fr, cc, lat, lon in rows:   # leaves out suburbs, and the smaller of two cities with one name
    if (en, cc) in seen or not always and any(km(lat, lon, k[3], k[4]) < 10 for k in kept):
        continue
    seen.add((en, cc))
    kept.append((en, fr, cc, lat, lon))
out = pathlib.Path(__file__).with_name("cities.txt")
out.write_text("".join(f"{en}|{'' if fr == en else fr}|{cc}|{round(lat * 10)}|{round(lon * 10)}\n" for en, fr, cc, lat, lon in kept), encoding="utf-8")
print(len(kept), "cities,", out.stat().st_size, "bytes")
