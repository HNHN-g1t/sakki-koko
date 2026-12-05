"""世界地図のデータ data/paths.json を作る。

元データ（どちらも npm にある。リポジトリには入れない）:
  - world-atlas 2.x の countries-50m.json（Natural Earth 1:50m 国境。public domain）
  - world-countries 5.x の countries.json（国の地域分け。ODbL。州の色分けにだけ使う）

使い方:
  cd /tmp && npm pack world-atlas@2 world-countries@5 && 2つの tgz を別々のフォルダに展開
  python3 tools/build_world.py <countries-50m.json> <countries.json>

図法はミラー図法。日本が中心（中央経線 東経150度）。つなぎ目（西経30度、大西洋）で国の形を切って両はしに分ける。
南極大陸は南緯80度で切る。点は Douglas-Peucker で間引く。
"""
import json, math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
W = 1800.0                    # 地図の横幅（地図の座標）
LON0 = 150.0                  # 中央経線
WEST = LON0 - 180.0           # 左はしの経度（-30）
K = W / 360.0                 # 1度あたり
LAT_MIN = -80.0
TOL = 0.45                    # 間引きの許容（地図の座標）

def miller_y(lat):
    lat = max(min(lat, 89.0), LAT_MIN)
    r = math.radians(lat)
    return -1.25 * math.log(math.tan(math.pi / 4 + 0.4 * r)) * 180 / math.pi * K

Y_TOP = miller_y(84.0)

def xy(lon, lat):
    return ((lon - WEST) * K, miller_y(lat) - Y_TOP)

# ---- TopoJSON をほどく ----
def decode(topo):
    sx, sy = topo["transform"]["scale"]; tx, ty = topo["transform"]["translate"]
    arcs = []
    for a in topo["arcs"]:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)
    def ring(idx):
        out = []
        for i in idx:
            pts = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(pts if not out else pts[1:])
        return out
    return ring

# ---- つなぎ目で切る ----
def unwrap(r):
    out = [r[0]]
    for lon, lat in r[1:]:
        p = out[-1][0]
        while lon - p > 180: lon -= 360
        while lon - p < -180: lon += 360
        out.append((lon, lat))
    return out

def clip(poly, x0, keep_greater):
    """Sutherland-Hodgman。経度 x0 の縦線で切る"""
    out = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        ina = (a[0] >= x0) if keep_greater else (a[0] <= x0)
        inb = (b[0] >= x0) if keep_greater else (b[0] <= x0)
        if ina: out.append(a)
        if ina != inb:
            t = (x0 - a[0]) / (b[0] - a[0])
            out.append((x0, a[1] + t * (b[1] - a[1])))
    return out

def split_ring(r):
    u = unwrap(r)
    if abs(u[-1][0] - u[0][0]) > 180:        # 南極のように極をかこむ輪：極の点を足して閉じる
        u = u + [(u[-1][0], -90.0), (u[0][0], -90.0)]
    pieces = []
    for shift in (-720, -360, 0, 360, 720):
        p = [(lon + shift, lat) for lon, lat in u]
        lo = min(q[0] for q in p); hi = max(q[0] for q in p)
        if hi < WEST or lo > WEST + 360: continue
        p = clip(p, WEST, True); p = clip(p, WEST + 360, False) if p else p
        if len(p) >= 3: pieces.append(p)
    return pieces

# ---- 間引き ----
def dp(pts, tol):
    if len(pts) < 4: return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        ax, ay = pts[i]; bx, by = pts[j]; dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy) or 1e-9
        best, bi = -1, -1
        for k in range(i + 1, j):
            px, py = pts[k]
            d = abs(dy * (px - ax) - dx * (py - ay)) / L
            if d > best: best, bi = d, k
        if best > tol:
            keep[bi] = True; stack += [(i, bi), (bi, j)]
    return [p for p, k in zip(pts, keep) if k]

def area(p):
    return sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p))) / 2

def centroid(p):
    a = area(p) or 1e-9; cx = cy = 0
    for i in range(len(p)):
        x0, y0 = p[i]; x1, y1 = p[(i + 1) % len(p)]; f = x0 * y1 - x1 * y0
        cx += (x0 + x1) * f; cy += (y0 + y1) * f
    return (cx / (6 * a), cy / (6 * a))

REGION = {"Asia": 1, "Europe": 2, "Africa": 3, "Oceania": 6, "Antarctic": 7}
def region_of(c):
    if c["region"] == "Americas": return 5 if c["subregion"] == "South America" else 4
    return REGION.get(c["region"], 0)

def inside(p, x, y):
    c = False
    for i in range(len(p)):
        (x0, y0), (x1, y1) = p[i - 1], p[i]
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0): c = not c
    return c

def seg_dist(x, y, a, b):
    (x0, y0), (x1, y1) = a, b; dx, dy = x1 - x0, y1 - y0
    t = 0 if dx == dy == 0 else max(0, min(1, ((x - x0) * dx + (y - y0) * dy) / (dx * dx + dy * dy)))
    return math.hypot(x - x0 - t * dx, y - y0 - t * dy)

def pole(p):
    """国名を置く点：その陸地の中で、ふちからいちばん遠い点（細長い国でも国の内側に入る。ベトナムなど）"""
    xs = [x for x, _ in p]; ys = [y for _, y in p]
    best, step = None, max(max(xs) - min(xs), max(ys) - min(ys)) / 40
    cx0, cy0, rx, ry = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (max(xs) - min(xs)) / 2, (max(ys) - min(ys)) / 2
    for _ in range(3):
        n = 0
        x = cx0 - rx
        while x <= cx0 + rx:
            y = cy0 - ry
            while y <= cy0 + ry:
                if inside(p, x, y):
                    d = min(seg_dist(x, y, p[i - 1], p[i]) for i in range(len(p)))
                    if not best or d > best[2]: best = (x, y, d)
                y += step
            x += step
        if not best: return centroid(p) + (0,)
        cx0, cy0, rx, ry, step = best[0], best[1], step * 2, step * 2, step / 5
    return best

def runs(p, x, y):
    """点 (x,y) から左・右・上・下へ、陸地のふちまでの長さ（国名が横書きで収まるかを見る）"""
    L = R = U = D = 1e9
    for i in range(len(p)):
        (x0, y0), (x1, y1) = p[i - 1], p[i]
        if (y0 > y) != (y1 > y):
            xi = x0 + (y - y0) * (x1 - x0) / (y1 - y0)
            if xi < x: L = min(L, x - xi)
            else: R = min(R, xi - x)
        if (x0 > x) != (x1 > x):
            yi = y0 + (x - x0) * (y1 - y0) / (x1 - x0)
            if yi < y: U = min(U, y - yi)
            else: D = min(D, yi - y)
    return [round(min(v, 999), 1) for v in (L, R, U, D)]

def main(topo_file, meta_file):
    topo = json.load(open(topo_file)); meta = json.load(open(meta_file))
    by_num = {c["ccn3"]: c for c in meta if c.get("ccn3")}
    ring = decode(topo)
    out = []
    for g in topo["objects"]["countries"]["geometries"]:
        gid = g.get("id"); m = by_num.get(gid)
        if not m or "arcs" not in g: continue          # 国コードのない地域（北キプロスなど）は省く
        polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
        shapes = []
        for poly in polys:
            for ri, idx in enumerate(poly):
                if ri > 0: continue                    # 穴（湖など）は省く
                for piece in split_ring(ring(idx)):
                    q = [xy(lon, lat) for lon, lat in piece]; h = len(q) // 2   # 閉じた輪は2つに分けて間引く
                    p = dp(q[:h + 1], TOL)[:-1] + dp(q[h:] + [q[0]], TOL)[:-1]
                    if len(p) >= 3 and abs(area(p)) > 0.6: shapes.append(p)
        if not shapes: continue
        big = max(shapes, key=lambda p: abs(area(p)))
        xs = [x for p in shapes for x, _ in p]; ys = [y for p in shapes for _, y in p]
        bxs = [x for x, _ in big]; bys = [y for _, y in big]
        d = "".join("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in p) + "Z" for p in shapes)
        cx, cy = pole(big)[:2]
        out.append({"iso": m["cca3"], "n": m["translations"]["jpn"]["common"], "r": region_of(m), "d": d,
                    "b": [round(min(xs), 1), round(min(ys), 1), round(max(xs), 1), round(max(ys), 1)],
                    "bb": [round(min(bxs), 1), round(min(bys), 1), round(max(bxs), 1), round(max(bys), 1)],
                    "l": [round(cx, 1), round(cy, 1)], "lr": runs(big, cx, cy)})
    out.sort(key=lambda o: o["iso"])
    for i, o in enumerate(out): o["c"] = i + 1
    (ROOT / "data" / "paths.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(out), "countries", (ROOT / "data" / "paths.json").stat().st_size, "bytes", "height", round(miller_y(LAT_MIN) - Y_TOP, 1))

if __name__ == "__main__":
    main(*sys.argv[1:3])
