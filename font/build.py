"""Builds the Visual IPA font and signs.js from one set of drawings.

    pip install fonttools skia-pathops brotli
    python3 font/build.py

Every sign is drawn as strokes in a frame 50 units high (y grows downward).
A sign is a list of parts: (role, SVG path). Roles are place, manner, voice, lips, line, tongue and
weak; the font merges them, and the website uses them to colour the parts.
"""
import json, math, os, unicodedata
import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path

NAME, VERSION = 'Visual IPA', '0.301'
FILE = NAME.replace(' ', '')
H, SCALE, STROKE, BEARING = 50, 14, 4.8, 6.5
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

# ---------------------------------------------------------------- consonants
LIP, RIDGE, PALATE, VELUM = 'M25 0A25 25 0 0 0 25 50', 'M0 50V0L50 50', 'M0 50L25 0L50 50', 'M50 50V0L0 50'
TEETH = 'M25 0L0 25L25 50'
OVER = 'M34 0L0 34'                 # upper teeth, reaching over the lower lip
LIPTEETH = OVER + 'M9 25A25 25 0 0 0 34 50'

signs = {}

def add(ch, w, *parts, dot=None, line=None):
    parts = [p for p in parts if p[1]]
    signs[ch] = dict(w=w, parts=parts, dot=dot, ring=None, x=line)

def pair(plain, voiced, w, place, manner, dot):
    add(plain, w, ('place', place), ('manner', manner))
    add(voiced, w, ('place', place), ('manner', manner), dot=dot)

def curl(ch, w, start, x, y, u, v, r):
    """A nasal: the leg from (x, y) in direction (u, v) ends in a curl of radius r."""
    n = math.hypot(u, v); u /= n; v /= n
    t = (H - y - r + u * r) / v
    p, q = x + u * t, y + v * t
    add(ch, w, ('place', f'{start}L{p:.3f} {q:.3f}'),
        ('manner', f'M{p:.3f} {q:.3f}A{r} {r} 0 {int(u < 0)} 0 {p + v * r + r:.3f} {H - r}'))

pair('p', 'b', 25, LIP, 'M16 34L0 50', (16, 23))
pair('t', 'd', 50, RIDGE, 'M50 24L24 50', (10.5, 30))
pair('k', 'ɡ', 50, VELUM, 'M0 24L26 50', (39.5, 30))
P6 = 'M6 50L31 0L56 50'
pair('c', 'ɟ', 56, P6, 'M0 27L28 41', (34, 29))
add('ʔ', 40, ('manner', 'M0 5L40 45M40 5L0 45'))

add('m', 33, ('place', LIP), ('manner', 'M25 50A8 8 0 0 0 25 34'))
add('ɱ', 42, ('place', LIPTEETH), ('manner', 'M34 50A8 8 0 0 0 34 34'))
curl('n', 50, 'M50 50L0 0', 0, 0, 0, 1, 9)
curl('ɲ', 50, 'M50 50L25 0', 25, 0, -.5, 1, 8.5)
curl('ŋ', 50, 'M50 50V0', 50, 0, -1.15, 1, 8.5)

pair('ɸ', 'β', 25, LIP, 'M0 25H25', (23, 13.5))
pair('f', 'v', 34, LIPTEETH, 'M9 25H34', (34, 14.5))
pair('θ', 'ð', 35, 'M35 0L10 25L35 50', 'M0 25H35', (35, 14.5))
pair('s', 'z', 50, RIDGE, 'M0 0H33', (10.5, 31))
pair('ʃ', 'ʒ', 25, TEETH, 'M0 25H25', (25, 14.5))
pair('ç', 'ʝ', 50, PALATE, 'M8 20H42', (25, 34))
pair('x', 'ɣ', 50, VELUM, 'M50 0H17', (39.5, 31))
pair('h', 'ɦ', 42, '', 'M0 25H42', (21, 12))

add('ʋ', 34, ('place', OVER + 'M13.8 39.7A25 25 0 0 0 34 50'))
add('ɹ', 50, ('place', 'M0 50V0M10.5 10.5L50 50'))
add('l', 50, ('place', RIDGE))
add('ʎ', 50, ('place', PALATE))
add('ʟ', 50, ('place', VELUM))
add('ⱱ', 34, ('place', LIPTEETH), ('manner', 'M20 25A14 14 0 0 0 34 39'))
add('ɾ', 50, ('place', RIDGE), ('manner', 'M0 14L15 29'))
add('r', 50, ('place', RIDGE), ('manner', 'M0 14L36 50'))
add('ʙ', 25, ('place', LIP), ('manner', 'M25 11A14 14 0 0 0 25 39'))

LEFT_UPRIGHT, RIGHT_UPRIGHT = set('tdnszɹlɾr'), set('kɡŋxɣʟ')

# ---------------------------------------------------------------- vowels
W, D = 36, 12                       # width and depth of the tongue arc
CURVE = (W * W / 4 + D * D) / (2 * D)
T, S = 1 / 3, 1 / 6
# x: 0 front ... 1 back, h: 0 close ... 1 open. The same positions as the interactive chart.
VOWELS = [('i', 'y', 0, 0), ('ɨ', 'ʉ', .5, 0), ('ɯ', 'u', 1, 0), ('ɪ', 'ʏ', .22, S), ('', 'ʊ', .8, S),
          ('e', 'ø', 0, T), ('ɘ', 'ɵ', .5, T), ('ɤ', 'o', 1, T), ('ə', '', .5, .5),
          ('ɛ', 'œ', 0, 2 * T), ('ɜ', 'ɞ', .5, 2 * T), ('ʌ', 'ɔ', 1, 2 * T), ('æ', '', 0, 5 * S),
          ('ɐ', '', .5, 5 * S), ('a', 'ɶ', 0, 1), ('ɑ', 'ɒ', 1, 1)]
FOOT_R = 7
foot = lambda x, y: f'M{x - FOOT_R:g} {y + FOOT_R:g}A{FOOT_R} {FOOT_R} 0 0 1 {x + FOOT_R:g} {y + FOOT_R:g}'
foot_y, below_y, above_y = {}, {}, {}

def vowel(ch, x, h, rounded):
    part = -1 if h <= T + .01 else 1 if h >= 2 * T - .01 else 0
    pad = 10 if rounded else 0
    X = (1 - x) * W
    drop = CURVE - math.sqrt(CURVE ** 2 - (X - W / 2) ** 2)     # below the arc's top, at the line
    if part == 0:
        o = H / 2; meet = ends = o
        tongue = f'M{pad} {o}H{pad + W}'
    else:
        o = (h * 3 if part < 0 else (h - 2 * T) * 3) * (H - D)
        ends = o + D if part < 0 else o
        meet = o + drop if part < 0 else o + D - drop
        tongue = f'M{pad} {ends:.3f}A{CURVE} {CURVE} 0 0 {int(part < 0)} {pad + W} {ends:.3f}'
    top = meet if o < .5 and part < 0 else 0
    bottom = meet if o > H - D - .5 and part > 0 else H
    lx = X + pad
    signs[ch] = dict(w=W + pad, parts=[('tongue', tongue), ('line', f'M{lx:.3f} {top:.3f}V{bottom:.3f}')],
                     dot=None, ring=(5, round(ends, 3)) if rounded else None, x=round(lx, 3))
    if x == 1 and not rounded: LEFT_UPRIGHT.add(ch)
    if x == 0: RIGHT_UPRIGHT.add(ch)
    # The weak-vowel foot hangs from the line, or below it where the end of the line is taken.
    busy = x in (0, 1) and (abs(h - T) < .01 or h == 1)
    near = rounded and x > .7
    foot_y[ch] = (62 if near and h < .5 else 57) if busy else H
    below_y[ch] = 62 if near and busy and h < .5 else 58
    above_y[ch] = -14 if near and part > 0 and h < .9 else -8

for plain, rnd, x, h in VOWELS:
    if plain: vowel(plain, x, h, False)
    if rnd: vowel(rnd, x, h, True)

# The glides are weak close vowels.
for glide, v in dict(j='i', w='u', ɥ='y', ɰ='ɯ').items():
    s = signs[v]
    signs[glide] = {**s, 'parts': s['parts'] + [('weak', foot(s['x'], foot_y[v]))]}
    below_y[glide], above_y[glide] = 66, above_y[v]
    for group in (LEFT_UPRIGHT, RIGHT_UPRIGHT):
        if v in group: group.add(glide)

# ---------------------------------------------------------------- IPA marks
# Drawn around x=0. "below" marks grow down from y=0, "above" marks grow up from it.
ring = 'M-4.5 5A4.5 4.5 0 1 1 4.5 5A4.5 4.5 0 1 1 -4.5 5Z'
flip = lambda d: ('flip', d)
BELOW = {0x325: ring, 0x32C: 'M-6 1L0 9L6 1', 0x339: 'M-3 0A5 5 0 0 1 -3 10', 0x31C: 'M3 0A5 5 0 0 0 3 10',
         0x31F: 'M-6 6H6M0 0V12', 0x320: 'M-7 4H7', 0x324: ('dots', [(-5.5, 4), (5.5, 4)]),
         0x330: 'M-9 6C-6 -1 -3 1 0 4S6 9 9 2', 0x33C: 'M-10 8C-9 1 -2 1 0 7C2 1 9 1 10 8',
         0x32A: 'M-7 9V1H7V9', 0x33A: 'M-7 1V9H7V1', 0x33B: 'M-6 1H6V10H-6Z', 0x329: 'M0 1V10',
         0x31D: 'M-7 10H7M0 10V1', 0x31E: 'M-7 1H7M0 1V10', 0x318: 'M-6 6H5M5 1V11', 0x319: 'M6 6H-5M-5 1V11',
         0x331: 'M-7 4H7', 0x327: 'M0 0C6 2 4 9 -4 8', 0x323: ('dots', [(0, 4)])}
ABOVE = {0x30A: ring, 0x308: ('dots', [(-5.5, 4), (5.5, 4)]), 0x33D: 'M-4.5 0L4.5 9M4.5 0L-4.5 9',
         0x303: 'M-9 2C-6 9 -3 7 0 4S6 -1 9 6', 0x306: 'M-7 9A7 7 0 0 1 7 9', 0x311: 'M-7 1A7 7 0 0 0 7 1',
         0x301: 'M-3 1L4 10', 0x300: 'M3 1L-4 10', 0x304: 'M-8 4H8', 0x302: 'M-7 1L0 9L7 1', 0x30C: 'M-7 9L0 1L7 9',
         0x30B: 'M-7 1L-1 10M3 1L9 10', 0x30F: 'M7 1L1 10M-3 1L-9 10', 0x30D: 'M0 1V10',
         0x1DC4: 'M-9 2H0L8 10', 0x1DC5: 'M-8 10L0 2H9', 0x1DC8: 'M-10 8L-4 2L3 9L10 3',
         0x307: ('dots', [(0, 4)])}
TIE = 'M-23 -8Q0 -21 23 -8'
marks = {**{c: ('below', d) for c, d in BELOW.items()}, **{c: ('above', d) for c, d in ABOVE.items()},
         0x31A: ('corner', 'M-9 -8H0V3'), 0x334: ('middle', 'M-13 2C-8 -7 -4 -4 0 0S8 7 13 -2'),
         0x32F: ('foot', foot(0, 0)), 0x361: ('tie', TIE), 0x35C: ('tieb', 'M-23 0Q0 13 23 0')}
# spacing characters: (width, strokes, filled shapes)
extra = {'ˈ': (6, 'M3 -6V12', ''), 'ˌ': (6, 'M3 40V58', ''),
         'ː': (10, '', 'M0 12H10L5 21ZM0 40H10L5 31Z'), 'ˑ': (10, '', 'M0 12H10L5 21Z'),
         '|': (4, 'M2 0V56', ''), '‖': (14, 'M2 0V56M12 0V56', ''), '‿': (26, 'M0 52Q13 64 26 52', ''),
         '˞': (12, 'M-5 25C-1 17 5 19 4 25S9 33 13 25', ''), 'ʰ': (9, 'M0 -4V16M0 9C1 4 9 3 9 9V16', ''), 'ʷ': (16, 'M0 4L4 16L8 6L12 16L16 4', ''),
         'ʲ': (6, 'M6 4V16C6 21 3 22 0 20M6 -3V-2.9', ''), 'ˠ': (10, 'M0 3L5 13L10 3M5 13C0 22 10 22 5 13', ''),
         'ˤ': (9, 'M9 -2C5 -6 0 -4 0 1C0 6 6 5 6 9V16', ''), 'ⁿ': (9, 'M0 4V16M0 9C1 4 9 3 9 9V16', ''), 'ˡ': (4, 'M2 -4V16', ''),
         '.': (6, '', 'dot'), '-': (16, 'M2 30H14', '')}
SPLIT = {'ʧ': 't͡ʃ', 'ʤ': 'd͡ʒ', 'ʦ': 't͡s', 'ʣ': 'd͡z', 'ɚ': 'ə˞', 'ɝ': 'ɜ˞', 'ɫ': 'l̴'}

# ---------------------------------------------------------------- strokes to outlines
def stroked(d, width=STROKE):
    p = pathops.Path()
    if d:
        parse_path(d, p.getPen())
        p.stroke(width, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
        p.convertConicsToQuads()
    return p

def disc(x, y, r):
    return filled(f'M{x - r} {y}A{r} {r} 0 1 1 {x + r} {y}A{r} {r} 0 1 1 {x - r} {y}Z')

def filled(d):
    p = pathops.Path(); parse_path(d, p.getPen()); return p

def op(a, b, how): return pathops.op(a, b, how, fix_winding=True)
def union(paths):
    out = pathops.Path()
    for p in paths: out = op(out, p, pathops.PathOp.UNION)
    return out

def outline(s):
    # Consecutive subpaths are stroked separately, so crossings never cancel out.
    shape = union([stroked('M' + sub, 4 if role == 'weak' else STROKE)
                   for role, d in s['parts'] for sub in d.split('M')[1:]])
    if s['dot']: shape = op(shape, disc(*s['dot'], 4.6), pathops.PathOp.UNION)
    if s['ring']:
        shape = op(shape, disc(*s['ring'], 5 + STROKE / 2), pathops.PathOp.UNION)
        shape = op(shape, disc(*s['ring'], 5 - STROKE / 2), pathops.PathOp.DIFFERENCE)
    return shape

def to_glyph(path, dx=0, dy=0, mirror=False):
    pen = TTGlyphPen(None)
    k = SCALE
    # frame bottom (y=50) becomes the baseline
    path.draw(TransformPen(Cu2QuPen(pen, 1.0, reverse_direction=False), (k, 0, 0, -k, dx * k, (H - dy) * k)))
    return pen.glyph()

glyphs, widths, cmap = {'.notdef': to_glyph(stroked('M0 0H30V50H0Z'), 5)}, {'.notdef': 40}, {}
uni = lambda c: f'uni{(c if isinstance(c, int) else ord(c)):04X}'
def put(ch, glyph, width):
    n = uni(ch); glyphs[n] = glyph; widths[n] = width; cmap[ch if isinstance(ch, int) else ord(ch)] = n

for ch, s in signs.items(): put(ch, to_glyph(outline(s), BEARING), s['w'] + 2 * BEARING)
cmap[ord('g')] = uni('ɡ')

for code, (kind, d) in marks.items():
    thick = 4 if kind == 'foot' else 3.4
    if isinstance(d, tuple): shape = union([disc(x, y, 2.9) for x, y in d[1]])
    else: shape = union([stroked('M' + s, thick) for s in d.split('M')[1:]])
    g = TTGlyphPen(None)
    sy = SCALE if kind == 'above' else -SCALE      # "above" marks are drawn upwards
    shape.draw(TransformPen(Cu2QuPen(g, 1.0), (SCALE, 0, 0, sy, 0, 0)))
    put(code, g.glyph(), 0)

for ch, (w, d, fill) in extra.items():
    shape = union([stroked('M' + s, 4.2) for s in d.split('M')[1:]] +
                  ([disc(3, 48, 3)] if fill == 'dot' else [filled('M' + s) for s in fill.split('M')[1:]]))
    put(ch, to_glyph(shape, 3 if ch != '˞' else -3), w + 6)
for c in (0x20, 0xA0): put(c, TTGlyphPen(None).glyph(), 25)
for c in (0x200B, 0x200C, 0x200D): put(c, TTGlyphPen(None).glyph(), 0)
put(0x25CC, to_glyph(union([disc(20 + 16 * math.cos(a * math.pi / 5), 25 + 16 * math.sin(a * math.pi / 5), 2.2) for a in range(10)]), 5), 50)

# Stress: the IPA mark before a syllable becomes a dot over its vowel, and secondary stress an empty circle.
g = TTGlyphPen(None); disc(0, -5, 4.2).draw(TransformPen(Cu2QuPen(g, 1.0), (SCALE, 0, 0, -SCALE, 0, 0)))
glyphs['stress'] = g.glyph(); widths['stress'] = 0
g = TTGlyphPen(None); op(disc(0, -5.8, 5), disc(0, -5.8, 2.5), pathops.PathOp.DIFFERENCE).draw(TransformPen(Cu2QuPen(g, 1.0), (SCALE, 0, 0, -SCALE, 0, 0)))
glyphs['stress2'] = g.glyph(); widths['stress2'] = 0
glyphs['nostress'] = TTGlyphPen(None).glyph(); widths['nostress'] = 0
VOW = [uni(c) for v in VOWELS for c in v[:2] if c]
CONS = [uni(c) for c in signs if uni(c) not in VOW]
for n in VOW: glyphs[n + '.weak'] = glyphs[n]; widths[n + '.weak'] = widths[n]
for n in CONS: glyphs[n + '.syl'] = glyphs[n]; widths[n + '.syl'] = widths[n]

# precomposed letters such as ã or é, and digraph letters such as ʧ, are split into parts we have
known, split = set(cmap), dict(SPLIT)
for c in range(0xC0, 0x1F00):
    ch = chr(c); parts = unicodedata.normalize('NFD', ch)
    if c not in known and c != 0xE7 and len(parts) > 1 and all(ord(p) in known for p in parts): split[ch] = parts
for ch in split: put(ch, TTGlyphPen(None).glyph(), 30)

# ---------------------------------------------------------------- features
u = lambda v: round(v * SCALE)
anchor = lambda x, y: f'<anchor {u(x + BEARING)} {u(H - y)}>'
fea = ['languagesystem DFLT dflt;', 'languagesystem latn dflt;']
for code, (kind, d) in marks.items(): fea.append(f'markClass {uni(code)} <anchor 0 0> @{kind};')
fea.append('feature ccmp {')
fea.append('lookup split {')
for ch, parts in split.items(): fea.append(f"sub {uni(ch)} by {' '.join(cmap[ord(p)] for p in parts)};")
fea.append('} split;\nlookup cedilla { sub uni0063 uni0327 by uni00E7; } cedilla;')
J = ' '.join
fea.append('lookup weak {'); [fea.append(f"sub {n}' uni032F by {n}.weak;") for n in VOW]; fea.append('} weak;')
fea.append('lookup syl {'); [fea.append(f"sub {n}' uni0329 by {n}.syl;") for n in CONS]; fea.append('} syl;')
core = VOW + [n + '.syl' for n in CONS]
skip = CONS + [n + '.weak' for n in VOW] + [uni(c) for c in 'ʰʷʲˠˤⁿˡ']
fea.insert(2, f"@CORE = [{J(core)}];\n@SKIP = [{J(skip)}];")
fea.insert(3, 'lookup put { ' + J(f'sub {n} by {n} stress;' for n in core) + ' } put;')
fea.insert(4, 'lookup put2 { ' + J(f'sub {n} by {n} stress2;' for n in core) + ' } put2;')
fea.append('lookup move { lookupflag IgnoreMarks;')
for m, l in (('ˈ', 'put'), ('ˌ', 'put2')):
    for n in range(7): fea.append(f"sub {uni(m)} {'@SKIP ' * n}@CORE' lookup {l};")
fea.append('} move;\nlookup hide { lookupflag IgnoreMarks;')
for n in range(7): fea.append(f"sub [{uni('ˈ')} {uni('ˌ')}]' {'@SKIP ' * n}@CORE by nostress;")
fea.append('} hide;')
fea.append('} ccmp;')
names = lambda chars: '[' + ' '.join(uni(c) + (' ' + uni(c) + '.syl' if uni(c) in CONS else ' ' + uni(c) + '.weak') for c in sorted(chars)) + ']'
fea.append(f'feature kern {{ lookupflag IgnoreMarks; pos {names(RIGHT_UPRIGHT)} {names(LEFT_UPRIGHT)} {u(7)}; }} kern;')
fea.append('markClass [stress stress2] <anchor 0 0> @stress;')
fea.append('feature mark {')
for ch, s in signs.items():
    x = s['x'] if s['x'] is not None else s['w'] / 2        # vowel marks follow the line
    by, ay = below_y.get(ch, 58), above_y.get(ch, -8)
    alt = uni(ch) + ('.syl' if uni(ch) in CONS else '.weak')
    fea.append(f"pos base [{uni(ch)} {alt}] {anchor(x, ay)} mark @stress {anchor(x, by)} mark @below {anchor(x, ay)} mark @above "
               f"{anchor(x, foot_y.get(ch, 57))} mark @foot {anchor(s['w'], 0)} mark @corner "
               f"{anchor(s['w'] / 2, 25)} mark @middle {anchor(s['w'] + BEARING, 0 if ay == -8 else ay + 8)} mark @tie "
               f"{anchor(s['w'] + BEARING, by)} mark @tieb;")
fea.append(f'pos base uni25CC {anchor(18.5, 50)} mark @below {anchor(18.5, 2)} mark @above {anchor(18.5, 50)} mark @foot;')
fea.append('} mark;\nfeature mkmk {')
for kind, step in (('above', 13), ('below', -14)):
    same = [c for c, m in marks.items() if m[0] == kind]
    fea.append(f'lookup {kind}s {{ lookupflag MarkAttachmentType @{kind};')
    for c in same: fea.append(f'pos mark {uni(c)} <anchor 0 {u(step)}> mark @{kind};')
    fea.append(f'}} {kind}s;')
fea.append('lookup overstress { lookupflag 0; ' + f'pos mark [stress stress2] <anchor 0 {u(14)}> mark @above;' + ' } overstress;')
fea.append('lookup feet { lookupflag 0; ' + f'pos mark uni032F <anchor 0 {u(-14)}> mark @below;' + ' } feet;')
fea.append('} mkmk;')
bases = [uni(c) for c in signs] + [n + '.weak' for n in VOW] + [n + '.syl' for n in CONS] + ['uni25CC']
fea.append(f"table GDEF {{ GlyphClassDef [{' '.join(bases)}], , [{' '.join(uni(c) for c in marks)} stress stress2], ; }} GDEF;")

# ---------------------------------------------------------------- font files
order = list(glyphs)
fb = FontBuilder(1000, isTTF=True)
fb.setupGlyphOrder(order)
fb.setupCharacterMap(cmap)
fb.setupGlyf(glyphs)
glyf = fb.font['glyf']
fb.setupHorizontalMetrics({n: (u(widths[n]), getattr(glyf[n], 'xMin', 0) or 0) for n in order})
fb.setupHorizontalHeader(ascent=1050, descent=-400)
fb.updateHead(fontRevision=float(VERSION))
fb.setupNameTable(dict(familyName=NAME, styleName='Regular', uniqueFontIdentifier=f'{FILE}-{VERSION}', fullName=NAME,
                       psName=f'{FILE}-Regular', version=f'Version {VERSION}',
                       description='A new way to write IPA, with signs that draw the mouth. Type IPA as usual.'))
fb.setupOS2(sTypoAscender=1050, sTypoDescender=-400, sTypoLineGap=0, usWinAscent=1100, usWinDescent=450,
            sCapHeight=700, sxHeight=700, achVendID='NONE', fsSelection=0x40 | 0x80, version=4)
fb.setupPost(underlinePosition=-300, underlineThickness=60)
addOpenTypeFeaturesFromString(fb.font, '\n'.join(fea))
out = os.path.join(ROOT, 'fonts', FILE)
fb.save(out + '.ttf')
fb.font.flavor = 'woff2'; fb.font.save(out + '.woff2')

js = {c: {k: v for k, v in dict(w=s['w'], p=s['parts'], dot=s['dot'], ring=s['ring'], x=s['x']).items() if v is not None}
      for c, s in signs.items()}
with open(os.path.join(ROOT, 'signs.js'), 'w') as f:
    f.write('// Generated by font/build.py\nconst SIGNS=' + json.dumps(js, ensure_ascii=False, separators=(',', ':')) + ';\n')
print(len(signs), 'signs,', len(marks), 'marks,', len(split), 'split letters;',
      os.path.getsize(out + '.ttf'), 'bytes ttf,', os.path.getsize(out + '.woff2'), 'bytes woff2')

# ---------------------------------------------------------------- pictures for README.md (GitHub can't use the font)
def picture(name, w, h, body):
    os.makedirs(os.path.join(ROOT, 'images'), exist_ok=True)
    with open(os.path.join(ROOT, 'images', name), 'w') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif" fill="#fff">'
                f'<rect width="{w}" height="{h}" rx="12" fill="#0b5563"/>{body}</svg>\n')

def drawn(c, x, y, scale):
    s = js[c]
    out = ''.join(f'<path d="{d}"/>' for _, d in s['p'])
    if 'dot' in s: out += f'<circle cx="{s["dot"][0]}" cy="{s["dot"][1]}" r="4.6" fill="#fff" stroke="none"/>'
    if 'ring' in s: out += f'<circle cx="{s["ring"][0]}" cy="{s["ring"][1]}" r="5"/>'
    return (f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="#fff" stroke-width="{STROKE}" '
            f'stroke-linecap="round" stroke-linejoin="round">{out}</g>')

def text(x, y, size, t, extra=''): return f'<text x="{x}" y="{y}" font-size="{size}" {extra}>{t}</text>'

SOFT = 'fill="#c4e3e8"'
picture('moon.svg', 800, 290, ''.join(
    drawn(c, x, 45, 2.4) + text(x, 215, 20, f'[{c}]', 'font-weight="700"') + text(x, 241, 16, a, SOFT) + text(x, 262, 16, b, SOFT)
    for c, x, a, b in [('m', 50, 'Lips closed,', 'air through the nose'), ('u', 310, 'Tongue high, at the back;', 'lips rounded'),
                       ('n', 570, 'Tongue on the ridge,', 'air through the nose')]))
picture('families.svg', 800, 250, ''.join(
    text(x, 40, 17, title, 'font-weight="700"') + ''.join(
        text(x + 25 + i * 80, 105, 40, c, SOFT + ' text-anchor="middle"') + drawn(c, x + 25 + i * 80 - js[c]['w'] / 2, 150, 1)
        for i, c in enumerate(row))
    for title, x, row in [('Lips', 50, 'pbm'), ('Tongue on the ridge', 310, 'tdn'), ('Back of the tongue', 570, 'kɡŋ')]))
