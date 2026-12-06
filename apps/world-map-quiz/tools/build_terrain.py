"""地形コースの形 data/terrain.json を作る（山脈・砂漠・草原＝範囲の面、川＝線）。

元データ（Natural Earth 1:50m。public domain。リポジトリには入れない）:
  - ne_50m_geography_regions_polys.geojson（山脈・砂漠・平原の範囲）
  - ne_50m_rivers_lake_centerlines.geojson（川の中心線）
  https://github.com/nvkelso/natural-earth-vector の geojson/ にある

使い方:
  python3 tools/build_terrain.py <regions_polys.geojson> <rivers.geojson>

座標は build_world.py と同じミラー図法（中央経線 東経150度、左はし 西経30度）。
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_world import miller_y, Y_TOP, K, WEST, dp

ROOT = Path(__file__).resolve().parent.parent
# id（template.html の TERRAIN）→ Natural Earth の名前
AREAS = {"himalaya": "HIMALAYAS", "alps": "ALPS", "rocky": "ROCKY MOUNTAINS", "andes": "ANDES", "ural": "URAL MOUNTAINS",
         "sahara": "SAHARA", "gobi": "GOBI DESERT", "pampa": "PAMPAS", "prairie": "GREAT PLAINS"}
RIVERS = {"nile": ["Nile", "El Bahr el Abyad", "Bahr el Jebel", "Albert Nile", "Victoria Nile"], "amazon": ["Amazonas"], "mississippi": ["Mississippi"], "changjiang": ["Chang Jiang", "Yangtze"],
          "huanghe": ["Huang"], "rhine": ["Rhine"], "mekong": ["Mekong"], "ganges": ["Ganges"]}

def xy(lon, lat):
    return (((lon - WEST) % 360) * K, miller_y(lat) - Y_TOP)

def path_of(lines, closed, tol):
    out, xs, ys = [], [], []
    for line in lines:
        raw = [xy(*p[:2]) for p in line]
        if closed:   # 輪は始めと終わりが同じ点なので、半分に分けて間引く
            h = len(raw) // 2; pts = dp(raw[:h + 1], tol)[:-1] + dp(raw[h:], tol)
        else: pts = dp(raw, tol)
        if len(pts) < 2: continue
        xs += [p[0] for p in pts]; ys += [p[1] for p in pts]
        out.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + ("Z" if closed else ""))
    return "".join(out), [round(min(xs), 1), round(min(ys), 1), round(max(xs), 1), round(max(ys), 1)]

def main(reg_file, riv_file):
    reg = json.load(open(reg_file, encoding="utf-8"))["features"]
    riv = json.load(open(riv_file, encoding="utf-8"))["features"]
    res = {}
    for fid, name in AREAS.items():
        g = [f["geometry"] for f in reg if f["properties"].get("NAME") == name][0]
        polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        d, b = path_of([p[0] for p in polys], True, 0.6)
        res[fid] = {"k": "area", "d": d, "b": b}
    for fid, names in RIVERS.items():
        lines = []
        for f in riv:
            if f["properties"].get("name") in names:
                g = f["geometry"]; lines += [g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]
        assert lines, fid
        d, b = path_of(lines, False, 0.3)
        res[fid] = {"k": "river", "d": d, "b": b}
    out = ROOT / "data" / "terrain.json"
    out.write_text(json.dumps(res, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size:,} bytes)")
    for k, v in res.items(): print(k, v["k"], v["b"], len(v["d"]))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
