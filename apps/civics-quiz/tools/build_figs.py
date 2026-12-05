"""公民ドリルの図（三権分立・国会・地方自治・経済の循環・国際連合・人権）を data/paths.json に書き出す。

図は1枚の大きな板（横2000×縦1300）に、600×600 の図を3列×2段にならべる（地図アプリの「地図」のかわり）。
1つの図の中の「機関」（角丸の四角）と「矢印」が、日本地図ドリルの「県」にあたる（タップ・黄色で示す）。
  python3 tools/build_figs.py
"""
import json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TILE = 600; GAP = 100
ORIGIN = {t: ((t % 3) * (TILE + GAP), (t // 3) * (TILE + GAP)) for t in range(6)}
items = []

def rrect(cx, cy, w, h, r=16):
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    return (f"M{x0 + r:.1f},{y0:.1f}H{x1 - r:.1f}A{r},{r} 0 0 1 {x1:.1f},{y0 + r:.1f}V{y1 - r:.1f}"
            f"A{r},{r} 0 0 1 {x1 - r:.1f},{y1:.1f}H{x0 + r:.1f}A{r},{r} 0 0 1 {x0:.1f},{y1 - r:.1f}V{y0 + r:.1f}A{r},{r} 0 0 1 {x0 + r:.1f},{y0:.1f}Z")

nodes = {}
def node(tile, nid, name, kana, cx, cy, w, h):
    ox, oy = ORIGIN[tile]; cx += ox; cy += oy
    nodes[nid] = (cx, cy, w, h)
    items.append({"id": nid, "kind": "node", "tile": tile, "name": name, "kana": kana, "d": rrect(cx, cy, w, h),
                  "b": [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], "l": [cx, cy]})

def edge_point(nid, dx, dy, margin=10):
    """機関の中心から (dx,dy) の向きに出て、四角のふちから margin 外の点"""
    cx, cy, w, h = nodes[nid]
    t = min((w / 2 + margin) / abs(dx) if dx else 1e9, (h / 2 + margin) / abs(dy) if dy else 1e9)
    return cx + dx * t, cy + dy * t

def arrow(tile, aid, name, kana, p0, p1, shaft=7, head=26, hw=15, lab=(0, 0)):
    """p0 から p1 への矢印（図の中の座標）。重ならないよう、はしの点は図ごとに手で決めている"""
    ox, oy = ORIGIN[tile]
    x0, y0 = p0[0] + ox, p0[1] + oy; x1, y1 = p1[0] + ox, p1[1] + oy
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; px, py = -uy, ux
    hx, hy = x1 - ux * head, y1 - uy * head
    pts = [(x0 + px * shaft, y0 + py * shaft), (hx + px * shaft, hy + py * shaft), (hx + px * hw, hy + py * hw), (x1, y1),
           (hx - px * hw, hy - py * hw), (hx - px * shaft, hy - py * shaft), (x0 - px * shaft, y0 - py * shaft)]
    d = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"
    xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
    # 名前は矢印の上に、矢印の向きにそって置く（ならんだ矢印の名前が重ならないように）。字は逆さにしない。たての矢印だけは横書きのまま
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    if ang > 90: ang -= 180
    if ang <= -90: ang += 180
    rot = 0 if abs(abs(ang) - 90) < 5 else round(ang, 1)
    items.append({"id": aid, "kind": "arrow", "tile": tile, "name": name, "kana": kana, "d": d, "rot": rot,
                  "b": [min(xs), min(ys), max(xs), max(ys)], "l": [(x0 + x1) / 2 + lab[0], (y0 + y1) / 2 + lab[1]]})

# ---- 1 三権分立 ----
T = 0
node(T, "kokkai", "国会", "こっかい", 300, 70, 200, 76)
node(T, "naikaku", "内閣", "ないかく", 100, 530, 180, 76)
node(T, "saiban", "裁判所", "さいばんしょ", 500, 530, 180, 76)
node(T, "kokumin", "国民", "こくみん", 300, 330, 176, 64)
arrow(T, "a_shimei", "内閣総理大臣の指名", "ないかくそうりだいじんのしめい", (205, 118), (40, 482))
arrow(T, "a_fushinnin", "内閣不信任の決議", "ないかくふしんにんのけつぎ", (240, 118), (85, 482))
arrow(T, "a_kaisan", "衆議院の解散", "しゅうぎいんのかいさん", (130, 482), (275, 118))
arrow(T, "a_dangai", "弾劾裁判所の設置", "だんがいさいばんしょのせっち", (360, 118), (515, 482))
arrow(T, "a_iken", "法律の違憲審査", "ほうりつのいけんしんさ", (470, 482), (322, 118))
arrow(T, "a_chokan", "最高裁判所長官の指名", "さいこうさいばんしょちょうかんのしめい", (198, 514), (402, 514))
arrow(T, "a_gyosei", "命令・処分の違憲審査", "めいれい・しょぶんのいけんしんさ", (402, 548), (198, 548))
arrow(T, "a_senkyo", "選挙", "せんきょ", (300, 290), (300, 116))
arrow(T, "a_yoron", "世論", "よろん", (252, 370), (175, 486))
arrow(T, "a_shinsa", "国民審査", "こくみんしんさ", (348, 370), (425, 486))

# ---- 2 国会 ----
T = 1
node(T, "shugiin", "衆議院", "しゅうぎいん", 165, 250, 230, 300)
node(T, "sangiin", "参議院", "さんぎいん", 435, 250, 230, 300)
node(T, "ryoin", "両院協議会", "りょういんきょうぎかい", 300, 520, 260, 70)

# ---- 3 地方自治 ----
T = 2
node(T, "shucho", "首長", "しゅちょう", 110, 80, 190, 76)
node(T, "gikai", "地方議会", "ちほうぎかい", 490, 80, 190, 76)
node(T, "senkan", "選挙管理委員会", "せんきょかんりいいんかい", 300, 230, 240, 62)
node(T, "kansa", "監査委員", "かんさいいん", 300, 345, 216, 62)
node(T, "jumin", "住民", "じゅうみん", 300, 530, 220, 76)
arrow(T, "a_l_kaisan", "議会の解散", "ぎかいのかいさん", (210, 62), (390, 62))
arrow(T, "a_l_fushinnin", "不信任の議決", "ふしんにんのぎけつ", (390, 98), (210, 98))
arrow(T, "a_l_chiji", "首長の選挙", "しゅちょうのせんきょ", (215, 488), (110, 122))
arrow(T, "a_l_giin", "議員の選挙", "ぎいんのせんきょ", (385, 488), (490, 122))

# ---- 4 経済の循環 ----
T = 3
node(T, "seifu", "政府", "せいふ", 300, 80, 180, 80)
node(T, "kakei", "家計", "かけい", 95, 522, 170, 116)
node(T, "kigyo", "企業", "きぎょう", 505, 522, 170, 116)
arrow(T, "a_zei_k", "税金（所得税など）", "ぜいきん（しょとくぜいなど）", (115, 460), (238, 124))
arrow(T, "a_shakai", "社会保障", "しゃかいほしょう", (200, 124), (72, 460))
arrow(T, "a_zei_c", "法人税", "ほうじんぜい", (485, 460), (362, 124))
arrow(T, "a_kokyo", "公共サービス", "こうきょうさーびす", (400, 124), (528, 460))
arrow(T, "a_rodo", "労働力", "ろうどうりょく", (184, 478), (416, 478))
arrow(T, "a_chingin", "賃金", "ちんぎん", (416, 508), (184, 508))
arrow(T, "a_shohin", "商品（財・サービス）", "しょうひん（ざい・さーびす）", (416, 538), (184, 538))
arrow(T, "a_daikin", "代金", "だいきん", (184, 568), (416, 568))

# ---- 5 国際連合 ----
T = 4
node(T, "un_sokai", "総会", "そうかい", 300, 70, 180, 70)
node(T, "un_anpo", "安全保障理事会", "あんぜんほしょうりじかい", 125, 230, 236, 70)
node(T, "un_jimu", "事務局", "じむきょく", 300, 340, 180, 64)
node(T, "un_icj", "国際司法裁判所", "こくさいしほうさいばんしょ", 475, 230, 236, 70)
node(T, "un_keisha", "経済社会理事会", "けいざいしゃかいりじかい", 125, 450, 236, 70)
node(T, "un_unesco", "ユネスコ", "", 300, 545, 160, 64)
node(T, "un_who", "WHO", "", 475, 450, 160, 64)
node(T, "un_unicef", "ユニセフ", "", 475, 555, 160, 54)

# ---- 6 人権 ----
T = 5
node(T, "jk_byodo", "平等権", "びょうどうけん", 300, 70, 220, 76)
node(T, "jk_jiyu", "自由権", "じゆうけん", 150, 215, 220, 90)
node(T, "jk_shakai", "社会権", "しゃかいけん", 450, 215, 220, 90)
node(T, "jk_sansei", "参政権", "さんせいけん", 150, 375, 220, 90)
node(T, "jk_seikyu", "請求権", "せいきゅうけん", 450, 375, 220, 90)
node(T, "jk_new", "新しい人権", "あたらしいじんけん", 300, 530, 260, 76)

for i, o in enumerate(items):
    o["c"] = i + 1
    o["b"] = [round(v, 1) for v in o["b"]]; o["l"] = [round(v, 1) for v in o["l"]]
tiles = [[ORIGIN[t][0], ORIGIN[t][1], ORIGIN[t][0] + TILE, ORIGIN[t][1] + TILE] for t in range(6)]
(ROOT / "data" / "paths.json").write_text(json.dumps({"items": items, "tiles": tiles}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(len(items), "items")
