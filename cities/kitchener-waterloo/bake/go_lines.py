"""Add GO rail and bus shapes that actually enter this city.

The worldwide shapes step keeps the most-used shape of each route and direction.
On GO's Kitchener line those trips often turn back in Toronto, so the line that
reaches Kitchener is dropped. GO buses 30 and 31 also share short names with GRT
routes, so their corridors can be skipped. This step reads the same GO zip
already fetched for the bake and writes KI rail and GO bus shapes 17, 25, 30
and 31 that cross the city bounds.
"""
import csv, glob, gzip, hashlib, io, json, os, re, sys, zipfile
import numpy as np
import shapely
from shapely.geometry import box
from scipy import ndimage

sys.path.insert(0, os.path.join(os.environ['ROOT'], 'tools', 'bake'))
from geo import CELL, E, GH, GN0, GW, GX0, N, N0, N1, S, W, X0, X1, fwd

GEO, OUT = sys.argv[1:3]

def go_zip(geo):
    for path in sorted(glob.glob(os.path.join(geo, 'misc', 'gtfs_*.zip'))):
        try:
            z = zipfile.ZipFile(path)
            if 'routes.txt' not in z.namelist():
                continue
            rd = csv.DictReader(io.TextIOWrapper(z.open('routes.txt'), 'utf-8-sig'))
            if any(r.get('route_short_name') == 'KI' and r.get('route_type') == '2' for r in rd):
                return path
        except zipfile.BadZipFile:
            continue
    raise SystemExit('no GO GTFS zip with the Kitchener rail route was found')

ZIP = go_zip(GEO)

_h = gzip.open(OUT + '/height.bin.gz').read()
if _h[:4] == b'LBH2':
    _n = GH * GW
    _z = np.frombuffer(_h, 'u1', _n, 4).astype('i4') | (np.frombuffer(_h, 'u1', _n, 4 + _n).astype('i4') << 8)
    _d = ((_z >> 1) ^ -(_z & 1)).astype('i2').astype('i4')
    HG = np.cumsum(np.cumsum(_d).astype('i2').astype('i4').reshape(GH, GW), axis=1).astype('i2') / 16
else:
    HG = np.frombuffer(_h, '<i2').reshape(GH, GW) / 16

def height(x, n):
    fx = np.clip((np.asarray(x) - GX0) / CELL, 0, GW - 1.001)
    fn = np.clip((np.asarray(n) - GN0) / CELL, 0, GH - 1.001)
    i, j = fx.astype(int), fn.astype(int)
    a, b = fx - i, fn - j
    return (HG[j, i] * (1 - a) + HG[j, i + 1] * a) * (1 - b) + (HG[j + 1, i] * (1 - a) + HG[j + 1, i + 1] * a) * b

LIMIT = box(X0 - 2000, N0 - 2000, X1 + 2000, N1 + 2000)

def clip_ls(g):
    r = shapely.intersection(g, LIMIT)
    for p in shapely.get_parts(r):
        if p.geom_type == 'LineString' and p.length > 80:
            yield p
        elif p.geom_type in ('MultiLineString', 'GeometryCollection'):
            yield from clip_ls(p)

z = zipfile.ZipFile(ZIP)
rd = lambda f: csv.DictReader(io.TextIOWrapper(z.open(f), 'utf-8-sig'))
all_routes = {r['route_id']: r for r in rd('routes.txt')}
rail_routes = {rid: r for rid, r in all_routes.items() if r.get('route_short_name') == 'KI' and r.get('route_type') == '2'}
bus_shorts = {'17', '25', '30', '31'}
bus_routes = {rid: r for rid, r in all_routes.items() if r.get('route_short_name') in bus_shorts and r.get('route_type') == '3'}
if not rail_routes:
    raise SystemExit('GO GTFS has no Kitchener rail route KI')
if len({r.get('route_short_name') for r in bus_routes.values()}) < 4:
    raise SystemExit('GO GTFS is missing one of bus routes 17, 25, 30, 31')

want_rail, want_bus = {}, {}
for t in rd('trips.txt'):
    sid = t.get('shape_id')
    if not sid:
        continue
    if t['route_id'] in rail_routes:
        want_rail.setdefault(sid, set()).add(t['route_id'])
    if t['route_id'] in bus_routes:
        want_bus.setdefault(sid, set()).add(bus_routes[t['route_id']].get('route_short_name'))

need = set(want_rail) | set(want_bus)
pts = {sid: [] for sid in need}
for r in rd('shapes.txt'):
    sid = r['shape_id']
    if sid in pts:
        pts[sid].append((int(r['shape_pt_sequence']), float(r['shape_pt_lon']), float(r['shape_pt_lat'])))

shapes = json.load(open(OUT + '/shapes.json'))
rail = shapes.setdefault('rail', {})
bus = shapes.setdefault('bus', {})
for rid in rail_routes:
    if rid in rail:
        rail[rid]['lines'] = []
added = 0
added_bus = 0
seen = []
seen_bus = {short: [] for short in bus_shorts}

def existing_bus_line(short, g):
    for prev in seen_bus[short]:
        if g.hausdorff_distance(prev) < 40:
            return True
    for row in bus.get(short) or []:
        n = (len(row) - 1) // 3
        if n < 2:
            continue
        coords = [(row[1 + i * 3], -row[2 + i * 3]) for i in range(n)]
        try:
            if g.hausdorff_distance(shapely.LineString(coords)) < 40:
                return True
        except Exception:
            continue
    return False

for sid, v in pts.items():
    if len(v) < 2:
        continue
    a = np.array(sorted(v))
    if a[:, 1].max() < W - 0.05 or a[:, 1].min() > E + 0.05 or a[:, 2].max() < S - 0.05 or a[:, 2].min() > N + 0.05:
        continue
    x, n = fwd(a[:, 1], a[:, 2])
    raw = shapely.LineString(np.column_stack([x, n]))
    for seg in clip_ls(raw):
        g = seg.simplify(4)
        if sid in want_rail:
            if any(g.hausdorff_distance(o) < 40 for o in seen):
                continue
            seen.append(g)
            m = max(2, int(g.length / 40) + 1)
            p = shapely.get_coordinates(shapely.line_interpolate_point(g, np.linspace(0, g.length, m)))
            yy = ndimage.gaussian_filter1d(height(p[:, 0], p[:, 1]) + 0.4, 1.5, mode='nearest')
            line = [round(float(val), 1) for row in zip(p[:, 0], -p[:, 1], yy, np.zeros(len(p), int)) for val in row]
            for rid in want_rail[sid]:
                r = rail_routes[rid]
                col = '#' + r['route_color'] if re.fullmatch(r'[0-9A-Fa-f]{6}', r.get('route_color') or '') else '#7a5ea8'
                R = rail.setdefault(rid, dict(color=col, name=r.get('route_long_name') or 'Kitchener', type='commuter', lines=[]))
                R['lines'].append(line)
                added += 1
        if sid in want_bus:
            coords = shapely.get_coordinates(g)
            L_ = []
            for cx, cy in coords:
                L_ += [int(round(cx)), int(round(-cy)), -1]
            for short in want_bus[sid]:
                if existing_bus_line(short, g):
                    continue
                seen_bus[short].append(g)
                bus.setdefault(short, []).append([0] + L_)
                added_bus += 1

if not added:
    raise SystemExit('no GO Kitchener rail shape entered the city bounds')

json.dump(shapes, open(OUT + '/shapes.json', 'w'), separators=(',', ':'))
meta = json.load(open(OUT + '/meta.json'))
H = hashlib.sha256()
import glob
fs = [f for k in 'gfbmlt' for f in glob.glob(f'{OUT}/{k}/*.gz')]
for f in sorted(fs) + [OUT + '/height.bin.gz', OUT + '/shore.bin.gz', OUT + '/shapes.json', OUT + '/places.json']:
    H.update(open(f, 'rb').read())
meta['v'] = H.hexdigest()[:10]
json.dump(meta, open(OUT + '/meta.json', 'w'), separators=(',', ':'))
for f in ('meta.json', 'places.json', 'shapes.json'):
    open(f'{OUT}/{f}.gz', 'wb').write(gzip.compress(open(f'{OUT}/{f}', 'rb').read(), 9, mtime=0))
print(f'GO Kitchener rail: {added} clipped lines, GO bus corridors added: {added_bus}, city version {meta["v"]}', flush=True)
