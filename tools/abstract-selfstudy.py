"""Vẽ 4 ảnh trừu tượng (SVG) cho các chủ đề tự học, nét mực kiểu sổ tay.
Màu: giấy kem, mực xanh #284a80, mực hồng #b0446a (cùng bộ màu với portfolio).
Chạy: python3 -I abstract.py <thư mục ra>
"""
import math, random, sys

W, H = 1280, 720
PAPER, BLUE, ROSE, INK = "#f7f2e6", "#284a80", "#b0446a", "#1d2230"
out = sys.argv[1]


def smooth(pts, closed=False):
    """Catmull-Rom -> cubic Bezier: đường cong mềm qua các điểm."""
    n = len(pts)
    if closed:
        P = pts[-1:] + pts + pts[:2]
    else:
        P = pts[:1] + pts + pts[-1:]
    d = f"M{P[1][0]:.1f},{P[1][1]:.1f}"
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d + (" Z" if closed else "")


def blob(cx, cy, r, rnd, wob=.08, k=28, rx=1, ry=1):
    ph = [rnd.random() * 6.28 for _ in range(3)]
    pts = []
    for i in range(k):
        a = i / k * 2 * math.pi
        n = 1 + wob * (math.sin(2 * a + ph[0]) * .6 + math.sin(3 * a + ph[1]) * .3 + math.sin(5 * a + ph[2]) * .2)
        pts.append((cx + math.cos(a) * r * n * rx, cy + math.sin(a) * r * n * ry))
    return smooth(pts, True)


def svg(body, name, title):
    grain = ('<filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/>'
             '<feColorMatrix values="0 0 0 0 .3  0 0 0 0 .25  0 0 0 0 .15  0 0 0 .07 0"/></filter>')
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">'
         f'<defs>{grain}</defs><rect width="{W}" height="{H}" fill="{PAPER}"/>{body}'
         f'<rect width="{W}" height="{H}" filter="url(#g)"/></svg>')
    open(f"{out}/{name}", "w").write(s)
    print(name, len(s))


# 1) Viêm từ gan tới não (dự án MASLD – đột quỵ): lá gan dưới trái, nếp não trên phải, sợi tín hiệu viêm ở giữa
def gyri(cx, cy, r, rnd, k=120, rx=1.3, ry=.8, amp=.07):
    ph = [rnd.random() * 6.28 for _ in range(4)]
    pts = []
    for i in range(k):
        a = i / k * 2 * math.pi
        n = 1 + amp * (math.sin(9 * a + ph[0]) + .6 * math.sin(14 * a + ph[1]) + .4 * math.sin(4 * a + ph[2]))
        pts.append((cx + math.cos(a) * r * n * rx, cy + math.sin(a) * r * n * ry))
    return smooth(pts, True)

LIVER = [(120, 520), (150, 450), (230, 410), (340, 400), (450, 415), (560, 440), (620, 470), (600, 500),
         (520, 530), (420, 575), (320, 620), (230, 640), (160, 615), (125, 570)]

def scaled(pts, k):
    cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
    return [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in pts]

def masld():
    r = random.Random(11); b = []
    cx, cy = 860, 250
    b.append(f'<path d="{gyri(cx, cy, 205, r, amp=.05)}" fill="{BLUE}" opacity=".06"/>')
    for i in range(8):
        b.append(f'<path d="{gyri(cx + r.uniform(-6, 6), cy + r.uniform(-4, 4), 205 - i * 24, r, amp=.05 + i * .012)}" fill="none" stroke="{BLUE}" stroke-width="{2.3 - i * .14:.2f}" opacity="{.8 - i * .06:.2f}"/>')
    # lá gan: nền hồng nhạt, các đường viền thu nhỏ dần về tâm
    b.append(f'<path d="{smooth(LIVER, True)}" fill="{ROSE}" opacity=".12"/>')
    for i, k in enumerate([1, .86, .72, .58, .44, .3]):
        b.append(f'<path d="{smooth(scaled(LIVER, k), True)}" fill="none" stroke="{ROSE}" stroke-width="{2.2 - i * .25:.2f}" opacity="{.85 - i * .1:.2f}"/>')
    # nhánh mạch máu trong gan
    def branch(x, y, ang, ln, depth):
        if depth == 0 or ln < 12: return
        x2, y2 = x + math.cos(ang) * ln, y + math.sin(ang) * ln
        b.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{BLUE}" stroke-width="{depth * .45:.1f}" opacity=".45" stroke-linecap="round"/>')
        for d in (-.5, .45):
            branch(x2, y2, ang + d + r.uniform(-.15, .15), ln * .68, depth - 1)
    branch(330, 600, -1.75, 70, 5)
    # sợi tín hiệu viêm gan -> não
    for i in range(18):
        x0, y0 = r.uniform(380, 590), r.uniform(420, 500)
        a1 = r.uniform(1.9, 3.3); x1, y1 = cx + 230 * math.cos(a1), cy + 150 * math.sin(a1)
        mx, my = (x0 + x1) / 2 + r.uniform(-60, 90), (y0 + y1) / 2 + r.uniform(-40, 60)
        b.append(f'<path d="M{x0:.0f},{y0:.0f} Q{mx:.0f},{my:.0f} {x1:.0f},{y1:.0f}" fill="none" stroke="{BLUE}" stroke-width="1.1" opacity=".4"/>')
        for j in range(r.randint(1, 4)):
            t = r.uniform(.1, .9); u = 1 - t
            px = u*u*x0 + 2*u*t*mx + t*t*x1; py = u*u*y0 + 2*u*t*my + t*t*y1
            rr = r.choice([3, 3.5, 4.5, 7])
            if rr == 7:
                b.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="17" fill="{ROSE}" opacity=".13"/>')
            b.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{rr}" fill="{ROSE}" opacity=".85"/>')
    svg("".join(b), "abstract-selfstudy-masld.svg", "Gan và não nối nhau bằng các sợi tín hiệu viêm")


# 1b) Trục ruột–não (dự án tự học 16 tuần): ruột cuộn dưới, nếp não trên, sợi tín hiệu ở giữa
def gutbrain():
    r = random.Random(11); b = []
    cx, cy = 840, 255
    b.append(f'<path d="{gyri(cx, cy, 205, r, amp=.05)}" fill="{BLUE}" opacity=".06"/>')
    for i in range(8):
        b.append(f'<path d="{gyri(cx + r.uniform(-6, 6), cy + r.uniform(-4, 4), 205 - i * 24, r, amp=.05 + i * .012)}" fill="none" stroke="{BLUE}" stroke-width="{2.3 - i * .14:.2f}" opacity="{.8 - i * .06:.2f}"/>')
    # ruột: ống cuộn vòng (trochoid)
    pts = []
    for i in range(420):
        t = i / 419 * 2 * math.pi
        x = 330 + 190 * math.cos(t) + 46 * math.cos(9 * t)
        y = 520 + 120 * math.sin(t) + 40 * math.sin(9 * t)
        pts.append((x, y))
    d = smooth(pts[::3], True)
    b.append(f'<path d="{d}" fill="none" stroke="{ROSE}" stroke-width="26" opacity=".14" stroke-linejoin="round"/>')
    b.append(f'<path d="{d}" fill="none" stroke="{ROSE}" stroke-width="2" opacity=".85" stroke-linejoin="round"/>')
    # sợi tín hiệu ruột -> não
    for i in range(18):
        a0 = r.uniform(-1.2, .4); x0, y0 = 330 + 230 * math.cos(a0), 520 + 150 * math.sin(a0)
        a1 = r.uniform(1.9, 3.3); x1, y1 = cx + 230 * math.cos(a1), cy + 150 * math.sin(a1)
        mx, my = (x0 + x1) / 2 + r.uniform(-60, 90), (y0 + y1) / 2 + r.uniform(-40, 60)
        b.append(f'<path d="M{x0:.0f},{y0:.0f} Q{mx:.0f},{my:.0f} {x1:.0f},{y1:.0f}" fill="none" stroke="{BLUE}" stroke-width="1.1" opacity=".4"/>')
        for j in range(r.randint(1, 4)):
            t = r.uniform(.1, .9); u = 1 - t
            px = u*u*x0 + 2*u*t*mx + t*t*x1; py = u*u*y0 + 2*u*t*my + t*t*y1
            rr = r.choice([3, 3.5, 4.5, 7])
            if rr == 7:
                b.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="17" fill="{ROSE}" opacity=".13"/>')
            b.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{rr}" fill="{ROSE}" opacity=".85"/>')
    svg("".join(b), "abstract-selfstudy-gutbrain.svg", "Ruột và não nối nhau bằng các sợi tín hiệu viêm")


# 2) Network Spreading: mạng nút, màu hồng lan từ một nút gốc
def network():
    r = random.Random(5); b = []
    nodes = []
    while len(nodes) < 110:
        x, y = r.uniform(120, 1160), r.uniform(80, 640)
        if ((x - 640) / 540) ** 2 + ((y - 360) / 290) ** 2 > 1:
            continue
        if all((x - a) ** 2 + (y - c) ** 2 > 52 ** 2 for a, c in nodes):
            nodes.append((x, y))
    n = len(nodes)
    edges = set()
    for i, (x, y) in enumerate(nodes):
        near = sorted(range(n), key=lambda j: (nodes[j][0] - x) ** 2 + (nodes[j][1] - y) ** 2)[1:4]
        for j in near:
            edges.add((min(i, j), max(i, j)))
    seed = min(range(n), key=lambda i: (nodes[i][0] - 380) ** 2 + (nodes[i][1] - 330) ** 2)
    adj = {i: [] for i in range(n)}
    for i, j in edges:
        adj[i].append(j); adj[j].append(i)
    dist = {seed: 0}; q = [seed]
    while q:
        c = q.pop(0)
        for m in adj[c]:
            if m not in dist:
                dist[m] = dist[c] + 1; q.append(m)
    act = [math.exp(-dist.get(i, 99) / 2.6) for i in range(n)]
    for i, j in edges:
        a = min(act[i], act[j])
        col = ROSE if a > .25 else BLUE
        b.append(f'<line x1="{nodes[i][0]:.0f}" y1="{nodes[i][1]:.0f}" x2="{nodes[j][0]:.0f}" y2="{nodes[j][1]:.0f}" stroke="{col}" stroke-width="{1 + a * 2:.1f}" opacity="{.25 + a * .55:.2f}"/>')
    for i, (x, y) in enumerate(nodes):
        a = act[i]
        if a > .2:
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{10 + a * 26:.0f}" fill="{ROSE}" opacity="{a * .18:.2f}"/>')
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{4 + a * 7:.1f}" fill="{ROSE}" opacity="{.5 + a * .5:.2f}"/>')
        else:
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4.5" fill="{PAPER}" stroke="{BLUE}" stroke-width="1.6" opacity=".8"/>')
    svg("".join(b), "abstract-selfstudy-network.svg", "Mạng nút, tín hiệu lan dần từ một nút gốc")


# 3) Công nghệ sữa: hệ keo, giọt mỡ có màng, micelle casein có lông, hạt whey
def dairy():
    r = random.Random(8); b = []
    placed = []
    def free(x, y, rad):
        return all((x - a) ** 2 + (y - c) ** 2 > (rad + rr + 10) ** 2 for a, c, rr in placed)
    for _ in range(400):
        rad = r.uniform(70, 125); x, y = r.uniform(rad, W - rad), r.uniform(rad, H - rad)
        if len([p for p in placed if p[2] > 60]) >= 6: break
        if free(x, y, rad):
            placed.append((x, y, rad))
            b.append(f'<path d="{blob(x, y, rad, r, .05)}" fill="{ROSE}" opacity=".08"/>')
            b.append(f'<path d="{blob(x, y, rad, r, .05)}" fill="none" stroke="{ROSE}" stroke-width="2" opacity=".6"/>')
            b.append(f'<path d="{blob(x, y, rad - 7, r, .05)}" fill="none" stroke="{ROSE}" stroke-width="1" opacity=".35" stroke-dasharray="3 6"/>')
    for _ in range(3000):
        rad = r.uniform(9, 24); x, y = r.uniform(20, W - 20), r.uniform(20, H - 20)
        if len(placed) > 70: break
        if free(x, y, rad):
            placed.append((x, y, rad))
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad:.1f}" fill="{BLUE}" opacity=".78"/>')
            hairs = []
            for k in range(int(rad * 1.4)):
                a = k / int(rad * 1.4) * 6.283
                hairs.append(f"M{x + math.cos(a) * rad:.1f},{y + math.sin(a) * rad:.1f} l{math.cos(a) * 5:.1f},{math.sin(a) * 5:.1f}")
            b.append(f'<path d="{" ".join(hairs)}" stroke="{BLUE}" stroke-width="1" opacity=".55"/>')
    for _ in range(260):
        x, y = r.uniform(10, W - 10), r.uniform(10, H - 10)
        if all((x - a) ** 2 + (y - c) ** 2 > (rr + 6) ** 2 for a, c, rr in placed):
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([1.6, 2.2, 2.8])}" fill="{INK}" opacity=".45"/>')
    svg("".join(b), "abstract-selfstudy-dairy.svg", "Hệ keo của sữa: giọt mỡ, micelle casein và hạt whey")


# 4) Rượu vang: các vết vòng ly chồng nhau (đậm ở mép, nhạt ở giữa) và một đường xoáy hương
def wine():
    r = random.Random(21); b = []
    WINE = "#7a1f3d"
    b.append(f'<defs><radialGradient id="st"><stop offset=".55" stop-color="{WINE}" stop-opacity=".03"/><stop offset=".93" stop-color="{WINE}" stop-opacity=".16"/><stop offset="1" stop-color="{WINE}" stop-opacity=".05"/></radialGradient></defs>')
    rings = [(380, 320, 185), (700, 430, 150), (950, 245, 120), (215, 575, 92), (1085, 565, 78)]
    for cx, cy, rad in rings:
        b.append(f'<path d="{blob(cx, cy, rad, r, .035)}" fill="url(#st)"/>')
        # mép vết: vài cung đứt đoạn, độ dày khác nhau
        for k in range(7):
            rr = rad - r.uniform(0, 6); start = r.uniform(0, 6.28); span = r.uniform(2.2, 5.6)
            pts = []
            for i in range(40):
                a = start + span * i / 39
                n = 1 + .02 * math.sin(7 * a + k)
                pts.append((cx + math.cos(a) * rr * n, cy + math.sin(a) * rr * n))
            b.append(f'<path d="{smooth(pts)}" fill="none" stroke="{WINE}" stroke-width="{r.uniform(1.2, 4.5):.1f}" opacity="{r.uniform(.18, .5):.2f}" stroke-linecap="round"/>')
        for _ in range(r.randint(3, 7)):
            a = r.uniform(0, 6.28); d = rad + r.uniform(6, 50); s2 = r.uniform(1.5, 7)
            b.append(f'<circle cx="{cx + math.cos(a) * d:.0f}" cy="{cy + math.sin(a) * d:.0f}" r="{s2:.1f}" fill="{WINE}" opacity="{r.uniform(.25, .55):.2f}"/>')
    pts = []
    for i in range(160):
        t = i / 159
        a = t * 5.4 * math.pi; rr = 16 + t * 250
        pts.append((660 + math.cos(a) * rr * 1.3 + 26 * math.sin(t * 7), 360 + math.sin(a) * rr * .68))
    b.append(f'<path d="{smooth(pts)}" fill="none" stroke="{BLUE}" stroke-width="1.4" opacity=".55" stroke-linecap="round"/>')
    for i in range(0, 160, 10):
        x, y = pts[i]
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([2, 3, 4])}" fill="{BLUE}" opacity=".7"/>')
    svg("".join(b), "abstract-selfstudy-wine.svg", "Vết vòng ly rượu và đường xoáy hương")


masld(); gutbrain(); network(); dairy(); wine()
