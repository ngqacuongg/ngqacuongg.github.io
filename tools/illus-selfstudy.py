"""Vẽ 5 hình minh hoạ (SVG phẳng, có nhãn) cho các dự án tự học.
Mỗi hình mô tả đúng nội dung dự án: cơ quan, tế bào, phân tử, quy trình.
Màu theo bộ nhận diện "Cá nhân - Portfolio" (xanh dầu ngả mint #17647f, xanh GFP #3d6b12) cộng màu riêng của từng chủ đề.
Chạy: python3 -I tools/illus-selfstudy.py img
"""
import math, random, sys

W, H = 1280, 720
INK, SOFT, PLUM, GFP = "#18202c", "#4b5565", "#17647f", "#3d6b12"
FONT = "'Source Sans 3', 'Helvetica Neue', Arial, sans-serif"
out = sys.argv[1]


def smooth(pts, closed=False):
    """Catmull-Rom -> Bezier: đường cong mềm qua các điểm."""
    P = (pts[-1:] + pts + pts[:2]) if closed else (pts[:1] + pts + pts[-1:])
    d = f"M{P[1][0]:.1f},{P[1][1]:.1f}"
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d + (" Z" if closed else "")


def blob(cx, cy, r, rnd, wob=.1, k=18, rx=1, ry=1):
    ph = [rnd.random() * 6.28 for _ in range(3)]
    pts = []
    for i in range(k):
        a = i / k * 2 * math.pi
        n = 1 + wob * (math.sin(2 * a + ph[0]) * .6 + math.sin(3 * a + ph[1]) * .3 + math.sin(5 * a + ph[2]) * .2)
        pts.append((cx + math.cos(a) * r * n * rx, cy + math.sin(a) * r * n * ry))
    return smooth(pts, True)


def label(x, y, text, anchor="start", size=24, color=INK, weight=600, lx=None, ly=None):
    """Nhãn chữ, có thể kèm đường dẫn tới điểm (lx, ly)."""
    s = ""
    if lx is not None:
        tx = x - 6 if anchor == "end" else (x + 6 if anchor == "start" else x)
        s += f'<path d="M{tx},{y - size * .35} L{lx},{ly}" stroke="{SOFT}" stroke-width="1.6" fill="none"/><circle cx="{lx}" cy="{ly}" r="3.5" fill="{SOFT}"/>'
    s += f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{color}">{text.replace("&", "&amp;")}</text>'
    return s


def sub(x, y, text, anchor="start", size=19, color=SOFT):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" fill="{color}">{text.replace("&", "&amp;")}</text>'


def arrow(d, color=SOFT, w=3, dash=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="none" stroke-linecap="round" marker-end="url(#ah)"{da}/>'


def svg(body, name, title, bg):
    defs = (f'<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{SOFT}"/></marker></defs>')
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{title}">'
         f'<title>{title}</title>{defs}<rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>')
    open(f"{out}/illus-selfstudy-{name}.svg", "w").write(s)


def brain_side(cx, cy, s, fill, stroke):
    """Não nhìn nghiêng: bán cầu, tiểu não, thân não, vài nếp cuộn."""
    o = smooth([(cx - 170 * s, cy + 10 * s), (cx - 150 * s, cy - 80 * s), (cx - 70 * s, cy - 135 * s), (cx + 40 * s, cy - 140 * s),
                (cx + 140 * s, cy - 95 * s), (cx + 185 * s, cy - 10 * s), (cx + 165 * s, cy + 55 * s), (cx + 90 * s, cy + 70 * s),
                (cx + 10 * s, cy + 85 * s), (cx - 90 * s, cy + 80 * s), (cx - 150 * s, cy + 60 * s)], True)
    b = f'<path d="M{cx + 40 * s},{cy + 70 * s} q{8 * s},{60 * s} {-6 * s},{120 * s} l{36 * s},0 q{4 * s},{-60 * s} {16 * s},{-110 * s}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
    cb = f'<path d="{blob(cx + 120 * s, cy + 85 * s, 55 * s, random.Random(4), .05, rx=1.2, ry=.7)}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
    cb += "".join(f'<path d="M{cx + 70 * s},{cy + (72 + i * 12) * s} q{50 * s},{8 * s} {100 * s},{-2 * s}" stroke="{stroke}" stroke-width="1.6" fill="none" opacity=".6"/>' for i in range(4))
    g = f'<path d="{o}" fill="{fill}" stroke="{stroke}" stroke-width="3.5"/>'
    folds = [[(-120, -40), (-90, -70), (-60, -50), (-30, -90)], [(-140, 20), (-100, 0), (-70, 20), (-30, -10), (10, 10)],
             [(-20, -120), (0, -80), (30, -100), (60, -60)], [(60, -120), (90, -80), (130, -70)], [(20, -40), (60, -20), (100, -40), (150, -20)],
             [(-60, 50), (-20, 30), (30, 50), (80, 30), (140, 30)], [(-110, -100), (-80, -110)]]
    for f in folds:
        g += f'<path d="{smooth([(cx + x * s, cy + y * s) for x, y in f])}" stroke="{stroke}" stroke-width="2.2" fill="none" opacity=".55" stroke-linecap="round"/>'
    return b + cb + g


# ---------------------------------------------------------------- 1. gan -> não
def masld():
    rnd = random.Random(11)
    bg, LIV, LIV2, FAT, VES = "#fbf2ee", "#a94b3a", "#c76a55", "#f5dc9a", "#c0392f"
    b = ""
    # gan
    liver = "M90,330 C120,250 330,232 455,268 C500,282 492,330 452,352 C380,395 300,470 225,540 C190,572 150,560 128,515 C98,455 72,392 90,330 Z"
    b += f'<path d="{liver}" fill="{LIV}" stroke="#7d3326" stroke-width="3"/>'
    b += '<path d="M120,330 C160,280 320,268 430,290" stroke="#d98a74" stroke-width="10" fill="none" opacity=".5" stroke-linecap="round"/>'
    b += '<path d="M300,300 C285,360 250,430 210,500" stroke="#7d3326" stroke-width="2.5" fill="none" opacity=".6"/>'
    for _ in range(26):
        x, y = rnd.uniform(120, 420), rnd.uniform(290, 500)
        if y > 290 + (x - 120) * .0 and y < 560 - (x - 120) * .75 and y > 280:
            r = rnd.uniform(7, 17)
            b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{FAT}" stroke="#d9b45e" stroke-width="1.5"/>'
    b += '<ellipse cx="330" cy="420" rx="26" ry="16" fill="#7fa34a" stroke="#56752c" stroke-width="2.5" transform="rotate(-30 330 420)"/>'
    b += label(80, 205, "Fatty liver (MASLD)", size=28, color=PLUM)
    b += sub(80, 233, "fat droplets build up in liver cells")
    b += label(180, 612, "Fat droplets", lx=205, ly=470)
    # mạch máu nối gan -> não
    path = "M455,320 C560,300 600,420 700,400 C790,382 800,300 880,300"
    b += f'<path d="{path}" stroke="#8f2a22" stroke-width="40" fill="none" stroke-linecap="round"/>'
    b += f'<path d="{path}" stroke="#e58b7e" stroke-width="28" fill="none" stroke-linecap="round"/>'
    pts = [(500, 313), (560, 335), (610, 385), (665, 404), (725, 392), (780, 350), (835, 306)]
    for i, (x, y) in enumerate(pts):
        if i % 2 == 0:
            b += f'<ellipse cx="{x}" cy="{y}" rx="11" ry="7" fill="{VES}" stroke="#8f2a22" stroke-width="1.5"/>'
        else:
            b += (f'<g transform="translate({x},{y})" stroke="{PLUM}" stroke-width="3.5" stroke-linecap="round">'
                  f'<path d="M0,6 L0,-2 M0,-2 L-6,-9 M0,-2 L6,-9"/></g>')
    b += label(640, 232, "Inflammatory signals", anchor="middle", color=PLUM)
    b += sub(640, 258, "cytokines, gut-derived LPS in the blood", anchor="middle")
    # não
    b += brain_side(1050, 215, .8, "#f6dfe0", "#b06a72")
    b += f'<path d="{blob(1080, 190, 38, rnd, .25)}" fill="{PLUM}" opacity=".32"/>'
    b += f'<path d="M880,300 C930,280 1000,230 1060,205" stroke="{VES}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    b += '<circle cx="1035" cy="216" r="9" fill="#3a1418"/>'
    b += label(1050, 50, "Ischaemic stroke", anchor="middle", color=PLUM, size=26)
    b += sub(1050, 75, "a clot blocks an artery", anchor="middle")
    # ô phóng to: hàng rào máu–não + microglia
    cx, cy, r = 1080, 565, 128
    b += f'<path d="M1060,330 L{cx},{cy - r}" stroke="{SOFT}" stroke-width="1.6" stroke-dasharray="5 5"/>'
    b += f'<clipPath id="ic"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r + 5}" fill="#fff" stroke="#17647f" stroke-width="3"/>'
    g = f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" fill="#fdf6f7"/>'
    g += f'<rect x="{cx - r}" y="{cy - 85}" width="{2 * r}" height="58" fill="#f2a79c"/>'
    for i in range(7):
        x = cx - r + i * 42
        g += f'<rect x="{x + 2}" y="{cy - 27}" width="38" height="20" rx="8" fill="#d3ebe8" stroke="#17647f" stroke-width="1.8"/>'
        g += f'<rect x="{x + 39}" y="{cy - 27}" width="4" height="20" fill="{GFP}"/>'
    for i in range(4):
        x = cx - 110 + i * 70
        g += f'<path d="M{x},{cy + 60} C{x - 6},{cy + 30} {x + 20},{cy + 12} {x + 30},{cy - 4}" stroke="#7fa0c9" stroke-width="9" fill="none" stroke-linecap="round"/>'
    mx, my = cx + 20, cy + 70
    for a in range(0, 360, 45):
        ex, ey = mx + math.cos(math.radians(a)) * 48, my + math.sin(math.radians(a)) * 34
        g += f'<path d="M{mx},{my} Q{(mx + ex) / 2 + 8},{(my + ey) / 2 - 6} {ex:.0f},{ey:.0f}" stroke="{PLUM}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    g += f'<circle cx="{mx}" cy="{my}" r="16" fill="{PLUM}"/>'
    b += f'<g clip-path="url(#ic)">{g}</g>'
    b += label(cx - r - 20, cy - 70, "Blood–brain barrier", anchor="end", lx=cx - r + 20, ly=cy - 17)
    b += sub(cx - r - 20, cy - 44, "tight junctions loosen", anchor="end")
    b += label(cx - r - 20, cy + 70, "Microglia", anchor="end", lx=mx - 30, ly=my + 4)
    b += sub(cx - r - 20, cy + 96, "brain immune cells switch on", anchor="end")
    svg(b, "masld", "Inflammation travels from a fatty liver through the blood to the brain, across the blood–brain barrier, and worsens injury after ischaemic stroke", bg)


# ---------------------------------------------------------------- 2. ruột -> não
def gutbrain():
    rnd = random.Random(5)
    bg = "#f2f6ec"
    b = ""
    b += '<g transform="translate(70,0)">'
    # thân người mờ
    b += '<path d="M250,90 C250,40 410,40 410,90 L410,150 C470,170 520,210 520,280 L520,560 C520,600 140,600 140,560 L140,280 C140,210 190,170 250,150 Z" fill="#ffffff" stroke="#cfd8c2" stroke-width="3"/>'
    b += brain_side(330, 120, .42, "#f6dfe0", "#b06a72")
    # ruột già (khung chữ U ngược) + ruột non cuộn
    colon = "M215,560 L215,360 C215,330 240,320 265,320 L395,320 C420,320 445,330 445,360 L445,560"
    b += f'<path d="{colon}" stroke="#c97a5f" stroke-width="34" fill="none" stroke-linecap="round"/>'
    b += f'<path d="{colon}" stroke="#e8a48c" stroke-width="22" fill="none" stroke-linecap="round"/>'
    for i in range(4):
        y = 370 + i * 44
        b += f'<path d="M260,{y} C280,{y - 18} 300,{y + 18} 320,{y} C340,{y - 18} 360,{y + 18} 380,{y} C392,{y - 10} 400,{y + 8} 405,{y + 14}" stroke="#f0b9a3" stroke-width="14" fill="none" stroke-linecap="round"/>'
    # dây thần kinh phế vị
    b += '<path d="M345,205 C360,250 330,290 352,330 C370,360 350,380 360,400" stroke="#d9a521" stroke-width="6" fill="none" stroke-linecap="round"/>'
    b += label(130, 255, "Vagus nerve", anchor="end", lx=352, ly=280)
    b += label(130, 170, "Brain", anchor="end", lx=270, ly=110)
    b += label(130, 470, "Gut", anchor="end", lx=215, ly=470)
    b += "</g>"
    # ô phóng to: niêm mạc ruột + vi khuẩn
    cx, cy, r = 805, 320, 205
    b += f'<path d="M515,420 L{cx - r + 10},{cy + 60}" stroke="{SOFT}" stroke-width="1.6" stroke-dasharray="5 5"/>'
    b += f'<clipPath id="gc"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r + 5}" fill="#fff" stroke="#6f9a3a" stroke-width="3"/>'
    g = f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" fill="#fbf7ee"/>'
    # tế bào biểu mô ở đáy
    g += f'<rect x="{cx - r}" y="{cy + 70}" width="{2 * r}" height="160" fill="#f3c9b8"/>'
    for i in range(12):
        x = cx - r + i * 38
        g += f'<rect x="{x + 2}" y="{cy + 70}" width="34" height="80" rx="6" fill="#f7d8cb" stroke="#c97a5f" stroke-width="1.8"/>'
        g += f'<circle cx="{x + 19}" cy="{cy + 125}" r="7" fill="#c97a5f"/>'
    ec = cx - r + 6 * 38
    g += f'<rect x="{ec + 2}" y="{cy + 70}" width="34" height="80" rx="6" fill="#ffe9a8" stroke="#c99a1d" stroke-width="2"/>'
    for i in range(5):
        g += f'<circle cx="{ec + 10 + rnd.uniform(0, 18):.0f}" cy="{cy + 85 + i * 11}" r="3" fill="#c99a1d"/>'
    # vi khuẩn
    cols = ["#6f9a3a", "#3d6b12", "#17647f", "#c97a5f", "#4f7cae"]
    for _ in range(26):
        x, y = rnd.uniform(cx - 190, cx + 190), rnd.uniform(cy - 170, cy + 50)
        if (x - cx) ** 2 + (y - cy) ** 2 > (r - 25) ** 2:
            continue
        c = rnd.choice(cols)
        k = rnd.random()
        if k < .5:
            a = rnd.uniform(0, 180)
            g += f'<rect x="{x - 20:.0f}" y="{y - 8:.0f}" width="40" height="16" rx="8" fill="{c}" opacity=".85" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>'
        elif k < .8:
            for j in range(3):
                g += f'<circle cx="{x + j * 13:.0f}" cy="{y:.0f}" r="7" fill="{c}" opacity=".85"/>'
        else:
            g += f'<path d="M{x - 22:.0f},{y:.0f} q6,-12 11,0 t11,0 t11,0 t11,0" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    # SCFA (lục giác nhỏ)
    for i, (x, y) in enumerate([(cx + 60, cy + 40), (cx + 100, cy + 20), (cx + 140, cy + 48)]):
        pts = " ".join(f"{x + 9 * math.cos(math.radians(a)):.1f},{y + 9 * math.sin(math.radians(a)):.1f}" for a in range(0, 360, 60))
        g += f'<polygon points="{pts}" fill="#fff" stroke="{PLUM}" stroke-width="2.5"/>'
    b += f'<g clip-path="url(#gc)">{g}</g>'
    b += label(cx + r + 25, cy - 120, "Microbiota", lx=cx + 120, ly=cy - 90)
    b += sub(cx + r + 25, cy - 94, "trillions of gut bacteria")
    b += label(cx + r + 25, cy + 10, "SCFA", lx=cx + 150, ly=cy + 40)
    b += sub(cx + r + 25, cy + 36, "short-chain fatty acids")
    b += label(cx + r + 25, cy + 130, "Serotonin cell", lx=ec + 36, ly=cy + 110)
    b += sub(cx + r + 25, cy + 156, "enterochromaffin cell")
    # dòng thời gian 36 tuần
    y0, x0, x1 = 640, 140, 1140
    phases = [(1, 2, "Intro", "#e1eed3"), (3, 7, "Gut & brain", "#c8e0ab"), (8, 14, "Pathways", "#aed18a"),
              (15, 21, "Depth", "#92bf66"), (22, 27, "Clinical", "#77ab48"), (28, 32, "Methods & data", "#5e9330"),
              (33, 36, "Review", "#467a1d")]
    step = (x1 - x0) / 36
    for i, (a, z, name, c) in enumerate(phases):
        xa, xz = x0 + (a - 1) * step, x0 + z * step
        b += f'<rect x="{xa:.0f}" y="{y0}" width="{xz - xa - 4:.0f}" height="18" rx="4" fill="{c}"/>'
        b += sub((xa + xz) / 2, y0 + 46, name, anchor="middle", size=17, color=INK)
    for w in range(0, 37, 6):
        b += f'<line x1="{x0 + w * step:.0f}" y1="{y0 - 6}" x2="{x0 + w * step:.0f}" y2="{y0}" stroke="{SOFT}" stroke-width="1.5"/>'
    mx = x0 + 2.5 * step
    b += f'<path d="M{mx:.0f},{y0 - 8} l-9,-14 l18,0 z" fill="{PLUM}"/>'
    b += label(mx + 60, y0 - 30, "Week 3 of 36", anchor="middle", color=PLUM, size=21)
    svg(b, "gutbrain", "Gut microbes make short-chain fatty acids and signal through gut serotonin cells and the vagus nerve to the brain; a 36-week plan in seven phases, now in week 3", bg)


# ---------------------------------------------------------------- 3. lan truyền theo mạng
def network():
    rnd = random.Random(21)
    bg = "#f1f1f8"
    b = ""
    cx, cy = 400, 370
    # não nhìn từ trên: hai bán cầu
    for side in (-1, 1):
        pts = [(cx + side * 8, cy - 270), (cx + side * 150, cy - 255), (cx + side * 280, cy - 150), (cx + side * 300, cy + 20),
               (cx + side * 260, cy + 180), (cx + side * 140, cy + 280), (cx + side * 8, cy + 290)]
        b += f'<path d="{smooth(pts)} Z" fill="#e8f4f2" stroke="#8fb5b3" stroke-width="3"/>'
    for i in range(9):
        side = -1 if i % 2 else 1
        y = cy - 210 + i * 50
        b += f'<path d="M{cx + side * 40},{y} q{side * 60},{-20} {side * 120},{6} t{side * 110},{-4}" stroke="#b8d6d3" stroke-width="2" fill="none"/>'
    # nút vùng não
    nodes = []
    while len(nodes) < 46:
        x, y = rnd.uniform(cx - 270, cx + 270), rnd.uniform(cy - 240, cy + 260)
        if abs(x - cx) < 25 or ((x - cx) / 285) ** 2 + ((y - cy) / 275) ** 2 > .82:
            continue
        if all((x - a) ** 2 + (y - c) ** 2 > 52 ** 2 for a, c in nodes):
            nodes.append((x, y))
    edges = set()
    for i, (x, y) in enumerate(nodes):
        near = sorted(range(len(nodes)), key=lambda j: (nodes[j][0] - x) ** 2 + (nodes[j][1] - y) ** 2)[1:4]
        for j in near:
            edges.add(tuple(sorted((i, j))))
    seed = min(range(len(nodes)), key=lambda j: (nodes[j][0] - (cx - 150)) ** 2 + (nodes[j][1] - (cy + 120)) ** 2)
    # khoảng cách đồ thị tới nút gốc
    dist = {seed: 0}
    q = [seed]
    while q:
        u = q.pop(0)
        for a, c in edges:
            v = c if a == u else (a if c == u else None)
            if v is not None and v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    shades = ["#0c3a4a", "#17647f", "#3f8ea3", "#7fbfca", "#bfe3e3", "#e6f5f3"]
    for a, c in edges:
        hot = min(dist.get(a, 9), dist.get(c, 9)) <= 1
        col, w = ("#3f8ea3", 3.5) if hot else ("#a9b6cc", 1.6)
        b += f'<line x1="{nodes[a][0]:.0f}" y1="{nodes[a][1]:.0f}" x2="{nodes[c][0]:.0f}" y2="{nodes[c][1]:.0f}" stroke="{col}" stroke-width="{w}"/>'
    for i, (x, y) in enumerate(nodes):
        d = dist.get(i, 9)
        c = shades[min(d, 5)]
        r = 15 if i == seed else 10
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="2.5"/>'
    sx, sy = nodes[seed]
    b += f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="26" fill="none" stroke="{PLUM}" stroke-width="2.5" stroke-dasharray="4 4"/>'
    b += label(60, 690, "Seed region", color=PLUM, lx=sx - 20, ly=sy + 18)
    cn = min(range(len(nodes)), key=lambda j: (nodes[j][0] - (cx + 170)) ** 2 + (nodes[j][1] - (cy + 200)) ** 2)
    b += label(470, 700, "Connections (connectome)", lx=nodes[cn][0], ly=nodes[cn][1])
    # thang màu
    for i, c in enumerate(shades):
        b += f'<rect x="{60 + i * 34}" y="58" width="34" height="16" fill="{c}"/>'
    b += sub(60, 48, "misfolded protein load", size=18)
    b += sub(60, 96, "high", size=16) + sub(264, 96, "low", anchor="end", size=16)
    # bảng phải: protein gập sai
    px = 790
    b += f'<rect x="{px}" y="60" width="440" height="600" rx="14" fill="#fff" stroke="#cfe3df" stroke-width="2"/>'
    b += label(px + 30, 105, "How the protein spreads", size=24, color=PLUM)
    # protein bình thường (xoắn alpha)
    hx, hy = px + 80, 200
    helix = "".join(f" Q{hx + i * 18 + 9},{hy + (-26 if i % 2 else 26)} {hx + (i + 1) * 18},{hy}" for i in range(4))
    b += f'<path d="M{hx},{hy}{helix}" stroke="#4f7cae" stroke-width="7" fill="none" stroke-linecap="round"/>'
    b += sub(hx + 36, hy + 58, "normal", anchor="middle", size=19, color=INK)
    b += arrow(f"M{hx + 95},{hy} L{hx + 140},{hy}")
    # gập sai (tấm beta zigzag)
    zx = hx + 160
    zz = " ".join(f"L{zx + i * 12},{hy + (-18 if i % 2 else 18)}" for i in range(1, 7))
    b += f'<path d="M{zx},{hy + 18} {zz}" stroke="{PLUM}" stroke-width="7" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
    b += sub(zx + 36, hy + 58, "misfolded", anchor="middle", size=19, color=INK)
    b += arrow(f"M{zx + 90},{hy} L{zx + 135},{hy}")
    # sợi kết tụ
    fx = zx + 150
    for k in range(5):
        zz = " ".join(f"L{fx + i * 9},{hy - 30 + k * 14 + (-5 if i % 2 else 5)}" for i in range(1, 6))
        b += f'<path d="M{fx},{hy - 30 + k * 14 + 5} {zz}" stroke="#0c3a4a" stroke-width="4.5" fill="none" stroke-linejoin="round"/>'
    b += sub(fx + 22, hy + 58, "aggregate", anchor="middle", size=19, color=INK)
    b += sub(px + 30, 300, "Misfolded copies template normal ones,", size=19, color=INK)
    b += sub(px + 30, 326, "then travel along axons to linked regions.", size=19, color=INK)
    # phương trình + đồ thị
    b += f'<text x="{px + 30}" y="390" font-family="Georgia, serif" font-size="30" font-style="italic" fill="{INK}">dx/dt = −β L x</text>'
    b += sub(px + 30, 418, "Network Diffusion Model · L = graph Laplacian", size=17)
    ox, oy, gw, gh = px + 60, 620, 340, 160
    b += f'<path d="M{ox},{oy - gh} L{ox},{oy} L{ox + gw},{oy}" stroke="{SOFT}" stroke-width="2" fill="none"/>'
    for k, c in enumerate(["#0c3a4a", "#17647f", "#3f8ea3", "#7fbfca"]):
        pts = []
        for i in range(41):
            t = i / 40
            v = 1 / (1 + math.exp(-(t - .15 - k * .17) * 14))
            pts.append((ox + t * gw, oy - v * (gh - 10)))
        b += f'<path d="{smooth(pts)}" stroke="{c}" stroke-width="3.5" fill="none"/>'
    b += sub(ox + gw, oy + 26, "time", anchor="end", size=17)
    b += f'<text x="{ox - 14}" y="{oy - gh / 2}" text-anchor="middle" font-family="{FONT}" font-size="17" fill="{SOFT}" transform="rotate(-90 {ox - 14} {oy - gh / 2})">load per region</text>'
    svg(b, "network", "Misfolded protein starts in a seed region and spreads along brain connections; the Network Diffusion Model predicts each region's load over time", bg)


# ---------------------------------------------------------------- 4. sữa
def dairy():
    rnd = random.Random(8)
    bg = "#f7f3ea"
    b = ""
    # ly sữa
    b += '<path d="M90,250 L250,250 L232,560 C230,580 110,580 108,560 Z" fill="#ffffff" stroke="#b9ae95" stroke-width="3"/>'
    b += '<path d="M96,300 L244,300 L232,560 C230,580 110,580 108,560 Z" fill="#fbf6e6"/>'
    b += '<path d="M96,300 C130,290 210,310 244,300" stroke="#e6dcc0" stroke-width="3" fill="none"/>'
    b += label(170, 220, "Milk", anchor="middle", size=26, color=PLUM)
    # kính lúp
    b += '<circle cx="210" cy="400" r="40" fill="none" stroke="#6b5a3a" stroke-width="6"/><path d="M240,430 L272,462" stroke="#6b5a3a" stroke-width="10" stroke-linecap="round"/>'
    cx, cy, r = 530, 360, 235
    b += f'<path d="M250,400 L{cx - r},{cy}" stroke="{SOFT}" stroke-width="1.6" stroke-dasharray="5 5"/>'
    b += f'<clipPath id="dc"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r + 5}" fill="#fff" stroke="#c9a54a" stroke-width="3"/>'
    g = f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" fill="#fffdf5"/>'
    placed = []

    def free(x, y, rr):
        return all((x - a) ** 2 + (y - c) ** 2 > (rr + q + 6) ** 2 for a, c, q in placed)
    # hạt béo lớn
    for _ in range(60):
        x, y, rr = rnd.uniform(cx - 190, cx + 190), rnd.uniform(cy - 190, cy + 190), rnd.uniform(36, 58)
        if len([p for p in placed if p[2] > 30]) >= 5:
            break
        if free(x, y, rr):
            placed.append((x, y, rr))
            g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="#f6dc8e" stroke="#c99a2e" stroke-width="4"/>'
            g += f'<circle cx="{x - rr * .35:.0f}" cy="{y - rr * .35:.0f}" r="{rr * .22:.0f}" fill="#fff4cf"/>'
    # micelle casein: cụm hạt nhỏ
    n = 0
    for _ in range(400):
        x, y = rnd.uniform(cx - 210, cx + 210), rnd.uniform(cy - 210, cy + 210)
        if n >= 16 or not free(x, y, 18):
            continue
        placed.append((x, y, 18))
        n += 1
        for k in range(9):
            a = k / 9 * 6.28 + rnd.random()
            dd = rnd.uniform(0, 11)
            g += f'<circle cx="{x + math.cos(a) * dd:.1f}" cy="{y + math.sin(a) * dd:.1f}" r="6.5" fill="#ece3cf" stroke="#a8977a" stroke-width="1.4"/>'
    # whey protein: chấm xanh, lactose: lục giác nhỏ
    for _ in range(140):
        x, y = rnd.uniform(cx - 230, cx + 230), rnd.uniform(cy - 230, cy + 230)
        if free(x, y, 3):
            g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.5" fill="#6d93c4"/>'
    for _ in range(40):
        x, y = rnd.uniform(cx - 230, cx + 230), rnd.uniform(cy - 230, cy + 230)
        if free(x, y, 4):
            pts = " ".join(f"{x + 4.5 * math.cos(math.radians(a)):.1f},{y + 4.5 * math.sin(math.radians(a)):.1f}" for a in range(0, 360, 60))
            g += f'<polygon points="{pts}" fill="none" stroke="#3d6b12" stroke-width="1.5"/>'
    b += f'<g clip-path="url(#dc)">{g}</g>'
    big = next(p for p in placed if p[2] > 30)
    mic = min((p for p in placed if p[2] == 18), key=lambda p: (p[0] - cx + 40) ** 2 + (p[1] - cy - 170) ** 2)
    b += label(60, 640, "Fat globule ~4 µm", lx=big[0] - big[2] * .7, ly=big[1] + big[2] * .7)
    b += label(380, 680, "Casein micelle ~0.15 µm", lx=mic[0], ly=mic[1] + 14)
    b += sub(60, 666, "+ whey proteins (blue), lactose (green)", size=18)
    b += label(cx, 105, "A colloid, not a solution", anchor="middle", size=24, color=PLUM)
    # cột quy trình 4 phần
    px = 840
    steps = [("A", "Composition", "fat, casein, whey, lactose", "#f6dc8e"),
             ("B", "Processing", "heat, fermentation, cheese, butter", "#f0c2a4"),
             ("C", "Microbes & gut–brain", "probiotics, reading human trials", "#cfe3b4"),
             ("D", "Product & quality", "formulation, packaging, shelf life", "#cfe8e3")]
    for i, (k, t1, t2, c) in enumerate(steps):
        y = 90 + i * 150
        b += f'<rect x="{px}" y="{y}" width="390" height="112" rx="12" fill="#fff" stroke="#ddd2bb" stroke-width="2"/>'
        b += f'<rect x="{px}" y="{y}" width="10" height="112" rx="5" fill="{c}"/>'
        b += f'<circle cx="{px + 50}" cy="{y + 56}" r="24" fill="{c}"/>'
        b += f'<text x="{px + 50}" y="{y + 64}" text-anchor="middle" font-family="{FONT}" font-size="22" font-weight="700" fill="{INK}">{k}</text>'
        b += label(px + 92, y + 50, t1, size=23)
        b += sub(px + 92, y + 78, t2, size=18)
        if i < 3:
            b += arrow(f"M{px + 50},{y + 116} L{px + 50},{y + 142}", w=2.5)
    svg(b, "dairy", "Milk under magnification is a colloid of fat globules, casein micelles, whey proteins and lactose; the course moves from composition to processing, microbes and product quality", bg)


# ---------------------------------------------------------------- 5. rượu vang
def wine():
    rnd = random.Random(3)
    bg = "#f8f0f1"
    WINE, WINE2 = "#7a1f3d", "#a8355b"
    b = ""
    # đồi nho
    b += '<path d="M0,520 C120,450 260,470 400,520 L400,720 L0,720 Z" fill="#d7e4c3"/>'
    b += '<path d="M0,580 C150,520 300,540 420,600 L420,720 L0,720 Z" fill="#b9d095"/>'
    for i in range(6):
        y = 545 + i * 26
        b += f'<path d="M{10 + i * 6},{y} C130,{y - 40 + i * 6} 260,{y - 30 + i * 6} {380 - i * 8},{y + 10}" stroke="#6f8f45" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round" fill="none"/>'
    # chùm nho
    gx, gy = 200, 300
    b += f'<path d="M{gx},{gy - 120} C{gx + 6},{gy - 100} {gx},{gy - 90} {gx + 4},{gy - 80}" stroke="#6b5a3a" stroke-width="6" fill="none"/>'
    b += f'<path d="M{gx + 4},{gy - 110} C{gx + 60},{gy - 160} {gx + 140},{gy - 120} {gx + 120},{gy - 70} C{gx + 90},{gy - 80} {gx + 40},{gy - 80} {gx + 4},{gy - 110} Z" fill="#7fa34a" stroke="#56752c" stroke-width="2.5"/>'
    rows = [6, 6, 5, 5, 4, 3, 2, 1]
    for ri, n in enumerate(rows):
        for k in range(n):
            x = gx - (n - 1) * 15 + k * 30 + rnd.uniform(-2, 2)
            y = gy - 70 + ri * 26
            b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="16" fill="#5e2a5a" stroke="#3e1a3c" stroke-width="2"/><circle cx="{x - 5:.0f}" cy="{y - 6:.0f}" r="4" fill="#9b6a98"/>'
    b += label(200, 80, "Vineyard & grape", anchor="middle", size=24, color=PLUM)
    # thùng gỗ
    bx, by = 520, 520
    b += f'<ellipse cx="{bx}" cy="{by}" rx="95" ry="110" fill="#b07a4a" stroke="#6e4423" stroke-width="3"/>'
    for dx in (-60, -30, 0, 30, 60):
        b += f'<path d="M{bx + dx},{by - 108 + abs(dx) * .35} Q{bx + dx * 1.15},{by} {bx + dx},{by + 108 - abs(dx) * .35}" stroke="#8a5a32" stroke-width="2" fill="none"/>'
    for dy in (-62, 62):
        b += f'<path d="M{bx - 82},{by + dy} Q{bx},{by + dy + (14 if dy > 0 else -14)} {bx + 82},{by + dy}" stroke="#4a4a4a" stroke-width="7" fill="none"/>'
    b += label(bx, by + 150, "Cellar", anchor="middle", size=22)
    b += arrow("M330,330 C400,360 440,400 455,430", w=2.5)
    # ly rượu
    cx = 740
    bowl = f"M{cx - 110},150 C{cx - 120},280 {cx - 80},360 {cx},368 C{cx + 80},360 {cx + 120},280 {cx + 110},150"
    b += arrow("M600,450 C640,420 660,380 670,350", w=2.5)
    b += f'<path d="M{cx - 113},250 C{cx - 105},320 {cx - 70},362 {cx},368 C{cx + 70},362 {cx + 105},320 {cx + 113},250 C{cx + 60},266 {cx - 40},236 {cx - 113},250 Z" fill="{WINE}"/>'
    b += f'<path d="M{cx - 113},250 C{cx - 40},236 {cx + 60},266 {cx + 113},250" stroke="{WINE2}" stroke-width="5" fill="none"/>'
    b += f'<path d="{bowl}" fill="none" stroke="#8c8790" stroke-width="3.5"/>'
    b += f'<path d="M{cx - 80},180 C{cx - 86},240 {cx - 70},290 {cx - 46},320" stroke="#ffffff" stroke-width="6" fill="none" opacity=".7" stroke-linecap="round"/>'
    b += f'<path d="M{cx - 5},368 L{cx - 5},560 M{cx + 5},368 L{cx + 5},560" stroke="#8c8790" stroke-width="3.5"/>'
    b += f'<ellipse cx="{cx}" cy="566" rx="85" ry="14" fill="#fff" stroke="#8c8790" stroke-width="3.5"/>'
    # mùi bay lên
    aromas = [("#e05a6a", -60), ("#f0a43a", 0), ("#8a6dc0", 60)]
    for c, dx in aromas:
        x0 = cx + dx
        b += f'<path d="M{x0},140 C{x0 - 25},110 {x0 + 25},90 {x0},60 C{x0 - 20},40 {x0 + 10},25 {x0},10" stroke="{c}" stroke-width="3.5" fill="none" stroke-linecap="round" opacity=".85"/>'
    b += f'<circle cx="{cx - 60}" cy="40" r="10" fill="#e05a6a"/><circle cx="{cx - 46}" cy="30" r="8" fill="#e05a6a"/>'
    b += f'<path d="M{cx + 60},40 m-10,0 a10,10 0 1,0 20,0 a10,10 0 1,0 -20,0" fill="#8a6dc0"/>'
    b += label(cx, 625, "Swirl, smell, taste", anchor="middle", size=22, color=PLUM)
    # bảng nếm có hệ thống
    px = 930
    b += f'<rect x="{px}" y="70" width="310" height="580" rx="14" fill="#fff" stroke="#cfe3df" stroke-width="2"/>'
    b += label(px + 26, 115, "Tasting grid", size=24, color=PLUM)
    items = [("Sight", "clarity, colour, rim", 3), ("Nose", "intensity, aromas", 4), ("Palate", "acid, tannin, body, finish", 4), ("Conclusion", "quality, readiness", 2)]
    for i, (t1, t2, lvl) in enumerate(items):
        y = 175 + i * 118
        b += f'<line x1="{px + 24}" y1="{y - 34}" x2="{px + 286}" y2="{y - 34}" stroke="#e3efed" stroke-width="2"/>'
        ix, iy = px + 46, y + 8
        if i == 0:
            b += f'<path d="M{ix - 18},{iy} Q{ix},{iy - 16} {ix + 18},{iy} Q{ix},{iy + 16} {ix - 18},{iy} Z" fill="none" stroke="{INK}" stroke-width="2.5"/><circle cx="{ix}" cy="{iy}" r="6" fill="{WINE}"/>'
        elif i == 1:
            b += f'<path d="M{ix - 4},{iy - 20} C{ix - 4},{iy} {ix - 16},{iy + 6} {ix - 8},{iy + 14} L{ix + 10},{iy + 14}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
        elif i == 2:
            b += f'<path d="M{ix - 18},{iy - 8} L{ix + 18},{iy - 8} C{ix + 18},{iy + 18} {ix - 18},{iy + 18} {ix - 18},{iy - 8} Z" fill="#f2a0b4" stroke="{INK}" stroke-width="2.5"/><path d="M{ix},{iy - 8} L{ix},{iy + 6}" stroke="{INK}" stroke-width="2"/>'
        else:
            b += f'<path d="M{ix - 14},{iy} L{ix - 4},{iy + 10} L{ix + 16},{iy - 12}" fill="none" stroke="{GFP}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        b += label(px + 80, y, t1, size=22)
        b += sub(px + 80, y + 25, t2, size=17)
        for k in range(5):
            b += f'<circle cx="{px + 88 + k * 22}" cy="{y + 50}" r="7" fill="{WINE if k < lvl else "#e3efed"}"/>'
    svg(b, "wine", "From vineyard and cellar to the glass: swirl, smell and taste, recorded on a systematic tasting grid of sight, nose, palate and conclusion", bg)


for f in (masld, gutbrain, network, dairy, wine):
    f()
print("ok")
