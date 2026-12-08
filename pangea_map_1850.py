#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Version « atlas ancien » (rendu 1850) de la carte de la Pangée à -290 Ma.
Réutilise la géométrie validée de pangea_map.py, avec habillage gravé :
parchemin, filets de côte, hachures, rose des vents, cartouche, échelle ancienne."""

import math
import random

import pangea_map as geo

W, H = geo.W, geo.H
MX, MY, MW, MH = geo.MX, geo.MY, geo.MW, geo.MH
X, Y = geo.X, geo.Y

SEP = "#3a2c18"        # encre sépia
SEP2 = "#5f4a2a"       # hachures
COAST = "#6b5232"      # trait de côte
LAND = {
    "gondwana": "#d3b988", "laurentia": "#dcc494", "avalonia": "#d8bf8e",
    "baltica": "#d5bb8a", "siberia": "#d2b787", "kazakh": "#e0cc9c",
    "ural": "url(#hatch1850)", "tarim": "#ddc797", "qaidam": "#ddc797",
    "ncb": "#e2ce9e", "scb": "#e2ce9e", "indo": "#e2ce9e", "cimmeria": "#c6a974",
}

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
<pattern id="hatch1850" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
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
for (sx, sy, rx, ry, op) in [(1050, 640, 90, 60, 0.16), (170, 620, 70, 45, 0.14),
                             (1180, 150, 60, 90, 0.12), (620, 90, 110, 40, 0.10)]:
    svg.append(f'<ellipse cx="{sx}" cy="{sy}" rx="{rx}" ry="{ry}" fill="#a5834f" opacity="{op}" filter="url(#blur6)"/>')

# ---------- mer ----------
svg.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="url(#seaG)"/>')


def P(points):
    return " ".join(f"{X(lo):.1f},{Y(la):.1f}" for lo, la in points)


# ---------- teintes de végétation (sous les continents) ----------
green_n_gondwana = [(0, 11), (25, 16), (38, 14), (50, 12), (58, 12), (65, 8), (78, 3),
                    (85, 0), (92, -5), (98, -8), (98, -2), (85, -4), (70, 2), (50, 8),
                    (20, 8), (0, 7)]
green_laurentia = [(-95, 0), (-85, -2), (-74, 0), (-62, 2), (-50, 4), (-45, 6),
                   (-55, 7), (-70, 6), (-85, 4), (-95, 2)]
for g in (green_n_gondwana, green_laurentia):
    svg.append(f'<polygon points="{P(g)}" fill="#9aa875" opacity="0.35"/>')

# ---------- filets de côte (water-lining) ----------
def waterline(points):
    p = P(points)
    for wd, op in [(13, 0.10), (10.5, 0.14), (8, 0.19), (5.5, 0.26), (3, 0.36)]:
        svg.append(f'<polygon points="{p}" fill="none" stroke="#7f9b8e" stroke-width="{wd}" stroke-opacity="{op}"/>')

for pts in [geo.gondwana, geo.laurentia, geo.avalonia, geo.baltica, geo.siberia,
            geo.kazakh, geo.ural, geo.tarim, geo.qaidam, geo.ncb, geo.scb,
            geo.indo, geo.cim_top + geo.cim_bot]:
    waterline(pts)

# ---------- continents ----------
lands = [(geo.gondwana, "gondwana"), (geo.laurentia, "laurentia"), (geo.avalonia, "avalonia"),
         (geo.baltica, "baltica"), (geo.siberia, "siberia"), (geo.kazakh, "kazakh"),
         (geo.ural, "ural"), (geo.tarim, "tarim"), (geo.qaidam, "qaidam"),
         (geo.ncb, "ncb"), (geo.scb, "scb"), (geo.indo, "indo"),
         (geo.cim_top + geo.cim_bot, "cimmeria")]
for pts, key in lands:
    svg.append(f'<polygon points="{P(pts)}" fill="{LAND[key]}" stroke="{COAST}" stroke-width="1.1"/>')

# ---------- pointillé désertique ----------
random.seed(1850)


def stipple(zone, n):
    xs = [X(lo) for lo, _ in zone]
    ys = [Y(la) for _, la in zone]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    for _ in range(n):
        svg.append(f'<circle cx="{random.uniform(x0 + 4, x1 - 4):.1f}" cy="{random.uniform(y0 + 4, y1 - 4):.1f}" r="0.8" fill="#a5854e" opacity="0.5"/>')


stipple([(-45, -30), (-10, -30), (-10, -55), (-45, -55)], 260)
stipple([(-100, 5), (-80, 5), (-80, 22), (-100, 22)], 120)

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
            L = rng.uniform(3.2, 5.6)
            jx, jy = rng.uniform(-0.8, 0.8), rng.uniform(-0.8, 0.8)
            d += (f"M {cx + nx * L + jx:.1f} {cy + ny * L + jy:.1f} "
                  f"L {cx - nx * L + jx:.1f} {cy - ny * L + jy:.1f} ")
    svg.append(f'<path d="{d}" stroke="{SEP2}" stroke-width="0.9" stroke-opacity="0.65" fill="none"/>')
    ridge = "M " + " L ".join(f"{X(lo):.1f} {Y(la):.1f}" for lo, la in chain)
    svg.append(f'<path d="{ridge}" stroke="{SEP2}" stroke-width="1.5" fill="none"/>')


hachures([(-40, 10), (-32, 16), (-24, 26), (-18, 36), (-12, 44), (-2, 50), (8, 56), (18, 60)], 1)
hachures([(-36, 12), (-24, 14), (-12, 16), (0, 20), (12, 24), (24, 28)], 2)
hachures([(57, 55), (61, 46), (64, 36), (67, 27)], 3)
hachures([(-65, -48), (-50, -55), (-25, -60), (5, -62), (40, -61), (70, -60)], 4)

# ---------- graticule, équateur ----------
for lon in range(-150, 180, 30):
    svg.append(f'<line x1="{X(lon):.1f}" y1="{MY}" x2="{X(lon):.1f}" y2="{MY+MH}" stroke="#8a7a58" stroke-opacity="0.22" stroke-width="0.8"/>')
for lat in range(-60, 90, 30):
    if lat == 0:
        continue
    svg.append(f'<line x1="{MX}" y1="{Y(lat):.1f}" x2="{MX+MW}" y2="{Y(lat):.1f}" stroke="#8a7a58" stroke-opacity="0.22" stroke-width="0.8"/>')
svg.append(f'<line x1="{MX}" y1="{Y(0):.1f}" x2="{MX+MW}" y2="{Y(0):.1f}" stroke="#7a6a45" stroke-width="1.2" stroke-dasharray="9 5" stroke-opacity="0.7"/>')
svg.append(geo.text(MX + 8, Y(0) - 6, "Équateur", 9, "#7a6a45", "start", style="italic"))

# ---------- fosses de subduction ----------
svg.append(geo.path("M %.1f %.1f C %.1f %.1f, %.1f %.1f, %.1f %.1f" % (
    X(-122), Y(50), X(-132), Y(20), X(-128), Y(-15), X(-116), Y(-40)),
    stroke="#5c4a2e", sw=2.0, dash="8 5", opacity=0.85))
svg.append(geo.path("M %.1f %.1f C %.1f %.1f, %.1f %.1f, %.1f %.1f" % (
    X(-55), Y(-74), X(-5), Y(-83), X(55), Y(-83), X(100), Y(-75)),
    stroke="#5c4a2e", sw=2.0, dash="8 5", opacity=0.85))

# ---------- pôles ----------
svg.append(geo.star(X(140), Y(86)))
svg.append(geo.text(X(140), Y(80) - 4, "Pôle Nord", 10, SEP, weight="bold"))
svg.append(geo.star(X(20), Y(-72)))
svg.append(geo.text(X(20) + 12, Y(-70) + 4, "Pôle Sud", 10, SEP, "start", weight="bold"))

# ---------- libellés ----------
svg.append(geo.text(X(-5), Y(-33), "G O N D W A N A", 20, "#4a3312", weight="bold", spacing="4"))
svg.append(geo.text(X(-72), Y(14), "Laurentia", 14, "#4a3312", weight="bold"))
svg.append(geo.text(X(14), Y(56), "Baltica", 12.5, "#4a3312", weight="bold"))
svg.append(geo.text(X(106), Y(70), "Sibérie", 13.5, "#4a3312", weight="bold"))
svg.append(geo.text(X(77), Y(50), "Kazakhstania", 9, "#4a3312"))
svg.append(geo.text(X(50), Y(61), "Oural", 9, SEP2))
svg.append(geo.text(X(87), Y(37.5), "Tarim", 8.5, "#4a3312"))
svg.append(geo.text(X(99), Y(29.5), "Qaidam", 7.5, "#4a3312"))
svg.append(geo.text(X(115), Y(29), "Chine du Nord", 9, "#4a3312"))
svg.append(geo.text(X(112), Y(17.5), "Chine du Sud", 9, "#4a3312"))
svg.append(geo.text(X(106), Y(6.5), "Indochine", 8.5, "#4a3312"))
svg.append(geo.text(X(31), Y(28.5), "Blocs cimmériens", 9, "#3d2f14", weight="bold"))
svg.append(geo.text(X(-24), Y(11.5), "Avalonia", 8.5, "#4a3312"))

svg.append(geo.text(X(-128), Y(-28), "O C É A N   P A N T H A L A S S A", 18, "#55705f", style="italic", weight="bold", spacing="3", opacity=0.95))
svg.append(geo.text(X(-128), Y(-16), "plaines abyssales de 4 à 6 kilomètres de fond", 10, "#55705f", style="italic", opacity=0.95))
svg.append(geo.text(X(76), Y(25), "Paléo-Téthys", 13, "#4a6355", style="italic", weight="bold"))
svg.append(geo.text(X(76), Y(20), "bassin central de 2 à 4 km ; marges &lt; 200 m", 8.5, "#4a6355", style="italic"))
svg.append(geo.text(X(83), Y(3.5), "Néotéthys naissante", 9.5, "#3f5a48", style="italic", weight="bold"))
svg.append(geo.text(X(84), Y(-1), "rifting : 0,1 à 1,5 km", 8.5, "#3f5a48", style="italic"))
svg.append(geo.text(X(-116), Y(-48), "fosses de subduction", 9, "#5c4a2e", style="italic"))

svg.append(geo.path("M %.1f %.1f C %.1f %.1f, %.1f %.1f, %.1f %.1f" % (
    X(70), Y(9), X(80), Y(7), X(90), Y(5), X(98), Y(2)),
    stroke="#3f5a48", sw=1.3, opacity=0.8))
svg.append(f'<polygon points="{X(98):.1f},{Y(2):.1f} {X(96):.1f},{Y(4.4):.1f} {X(95.4):.1f},{Y(1.2):.1f}" fill="#3f5a48" opacity="0.8"/>')

# ---------- rose des vents ----------
def rose(cx, cy):
    parts = [f'<circle cx="{cx}" cy="{cy}" r="46" fill="none" stroke="{SEP}" stroke-width="1"/>',
             f'<circle cx="{cx}" cy="{cy}" r="40" fill="none" stroke="{SEP}" stroke-width="0.6" stroke-dasharray="2 3"/>']
    for k, (a, r) in enumerate([(i * 45 - 90, 44 if i % 2 == 0 else 30) for i in range(8)]):
        tip = (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
        b1 = (cx + 10 * math.cos(math.radians(a + 90)), cy + 10 * math.sin(math.radians(a + 90)))
        b2 = (cx + 10 * math.cos(math.radians(a - 90)), cy + 10 * math.sin(math.radians(a - 90)))
        fill = SEP if k % 2 == 0 else "#efe2c0"
        parts.append(f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {b1[0]:.1f},{b1[1]:.1f} {b2[0]:.1f},{b2[1]:.1f}" fill="{fill}" stroke="{SEP}" stroke-width="0.7"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="{SEP}"/>')
    for t, (dx, dy) in [("N", (0, -56)), ("S", (0, 66)), ("E", (58, 4)), ("O", (-58, 4))]:
        parts.append(geo.text(cx + dx, cy + dy, t, 11, SEP, weight="bold"))
    return "".join(parts)


svg.append(rose(X(150), Y(38)))

# ---------- panneau de repères (style ancien) ----------
px, py, pw = 56, 96, 252
lines = [
    ("#7f9b8e", "Paléo-Téthys : golfe de 5 000–8 000 km"),
    ("",        "      × 2 000–4 000 km ; centre 2–4 km"),
    ("#a9cfe4", "Néotéthys : chenal de rifting naissant"),
    ("",        "      (quelques centaines à 1 500 km)"),
    ("#b9d4c9", "Mers épicontinentales : 0 à 200 m"),
    ("#d3b988", "Gondwana : ~100 millions de km²"),
    ("#dcc494", "Laurentia : ~25–26 millions de km²"),
    ("#d5bb8a", "Baltica : ~6–8 millions de km²"),
    ("#d2b787", "Sibérie : ~6–7 millions de km²"),
    ("#e2ce9e", "Chine du N. et du S. : ~1,5–2 M km² chacun"),
    ("#c6a974", "Blocs cimmériens : lanières de 500–1 500 km"),
]
ph = 30 + 17 * len(lines)
svg.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#efe2c0" fill-opacity="0.88" stroke="{SEP}" stroke-width="1.4"/>')
svg.append(f'<rect x="{px+3}" y="{py+3}" width="{pw-6}" height="{ph-6}" fill="none" stroke="{SEP}" stroke-width="0.5"/>')
svg.append(geo.text(px + pw / 2, py + 20, "REPÈRES CHIFFRÉS", 11, SEP, weight="bold", spacing="2"))
for i, (col, s) in enumerate(lines):
    ly = py + 38 + i * 17
    if col:
        svg.append(f'<rect x="{px+10}" y="{ly-8}" width="9" height="9" fill="{col}" stroke="{SEP}" stroke-opacity="0.5"/>')
    svg.append(geo.text(px + 26, ly, s, 9.2, "#4a3a20", "start"))

# ---------- échelle ancienne ----------
bar_x, bar_y = MX + 16, MY + MH - 20
for i in range(4):
    fill = SEP if i % 2 == 0 else "#efe2c0"
    svg.append(f'<rect x="{bar_x + i * 25}" y="{bar_y}" width="25" height="7" fill="{fill}" stroke="{SEP}" stroke-width="0.8"/>')
svg.append(geo.text(bar_x + 116, bar_y + 7, "Échelle : 3 300 kilomètres (30° de longitude à l'équateur)", 9.5, SEP, "start"))

# ---------- cartouche de titre ----------
cx0, cy0, cw, ch = W / 2 - 340, 12, 680, 52
svg.append(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" fill="#efe2c0" stroke="{SEP}" stroke-width="1.6"/>')
svg.append(f'<rect x="{cx0+4}" y="{cy0+4}" width="{cw-8}" height="{ch-8}" fill="none" stroke="{SEP}" stroke-width="0.6"/>')
svg.append(geo.text(W / 2, cy0 + 23, "LA PANGÉE AU PERMIEN INFÉRIEN", 19, "#3a2c18", weight="bold", spacing="3"))
svg.append(geo.text(W / 2, cy0 + 42, "il y a 290 millions d'années — dressée d'après les dernières connaissances géologiques", 11, "#5a4a30", style="italic"))

# ---------- cadre + graduations ----------
svg.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="none" stroke="{SEP}" stroke-width="2"/>')
svg.append(f'<rect x="{MX-6}" y="{MY-6}" width="{MW+12}" height="{MH+12}" fill="none" stroke="{SEP}" stroke-width="1"/>')
for lon in range(-150, 180, 30):
    for yy in (MY, MY + MH):
        svg.append(f'<line x1="{X(lon):.1f}" y1="{yy-4}" x2="{X(lon):.1f}" y2="{yy+4}" stroke="{SEP}" stroke-width="1"/>')
    lbl = f"{abs(lon)}°{'E' if lon > 0 else 'O' if lon < 0 else ''}"
    svg.append(geo.text(X(lon), MY + MH + 16, lbl, 8, SEP))
for lat in range(-60, 90, 30):
    svg.append(f'<line x1="{MX-4}" y1="{Y(lat):.1f}" x2="{MX+4}" y2="{Y(lat):.1f}" stroke="{SEP}" stroke-width="1"/>')
    lbl = f"{abs(lat)}°{'N' if lat > 0 else 'S' if lat < 0 else ''}"
    svg.append(geo.text(MX - 10, Y(lat) + 3, lbl, 8, SEP, "end"))

svg.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')

svg.append("</svg>")

with open("/workspace/pangee_-290Ma_atlas1850.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(svg))
print("SVG 1850 écrit")
