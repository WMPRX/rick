# ================================================================ ONODA WORLD: Tokyo shotengai (y -10..40), the sea + wreck, Lubang island (centre 0,140)
RW = random.Random(7)
bpy.data.objects["skydome"].scale = (2.3, 2.3, 2.3); bpy.data.objects["skydome"].location = (0, 70, -20)
sun_disk.hide_render = True; sun_disk.hide_viewport = True
cam_d.clip_end = 1000
M_PAVE = mat_proc("pave", "#8E8678", "#B0A898", 1.2, bump=0.2, rough=0.9)
M_ASPH = mat_proc("asph", "#3E3C44", "#5A5862", 2.0, bump=0.3, rough=0.85)
M_WALLS = [mat_proc(f"tw{k}", c, c, 1.6, bump=0.12, rough=0.9) for k, c in enumerate(("#E8DCC4", "#CFD8E0", "#E8C8A0", "#D8CCE0", "#C8D8C0", "#F0E4D0", "#B8A898"))]
M_ROOFT = [mat_stripes(f"tr{k}", c1, c2, 18.0, 0, 0.6, 0.5) for k, (c1, c2) in enumerate((("#2A3A4E", "#4A6078"), ("#4A2A2E", "#7A4048"), ("#3A3A3A", "#5E5E62")))]
M_SHOP = mat_flat("shopGlow", srgb("#FFE2A8"), 0.5, emit=1.5, emit_rgb=srgb("#FFC878"))
M_WINU = mat_flat("winUp", srgb("#FFD890"), 0.4, emit=0.7, emit_rgb=srgb("#FFB860"))
M_AWN = [mat_stripes(f"awn{k}", c, "#FFF4E0", 8.0, axis=0) for k, c in enumerate(("#C8402E", "#2E6AB0", "#E0A030", "#3A8A4A"))]
M_POLE = mat_proc("pole", "#7A7874", "#A8A49C", 3.0, (1, 1, 8), 0.2, 0.8)
M_WIRE = mat_flat("wire", srgb("#202028"), 0.6)
M_SEA = mat_proc("sea", "#1E5A8A", "#3A8EB8", 0.18, (1, 1, 1), 0.35, 0.18, detail=4, emit=0.05, c3="#2A78A8")
M_SAND = mat_proc("sand", "#E2C48A", "#F6E0A8", 0.8, bump=0.3, rough=0.95, emit=0.12)
M_JFLOOR = mat_proc("jfloor", "#3E5A2A", "#6A7A3A", 0.7, bump=0.4, rough=0.95, c3="#5A4A2A", detail=8)
M_LEAF = [mat_proc(f"leaf{k}", c1, c2, 1.4, bump=0.6, rough=0.9, emit=0.06) for k, (c1, c2) in enumerate((("#1E5A2A", "#3E8A3A"), ("#2A6A2E", "#5AA046"), ("#18482A", "#2E7A3A")))]
M_TRUNK = mat_proc("trunk", "#4A3A2A", "#7A6448", 3.0, (1, 1, 0.25), 0.7, 0.9)
M_PALM = mat_stripes("palmTrunk", "#6A5034", "#A08058", 14.0, 2, 0.6, 0.8)
M_RUST = mat_proc("rust", "#4A2E22", "#8A5030", 1.5, bump=0.6, rough=0.8, c3="#6A3A28")
M_RUSTG = mat_proc("rustGrey", "#4A4E56", "#6E727A", 1.5, bump=0.5, rough=0.7, c3="#7A4A30")
M_THATCH = mat_stripes("thatch", "#8A7034", "#C8A858", 30.0, 0, 0.8, 0.9)
M_TENT = mat_flat("tent", srgb("#E8702E"), 0.7, emit=0.08)
M_MOUNT = mat_proc("mount", "#2E5A3A", "#4E7A48", 0.12, bump=0.3, rough=1.0, emit=0.04)
M_FUJI = mat_proc("fuji", "#4A5A8A", "#6A7AA8", 0.05, bump=0.0, rough=1.0, emit=0.15)
M_CITY = [mat_stripes(f"city{k}", c, "#FFD890" if k % 2 else "#2A2A3A", 9.0, 2, 0.1, 0.8) for k, c in enumerate(("#8A8898", "#A89C8C", "#7A8494", "#9A9088"))]
M_PLANE = mat_flat("planeOlive", srgb("#7A8048"), 0.5, emit=0.05)
M_PLANEW = mat_flat("planeWhite", srgb("#F2F0EA"), 0.35, emit=0.05)
M_HINO = mat_flat("hinomaru", srgb("#D8332A"), 0.5, emit=0.2)
M_GLASSB = mat_flat("glassB", srgb("#3A5A8A"), 0.15, emit=0.2)

def fol_mat(tex):
    k = "fol_" + tex
    if k not in bpy.data.materials:
        m = mat_char(k, f"fx/{tex}.png", (1, 1, 1)); m.name = k
    return bpy.data.materials[k]
def plant(tex, x, y, z, h, aspect=1.0, cam=True, rotz=None, name=None):
    o = quad(name or f"pl_{tex}_{len(bpy.data.objects)}", (x, y, z + h / 2), h * aspect, h, fol_mat(tex))
    if cam: face_cam(o)
    elif rotz is not None: o.rotation_euler = (0, 0, rotz)
    return o
def sign_quad(tex, x, y, z, h, aspect, rotz=0.0, emit=0.6):
    k = "sg_" + tex
    if k not in bpy.data.materials:
        m = mat_tex(k, f"fx/{tex}.png", box_proj=False, emit=emit, rough=0.6); m.name = k
    o = quad(f"sign_{tex}_{len(bpy.data.objects)}", (x, y, z), h * aspect, h, bpy.data.materials[k]); o.rotation_euler = (0, 0, rotz)
    return o

# ---------------------------------------------------------------- TOKYO
box("townslab", -70, 70, -70, 42, -2.0, 0.0, M_PAVE)
box("street", -3.0, 3.0, -70, 42, 0.0, 0.012, M_ASPH)
box("seawall", -70, 70, 41.6, 42.4, -2.0, 0.5, M_STONE)
def shop(nm, x0, x1, y0, y1, h, side, k, signtex=None, lit=True):
    """side=-1: building on the left, its street face at x1; side=+1: on the right, street face at x0"""
    rbox(nm, x0, x1, y0, y1, 0, h, M_WALLS[k % len(M_WALLS)], r=0.05)
    rbox(nm + "_roof", x0 - 0.25, x1 + 0.25, y0 - 0.25, y1 + 0.25, h, h + 0.35, M_ROOFT[k % 3], r=0.06)
    fx_ = x1 + 0.02 if side < 0 else x0 - 0.02
    if lit:
        box(nm + "_front", fx_ - 0.02, fx_ + 0.02, y0 + 0.3, y1 - 0.3, 0.15, 2.5, M_SHOP)
        for j in range(int((y1 - y0 - 0.6) / 1.1)):
            yy = y0 + 0.55 + j * 1.1; box(nm + f"_mul{j}", fx_ - 0.035, fx_ + 0.035, yy - 0.04, yy + 0.04, 0.15, 2.5, M_WOODD)
    aw = rbox(nm + "_awn", min(fx_, fx_ - side * 1.1), max(fx_, fx_ - side * 1.1), y0 + 0.1, y1 - 0.1, 2.62, 2.72, M_AWN[k % 4], r=0.02)
    aw.rotation_euler = (0, side * 0.18, 0)
    for z in (3.7, 5.3) if h > 6 else (3.7,):
        for j in range(3):
            if RW.random() < 0.35: continue
            yy = y0 + 0.7 + j * (y1 - y0 - 1.4) / 3
            box(nm + f"_win{z}_{j}", fx_ - 0.03, fx_ + 0.03, yy, yy + (y1 - y0 - 1.4) / 3 - 0.35, z, z + 0.7, M_WINU)
    if signtex:
        sign_quad(signtex, fx_ - side * 0.35, y0 + 0.4, 4.0, 2.2, 0.47)
for i, y in enumerate(range(-30, 40, 5)):
    for side in (-1, 1):
        if side == 1 and 6 <= y <= 16: continue        # university gate + campus
        if side == -1 and 15 <= y <= 22: continue      # the bookshop
        h = RW.uniform(4.6, 8.4); sg = RW.choice(["sign_cafe", "sign_ramen", "sign_news", None]) if RW.random() < 0.6 else None
        if side < 0: shop(f"shL{i}", -10, -4, y, y + 4.8, h, -1, i, sg)
        else: shop(f"shR{i}", 4, 10, y, y + 4.8, h, 1, i + 3, sg)
# bookshop (left, y 17..22): open front with book walls, table of books
rbox("bookshop", -10, -4, 17, 22, 0, 6.2, M_WALLS[5], r=0.05)
rbox("bookshop_roof", -10.25, -3.75, 16.75, 22.25, 6.2, 6.55, M_ROOFT[0], r=0.06)
M_BOOKS = mat_tex("booksM", "fx/books.png", box_proj=False, emit=0.5, rough=0.8)
bq = quad("bookwall", (-3.97, 19.5, 1.35), 4.6, 2.3, M_BOOKS); bq.rotation_euler = (0, 0, math.radians(90))
rbox("bk_awn", -4.0, -2.9, 17.1, 21.9, 2.62, 2.72, M_AWN[1], r=0.02).rotation_euler = (0, -0.18, 0)
rbox("bk_table", -3.9, -3.1, 17.6, 19.0, 0, 0.8, M_WOOD, r=0.03)
for j in range(10):
    yy = 17.75 + (j % 5) * 0.26; zz = 0.8 + (j // 5) * 0.09
    rbox(f"bk_b{j}", -3.8, -3.2, yy - 0.11, yy + 0.11, zz, zz + 0.08, [M_RED, M_INDIGO, M_CREAM, M_GOLD][j % 4], r=0.01)
sign_quad("sign_book", -3.6, 16.8, 4.3, 2.4, 0.47)
for z in (3.6, 5.0): box(f"bk_win{z}", -3.99, -3.95, 17.6, 21.4, z, z + 0.8, M_WINU)
# university gate (right, y 9..13) and the campus block behind it
for y in (9.0, 13.0):
    rbox(f"gate_p{y}", 4.0, 4.7, y - 0.35, y + 0.35, 0, 3.4, M_STONE, r=0.06)
    rbox(f"gate_c{y}", 3.9, 4.8, y - 0.45, y + 0.45, 3.4, 3.65, M_STONED, r=0.04)
rbox("gate_wallA", 4.1, 4.6, 6.0, 8.6, 0, 1.8, M_STONE, r=0.04); rbox("gate_wallB", 4.1, 4.6, 13.4, 16.0, 0, 1.8, M_STONE, r=0.04)
sq = sign_quad("sign_univ_h", 3.9, 11.0, 3.9, 0.75, 3.2, rotz=math.radians(-90), emit=0.9)
sign_quad("sign_univ", 4.0, 8.4, 2.3, 1.6, 0.47, rotz=math.radians(-90), emit=0.5)
rbox("campus", 9, 22, 5, 17, 0, 9.5, M_CITY[1], r=0.1)
rbox("campus_roof", 8.7, 22.3, 4.7, 17.3, 9.5, 9.9, M_ROOFT[2], r=0.06)
box("campus_ground", 4.7, 9.0, 8.6, 13.4, 0.0, 0.02, M_PATH)
for k, (x, y) in enumerate(((6.5, 7.4), (6.6, 14.8), (8.0, 15.6))):
    cyl(f"ctree_t{k}", x, y, 0, 2.6, 0.14, M_BARK, verts=8)
    b_ = ball(f"ctree_c{k}", 1.3, M_PINE, sub=2); b_.location = (x, y, 3.2); b_.scale = (1, 1, 0.85)
# utility poles + wires, lantern posts
POLES = []
for side in (-1, 1):
    for j, y in enumerate(range(-24, 42, 9)):
        x = side * 3.55; cyl(f"pole{side}_{j}", x, y, 0, 8.4, 0.12, M_POLE, verts=10)
        rbox(f"pbar{side}_{j}", x - 0.7, x + 0.7, y - 0.05, y + 0.05, 7.7, 7.8, M_POLE, r=0.01)
        POLES.append((side, x, y))
for side in (-1, 1):
    ps = [p for p in POLES if p[0] == side]
    for a, b in zip(ps, ps[1:]):
        for dx, z in ((-0.6, 7.72), (0.6, 7.72), (0.0, 7.2)):
            beam(f"wire{side}_{a[2]}_{dx}_{z}", (a[1] + dx, a[2], z), (b[1] + dx, b[2], z - 0.05), 0.012, M_WIRE, 5)
for k, (x, y, sd) in enumerate(((-3.3, 6.0, 1), (3.3, 2.0, -1), (-3.3, 14.0, 1), (3.3, 16.5, -1), (-3.3, 24.0, 1), (3.3, 26.0, -1))):
    lantern_post(f"lan{k}", x, y, 2.9, side=sd)
# vending machine + bicycles-ish clutter (simple boxes)
rbox("vend", 3.2, 3.9, 4.2, 5.1, 0, 1.85, M_RED, r=0.05); box("vend_g", 3.18, 3.2, 4.3, 5.0, 0.9, 1.7, M_SHOP)
# background city blocks + Mt Fuji behind the town
for k in range(70):
    x = RW.choice((-1, 1)) * RW.uniform(12, 60); y = RW.uniform(-60, 38); w = RW.uniform(5, 10); d = RW.uniform(5, 10); h = RW.uniform(5, 22)
    box(f"city{k}", x - w / 2, x + w / 2, y - d / 2, y + d / 2, 0, h, M_CITY[k % 4])
fu = cyl("fuji", -60, -150, -2, 38, 70, M_FUJI, verts=40, r_top=6); fu.data.polygons.foreach_set("use_smooth", [True] * len(fu.data.polygons))
sn = cyl("fuji_snow", -60, -150, 28, 38.6, 21.0, M_SNOW, verts=40, r_top=6.3)

# ---------------------------------------------------------------- SEA + the wreck (the war that ended 29 years ago)
quad("sea", (0, 120, -0.35), 1400, 1400, M_SEA, rot=(math.radians(90), 0, 0))
WRK = P("WRECK", (11, 74, -0.35)); WRK.rotation_euler = (0.08, -0.2, 0.5)
par(rbox("wr_hull", -2.2, 2.2, -11, 9, -2.5, 1.8, M_RUSTG, r=0.4), WRK)
par(rbox("wr_deck", -1.9, 1.9, -6, 3, 1.8, 3.4, M_RUST, r=0.2), WRK)
par(rbox("wr_bridge", -1.2, 1.2, -3, 0.5, 3.4, 6.2, M_RUSTG, r=0.15), WRK)
fn = par(cyl("wr_funnel", 0, 2.0, 3.0, 7.4, 0.8, M_RUST, verts=16), WRK); fn.rotation_euler = (0.25, 0, 0)
tur = par(cyl("wr_turret", 0, 5.5, 1.8, 2.8, 1.2, M_RUSTG, verts=16), WRK)
par(beam("wr_gun", (0, 5.8, 2.4), (0.6, 9.6, 2.0), 0.14, M_RUSTG), WRK)
par(beam("wr_mast", (0, -1.4, 6.0), (0.4, -1.8, 10.0), 0.1, M_RUST), WRK)
for k in range(5): plant("wake", 11 + RW.uniform(-3, 3), 74 + RW.uniform(-9, 9), -0.3, 0.7, 3.0, name=f"wr_foam{k}")

# ---------------------------------------------------------------- LUBANG ISLAND
IC = Vector((0, 140, 0)); ITOP = 0.36
def disc(nm, c, r0, r1, z0, z1, mat, seg=72):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r0, radius2=r1, depth=z1 - z0)
    for v in bm.verts:
        a = math.atan2(v.co.y, v.co.x); wob = 1 + 0.06 * math.sin(a * 3 + 1) + 0.04 * math.sin(a * 7)
        v.co.x *= wob; v.co.y *= wob; v.co += Vector((c[0], c[1], (z0 + z1) / 2))
    o = mesh_obj(nm, bm); o.data.materials.append(mat); return o
disc("beach", IC, 32, 26.5, -1.2, ITOP - 0.04, M_SAND)
disc("jungleground", IC, 25.5, 25.0, ITOP - 0.05, ITOP, M_JFLOOR)
box("pathsand", -0.9, 0.9, 113, 125, ITOP, ITOP + 0.006, M_SAND)
for k, (x, y, r, h) in enumerate(((-10, 160, 13, 16), (9, 163, 10, 11), (-1, 168, 16, 20), (16, 150, 7, 7))):
    m_ = cyl(f"mount{k}", x, y, 0, h, r, M_MOUNT, verts=32, r_top=r * 0.18)
    for p in m_.data.polygons: p.use_smooth = True
CL = Vector((0, 130, ITOP))            # the clearing
def jtree(nm, x, y, h, r):
    cyl(nm + "_t", x, y, ITOP, ITOP + h, r, M_TRUNK, verts=8, r_top=r * 0.6)
    for j in range(3):
        b_ = ball(f"{nm}_c{j}", RW.uniform(1.4, 2.4), M_LEAF[(j + int(x)) % 3], sub=2)
        b_.location = (x + RW.uniform(-1, 1), y + RW.uniform(-1, 1), ITOP + h + RW.uniform(-0.6, 0.8)); b_.scale = (1, 1, 0.7)
    if RW.random() < 0.4:
        beam(nm + "_vine", (x + 0.8, y - 0.3, ITOP + h - 0.4), (x + 1.0, y - 0.4, ITOP + 1.2), 0.03, M_LEAF[0], 5)
def palm(nm, x, y, h, lean=0.25, ang=0.0):
    e = P(nm, (x, y, ITOP - 0.1)); e.rotation_euler = (lean * math.cos(ang), lean * math.sin(ang), 0)
    par(cyl(nm + "_t", 0, 0, 0, h, 0.2, M_PALM, verts=8, r_top=0.14), e)
    for k in range(8):
        a = k / 8 * 6.283 + RW.uniform(-0.2, 0.2)
        piv = par(P(f"{nm}_fp{k}", (0, 0, h)), e); piv.rotation_euler = (0, RW.uniform(0.35, 0.7), a)
        f_ = par(quad(f"{nm}_fr{k}", (1.5, 0, 0), 3.2, 2.0, fol_mat("frond" if k % 2 else "frond2")), piv); f_.rotation_euler = (math.radians(90), 0, 0)
    par(ball(nm + "_nut", 0.35, M_WOODD, sub=1), e).location = (0, 0, h - 0.1)
    return e
TREES = []
for k in range(95):
    a = RW.uniform(0, 6.283); r = 24 * math.sqrt(RW.uniform(0.02, 1.0))
    x, y = IC.x + r * math.cos(a), IC.y + r * math.sin(a)
    if (Vector((x, y, 0)) - Vector((CL.x, CL.y, 0))).length < 6.5: continue
    if abs(x) < 2.6 and y < 127: continue
    if -11 < x < -3 and 131 < y < 141: continue
    if r > 20: palm(f"palm{k}", x, y, RW.uniform(5, 8), 0.3, a)
    else: jtree(f"jt{k}", x, y, RW.uniform(5, 9), RW.uniform(0.25, 0.4))
for k in range(9):                      # beach palms along the south shore
    x = -14 + k * 3.4 + RW.uniform(-0.8, 0.8)
    if abs(x) < 2.2: continue
    palm(f"bpalm{k}", x, 116 - abs(x) * 0.18 + RW.uniform(-1, 1), RW.uniform(5.5, 8), 0.35, -1.57 + RW.uniform(-0.6, 0.6))
# ground plants: ring around the clearing, path edges, foreground clumps
for k in range(110):
    a = RW.uniform(0, 6.283); r = RW.uniform(5.2, 9.5)
    x, y = CL.x + r * math.cos(a), CL.y + r * math.sin(a)
    if abs(x) < 1.8 and y < CL.y: continue
    if -11 < x < -2.5 and 131 < y < 141: continue
    tex = RW.choice(["fern", "fern2", "bush", "leafbig", "leafbig2"]); plant(tex, x, y, ITOP - 0.1, RW.uniform(1.0, 2.2), 1.3 if "fern" in tex else 1.0)
for k in range(30):
    y = RW.uniform(118, 126); x = RW.choice((-1, 1)) * RW.uniform(1.8, 4.5)
    plant(RW.choice(["fern", "bush", "leafbig2"]), x, y, ITOP - 0.1, RW.uniform(1.0, 2.0), 1.2)
for k in range(0):                     # canopy mist (kept away from the camera paths)
    a = RW.uniform(0.3, 2.8); r = RW.uniform(14, 24)
    plant("mist", IC.x + r * math.cos(a), IC.y + r * math.sin(a), ITOP + RW.uniform(7, 9), RW.uniform(3, 5), 1.6, name=f"mist{k}")
# Onoda's lean-to (right of the clearing) and props
HID = Vector((3.6, 133.2, ITOP))
for dx, dy in ((-1.1, -0.9), (1.1, -0.9)):
    beam(f"hid_post{dx}", (HID.x + dx, HID.y + dy, ITOP), (HID.x + dx, HID.y + dy, ITOP + 1.9), 0.06, M_BAMBOO, 8)
roof = rbox("hid_roof", HID.x - 1.4, HID.x + 1.4, HID.y - 1.2, HID.y + 1.2, ITOP + 1.85, ITOP + 1.97, M_THATCH, r=0.03); roof.rotation_euler = (-0.45, 0, 0)
rbox("hid_bed", HID.x - 0.9, HID.x + 0.9, HID.y - 0.4, HID.y + 0.6, ITOP, ITOP + 0.25, M_BAMBOO, r=0.02)
barrel("hid_pot", HID.x + 1.5, HID.y - 1.2, 0.5)
# Suzuki's tent + campfire (left of the clearing)
TENT = Vector((-2.8, 131.6, ITOP))
bm = bmesh.new()
vv = [bm.verts.new(TENT + Vector(p)) for p in ((-0.9, -1.1, 0), (0.9, -1.1, 0), (0, -1.1, 1.3), (-0.9, 1.1, 0), (0.9, 1.1, 0), (0, 1.1, 1.3))]
for f in ((0, 2, 5, 3), (1, 4, 5, 2), (0, 1, 2), (3, 5, 4)): bm.faces.new([vv[i] for i in f])
tent = mesh_obj("tent", bm); tent.data.materials.append(M_TENT); tent.rotation_euler = (0, 0, 0.3)
FIRE = Vector((-0.3, 128.3, ITOP)); LOGS = []
for k in range(4):
    a = k / 4 * 3.1416; d = Vector((math.cos(a), math.sin(a), 0)) * 0.45
    LOGS.append(beam(f"log{k}", FIRE - d + Vector((0, 0, 0.08)), FIRE + d + Vector((0, 0, 0.08)), 0.06, M_WOODD, 8))
for k in range(8):
    a = k / 8 * 6.283; s_ = ball(f"fstone{k}", 0.12, M_STONED, sub=1); LOGS.append(s_); s_.location = FIRE + Vector((math.cos(a) * 0.62, math.sin(a) * 0.62, 0.05))
FLAMES = [plant(f"flame{k}", FIRE.x, FIRE.y, ITOP + 0.02, 0.62, 1.0, name=f"flame{k}") for k in range(2)]
FGLOW = plant("glow", FIRE.x, FIRE.y + 0.05, ITOP - 0.1, 0.8, 1.0, name="fireglow")
fl_d = bpy.data.lights.new("fireL", "POINT"); fl_d.color = srgb("#FF9A40"); fl_d.energy = 0; fl_d.shadow_soft_size = 0.3; fl_d.use_shadow = False
FIREL = link(bpy.data.objects.new("fireL", fl_d)); FIREL.location = FIRE + Vector((0, -0.2, 1.3))
BEACHBOAT = P("boat", (4.2, 109.6, -0.25)); BEACHBOAT.rotation_euler = (0.05, 0.12, 0.7)
par(rbox("boat_h", -0.7, 0.7, -2.2, 2.2, 0, 0.7, M_WOODR, r=0.25), BEACHBOAT); par(rbox("boat_in", -0.55, 0.55, -2.0, 2.0, 0.4, 0.72, M_WOODD, r=0.2), BEACHBOAT)
# night sky dressing (only visible at night)
MOON = no_shadow(quad("moon", (-30, 220, 60), 14, 14, mat_emit_img("moonM", "fx/moon.png", 2.5)))
STARS = [no_shadow(quad(f"stars{k}", (RW.uniform(-90, 90), 230, RW.uniform(30, 90)), 26, 26, mat_emit_img(f"starsM{k}", "fx/stars.png", 3.0))) for k in range(8)]
for o in [MOON] + STARS: face_cam(o)

# ---------------------------------------------------------------- aircraft
def plane(nm, body, mark, s_=1.0):
    e = P(nm); e.rotation_mode = "QUATERNION"; e.scale = (s_,) * 3
    fus = par(cyl(nm + "_fus", 0, 0, -2.6, 2.6, 0.42, body, verts=16, r_top=0.3), e); fus.rotation_euler = (math.radians(-90), 0, 0)
    smooth(fus)
    nose = par(ball(nm + "_nose", 0.42, body, sub=2), e); nose.location = (0, 2.6, 0); nose.scale = (1, 1.4, 1)
    par(rbox(nm + "_wing", -4.6, 4.6, 0.2, 1.4, -0.12, 0.04, body, r=0.05), e)
    par(rbox(nm + "_tail", -1.5, 1.5, -2.9, -2.3, -0.04, 0.06, body, r=0.03), e)
    par(rbox(nm + "_fin", -0.05, 0.05, -3.0, -2.2, 0.0, 1.1, body, r=0.03), e)
    par(rbox(nm + "_cock", -0.26, 0.26, 1.2, 2.0, 0.26, 0.5, M_GLASSB, r=0.1), e)
    for sx in (-1, 1):
        d_ = par(cyl(f"{nm}_mk{sx}", sx * 3.0, 0.8, 0.045, 0.06, 0.42, mark, verts=20), e)
        pr = par(P(f"{nm}_pr{sx}", (sx * 1.8, 1.55, -0.05)), e)
        en = par(cyl(f"{nm}_nac{sx}", 0, 0, -0.9, 0.0, 0.22, body, verts=12), pr); en.rotation_euler = (math.radians(-90), 0, 0)
        bl = par(rbox(f"{nm}_blade{sx}", -0.75, 0.75, 0.02, 0.06, -0.06, 0.06, M_DARK, r=0.01), pr)
        PROPS.append(bl)
    return e
PROPS = []
PL1 = plane("PL1", M_PLANE, M_HINO, 1.0)
PL2 = plane("PL2", M_PLANEW, M_HINO, 0.8)
