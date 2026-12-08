#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère une carte schématique SVG de la Pangée à -290 Ma (Permien inférieur)."""

W, H = 1280, 780
MX, MY, MW, MH = 40, 70, 1200, 640          # cadre de la carte
PPLON = MW / 360.0                           # px par degré de longitude
PPLAT = MH / 180.0                           # px par degré de latitude


def X(lon):
    return MX + (lon + 180) * PPLON


def Y(lat):
    return MY + (90 - lat) * PPLAT


def poly(points, fill, stroke="#8a6b3d", sw=1.2, opacity=1.0, extra=""):
    p = " ".join(f"{X(lo):.1f},{Y(la):.1f}" for lo, la in points)
    op = f' fill-opacity="{opacity}"' if opacity < 1 else ""
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{op} {extra}/>'


def path(d, fill="none", stroke="#000", sw=1.0, dash="", opacity=1.0, linecap="round"):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    op = f' stroke-opacity="{opacity}"' if opacity < 1 else ""
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"'
            f'{da}{op} stroke-linecap="{linecap}" stroke-linejoin="round"/>')


def text(x, y, s, size=11, fill="#1a1a1a", anchor="middle", style="", weight="normal",
         spacing="", opacity=None):
    st = f' font-style="{style}"' if style else ""
    wt = f' font-weight="{weight}"' if weight != "normal" else ""
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    op = f' fill-opacity="{opacity}"' if opacity is not None else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="Georgia, serif" font-size="{size}"'
            f' fill="{fill}" text-anchor="{anchor}"{st}{wt}{ls}{op}>{s}</text>')


def path_text(d, s, size=10, fill="#1a1a1a", spacing="2"):
    return (f'<text font-family="Georgia, serif" font-size="{size}" fill="{fill}"'
            f' letter-spacing="{spacing}"><textPath href="{d}" startOffset="50%"'
            f' text-anchor="middle">{s}</textPath></text>')


svg = []
svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"'
           f' viewBox="0 0 {W} {H}" font-family="Georgia, serif">')
svg.append(f'''<defs>
<linearGradient id="ocean" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#2a6ba0"/><stop offset="0.5" stop-color="#1d5787"/>
  <stop offset="1" stop-color="#164a75"/>
</linearGradient>
<radialGradient id="abyss" cx="0.5" cy="0.5" r="0.7">
  <stop offset="0" stop-color="#123f66" stop-opacity="0.55"/>
  <stop offset="1" stop-color="#123f66" stop-opacity="0"/>
</radialGradient>
<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <rect width="6" height="6" fill="#b8934f"/>
  <line x1="0" y1="0" x2="0" y2="6" stroke="#7a5a2e" stroke-width="1.6"/>
</pattern>
</defs>''')

# fond
svg.append(f'<rect width="{W}" height="{H}" fill="#f4efe4"/>')

# ---- OCÉANS ----
svg.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="url(#ocean)" stroke="#333" stroke-width="2"/>')
# plaines abyssales (centre du Panthalassa, face opposée à la Pangée)
svg.append(f'<ellipse cx="{X(-125):.0f}" cy="{Y(-25):.0f}" rx="260" ry="200" fill="url(#abyss)"/>')
svg.append(f'<ellipse cx="{X(150):.0f}" cy="{Y(0):.0f}" rx="150" ry="170" fill="url(#abyss)"/>')

# ---- graticule ----
for lon in range(-150, 180, 30):
    svg.append(f'<line x1="{X(lon):.1f}" y1="{MY}" x2="{X(lon):.1f}" y2="{MY+MH}" stroke="#ffffff" stroke-opacity="0.10" stroke-width="1"/>')
for lat in range(-60, 90, 30):
    if lat == 0:
        continue
    svg.append(f'<line x1="{MX}" y1="{Y(lat):.1f}" x2="{MX+MW}" y2="{Y(lat):.1f}" stroke="#ffffff" stroke-opacity="0.10" stroke-width="1"/>')
# équateur
svg.append(f'<line x1="{MX}" y1="{Y(0):.1f}" x2="{MX+MW}" y2="{Y(0):.1f}" stroke="#ffe9b0" stroke-opacity="0.65" stroke-width="1.4" stroke-dasharray="10 6"/>')
svg.append(text(MX + 8, Y(0) - 6, "Équateur", 9, "#ffe9b0", "start"))

# ---- Paléo-Téthys (teinte intermédiaire, golfe ouvert vers l'est) ----
paleo = [(20, 28), (40, 32), (60, 34), (80, 34), (95, 32), (105, 26), (115, 24),
         (130, 22), (150, 16), (179, 14), (179, 2), (150, 4), (130, 6), (115, 10),
         (104, 11), (96, 12), (88, 14), (80, 16), (66, 20), (52, 24), (40, 26), (30, 25)]
svg.append(poly(paleo, "#4a8cbf", stroke="none", opacity=0.5))

# ---- Néotéthys (chenal de rifting peu profond entre Gondwana et blocs cimmériens) ----
neotethys = [(30, 19), (45, 20), (60, 16), (75, 11), (88, 7), (96, 5), (101, 6),
             (101, -7), (92, -5), (85, 0), (78, 3), (70, 5), (65, 8), (58, 12),
             (50, 12), (40, 12), (32, 17)]
svg.append(poly(neotethys, "#6fb0d6", stroke="none", opacity=0.85))

# ---- Mers épicontinentales (dessinées sous les continents, débordant des côtes) ----
shelves = [
    [(38, 52), (50, 49), (54, 57), (44, 61), (33, 57)],                 # plateforme russe
    [(-114, 26), (-105, 12), (-99, 3), (-94, -3), (-91, 1), (-98, 9), (-107, 20), (-111, 28)],  # marge ouest laurentienne
    [(30, 10), (45, 8), (55, 9), (52, 14), (38, 16), (29, 14)],         # plateau arabique/téthysien
    [(-60, -52), (-48, -56), (-40, -59), (-44, -64), (-58, -60)],       # marge austral? (sud-américaine)
    [(120, -50), (135, -55), (148, -60), (140, -66), (124, -60)],       # marge australienne
]
for s in shelves:
    svg.append(poly(s, "#a9cfe4", stroke="none", opacity=0.75))

# ---- GONDWANA ----
gondwana = [
    (-72, 8), (-80, -2), (-77, -15), (-70, -30), (-66, -45), (-69, -55), (-72, -58),
    (-58, -58), (-40, -63), (-20, -66), (0, -68), (25, -66), (50, -67), (75, -66),
    (95, -64), (115, -66), (135, -67), (150, -64), (158, -60),
    (155, -48), (153, -38), (150, -28), (146, -16), (141, -12), (131, -13), (122, -16),
    (114, -21), (108, -14), (105, -12), (98, -8), (92, -5), (85, 0), (78, 3),
    (70, 5), (65, 8), (58, 12), (50, 12), (38, 14), (25, 16), (12, 13), (0, 11),
    (-15, 9), (-30, 7), (-45, 6), (-60, 6),
]
svg.append(poly(gondwana, "#c9a26a"))

# ---- LAURENTIA (+ Groenland soudé) ----
laurentia = [
    (-102, 28), (-106, 18), (-103, 6), (-95, 0), (-85, -2), (-74, 0), (-62, 2),
    (-50, 4), (-42, 8), (-38, 15), (-42, 24), (-50, 30), (-58, 34),
    (-54, 40), (-44, 46), (-32, 50), (-22, 52), (-18, 46), (-27, 41), (-36, 37),
    (-44, 32), (-52, 30), (-62, 31), (-72, 32), (-84, 31), (-94, 31),
]
svg.append(poly(laurentia, "#d6b478"))

# ---- AVALONIA (bande soudée au sud-est de la Laurentia / sud-ouest de la Baltica) ----
avalonia = [(-44, 8), (-30, 10), (-14, 14), (-2, 17), (-4, 21), (-18, 18), (-32, 15), (-46, 12)]
svg.append(poly(avalonia, "#c9ab72", sw=1.0))

# ---- BALTICA ----
baltica = [(-6, 50), (4, 44), (16, 42), (30, 44), (44, 48), (50, 55), (46, 62),
           (32, 66), (16, 68), (2, 64), (-8, 58)]
svg.append(poly(baltica, "#d0ac6e"))

# ---- SIBÉRIE (craton d'Angara) ----
siberia = [(78, 62), (88, 56), (108, 56), (124, 60), (136, 66), (140, 74),
           (132, 82), (112, 86), (92, 84), (78, 76), (74, 68)]
svg.append(poly(siberia, "#cfa96f"))

# ---- KAZAKHSTANIA ----
kazakh = [(62, 50), (70, 44), (82, 42), (92, 46), (90, 54), (78, 57), (66, 55)]
svg.append(poly(kazakh, "#dcc190", sw=1.0))

# ---- chaîne de l'Oural (suture en cours de formation) ----
ural = [(54, 54), (58, 48), (62, 40), (64, 32), (66, 26), (70, 27), (68, 36),
        (64, 44), (60, 52), (57, 57)]
svg.append(poly(ural, "url(#hatch)", stroke="#7a5a2e", sw=1.0))

# ---- TARIM & QAIDAM ----
tarim = [(80, 36), (88, 33), (94, 37), (88, 41), (81, 40)]
qaidam = [(96, 32), (101, 31), (102, 35), (97, 36)]
svg.append(poly(tarim, "#dcc79a", sw=1.0))
svg.append(poly(qaidam, "#dcc79a", sw=1.0))

# ---- CHINE DU NORD / CHINE DU SUD / INDOCHINE ----
ncb = [(103, 26), (112, 22), (122, 24), (127, 29), (122, 34), (112, 33), (104, 31)]
scb = [(100, 16), (108, 12), (118, 13), (124, 17), (120, 22), (112, 21), (103, 20)]
indo = [(97, 8), (105, 4), (112, 2), (115, 6), (108, 10), (101, 11)]
svg.append(poly(ncb, "#e0c894", sw=1.0))
svg.append(poly(scb, "#e0c894", sw=1.0))
svg.append(poly(indo, "#e0c894", sw=1.0))

# ---- BLOCS CIMMÉRIENS (lanière Anatolie–Iran–Qiangtang–Lhassa–Sibumasu) ----
cim_top = [(28, 24), (40, 26), (52, 24), (66, 20), (80, 16), (92, 12), (98, 10), (104, 9)]
cim_bot = [(101, 6), (96, 5), (88, 7), (75, 11), (60, 16), (45, 20), (30, 19), (26, 21)]
svg.append(poly(cim_top + cim_bot, "#b7995e", sw=1.0))

# ---- CHAÎNES DE MONTAGNES (collisions calédonienne, appalachienne, varisque, ouralienne) ----
monts = [
    # Appalaches–Calédonides (Laurentia → Groenland → Baltica)
    "M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" % (
        X(-40), Y(10), X(-32), Y(16), X(-24), Y(26), X(-18), Y(36),
        X(-12), Y(44), X(-2), Y(50), X(8), Y(56), X(18), Y(60)),
    # Varisque (soudure euraméricaine)
    "M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" % (
        X(-36), Y(12), X(-24), Y(14), X(-12), Y(16), X(0), Y(20), X(12), Y(24), X(24), Y(28)),
    # Ouralienne
    "M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" % (
        X(57), Y(55), X(61), Y(46), X(64), Y(36), X(67), Y(27)),
    # Gondwanide le long de la marge sud du Gondwana
    "M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" % (
        X(-65), Y(-48), X(-50), Y(-55), X(-25), Y(-60), X(5), Y(-62), X(40), Y(-61), X(70), Y(-60)),
]
for d in monts:
    svg.append(path(d, stroke="#7a4a22", sw=2.4, opacity=0.85))

# ---- fosses de subduction (marges actives du Panthalassa) ----
svg.append(path("M %.1f %.1f C %.1f %.1f, %.1f %.1f, %.1f %.1f" % (
    X(-122), Y(50), X(-132), Y(20), X(-128), Y(-15), X(-116), Y(-40)),
    stroke="#0d3352", sw=2.2, dash="7 5", opacity=0.9))
svg.append(path("M %.1f %.1f C %.1f %.1f, %.1f %.1f, %.1f %.1f" % (
    X(-55), Y(-74), X(-5), Y(-83), X(55), Y(-83), X(100), Y(-75)),
    stroke="#0d3352", sw=2.2, dash="7 5", opacity=0.9))

# ---- pôles ----
def star(cx, cy, r=6, fill="#fdf6d8", stroke="#333"):
    pts = []
    import math
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.42
        a = -math.pi / 2 + i * math.pi / 5
        pts.append(f"{cx + rr * __import__('math').cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'

svg.append(star(X(140), Y(86)))
svg.append(text(X(140), Y(80) - 4, "Pôle Nord", 10, "#fdf6d8", weight="bold"))
svg.append(star(X(20), Y(-72)))
svg.append(text(X(20) + 12, Y(-70) + 4, "Pôle Sud", 10, "#3a2c14", "start", weight="bold"))

# ---- libellés des continents ----
svg.append(text(X(-5), Y(-33), "G O N D W A N A", 21, "#5b3d16", weight="bold", spacing="3"))
svg.append(text(X(-72), Y(14), "Laurentia", 15, "#4a3212", weight="bold"))
svg.append(text(X(14), Y(56), "Baltica", 13, "#4a3212", weight="bold"))
svg.append(text(X(106), Y(70), "Sibérie", 14, "#4a3212", weight="bold"))
svg.append(text(X(77), Y(50), "Kazakhstania", 9.5, "#4a3212"))
svg.append(text(X(50), Y(61), "Oural", 9, "#5b3d16"))
svg.append(text(X(87), Y(37.5), "Tarim", 8.5, "#4a3212"))
svg.append(text(X(99), Y(29.5), "Qaidam", 7.5, "#4a3212"))
svg.append(text(X(115), Y(29), "Chine du Nord", 9.5, "#4a3212"))
svg.append(text(X(112), Y(17.5), "Chine du Sud", 9.5, "#4a3212"))
svg.append(text(X(106), Y(6.5), "Indochine", 8.5, "#4a3212"))
svg.append(text(X(31), Y(28.5), "Blocs cimmériens", 9.5, "#3d2f14", weight="bold"))
svg.append(text(X(-24), Y(11.5), "Avalonia", 8.5, "#4a3212"))

# libellés océans
svg.append(text(X(-128), Y(-28), "P A N T H A L A S S A", 20, "#cfe4f2", weight="bold", spacing="4", opacity=0.95))
svg.append(text(X(-128), Y(-16), "océan global — plaines abyssales à 4–6 km de fond", 10.5, "#cfe4f2", style="italic", opacity=0.95))
svg.append(text(X(76), Y(25), "Paléo-Téthys", 14, "#eaf4fb", style="italic", weight="bold"))
svg.append(text(X(76), Y(20), "bassin central à 2–4 km ; marges &lt; 200 m", 9, "#dceefb", style="italic"))
svg.append(text(X(83), Y(3.5), "Néotéthys (naissance)", 9.5, "#0e3a5c", style="italic", weight="bold"))
svg.append(text(X(84), Y(-1), "rifting : 0,1 à 1,5 km", 8.5, "#0e3a5c", style="italic"))
svg.append(text(X(-116), Y(-48), "fosses de subduction", 9, "#0d3352", style="italic"))

# ---- flèche d'ouverture de la Néotéthys ----
svg.append(path("M %.1f %.1f C %.1f %.1f, %.1f %.1f, %.1f %.1f" % (
    X(70), Y(9), X(80), Y(7), X(90), Y(5), X(98), Y(2)),
    stroke="#0e3a5c", sw=1.4, opacity=0.8))
svg.append(f'<polygon points="{X(98):.1f},{Y(2):.1f} {X(96):.1f},{Y(4.4):.1f} {X(95.4):.1f},{Y(1.2):.1f}" fill="#0e3a5c" opacity="0.8"/>')

# ---- panneau de repères chiffrés (sur le Panthalassa) ----
px, py, pw = 56, 96, 252
lines = [
    ("#4a8cbf", "Paléo-Téthys : golfe de 5 000–8 000 km"),
    ("",        "      × 2 000–4 000 km ; centre 2–4 km"),
    ("#6fb0d6", "Néotéthys : chenal de rifting naissant"),
    ("",        "      (quelques centaines à 1 500 km)"),
    ("#a9cfe4", "Mers épicontinentales : 0 à 200 m"),
    ("#c9a26a", "Gondwana : ~100 millions de km²"),
    ("#d6b478", "Laurentia : ~25–26 millions de km²"),
    ("#d0ac6e", "Baltica : ~6–8 millions de km²"),
    ("#cfa96f", "Sibérie : ~6–7 millions de km²"),
    ("#e0c894", "Chine du N. et du S. : ~1,5–2 M km² chacun"),
    ("#b7995e", "Blocs cimmériens : lanières de 500–1 500 km"),
]
svg.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{26 + 17 * len(lines)}" rx="6" fill="#0f3d63" fill-opacity="0.72" stroke="#cfe4f2" stroke-opacity="0.5"/>')
svg.append(text(px + pw / 2, py + 19, "Repères chiffrés (ordres de grandeur)", 11.5, "#f4efe4", weight="bold"))
for i, (col, s) in enumerate(lines):
    ly = py + 38 + i * 17
    if col:
        svg.append(f'<rect x="{px+10}" y="{ly-8}" width="9" height="9" fill="{col}" stroke="#000" stroke-opacity="0.3"/>')
    svg.append(text(px + 26, ly, s, 9.2, "#eaf4fb", "start"))

# ---- échelle ----
bar_x, bar_y = MX + 16, MY + MH - 18
svg.append(f'<line x1="{bar_x}" y1="{bar_y}" x2="{bar_x+100}" y2="{bar_y}" stroke="#1a1a1a" stroke-width="2"/>')
svg.append(f'<line x1="{bar_x}" y1="{bar_y-5}" x2="{bar_x}" y2="{bar_y+5}" stroke="#1a1a1a" stroke-width="2"/>')
svg.append(f'<line x1="{bar_x+100}" y1="{bar_y-5}" x2="{bar_x+100}" y2="{bar_y+5}" stroke="#1a1a1a" stroke-width="2"/>')
svg.append(text(bar_x + 116, bar_y + 4, "3 300 km (30° de longitude à l'équateur)", 9.5, "#1a1a1a", "start"))

# ---- titre ----
svg.append(text(W / 2, 34, "LA PANGÉE À −290 Ma", 22, "#2b1d0c", weight="bold", spacing="2"))
svg.append(text(W / 2, 54, "Permien inférieur (Artinskien) — reconstitution schématique, projection équirectangulaire", 12, "#5a4a30", style="italic"))

svg.append("</svg>")

out = "\n".join(svg)
with open("/workspace/pangee_-290Ma.svg", "w", encoding="utf-8") as f:
    f.write(out)
print("SVG écrit :", len(out), "octets")
