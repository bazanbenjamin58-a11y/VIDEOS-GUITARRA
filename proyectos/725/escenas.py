"""Escena del 725 (seis guitarras iguales, seis maderas atrás). python3 escenas.py SALIDA TOMA DESDE HASTA PASO   |   SUELTOS="0 90 200" python3 escenas.py SALIDA TOMA 0 0 1
Estudio de color, con luz de día: nada de primeros planos oscuros. A: la grilla de frente, el cartel y el giro · B: el fondo de la cinco · C: las antiparras y se va la luz · D: las notas, una carrera de tubos · E: la grilla de atrás, con los nombres, que vuelve a girar y empalma con A.
Medidas en mm, todo mira a +z. Cada guitarra es la misma copia (collection) más su fondo y sus aros."""
import sys, os, math
AQ = os.path.dirname(os.path.abspath(__file__)); AQ3 = os.path.join(AQ, '..', '..', 'proyectos3d', 'web'); AQP = AQ
g_ = open(AQ3 + '/guitarra.py').read().split("if __name__ == '__main__':")[0].replace("AQ = os.path.dirname(os.path.abspath(__file__))", f"AQ = {AQ3!r}")
def cambia(s, a, b): assert a in s, a; return s.replace(a, b)
g_ = cambia(g_, "[(.30, 'e08a2a'), (.55, 'c85f14'), (.76, '8a2a08'), (.92, '2c0903'), (1, '0b0301')]", "[(.30, 'f0cf98'), (.60, 'eac288'), (.85, 'dfb274'), (1, 'c99555')]")  # tapa de pino al natural
i_ = g_.index("malla('aros', [(x, y, z)"); g_ = g_[:i_] + g_[g_.index("for z in (-1.6, -PROF + 1.6)"):]                                                                     # el fondo y los aros van aparte
exec(compile(g_, 'guitarra', 'exec'))
CG = bpy.data.collections.new('acustica')
for o in list(S.collection.objects): CG.objects.link(o); S.collection.objects.unlink(o)
ACABADO = 'miel'; e_ = open(AQ3 + '/estudio.py').read().split("exec(compile(src, 'guitarra', 'exec'))\n")[1]; exec(compile(e_, 'estudio', 'exec'))
c.sensor_width = 36

# ---- maderas: coordenadas de la veta guardadas en la malla (a lo ancho, a lo largo), en espejo desde el centro
def made(n, osc, cla, lin_, nl, kl, dist, fig=None, kf=.3, poro=.35, sem=0., rug=.3):
    m, nt, b = mat(n, rug=rug, capa=1, capar=.03); L = nt.links.new
    a = nodo(nt, 'ShaderNodeAttribute', attribute_name='veta')
    def co(sx, sy, d=0.): q = nodo(nt, 'ShaderNodeMapping'); q.inputs['Scale'].default_value = (sx, sy, 1); q.inputs['Location'].default_value = (sem + d, sem * 1.7, sem * 3); L(a.outputs['Vector'], q.inputs[0]); return q.outputs[0]
    x = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=5, Roughness=.6, Distortion=.5); L(co(2.6, .32), x.inputs[0]); col = rampa(nt, x.outputs[0], [(.32, osc), (.68, cla)]).outputs[0]
    for esc_, fz, d_ in ((nl, 1., 0.), (nl * 2.7, .7, 4.), (nl * 6.5, .45, 9.)):  # dos o tres juegos de líneas, que aparecen y se pierden
        w_ = nodo(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='X', Scale=esc_, Distortion=dist * (esc_ / nl) ** .5, Detail=4); w_.inputs['Detail Scale'].default_value = .9; L(co(1, .1, d_), w_.inputs[0])
        z_ = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=3); L(co(3.2, .45, d_ + 2), z_.inputs[0]); u_ = nodo(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(rampa(nt, w_.outputs[1], [(.0, kl * fz), (.12, kl * fz * .6), (.45, 0)]).outputs[0], u_.inputs[0]); L(rampa(nt, z_.outputs[0], [(.38, .05), (.62, 1.)]).outputs[0], u_.inputs[1])
        col = mezcla(nt, 'MIX', u_.outputs[0], col, lin(lin_))
    f = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=4, Roughness=.7); L(co(85, 2.4), f.inputs[0]); col = mezcla(nt, 'MULTIPLY', poro, col, rampa(nt, f.outputs[0], [(.34, .25), (.5, .9), (.7, 1.)]).outputs[0])
    if fig == 'flama': g = nodo(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='Y', Scale=1.7, Distortion=5.5, Detail=3); g.inputs['Detail Scale'].default_value = .8; L(co(.55, 1), g.inputs[0]); s = g.outputs[1]
    elif fig == 'cinta': g = nodo(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='X', Scale=1.9, Distortion=2.2, Detail=2); L(co(1, .3, 3), g.inputs[0]); s = g.outputs[1]
    elif fig == 'humo': g = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=3, Distortion=2.5); L(co(1.5, .8, 5), g.inputs[0]); s = g.outputs[0]
    if fig: col = mezcla(nt, 'OVERLAY', kf, col, rampa(nt, s, [(.2, .12), (.5, .5), (.8, .88)]).outputs[0]); L(rampa(nt, s, [(.2, rug + .1), (.8, rug - .08)]).outputs[0], b.inputs['Roughness'])
    L(col, b.inputs['Base Color']); relieve(nt, b, f.outputs[0], .04); return m
#          nombre (renglones)                    oscuro    claro     línea     cuántas, fuerza, curva
MAD = [(['Palo santo', 'de la India'], made('india', '2b1512', '54301f', '120707', 3.4, .8, 1.4, poro=.55, sem=2.1)),
       (['Arce'],                      made('arce', 'd9ab6a', 'f0cf97', 'b98548', 3.0, .18, 2.0, 'flama', .36, .14, 5.3)),
       (['Caoba'],                     made('caoba', '6b2e18', '97502e', '4a1d0e', 3.4, .25, 2.4, 'humo', .3, .5, 8.7)),
       (['Nogal'],                     made('nogal', '49301f', '94714c', '24160d', 1.6, .7, 8., 'humo', .55, .5, 3.9)),
       (['Palo santo', 'de Río'],      made('rio', '35170c', '8a4a24', '0d0403', 1.9, 1.0, 9., 'humo', .55, .55, 11.4, .24)),
       (['Sapeli'],                    made('sapeli', '8a4222', 'b56b3c', '5e2610', 3.0, .25, 1.5, 'cinta', .32, .55, 6.6))]
NOTA = [3.7, 3.5, 3.75, 3.6, 3.7, 3.85]  # de 1 a 5, en el orden de arriba (figura 3 del estudio)

def veta(o, V): at = o.data.attributes.new('veta', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', [q * E for p in V for q in (*p, 0)])
def cuerpo(m):  # fondo apenas abombado, en dos mitades espejadas, con filete al medio, y aros
    R_ = [i / 26 for i in range(1, 27)]; ctr = np.array([0, 40.]); P = [(0, 40.)] + [tuple(ctr + (p - ctr) * r) for r in R_ for p in CONT]; h = [6.5] + [6.5 * (1 - r * r) for r in R_ for _ in CONT]
    f = [(0, 1 + (i + 1) % K, 1 + i) for i in range(K)] + [(1 + a * K + i, 1 + a * K + (i + 1) % K, 1 + (a + 1) * K + (i + 1) % K, 1 + (a + 1) * K + i) for a in range(25) for i in range(K)]
    fo = malla('fondo', [(x, y, -PROF - z) for (x, y), z in zip(P, h)], f, m); veta(fo, [(abs(x), y) for x, y in P])
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(np.vstack([CONT, CONT[:1]]), axis=0).T))]); V = [(CONT[i % K][0], CONT[i % K][1], z) for z in (-1, -PROF) for i in range(K + 1)]
    ar = malla('aros', V, [(i, i + K + 1, i + K + 2, i + 1) for i in range(K)], m); veta(ar, [(z * 1.0 + 300, s[i]) for z in (-1, -PROF) for i in range(K + 1)])
    yy = np.linspace(-200, 262, 50); hh = [6.5 * (1 - ((y - 40) / (247 if y > 40 else 243)) ** 2) for y in yy]; fi = []
    for dx, mm in ((2.1, 'crema'), (1.0, 'ebano')): fi.append(malla('filete', [(sx * dx, y, -PROF - max(z, 0) - (.35 if mm == 'crema' else .5)) for y, z in zip(yy, hh) for sx in (-1, 1)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(49)], mm))
    return [fo, ar] + fi
YC = 318; G6 = []
POS = [(x, y) for y in (660, -660) for x in (-520, 0, 520)]
for k, ((x, y), (_, m)) in enumerate(zip(POS, MAD)):
    p = vacio(x, y, 0); q = bpy.data.objects.new('gi', None); q.instance_type = 'COLLECTION'; q.instance_collection = CG; S.collection.objects.link(q)
    for o in [q] + cuerpo(m): o.parent = p; o.location = (0, -YC * E, 54 * E)
    G6.append(p)

# ---- pared, números y nombres
pm, nt_, pb = mat('pared', '35736f', .9, spec=.25); xn = nodo(nt_, 'ShaderNodeTexNoise', Scale=1.0, Detail=6, Roughness=.7); nt_.links.new(coords(nt_, (.5, .5, .5)), xn.inputs[0]); nt_.links.new(rampa(nt_, xn.outputs[0], [(.3, '2f6a67'), (.7, '3d7e79')]).outputs[0], pb.inputs['Base Color'])
xg = nodo(nt_, 'ShaderNodeTexNoise', Scale=1.0, Detail=8, Roughness=.75); nt_.links.new(coords(nt_, (9, 9, 9)), xg.inputs[0]); relieve(nt_, pb, xg.outputs[0], .1, .03); ZP = -300
malla('pared', [(-9000, -9000, ZP), (9000, -9000, ZP), (9000, 9000, ZP), (-9000, 9000, ZP)], [(0, 1, 2, 3)], pm)
_m = mat('tiza', 'f6ead6', .55); M['tiza'] = _m[0]; _m[2].inputs['Emission Color'].default_value = lin('f6ead6'); BRI = _m[2].inputs['Emission Strength']; M['ambar'] = mat('ambar', 'f5a83e', .5)[0]
def cartel(t, x, y, tam, m='tiza', fuente='gloock', alto=9, z=ZP, izq=False): o = texto(t, x, y, z + alto, tam, m, fuente); o.data.extrude = alto * E; o.data.bevel_depth = .8 * E; o.data.align_x = 'LEFT' if izq else 'CENTER'; return o
NUM = [cartel(str(k + 1), x - 262, y + 262, 168, izq=True) for k, (x, y) in enumerate(POS)]
NOM = [cartel(l, x - 260, y + 146 - 58 * i, 54, 'tiza', 'instrument', 4, izq=True) for (x, y), (ls, _) in zip(POS, MAD) for i, l in enumerate(ls)]; NZ = NOM[0].location.z
TIT_ = [cartel('Una es carísima', 0, -4, 262, alto=18)]; MAR_ = [cartel('Mundo Guitarra', 0, 0, 190, alto=12)]

# ---- antiparras de soldador
AN = vacio(0, 0, 0); gom = mat('goma', '17181a', .55)[0]; met = cepillado('latonado', 'c9a25a', (26, 26, 1), .3); vm, _, vb = mat('vidrio', '03100b', .015, capa=1, capar=.01, spec=1.)
for sx in (-1, 1):
    cu_ = [gira([(20, -62), (33, -58), (37, -40), (38, -8), (36, 0)], gom), gira([(36, 0), (43, 1), (44, 4), (44, 20), (42, 23), (35.5, 23.5), (34.5, 21), (34.5, 15)], met), gira([(.05, 19.6), (8, 19.3), (16, 18.4), (24, 16.9), (30, 15.3), (35, 13.5)], vm)]
    cu_ += [cil(44.2 * math.cos(q), 44.2 * math.sin(q), 11, 1.5, 15, met, b=.5, n=10) for q in np.linspace(0, 2 * math.pi, 44, endpoint=False)]; v_ = vacio(sx * 53, 0, 0); bajo(v_, *cu_); v_.rotation_euler = (0, sx * .2, 0); v_.parent = AN
bajo(AN, tubo([(-12, 6, 2), (-5, 11, 5), (5, 11, 5), (12, 6, 2)], 3.2, met), *[malla('correa', [(sx * (92 + 60 * u), yy_ * (1 - .1 * u), -22 - 190 * u ** 1.5) for u in np.linspace(0, 1, 24) for yy_ in (-15, 15)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(23)], gom) for sx in (-1, 1)])
# las seis guitarras que se reflejan en los vidrios: detrás de la cámara
REF = vacio(0, 0, 0); REF.rotation_euler = (0, math.pi, 0)
for x, y in POS: q = bpy.data.objects.new('gr', None); q.instance_type = 'COLLECTION'; q.instance_collection = CG; S.collection.objects.link(q); q.parent = REF; REF.location = (0, 5, 17); q.location = (x * E, (y - YC) * E, 54 * E)

# ---- notas: seis tubos de luz con escala de 1 a 5
TUB = vacio(0, 0, 0); AB, ALT = -420, 240  # altura de la nota 1 y mm por punto
TX = [-500 + 200 * k for k in range(6)]; LZ = []
for k, x in enumerate(TX):
    m_, e0 = luzm(f'tubo{k}', 'fff3dc' if k != 4 else 'ffa640', 0); o = cil(x, 0, ZP + 46, 27, 1, m_, 'z', b=0); o.data.transform(Matrix.Rotation(-math.pi / 2, 4, 'X') @ Matrix.Translation((0, 0, .5 * E))); o.location = (x * E, AB * E, (ZP + 46) * E)
    LZ.append((o, e0)); bajo(TUB, o, cil(x, AB - 14, ZP + 46, 36, 30, met, 'y', b=2), cartel(str(k + 1), x, AB - 135, 120, alto=6))
for v in range(1, 6): y = AB + (v - 1) * ALT; bajo(TUB, malla('raya', [(-610, y - 1.5, ZP + 1), (610, y - 1.5, ZP + 1), (610, y + 1.5, ZP + 1), (-610, y + 1.5, ZP + 1)], [(0, 1, 2, 3)], 'tiza'), cartel(str(v), -690, y, 62, 'tiza', 'instrument', 2))
bajo(TUB, cartel('Nota promedio, de 1 a 5', -610, AB + 4 * ALT + 75, 74, 'tiza', 'instrument', 2, izq=True))

# ---- luz
w.node_tree.nodes['Background'].inputs[0].default_value = (.62, .74, .8, 1); FDO = w.node_tree.nodes['Background'].inputs[1]
SOL = area(-2600, 3000, 3600, 260, 260, 26000, 'fff0d8', (0, 0, -200)); REL = area(2800, -400, 3000, 2600, 2600, 3200, 'd8ecf2', (0, 0, -200)); REL.visible_glossy = False
CA = area(-700, 1500, 1700, 130, 2400, 0, 'fff6e6', (0, 0, 0)); BOR = [area(sx * 1500, 300, -60, 60, 2600, 0, col, (0, 0, 0)) for sx, col in ((-1, '9fd6e6'), (1, 'ffb060'))]
LR = area(0, 1500, 760, 2600, 900, 0, 'fff0dc', (0, 500, 1700)); LR.visible_glossy = False; LRW = 9000
def luces(sol=1., rel=1.25, fdo=.2, canto=0., borde=0., ref=0.): BRI.default_value = .55 * min(1, sol + .15); SOL.data.energy = 26000 * sol; REL.data.energy = 3200 * rel; FDO.default_value = fdo; CA.data.energy = canto; LR.data.energy = LRW * ref; [setattr(b_.data, 'energy', borde) for b_ in BOR]
def ver(**k):  # qué se ve en cada toma
    for L, n in ((G6, 'g'), (NUM, 'num'), (NOM, 'nom'), (TIT_, 'tit'), (MAR_, 'mar'), ([AN], 'an'), ([REF], 'ref'), ([TUB], 'tub')):
        for o in L:
            for q in [o] + list(o.children_recursive): q.hide_render = not k.get(n, 0)
exec(open(AQP + '/montaje.py').read())
giro = lambda a: [setattr(p, 'rotation_euler', (0, q, 0)) for p, q in zip(G6, a)]
def suavisimo(x): x = min(1, max(0, x)); return x ** 3 * (10 - 15 * x + 6 * x * x)
def gira6(t, t0, dur=1.05, paso=.13): return [math.pi * suavisimo((t - t0 - paso * k) / dur) for k in (0, 1, 2, 1, 2, 3)]  # en ola, de arriba a la izquierda a abajo a la derecha
VA = 2960  # alto del cuadro en la grilla (mm)
def frente(alto, x=0, y=0, lente=70, f=9): d = alto * lente / 36; mira((x, y, d), (x, y, 0), (0, 1, 0), lente, (x, y, 0), f, 0)
def polvo_(t): pass
def cuadro_A(t):  # de frente; el cartel; el giro en ola
    ver(g=1, num=1, tit=t < T_CARTEL + .5, mar=T_CARTEL + .4 < t < T_GIRO + .2); luces(); r0 = [q + math.pi for q in gira6(t, -.62)]; r1 = gira6(t, T_GIRO); giro([a + b for a, b in zip(r0, r1)])
    k = sm(t, T_CARTEL, T_CARTEL + .45); [setattr(o, 'location', (0, .02, (ZP + 16 - 40 * k) * E)) for o in TIT_]; k = sm(t, T_CARTEL + .45, T_CARTEL + .9) * (1 - sm(t, T_GIRO - .35, T_GIRO + .1)); MAR_[0].location.z = (ZP - 24 + 36 * k) * E
    frente(VA * (1 - .05 * t / 9), 0, -150 + 30 * sm(t, 0, 9))
def cuadro_B(t):  # el fondo de la cinco, con la luz que lo recorre
    ver(g=1); giro([math.pi] * 6); u = t / DB; luces(.85, .8, .12, 950); SOL.visible_glossy = False; CA.scale = (.55, 1, 1); CA.location = ((-1500 + 2100 * u) * E, 200 * E, 1300 * E); CA.rotation_euler = (Vector((0, -800, 0)) - Vector((-1500 + 2100 * u, 200, 1300))).to_track_quat('-Z', 'Y').to_euler()
    k = sm(u) * .5 + u * .5; mira(L3((380, -1360, 640), (190, -760, 520), k), L3((20, -930, 40), (-5, -745, 40), k), (-.12 + .1 * u, 1, 0), 34, (0, -850, 60), 2.2, 0)
def cuadro_C(t):  # antiparras; se va la luz
    k = 1 - sm(t, T_NOCHE, T_NOCHE + 1.1); bpy.context.scene.cycles.light_sampling_threshold = 0; ver(an=1, ref=1); luces(.9 * k, .8 * k, .03 + .12 * k, 0, 800 * (1 - k) + 40, .3 + .7 * k); u = t / DC
    AN.rotation_euler = (-.1 + .05 * math.sin(t * .9), .34 - .5 * u, .05 * math.sin(t * .7 + 1)); AN.location = (0, .04 * math.sin(t * 1.1), 0); mira((0, 20, 660 - 90 * u), (0, 8, 0), (0, 1, 0), 52, (0, 0, 20), 2.6, 0)
def cuadro_D(t):  # las notas
    ver(tub=1); luces(.02, .09, .035); u = t / DD
    for k, (o, e0) in enumerate(LZ):
        q = sm(t, .1 + .05 * k, T_EMPATE + .1 * math.sin(k * 2.4)); v = (NOTA[k] - 1) * ALT * (q + .05 * math.sin(k * 1.9 + 5 * q) * math.sin(math.pi * q)); o.scale = (1, max(.01, v), 1); e0.default_value = 2.6 * sm(t, 0, .3) * (1 + .25 * math.exp(-max(0, t - T_EMPATE) * 3) * (t > T_EMPATE))
    frente(2750 - 200 * u, 30, -120 + 40 * u, 60, 9)
def cuadro_E(t):  # las seis maderas con nombre; al final vuelven a girar
    ver(g=1, num=1, nom=.3 < t < T_VUELVE + .3); luces(sm(t, 0, .5) * .9 + .1, 1.25, .05 + .15 * sm(t, 0, .5)); giro([math.pi + a for a in gira6(t, T_VUELVE)]); [setattr(o.location, 'z', NZ - .14 * (1 - sm(t, .35 + .06 * i, .8 + .06 * i) * (1 - sm(t, T_VUELVE - .15, T_VUELVE + .25)))) for i, o in enumerate(NOM)]; frente(VA * (.955 + .045 * sm(t, 0, DE)), 0, -130 - 20 * sm(t, 0, DE))
if __name__ == '__main__':
    sal, toma = sys.argv[1:3]
    if os.environ.get('SUELTOS'):
        os.makedirs(sal, exist_ok=True); ajustes(1080, 1920)
        for s_ in os.environ['SUELTOS'].split(): globals()['cuadro_' + toma](int(s_) / 30); S.render.filepath = f'{sal}/{toma}_{int(s_):03}.png'; bpy.ops.render.render(write_still=True)
    else: filma(sal, toma, *map(int, sys.argv[3:6]))
