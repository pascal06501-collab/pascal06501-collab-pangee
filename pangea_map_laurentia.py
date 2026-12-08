#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Planche Laurentia à -290 Ma, style « atlas ancien 1850 ».
Amérique du Nord + Groenland soudés, Avalonia, chaînes calédoniennes et
appalachiennes, Rockies ancestrales, mers épicontinentales, fleuves imaginés."""

import math
import random

W, H = 1360, 810
MX, MY, MW, MH = 40, 86, 879, 527            # cadre : lon -135..-10, lat 62..-13
LON0, LON1, LAT0, LAT1 = -135, -10, 62, -13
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
for (sx, sy, rx, ry, op) in [(130, 700, 90, 50, 0.16), (1150, 300, 70, 90, 0.12),
                             (900, 720, 90, 45, 0.14), (500, 60, 120, 36, 0.10)]:
    svg.append(f'<ellipse cx="{sx}" cy="{sy}" rx="{rx}" ry="{ry}" fill="#a5834f" opacity="{op}" filter="url(#blur6)"/>')

svg.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="url(#seaG)"/>')

# ---------- géographie ----------
laurentia = [
    (-108, 26), (-110, 20), (-109, 12), (-106, 4), (-102, -2), (-97, -6), (-92, -8),
    (-87, -6), (-82, -3), (-76, 0), (-70, 2), (-63, 2), (-56, 3), (-50, 4), (-45, 6),
    (-41, 9), (-38, 13), (-39, 18), (-42, 23), (-46, 26), (-47, 27.5),
    (-45.5, 28.6), (-44.5, 30), (-42, 31),
    (-38, 32), (-33, 35.5), (-28, 40), (-23, 44), (-21, 48), (-26, 51),
    (-35, 49), (-43, 45), (-48, 40), (-52, 36), (-55, 33), (-53, 31.5), (-50, 30.2),
    (-49.5, 29.5), (-48.5, 28),
    (-54, 28.3), (-60, 28.8), (-66, 29.3), (-72, 29.8), (-78, 29.2), (-86, 28.2),
    (-94, 27.8), (-102, 27.8),
]
avalonia = [(-38, 1), (-26, 3), (-14, 6), (-4, 8), (-2, 12), (-8, 14), (-18, 12),
            (-28, 9), (-40, 5)]
island1 = [(-115, 1), (-111, 2), (-112, -1), (-116, -2)]
island2 = [(-118, 8), (-115, 9), (-116, 6), (-119, 5)]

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

laurentia_d = perturb(laurentia, 0.38, 11)
avalonia_d = perturb(avalonia, 0.24, 13)
islands_d = [perturb(i, 0.18, 20 + j) for j, i in enumerate([island1, island2])]

# ---------- lavis de végétation tropicale (marges sud/est) ----------
green1 = [(-70, 2), (-63, 2), (-56, 3), (-50, 4), (-45, 6), (-47, 8), (-56, 7), (-64, 5)]
green2 = [(-84, 28.2), (-76, 28.8), (-68, 29.2), (-70, 26.8), (-80, 26.4)]
for g in (green1, green2):
    svg.append(poly(g, "#9aa875", opacity=0.35))

# ---------- filets de côte ----------
for pts in [laurentia_d, avalonia_d] + islands_d:
    for wd, op in [(13, 0.10), (10.5, 0.14), (8, 0.19), (5.5, 0.26), (3, 0.36)]:
        svg.append(poly(pts, "none", stroke=SEA_LINE, sw=wd, opacity=op))

# détroit avalonien (mer peu profonde entre la côte et Avalonia)
strait = [(-46, 5.5), (-41, 8), (-38, 12), (-39, 16), (-44, 18.5), (-38, 15),
          (-30, 12.5), (-22, 10.5), (-14, 9), (-8, 10), (-4, 9.5), (-9, 5),
          (-18, 3), (-28, 1), (-37, -0.5), (-42, 2)]
svg.append(poly(strait, "#bcd4dd", opacity=0.5, stroke="#8fb2bd", sw=0.5))

# ---------- terres ----------
svg.append(poly(laurentia_d, "#d6b478", stroke=COAST, sw=1.2))
svg.append(poly(avalonia_d, "#c9ab72", stroke=COAST, sw=1.0))
for isl in islands_d:
    svg.append(poly(isl, "#d6b478", stroke=COAST, sw=0.9))

# ---------- zones climatiques (lavis) ----------
arid = [(-107, 24), (-110, 18), (-110, 4), (-107, -4), (-100, -7), (-94, -8),
        (-90, -2), (-88, 4), (-89, 12), (-93, 18), (-98, 23)]
humid = [(-78, -1), (-70, 2), (-63, 2), (-56, 3), (-50, 4), (-45, 6), (-41, 9),
         (-43, 12), (-50, 11), (-58, 9), (-66, 6), (-74, 2)]
temperate = [(-42, 31), (-38, 32), (-33, 35.5), (-28, 40), (-23, 44), (-21, 48),
             (-26, 51), (-35, 49), (-43, 45), (-48, 40), (-52, 36), (-55, 33),
             (-53, 31.5), (-50, 30.2), (-49.5, 29.5), (-48.5, 28), (-46, 29.3), (-44, 30.2)]
svg.append(poly(arid, "#bd6f42", opacity=0.16))
svg.append(poly(humid, "#7d9a5e", opacity=0.20))
svg.append(poly(temperate, "#93a39a", opacity=0.20))

# ---------- mers épicontinentales ----------
seas = [
    ([(-106, 18), (-94, 20), (-88, 15), (-93, 9), (-103, 11)], 0.5),   # mer de l'Ouest
    ([(-84, 30), (-76, 30.5), (-68, 30), (-65, 29), (-69, 26), (-72, 22), (-75, 19), (-79, 21.5), (-83, 26)], 0.5),  # mer boréale
    ([(-92, -4), (-84, -3), (-80, 0), (-86, 1), (-91, 0)], 0.5),       # mer ouachitale
]
for pts, op in seas:
    svg.append(poly(pts, "#bcd4dd", opacity=op, stroke="#8fb2bd", sw=0.5))

# ---------- pointillé désertique ----------
random.seed(1850)
def stipple(zone, n):
    xs = [X(lo) for lo, _ in zone]; ys = [Y(la) for _, la in zone]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    for _ in range(n):
        svg.append(f'<circle cx="{random.uniform(x0 + 3, x1 - 3):.1f}" cy="{random.uniform(y0 + 3, y1 - 3):.1f}" r="0.8" fill="#a5854e" opacity="0.5"/>')

stipple([(-104, -2), (-94, -2), (-94, 3), (-104, 3)], 130)
stipple([(-100, 5), (-94, 5), (-94, 10), (-100, 10)], 90)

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
    ([(-40, 32), (-33, 39), (-27, 45), (-23, 50)], "Calédonides"),
    ([(-45, 9), (-37, 12), (-29, 15), (-21, 17)], "Appalaches"),
    ([(-92, -1), (-86, 0), (-80, 1)], "Ouachitas"),
    ([(-108, 20), (-106, 13), (-104, 6)], "chaîne de Sonoma"),
    ([(-104, 8), (-101, 12), (-99, 16)], "Rockies ancestrales"),
    ([(-31, 50), (-25, 47)], ""),
]
for ch, name in chains:
    hachures(ch, len(name) + 17)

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
    ([(-104, 8), (-102, 2), (-98, -3), (-94, -6.5)], "fleuve du Colorado ancien", (-101, 1), -65),
    ([(-100, 4), (-102, 1.5)], "", None, None, True),
    ([(-96, 14), (-90, 12), (-86, 10), (-82, 8), (-79, -0.5)], "fleuve des Ozarks", (-89, 10.8)),
    ([(-92, 15), (-88, 11.5), (-86.5, 9.5)], "", None, None, True),
    ([(-28, 16), (-34, 10), (-40, 6), (-47, 4)], "fleuve des Appalaches", (-33, 10.5), -50),
    ([(-86, 22), (-83, 24), (-79, 23), (-76, 20.5)], "fleuve boréal", (-82.5, 22.5), 40),
    ([(-104, 22), (-100, 26), (-95, 29), (-90, 29.5), (-83, 28.8)], "fleuve du Mackenzie ancien", (-99, 25.5), 30),
    ([(-60, 26), (-56, 20), (-52, 14), (-49, 9), (-46, 5.5)], "fleuve laurentien", (-55.5, 17.5), -70),
    ([(-40, 44), (-38, 38), (-42, 33.5), (-43.5, 32.5)], "fleuve groenlandais", (-37.5, 38.5), -70),
]
for r in rivers:
    river(r[0], 60 + len(str(r[0])), r[1], r[2] if len(r) > 2 else None,
          r[3] if len(r) > 3 else None, r[4] if len(r) > 4 else False)

svg.append(f'<ellipse cx="{X(-88):.1f}" cy="{Y(16):.1f}" rx="4.5" ry="2.6" fill="#bcd4dd" stroke="#8fb2bd" stroke-width="0.6"/>')

# ---------- fosses de subduction ----------
svg.append(path("M %.1f %.1f C %.1f %.1f, %.1f %.1f, %.1f %.1f" % (
    X(-116), Y(30), X(-121), Y(15), X(-119), Y(0), X(-115), Y(-10)),
    stroke="#5c4a2e", sw=2.0, dash="8 5", opacity=0.85))

# ---------- graticule ----------
for lon in [-120, -90, -60, -30]:
    svg.append(f'<line x1="{X(lon):.1f}" y1="{MY}" x2="{X(lon):.1f}" y2="{MY+MH}" stroke="#8a7a58" stroke-opacity="0.22" stroke-width="0.8"/>')
for lat in [45, 30, 15, -10]:
    svg.append(f'<line x1="{MX}" y1="{Y(lat):.1f}" x2="{MX+MW}" y2="{Y(lat):.1f}" stroke="#8a7a58" stroke-opacity="0.22" stroke-width="0.8"/>')
svg.append(f'<line x1="{MX}" y1="{Y(0):.1f}" x2="{MX+MW}" y2="{Y(0):.1f}" stroke="#7a6a45" stroke-width="1.1" stroke-dasharray="9 5" stroke-opacity="0.7"/>')
svg.append(text(MX + 6, Y(0) - 5, "Équateur", 8.5, "#7a6a45", "start", style="italic"))
svg.append(text(X(-70), MY + 12, "vers le pôle Nord", 8.5, SEP, style="italic"))
svg.append(f'<polygon points="{X(-70):.1f},{MY+4} {X(-71.5):.1f},{MY+10} {X(-68.5):.1f},{MY+10}" fill="{SEP}"/>')

# ---------- libellés ----------
svg.append(text(X(-73), Y(16), "L A U R E N T I A", 24, "#4a3312", weight="bold", spacing="4"))
svg.append(text(X(-36), Y(42), "Groenland", 12, "#4a3312", weight="bold", style="italic"))
svg.append(text(X(-19), Y(7), "Avalonia", 9, "#4a3312", style="italic"))
svg.append(text(X(-127), Y(18), "O C É A N   P A N T H A L A S S A", 14, "#55705f", style="italic", weight="bold", spacing="2", rotate=-90))
svg.append(text(X(-112), Y(-8.5), "fosses de subduction", 9, "#5c4a2e", style="italic"))
svg.append(text(X(-113.5), Y(5.5), "arc insulaire", 8, "#4a3312", style="italic"))
svg.append(text(X(-97), Y(17.5), "mer de l'Ouest", 8.5, "#3f6b85", style="italic"))
svg.append(text(X(-75), Y(24.5), "mer boréale", 8.5, "#3f6b85", style="italic"))
svg.append(text(X(-86), Y(-4.8), "mer ouachitale", 8.5, "#3f6b85", style="italic"))
svg.append(text(X(-31), Y(33.5), "suture calédonienne", 8.5, SEP2, style="italic"))
svg.append(text(X(-30.5), Y(31.2), "(vers Baltica →)", 8, SEP2, style="italic"))
svg.append(text(X(-44.5), Y(6.5), "Appalaches", 8.5, SEP2, style="italic", weight="bold"))
svg.append(text(X(-99), Y(19.5), "Rockies ancestrales", 8.5, SEP2, style="italic", weight="bold"))
svg.append(text(X(-105.5), Y(22.8), "Sonoma", 8, SEP2, style="italic"))
svg.append(text(X(-85), Y(1.8), "Ouachitas", 8, SEP2, style="italic"))
svg.append(text(X(-23), Y(48.5), "Calédonides", 8.5, SEP2, style="italic", weight="bold"))
svg.append(text(X(-94.5), Y(4.2), "ceinture aride", 8.5, "#8a4a28", style="italic"))
svg.append(text(X(-63), Y(9.8), "ceinture humide", 8.5, "#4c5a33", style="italic"))
svg.append(text(X(-44), Y(38), "zone tempérée", 8.5, "#55605a", style="italic"))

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

svg.append(rose(X(-124), Y(-6)))

# ---------- panneau latéral (légende + échelle) ----------
px, py, pw = 950, 96, 370
lines_l = [
    ("#5f4a2a", "line", "Chaînes de montagnes (hachures gravées)"),
    (RIVER, "line", "Cours d'eau reconstitués (noms imaginaires)"),
    ("#bcd4dd", "rect", "Mers épicontinentales peu profondes (0–200 m)"),
    ("#9aa875", "rect", "Lavis de végétation tropicale sur les marges"),
    ("#7d9a5e", "rect", "Climat humide tropical (marges sud-est)"),
    ("#bd6f42", "rect", "Climat aride (ceinture subtropicale)"),
    ("#93a39a", "rect", "Climat tempéré boréal (Groenland)"),
    ("#a5854e", "dot", "Pointillé : zones arides de l'intérieur"),
    ("#d6b478", "rect", "Terres laurentiennes (socle précambrien)"),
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

# note contextuelle
ny = py + lh + 18
svg.append(f'<rect x="{px}" y="{ny}" width="{pw}" height="118" fill="#efe2c0" fill-opacity="0.88" stroke="{SEP}" stroke-width="1.4"/>')
svg.append(f'<rect x="{px+3}" y="{ny+3}" width="{pw-6}" height="112" fill="none" stroke="{SEP}" stroke-width="0.5"/>')
notes = ["Position vers −290 Ma : Laurentia chevauche l'équateur,",
         "face au Panthalassa. Le Groenland y est rattaché par un",
         "isthme calédonien ; Avalonia aborde la marge sud-est.",
         "Superficie ~25–26 millions de km².",
         "Climats : marges tropicales humides, intérieur aride,",
         "nord groenlandais tempéré."]
for i, s in enumerate(notes):
    svg.append(text(px + pw / 2, ny + 20 + i * 16, s, 8.8, "#4a3a20", "start" if i == 0 else "start"))

# échelle
sy = ny + 136
svg.append(f'<rect x="{px}" y="{sy}" width="{pw}" height="64" fill="#efe2c0" fill-opacity="0.88" stroke="{SEP}" stroke-width="1.4"/>')
svg.append(f'<rect x="{px+3}" y="{sy+3}" width="{pw-6}" height="58" fill="none" stroke="{SEP}" stroke-width="0.5"/>')
for i in range(4):
    fill = SEP if i % 2 == 0 else "#efe2c0"
    svg.append(f'<rect x="{px + 35 + i * 37}" y="{sy + 34}" width="37" height="7" fill="{fill}" stroke="{SEP}" stroke-width="0.8"/>')
svg.append(text(px + pw / 2, sy + 20, "3 300 km (30° de longitude à l'équateur)", 9.5, SEP))
svg.append(text(px + pw / 2, sy + 56, "Projection équirectangulaire", 8.5, SEP, style="italic"))

# ---------- cartouche ----------
cx0, cy0, cw, ch = MX, 12, MW, 56
svg.append(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" fill="#efe2c0" stroke="{SEP}" stroke-width="1.6"/>')
svg.append(f'<rect x="{cx0+4}" y="{cy0+4}" width="{cw-8}" height="{ch-8}" fill="none" stroke="{SEP}" stroke-width="0.6"/>')
svg.append(text(cx0 + cw / 2, cy0 + 24, "LA LAURENTIA AU PERMIEN INFÉRIEN", 20, "#3a2c18", weight="bold", spacing="3"))
svg.append(text(cx0 + cw / 2, cy0 + 45, "il y a 290 millions d'années — Amérique du Nord et Groenland soudés (toponymie imaginaire)", 11, "#5a4a30", style="italic"))

# ---------- cadre + graduations ----------
svg.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="none" stroke="{SEP}" stroke-width="2"/>')
svg.append(f'<rect x="{MX-6}" y="{MY-6}" width="{MW+12}" height="{MH+12}" fill="none" stroke="{SEP}" stroke-width="1"/>')
for lon in [-120, -90, -60, -30]:
    for yy in (MY, MY + MH):
        svg.append(f'<line x1="{X(lon):.1f}" y1="{yy-4}" x2="{X(lon):.1f}" y2="{yy+4}" stroke="{SEP}" stroke-width="1"/>')
    lbl = f"{abs(lon)}°{'O' if lon < 0 else ''}"
    svg.append(text(X(lon), MY + MH + 16, lbl, 8, SEP))
for lat in [45, 30, 15, 0, -10]:
    svg.append(f'<line x1="{MX-4}" y1="{Y(lat):.1f}" x2="{MX+4}" y2="{Y(lat):.1f}" stroke="{SEP}" stroke-width="1"/>')
    lbl = f"{abs(lat)}°{'N' if lat > 0 else 'S' if lat < 0 else ''}"
    svg.append(text(MX - 10, Y(lat) + 3, lbl, 8, SEP, "end"))

svg.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
svg.append("</svg>")

with open("/workspace/laurentia_-290Ma_atlas1850.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(svg))
print("SVG Laurentia écrit")
