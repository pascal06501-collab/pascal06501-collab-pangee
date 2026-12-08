#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Carte du Gondwana seul à -290 Ma, style « atlas ancien 1850 ».
Côtes détaillées (perturbées à la façon des gravures), réseau hydrographique
imaginé mais plausible, chaînes de montagnes hachurées, mers épicontinentales."""

import math
import random

W, H = 1360, 810
MX, MY, MW, MH = 40, 86, 1280, 527          # cadre : lon -85..175, lat 25..-82
LON0, LON1, LAT0, LAT1 = -85, 175, 25, -82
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

def poly(points, fill, stroke="none", sw=1.0, opacity=None, extra=""):
    op = f' fill-opacity="{opacity}"' if opacity is not None else ""
    return f'<polygon points="{P(points)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{op} {extra}/>'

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

# ---------- parchemin ----------
svg.append(f'<rect width="{W}" height="{H}" fill="url(#parch)"/>')
svg.append(f'<rect width="{W}" height="{H}" filter="url(#paper)"/>')
for (sx, sy, rx, ry, op) in [(1150, 640, 100, 60, 0.16), (150, 700, 80, 45, 0.14),
                             (1240, 180, 60, 90, 0.12), (660, 60, 120, 36, 0.10)]:
    svg.append(f'<ellipse cx="{sx}" cy="{sy}" rx="{rx}" ry="{ry}" fill="#a5834f" opacity="{op}" filter="url(#blur6)"/>')

# ---------- mer ----------
svg.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="url(#seaG)"/>')

# ---------- géographie : outline unique du Gondwana ----------
gondwana = [
    (-14, 8), (-6, 10), (2, 12), (10, 13), (18, 14), (26, 15), (34, 16), (42, 15),
    (48, 17), (54, 18), (60, 18), (64, 15), (67, 10), (69, 4), (71, -2), (74, -6),
    (78, -8), (83, -7), (87, -3), (90, 1), (93, 5), (96, 0), (100, -3), (104, -6),
    (109, -10), (114, -13), (120, -15), (126, -14), (132, -12), (138, -10), (143, -10), (146, -13),
    (149, -18), (151, -26), (150, -33), (147, -40), (143, -47), (138, -53),
    (132, -59), (125, -64), (117, -67), (108, -68), (99, -69), (90, -69), (81, -67),
    (72, -65), (63, -63), (54, -63), (45, -64), (36, -66), (26, -68), (15, -70),
    (3, -71), (-9, -71), (-21, -70), (-33, -68), (-44, -66), (-53, -63), (-58, -58), (-62, -53),
    (-66, -48), (-69, -42), (-70, -36), (-72, -30), (-74, -24), (-76, -17), (-78, -10),
    (-79, -3), (-77, 3), (-72, 7), (-66, 9), (-58, 10), (-50, 10), (-44, 8), (-30, 7), (-16, 8),
]
madagascar = [(44, -12), (48, -11), (50, -17), (48, -23), (45, -23), (43, -18)]

# ---------- perturbation gravée des côtes ----------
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

gondwana_d = perturb(gondwana, 0.42, 29)
madagascar_d = perturb(madagascar, 0.28, 31)

# ---------- lavis de végétation tropicale ----------
green1 = [(0, 8), (18, 11), (34, 13), (48, 14), (60, 14), (66, 10), (69, 4), (71, -2),
          (74, -6), (78, -8), (83, -7), (83, -4), (74, -2), (66, 4), (56, 8), (40, 8), (20, 6), (4, 5)]
green2 = [(-72, 5), (-62, 8), (-52, 8), (-44, 7), (-40, 4), (-44, 2), (-54, 3), (-64, 3), (-70, 2)]
for g in (green1, green2):
    svg.append(poly(g, "#9aa875", opacity=0.35))

# ---------- filets de côte ----------
for pts in (gondwana_d, madagascar_d):
    for wd, op in [(13, 0.10), (10.5, 0.14), (8, 0.19), (5.5, 0.26), (3, 0.36)]:
        svg.append(poly(pts, "none", stroke=SEA_LINE, sw=wd, opacity=op))

# ---------- terres ----------
svg.append(poly(gondwana_d, "#d3b988", stroke=COAST, sw=1.2))
svg.append(poly(madagascar_d, "#d6ba8a", stroke=COAST, sw=1.0))

# ---------- zones climatiques (lavis bornés aux terres) ----------
svg.append(f'<clipPath id="landclip"><polygon points="{P(gondwana_d)}"/>'
           f'<polygon points="{P(madagascar_d)}"/></clipPath>')
svg.append('<g clip-path="url(#landclip)">')
for lat_a, lat_b, col, op in [(25, -10, "#7d9a5e", 0.20),
                              (-10, -25, "#bd6f42", 0.16),
                              (-25, -40, "#c8c184", 0.20),
                              (-40, -58, "#b3c2ae", 0.24),
                              (-58, -82, "#a9bdc7", 0.35)]:
    y1, y2 = Y(lat_a), Y(lat_b)
    svg.append(f'<rect x="{MX}" y="{y1:.1f}" width="{MW}" height="{y2 - y1:.1f}"'
               f' fill="{col}" fill-opacity="{op}"/>')
svg.append('</g>')

# ---------- mers épicontinentales & détroits ----------
seas = [
    ([(0, 10), (14, 12), (20, 10), (12, 7), (2, 8)], 0.55),
    ([(22, -27), (30, -29), (33, -24), (27, -22)], 0.6),
    ([(-52, -18), (-44, -20), (-45, -27), (-53, -25)], 0.55),
    ([(120, -25), (132, -26), (130, -33), (120, -31)], 0.5),
    ([(41, -6), (44, -10), (46, -20), (43, -25), (40, -22), (40, -10)], 0.5),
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

stipple([(8, -12), (30, -12), (30, -20), (8, -20)], 200)
stipple([(-60, -34), (-48, -34), (-48, -42), (-60, -42)], 130)
stipple([(116, -30), (134, -30), (134, -36), (116, -36)], 110)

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
    ([(16, -32), (22, -36), (28, -36), (33, -33)], "Gondwanides"),
    ([(-64, -42), (-59, -47), (-62, -52)], "Patagonides"),
    ([(-52, -70), (-44, -73), (-36, -71)], "Monts Ellsworth"),
    ([(120, -71), (104, -73), (86, -72), (68, -70)], "Monts Transantarctiques"),
    ([(146, -22), (149, -30), (146, -37)], "Orogène de Nouvelle-Galles"),
    ([(13, -19), (17, -24), (20, -28)], "Chaîne du Damara"),
    ([(-46, -11), (-42, -16), (-44, -22)], "Socle brésilien"),
    ([(-58, 2), (-53, 0), (-48, 1)], "socle guyanais"),
    ([(34, -9), (36, -15), (37, -21)], "Ceinture du Mozambique"),
    ([(44, 7), (48, 5), (52, 6)], "Socle arabo-nubien"),
    ([(70, 2), (74, -1), (78, -4)], "Chaîne transl-Indienne"),
    ([(126, -22), (131, -25), (136, -23)], "orogène centro-australien"),
]
for ch, name in chains:
    hachures(ch, len(name) + 7)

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
        ex = out[-1][0] + (out[-1][0] - out[-2][0]) * 0.5
        ey = out[-1][1] + (out[-1][1] - out[-2][1]) * 0.5
        out.append((ex, ey))
    d = "M " + " L ".join(f"{X(lo):.1f} {Y(la):.1f}" for lo, la in out)
    svg.append(path(d, stroke=RIVER, sw=0.8 if trib else 1.2, opacity=0.9))
    if name and name_pos:
        rot = name_rot if name_rot is not None else -8
        svg.append(text(X(name_pos[0]), Y(name_pos[1]), name, 8, RIVER, style="italic", rotate=rot))

rivers = [
    ([(24, -34), (22, -30), (24, -26), (27, -25)], "fleuve du Karoo", (23.5, -29)),
    ([(17, -24), (15, -27), (15.5, -29.5)], "fleuve namibien", (13.5, -26), -70),
    ([(30, -4), (24, -6), (18, -7), (12, -8), (8, -7.5)], "fleuve du Congo ancien", (21, -4.8)),
    ([(18, -3), (14, -5), (12.5, -7.5)], "", None, None, True),
    ([(16, 8), (12, 10), (8, 11), (5, 11.8)], "fleuve saharien", (13, 8.2)),
    ([(34, 8), (36, 11), (38, 13.5)], "fleuve égyptien", (34.5, 10.5), 55),
    ([(52, 8), (56, 11), (60, 14)], "fleuve d'Arabie", (52.5, 10.8), 35),
    ([(76, -2), (73, 1), (70, 4), (68.5, 5.5)], "grand fleuve indien", (74.5, 0.2), -30),
    ([(82, -6), (85, -3), (88.5, -1.5)], "", None, None, True),
    ([(88, -2), (90, 1), (91.5, 4.6)], "fleuve du Bengale ancien", (91.5, 0.5), 65),
    ([(-46, -10), (-47, -14), (-50, -18), (-52, -22)], "rio brésilien", (-47.5, -12.5), -65),
    ([(-50, -26), (-53, -29), (-58, -33), (-60.5, -37.5)], "rio paranéen", (-55.5, -30.5), -30),
    ([(-58, -38), (-60, -42), (-63, -45), (-64.8, -47)], "fleuve des pampas", (-60.5, -40.8), -55),
    ([(128, -20), (122, -22), (115, -24), (110, -26), (107.5, -26.5)], "fleuve australien occidental", (122, -20.8)),
    ([(132, -22), (129, -26), (126, -30), (125, -30.5)], "", None, None, True),
    ([(144, -22), (146, -28), (148, -34)], "fleuve du Queensland", (146.5, -26.5), 65),
    ([(36, -14), (38, -17), (39, -21), (38.5, -23.5)], "fleuve de Mozambique", (40.5, -17.5), 65),
]
for r in rivers:
    river(r[0], 40 + len(str(r[0])), r[1], r[2] if len(r) > 2 else None,
          r[3] if len(r) > 3 else None, r[4] if len(r) > 4 else False)

svg.append(f'<ellipse cx="{X(26):.1f}" cy="{Y(-25.5):.1f}" rx="5" ry="3" fill="#bcd4dd" stroke="#8fb2bd" stroke-width="0.6"/>')
svg.append(f'<ellipse cx="{X(-49):.1f}" cy="{Y(-22.5):.1f}" rx="4.5" ry="2.6" fill="#bcd4dd" stroke="#8fb2bd" stroke-width="0.6"/>')

# ---------- marge cimmérienne & Néotéthys ----------
strip_w = [(58, 20), (66, 18), (74, 15), (82, 12), (88, 10), (84, 8), (74, 11), (66, 14), (59, 16)]
strip_e = [(92, 12), (100, 10), (110, 8), (120, 7), (130, 8), (140, 10), (136, 13), (126, 11), (114, 11), (104, 12), (95, 15)]
svg.append(poly(strip_w, "#c6a974", stroke=COAST, sw=0.9))
svg.append(poly(strip_e, "#c6a974", stroke=COAST, sw=0.9))
neotethys = [(58, 16), (72, 11), (86, 6), (100, 1), (110, -4), (118, -9), (114, -12),
             (104, -8), (92, -3), (80, 2), (68, 8), (59, 13)]
svg.append(poly(neotethys, "#8fc0d4", opacity=0.45))
svg.append(path("M %.1f %.1f L %.1f %.1f" % (X(90), Y(6), X(96), Y(6)), stroke="#3f5a48", sw=1.2))
svg.append(f'<polygon points="{X(97.5):.1f},{Y(6):.1f} {X(94.5):.1f},{Y(6.8):.1f} {X(95):.1f},{Y(4.2):.1f}" fill="#3f5a48" opacity="0.85"/>')

# fosses de subduction
svg.append(path("M %.1f %.1f C %.1f %.1f, %.1f %.1f, %.1f %.1f" % (
    X(-80), Y(-58), X(-84), Y(-40), X(-84), Y(-15), X(-82), Y(5)),
    stroke="#5c4a2e", sw=2.0, dash="8 5", opacity=0.85))
svg.append(path("M %.1f %.1f C %.1f %.1f, %.1f %.1f, %.1f %.1f" % (
    X(155), Y(-55), X(159), Y(-45), X(159), Y(-28), X(155), Y(-18)),
    stroke="#5c4a2e", sw=2.0, dash="8 5", opacity=0.85))

# ---------- graticule ----------
for lon in range(-60, 180, 30):
    svg.append(f'<line x1="{X(lon):.1f}" y1="{MY}" x2="{X(lon):.1f}" y2="{MY+MH}" stroke="#8a7a58" stroke-opacity="0.22" stroke-width="0.8"/>')
for lat in [20, -20, -40, -60, -80]:
    svg.append(f'<line x1="{MX}" y1="{Y(lat):.1f}" x2="{MX+MW}" y2="{Y(lat):.1f}" stroke="#8a7a58" stroke-opacity="0.22" stroke-width="0.8"/>')
svg.append(f'<line x1="{MX}" y1="{Y(0):.1f}" x2="{MX+MW}" y2="{Y(0):.1f}" stroke="#7a6a45" stroke-width="1.1" stroke-dasharray="9 5" stroke-opacity="0.7"/>')
svg.append(text(MX + 6, Y(0) - 5, "Équateur", 8.5, "#7a6a45", "start", style="italic"))

# ---------- pôles ----------
def star(cx, cy, r=6, fill="#efe2c0", stroke=SEP):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.42
        a = -math.pi / 2 + i * math.pi / 5
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
svg.append(star(X(15), Y(-64)))
svg.append(text(X(15) + 11, Y(-62.5) + 3, "Pôle Sud", 10, SEP, "start", weight="bold"))

# ---------- libellés ----------
svg.append(text(X(30), Y(-28), "G O N D W A N A", 27, "#4a3312", weight="bold", spacing="5"))
svg.append(text(X(20), Y(-6), "AFRIQUE", 14, "#4a3312", weight="bold", spacing="2"))
svg.append(text(X(-58), Y(-16), "Amérique du Sud", 12.5, "#4a3312", weight="bold", style="italic"))
svg.append(text(X(46.5), Y(-27), "Madagascar", 8.5, "#4a3312", style="italic"))
svg.append(text(X(76), Y(-11.5), "INDE", 11, "#4a3312", weight="bold", spacing="2"))
svg.append(text(X(92), Y(-14), "AUSTRALIE", 13, "#4a3312", weight="bold", spacing="2"))
svg.append(text(X(88), Y(-66), "ANTARCTIQUE", 13, "#4a3312", weight="bold", spacing="2"))
svg.append(text(X(56), Y(15.5), "Arabie", 9.5, "#4a3312", weight="bold"))
svg.append(text(X(-72), Y(11.5), "Amazonie", 9.5, "#4a3312", style="italic"))
svg.append(text(X(-57), Y(-56.5), "péninsule", 8.5, "#4a3312", style="italic", rotate=32))
svg.append(text(X(70), Y(21.5), "blocs cimmériens (détachement en cours)", 9, "#3d2f14", weight="bold", style="italic"))
svg.append(text(X(87), Y(3.2), "Néotéthys en ouverture", 9.5, "#2e4a3c", style="italic", weight="bold"))
svg.append(text(X(120), Y(16), "Paléo-Téthys", 14, "#4a6355", style="italic", weight="bold"))
svg.append(text(X(120), Y(11.5), "bassin en fermeture progressive", 8.5, "#4a6355", style="italic"))
svg.append(text(X(-50), Y(-56), "O C É A N   P A N T H A L A S S A", 15, "#55705f", style="italic", weight="bold", spacing="2", rotate=8))
svg.append(text(X(-50), Y(-61.5), "plaines abyssales de 4 à 6 kilomètres", 9, "#55705f", style="italic", rotate=8))
svg.append(text(X(48), Y(-73.5), "fosses de subduction", 9, "#5c4a2e", style="italic"))
svg.append(text(X(24), Y(-25.5), "lac", 7.5, RIVER, style="italic"))
svg.append(text(X(-44), Y(-19.5), "mer épicontinentale", 7.5, "#3f6b85", style="italic", rotate=-8))
svg.append(text(X(10), Y(9.2), "mer saharienne", 7.5, "#3f6b85", style="italic"))
svg.append(text(X(27), Y(-28.5), "mer du Karoo", 7.5, "#3f6b85", style="italic"))
svg.append(text(X(44.5), Y(-8.5), "détroit du", 7, "#3f6b85", style="italic"))
svg.append(text(X(44.5), Y(-10.3), "Mozambique", 7, "#3f6b85", style="italic"))
svg.append(text(X(16), Y(-33.8), "Gondwanides", 8.5, SEP2, style="italic", weight="bold"))
svg.append(text(X(137), Y(-21.5), "orogène de", 8, SEP2, style="italic"))
svg.append(text(X(137), Y(-24.2), "Nouvelle-Galles", 8, SEP2, style="italic"))
svg.append(text(X(98), Y(-71.8), "Monts Transantarctiques", 8.5, SEP2, style="italic", weight="bold"))
svg.append(text(X(15), Y(-20.8), "Chaîne du Damara", 8.5, SEP2, style="italic", weight="bold"))
svg.append(text(X(-45.5), Y(-13.2), "Socle brésilien", 8.5, SEP2, style="italic"))
svg.append(text(X(34), Y(-23.5), "Ceinture du", 8, SEP2, style="italic"))
svg.append(text(X(34), Y(-26.2), "Mozambique", 8, SEP2, style="italic"))
svg.append(text(X(-30), Y(-66), "inlandsis glaciaire", 8.5, "#41525c", style="italic"))
svg.append(text(X(58), Y(-48), "zone froide humide", 8.5, "#4c5a4a", style="italic"))
svg.append(text(X(48), Y(-40), "zone tempérée", 8.5, "#6a5a2e", style="italic"))
svg.append(text(X(112), Y(-16), "ceinture aride", 8.5, "#8a4a28", style="italic"))
svg.append(text(X(-25), Y(3), "zone tropicale humide", 8.5, "#4c5a33", style="italic"))

# ---------- rose des vents ----------
def rose(cx, cy, r=42):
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

svg.append(rose(X(163), Y(-64)))

# ---------- légende (bandeau bas) ----------
px, py, pw = 40, 628, 700
lines_l = [
    ("#5f4a2a", "line", "Chaînes de montagnes (hachures gravées)"),
    (RIVER, "line", "Cours d'eau reconstitués (noms imaginaires)"),
    ("#bcd4dd", "rect", "Mers épicontinentales et détroits peu profonds (0–200 m)"),
    ("#9aa875", "rect", "Lavis de végétation tropicale sur les marges"),
    ("#a5854e", "dot", "Pointillé : zones arides de l'intérieur"),
    ("#a9bdc7", "rect", "Climat glaciaire : inlandsis polaire et franges"),
    ("#7d9a5e", "rect", "Climat tropical humide des marges nord"),
    ("#bd6f42", "rect", "Ceinture aride subtropicale (dunes et évaporites)"),
    ("#8fc0d4", "rect", "Néotéthys : chenal de rifting en ouverture"),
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
svg.append('<rect x="750" y="668" width="300" height="64" fill="#efe2c0" fill-opacity="0.88" stroke="#3a2c18" stroke-width="1.4"/>')
svg.append('<rect x="753" y="671" width="294" height="58" fill="none" stroke="#3a2c18" stroke-width="0.5"/>')
bar_x, bar_y = 790, 700
for i in range(4):
    fill = SEP if i % 2 == 0 else "#efe2c0"
    svg.append(f'<rect x="{bar_x + i * 31}" y="{bar_y}" width="31" height="7" fill="{fill}" stroke="{SEP}" stroke-width="0.8"/>')
svg.append(text(bar_x + 62, bar_y - 6, "3 300 km (30° de longitude à l'équateur)", 9.5, SEP))
svg.append(text(bar_x + 62, bar_y + 22, "Projection équirectangulaire", 8.5, SEP, style="italic"))

# ---------- cartouche ----------
cx0, cy0, cw, ch = W / 2 - 360, 12, 720, 56
svg.append(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" fill="#efe2c0" stroke="{SEP}" stroke-width="1.6"/>')
svg.append(f'<rect x="{cx0+4}" y="{cy0+4}" width="{cw-8}" height="{ch-8}" fill="none" stroke="{SEP}" stroke-width="0.6"/>')
svg.append(text(W / 2, cy0 + 24, "LE GONDWANA AU PERMIEN INFÉRIEN", 20, "#3a2c18", weight="bold", spacing="3"))
svg.append(text(W / 2, cy0 + 45, "il y a 290 millions d'années — côtes, fleuves et montagnes reconstitués (toponymie imaginaire)", 11, "#5a4a30", style="italic"))

# ---------- cadre + graduations ----------
svg.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="none" stroke="{SEP}" stroke-width="2"/>')
svg.append(f'<rect x="{MX-6}" y="{MY-6}" width="{MW+12}" height="{MH+12}" fill="none" stroke="{SEP}" stroke-width="1"/>')
for lon in range(-80, 180, 10):
    t = 4 if lon % 30 == 0 else 2.5
    for yy in (MY, MY + MH):
        svg.append(f'<line x1="{X(lon):.1f}" y1="{yy-t}" x2="{X(lon):.1f}" y2="{yy+t}" stroke="{SEP}" stroke-width="1"/>')
for lon in range(-60, 180, 30):
    lbl = f"{abs(lon)}°{'E' if lon > 0 else 'O' if lon < 0 else ''}"
    svg.append(text(X(lon), MY + MH + 16, lbl, 8, SEP))
    svg.append(text(X(lon), MY - 11, lbl, 8, SEP))
for lat in range(20, -81, -10):
    t = 4 if lat % 20 == 0 else 2.5
    for xx in (MX, MX + MW):
        svg.append(f'<line x1="{xx-t}" y1="{Y(lat):.1f}" x2="{xx+t}" y2="{Y(lat):.1f}" stroke="{SEP}" stroke-width="1"/>')
for lat in [20, 0, -20, -40, -60, -80]:
    lbl = f"{abs(lat)}°{'N' if lat > 0 else 'S' if lat < 0 else ''}"
    svg.append(text(MX - 10, Y(lat) + 3, lbl, 8, SEP, "end"))
    svg.append(text(MX + MW + 8, Y(lat) + 3, lbl, 8, SEP, "start"))

svg.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
svg.append("</svg>")

with open("/workspace/gondwana_-290Ma_atlas1850.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(svg))
print("SVG Gondwana écrit")
