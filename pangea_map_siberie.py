#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Planche Sibérie (craton d'Angara) à -290 Ma, style « atlas ancien 1850 ».
Bloc trapézoïdal des hautes latitudes boréales, en soudure par l'Oural,
face à l'océan paléo-asiatique en fermeture et à la Paléo-Téthys au sud."""

import math
import random

W, H = 1360, 810
MX, MY, MW, MH = 40, 86, 879, 527            # cadre : lon 40..155, lat 90..30
LON0, LON1, LAT0, LAT1 = 40, 155, 90, 30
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
<pattern id="hatch" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <rect width="5" height="5" fill="#d3b988"/>
  <line x1="0" y1="0" x2="0" y2="5" stroke="#8a6c3c" stroke-width="1.4"/>
</pattern>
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
baltica_w = [(40, 47), (44, 48), (50, 55), (46, 62), (40, 64.5)]
kazakh = [(62, 50), (70, 44), (82, 42), (92, 46), (90, 54), (78, 57), (66, 55)]
siberia = [(78, 62), (88, 56), (108, 56), (124, 60), (136, 66), (140, 74),
           (132, 82), (112, 86), (92, 84), (78, 76), (74, 68)]
tarim = [(80, 36), (88, 33), (94, 37), (88, 41), (81, 40)]
qaidam = [(96, 32), (101, 31), (102, 35), (97, 36)]
ural = [(54, 54), (58, 48), (62, 40), (63.8, 33), (65.6, 30), (68, 30.5),
        (68, 36), (64, 44), (60, 52), (57, 57)]
paleo = [(40, 32.5), (45, 32), (70, 33), (90, 31), (96, 30), (40, 30)]
uralsea = [(45, 58), (48, 52), (52, 46), (58, 40), (62, 34), (63, 30),
           (59, 30), (54, 40), (48, 46), (43, 52)]
paleoasiatic = [(45, 58), (56, 60), (68, 59), (80, 57), (92, 55.5), (88, 58.5),
                (74, 61.5), (60, 64), (48, 63)]
sea_west = [(77, 62.5), (88, 60.5), (90, 65), (82, 67.5), (76, 66)]
gulf_west = [(78, 75), (86, 73.5), (93, 75.5), (91, 79), (83, 80), (77, 78.5)]
sea_east = [(112, 60.5), (122, 59.5), (130, 62.5), (127, 66), (114, 64.5)]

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

baltica_d = perturb(baltica_w, 0.3, 51)
kazakh_d = perturb(kazakh, 0.3, 57)
siberia_d = perturb(siberia, 0.35, 59)
tarim_d = perturb(tarim, 0.22, 63)
qaidam_d = perturb(qaidam, 0.18, 65)
lands_d = [baltica_d, kazakh_d, siberia_d, tarim_d, qaidam_d]

# ---------- Paléo-Téthys, océans en fermeture, mers épicontinentales ----------
svg.append(poly(paleo, "#8fc0d4", opacity=0.45))
svg.append(poly(uralsea, "#bcd4dd", opacity=0.5, stroke="#8fb2bd", sw=0.5))
svg.append(poly(paleoasiatic, "#bcd4dd", opacity=0.5, stroke="#8fb2bd", sw=0.5))
svg.append(poly(sea_west, "#bcd4dd", opacity=0.5, stroke="#8fb2bd", sw=0.5))
svg.append(poly(gulf_west, "#bcd4dd", opacity=0.5, stroke="#8fb2bd", sw=0.5))
svg.append(poly(sea_east, "#bcd4dd", opacity=0.5, stroke="#8fb2bd", sw=0.5))

# ---------- filets de côte ----------
for pts in lands_d:
    for wd, op in [(13, 0.10), (10.5, 0.14), (8, 0.19), (5.5, 0.26), (3, 0.36)]:
        svg.append(poly(pts, "none", stroke=SEA_LINE, sw=wd, opacity=op))

# ---------- terres ----------
svg.append(poly(baltica_d, "#d0ac6e", stroke=COAST, sw=1.0))
svg.append(poly(kazakh_d, "#dcc190", stroke=COAST, sw=1.0))
svg.append(poly(siberia_d, "#cfa96f", stroke=COAST, sw=1.2))
svg.append(poly(tarim_d, "#dcc79a", stroke=COAST, sw=1.0))
svg.append(poly(qaidam_d, "#dcc79a", stroke=COAST, sw=1.0))
svg.append(poly(ural, "url(#hatch)", stroke="#7a5a2e", sw=1.0))

# ---------- zones climatiques (lavis bornés aux terres) ----------
clip_polys = "".join(f'<polygon points="{P(pts)}"/>' for pts in lands_d)
svg.append(f'<clipPath id="landclip">{clip_polys}</clipPath>')
svg.append('<g clip-path="url(#landclip)">')
for lat_a, lat_b, col, op in [(30, 45, "#c8c184", 0.16), (45, 58, "#b3c2ae", 0.20),
                              (58, 70, "#a9bdc7", 0.24), (70, 90, "#9fb4c0", 0.28)]:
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
    ([(76, 59.5), (88, 57.5), (100, 58), (112, 59.5)], "altaïdes"),
    ([(126, 66), (132, 72), (133.5, 78)], "verkhoyansk"),
    ([(66, 53), (72, 49), (78, 46)], "kazakhes"),
]
for ch, name in chains:
    hachures(ch, len(name) + 71)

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
    ([(100, 60), (97, 68), (99, 76), (96, 81)], "fleuve angarien", (92.5, 71), -80),
    ([(104, 62), (98, 67)], "", None, None, True),
    ([(118, 66.5), (120, 72), (117, 78), (115, 82)], "fleuve lénien", (125.5, 73.5), -75),
    ([(86, 58), (83, 65), (84, 70), (85, 74.5)], "fleuve obien ancien", (78.5, 66.5), -80),
    ([(88, 62), (83.8, 64.7)], "", None, None, True),
    ([(128, 68), (127, 76), (125, 81)], "fleuve yarangien", (132.5, 74), -85),
    ([(74, 48), (70, 42), (68, 34.5)], "fleuve aralide", (64, 41), -75),
    ([(84, 40), (86, 35.5)], "fleuve tarimien", (91, 38.5), -85),
]
for r in rivers:
    river(r[0], 90 + len(str(r[0])), r[1], r[2] if len(r) > 2 else None,
          r[3] if len(r) > 3 else None, r[4] if len(r) > 4 else False)

# ---------- graticule ----------
for lon in [60, 90, 120, 150]:
    svg.append(f'<line x1="{X(lon):.1f}" y1="{MY}" x2="{X(lon):.1f}" y2="{MY+MH}" stroke="#8a7a58" stroke-opacity="0.22" stroke-width="0.8"/>')
for lat in [40, 60, 80]:
    svg.append(f'<line x1="{MX}" y1="{Y(lat):.1f}" x2="{MX+MW}" y2="{Y(lat):.1f}" stroke="#8a7a58" stroke-opacity="0.22" stroke-width="0.8"/>')

# ---------- libellés ----------
svg.append(text(X(104), Y(70), "S I B É R I E", 22, "#4a3312", weight="bold", spacing="4"))
svg.append(text(X(104), Y(66.3), "craton d'Angara", 11, "#4a3312", style="italic"))
svg.append(text(X(80.5), Y(52.5), "Kazakhstania", 9.5, "#4a3312", weight="bold"))
svg.append(text(X(68.5), Y(51), "chaînes kazakhes", 8, SEP2, style="italic"))
svg.append(text(X(43.5), Y(55), "Baltica", 9.5, "#4a3312", weight="bold", style="italic", rotate=-75))
svg.append(text(X(66), Y(60.5), "océan paléo-asiatique", 8, "#3f6b85", style="italic"))
svg.append(text(X(50), Y(42), "océan Ouralien", 8, "#3f6b85", style="italic", rotate=-70))
svg.append(text(X(50), Y(39.5), "(en fermeture)", 7.5, "#3f6b85", style="italic", rotate=-70))
svg.append(text(X(70.5), Y(38), "Oural", 9, SEP2, style="italic", weight="bold", rotate=-62))
svg.append(text(X(70.5), Y(35.8), "suture en formation", 7.5, SEP2, style="italic", rotate=-62))
svg.append(text(X(94), Y(60.5), "altaïdes sibériennes", 8.5, SEP2, style="italic", weight="bold"))
svg.append(text(X(124.5), Y(73), "chaîne de Verkhoyansk", 8.5, SEP2, style="italic", weight="bold", rotate=-80))
svg.append(text(X(85), Y(77), "golfe boréal", 8, "#3f6b85", style="italic"))
svg.append(text(X(120), Y(62.3), "mer de l'Aldan ancienne", 8, "#3f6b85", style="italic"))
svg.append(text(X(86), Y(38), "Tarim", 8, "#4a3312", style="italic"))
svg.append(text(X(55), Y(31.6), "Paléo-Téthys", 10, "#4a6355", style="italic", weight="bold"))
svg.append(text(X(144.5), Y(55), "océan", 13, "#4a6355", style="italic", weight="bold"))
svg.append(text(X(144.5), Y(51.5), "Panthalassa", 13, "#4a6355", style="italic", weight="bold"))
svg.append(text(X(75), Y(87.2), "océan boréal", 9, "#3f6b85", style="italic"))
svg.append(text(X(52), MY + 14, "vers le pôle Nord", 8.5, SEP, style="italic"))
svg.append(f'<polygon points="{X(52):.1f},{MY+4} {X(50.8):.1f},{MY+10} {X(53.2):.1f},{MY+10}" fill="{SEP}"/>')

# ---------- rose des vents ----------
def rose(cx, cy, r=38):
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

svg.append(rose(X(147), Y(45), r=32))

# ---------- panneau latéral (légende + note + échelle) ----------
px, py, pw = 950, 96, 370
lines_l = [
    (SEP2, "line", "Chaînes de montagnes (hachures gravées)"),
    (RIVER, "line", "Cours d'eau reconstitués (noms imaginaires)"),
    ("#bcd4dd", "rect", "Mers épicontinentales peu profondes (0–200 m)"),
    ("#8fc0d4", "rect", "Océans Ouralien et paléo-asiatique en fermeture"),
    ("#c9ad7c", "rect", "Suture ouralienne en formation (trame)"),
    ("#c8c184", "rect", "Climat subtropical des marges sud"),
    ("#b3c2ae", "rect", "Climat tempéré des latitudes moyennes"),
    ("#a9bdc7", "rect", "Climat boréal et polaire au nord"),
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

ny = py + lh + 18
svg.append(f'<rect x="{px}" y="{ny}" width="{pw}" height="112" fill="#efe2c0" fill-opacity="0.88" stroke="{SEP}" stroke-width="1.4"/>')
svg.append(f'<rect x="{px+3}" y="{ny+3}" width="{pw-6}" height="106" fill="none" stroke="{SEP}" stroke-width="0.5"/>')
notes = ["Vers −290 Ma, la Sibérie (craton d'Angara)",
         "se soude à l'ensemble euraméricain par l'Oural ;",
         "l'océan paléo-asiatique se referme.",
         "Superficie ~6–7 millions de km² ; extension",
         "~3 000–4 000 km. Climats tempérés au sud,",
         "boréaux à polaires au nord (sans inlandsis)."]
for i, s in enumerate(notes):
    svg.append(text(px + pw / 2, ny + 20 + i * 16, s, 8.8, "#4a3a20", "start"))

sy = ny + 130
svg.append(f'<rect x="{px}" y="{sy}" width="{pw}" height="64" fill="#efe2c0" fill-opacity="0.88" stroke="{SEP}" stroke-width="1.4"/>')
svg.append(f'<rect x="{px+3}" y="{sy+3}" width="{pw-6}" height="58" fill="none" stroke="{SEP}" stroke-width="0.5"/>')
seg = PY * 30 / 4
for i in range(4):
    fill = SEP if i % 2 == 0 else "#efe2c0"
    svg.append(f'<rect x="{px + 35 + i * seg:.1f}" y="{sy + 34}" width="{seg:.1f}" height="7" fill="{fill}" stroke="{SEP}" stroke-width="0.8"/>')
svg.append(text(px + pw / 2, sy + 20, "3 330 km (30° de latitude)", 9.5, SEP))
svg.append(text(px + pw / 2, sy + 56, "Projection équirectangulaire", 8.5, SEP, style="italic"))

# ---------- cartouche ----------
cx0, cy0, cw, ch = MX, 12, MW, 56
svg.append(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" fill="#efe2c0" stroke="{SEP}" stroke-width="1.6"/>')
svg.append(f'<rect x="{cx0+4}" y="{cy0+4}" width="{cw-8}" height="{ch-8}" fill="none" stroke="{SEP}" stroke-width="0.6"/>')
svg.append(text(cx0 + cw / 2, cy0 + 24, "LA SIBÉRIE AU PERMIEN INFÉRIEN", 20, "#3a2c18", weight="bold", spacing="3"))
svg.append(text(cx0 + cw / 2, cy0 + 45, "il y a 290 millions d'années — craton d'Angara entre océan boréal, Oural en formation et Paléo-Téthys (toponymie imaginaire)", 11, "#5a4a30", style="italic"))

# ---------- cadre + graduations ----------
svg.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="none" stroke="{SEP}" stroke-width="2"/>')
svg.append(f'<rect x="{MX-6}" y="{MY-6}" width="{MW+12}" height="{MH+12}" fill="none" stroke="{SEP}" stroke-width="1"/>')
for lon in range(50, 151, 10):
    t = 4 if lon % 30 == 0 else 2.5
    for yy in (MY, MY + MH):
        svg.append(f'<line x1="{X(lon):.1f}" y1="{yy-t}" x2="{X(lon):.1f}" y2="{yy+t}" stroke="{SEP}" stroke-width="1"/>')
for lon in [60, 90, 120, 150]:
    lbl = f"{lon}°E"
    svg.append(text(X(lon), MY + MH + 16, lbl, 8, SEP))
    svg.append(text(X(lon), MY - 11, lbl, 8, SEP))
for lat in range(30, 90, 10):
    t = 4 if lat % 20 == 0 else 2.5
    for xx in (MX, MX + MW):
        svg.append(f'<line x1="{xx-t}" y1="{Y(lat):.1f}" x2="{xx+t}" y2="{Y(lat):.1f}" stroke="{SEP}" stroke-width="1"/>')
for lat in [40, 60, 80]:
    lbl = f"{lat}°N"
    svg.append(text(MX - 10, Y(lat) + 3, lbl, 8, SEP, "end"))
    svg.append(text(MX + MW + 8, Y(lat) + 3, lbl, 8, SEP, "start"))

svg.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
svg.append("</svg>")

with open("/workspace/siberie_-290Ma_atlas1850.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(svg))
print("SVG Sibérie écrit")
