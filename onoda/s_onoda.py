# ================================================================ ONODA: ONE CONTINUOUS TAKE (Tokyo 1974 -> Lubang -> Tokyo bookshop -> Lubang dawn)
from mathutils import Euler
s = 1
LEN[1] = 2460
TINTS = []
for m_ in bpy.data.materials:
    if m_.use_nodes and m_.node_tree.nodes.get("TINT"): TINTS.append(m_.node_tree.nodes["TINT"].outputs[0])
LOOKS = {
    "dusk":  dict(sun_e=4.2, sun_c="#FF9A5A", sun_q=sunq((0.25, 0.9, -0.28)), wc="#7A6AC0", ws=0.95, fill=650, fill_c="#9A8AFF", lamps=140,
                  hor="#FF9E6A", zen="#3A3A90", cloud="#FFB8A0", sky=1.3, tint=(1.0, 0.95, 0.95), fire=0),
    "day":   dict(sun_e=5.2, sun_c="#FFEAD0", sun_q=sunq((0.45, 0.55, -0.7)), wc="#8FB8FF", ws=0.9, fill=350, fill_c="#B0CCFF", lamps=0,
                  hor="#D2EAFF", zen="#3E7AD8", cloud="#FFFFFF", sky=1.35, tint=(1.0, 1.0, 1.0), fire=0),
    "night": dict(sun_e=0.9, sun_c="#8AA0FF", sun_q=sunq((-0.3, 0.5, -0.8)), wc="#1A2050", ws=0.35, fill=110, fill_c="#4A5AC0", lamps=0,
                  hor="#1E2A60", zen="#070A20", cloud="#2A3060", sky=1.0, tint=(0.58, 0.62, 0.86), fire=260),
    "dawn":  dict(sun_e=5.0, sun_c="#FFB070", sun_q=sunq((0.3, 0.85, -0.3)), wc="#9A98D8", ws=0.95, fill=420, fill_c="#A8A8FF", lamps=0,
                  hor="#FFB890", zen="#5A70C8", cloud="#FFD8C0", sky=1.4, tint=(1.03, 0.97, 0.94), fire=0),
}
def look_key(f, name):
    L = LOOKS[name]; g = G(s, f)
    key(sun_d, "energy", g, L["sun_e"]); key(sun_d, "color", g, srgb(L["sun_c"])); key(sun, "rotation_quaternion", g, L["sun_q"])
    key(bg.inputs["Color"], "default_value", g, (*srgb(L["wc"]), 1)); key(bg.inputs["Strength"], "default_value", g, L["ws"])
    key(fill_d, "energy", g, L["fill"]); key(fill_d, "color", g, srgb(L["fill_c"]))
    for lt in LAMPS: key(lt, "energy", g, L["lamps"])
    for nm, k in (("HOR", "hor"), ("ZEN", "zen"), ("CLOUD", "cloud")):
        key(SKY.nodes[nm].outputs[0], "default_value", g, (*srgb(L[k]), 1))
    key(SKY.nodes["EM"].inputs["Strength"], "default_value", g, L["sky"])
    for t in TINTS: key(t, "default_value", g, (*L["tint"], 1))
    key(fl_d, "energy", g, L["fire"])
fo.parent = None

# ---------------- cast
szT = Char("szT", ["hang", "hip", "up", "cheek", "wave", "promise", "walkA", "walkB", "talk"], src="suzuki")
szI = Char("szI", ["hang", "hip", "up", "cheek", "wave", "promise", "walkA", "walkB", "bow", "open", "talk"], src="suzuki")
fr1 = Char("fr1", ["hang", "hip", "cheek", "up", "point"])
fr2 = Char("fr2", ["hang", "hip", "cheek", "up", "point"])
tanib = Char("tanib", ["hang", "hip", "book", "up", "cheek", "point"])
tanim = Char("tanim", ["hang", "hip", "read", "up", "point", "walkA", "walkB"])
onoda = Char("onoda", ["hang", "hip", "aim", "aim2", "hold", "salute", "read", "crumple", "give", "empty", "up", "cheek", "cross", "walkA", "walkB"], wide=True)
mar1 = Char("mar1", ["hang", "torch", "walkA", "walkB", "cheek", "up"], src="mar")
mar2 = Char("mar2", ["hang", "torch", "walkA", "walkB", "cheek", "up"], src="mar", tint=(0.92, 0.95, 0.9))
js = Char("js", ["hang", "mega", "walkA", "walkB", "cheek", "up"])
CHARS = [szT, szI, fr1, fr2, tanib, tanim, onoda, mar1, mar2, js]
for ch in CHARS: ch.off(s)
TINTS = []
for m_ in bpy.data.materials:
    if m_.use_nodes and m_.node_tree.nodes.get("TINT"): TINTS.append(m_.node_tree.nodes["TINT"].outputs[0])

# ---------------- camera: held framings with slow pushes, joined by whips (long whips = flights)
BEATS = [
    (0,    (-1.2, -3.0, 2.6), (1.6, 11.0, 2.0), -3, 24, (-0.6, 1.8, 2.0), (2.2, 11.0, 1.7), 24, 0),         # 1974 ... okulunu bıraktı
    (163,  (-0.3, 4.0, 1.6), (-0.2, 9.8, 1.55), 2, 21, (-0.3, 4.8, 1.6), (-0.2, 9.8, 1.55), 21, 8),          # arkadaşlarına ... söz verdi
    (263,  (-0.2, 4.4, 0.75), (-0.1, 9.6, 2.35), -3, 21, (-0.2, 5.0, 0.8), (-0.1, 9.6, 2.4), 21, 8),         # Üç şey ... (cards)
    (472,  (0.78, 7.2, 1.95), (0.9, 9.4, 1.95), 4, 28, (0.8, 7.45, 1.95), (0.9, 9.4, 1.95), 28, 6),          # Kocaayak'ı (punch)
    (512,  (0.0, 12.0, 9.0), (0.0, 60.0, 2.0), 0, 21, (5.0, 98.0, 8.0), (2.0, 140.0, 1.0), 21, 18),          # İkinci Dünya Savaşı... (flight + wreck)
    (612,  (8.0, 100.0, 16.0), (0.0, 132.0, 1.0), -4, 21, (6.0, 106.0, 12.0), (0.5, 132.0, 1.0), 21, 12),    # ama teğmen (island)
    (660,  (2.6, 127.0, 1.45), (3.0, 131.0, 1.55), 3, 26, (2.7, 127.8, 1.5), (3.0, 131.0, 1.55), 26, 20),    # Hiroo Onoda in the ferns
    (782,  (3.9, 128.4, 0.55), (3.0, 131.0, 2.2), -6, 21, (3.8, 128.8, 0.6), (3.0, 131.0, 2.25), 21, 8),     # hâlâ savaşın sürdüğüne
    (854,  (-3.2, 130.2, 1.6), (-6.4, 136.0, 1.5), 2, 24, (-3.4, 130.8, 1.6), (-6.4, 136.0, 1.5), 24, 10),   # Amerikan ve Japon orduları
    (948,  (0.2, 127.2, 1.0), (0.0, 138.0, 9.0), -2, 21, (0.2, 127.6, 1.0), (2.0, 138.0, 9.5), 21, 10),    # uçaklardan ... broşürler
    (1020, (2.2, 128.6, 1.65), (3.0, 131.0, 1.7), 3, 26, (2.3, 129.0, 1.7), (3.0, 131.0, 1.7), 26, 8),       # ama onu asla ikna edememişti
    (1094, (4.7, 129.2, 1.5), (0.6, 133.2, 1.6), 4, 21, (4.6, 129.5, 1.5), (0.6, 133.2, 1.6), 21, 8),        # düşman casusu sanıp ateş açıyordu
    (1218, (2.6, 110.6, 1.5), (2.0, 115.4, 1.5), -2, 24, (2.3, 111.6, 1.5), (1.4, 115.6, 1.5), 24, 16),      # 24 yaşındaki ... Norio Suzuki
    (1437, (-0.2, 123.3, 1.7), (-0.2, 129.8, 1.4), 2, 21, (-0.2, 123.9, 1.65), (-0.2, 129.8, 1.4), 21, 12),   # dört gün sonra (camp)
    (1519, (2.0, 126.9, 1.7), (1.3, 129.2, 1.65), -4, 28, (2.0, 127.1, 1.7), (1.3, 129.2, 1.65), 28, 6),     # nişan almış (punch)
    (1545, (-0.2, 123.6, 1.6), (-0.2, 129.8, 1.4), 0, 21, (-0.2, 124.0, 1.6), (-0.2, 129.8, 1.4), 21, 6),        # yakaladı
    (1574, (-1.6, 127.3, 1.7), (-1.8, 129.6, 1.75), 3, 26, (-1.65, 127.6, 1.7), (-1.8, 129.6, 1.75), 26, 8), # Suzuki kaçmadı; eğildi
    (1675, (-2.9, 126.6, 1.8), (0.0, 129.4, 1.6), -3, 24, (-2.7, 126.9, 1.8), (0.0, 129.4, 1.6), 24, 8),     # "İmparator ... endişeleniyor"
    (1790, (2.1, 126.8, 1.65), (1.3, 129.2, 1.7), 4, 26, (2.05, 127.1, 1.65), (1.3, 129.2, 1.7), 26, 8),     # Onoda tetiği çekmedi ... "bırakırım"
    (2014, (0.0, 118.0, 9.0), (0.0, 60.0, 3.0), 0, 21, (0.0, 32.0, 7.0), (-1.0, -20.0, 2.0), 21, 12),        # Suzuki Japonya'ya döndü (flight)
    (2058, (0.6, 17.0, 1.6), (-2.2, 20.3, 1.5), 3, 24, (0.3, 17.5, 1.6), (-2.2, 20.3, 1.5), 24, 12),         # kitapçılık yapan eski komutanı
    (2136, (0.5, 24.0, 8.0), (0.0, 80.0, 3.0), 0, 21, (0.5, 112.0, 8.0), (0.0, 160.0, 2.0), 21, 10),         # adaya getirdi (flight)
    (2164, (-0.2, 124.9, 1.6), (-0.2, 131.0, 1.6), -2, 21, (-0.2, 125.6, 1.6), (-0.2, 131.0, 1.6), 21, 14),    # Yirmi dokuz yıllık yalnızlık ... sona erdi
    (2272, (1.45, 128.9, 1.8), (1.6, 131.4, 1.85), 3, 28, (1.5, 129.2, 1.8), (1.6, 131.4, 1.85), 28, 8),     # Koca bir ordunun ...
    (2340, (-1.8, 128.2, 1.75), (-2.0, 130.4, 1.8), -3, 26, (-1.85, 128.5, 1.75), (-2.0, 130.4, 1.8), 26, 8),# silahsız bir gencin
    (2392, (-0.2, 126.2, 2.2), (-0.2, 131.0, 2.0), 0, 21, (-0.2, 122.5, 5.6), (-0.2, 131.0, 2.8), 21, 8),       # cesareti çözdü (crane out)
]
def _sm(u): return u * u * u * (u * (u * 6 - 15) + 10)
def _beat_at(k, f):
    b = BEATS[k]; end = (BEATS[k + 1][0] - BEATS[k + 1][8]) if k + 1 < len(BEATS) else LEN[1]
    u = max(0.0, min(1.0, (f - b[0]) / max(1, end - b[0]))); u = u * 0.85 + u * u * (3 - 2 * u) * 0.15
    Lr = lambda a, c: Vector(a) + (Vector(c) - Vector(a)) * u
    return Lr(b[1], b[5]), Lr(b[2], b[6]), b[3], b[4] + (b[7] - b[4]) * u
def path(f):
    f = max(-6, min(LEN[1] + 6, f))
    k = 0
    while k + 1 < len(BEATS) and f >= BEATS[k + 1][0] - BEATS[k + 1][8]: k += 1
    if k >= 1 and f < BEATS[k][0]:
        w = BEATS[k][8]; u = _sm((f - (BEATS[k][0] - w)) / w)
        c0, t0, r0, l0 = _beat_at(k - 1, BEATS[k][0] - w); b = BEATS[k]
        d0 = (t0 - c0).normalized(); d1 = (Vector(b[2]) - Vector(b[1])).normalized()
        c = c0 + (Vector(b[1]) - c0) * u
        d = (d0 * (1 - u) + d1 * u)
        if d.length < 1e-3: d = d1
        t = c + d.normalized() * 6.0
        if u > 0.999: t = Vector(b[2])
        return c, t, r0 + (b[3] - r0) * u, l0 + (b[4] - l0) * u
    return _beat_at(k, f)
jkey(cam, "location", s, Vector((0, 0, 0)))
cam_keys(s, [(f, tuple(path(f)[0]), tuple(path(f)[1]), path(f)[2], "L") for f in range(-6, LEN[s] + 7)], lens=21)
for f in range(-6, LEN[s] + 7):
    key(foc, "location", G(s, f), path(f)[1]); key(cam.data, "lens", G(s, f), path(f)[3])
for fc in fcurves_of(cam.data):
    for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
cam_d.dof.aperture_fstop = 4.5
RSH = random.Random(5)
def cam_shake(f0, amp, n=12):
    key(cam, "location", G(1, f0 - 1), Vector((0, 0, 0)))
    for k_ in range(n):
        a = amp * (1 - k_ / n) ** 1.5
        key(cam, "location", G(1, f0 + k_), Vector((RSH.uniform(-a, a), RSH.uniform(-a, a), RSH.uniform(-a * 0.5, a * 0.5))))
    key(cam, "location", G(1, f0 + n), Vector((0, 0, 0)))
for f0, amp, n in ((152, 0.02, 6), (303, 0.02, 6), (472, 0.02, 6), (1165, 0.07, 12), (1172, 0.06, 12), (1480, 0.04, 10), (1867, 0.02, 6), (2251, 0.03, 8)):
    cam_shake(f0, amp, n)
def cam_right(f):
    c, t, _, _ = path(f); d = t - c; d.z = 0; d.normalize(); return Vector((d.y, -d.x, 0))

# ---------------- light
look_key(-40, "dusk"); look_key(494, "dusk"); look_key(600, "day"); look_key(1430, "day")
for f, nm in ((1438, "night"), (1446, "day"), (1454, "night"), (1462, "day"), (1470, "night"), (1996, "night"), (2036, "day"), (2148, "day"), (2176, "dawn")):
    look_key(f, nm)
for f in (1437, 1445, 1453, 1461, 1469):         # snap the four-day flicker
    for fc in list(fcurves_of(sun_d)) + list(fcurves_of(fl_d)):
        for kp in fc.keyframe_points:
            if abs(kp.co[0] - G(s, f + 1)) < 0.5: kp.interpolation = "CONSTANT"
for o in FLAMES + [FGLOW]: vis(o, G(s, 1436), G(s, 2004))
for f in range(1436, 2004, 8):
    vis(FLAMES[0], G(s, f), G(s, f + 4)); vis(FLAMES[1], G(s, f + 4), G(s, f + 8))
for o in [MOON] + STARS: vis(o, G(s, 1436), G(s, 2004))
for o in LOGS: vis(o, G(s, -45), G(s, 2004))
# sea ripples drift, propellers spin
for n in M_SEA.node_tree.nodes:
    if n.type == "MAPPING":
        key(n.inputs["Location"], "default_value", G(s, -40), (0, 0, 0)); key(n.inputs["Location"], "default_value", G(s, 2500), (0.8, 0.5, 0.3))
        for fc in fcurves_of(M_SEA.node_tree):
            for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
for bl in PROPS:
    key(bl, "rotation_euler", G(s, -40), 0.0, 1); key(bl, "rotation_euler", G(s, 2500), 2500 * 1.7, 1); set_interp(bl, "rotation_euler", "LINEAR")

# ---------------- TOKYO: the dropout and the promise
BIN = cyl("bin", 2.6, 10.6, 0, 0.85, 0.28, M_IRON, verts=16)
szT.place(s, (5.6, 11.0, 0.0), -1, "hang", "deadpan")
szT.walk(s, 26, (5.6, 11.0, 0.0), (0.9, 9.4, 0.0), "hang", speed=0.9)
szT.face(s, 90, "smug"); szT.pose(s, 127, "up"); szT.face(s, 127, "happy"); szT.hop(s, 128, 0.15, 6)
TB_ = rbox("tbook", -0.16, 0.16, -0.11, 0.11, -0.03, 0.03, M_RED, r=0.01); vis(TB_, G(s, 128), G(s, 156))
for k_ in range(15):
    u = k_ / 14; f = 128 + k_ * 2
    p = Vector((1.1, 9.35, 2.35)) * (1 - u) + Vector((2.6, 10.6, 0.9)) * u + Vector((0, 0, 1.3 * math.sin(u * math.pi)))
    key(TB_, "location", G(s, f), p); key(TB_, "rotation_euler", G(s, f), Vector((u * 9, u * 4, u * 6)))
dust(s, 156, (2.6, 10.4, 0.7), n=4, size=0.45, spread=0.5)
fx("lines", s, 152, 168, (2.6, 10.3, 1.3), 0.6, rise=(0, 0, 0.12))
szT.pose(s, 160, "hip"); szT.face(s, 168, "happy")
szT.talk(s, 172, 236, "happy", "smug", 5)
szT.pose(s, 237, "promise"); szT.face(s, 237, "smug"); szT.lean(s, 237, -4); szT.lean(s, 250, 0)
szT.face(s, 303, "happy"); szT.blink(s, 360, "smug"); szT.pose(s, 400, "wave"); szT.face(s, 441, "happy"); szT.pose(s, 451, "promise"); szT.face(s, 472, "smug")
szT.lean(s, 472, 5); szT.lean(s, 486, 0)
fr1.place(s, (-0.6, 9.6, 0.0), 1, "hang", "deadpan"); fr2.place(s, (-1.6, 10.1, 0.0), 1, "hip", "deadpan")
fr1.face(s, 128, "shock"); fr2.face(s, 130, "shock"); fr2.pose(s, 130, "cheek")
fr1.face(s, 170, "sus"); fr2.face(s, 172, "smug"); fr2.pose(s, 172, "hip")
fr1.face(s, 240, "sus"); fr2.face(s, 244, "sus")
fr1.face(s, 305, "shock"); fr1.pose(s, 305, "up"); fr2.face(s, 308, "shock"); fr2.pose(s, 308, "cheek")
fr1.face(s, 402, "happy"); fr1.pose(s, 402, "point"); fr1.talk(s, 404, 466, "happy", "shock", 4); fr1.hop(s, 410, 0.15, 6); fr1.hop(s, 422, 0.15, 6)
fr2.face(s, 454, "panic"); fr2.pose(s, 454, "up"); fr2.hop(s, 456, 0.2, 8)
fr1.face(s, 470, "happy"); fr1.lean(s, 470, 10); fr1.lean(s, 500, 4)
for tex, f0, pos in (("card_soldier", 303, (-1.25, 9.2, 3.25)), ("card_panda", 400, (0.2, 9.2, 3.5)), ("card_bigfoot", 451, (1.65, 9.2, 3.25))):
    o = fx(tex, s, f0, 506, pos, 1.3, rise=(0, 0, 0.12), aspect=0.846, strength=1.05)
    for f, r in ((f0, -0.2), (f0 + 6, 0.08), (f0 + 12, 0.0)): key(o, "rotation_euler", G(s, f), r, 1)
    fx("spark", s, f0, f0 + 10, (pos[0] + 0.5, pos[1] - 0.05, pos[2] + 0.5), 0.4, rise=(0.1, 0, 0.1), strength=1.4)

# ---------------- LUBANG: Onoda in the ferns
O0 = (3.0, 131.0, ITOP - 0.02)
onoda.place(s, O0, 1, "hold", "sus")
hide(onoda, -45); show(onoda, 600, "hold", "sus")
for x, y, h in ((2.45, 129.7, 1.25), (3.6, 129.9, 1.15), (3.0, 129.4, 0.9)):
    plant("fern", x, y, ITOP - 0.1, h, 1.35)
onoda.blink(s, 700, "sus"); onoda.face(s, 726, "angry"); onoda.lean(s, 726, 3); onoda.lean(s, 740, 0)
onoda.pose(s, 790, "salute"); onoda.face(s, 790, "deadpan"); onoda.face(s, 824, "angry")
onoda.pose(s, 846, "hold"); onoda.face(s, 846, "sus")
# search party
mar1.place(s, (-8.5, 137.0, ITOP - 0.02), 1, "torch", "sus"); mar2.place(s, (-9.6, 138.4, ITOP - 0.02), 1, "torch", "deadpan"); js.place(s, (-7.4, 139.0, ITOP - 0.02), 1, "mega", "deadpan")
for ch in (mar1, mar2, js): hide(ch, -45)
show(mar1, 840, "torch", "sus"); show(mar2, 840, "torch", "deadpan"); show(js, 840, "hang", "deadpan")
mar1.walk(s, 850, (-8.5, 137.0, ITOP - 0.02), (-5.5, 134.0, ITOP - 0.02), "torch", 0.6)
mar2.walk(s, 856, (-9.6, 138.4, ITOP - 0.02), (-6.6, 135.2, ITOP - 0.02), "torch", 0.6)
js.walk(s, 852, (-7.4, 139.0, ITOP - 0.02), (-4.6, 135.8, ITOP - 0.02), "hang", 0.6)
js.pose(s, 916, "mega"); js.face(s, 916, "shock"); js.talk(s, 918, 946, "shock", "deadpan", 4)
mar1.face(s, 930, "sus"); mar2.blink(s, 920, "deadpan")
# the leaflet plane
PL1.rotation_quaternion = Euler((0, 0.12, -math.pi / 2)).to_quaternion()
key(PL1, "location", G(s, 930), Vector((-60, 140, 12))); key(PL1, "location", G(s, 1016), Vector((60, 142, 12))); set_interp(PL1, "location", "LINEAR")
for o_ in [PL1] + [c for c in bpy.data.objects if c.name.startswith("PL1_")]: vis(o_, G(s, 928), G(s, 1018))
def pl1_at(f): return Vector((-60, 140, 12)) + (Vector((60, 142, 12)) - Vector((-60, 140, 12))) * ((f - 930) / 86)
RL = random.Random(9); LFM = fol_mat("leaflet")
for k in range(36):
    f0 = 952 + int(k * 1.3); p0 = pl1_at(f0) + Vector((0, RL.uniform(-1, 1), -0.8))
    if k < 26: tgt_ = Vector((RL.uniform(-5, 6), 131 + RL.uniform(-4, 5), ITOP + 0.1)); dur = RL.randint(80, 110)
    else: tgt_ = Vector((RL.uniform(-1.5, 1.5), 128.4 + RL.uniform(-0.3, 0.6), 0.4)); dur = RL.randint(70, 90)
    p0.x = tgt_.x + RL.uniform(-6, 6)
    o = quad(f"lf{k}", tuple(p0), 0.6, 0.45, LFM); face_cam(o); vis(o, G(s, f0), G(s, f0 + dur))
    for j in range(0, dur + 1, 5):
        u = j / dur; p = p0 * (1 - u) + tgt_ * u + Vector((0.7 * math.sin(j * 0.21 + k), 0, 0))
        key(o, "location", G(s, f0 + j), p); key(o, "rotation_euler", G(s, f0 + j), 0.6 * math.sin(j * 0.18 + k), 1)
# read the leaflet, crumple it
onoda.pose(s, 1018, "read"); onoda.face(s, 1020, "sus"); onoda.blink(s, 1040, "sus")
onoda.pose(s, 1053, "crumple"); onoda.face(s, 1053, "angry"); onoda.hop(s, 1053, 0.1, 6)
for f, r in ((1062, 0.0), (1066, 0.22), (1071, -0.22), (1076, 0.2), (1081, -0.18), (1086, 0.0)): key(onoda.neck, "rotation_euler", G(s, f), r, 1)
fx("lines", s, 1055, 1070, (3.6, 130.9, 2.3), 0.5, rise=(0.1, 0, 0.1))
# open fire on the "spies"
facing(onoda, 1094, -1); onoda.pose(s, 1094, "aim"); onoda.face(s, 1094, "angry"); onoda.legs(s, 1094, "wide")
def muzzle(f, o=O0): return Vector(o) + cam_right(f) * (-1.0) + Vector((0, 0, 1.18))
for f in (1165, 1172):
    onoda.pose(s, f, "aim2", False); onoda.pose(s, f + 3, "aim", False); onoda.lean(s, f, 5); onoda.lean(s, f + 5, 0)
    fx("flash", s, f, f + 4, tuple(muzzle(f)), 0.7, rise=(0, 0, 0), strength=3.0, grow=1.3)
    fx("smoke", s, f + 2, f + 26, tuple(muzzle(f) + Vector((0, 0.05, 0.05))), 0.45, rise=(0, 0, 0.5), grow=2.0, strength=1.0)
for ch, d in ((mar1, -1), (mar2, -1), (js, -1)):
    ch.face(s, 1167, "panic"); ch.pose(s, 1167, "up"); ch.hop(s, 1168, 0.3, 8)
mar1.walk(s, 1178, (-5.5, 134.0, ITOP - 0.02), (-12, 136.5, ITOP - 0.02), "up", 1.6)
mar2.walk(s, 1175, (-6.6, 135.2, ITOP - 0.02), (-13, 137.5, ITOP - 0.02), "up", 1.6)
js.walk(s, 1180, (-4.6, 135.8, ITOP - 0.02), (-11, 139, ITOP - 0.02), "up", 1.6)
for ch in (mar1, mar2, js): hide(ch, 1215)
RB = random.Random(3)
for k in range(9):
    p = Vector((RB.uniform(-6, 8), RB.uniform(136, 146), RB.uniform(6, 9)))
    fx("bird", s, 1167 + k, 1210 + k, tuple(p), 0.6, rise=(RB.uniform(-4, 4), 2, RB.uniform(4, 7)), strength=1.0)

# ---------------- Suzuki arrives, unarmed, alone
SZ_B0 = (3.6, 114.4, ITOP - 0.06); SZ_B1 = (1.2, 115.3, ITOP - 0.04)
szI.place(s, SZ_B0, -1, "hang", "deadpan"); hide(szI, -45); show(szI, 1196, "hang", "happy")
szI.walk(s, 1206, SZ_B0, SZ_B1, "hip", 0.7)
szI.face(s, 1257, "smug"); szI.blink(s, 1280, "smug")
szI.pose(s, 1308, "up"); szI.face(s, 1308, "happy"); szI.hop(s, 1310, 0.12, 6)
szI.pose(s, 1350, "wave"); szI.face(s, 1352, "smug")
facing(szI, 1372, 1)
szI.walk(s, 1376, SZ_B1, (0.0, 121.0, ITOP - 0.02), "hang", 2.0)
hide(szI, 1430)

# ---------------- four days later: the camp, night; Onoda finds him
SZ_C = (-1.8, 129.6, ITOP - 0.02); O_C = (1.3, 129.2, ITOP - 0.02)
tele(szI, 1432, (0.0, 121.0, ITOP - 0.02), SZ_C); show(szI, 1436, "hip", "deadpan"); facing(szI, 1436, 1)
szI.blink(s, 1450, "deadpan"); szI.face(s, 1462, "smug")
hide(onoda, 1436); tele(onoda, 1438, O0, O_C); show(onoda, 1480, "aim", "angry", "wide")
onoda.hop(s, 1480, 0.18, 6); dust(s, 1482, (1.3, 129.1, ITOP), n=4, size=0.5, spread=0.6)
szI.face(s, 1482, "shock"); szI.pose(s, 1482, "up"); szI.hop(s, 1483, 0.25, 8)
fx("pow", s, 1481, 1490, (0.0, 130.0, 2.6), 0.5, rise=(0, 0, 0.1), strength=1.4)
onoda.blink(s, 1530, "angry")
szI.face(s, 1574, "deadpan"); szI.pose(s, 1574, "hang"); szI.blink(s, 1600, "deadpan")
szI.face(s, 1621, "happy"); szI.pose(s, 1621, "hip")
for f, z, ln in ((1644, 0.0, 0), (1650, -0.1, 14), (1666, -0.1, 14), (1674, 0.0, 0)):
    key(szI.ctl, "location", G(s, f), z, 2); szI.lean(s, f, ln)
szI.pose(s, 1644, "bow"); szI.face(s, 1646, "blink"); szI.face(s, 1672, "happy")
szI.pose(s, 1676, "open"); szI.talk(s, 1676, 1764, "happy", "deadpan", 5); szI.face(s, 1766, "happy"); szI.pose(s, 1766, "hip")
onoda.face(s, 1600, "shock"); onoda.face(s, 1650, "sus"); onoda.face(s, 1700, "shock"); onoda.pose(s, 1712, "aim2"); onoda.face(s, 1740, "sus")
onoda.pose(s, 1802, "hold"); onoda.face(s, 1802, "deadpan"); onoda.legs(s, 1802, "stand"); onoda.blink(s, 1830, "deadpan")
onoda.pose(s, 1867, "cross"); onoda.face(s, 1867, "angry")
for f, r in ((1870, 0.0), (1874, 0.22), (1879, -0.22), (1884, 0.2), (1889, 0.0)): key(onoda.neck, "rotation_euler", G(s, f), r, 1)
onoda.talk(s, 1898, 1922, "angry", "deadpan", 4); onoda.pose(s, 1924, "salute"); onoda.face(s, 1924, "deadpan")
onoda.talk(s, 1940, 1996, "deadpan", "angry", 5); onoda.pose(s, 1960, "hold")
szI.face(s, 1867, "sus"); szI.pose(s, 1867, "cheek"); szI.face(s, 1930, "smug"); szI.pose(s, 1930, "hip")

# ---------------- Japan: the bookshop
SZ_K = (-1.0, 20.9, 0.0); T_K = (-3.1, 20.3, 0.0)
tele(szT, 2040, (0.9, 9.4, 0.0), SZ_K); facing(szT, 2040, -1)
szT.pose(s, 2040, "hip"); szT.face(s, 2040, "happy")
tanib.place(s, T_K, 1, "book", "deadpan")
tanib.blink(s, 2070, "deadpan"); tanib.face(s, 2102, "shock"); tanib.hop(s, 2102, 0.15, 6); tanib.pose(s, 2112, "hang")
szT.pose(s, 2102, "promise"); szT.face(s, 2102, "smug"); szT.pose(s, 2116, "wave"); szT.face(s, 2116, "happy")
tanib.face(s, 2122, "happy"); tanib.pose(s, 2122, "up")
fx("pow", s, 2103, 2112, (-3.0, 19.9, 2.75), 0.45, rise=(0, 0, 0.1), strength=1.3)
# the airliner leads both flights
PL2.rotation_mode = "XYZ"
for a_, b_ in ((1998, 2052), (2124, 2166)):
    for f in range(a_, b_ + 1, 2):
        c, t, _, _ = path(f); d = (t - c).normalized()
        flat = Vector((d.x, d.y, 0)).normalized(); rgt = Vector((flat.y, -flat.x, 0))
        p = c + flat * 11.0 + Vector((0, 0, -2.2)) + rgt * 0.8
        key(PL2, "location", G(s, f), p); key(PL2, "rotation_euler", G(s, f), Vector((0.06, -0.12, math.atan2(-flat.x, flat.y))))
    for o_ in [PL2] + [c for c in bpy.data.objects if c.name.startswith("PL2_")]: vis(o_, G(s, a_), G(s, b_))

# ---------------- dawn: the order
T_I = (-0.4, 131.2, ITOP - 0.02); O_I = (1.6, 131.4, ITOP - 0.02); SZ_I = (-2.0, 130.4, ITOP - 0.02)
hide(szI, 2004); tele(szI, 2150, SZ_C, SZ_I); show(szI, 2160, "hip", "happy")
tele(onoda, 2150, O_C, O_I); facing(onoda, 2150, -1); onoda.pose(s, 2150, "salute"); onoda.face(s, 2150, "deadpan"); onoda.legs(s, 2150, "stand")
tanim.place(s, T_I, 1, "hang", "deadpan"); hide(tanim, -45); show(tanim, 2158, "hang", "deadpan")
tanim.pose(s, 2222, "read"); tanim.face(s, 2224, "deadpan"); tanim.lean(s, 2222, -3)
onoda.face(s, 2229, "shock"); onoda.pose(s, 2240, "hold")
onoda.pose(s, 2251, "give"); onoda.face(s, 2251, "tear"); onoda.lean(s, 2251, -6); onoda.lean(s, 2270, 0)
tanim.face(s, 2262, "happy"); tanim.pose(s, 2262, "hip")
onoda.pose(s, 2300, "empty"); onoda.blink(s, 2320, "tear")
szI.face(s, 2229, "smug"); szI.blink(s, 2300, "happy"); szI.pose(s, 2340, "wave"); szI.face(s, 2340, "happy"); szI.hop(s, 2346, 0.12, 6)
onoda.pose(s, 2392, "salute"); onoda.face(s, 2392, "happy"); szI.pose(s, 2392, "up"); tanim.pose(s, 2392, "up")
o = fx("card_soldier", s, 2400, 2470, (-0.2, 131.0, 4.0), 1.35, rise=(0, 0, 0.1), aspect=0.846, strength=1.1)
fx("check", s, 2418, 2470, (-0.05, 130.9, 4.0), 1.25, rise=(0, 0, 0.1), strength=1.4)
for k in range(5): fx("spark", s, 2418 + k * 2, 2432 + k * 2, (-0.2 + math.cos(k * 1.3) * 0.9, 130.95, 4.0 + math.sin(k * 1.3) * 0.9), 0.35, rise=(0, 0, 0.1), strength=1.6)

# ---------------- render settings for CPU EEVEE, alpha modes for cards
tryset(ee, "use_gtao", True); tryset(ee, "gtao_distance", 0.6); tryset(ee, "use_soft_shadows", False); tryset(ee, "shadow_cascade_size", "2048")
tryset(ee, "use_bloom", False); tryset(ee, "use_ssr", False); tryset(ee, "taa_render_samples", 8)
for m_ in bpy.data.materials:
    if not m_.use_nodes: continue
    if any(n.type == "BSDF_TRANSPARENT" for n in m_.node_tree.nodes):
        soft = any(k_ in m_.name for k_ in ("blob", "fx_mist", "fx_glow", "fx_smoke", "fol_mist", "fol_glow", "starsM", "moonM", "fol_wake"))
        tryset(m_, "blend_method", "BLEND" if soft else "CLIP"); tryset(m_, "alpha_threshold", 0.5)
        tryset(m_, "shadow_method", "NONE" if (soft or m_.name.startswith(("fx_", "fol_"))) else "CLIP"); tryset(m_, "show_backface", False)
for o_ in bpy.data.objects:
    if o_.type == "LIGHT" and o_.data.type == "POINT": o_.data.use_shadow = False
