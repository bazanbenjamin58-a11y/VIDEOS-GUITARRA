"""Estudio 3D de los reels adultos (Blender Cycles). Se usa con exec desde proyectos/NUM/escenas.py, que antes define: AQ3 (esta carpeta), GUIT (¿va la guitarra eléctrica?) y ACABADO.
Medidas en mm. Piezas: electrica(), vibra(t, amp), pua(), golpe(t, golpes) · ampli() · parlante() · grabador() · texto(), perilla(), gira() · fondo(), particulas(), flota(), mira(). Todas miran a +z."""
import sys, os
src = open(AQ3 + '/guitarra.py').read().split("if __name__ == '__main__':")[0].replace("AQ = os.path.dirname(os.path.abspath(__file__))", f"AQ = {AQ3!r}")
def corta(s, a, b): i = s.index(a); return s[:i] + s[s.index(b, i):]
src = corta(src, "tapa()\nmalla('aros'", "# diapasón, trastes y mango"); src = corta(src, "# puente, selleta y pines", "DIAM = ")
src = src.replace("    cil(XP[i], -12, 9.6, 3.2, 3.4, 'hueso', b=1.2); cil(XP[i], -12, 11.2, 1.1, .5, 'abalone', b=0)\n", "").replace("+ k ** 2 * 80", "+ k ** 2 * 14")
if not GUIT: src = src[:src.index("# diapasón, trastes y mango")] + src[src.index("# ---- luz y aire"):]
exec(compile(src, 'guitarra', 'exec'))
sm = lambda x, p=0., q=1.: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (x - p) / (q - p))))
ACABADOS = {'cereza': ('b01a0c', '6e0b08', '230304', '080102', 0), 'noche': ('1f7ea6', '0b3f63', '031522', '00050a', 1), 'miel': ('c9771c', '8a3f0c', '2c0d03', '0a0301', 0), 'bosque': ('2f7d4a', '0f4528', '04180e', '010604', 0), 'marfil': ('e9dcbd', 'd9c59a', '8a6a3c', '2a1a0a', 0), 'negra': ('1a1a1c', '0e0e10', '060607', '020203', 1)}
def plata(m, c_): m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = lin(c_); [m.node_tree.links.remove(l) for l in list(m.node_tree.links) if l.to_socket.name == 'Base Color']

def electrica():
    m, nt, b = mat('cereza', rug=.3, capa=1, capar=.015); v = nodo(nt, 'ShaderNodeAttribute', attribute_name='borde')
    x = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=5, Distortion=1.2); nt.links.new(coords(nt, (3.2, .8, 1)), x.inputs[0])  # arce flameado
    o = rampa(nt, x.outputs[0], [(.35, .45), (.5, 1.), (.65, .5)]); ac = ACABADOS[ACABADO]; s = rampa(nt, v.outputs['Fac'], [(.25, ac[0]), (.6, ac[1]), (.85, ac[2]), (1, ac[3])])
    if ac[4]: [plata(M[q], c_) for q, c_ in (('oro', 'd5d8dc'), ('oro2', '9a9fa6'))]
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

# ---- piezas
def vacio(x=0, y=0, z=0): o = bpy.data.objects.new('v', None); S.collection.objects.link(o); o.location = (x * E, y * E, z * E); return o
def bajo(p, *os_):
    for o in os_: o.parent = p
    return p
def gira(perf, m, n=180, suave_=True):  # superficie de revolución: [(radio, z), …]
    return malla('gir', [(r * math.cos(q), r * math.sin(q), z) for r, z in perf for q in np.linspace(0, 2 * math.pi, n, endpoint=False)], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(perf) - 1) for j in range(n)], m, suave_)
def texto(t, x, y, z, tam, m, fuente='instrument', giro=0):
    c_ = bpy.data.curves.new('t', 'FONT'); c_.body = t; c_.size = tam * E; c_.align_x = c_.align_y = 'CENTER'; c_.extrude = .12 * E; c_.font = bpy.data.fonts.load(AQ3 + f'/{fuente}.ttf', check_existing=True)
    o = bpy.data.objects.new('t', c_); S.collection.objects.link(o); o.location = (x * E, y * E, z * E); o.rotation_euler = (0, 0, giro); c_.materials.append(M[m] if isinstance(m, str) else m); return o
def luzm(n, col, f): m, nt, b = mat(n, '050505', .3); b.inputs['Emission Color'].default_value = lin(col); b.inputs['Emission Strength'].default_value = f; return m, b.inputs['Emission Strength']
def cepillado(n, col, esc=(.25, 26, 1), rug=.34, var=.13):  # metal cepillado
    m, nt, b = mat(n, col, rug, 1); x = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=6, Roughness=.7); nt.links.new(coords(nt, esc), x.inputs[0]); nt.links.new(rampa(nt, x.outputs[0], [(.3, rug - var), (.7, rug + var)]).outputs[0], b.inputs['Roughness']); relieve(nt, b, x.outputs[0], .08, .01); return m
def vinilo(n='vinilo', col='0c0d10'):  # tela vinílica con grano
    m, nt, b = mat(n, col, .5); x = nodo(nt, 'ShaderNodeTexVoronoi', Scale=1.0); nt.links.new(coords(nt, (34, 34, 34)), x.inputs['Vector']); relieve(nt, b, x.outputs['Distance'], .5, .02); return m
def perilla(x, y, r, z=2.5):  # perilla con aro metálico y raya; girarla con .rotation_euler.z
    p = vacio(x, y, 0); k = 144; pts = [(r * (1 + .03 * math.copysign(abs(math.cos(24 * q)) ** .5, math.cos(24 * q))) * math.cos(q), r * (1 + .03 * math.copysign(abs(math.cos(24 * q)) ** .5, math.cos(24 * q))) * math.sin(q)) for q in np.linspace(0, 2 * math.pi, k, endpoint=False)]
    return bajo(p, cil(0, 0, z + 1.6, r * 1.28, 3.2, 'negro', b=1), placa('pe', pts, z + 3, z + r * .95, 'negro', .7), cil(0, 0, z + r * .95 + .3, r * .8, 1.2, 'oro2', b=.4), placa('ra', [(-1.1, r * .2), (1.1, r * .2), (1.1, r * 1.22), (-1.1, r * 1.22)], z + 3, z + r * .95 + 1.5, 'crema', .2))
giro_v = lambda v: math.radians(150 - 30 * v)  # valor 0-10 de una perilla
def pua(inclina=.25):
    p = vacio(); o = placa('pua', suave([(0, -17), (8, -6), (14.5, 9), (11, 15), (0, 17), (-11, 15), (-14.5, 9), (-8, -6)], 10), -.55, .55, 'carey', .4); o.rotation_euler = (math.pi / 2 + inclina, 0, 0); return bajo(p, o)
def golpe(t, H, amp=3., yp=100, fr=26, cae=2.6):  # cuerdas castigadas en cada tiempo de H, una atrás de otra; ida y vuelta
    for i, o in enumerate(CU):
        d = 0
        for n, h in enumerate(H):
            s = t - h - .016 * (i if n % 2 == 0 else 5 - i)
            if s > 0: d += (1 if n % 2 == 0 else -1) * amp * (1.15 - i * .07) * math.exp(-s * cae) * math.cos(s * (fr + 3.1 * i)) * min(1, s * 40)
        for p, q in zip(o.data.splines[0].points, BASE[i]):
            y = q.y / E
            if 0 < y < 645: p.co.x = q.x + E * d * math.sin(math.pi * (y / 645) ** .5)
def pasa_pua(P, t, H, yp=100, z=25, dx=44, dur=.11):  # la púa cruza las cuerdas en cada golpe
    x = -dx
    for n, h in enumerate(H): u = min(1, max(0, (t - h + .012) / dur)); x += (2 * dx * u) * (1 if n % 2 == 0 else -1)
    P.location = (x * E, yp * E, (z + .02 * x * x * .35) * E); P.rotation_euler = (0, -.012 * x, 0)
def salta(L, t, H, caja, vmax=170, g=150):  # polvo que salta con cada golpe
    random.seed(21)
    for i, (o, p, f) in enumerate(L):
        h = H[i % len(H)]; s = t - h; x, y, z = (random.uniform(*c_) for c_ in caja); vz = random.uniform(.25, 1) * vmax; an_ = random.uniform(0, 6.28); v = random.uniform(5, 55); vida = random.uniform(.7, 1.9); o.hide_render = s < 0 or s > vida
        if not o.hide_render: e = (1 - math.exp(-s * 2.2)) / 2.2; o.location = Vector((x + math.cos(an_) * v * e, y + math.sin(an_) * v * e, z + vz * e - g * .35 * s * s)) * E
sacude = lambda t, H, a=3.: sum(a * math.exp(-(t - h) * 9) * math.sin((t - h) * 62) for h in H if t >= h)
destello = lambda t, H, c_=5.: sum(math.exp(-(t - h) * c_) for h in H if t >= h)

def ampli(nombres=('VOLUMEN', 'GRAVES', 'GANANCIA', 'AGUDOS', 'ECO'), valores=(6, 4, 3, 5, 2)):  # panel de un ampli visto de frente; devuelve (perillas, brillo de la lámpara)
    v = vinilo(); placa('caja', [(-420, -52), (420, -52), (420, 330), (-420, 330)], -90, -2, v, 6); placa('panel', [(-335, -46), (335, -46), (335, 58), (-335, 58)], -2, 2.5, cepillado('panel', '22252b'), 1.2)
    m, nt, b = mat('tela', '15130f', .8); ws = []
    for i, q in enumerate(((95, .001, 1), (.001, 95, 1))): w_ = nodo(nt, 'ShaderNodeTexWave', Scale=1.0, wave_profile='SIN'); w_.bands_direction = 'XY'[i]; nt.links.new(coords(nt, (12, 12, 1)), w_.inputs[0]); ws.append(w_)
    x = mezcla(nt, 'MULTIPLY', 1, ws[0].outputs[0], ws[1].outputs[0]); nt.links.new(rampa(nt, x, [(.15, '0a0908'), (.6, '4a4335')]).outputs[0], b.inputs['Base Color']); relieve(nt, b, x, .5, .03)
    placa('tela', [(-400, -520), (400, -520), (400, -66), (-400, -66)], -40, -14, m, 1); tubo([(-420, -60, 0), (420, -60, 0)], 5, 'crema'); tubo([(-335, 64, 1), (335, 64, 1)], 2, 'oro2')
    K = []
    for i, (n, va) in enumerate(zip(nombres, valores)):
        x = -215 + 100 * i; p = perilla(x, 8, 19); p.rotation_euler = (0, 0, giro_v(va)); K.append(p); texto(n, x, -36, 2.7, 8.5, 'crema')
        for q in range(11): a_ = giro_v(q); texto(str(q), x - 35.5 * math.sin(a_), 8 + 35.5 * math.cos(a_), 2.7, 7.2, 'crema')
    jm, jb = luzm('joya', 'ff3a12', 1.); cil(270, 8, 4, 15, 8, 'oro', b=2); gira([(11, 7), (10, 12), (7, 15.5), (3, 17.2), (.01, 17.6)], jm, 8, False).location = (270 * E, 8 * E, 0)
    cil(-292, 8, 3.5, 15, 5, 'oro', n=6, b=1); cil(-292, 8, 14, 9.5, 26, 'oro2', b=1.5); cil(-292, 8, 46, 11, 44, 'negro', b=3); tubo([(-292, 8, 60), (-294, 4, 110), (-310, -40, 150), (-350, -140, 150), (-400, -300, 110), (-420, -520, 60)], 5.5, 'negro')
    return K, jb

def parlante():  # devuelve mueve(d): empuja el cono d mm
    P = vacio(); m, nt, b = mat('papel', '1b1713', .72); x = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=9, Roughness=.75); nt.links.new(coords(nt, (9, 9, 9)), x.inputs[0]); nt.links.new(rampa(nt, x.outputs[0], [(.3, '0c0a08'), (.7, '2e2720')]).outputs[0], b.inputs['Base Color']); relieve(nt, b, x.outputs[0], .35, .02)
    zc_ = lambda r: -50 * ((118 - r) / 82) ** .88 if r < 118 else 0; bajo(P, gira([(r, zc_(r) + .8 * math.sin(r * 1.15) * (1 if 46 < r < 112 else 0)) for r in np.linspace(118, 36, 150)], m), gira([(37, -49.5), (36.5, -46), (33, -40), (26, -34.5), (17, -31), (8, -29.3), (.01, -28.9)], mat('tapita', '0b0b0c', .35, capa=.4, capar=.2)[0]))
    pf = [(r, 5.5 * abs(math.sin((r - 118) / 20 * math.pi * 2)) ** .8) for r in np.linspace(117.5, 138, 60)]; su = gira(pf, mat('goma', '0a0a0b', .5)[0]); zb = np.array([q.co.z for q in su.data.vertices]); rr = np.array([math.hypot(q.co.x, q.co.y) / E for q in su.data.vertices])
    gira([(136, -8), (136.5, 5), (138, 6.5), (158, 6.5), (160, 5), (161, -4)], cepillado('aro', '6d7178', (4, 4, 4), .36)); gira([(159, -3), (760, -3)], vinilo(), 90)
    for q in range(8): a_ = q * math.pi / 4 + .2; cil(149 * math.cos(a_), 149 * math.sin(a_), 8, 6.2, 5, 'oro', b=1); cil(149 * math.cos(a_), 149 * math.sin(a_), 10.4, 3.2, .8, 'negro', n=6, b=0)
    def mueve(d):
        P.location.z = d * E
        for q, z, r in zip(su.data.vertices, zb, rr): q.co.z = z + d * E * max(0, (138 - r) / 20.5)
    return mueve

def grabador():  # grabador de cinta visto de arriba; devuelve (carretes, agujas, brillo de REC)
    placa('mesa', [(-420, -420), (420, -420), (420, 330), (-420, 330)], -60, 0, cepillado('chapa', '2a2c31', (.2, 18, 1), .38), 6); al = cepillado('aluminio', 'c4c7cb', (22, 22, 22), .27, .03); cinta = mat('cinta', '2a140a', .22, spec=.7)[0]; RD = []
    for x, rp in ((-152, 104), (152, 72)):
        p = vacio(x, 120, 0); cu = bpy.data.curves.new('ala', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = .6 * E; cu.bevel_depth = .3 * E; cu.bevel_resolution = 2
        arco = lambda r, a0, a1, k: [(r * math.cos(q), r * math.sin(q)) for q in np.linspace(a0, a1, k)]; bordes = [arco(124, 0, 2 * math.pi, 181)[:-1], arco(20, 0, 2 * math.pi, 61)[:-1]]
        for g in range(3):  # tres ventanas con las puntas redondeadas
            g0 = g * 2 * math.pi / 3; h = math.pi / 3; e = lambda r, k: h - math.radians(17) - 5 / r - k / r
            ri, ro, c_ = 40, 103, 7; V = [(ri + c_, -e(ri, 0)), *[(ro - c_ + c_ * math.sin(q), -e(ro, 0) + (c_ - c_ * math.cos(q)) / ro) for q in np.linspace(0, math.pi / 2, 6)], *[(ro, q) for q in np.linspace(-e(ro, c_), e(ro, c_), 30)], *[(ro - c_ + c_ * math.cos(q), e(ro, 0) - (c_ - c_ * math.sin(q)) / ro) for q in np.linspace(0, math.pi / 2, 6)], (ri + c_, e(ri, 0)), *[(ri, q) for q in np.linspace(e(ri, c_), -e(ri, c_), 14)]]
            bordes.append([(r * math.cos(g0 + q), r * math.sin(g0 + q)) for r, q in V])
        for B_ in bordes:
            sp = cu.splines.new('POLY'); sp.points.add(len(B_) - 1); sp.use_cyclic_u = True
            for q, (a_, b_) in zip(sp.points, B_): q.co = (a_ * E, b_ * E, 0, 1)
        cu.materials.append(al); t_ = bpy.data.objects.new('ala', cu); S.collection.objects.link(t_); t_.location.z = 19 * E
        su = gira([(rp, 6), (rp, 17), *[(r, 17 + .12 * math.sin(r * 3)) for r in np.linspace(rp - .5, 20, 90)]], cinta)
        bajo(p, t_, su, gira([(.01, 4), (124, 4), (124, 5.4), (.01, 5.4)], al), cil(0, 0, 22, 21, 10, 'negro', b=2), cil(0, 0, 29, 12, 6, al, b=1.5), *[cil(16 * math.cos(q), 16 * math.sin(q), 28, 2.6, 3, al, b=.6) for q in (0, 2.094, 4.189)]); RD.append(p)
    cam_ = [(-152 - 104 * .98, 120 - 104 * .2), (-236, -62), (-228, -72), (-70, -108), (0, -112), (70, -108), (228, -72), (236, -62), (152 + 72 * .98, 120 - 72 * .2)]
    malla('tira', [(x, y, z) for x, y in cam_ for z in (6.5, 16.5)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(cam_) - 1)], cinta, False)
    for x, y in ((-227, -62), (227, -62)): cil(x, y, 11, 9, 22, al, b=1.5); cil(x, y, 23, 12, 2.5, al, b=.8)
    placa('cabezal', [(-92, -170), (92, -170), (92, -112), (60, -106), (-60, -106), (-92, -112)], 0, 5, 'negro', 1); placa('cabeza', suave([(-34, -160), (34, -160), (36, -122), (16, -110), (0, -109), (-16, -110), (-36, -122)], 6), 5, 24, al, 1.5); [cil(x, -124, 13, 7, 20, al, b=1.5) for x in (-66, 66)]
    cara, _ = luzm('cara_vu', 'ffd79a', .62); AG = []
    for x in (-150, 150):
        placa('marco', [(x - 88, -330), (x + 88, -330), (x + 88, -212), (x - 88, -212)], 0, 9, 'negro', 3); placa('esfera', [(x - 78, -318), (x + 78, -318), (x + 78, -222), (x - 78, -222)], 8.6, 9.4, cara, .2); T = mat('tinta', '120a05', .8)[0]; rj = mat('tintar', 'a01208', .7)[0]
        ar = lambda a0, a1, r: [(x + r * math.sin(q), -326 + r * math.cos(q), 9.7) for q in np.linspace(math.radians(a0), math.radians(a1), 24)]
        tubo(ar(-44, 18, 78), .7, T); tubo(ar(19, 44, 78), 1.5, rj)
        for q, s_ in ((-44, '20'), (-28, '10'), (-12, '7'), (3, '3'), (18, '0'), (32, '2'), (44, '3')): a_ = math.radians(q); texto(s_, x + 88 * math.sin(a_), -326 + 88 * math.cos(a_), 9.6, 9, T if q <= 18 else rj, giro=-a_)
        texto('VU', x, -290, 9.6, 15, T); p = vacio(x, -326, 0); bajo(p, placa('aguja', [(-.55, 0), (.55, 0), (.25, 84), (-.25, 84)], 11, 11.6, T, 0)); placa('base', [(x - 78, -318), (x + 78, -318), (x + 78, -304), (x - 78, -304)], 9.4, 13, 'negro', 1); AG.append(p)
    rm, rb = luzm('rec', 'ff1004', 2); cil(0, -262, 3, 17, 6, 'oro2', b=1.5); gira([(12, 5), (11.4, 10), (8, 14), (3.5, 16), (.01, 16.4)], rm).location = (0, -262 * E, 0); texto('REC', 0, -294, .4, 15, 'crema')
    return RD, AG, rb
aguja = lambda p, db: setattr(p, 'rotation_euler', (0, 0, -math.radians(-44 + 88 * min(1.03, max(0, db)))))  # 0 a 1

def filma(sal, toma, de, a, paso):
    os.makedirs(sal, exist_ok=True); ajustes(1080, 1920)
    for n in range(de, a + 1, paso):
        q = f'{sal}/{toma}_{n:03}.png'
        if os.path.exists(q): continue
        globals()['cuadro_' + toma](n / 30); S.render.filepath = q; bpy.ops.render.render(write_still=True); print('LISTO', q, flush=True)
