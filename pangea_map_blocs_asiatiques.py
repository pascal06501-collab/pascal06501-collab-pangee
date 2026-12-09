#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Planche des blocs asiatiques à -290 Ma, style « atlas ancien 1850 ».
Tarim, Qaidam, Chine du Nord et du Sud, Indochine : blocs dérivant isolés
dans le domaine paléotéthysien, au nord du ruban cimmérien et de la
Néotéthys naissante."""

import math
import random

W, H = 1360, 810
MX, MY, MW, MH = 40, 86, 879, 527            # cadre : lon 70..140, lat 48..-10
LON0, LON1, LAT0, LAT1 = 70, 140, 48, -10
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
kazakh_s = [(69, 45.5), (82, 42), (87, 43.5), (92, 46), (91, 48), (69, 48)]
tarim = [(80, 36), (88, 33), (94, 37), (88, 41), (81, 40)]
qaidam = [(96, 32), (101, 31), (102, 35), (97, 36)]
ncb = [(103, 26), (112, 22), (122, 24), (127, 29), (122, 34), (112, 33), (104, 31)]
scb = [(100, 16), (108, 12), (118, 13), (124, 17), (120, 22), (112, 21), (103, 20)]
indo = [(97, 8), (105, 4), (112, 2), (115, 6), (108, 10), (101, 11)]
cim = [(72, 17), (80, 16), (92, 12), (98, 10), (104, 9), (101, 6), (96, 5),
       (88, 7), (75, 11), (72, 15)]
paleo = [(70, 46), (80, 42), (90, 38), (98, 36), (106, 34), (116, 33), (126, 34),
         (134, 32), (140, 33), (140, 12), (130, 10), (120, 12), (112, 10),
         (104, 11), (96, 13), (88, 15), (78, 18), (70, 22)]
neotethys = [(70, 9), (78, 5), (86, 2), (94, 0), (102, -1.5), (112, -2.5),
             (122, -3.5), (132, -2.5), (140, -3.5), (140, -10), (70, -10)]
sea_ncb_scb = [(100, 23), (108, 21), (117, 21.8), (121, 23.2), (113, 23.8), (103, 24.8)]
sea_scb_indo = [(99, 13.5), (107, 11.5), (114, 11.8), (112, 13.5), (104, 14.5), (99.5, 14.5)]
sea_ncb = [(109, 26.5), (117, 26), (120, 28), (113, 29.5), (108, 28.5)]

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

kazakh_d = perturb(kazakh_s, 0.28, 57)
tarim_d = perturb(tarim, 0.22, 63)
qaidam_d = perturb(qaidam, 0.18, 65)
ncb_d = perturb(ncb, 0.26, 67)
scb_d = perturb(scb, 0.24, 71)
indo_d = perturb(indo, 0.22, 73)
cim_d = perturb(cim, 0.25, 69)
lands_d = [kazakh_d, tarim_d, qaidam_d, ncb_d, scb_d, indo_d, cim_d]

# ---------- Paléo-Téthys, Néotéthys, mers épicontinentales ----------
svg.append(poly(paleo, "#8fc0d4", opacity=0.45))
svg.append(poly(neotethys, "#6fb0cc", opacity=0.5))
svg.append(poly(sea_ncb_scb, "#bcd4dd", opacity=0.5, stroke="#8fb2bd", sw=0.5))
svg.append(poly(sea_scb_indo, "#bcd4dd", opacity=0.5, stroke="#8fb2bd", sw=0.5))
svg.append(poly(sea_ncb, "#bcd4dd", opacity=0.5, stroke="#8fb2bd", sw=0.5))

# ---------- filets de côte ----------
for pts in lands_d:
    for wd, op in [(13, 0.10), (10.5, 0.14), (8, 0.19), (5.5, 0.26), (3, 0.36)]:
        svg.append(poly(pts, "none", stroke=SEA_LINE, sw=wd, opacity=op))

# ---------- terres ----------
svg.append(poly(kazakh_d, "#dcc190", stroke=COAST, sw=1.0))
svg.append(poly(tarim_d, "#dcc79a", stroke=COAST, sw=1.0))
svg.append(poly(qaidam_d, "#dcc79a", stroke=COAST, sw=1.0))
svg.append(poly(ncb_d, "#e0c894", stroke=COAST, sw=1.1))
svg.append(poly(scb_d, "#e0c894", stroke=COAST, sw=1.1))
svg.append(poly(indo_d, "#e0c894", stroke=COAST, sw=1.1))
svg.append(poly(cim_d, "#b7995e", stroke=COAST, sw=1.0))

# ---------- zones climatiques (lavis bornés aux terres) ----------
clip_polys = "".join(f'<polygon points="{P(pts)}"/>' for pts in lands_d)
svg.append(f'<clipPath id="landclip">{clip_polys}</clipPath>')
svg.append('<g clip-path="url(#landclip)">')
for lat_a, lat_b, col, op in [(-10, 20, "#7d9a5e", 0.16), (20, 42, "#c8c184", 0.16),
                              (42, 48, "#b3c2ae", 0.18)]:
    y1, y2 = Y(lat_a), Y(lat_b)
    svg.append(f'<rect x="{MX}" y="{y1:.1f}" width="{MW}" height="{y2 - y1:.1f}"'
               f' fill="{col}" fill-opacity="{op}"/>')
svg.append('</g>')
tarim_clip = "".join(f'<polygon points="{P(pts)}"/>' for pts in [tarim_d, qaidam_d])
svg.append(f'<clipPath id="aridclip">{tarim_clip}</clipPath>')
svg.append('<g clip-path="url(#aridclip)">')
svg.append(f'<rect x="{MX}" y="{Y(45):.1f}" width="{MW}" height="{Y(26) - Y(45):.1f}"'
           f' fill="#bd6f42" fill-opacity="0.18"/>')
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
    ([(82, 40), (87, 39.5), (92, 38)], "tianshaniques"),
    ([(96.5, 34), (101, 33)], "qaidam"),
    ([(107, 30), (115, 31), (123, 31)], "nord-chinoises"),
    ([(103, 18), (111, 17), (119, 17.5)], "sud-chinoises"),
    ([(99, 7), (106, 5), (112, 4)], "annamitiques"),
]
for ch, name in chains:
    hachures(ch, len(name) + 91)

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
    ([(84, 40), (86, 35.5)], "fleuve tarimien", (90.5, 37.5), -80),
    ([(108, 31), (112, 27), (116, 24.5)], "fleuve du Nord ancien", (120.5, 28.5), -75),
    ([(110, 29.5), (112, 28)], "", None, None, True),
    ([(106, 19), (110, 15), (114, 13.5)], "fleuve du Sud ancien", (102.5, 15.8), -70),
    ([(100, 9), (105, 6), (110, 3.5)], "fleuve indochinois", (108.5, 5.6), -24),
]
for r in rivers:
    river(r[0], 110 + len(str(r[0])), r[1], r[2] if len(r) > 2 else None,
          r[3] if len(r) > 3 else None, r[4] if len(r) > 4 else False)

# ---------- fosse de subduction paléotéthysienne ----------
svg.append(path("M " + " L ".join(f"{X(lo):.1f} {Y(la):.1f}" for lo, la in
           [(72, 18.5), (80, 17.5), (92, 13.5), (98, 11.5), (104, 10.8)]),
           stroke="#5c4a2e", sw=1.2, dash="8 5"))

# ---------- graticule ----------
for lon in [90, 120]:
    svg.append(f'<line x1="{X(lon):.1f}" y1="{MY}" x2="{X(lon):.1f}" y2="{MY+MH}" stroke="#8a7a58" stroke-opacity="0.22" stroke-width="0.8"/>')
for lat in [0, 20, 40]:
    svg.append(f'<line x1="{MX}" y1="{Y(lat):.1f}" x2="{MX+MW}" y2="{Y(lat):.1f}" stroke="#8a7a58" stroke-opacity="0.22" stroke-width="0.8"/>')

# ---------- libellés ----------
svg.append(text(X(86), Y(37), "Tarim", 8.5, "#4a3312", style="italic"))
svg.append(text(X(99), Y(32.5), "Qaidam", 7, "#4a3312", style="italic"))
svg.append(text(X(106), Y(28.5), "Chine du Nord", 10, "#4a3312", weight="bold"))
svg.append(text(X(110), Y(19.5), "Chine du Sud", 10, "#4a3312", weight="bold"))
svg.append(text(X(105), Y(8.5), "Indochine", 9.5, "#4a3312", weight="bold"))
svg.append(text(X(78), Y(13.5), "blocs cimmériens", 8, "#4a3312", style="italic"))
svg.append(text(X(80), Y(46), "Kazakhstania", 9, "#4a3312", weight="bold"))
svg.append(text(X(86), Y(24), "Paléo-Téthys", 13, "#4a6355", style="italic", weight="bold"))
svg.append(text(X(88), Y(17), "fosse de subduction", 7.5, "#5c4a2e", style="italic", rotate=-14))
svg.append(text(X(122), Y(-6), "Néotéthys (rift naissant)", 11, "#4a6355", style="italic", weight="bold"))
svg.append(text(X(103), Y(42.5), "océan paléo-asiatique", 8.5, "#3f6b85", style="italic"))
svg.append(text(X(134.5), Y(20), "océan", 12, "#4a6355", style="italic", weight="bold"))
svg.append(text(X(134.5), Y(17), "Panthalassa", 12, "#4a6355", style="italic", weight="bold"))
svg.append(text(X(97), MY + 14, "vers le pôle Nord", 8.5, SEP, style="italic"))
svg.append(f'<polygon points="{X(97):.1f},{MY+4} {X(95.8):.1f},{MY+10} {X(98.2):.1f},{MY+10}" fill="{SEP}"/>')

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

svg.append(rose(X(133), Y(5), r=30))

# ---------- panneau latéral (légende + note + échelle) ----------
px, py, pw = 950, 96, 370
lines_l = [
    (SEP2, "line", "Chaînes de montagnes (hachures gravées)"),
    (RIVER, "line", "Cours d'eau reconstitués (noms imaginaires)"),
    ("#bcd4dd", "rect", "Mers épicontinentales peu profondes (0–200 m)"),
    ("#8fc0d4", "rect", "Paléo-Téthys, golfe en fermeture"),
    ("#6fb0cc", "rect", "Néotéthys, rift océanique naissant"),
    ("#5c4a2e", "line", "Fosse de subduction paléotéthysienne"),
    ("#7d9a5e", "rect", "Climat tropical humide (blocs méridionaux)"),
    ("#c8c184", "rect", "Climat subtropical des marges nord"),
    ("#b3c2ae", "rect", "Climat tempéré au nord"),
    ("#bd6f42", "rect", "Climat aride des bassins intérieurs (Tarim–Qaidam)"),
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
notes = ["Vers −290 Ma, les blocs de Chine (Nord et Sud),",
         "le Tarim, le Qaidam et l'Indochine dérivent",
         "isolés dans le domaine paléotéthysien,",
         "séparés par des bras de mer peu profonds.",
         "Blocs de 1 000 à 2 500 km de long ;",
         "climats tropicaux à arides."]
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
svg.append(text(cx0 + cw / 2, cy0 + 24, "LES BLOCS ASIATIQUES AU PERMIEN INFÉRIEN", 19, "#3a2c18", weight="bold", spacing="2"))
svg.append(text(cx0 + cw / 2, cy0 + 45, "il y a 290 millions d'années — Tarim, Qaidam, Chine du Nord et du Sud, Indochine dans le domaine téthysien (toponymie imaginaire)", 10.5, "#5a4a30", style="italic"))

# ---------- cadre + graduations ----------
svg.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="none" stroke="{SEP}" stroke-width="2"/>')
svg.append(f'<rect x="{MX-6}" y="{MY-6}" width="{MW+12}" height="{MH+12}" fill="none" stroke="{SEP}" stroke-width="1"/>')
for lon in range(80, 131, 10):
    t = 4 if lon % 30 == 0 else 2.5
    for yy in (MY, MY + MH):
        svg.append(f'<line x1="{X(lon):.1f}" y1="{yy-t}" x2="{X(lon):.1f}" y2="{yy+t}" stroke="{SEP}" stroke-width="1"/>')
for lon in [90, 120]:
    lbl = f"{lon}°E"
    svg.append(text(X(lon), MY + MH + 16, lbl, 8, SEP))
    svg.append(text(X(lon), MY - 11, lbl, 8, SEP))
for lat in [0, 10, 20, 30, 40]:
    t = 4 if lat % 20 == 0 else 2.5
    for xx in (MX, MX + MW):
        svg.append(f'<line x1="{xx-t}" y1="{Y(lat):.1f}" x2="{xx+t}" y2="{Y(lat):.1f}" stroke="{SEP}" stroke-width="1"/>')
for lat, lbl in [(0, "0°"), (20, "20°N"), (40, "40°N")]:
    svg.append(text(MX - 10, Y(lat) + 3, lbl, 8, SEP, "end"))
    svg.append(text(MX + MW + 8, Y(lat) + 3, lbl, 8, SEP, "start"))

svg.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
svg.append("</svg>")

with open("/workspace/blocs_asiatiques_-290Ma_atlas1850.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(svg))
print("SVG blocs asiatiques écrit")
