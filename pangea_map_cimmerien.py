#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Planche des blocs cimmériens à -290 Ma, style « atlas ancien 1850 ».
Extrapolation imagée : Anatolie, Iran, Lhassa, Qiangtang et Sibumasu se
détachent de la marge nord du Gondwana ; la Néotéthys s'ouvre au sud,
la Paléo-Téthys se ferme au nord (subduction et arc volcanique)."""

import math
import random

W, H = 1360, 810
MX, MY, MW, MH = 40, 86, 1280, 527            # cadre : lon 30..160, lat 30..-22
LON0, LON1, LAT0, LAT1 = 30, 160, 30, -22
PX = MW / (LON1 - LON0)
PY = MH / (LAT0 - LAT1)

SEP = "#3a2c18"
SEP2 = "#5f4a2a"
COAST = "#6b5232"
SEA_LINE = "#7f9b8e"
RIVER = "#3f6b85"

def X(lon):
    return MX + (lon - LON0) * PX

def Y(lat):
    return MY + (LAT0 - lat) * PY

def text(x, y, s, size=11, fill="#1a1a1a", anchor="middle", style="", weight="normal",
         spacing="", opacity=None, rotate=None):
    st = f' font-style="{style}"' if style else ""
    wt = f' font-weight="{weight}"' if weight != "normal" else ""
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    op = f' fill-opacity="{opacity}"' if opacity is not None else ""
    tr = f' transform="rotate({rotate} {x:.1f} {y:.1f})"' if rotate is not None else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="Georgia, serif" font-size="{size}"'
            f' fill="{fill}" text-anchor="{anchor}"{st}{wt}{ls}{op}{tr}>{s}</text>')

def P(points):
    return " ".join(f"{X(lo):.1f},{Y(la):.1f}" for lo, la in points)

def poly(points, fill, stroke="none", sw=1.0, opacity=None):
    op = f' fill-opacity="{opacity}"' if opacity is not None else ""
    return f'<polygon points="{P(points)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{op}/>'

def path(d, stroke=SEP, sw=1.0, dash="", opacity=None, fill="none"):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    op = f' stroke-opacity="{opacity}"' if opacity is not None else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}{op} stroke-linecap="round" stroke-linejoin="round"/>'

svg = []
svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia, serif">')
svg.append(f'''<defs>
<linearGradient id="parch" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#ead9b2"/><stop offset="0.55" stop-color="#e3d0a5"/>
  <stop offset="1" stop-color="#d9c294"/>
</linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.5" r="0.75">
  <stop offset="0.62" stop-color="#a8895c" stop-opacity="0"/>
  <stop offset="1" stop-color="#a8895c" stop-opacity="0.38"/>
</radialGradient>
<radialGradient id="seaG" cx="0.5" cy="0.5" r="0.8">
  <stop offset="0" stop-color="#d4e2da"/><stop offset="1" stop-color="#c2d4cb"/>
</radialGradient>
<filter id="paper" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="3" seed="7" result="n"/>
  <feColorMatrix in="n" type="matrix"
    values="0 0 0 0 0.35  0 0 0 0 0.28  0 0 0 0 0.16  0 0 0 0.06 0"/>
</filter>
<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
</defs>''')

svg.append(f'<rect width="{W}" height="{H}" fill="url(#parch)"/>')
svg.append(f'<rect width="{W}" height="{H}" filter="url(#paper)"/>')
for (sx, sy, rx, ry, op) in [(1150, 640, 100, 60, 0.16), (150, 700, 80, 45, 0.14),
                             (1240, 180, 60, 90, 0.12), (660, 60, 120, 36, 0.10)]:
    svg.append(f'<ellipse cx="{sx}" cy="{sy}" rx="{rx}" ry="{ry}" fill="#a5834f" opacity="{op}" filter="url(#blur6)"/>')

svg.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="url(#seaG)"/>')

# ---------- géométrie ----------
margin = [(35, -3), (50, -6), (65, -8), (80, -7), (95, -10), (110, -9),
          (125, -12), (140, -11), (155, -13), (155, -22), (35, -22)]
neotethys = [(40, 7), (55, 6), (70, 4.5), (85, 3.5), (100, 2.5), (115, 1.5),
             (130, 0.5), (145, -0.5), (155, -1), (155, -13), (140, -11),
             (125, -12), (110, -9), (95, -10), (80, -7), (65, -8), (50, -6), (35, -3)]
blocks = {
    "Anatolie": [(40, 10), (46, 12), (52, 13), (56, 12), (55, 8), (49, 6.5), (43, 7)],
    "Iran": [(60, 9), (67, 11), (75, 12), (78, 11), (77, 7), (70, 5.5), (63, 6)],
    "Lhassa": [(82, 8), (90, 10), (98, 11), (102, 10), (100, 6.5), (92, 5), (85, 5.5)],
    "Qiangtang": [(103, 9), (110, 10.5), (117, 10), (120, 9), (118, 6), (111, 4.5), (105, 5.5)],
    "Sibumasu": [(124, 10), (132, 11), (141, 9), (145, 7), (142, 4.5), (133, 4), (126, 6)],
}
straits = [
    [(57, 4), (60, 4), (59, 16), (56, 16)],
    [(79, 3.5), (82, 3.5), (81, 16), (78, 16)],
    [(100, 2), (103, 2), (102, 16), (99, 16)],
    [(121, 1), (124, 1), (123, 15), (120, 15)],
]

def perturb(points, amp, seed, step=0.7, closed=True):
    rng = random.Random(seed)
    p1, p2, p3 = rng.uniform(0, 6.28), rng.uniform(0, 6.28), rng.uniform(0, 6.28)
    pts = points + [points[0]] if closed else points
    out = []
    for (lo1, la1), (lo2, la2) in zip(pts, pts[1:]):
        seg = math.hypot(lo2 - lo1, la2 - la1)
        n = max(2, int(seg / step))
        for i in range(n):
            t = i / n
            lo, la = lo1 + (lo2 - lo1) * t, la1 + (la2 - la1) * t
            nx, ny = -(la2 - la1), (lo2 - lo1)
            norm = math.hypot(nx, ny) or 1
            k = len(out)
            d = amp * (0.6 * math.sin(k * 0.55 + p1) + 0.4 * math.sin(k * 0.23 + p2)
                       + 0.25 * math.sin(k * 1.3 + p3))
            out.append((lo + nx / norm * d, la + ny / norm * d))
    out.append(pts[-1])
    return out

margin_d = perturb(margin, 0.45, 47)
blocks_d = {name: perturb(p, 0.3, 41 + i) for i, (name, p) in enumerate(blocks.items())}

# ---------- Néotéthys et détroits ----------
svg.append(poly(neotethys, "#8fc0d4", opacity=0.45))
for st in straits:
    svg.append(poly(st, "#bcd4dd", opacity=0.5, stroke="#8fb2bd", sw=0.5))

# ---------- filets de côte ----------
for pts in [margin_d] + list(blocks_d.values()):
    for wd, op in [(13, 0.10), (10.5, 0.14), (8, 0.19), (5.5, 0.26), (3, 0.36)]:
        svg.append(poly(pts, "none", stroke=SEA_LINE, sw=wd, opacity=op))

# ---------- terres ----------
svg.append(poly(margin_d, "#d3b988", stroke=COAST, sw=1.2))
for pts in blocks_d.values():
    svg.append(poly(pts, "#d6b478", stroke=COAST, sw=1.1))

# ---------- zones climatiques (lavis bornés aux terres) ----------
clip_polys = "".join(f'<polygon points="{P(pts)}"/>' for pts in [margin_d] + list(blocks_d.values()))
svg.append(f'<clipPath id="landclip">{clip_polys}</clipPath>')
svg.append('<g clip-path="url(#landclip)">')
for lat_a, lat_b, col, op in [(-22, 12, "#7d9a5e", 0.16), (12, 30, "#bd6f42", 0.12)]:
    y1, y2 = Y(lat_a), Y(lat_b)
    svg.append(f'<rect x="{MX}" y="{y1:.1f}" width="{MW}" height="{y2 - y1:.1f}"'
               f' fill="{col}" fill-opacity="{op}"/>')
svg.append('</g>')

# ---------- hachures de montagnes ----------
def hachures(chain, seed):
    rng = random.Random(seed)
    d = ""
    for (lo1, la1), (lo2, la2) in zip(chain, chain[1:]):
        x1, y1, x2, y2 = X(lo1), Y(la1), X(lo2), Y(la2)
        seg = math.hypot(x2 - x1, y2 - y1)
        if seg < 1:
            continue
        nx, ny = -(y2 - y1) / seg, (x2 - x1) / seg
        n = max(2, int(seg / 4.5))
        for i in range(n + 1):
            t = i / n
            cx, cy = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            L = rng.uniform(3.0, 5.2)
            jx, jy = rng.uniform(-0.7, 0.7), rng.uniform(-0.7, 0.7)
            d += (f"M {cx + nx * L + jx:.1f} {cy + ny * L + jy:.1f} "
                  f"L {cx - nx * L + jx:.1f} {cy - ny * L + jy:.1f} ")
    svg.append(f'<path d="{d}" stroke="{SEP2}" stroke-width="0.9" stroke-opacity="0.65" fill="none"/>')
    svg.append(path("M " + " L ".join(f"{X(lo):.1f} {Y(la):.1f}" for lo, la in chain), stroke=SEP2, sw=1.5))

chains = [
    ([(42, 11.8), (48, 12.4), (54, 11.6)], "chaîne pontique"),
    ([(62, 11.5), (70, 12.2), (76, 11)], "chaîne iranienne"),
    ([(84, 10), (92, 10.6), (99, 9.6)], "orogène du Lhassa"),
    ([(105, 10), (112, 10.6), (118, 9.6)], "chaîne du Qiangtang"),
    ([(126, 9.8), (133, 10.4), (140, 8.8)], "chaîne sibumasu"),
    ([(45, -6.5), (60, -8.5), (75, -9.5)], "rift de la marge"),
    ([(95, -11), (110, -10.5), (125, -13)], "socle précambrien"),
]
for ch, name in chains:
    hachures(ch, len(name) + 23)

# ---------- réseau hydrographique ----------
def river(pts, seed, name="", name_pos=None, name_rot=None, trib=False):
    rng = random.Random(seed)
    p1, p2 = rng.uniform(0, 6.28), rng.uniform(0, 6.28)
    out = []
    for (lo1, la1), (lo2, la2) in zip(pts, pts[1:]):
        seg = math.hypot(lo2 - lo1, la2 - la1)
        n = max(2, int(seg / 0.6))
        for i in range(n):
            t = i / n
            lo, la = lo1 + (lo2 - lo1) * t, la1 + (la2 - la1) * t
            k = len(out)
            dd = 0.22 * (math.sin(k * 0.8 + p1) * 0.7 + math.sin(k * 0.35 + p2) * 0.5)
            out.append((lo + dd * 0.8, la + dd))
    out.append(pts[-1])
    if len(out) > 2 and not trib:
        out.append((out[-1][0] + (out[-1][0] - out[-2][0]) * 0.5,
                    out[-1][1] + (out[-1][1] - out[-2][1]) * 0.5))
    d = "M " + " L ".join(f"{X(lo):.1f} {Y(la):.1f}" for lo, la in out)
    svg.append(path(d, stroke=RIVER, sw=0.8 if trib else 1.2, opacity=0.9))
    if name and name_pos:
        rot = name_rot if name_rot is not None else -8
        svg.append(text(X(name_pos[0]), Y(name_pos[1]), name, 8, RIVER, style="italic", rotate=rot))

rivers = [
    ([(45, 11.3), (46.5, 9.8), (47.5, 8)], "fleuve anatolien", (43.5, 9.2), -75),
    ([(64, 10.5), (65.5, 9), (67, 7.4)], "fleuve iranien", (63.2, 8.1), -75),
    ([(68, 11.2), (66, 9.8)], "", None, None, True),
    ([(86, 9.2), (88.5, 7.6), (91, 5.9)], "fleuve du Lhassa", (84.6, 7), -70),
    ([(90, 10.8), (88, 9.3)], "", None, None, True),
    ([(106, 9.5), (108.5, 8), (110.5, 6.4)], "fleuve qiangtang", (113.5, 8.2), -60),
    ([(127, 9.3), (129.5, 7.8), (131.5, 6)], "fleuve sibumasu", (124.8, 7.6), -65),
    ([(130, 10.5), (128, 8.8)], "", None, None, True),
    ([(52, -7.5), (55, -10), (57, -13)], "fleuve d'Arabie", (49, -11.5), 60),
    ([(82, -8.5), (85, -11), (87, -14)], "fleuve indien", (81, -12.5), 55),
    ([(122, -12.5), (125, -15), (127, -18)], "fleuve australien", (118.5, -16.5), 50),
]
for r in rivers:
    river(r[0], 70 + len(str(r[0])), r[1], r[2] if len(r) > 2 else None,
          r[3] if len(r) > 3 else None, r[4] if len(r) > 4 else False)

# ---------- fosses de subduction, arc volcanique, dérive ----------
svg.append(path("M %.1f %.1f C %.1f %.1f, %.1f %.1f, %.1f %.1f" % (
    X(42), Y(18.5), X(75), Y(19.8), X(115), Y(19), X(150), Y(16.5)),
    stroke="#5c4a2e", sw=2.0, dash="8 5", opacity=0.85))
for lo, la in [(48, 12.4), (71, 11.9), (94, 10.8), (113, 10.4), (136, 10.4)]:
    svg.append(f'<polygon points="{X(lo):.1f},{Y(la + 0.9):.1f} {X(lo - 0.6):.1f},{Y(la - 0.5):.1f}'
               f' {X(lo + 0.6):.1f},{Y(la - 0.5):.1f}" fill="#7a4a2a" stroke="{SEP}" stroke-width="0.6"/>')
svg.append(path("M %.1f %.1f L %.1f %.1f" % (X(150), Y(2.5), X(150), Y(8.6)), stroke=SEP, sw=1.6))
svg.append(f'<polygon points="{X(150):.1f},{Y(10.4):.1f} {X(149.2):.1f},{Y(8.6):.1f}'
           f' {X(150.8):.1f},{Y(8.6):.1f}" fill="{SEP}"/>')

# ---------- graticule ----------
for lon in [30, 60, 90, 120, 150]:
    svg.append(f'<line x1="{X(lon):.1f}" y1="{MY}" x2="{X(lon):.1f}" y2="{MY+MH}" stroke="#8a7a58" stroke-opacity="0.22" stroke-width="0.8"/>')
for lat in [20, -20]:
    svg.append(f'<line x1="{MX}" y1="{Y(lat):.1f}" x2="{MX+MW}" y2="{Y(lat):.1f}" stroke="#8a7a58" stroke-opacity="0.22" stroke-width="0.8"/>')
svg.append(f'<line x1="{MX}" y1="{Y(0):.1f}" x2="{MX+MW}" y2="{Y(0):.1f}" stroke="#7a6a45" stroke-width="1.1" stroke-dasharray="9 5" stroke-opacity="0.7"/>')
svg.append(text(MX + 6, Y(0) - 5, "Équateur", 8.5, "#7a6a45", "start", style="italic"))

# ---------- libellés ----------
svg.append(text(X(95), Y(26.5), "P A L É O - T É T H Y S", 15, "#4a6355", style="italic", weight="bold", spacing="2"))
svg.append(text(X(95), Y(23.8), "bassin océanique en fermeture (2 à 4 km de profondeur)", 8.5, "#4a6355", style="italic"))
svg.append(text(X(66), Y(14.8), "arc volcanique", 8.5, "#7a4a2a", style="italic"))
svg.append(text(X(120), Y(21), "fosses de subduction", 9, "#5c4a2e", style="italic"))
svg.append(text(X(95), Y(-5.2), "NÉOTÉTHYS (rift océanique en ouverture)", 11, "#2e4a3c", style="italic", weight="bold"))
svg.append(text(X(95), Y(-8), "bras de mer s'élargissant d'ouest en est", 8.5, "#2e4a3c", style="italic"))
svg.append(text(X(101), Y(1), "bras de mer naissants", 8, "#2e4a3c", style="italic"))
svg.append(text(X(151.8), Y(6), "dérive des blocs vers le nord", 8.5, SEP, style="italic", rotate=-90))
svg.append(text(X(47), Y(10.2), "Anatolie", 9.5, "#4a3312", weight="bold"))
svg.append(text(X(69), Y(8.6), "Iran", 9.5, "#4a3312", weight="bold"))
svg.append(text(X(69), Y(10.7), "chaîne iranienne", 8, SEP2, style="italic"))
svg.append(text(X(91), Y(7.4), "Lhassa", 9.5, "#4a3312", weight="bold"))
svg.append(text(X(91), Y(9), "orogène du Lhassa", 8, SEP2, style="italic"))
svg.append(text(X(111), Y(7.2), "Qiangtang", 9.5, "#4a3312", weight="bold"))
svg.append(text(X(111), Y(8.9), "chaîne du Qiangtang", 8, SEP2, style="italic"))
svg.append(text(X(134), Y(6.8), "Sibumasu", 9.5, "#4a3312", weight="bold"))
svg.append(text(X(133), Y(8.7), "chaîne sibumasu", 8, SEP2, style="italic"))
svg.append(text(X(95), Y(-16.5), "MARGE NORD DU GONDWANA", 11, "#4a3312", weight="bold", spacing="2"))
svg.append(text(X(52), Y(-9), "Arabie", 9, "#4a3312", style="italic"))
svg.append(text(X(79), Y(-10.5), "Inde", 9, "#4a3312", style="italic"))
svg.append(text(X(120), Y(-14), "Australie", 9, "#4a3312", style="italic"))

# ---------- rose des vents ----------
def rose(cx, cy, r=40):
    parts = [f'<circle cx="{cx}" cy="{cy}" r="{r+4}" fill="none" stroke="{SEP}" stroke-width="1"/>',
             f'<circle cx="{cx}" cy="{cy}" r="{r-2}" fill="none" stroke="{SEP}" stroke-width="0.6" stroke-dasharray="2 3"/>']
    for k, (a, rr) in enumerate([(i * 45 - 90, r if i % 2 == 0 else r * 0.68) for i in range(8)]):
        tip = (cx + rr * math.cos(math.radians(a)), cy + rr * math.sin(math.radians(a)))
        b1 = (cx + 9 * math.cos(math.radians(a + 90)), cy + 9 * math.sin(math.radians(a + 90)))
        b2 = (cx + 9 * math.cos(math.radians(a - 90)), cy + 9 * math.sin(math.radians(a - 90)))
        fill = SEP if k % 2 == 0 else "#efe2c0"
        parts.append(f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {b1[0]:.1f},{b1[1]:.1f} {b2[0]:.1f},{b2[1]:.1f}" fill="{fill}" stroke="{SEP}" stroke-width="0.7"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="3" fill="{SEP}"/>')
    for t, (dx, dy) in [("N", (0, -r - 10)), ("S", (0, r + 20)), ("E", (r + 12, 4)), ("O", (-r - 12, 4))]:
        parts.append(text(cx + dx, cy + dy, t, 11, SEP, weight="bold"))
    return "".join(parts)

svg.append(rose(X(45), Y(23)))

# ---------- légende (bandeau bas) ----------
px, py, pw = 40, 628, 700
lines_l = [
    (SEP2, "line", "Chaînes de montagnes (hachures gravées)"),
    (RIVER, "line", "Cours d'eau reconstitués (noms imaginaires)"),
    ("#bcd4dd", "rect", "Mers épicontinentales et détroits peu profonds (0–200 m)"),
    ("#8fc0d4", "rect", "Néotéthys : rift océanique en ouverture"),
    ("#5c4a2e", "line", "Fosses de subduction et volcans d'arc (triangles)"),
    ("#7d9a5e", "rect", "Climat tropical humide des marges"),
    ("#bd6f42", "rect", "Ceinture aride subtropicale naissante"),
    ("#d6b478", "rect", "Microblocs cimmériens (socles en dérive)"),
]
lh = 22 + 17 * len(lines_l)
svg.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{lh}" fill="#efe2c0" fill-opacity="0.88" stroke="{SEP}" stroke-width="1.4"/>')
svg.append(f'<rect x="{px+3}" y="{py+3}" width="{pw-6}" height="{lh-6}" fill="none" stroke="{SEP}" stroke-width="0.5"/>')
svg.append(text(px + pw / 2, py + 16, "LÉGENDE", 11, SEP, weight="bold", spacing="2"))
for i, (col, kind, s) in enumerate(lines_l):
    ly = py + 34 + i * 17
    if kind == "rect":
        svg.append(f'<rect x="{px+12}" y="{ly-8}" width="10" height="9" fill="{col}" stroke="{SEP}" stroke-opacity="0.5"/>')
    elif kind == "line":
        svg.append(f'<line x1="{px+10}" y1="{ly-3}" x2="{px+24}" y2="{ly-3}" stroke="{col}" stroke-width="2"/>')
    else:
        svg.append(f'<circle cx="{px+17}" cy="{ly-4}" r="3" fill="{col}"/>')
    svg.append(text(px + 32, ly, s, 9.2, "#4a3a20", "start"))

# ---------- échelle ----------
svg.append(f'<rect x="750" y="668" width="300" height="64" fill="#efe2c0" fill-opacity="0.88" stroke="{SEP}" stroke-width="1.4"/>')
svg.append(f'<rect x="753" y="671" width="294" height="58" fill="none" stroke="{SEP}" stroke-width="0.5"/>')
bar_x, bar_y = 800, 700
for i in range(4):
    fill = SEP if i % 2 == 0 else "#efe2c0"
    svg.append(f'<rect x="{bar_x + i * 24.6:.1f}" y="{bar_y}" width="24.6" height="7" fill="{fill}" stroke="{SEP}" stroke-width="0.8"/>')
svg.append(text(bar_x + 49, bar_y - 6, "1 100 km (10° de longitude à l'équateur)", 9.5, SEP))
svg.append(text(bar_x + 49, bar_y + 22, "Projection équirectangulaire", 8.5, SEP, style="italic"))

# ---------- cartouche ----------
cx0, cy0, cw, ch = W / 2 - 390, 12, 780, 56
svg.append(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" fill="#efe2c0" stroke="{SEP}" stroke-width="1.6"/>')
svg.append(f'<rect x="{cx0+4}" y="{cy0+4}" width="{cw-8}" height="{ch-8}" fill="none" stroke="{SEP}" stroke-width="0.6"/>')
svg.append(text(W / 2, cy0 + 24, "LES BLOCS CIMMÉRIENS AU PERMIEN INFÉRIEN", 19, "#3a2c18", weight="bold", spacing="3"))
svg.append(text(W / 2, cy0 + 45, "il y a 290 millions d'années — en détachement de la marge gondwanienne (extrapolation imagée)", 11, "#5a4a30", style="italic"))

# ---------- cadre + graduations ----------
svg.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="none" stroke="{SEP}" stroke-width="2"/>')
svg.append(f'<rect x="{MX-6}" y="{MY-6}" width="{MW+12}" height="{MH+12}" fill="none" stroke="{SEP}" stroke-width="1"/>')
for lon in range(30, 151, 10):
    t = 4 if lon % 30 == 0 else 2.5
    for yy in (MY, MY + MH):
        svg.append(f'<line x1="{X(lon):.1f}" y1="{yy-t}" x2="{X(lon):.1f}" y2="{yy+t}" stroke="{SEP}" stroke-width="1"/>')
for lon in [30, 60, 90, 120, 150]:
    lbl = f"{lon}°E"
    svg.append(text(X(lon), MY + MH + 16, lbl, 8, SEP))
    svg.append(text(X(lon), MY - 11, lbl, 8, SEP))
for lat in range(20, -21, -10):
    t = 4 if lat % 20 == 0 else 2.5
    for xx in (MX, MX + MW):
        svg.append(f'<line x1="{xx-t}" y1="{Y(lat):.1f}" x2="{xx+t}" y2="{Y(lat):.1f}" stroke="{SEP}" stroke-width="1"/>')
for lat in [20, 0, -20]:
    lbl = f"{abs(lat)}°{'N' if lat > 0 else 'S' if lat < 0 else ''}"
    svg.append(text(MX - 10, Y(lat) + 3, lbl, 8, SEP, "end"))
    svg.append(text(MX + MW + 8, Y(lat) + 3, lbl, 8, SEP, "start"))

svg.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
svg.append("</svg>")

with open("/workspace/cimmerien_-290Ma_atlas1850.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(svg))
print("SVG blocs cimmériens écrit")
