"""Escenas 3D del 722 (estilo adulto): python3 escenas.py SALIDA A|B|C|D|E|F|G DESDE HASTA PASO   (cuadros a 30 por segundo dentro de cada toma; ESC, MUE como en guitarra.py)
A cuerdas en penumbra · B aparece la eléctrica · C anillo contra el mueble · D yunque · E cuerdas al revés · F cencerro · G guitarra entera que se apaga"""
import sys, os
AQ3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'proyectos3d', 'web')
src = open(AQ3 + '/guitarra.py').read().split("if __name__ == '__main__':")[0].replace("AQ = os.path.dirname(os.path.abspath(__file__))", f"AQ = {AQ3!r}")
def corta(s, a, b): i = s.index(a); return s[:i] + s[s.index(b, i):]
src = corta(src, "tapa()\nmalla('aros'", "# diapasón, trastes y mango"); src = corta(src, "# puente, selleta y pines", "DIAM = ")
src = src.replace("    cil(XP[i], -12, 9.6, 3.2, 3.4, 'hueso', b=1.2); cil(XP[i], -12, 11.2, 1.1, .5, 'abalone', b=0)\n", "").replace("+ k ** 2 * 80", "+ k ** 2 * 14")
sal, toma, de, a, paso = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6]); GUIT = toma in 'ABEG'
if not GUIT: src = src[:src.index("# diapasón, trastes y mango")] + src[src.index("# ---- luz y aire"):]
exec(compile(src, 'guitarra', 'exec'))
sm = lambda x, p=0., q=1.: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (x - p) / (q - p))))
luz = {}

def electrica():
    m, nt, b = mat('cereza', rug=.3, capa=1, capar=.015); v = nodo(nt, 'ShaderNodeAttribute', attribute_name='borde')
    x = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=5, Distortion=1.2); nt.links.new(coords(nt, (3.2, .8, 1)), x.inputs[0])  # arce flameado
    o = rampa(nt, x.outputs[0], [(.35, .45), (.5, 1.), (.65, .5)]); s = rampa(nt, v.outputs['Fac'], [(.25, 'b01a0c'), (.6, '6e0b08'), (.85, '230304'), (1, '080102')])
    nt.links.new(mezcla(nt, 'MULTIPLY', .7, s.outputs[0], o.outputs[0]), b.inputs['Base Color'])
    P = [(0, -118), (70, -122), (128, -98), (160, -48), (158, 8), (134, 56), (118, 96), (122, 138), (134, 176), (124, 206), (98, 212), (72, 190), (46, 178), (30, 192), (24, 214), (0, 216), (-24, 214), (-34, 206), (-60, 222), (-98, 232), (-132, 214), (-146, 172), (-134, 124), (-122, 84), (-136, 44), (-160, 0), (-164, -52), (-132, -100), (-70, -122)]
    Q = suave(P, 10); k = len(Q); ctr = np.array([0, 20.]); R = [i / 40 for i in range(1, 41)]
    # tapa apenas tallada, más alta en el centro
    al = lambda r: -9 + 8 * (1 - max(0, (r - .45) / .55) ** 2.2)
    v_ = [(0, 20, al(0))]; bo = [0]
    for r in R:
        for p in Q: q = ctr + (p - ctr) * r; v_.append((q[0], q[1], al(r))); bo.append(r)
    f_ = [(0, 1 + i, 1 + (i + 1) % k) for i in range(k)] + [(1 + c * k + i, 1 + (c + 1) * k + i, 1 + (c + 1) * k + (i + 1) % k, 1 + c * k + (i + 1) % k) for c in range(39) for i in range(k)]
    o = malla('tapae', v_, f_, m); at = o.data.attributes.new('borde', 'FLOAT', 'POINT'); at.data.foreach_set('value', bo)
    malla('lado', [(x, y, z) for z in (-9, -48) for x, y in Q], [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], M['aros'])
    tubo([(x, y, -10) for x, y in Q], 2.4, 'crema', True)
    for y in (52, 158):  # micrófonos dobles
        placa('marco', [(-45, y - 22), (45, y - 22), (45, y + 22), (-45, y + 22)], -3, 2.6, 'negro', 2)
        mt = placa('mic', [(-35, y - 18), (35, y - 18), (35, y + 18), (-35, y + 18)], 0, 6.6, 'oro2', 2.4)
        for i in range(6): cil(XP[i] + (XC[i] - XP[i]) * y / 645, y + 9, 6.7, 2.3, 1, 'oro', b=.3)
    placa('puentee', suave([(-42, -5), (0, -6), (42, -5), (46, 0), (42, 5), (0, 6), (-42, 5), (-46, 0)], 6), 0, 8.6, 'oro2', 1.2)
    for i in range(6): placa('silla', [(XP[i] - 3.4, -3), (XP[i] + 3.4, -3), (XP[i] + 3.4, 3), (XP[i] - 3.4, 3)], 8, 11.6 - DIAM[i] / 2, 'oro', .8)
    c = cil(0, -36, 5.5, 5.5, 92, 'oro', 'x', b=2); [cil(s * 41, -36, 3, 7, 12, 'oro', b=1) for s in (-1, 1)]
    for i, (x, y) in enumerate(((84, 14), (118, 44), (74, -34), (112, -14))): cil(x, y, 4, 11, 14, 'negro', b=1.6, r2=9.5); cil(x, y, 11.2, 7, .8, 'oro', b=.2)
    cil(-104, 176, 0, 9, 2, 'crema', b=.4); cil(-104, 176, 8, 1.6, 16, 'oro'); cil(-104, 176, 17, 3.2, 7, 'crema', b=2)
    global CU
    CU = [CUERDAS[i] for i in range(0, 12, 2)]
    for o in CU:
        s = o.data.splines[0]; s.points[0].co = (s.points[0].co.x, -36 * E, 9 * E, 1); s.points[1].co = (s.points[1].co.x, -20 * E, 10 * E, 1)
    global BASE; BASE = [[p.co.copy() for p in o.data.splines[0].points] for o in CU]
def vibra(t, amp):  # cuerda en cámara lenta: cada una con su onda
    for i, o in enumerate(CU):
        for p, q in zip(o.data.splines[0].points, BASE[i]):
            y = q.y / E
            if 0 < y < 645: p.co.x = q.x + E * amp * (2.0 - i * .16) * (math.sin(math.pi * y / 645) * math.cos(t * (5.2 + i * .9) + i) + .5 * math.sin(2 * math.pi * y / 645) * math.cos(t * (10.4 + i) + i))

def fondo(col, fuerza, x=0, y=1.5, z=-24, tam=30):
    m, nt, b = mat('telon', '000000', 1, spec=0); g = nodo(nt, 'ShaderNodeTexGradient', gradient_type='SPHERICAL'); nt.links.new(coords(nt, (1, 1, 1)), g.inputs[0])
    nt.links.new(rampa(nt, g.outputs[1], [(0, '000000'), (.3, '030101'), (.62, col[0]), (1, col[1])]).outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = fuerza
    o = malla('telon', [(-1e2, -1e2, 0), (1e2, -1e2, 0), (1e2, 1e2, 0), (-1e2, 1e2, 0)], [(0, 1, 2, 3)], m); o.scale = (tam, tam, 1); o.location = (x, y, z); return o, b
def particulas(n, caja, col, fuerza, tam=(.12, .4), sem=3):
    random.seed(sem); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); d = bpy.data.meshes.new('polvo'); bm.to_mesh(d); pm, _, pb = mat('polvo', 'ffe2b8', .6); pb.inputs['Emission Color'].default_value = lin(col); pb.inputs['Emission Strength'].default_value = fuerza; d.materials.append(pm); L = []
    for _ in range(n):
        o = bpy.data.objects.new('p', d); o.scale = [random.uniform(*tam) * E] * 3; o.location = Vector([random.uniform(*c) for c in caja]) * E; S.collection.objects.link(o); L.append((o, o.location.copy(), random.uniform(0, 6)))
    return L
def flota(L, t):
    for o, p, f in L: o.location = p + Vector((math.sin(t * .5 + f), math.cos(t * .4 + f * 2), math.sin(t * .3 + f * 3))) * .05
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.0012, .0008, .0008, 1)
c = bpy.data.cameras.new('c'); c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.clip_start = .01; cam = bpy.data.objects.new('c', c); S.collection.objects.link(cam); S.camera = cam; c.dof.use_dof = True
def mira(P, T, U, lente, foco, f, sy=-.04):
    P, T, U, Fo = Vector(P) * E, Vector(T) * E, Vector(U), Vector(foco) * E; z = (P - T).normalized(); x = U.cross(z).normalized(); y = z.cross(x)
    t_ = bpy.data.objects.get('telon')
    if t_: t_.rotation_mode = 'QUATERNION'; t_.location = T - z * max(14, 1.3 * (P - T).length) ; t_.rotation_quaternion = z.to_track_quat('Z', 'Y'); t_.scale = [.62 * max(14, 2.3 * (P - T).length) * 34 / lente] * 2 + [1]
    cam.matrix_world = Matrix(((x.x, y.x, z.x, P.x), (x.y, y.y, z.y, P.y), (x.z, y.z, z.z, P.z), (0, 0, 0, 1))); c.lens = lente; c.shift_y = sy; c.dof.focus_distance = max(.05, (P - Fo).dot(z)); c.dof.aperture_fstop = f
L3 = lambda a, b, t: tuple(p + (q - p) * t for p, q in zip(a, b))

if GUIT:
    electrica(); LA = area(-620, 330, 520, 60, 1300, 260, 'ffb98a', (0, 200, 0)); LB = area(600, 400, 260, 60, 1100, 210, 'ff3a22', (0, 200, 0)); LC = area(60, -560, 330, 700, 60, 45, 'ffd9ae', (0, 60, 0)); LD = area(-80, 1500, 520, 60, 500, 70, 'ffe6c4', (0, 600, 0))
    LE = area(-60, 250, 800, 700, 22, 60, 'fff0dc', (0, 250, 0)); base = [l.data.energy for l in (LA, LB, LC, LD, LE)]; T_, tb = fondo(('2a0404', '8a1208'), .6); pol = particulas(260, ((-420, 420), (-350, 1000), (25, 520)), 'ffb080', .5)
    def prende(*k):
        for l, b0, q in zip((LA, LB, LC, LD, LE), base, k): l.data.energy = b0 * q
if toma == 'A': DUR = 3.55
def cuadro_A(t):
    u = t / 3.6; vibra(t * 1.1, 1.3 * math.exp(-t * .35)); prende(.25 + .5 * sm(t, 0, 2.5), 1.1, .2, .3, .1); LE.location.y = (-150 + 520 * sm(u)) * E; prende(.6, 1.5, .5, .5, 1.3); tb.inputs['Emission Strength'].default_value = .35; flota(pol, t)
    mira(L3((-58, -70, 54), (-44, 60, 40), u), L3((4, 120, 6), (2, 260, 6), u), (.1, .1, 1), 34, L3((0, 30, 10), (0, 158, 10), u), .8)
def cuadro_B(t):
    u = sm(t / 3.7); vibra(t, .5 * math.exp(-t)); k = sm(t, 0, 1.5); prende(.15 + .95 * k, .5 + .6 * k, .2 + .8 * k, k, .8 * k); LE.location.y = (-250 + 700 * sm(t, .2, 3.4)) * E; tb.inputs['Emission Strength'].default_value = .2 + .45 * k; flota(pol, t)
    mira(L3((-150, -300, 330), (-250, -360, 760), u), L3((10, 60, 0), (0, 120, 0), u), (.12, .7, .6), 36, (0, 60, 0), 1.6, -.05)
def cuadro_E(t):
    if t < 3.6:  # al revés: la cámara retrocede y la cuerda se carga
        u = t / 3.6; vibra(-t * 1.3, .15 + 1.7 * u ** 2); prende(.4 + .5 * u, .9, .3, .4, 1.1); LE.location.y = (560 - 520 * u) * E; tb.inputs['Emission Strength'].default_value = .35
        mira(L3((40, 420, 52), (56, 150, 66), sm(u)), L3((-2, 250, 6), (-4, 20, 4), sm(u)), (0, -.1, 1), 32, L3((0, 330, 10), (0, 66, 10), sm(u)), .6)
    else:  # se abre
        u = (t - 3.6) / 2.85; k = sm(u); vibra(-t * 1.3, 1.6 * (1 - .7 * k)); prende(.7 + .7 * k, 1 + .9 * k, .5 + .7 * k, .4 + .8 * k, 1 + k); LE.location.y = (40 + 300 * u) * E; tb.inputs['Emission Strength'].default_value = .4 + 1.1 * k
        mira(L3((20, 60, 240), (0, 170, 1420), k), L3((0, 80, 0), (0, 235, 0), k), (.0, 1, .05), 38, (0, 80, 8), 1 + 2 * k, -.05)
    flota(pol, -t)
def cuadro_G(t):
    u = t / 5.1; vibra(t, .9 * math.exp(-t * .5)); k = 1 - .9 * sm(t, 3.6, 4.95); prende(1.0 * k, 1.35 * k, .9 * k, k, .9 * k); LE.location.y = (120 + 260 * u) * E; tb.inputs['Emission Strength'].default_value = .75 * k; flota(pol, t)
    mira(L3((260, -160, 900), (120, -240, 640), sm(u)), L3((6, 170, 0), (0, 110, 0), sm(u)), (-.22, .9, .3), 38, (0, 90, 5), 1.8, -.05)

if toma == 'C':
    m = madera('mesa', '2a1208', '7a3d1a', (.5, 7, 7), .34, .55, .25); placa('mesa', [(-260, -160), (260, -160), (260, 190), (-260, 190)], -34, 0, m, 5); placa('cajon', [(-250, -152), (250, -152), (250, 180), (-250, 180)], -300, -40, m, 3); cil(0, -168, -120, 13, 24, 'oro2', 'y', b=4)
    n = 160; k = 24; r0 = 21; pr = [(r0 + 1.5 * math.cos(q) ** 1 * 1.0, 5.2 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, k, endpoint=False)]
    an = malla('ani', [(r * math.cos(q), r * math.sin(q), z) for q in np.linspace(0, 2 * math.pi, n, endpoint=False) for r, z in pr], [(i * k + j, ((i + 1) % n) * k + j, ((i + 1) % n) * k + (j + 1) % k, i * k + (j + 1) % k) for i in range(n) for j in range(k)], 'oro')
    an.rotation_mode = 'XYZ'; area(-260, 120, 220, 40, 500, 60, 'ffb070', (0, 0, 10)); area(300, 200, 160, 50, 400, 38, 'ff4a28', (0, 0, 10)); area(0, -260, 260, 300, 40, 26, 'ffe2bc', (0, 0, 10)); lp = area(60, 240, 300, 300, 40, 26, 'fff0dc', (0, 0, 20)); fondo(('1c0703', '5a1c08'), .5, 0, 12, 0, 16)[0].rotation_euler = (math.pi / 2, 0, 0)
    pol = particulas(130, ((-150, 150), (-90, 160), (2, 130)), 'ffc890', .35, (.06, .22)); gol = particulas(60, ((-1, 1), (-1, 1), (0, 1)), 'ffb070', .5, (.08, .26), 9)
HITS = (.92, 1.27)
def cuadro_C(t):
    h1, h2 = HITS  # dos golpes de canto y queda apoyado, girando hasta frenarse
    if t < h1: z = 74 * (1 - (t / h1) ** 2)
    elif t < h2: q = (t - h1) / (h2 - h1); z = 17 * 4 * q * (1 - q)
    else: q = min(1, (t - h2) / .3); z = 3 * 4 * q * (1 - q)
    s = max(0, t - h2); a = 1 - sm(s, 0, 1.6); inc = math.radians(90 - 5 - 26 * sm(s, .1, 1.7)) if t >= h2 else math.radians(90 - 12 * math.sin(t * 2.2)); gi = .5 + t * 1.5 if t < h2 else .5 + h2 * 1.5 + 3.4 * sm(s, -.9, 1.9) - 3.4 * sm(0, -.9, 1.9)
    an.rotation_euler = (inc, 0, gi); an.location = (0, 0, (z + (r0 + 1.5) * abs(math.sin(inc)) + 5.2 * abs(math.cos(inc))) * E); flota(pol, t)
    random.seed(5)
    for i, (o, p, f) in enumerate(gol):
        h = h1 if i % 5 < 3 else h2; q = t - h; an_ = random.uniform(0, 6.28); v = random.uniform(18, 75); vz = random.uniform(30, 95); o.hide_render = q < 0 or q > 1.6
        if q >= 0: o.location = (math.cos(an_) * v * q * E, math.sin(an_) * v * q * E, max(.2, vz * q - 70 * q * q) * E)
    u = t / 3.9; tiem = .5 * sum(math.exp(-(t - h) * 14) * math.sin((t - h) * 70) for h in HITS if t >= h)
    mira(L3((-66, -168, 62 + tiem), (-34, -118, 34 + tiem), sm(u)), L3((0, 0, 30), (0, 0, 18), sm(u)), (0, 0, 1), 42, (0, 0, 20), .75, -.03)

if toma == 'D':
    m, nt, b = mat('acero', '3a3634', .38, 1); x = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=9, Roughness=.7); nt.links.new(coords(nt, (3, 3, 3)), x.inputs[0]); nt.links.new(rampa(nt, x.outputs[0], [(.35, '12100f'), (.5, '4a4542'), (.7, '241d1a')]).outputs[0], b.inputs['Base Color']); nt.links.new(rampa(nt, x.outputs[0], [(.35, .6), (.65, .25)]).outputs[0], b.inputs['Roughness']); relieve(nt, b, x.outputs[0], .35, .02)
    cara = mat('cara', 'b8b0a6', .2, 1)[0]
    def ext(pts, y0, y1, mt, bz):  # perfil x,z extruido en y
        o = placa('per', [(x, z) for x, z in pts], -y1, -y0, mt, bz); o.rotation_euler = (math.pi / 2, 0, 0); return o
    ext([(-70, 0), (-60, 18), (-34, 34), (-30, 60), (-74, 74), (-92, 92), (-92, 122), (72, 122), (72, 84), (40, 66), (34, 40), (60, 18), (70, 0)], -34, 34, m, 4); placa('mesa', [(-91, -33), (71, -33), (71, 33), (-91, 33)], 121, 124.5, cara, 1.4)
    co = cil(128, 0, 104, 21, 116, m, 'x', b=2, r2=3); placa('base', [(-120, -90), (120, -90), (120, 90), (-120, 90)], -200, 0, madera('tronco', '140a06', '3a1d0e', (8, 8, .6), .8, 0, .5), 6)
    MZ = bpy.data.objects.new('mazo', None); S.collection.objects.link(MZ)
    for o in (cil(0, 0, 22, 20, 44, m, b=4), cil(0, 0, .8, 19, 3, cara, b=1), cil(0, 0, 48, 14, 22, m, b=4), cil(-170, 0, 26, 7.5, 340, madera('cabo', '3a1c0c', '8a5226', (.6, 9, 9), .5, .2, .1), 'x', b=2)): o.parent = MZ
    area(-300, 260, 420, 60, 700, 150, 'ffb070', (0, 0, 90)); area(380, 120, 300, 60, 600, 120, 'ff4422', (0, 0, 80)); area(0, -420, 420, 500, 50, 150, 'ffe6c8', (0, 0, 60)); lf = area(6, -60, 190, 60, 60, 0, 'ff8a30', (6, 0, 124)); fondo(('240803', '7a260a'), .55, 0, 14, 1, 18)[0].rotation_euler = (math.pi / 2, 0, 0)
    ch = particulas(230, ((0, 1), (0, 1), (0, 1)), 'ff7a1c', 14, (.35, .95), 11); pol = particulas(80, ((-200, 200), (-150, 200), (100, 330)), 'ffb070', .4, (.1, .4), 2)
GD = .62
def cuadro_D(t):
    q = min(1, t / GD); ang = 34 * (1 - q ** 2.4) if t < GD else 7 * sm(t, GD, GD + 2.2); a = math.radians(ang); MZ.rotation_euler = (0, a, 0); px = -330  # gira desde el puño
    MZ.location = ((px + 330 * math.cos(a) + 6) * E, 0, (124.5 + 330 * math.sin(a)) * E); MZ.rotation_euler = (0, -a, 0); random.seed(8); s = t - GD; lf.data.energy = 26 * math.exp(-max(0, s) * 1.6) if s >= 0 else 0
    for o, p, f in ch:
        an_ = random.uniform(0, 6.28); el = random.uniform(.05, 1.25); v = random.uniform(60, 330); vida = random.uniform(.9, 2.4); r = random.uniform(.35, .95); o.hide_render = s < 0 or s > vida
        if o.hide_render: continue
        e = (1 - math.exp(-s * 1.3)) / 1.3; vx, vy, vz = math.cos(an_) * math.cos(el) * v, math.sin(an_) * math.cos(el) * v, math.sin(el) * v
        o.location = Vector((6 + vx * e, vy * e, 126 + vz * e - 26 * s * s)) * E; d = Vector((vx, vy, vz - 52 * s)).normalized(); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('X', 'Z'); g = r * (1 - s / vida) ** .6 * E; o.scale = (g * 5, g * .7, g * .7)
    flota(pol, t); u = t / 2.7; mira(L3((90, -430, 210), (50, -330, 180), sm(u)), L3((4, 0, 118), (4, 0, 132), sm(u)), (0, 0, 1), 40, (6, 0, 126), .9, -.03)

if toma == 'F':
    m, nt, b = mat('bronce', 'b9822f', .3, 1); x = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=3, Roughness=.5); nt.links.new(coords(nt, (2.6, 2.6, 2.6)), x.inputs[0]); nt.links.new(rampa(nt, x.outputs[0], [(.3, '6b3f16'), (.5, 'b57c2c'), (.7, 'd8a048')]).outputs[0], b.inputs['Base Color']); nt.links.new(rampa(nt, x.outputs[0], [(.35, .42), (.65, .2)]).outputs[0], b.inputs['Roughness'])
    ab = nodo(nt, 'ShaderNodeTexVoronoi', Scale=1.0); ab.feature = 'SMOOTH_F1'; ab.inputs['Smoothness'].default_value = .35; nt.links.new(coords(nt, (8, 8, 9)), ab.inputs['Vector']); relieve(nt, b, ab.outputs['Distance'], .16, .05)  # abollado a martillo
    PV = bpy.data.objects.new('pv', None); S.collection.objects.link(PV); PV.location = (0, 0, 130 * E); n = 120; v_ = []; Z = [(0, 1.0), (4, 1.0), (10, .955), (60, .82), (100, .7), (114, .62), (120, .45), (122, .02)]
    for z, e in Z:
        for q in np.linspace(0, 2 * math.pi, n, endpoint=False):
            cx, sx = math.cos(q), math.sin(q); v_.append((56 * e * math.copysign(abs(cx) ** .55, cx), 34 * e * math.copysign(abs(sx) ** .55, sx), z - 122))
    o = malla('cen', v_, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(Z) - 1) for j in range(n)], m); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = 2.6 * E; o.modifiers.new('sub', 'SUBSURF').render_levels = 2; o.parent = PV
    for sx in (-1, 1):
        for z in (-108, -76, -44): r = cil(sx * (47 - (z + 122) * .12) + sx * 2, 0, z, 3.2, 3, 'oro2', 'x', b=1.2); r.parent = PV
    as_ = tubo([(18 * math.cos(q), 0, 14 * math.sin(q) - 2) for q in np.linspace(0, math.pi, 30)], 3.6, m); as_.parent = PV
    ma, nt, b = mat('cuero', '3a1a0c', .55); x = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=8); nt.links.new(coords(nt, (12, 12, 12)), x.inputs[0]); nt.links.new(rampa(nt, x.outputs[0], [(.3, '1a0a05'), (.7, '6a3416')]).outputs[0], b.inputs['Base Color']); relieve(nt, b, x.outputs[0], .3)
    cu = placa('cuero', [(-13, -7), (13, -7), (13, -2), (-13, -2)], 8, 420, ma, 1.6); cu.parent = PV; cu2 = placa('cuero', [(-13, 2), (13, 2), (13, 7), (-13, 7)], 8, 420, ma, 1.6); cu2.parent = PV; cil(0, -8, 26, 4, 4, 'oro', 'y', b=1.4).parent = PV
    BD = bpy.data.objects.new('bd', None); S.collection.objects.link(BD); BD.parent = PV; BD.location = (0, 0, -20 * E); cil(0, 0, -52, 2, 104, 'oro2', b=.4).parent = BD
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=11 * E); d = bpy.data.meshes.new('bad'); bm.to_mesh(d); q = pon(bpy.data.objects.new('bad', d), m); q.parent = BD; q.location = (0, 0, -106 * E)
    area(-300, 60, 220, 60, 600, 46, 'ffb878', (0, 0, 60)); area(320, 160, 160, 60, 600, 42, 'ff4a26', (0, 0, 60)); area(0, -400, 330, 420, 40, 42, 'ffe8cc', (0, 0, 60)); fondo(('260a03', '80300c'), .55, 0, 14, .7, 17)[0].rotation_euler = (math.pi / 2, 0, 0); pol = particulas(170, ((-250, 250), (-200, 250), (-120, 330)), 'ffc080', .45, (.1, .42), 6)
def cuadro_F(t):
    PV.rotation_euler = (0, math.radians(15) * math.cos(t * 3.1) * math.exp(-t * .22), math.radians(-18 + 10 * t)); BD.rotation_euler = (0, math.radians(-26) * math.cos(t * 3.1 - .55) * math.exp(-t * .22), 0); flota(pol, t)
    u = t / 3.4; mira(L3((-40, -520, 70), (10, -430, 34), sm(u)), L3((0, 0, 84), (0, 0, 70), sm(u)), (0, 0, 1), 44, (0, -30, 70), 1.1, -.03)

os.makedirs(sal, exist_ok=True); ajustes(1080, 1920)
for n in range(de, a + 1, paso):
    q = f'{sal}/{toma}_{n:03}.png'
    if os.path.exists(q): continue
    globals()['cuadro_' + toma](n / 30); S.render.filepath = q; bpy.ops.render.render(write_still=True); print('LISTO', q, flush=True)
