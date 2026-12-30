"""Guitarra acústica realista para la página (Blender Cycles). Medidas en mm (E pasa a unidades): puente en y=0, cejuela en y=645, tapa mirando a +z.
Uso: python3 guitarra.py SALIDA prueba 0 60 120      (cuadros sueltos)   |   VERT=1 vertical   |   ESC=50 % del tamaño   |   MUE=muestras
     python3 guitarra.py SALIDA peli DESDE HASTA     (la película, un cuadro sí y uno no; lo hecho se saltea)       |   python3 guitarra.py SALIDA placa   (diapasón de frente, sin cuerdas)"""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector, Matrix
import numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); E = .01; N = 240
VERT = os.environ.get('VERT') == '1'; ESC = int(os.environ.get('ESC', 100)); MUE = int(os.environ.get('MUE', 40))
bpy.ops.wm.read_factory_settings(use_empty=True)
C = bpy.context; S = C.scene
lin = lambda h: tuple((lambda x: x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (1,)

def mat(n, color='808080', rug=.4, metal=0, capa=0, capar=.03, spec=.5, **k):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    for a, v in {'Base Color': lin(color), 'Roughness': rug, 'Metallic': metal, 'Coat Weight': capa, 'Coat Roughness': capar, 'Specular IOR Level': spec, **k}.items(): b.inputs[a].default_value = v
    return m, m.node_tree, b
def nodo(nt, t, **k):
    n = nt.nodes.new(t)
    for a, v in k.items():
        if a in n.inputs: n.inputs[a].default_value = v
        else: setattr(n, a, v)
    return n
def rampa(nt, ent, pares):
    r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) < len(pares): e.new(.5)
    for x, (p, c) in zip(e, pares): x.position = p; x.color = lin(c) if isinstance(c, str) else (c, c, c, 1)
    nt.links.new(ent, r.inputs[0]); return r
def coords(nt, esc, cual='Object'):
    t = nodo(nt, 'ShaderNodeTexCoord'); m = nodo(nt, 'ShaderNodeMapping'); m.inputs['Scale'].default_value = esc
    nt.links.new(t.outputs[cual], m.inputs[0]); return m.outputs[0]
def mezcla(nt, modo, f, a, b):
    m = nodo(nt, 'ShaderNodeMix', data_type='RGBA', blend_type=modo)
    for s, v in ((m.inputs[0], f), (m.inputs[6], a), (m.inputs[7], b)):
        if hasattr(v, 'is_output'): nt.links.new(v, s)
        else: s.default_value = v
    return m.outputs[2]
def relieve(nt, b, h, f, d=.01):
    u = nodo(nt, 'ShaderNodeBump', Strength=f, Distance=d); nt.links.new(h, u.inputs['Height']); nt.links.new(u.outputs[0], b.inputs['Normal'])

# ---- materiales
def tapa_mat():  # pino abeto con sombreado (sunburst) y laca
    m, nt, b = mat('tapa', rug=.32, capa=1, capar=.025)
    v = nodo(nt, 'ShaderNodeAttribute', attribute_name='borde')
    ru = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=5); nt.links.new(coords(nt, (2, .5, 1)), ru.inputs[0])
    s = nodo(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD'); nt.links.new(ru.outputs[0], s.inputs[0]); s.inputs[1].default_value = .09; nt.links.new(v.outputs['Fac'], s.inputs[2])
    sol = rampa(nt, s.outputs[0], [(.30, 'e08a2a'), (.55, 'c85f14'), (.76, '8a2a08'), (.92, '2c0903'), (1, '0b0301')])
    fi = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=4, Roughness=.65); nt.links.new(coords(nt, (70, .7, 1)), fi.inputs[0])
    ve = rampa(nt, fi.outputs[0], [(.38, .42), (.52, .95), (.68, 1.0)])
    nt.links.new(mezcla(nt, 'MULTIPLY', .85, sol.outputs[0], ve.outputs[0]), b.inputs['Base Color']); relieve(nt, b, fi.outputs[0], .05); return m
def madera(n, a, c, esc, rug=.4, capa=0, bump=.15):
    m, nt, b = mat(n, rug=rug, capa=capa, capar=.05)
    x = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=7, Roughness=.68, Distortion=.6); nt.links.new(coords(nt, esc), x.inputs[0])
    nt.links.new(rampa(nt, x.outputs[0], [(.3, a), (.5, c), (.62, a), (.75, c)]).outputs[0], b.inputs['Base Color']); relieve(nt, b, x.outputs[0], bump); return m
def nacar(n, cols, esc=4, rug=.16):
    m, nt, b = mat(n, rug=rug, capa=1, capar=.02, metal=.25)
    x = nodo(nt, 'ShaderNodeTexNoise', Scale=esc, Detail=4, Distortion=3.5); nt.links.new(coords(nt, (1, 1, 1)), x.inputs[0])
    y = nodo(nt, 'ShaderNodeLayerWeight', Blend=.4); z = nodo(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD'); nt.links.new(y.outputs[1], z.inputs[0]); z.inputs[1].default_value = .35; nt.links.new(x.outputs[0], z.inputs[2])
    nt.links.new(rampa(nt, z.outputs[0], cols).outputs[0], b.inputs['Base Color']); return m
M = {'tapa': tapa_mat(), 'aros': madera('aros', '1a0804', '4a190a', (3, 1.2, 9), .3, 1, .04), 'palo': madera('palo', '100704', '37190d', (22, 1.1, 9), .42, .12, .1),
     'mango': madera('mango', '2a0f07', '5a2410', (9, .7, 9), .35, .8, .05), 'ebano': mat('ebano', '0a0706', .16, capa=1, capar=.02)[0],
     'hueso': mat('hueso', 'eadfc4', .32, capa=.4)[0], 'crema': mat('crema', 'd9c39a', .3, capa=.7)[0], 'negro': mat('negro', '080606', .25, capa=.5)[0],
     'traste': mat('traste', 'e8e2d6', .2, 1)[0], 'oro': mat('oro', 'd9a441', .17, 1)[0], 'oro2': mat('oro2', 'd9a441', .42, 1)[0], 'lisa': mat('lisa', 'e6e3dc', .16, 1)[0],
     'nacar': nacar('nacar', [(.35, 'f4ead9'), (.5, 'c9e0d6'), (.6, 'f0d3d8'), (.75, 'fff6e6')], 1.6),
     'abalone': nacar('abalone', [(.3, '0b3a45'), (.45, '2aa394'), (.55, '7ad0b0'), (.65, '7a4c9a'), (.8, 'e8a0a8')], 7)}
def carey():
    m, nt, b = mat('carey', rug=.15, capa=1, capar=.02)
    x = nodo(nt, 'ShaderNodeTexNoise', Scale=2.2, Detail=3, Distortion=1.5); nt.links.new(coords(nt, (1, 1, 1)), x.inputs[0])
    nt.links.new(rampa(nt, x.outputs[0], [(.35, '0a0302'), (.5, '3a0d04'), (.62, 'a0400c'), (.7, '260803')]).outputs[0], b.inputs['Base Color']); return m
M['carey'] = carey()
def entorchada():  # cuerda de bronce con el hilo enrollado
    m, nt, b = mat('entorchada', 'c98d4e', .26, 1)
    w = nodo(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='Y', Scale=1.0); nt.links.new(coords(nt, (0, 55, 0)), w.inputs[0]); relieve(nt, b, w.outputs[1], .75, .004)
    nt.links.new(rampa(nt, w.outputs[1], [(.1, '4a2a10'), (.55, 'd69a56')]).outputs[0], b.inputs['Base Color']); return m
M['entorchada'] = entorchada()

# ---- piezas
def pon(o, m, suave=True):
    if o.name not in S.collection.objects: S.collection.objects.link(o)
    o.data.materials.append(M[m] if isinstance(m, str) else m)
    if suave and hasattr(o.data, 'polygons'): o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    return o
def malla(n, v, f, m, suave=True):
    d = bpy.data.meshes.new(n); d.from_pydata([tuple(x * E for x in p) for p in v], [], f); d.update(); return pon(bpy.data.objects.new(n, d), m, suave)
def bisel(o, w, s=3):
    b = o.modifiers.new('b', 'BEVEL'); b.width = w * E; b.segments = s; b.limit_method = 'ANGLE'; b.angle_limit = .7; b.harden_normals = False; return o
def placa(n, pts, z0, z1, m, b=.4):  # contorno plano con espesor
    k = len(pts); v = [(x, y, z0) for x, y in pts] + [(x, y, z1) for x, y in pts]
    o = malla(n, v, [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, (i + 1) % k + k, i + k) for i in range(k)], m, False); return bisel(o, b) if b else o
def cil(x, y, z, r, h, m, eje='z', n=48, b=.3, r2=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r * E, radius2=(r2 if r2 is not None else r) * E, depth=h * E)
    d = bpy.data.meshes.new('cil'); bm.to_mesh(d); o = pon(bpy.data.objects.new('cil', d), m); o.location = (x * E, y * E, z * E)
    if eje != 'z': o.rotation_euler = (math.pi / 2, 0, 0) if eje == 'y' else (0, math.pi / 2, 0)
    for q in d.polygons: q.use_smooth = len(q.vertices) == 4
    if b: bisel(o, b); o.modifiers.new('n', 'WEIGHTED_NORMAL').keep_sharp = True
    return o
def tubo(pts, r, m, cerrada=False, res=6):
    c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r * E; c.bevel_resolution = res; s = c.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = cerrada; s.use_smooth = True
    for q, p in zip(s.points, pts): q.co = (p[0] * E, p[1] * E, p[2] * E, 1)
    return pon(bpy.data.objects.new('t', c), m)
def anillo(cx, cy, r0, r1, z, m, n=160):
    a = [2 * math.pi * i / n for i in range(n)]
    return malla('anillo', [(cx + r * math.cos(t), cy + r * math.sin(t), z) for r in (r0, r1) for t in a], [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], m)

# contorno del cuerpo: curva cerrada suave
D = [(0, -203), (80, -196), (150, -166), (190, -112), (201, -58), (188, -4), (160, 44), (141, 84), (136, 108), (140, 142), (145, 182), (138, 226), (112, 262), (68, 282), (28, 287), (0, 287)]
def suave(P, n):  # catmull-rom cerrada
    P = np.array(P, float); k = len(P); s = []
    for i in range(k):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % k], P[(i + 2) % k]
        for t in np.linspace(0, 1, n, endpoint=False): s.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(s)
CONT = suave(D + [(-x, y) for x, y in D[1:-1]][::-1], 12); K = len(CONT); BOCA = (0, 150); RB = 50; PROF = 108
def tapa():
    ctr = np.array([0, 40.]); R = [i / 44 for i in range(1, 45)]; v = [(0, 40, 0)]; bo = [0]
    for r in R:
        for p in CONT:
            q = ctr + (p - ctr) * r; v.append((q[0], q[1], 0)); bo.append(r)
    f = [(0, 1 + i, 1 + (i + 1) % K) for i in range(K)] + [(1 + a * K + i, 1 + (a + 1) * K + i, 1 + (a + 1) * K + (i + 1) % K, 1 + a * K + (i + 1) % K) for a in range(43) for i in range(K)]
    o = malla('tapa', v, f, 'tapa'); at = o.data.attributes.new('borde', 'FLOAT', 'POINT'); at.data.foreach_set('value', bo)
    s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = 3 * E; s.offset = -1
    c = cil(*BOCA, 0, RB, 30, 'crema', n=128, b=0); c.hide_render = True; x = o.modifiers.new('x', 'BOOLEAN'); x.object = c; x.operation = 'DIFFERENCE'; x.solver = 'EXACT'
tapa()
malla('aros', [(x, y, z) for z in (-1, -PROF) for x, y in CONT], [(i, i + K, (i + 1) % K + K, (i + 1) % K) for i in range(K)], 'aros')
malla('fondo', [(x, y, -PROF) for x, y in CONT], [tuple(range(K))[::-1]], 'aros')
for z in (-1.6, -PROF + 1.6): tubo([(x * 1.0015, y, z) for x, y in CONT], 2.6, 'crema', True)
for esc, r in ((.975, .55), (.962, .35)): tubo([(x * esc, 40 + (y - 40) * esc, .02) for x, y in CONT], r, 'negro' if r > .5 else 'crema', True, 3)
for a, b, m in ((50, 51.4, 'crema'), (51.4, 52.6, 'negro'), (55, 56, 'crema'), (56, 63, 'abalone'), (63, 64, 'crema'), (64, 65.2, 'negro'), (68, 69, 'crema')): anillo(*BOCA, a, b, .12, m)
tubo([(BOCA[0] + 50 * math.cos(t), BOCA[1] + 50 * math.sin(t), -.6) for t in np.linspace(0, 2 * math.pi, 128, endpoint=False)], .8, 'crema', True)
# golpeador de carey
G = suave([(30, 196), (56, 178), (68, 150), (66, 118), (84, 78), (104, 40), (92, 20), (66, 34), (44, 72), (40, 104)], 10)
G = np.array([p if math.hypot(*(p - np.array(BOCA))) > 70.5 else np.array(BOCA) + (p - np.array(BOCA)) / math.hypot(*(p - np.array(BOCA))) * 70.5 for p in G]); placa('golpe', G, 0, 1.4, 'carey', .5)

# diapasón, trastes y mango
TR = lambda n: 645 * 2 ** (-n / 12); AN = lambda y: 43 + (645 - y) * (56 - 43) / 358; FIN = 203; ZD = 7.2
v, f, Q = [], [], 24
for y in np.linspace(FIN, 645, 40):
    w = AN(y) / 2
    v += [(w * t, y, ZD - 1.1 * t * t) for t in np.linspace(-1, 1, Q)] + [(w, y, .2), (-w, y, .2)]
q = Q + 2; f = [(a * q + i, a * q + (i + 1) % q, (a + 1) * q + (i + 1) % q, (a + 1) * q + i) for a in range(39) for i in range(q)] + [tuple(range(q))[::-1], tuple(range(39 * q, 40 * q))]
dia = malla('diapason', v, f, 'palo', False); bisel(dia, .5, 2)
for s in (-1, 1): tubo([(s * (AN(y) / 2 + .1), y, ZD - 2.6) for y in np.linspace(FIN, 645, 20)], 1.0, 'crema')
for n in range(1, 21):
    y = TR(n); w = AN(y) / 2 + .2
    if y > FIN + 3: tubo([(w * t, y, ZD - 1.1 * t * t + .25) for t in np.linspace(-1, 1, 15)], 1.15, 'traste')
for n in (3, 5, 7, 9, 12, 15, 17):
    y = (TR(n) + TR(n - 1)) / 2; L = (TR(n - 1) - TR(n)) * .3
    for x in ((-10.5, 10.5) if n == 12 else (0,)):
        k = 7 if n != 12 else 5; r = [(x + k * math.sin(t) * (1 if i % 2 == 0 else .42), y + min(L, 11 if n != 12 else 8) * math.cos(t) * (1 if i % 2 == 0 else .42)) for i, t in enumerate(np.linspace(0, 2 * math.pi, 8, endpoint=False))]
        placa('marca', r, ZD - 1, ZD + .06, 'nacar', 0)
ny = np.linspace(262, 650, 30); v = []; f = []
for y in ny:
    k = max(0, (300 - y) / 38); w = AN(y) / 2; h = 14 + (650 - y) / 60 + k ** 2 * 80
    v += [(w * math.cos(t), y, .4 - h * abs(math.sin(t)) ** .85) for t in np.linspace(0, math.pi, 30)]
f = [(a * 30 + i, a * 30 + i + 1, (a + 1) * 30 + i + 1, (a + 1) * 30 + i) for a in range(29) for i in range(29)]; malla('mango', v, f, 'mango')
bisel(malla('cejuela', [(x * 21.8, 645 + dy, z) for dy, zz in ((0, 9.4), (5.5, 8.2)) for x, z in ((-1, 0), (1, 0), (1, zz), (-1, zz))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (2, 6, 7, 3), (1, 5, 6, 2), (3, 7, 4, 0)], 'hueso', False), .8)
# pala inclinada, con el nombre en nácar
PA = bpy.data.objects.new('pala', None); S.collection.objects.link(PA); PA.location = (0, 650 * E, 3 * E); PA.rotation_euler = (-math.radians(13), 0, 0)
hij = lambda o: (setattr(o, 'parent', PA), o)[1]
H = suave([(-22, -2), (0, -2), (22, -2), (29, 18), (35, 60), (39, 130), (40, 172), (30, 184), (14, 178), (0, 190), (-14, 178), (-30, 184), (-40, 172), (-39, 130), (-35, 60), (-29, 18)], 10)
hij(placa('pala', H, -14, -1.2, 'mango', .8)); hij(placa('chapa', H * np.array([.985, .992]), -1.4, .3, 'ebano', .35)); hij(tubo([(x * .955, 92 + (y - 92) * .965, .3) for x, y in H], .45, 'crema', True, 3))
F = bpy.data.fonts.load(AQ + '/gloock.ttf')
for t, y, s in (('Mundo', 160, 17), ('Guitarra', 144, 14.5)):
    c = bpy.data.curves.new(t, 'FONT'); c.body = t; c.font = F; c.size = s * E; c.align_x = 'CENTER'; c.extrude = .12 * E; o = hij(pon(bpy.data.objects.new(t, c), 'nacar')); o.location = (0, (y - 3) * E, .4 * E)
hij(placa('adorno', [(0, 134), (4, 120), (0, 98), (-4, 120)], .2, .5, 'abalone', 0))
CL = [(s * (25.5 + .05 * y), y) for s in (-1, 1) for y in (38, 76, 114)]  # clavijas: 6ª 5ª 4ª a la izquierda, 1ª 2ª 3ª a la derecha
for x, y in CL:
    s = 1 if x > 0 else -1; hij(cil(x, y, .8, 5.2, 1.6, 'oro')); hij(cil(x, y, 5, 3, 11, 'oro2', b=1)); hij(cil(s * 47, y, -8, 1.7, 26, 'oro', 'x')); hij(cil(s * 45, y, -8, 3.2, 5, 'oro', 'x'))
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=1); d = bpy.data.meshes.new('perilla'); bm.to_mesh(d); o = hij(pon(bpy.data.objects.new('perilla', d), 'oro')); o.scale = (7.5 * E, 9.5 * E, 4.2 * E); o.location = (s * 61 * E, y * E, -8 * E)
# puente, selleta y pines
B = suave([(-78, -18), (-40, -22), (0, -22), (40, -22), (78, -18), (84, -8), (76, 3), (44, 8), (0, 9), (-44, 8), (-76, 3), (-84, -8)], 8); placa('puente', B, 0, 8.2, 'ebano', 2.2)
placa('selleta', [(-38, -1.6), (38, -1.6), (38, 1.6), (-38, 1.6)], 6, 12.2, 'hueso', .7)
DIAM = [1.5, 1.2, .95, .72, .5, .4]; XP = [-26 + i * 10.4 for i in range(6)]; XC = [-17.6 + i * 7.04 for i in range(6)]
def zc(i, y): return 12.4 + (9.7 - 12.4) * y / 645
CUERDAS = []
for i in range(6):
    m = 'entorchada' if i < 4 else 'lisa'; r = DIAM[i] / 2 * 1.15; cx, cy = CL[i] if i < 3 else CL[5 - (i - 3)]
    p = PA.matrix_basis = Matrix.LocRotScale(PA.location, PA.rotation_euler, None); fin = p @ Vector(((cx + (3 if cx < 0 else -3)) * E, cy * E, 4.4 * E))
    CUERDAS.append(tubo([(XP[i], -11, 8)] + [(XP[i], -5, 10.4)] + [(XP[i] + (XC[i] - XP[i]) * t, 645 * t, zc(i, 645 * t)) for t in np.linspace(0, 1, 60)] + [(XC[i], 649, 9.3)] + [tuple(c / E for c in fin)], r, m))
    CUERDAS.append(hij(tubo([(cx + (3 + r) * math.cos(t), cy + (3 + r) * math.sin(t), 4.4 - t * r / 3.1) for t in np.linspace(0, 2 * math.pi * 3, 120)], r, m, res=4)))
    cil(XP[i], -12, 9.6, 3.2, 3.4, 'hueso', b=1.2); cil(XP[i], -12, 11.2, 1.1, .5, 'abalone', b=0)

# ---- luces de los dedos (Mi menor 9: 5ª y 1ª, traste 2)
def dedo(cu, tr):
    y = (TR(tr) + TR(tr - 1)) / 2 - 4; t = y / 645; m, nt, b = mat('dedo', 'ff6a00', .35, spec=.2); b.inputs['Emission Color'].default_value = lin('ff5a00')
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=32, radius=1); d = bpy.data.meshes.new('dedo'); bm.to_mesh(d); o = pon(bpy.data.objects.new('dedo', d), m); i = 6 - cu
    o.location = ((XP[i] + (XC[i] - XP[i]) * t) * E, y * E, (zc(i, y) + 1.6) * E); o.scale = (3.6 * E, 3.6 * E, 2.6 * E)
    for c, k in ((0, 0), (FD[0], 0), (FD[1], .55), (N, .55)): b.inputs['Emission Strength'].default_value = k; b.inputs['Emission Strength'].keyframe_insert('default_value', frame=c)
    for c, k in ((FD[0] - 1, True), (FD[0], False)): o.hide_render = k; o.keyframe_insert('hide_render', frame=c)
FD = (118, 136)

# ---- luz y aire
def area(x, y, z, ax, ay, w, col, hacia):
    l = bpy.data.lights.new('l', 'AREA'); l.shape = 'RECTANGLE'; l.size = ax * E; l.size_y = ay * E; l.energy = w; l.color = lin(col)[:3]; o = bpy.data.objects.new('l', l); S.collection.objects.link(o)
    o.location = (x * E, y * E, z * E); o.rotation_euler = (Vector(hacia) - Vector((x, y, z))).to_track_quat('-Z', 'Y').to_euler(); return o
def escena():
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.0016, .0011, .0009, 1)
    area(-620, 330, 620, 70, 1500, 230, 'ffc98a', (0, 250, 0)); area(560, 700, 260, 60, 900, 150, 'ff9440', (0, 260, 0)); area(90, -560, 330, 700, 60, 60, 'ffd9ae', (0, 60, 0)); area(300, 1250, 700, 500, 200, 150, 'fff0dc', (0, 560, 0)).visible_glossy = False; area(-120, 1700, 420, 40, 700, 70, 'ffe6c4', (0, 600, 0)); area(520, 0, -420, 300, 900, 45, '6f93c8', (0, 200, -60)); area(-60, 250, 900, 900, 26, 45, 'fff2df', (0, 250, 0))
    area(-160, 590, 420, 160, 200, 34, 'ffd2a0', (0, 590, 0)).visible_glossy = False
    m, nt, b = mat('telon', '000000', 1); g = nodo(nt, 'ShaderNodeTexGradient', gradient_type='SPHERICAL'); nt.links.new(coords(nt, (1, 1, 1)), g.inputs[0]); nt.links.new(rampa(nt, g.outputs[1], [(0, '000000'), (.5, '070201'), (.8, '2a0f04'), (1, '6b2c0a')]).outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .55
    o = malla('telon', [(-1e2, -1e2, 0), (1e2, -1e2, 0), (1e2, 1e2, 0), (-1e2, 1e2, 0)], [(0, 1, 2, 3)], m); o.scale = (30, 30, 1); o.location = (0 if VERT else 2.6, 1.5, -24)
    random.seed(4); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1); d = bpy.data.meshes.new('polvo'); bm.to_mesh(d); pm, _, pb = mat('polvo', 'ffe2b8', .6); pb.inputs['Emission Color'].default_value = lin('ffb366'); pb.inputs['Emission Strength'].default_value = .5; d.materials.append(pm)
    for _ in range(420):
        o = bpy.data.objects.new('p', d); o.scale = [random.uniform(.12, .5) * E] * 3; o.location = Vector((random.uniform(-420, 420), random.uniform(-350, 1000), random.uniform(25, 520))) * E; S.collection.objects.link(o)
# cámara: (cuadro, posición, mira, arriba, lente, foco en, f)
V3 = Vector
if VERT: TOMA = [(0, (-150, -560, 640), (6, 190, 0), (0, .8, .6), 40, (0, 100, 5), 2.8), (45, (-120, -330, 250), (4, 90, 0), (.05, .6, .8), 36, (0, 60, 10), 1.6), (82, (-42, 20, 78), (4, 190, 8), (0, .1, 1), 34, (0, 160, 10), 1.0), (125, (-34, 330, 74), (0, 560, 6), (0, .1, 1), 34, (0, 588, 10), 1.2), (150, (-12, 505, 105), (0, 612, 6), (0, .3, 1), 36, (0, 600, 10), 1.4), (188, (-34, 650, 190), (0, 765, -18), (0, .7, .7), 40, (0, 780, -20), 1.6), (240, (0, 330, 2050), (0, 335, 0), (0, 1, 0), 40, (0, 200, 0), 4)]
else: TOMA = [(0, (-330, -470, 330), (-70, 160, 10), (.25, .5, .8), 32, (0, 60, 5), 2.0), (45, (-230, -170, 150), (-10, 110, 5), (.15, .3, .9), 34, (0, 110, 10), 1.3), (82, (-70, 40, 62), (6, 200, 8), (.06, .1, 1), 30, (0, 170, 10), .9), (125, (-52, 380, 56), (-6, 560, 6), (.05, .1, 1), 30, (0, 588, 10), 1.0), (150, (-58, 520, 84), (-8, 606, 6), (.1, .3, 1), 34, (0, 600, 10), 1.2), (188, (-120, 640, 190), (-22, 755, -18), (.1, .7, .7), 38, (0, 780, -20), 1.4), (240, (-300, 60, 2050), (-390, 345, 0), (.36, .93, .1), 37, (0, 200, 0), 5)]
def camara():
    from bisect import bisect_right
    c = bpy.data.cameras.new('c'); c.sensor_fit = 'HORIZONTAL' if not VERT else 'VERTICAL'; c.sensor_width = 36; c.sensor_height = 36 if VERT else 24; c.clip_start = .01; c.shift_y = -.13 if VERT else 0; o = bpy.data.objects.new('c', c); S.collection.objects.link(o); S.camera = o; c.dof.use_dof = True
    fs = [t[0] for t in TOMA]; A = [np.array([*t[1], *t[2], *t[3], t[4], *t[5], math.log(t[6])], float) for t in TOMA]
    # hermite con pendientes suaves (monótona por componente): sin tirones ni pasarse de largo
    m = [np.zeros_like(A[0])]
    for i in range(1, len(A) - 1):
        d0 = (A[i] - A[i - 1]) / (fs[i] - fs[i - 1]); d1 = (A[i + 1] - A[i]) / (fs[i + 1] - fs[i]); m.append(np.where(d0 * d1 > 0, 2 * d0 * d1 / (d0 + d1 + 1e-12), 0))
    m.append(np.zeros_like(A[0]))
    for f in range(0, N + 1):
        i = min(bisect_right(fs, f) - 1, len(fs) - 2); h = fs[i + 1] - fs[i]; t = (f - fs[i]) / h
        p = (2 * t ** 3 - 3 * t * t + 1) * A[i] + (t ** 3 - 2 * t * t + t) * h * m[i] + (-2 * t ** 3 + 3 * t * t) * A[i + 1] + (t ** 3 - t * t) * h * m[i + 1]
        P, T, U, Fo = V3(p[0:3]) * E, V3(p[3:6]) * E, V3(p[6:9]), V3(p[10:13]) * E; z = (P - T).normalized(); x = U.cross(z).normalized(); y = z.cross(x)
        o.matrix_world = Matrix(((x.x, y.x, z.x, P.x), (x.y, y.y, z.y, P.y), (x.z, y.z, z.z, P.z), (0, 0, 0, 1))); o.rotation_mode = 'QUATERNION'
        c.lens = p[9]; c.dof.focus_distance = max(.05, (P - Fo).dot(z)); c.dof.aperture_fstop = math.exp(p[13]) * .42
        for a, q in ((o, 'location'), (o, 'rotation_quaternion'), (c, 'lens'), (c.dof, 'focus_distance'), (c.dof, 'aperture_fstop')): a.keyframe_insert(q, frame=f)

def ajustes(w, h):
    r = S.render; r.engine = 'CYCLES'; r.resolution_x = w; r.resolution_y = h; r.resolution_percentage = ESC; r.image_settings.file_format = 'PNG'; r.film_transparent = False; r.use_persistent_data = True
    c = S.cycles; c.samples = MUE; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.diffuse_bounces = 2; c.glossy_bounces = 4; c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 4
    S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .75
if __name__ == '__main__':
    sal, modo, *arg = sys.argv[1:]; os.makedirs(sal, exist_ok=True); escena(); dedo(5, 2); dedo(1, 2)
    if modo == 'placa':  # diapasón de frente, trastes 0 a 4, sin cuerdas: la página dibuja las cuerdas y las hace vibrar
        for o in CUERDAS: o.hide_render = True
        for o in list(S.objects):
            if o.name.startswith(('dedo', 'p.', 'p')) and o.data and o.data.name.startswith(('dedo', 'polvo')): bpy.data.objects.remove(o)
        bpy.data.objects['telon'].hide_render = True; ajustes(1080, 1920); c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.sensor_fit = 'VERTICAL'; c.ortho_scale = 150 * E; o = bpy.data.objects.new('c', c); o.location = (0, 588 * E, 6); S.collection.objects.link(o); S.camera = o
        S.render.filepath = f'{sal}/placa.png'; bpy.ops.render.render(write_still=True)
    else:
        camara(); ajustes(*((900, 1600) if VERT else (1600, 900)))
        cs = map(int, arg) if modo == 'prueba' else range(int(arg[0]), int(arg[1]) + 1, 2)
        for f in cs:
            q = f"{sal}/{'v' if VERT else 'h'}_{f:03}.png"
            if modo == 'peli' and os.path.exists(q): continue
            S.frame_set(f); S.render.filepath = q; bpy.ops.render.render(write_still=True); print('LISTO', f, flush=True)
