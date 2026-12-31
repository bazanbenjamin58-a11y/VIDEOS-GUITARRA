"""Escena del 724 (la guitarra escondida en la radio): un solo plano secuencia. python3 escenas.py SALIDA P DESDE HASTA PASO   |   SUELTOS="0 90 200" python3 escenas.py SALIDA P 0 0 1
Dial → tela → adentro (guitarra en miniatura entre válvulas) → pieza de noche con lluvia → la silla con la guitarra (se prende la lámpara) → vuelta al dial (empalma con el principio). Medidas en mm; la pieza tiene z para arriba, la radio se arma mirando a +z y se para con un vacío."""
import sys, os, math
AQ = os.path.dirname(os.path.abspath(__file__)); AQ3 = os.path.join(AQ, '..', '..', 'proyectos3d', 'web'); sal, toma, de, a, paso = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6])
g_ = open(AQ3 + '/guitarra.py').read().split("if __name__ == '__main__':")[0].replace("AQ = os.path.dirname(os.path.abspath(__file__))", f"AQ = {AQ3!r}"); exec(compile(g_, 'guitarra', 'exec'))
CG = bpy.data.collections.new('acustica')
for o in list(S.collection.objects): CG.objects.link(o); S.collection.objects.unlink(o)
CU = [CUERDAS[i] for i in range(0, 12, 2)]; BASE = [[p.co.copy() for p in o.data.splines[0].points] for o in CU]
ACABADO = 'miel'; e_ = open(AQ3 + '/estudio.py').read().split("exec(compile(src, 'guitarra', 'exec'))\n")[1]; exec(compile(e_, 'estudio', 'exec'))
def guitarra_en(x, y, z, esc, giro, inclina, padre=None):  # copia de la acústica
    o = bpy.data.objects.new('gi', None); o.instance_type = 'COLLECTION'; o.instance_collection = CG; S.collection.objects.link(o); o.location = (x * E, y * E, z * E); o.scale = [esc] * 3; o.rotation_euler = (inclina, 0, giro); o.parent = padre; return o
def caja(x0, x1, y0, y1, z0, z1, m, b=2, d=(0, 0, 0)):  # d corre la veta para que no se repita
    v = [(x - d[0], y - d[1], z - d[2]) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]; o = malla('caja', v, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], m, False); o.location = Vector(d) * E; return bisel(o, b) if b else o
def vidrio(n, col='ffffff', brillo=.09):  # vidrio barato: transparente con reflejo
    m = bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); t = nodo(nt, 'ShaderNodeBsdfTransparent', Color=lin(col)); g = nodo(nt, 'ShaderNodeBsdfGlossy', Roughness=.03); l = nodo(nt, 'ShaderNodeLayerWeight', Blend=.25); k = nodo(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD'); k.inputs[1].default_value = .6; k.inputs[2].default_value = brillo; nt.links.new(l.outputs[1], k.inputs[0])
    x = nodo(nt, 'ShaderNodeMixShader'); nt.links.new(k.outputs[0], x.inputs[0]); nt.links.new(t.outputs[0], x.inputs[1]); nt.links.new(g.outputs[0], x.inputs[2]); s = nodo(nt, 'ShaderNodeOutputMaterial'); nt.links.new(x.outputs[0], s.inputs[0]); return m
R = random.Random(5)

# ---- radio (mira a +z, y para arriba)
RAD = vacio(-500, 330, 628); RAD.rotation_euler = (math.pi / 2, 0, .2); MR = Matrix.Translation(RAD.location) @ RAD.rotation_euler.to_matrix().to_4x4(); L_ = lambda x, y, z: tuple(MR @ Vector((x * E, y * E, z * E)) / E)
M['nogal'] = madera('nogal', '2a1107', '7a3b16', (.9, 9, 4), .24, 1, .05); M['mesa'] = madera('mesa', '1c0d06', '4a2410', (.6, 7, 7), .38, .35, .1); M['panel'] = mat('panel', '0b0908', .22, capa=1, capar=.03)[0]
def tela():  # trama con agujeros: ABRE = 1 deja ver adentro
    m = bpy.data.materials.new('tela'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .8; b.inputs['Specular IOR Level'].default_value = .25; s = nodo(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(coords(nt, (1, 1, 1)), s.inputs[0])
    def mt(op, a, b_=0., c_=0.):
        n = nodo(nt, 'ShaderNodeMath', operation=op)
        for i, v in enumerate((a, b_, c_)):
            if hasattr(v, 'is_output'): nt.links.new(v, n.inputs[i])
            else: n.inputs[i].default_value = v
        return n.outputs[0]
    kx = 2 * math.pi / .017; X = mt('SINE', mt('MULTIPLY', s.outputs[0], kx)); Y = mt('SINE', mt('MULTIPLY', s.outputs[1], kx)); h = mt('MULTIPLY', mt('GREATER_THAN', mt('ADD', X, 0), .12), mt('GREATER_THAN', mt('ADD', Y, 0), .12)); ab = nodo(nt, 'ShaderNodeValue'); tr = mt('MULTIPLY', h, ab.outputs[0])
    r = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=3); nt.links.new(coords(nt, (16, 70, 1)), r.inputs[0]); nt.links.new(rampa(nt, r.outputs[0], [(.35, '7a5524'), (.5, 'b08642'), (.68, '5a3a17')]).outputs[0], b.inputs['Base Color']); relieve(nt, b, mt('ADD', X, Y), .5, .006)
    t = nodo(nt, 'ShaderNodeBsdfTransparent'); x = nodo(nt, 'ShaderNodeMixShader'); nt.links.new(tr, x.inputs[0]); nt.links.new(b.outputs[0], x.inputs[1]); nt.links.new(t.outputs[0], x.inputs[2]); nt.links.new(x.outputs[0], nt.nodes['Material Output'].inputs[0]); return m, ab.outputs[0]
M['tela'], ABRE = tela(); ESP = 13
bajo(RAD, caja(-184, 184, 205, 219, -165, 6, 'nogal', 5), caja(-184, 184, 0, 13, -165, 6, 'nogal', 5, (0, 90, 0)), caja(-184, -170, 10, 208, -165, 6, 'nogal', 4), caja(170, 184, 10, 208, -165, 6, 'nogal', 4, (40, 30, 0)), caja(20, 172, 12, 207, -8, -2, 'panel', 1))
FON = bajo(RAD, caja(-172, 172, 12, 207, -165, -160, 'panel', 0)).children[-1]; TE = malla('telap', [(-171, 12, -5), (21, 12, -5), (21, 207, -5), (-171, 207, -5)], [(0, 1, 2, 3)], 'tela'); bajo(RAD, TE)
marco = lambda x0, x1, y0, y1, z, r, m: bajo(RAD, tubo([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], r, m, True))
marco(-170, 20, 13, 206, -2, 1.7, 'oro'); marco(32, 162, 104, 194, 0, 1.6, 'oro')
bajo(RAD, caja(33, 161, 105, 193, -3, -1.6, 'negro', 0)); LUZ, lz = luzm('luzdial', 'ffa43c', 3.); LU2, lz2 = luzm('luzguit', 'ffc36a', 3.); LU3, lz3 = luzm('luzaguja', 'ff2205', 3.2)
# resplandor de fondo del dial
m, nt, b = mat('brilla', '000000', .5); gr = nodo(nt, 'ShaderNodeTexGradient', gradient_type='SPHERICAL'); nt.links.new(coords(nt, (1, 1, 1)), gr.inputs[0]); nt.links.new(rampa(nt, gr.outputs[1], [(0, '000000'), (.5, '3a1602'), (1, 'a04a0a')]).outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .3; hz = malla('halo', [(-100, -100, 0), (100, -100, 0), (100, 100, 0), (-100, 100, 0)], [(0, 1, 2, 3)], m); hz.scale = (.5, .55, 1); bajo(RAD, hz)
for y, r in ((172, 'KC'), (131, 'M')): bajo(RAD, malla('ln', [(48, y - .25, -1.2), (156, y - .25, -1.2), (156, y + .25, -1.2), (48, y + .25, -1.2)], [(0, 1, 2, 3)], LUZ), texto(r, 41, y, -1.3, 5, LUZ))
for i, n in enumerate(('540', '600', '700', '850', '1000', '1200', '1400', '1600')): bajo(RAD, texto(n, 52 + i * 14.3, 179, -1.3, 5.2, LUZ))
for i in range(51): h = 3.4 if i % 5 == 0 else 1.9; x = 52 + i * 2.0; bajo(RAD, malla('r', [(x - .18, 172 - h, -1.2), (x + .18, 172 - h, -1.2), (x + .18, 172, -1.2), (x - .18, 172, -1.2)], [(0, 1, 2, 3)], LUZ), malla('r', [(x - .18, 131, -1.2), (x + .18, 131, -1.2), (x + .18, 131 + h, -1.2), (x - .18, 131 + h, -1.2)], [(0, 1, 2, 3)], LUZ))
for t_, x, y, s in (('LONDRES', 64, 161, 5.4), ('ROMA', 90, 161, 5.4), ('MADRID', 140, 161, 5.4), ('PARÍS', 60, 142, 5.4), ('LIMA', 80, 142, 5.4), ('QUITO', 147, 142, 5.4), ('BUENOS AIRES', 62, 151.5, 5.0), ('MONTEVIDEO', 139, 119, 5.0), ('NUEVA YORK', 64, 119, 5.0)): bajo(RAD, texto(t_, x, y, -1.3, s, LUZ))
bajo(RAD, texto('GUITARRA', 114, 151, -1.3, 8.2, LU2)); AGU = malla('agu', [(-.45, 109, .6), (.45, 109, .6), (.45, 189, .6), (-.45, 189, .6)], [(0, 1, 2, 3)], LU3); bajo(RAD, AGU)
bajo(RAD, malla('vid', [(33, 105, 1.6), (161, 105, 1.6), (161, 193, 1.6), (33, 193, 1.6)], [(0, 1, 2, 3)], vidrio('vdial', brillo=.02)))
def boton(x, y, r):
    p = vacio(x, y, -2); bajo(RAD, p); k = 120; pts = [(r * (1 + .035 * math.copysign(abs(math.cos(20 * q)) ** .5, math.cos(20 * q))) * math.cos(q), r * (1 + .035 * math.copysign(abs(math.cos(20 * q)) ** .5, math.cos(20 * q))) * math.sin(q)) for q in np.linspace(0, 2 * math.pi, k, endpoint=False)]
    bajo(p, cil(0, 0, 2, r * 1.2, 3, 'oro', b=.8), placa('b', pts, 3, 19, 'crema', 1.4), cil(0, 0, 19.4, r * .72, 1.4, 'oro2', b=.5), placa('ra', [(-.8, r * .25), (.8, r * .25), (.8, r * .9), (-.8, r * .9)], 19, 20.6, 'negro', .2)); return p
B1 = boton(64, 56, 19); B2 = boton(130, 56, 19); bajo(RAD, texto('VOLUMEN', 64, 86, -1.6, 5, 'crema'), texto('SINTONÍA', 130, 86, -1.6, 5, 'crema'))
def luzr(x, y, z, ax, ay, w, col, hacia): o = area(x, y, z, ax, ay, w, col, hacia); o.parent = RAD; return o
LDI = luzr(97, 150, 22, 90, 50, .5, 'ff9a3a', (97, 110, 140)); LDI.visible_camera = False; LMA = luzr(-60, 330, 210, 40, 260, 9, 'a9c6ff', (80, 130, 0)); LMA.visible_camera = False; LMB = luzr(230, 60, 190, 120, 40, 2.2, 'ffb060', (90, 110, 0)); LMB.visible_camera = False

# ---- adentro de la radio
n0 = set(S.collection.objects); m, nt, b = mat('chasis', '8a8f94', .38, 1); x = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=5); nt.links.new(coords(nt, (3, 3, 30)), x.inputs[0]); nt.links.new(rampa(nt, x.outputs[0], [(.35, .25), (.7, .55)]).outputs[0], b.inputs['Roughness']); M['chasis'] = m
M['cobre'] = cepillado('cobre', 'c8642c', (30, .3, 30), .3); M['aluminio'] = mat('aluminio', 'b9bec4', .32, 1)[0]; M['madera2'] = madera('madera2', '1a0b05', '3a1a0a', (6, 6, .7), .6, 0, .1); VID = vidrio('vv', 'fff4e6', .05); FIL, fl = luzm('fil', 'ff7a1e', 26.); M['hierro'] = mat('hierro', '17181b', .45, .6)[0]
bajo(RAD, caja(-169, 169, 4, 14, -400, -10, 'chasis', 1), caja(-172, -168, 10, 206, -400, -10, 'madera2', 0), caja(168, 172, 10, 206, -400, -10, 'madera2', 0), caja(-172, 172, 204, 208, -400, -10, 'madera2', 0), caja(-172, 172, 10, 206, -404, -398, 'madera2', 0))
def lampara(x, z, r, h):  # válvula
    p = vacio(x, 14, z); p.rotation_euler = (-math.pi / 2, 0, 0); bajo(RAD, p); bajo(p, cil(0, 0, 5, r * .92, 10, 'negro', b=1), cil(0, 0, 11, r * .96, 2, 'aluminio', b=.4), gira([(r * .86, 11), (r, 16), (r, h * .72), (r * .9, h * .84), (r * .6, h * .94), (r * .2, h * .99), (0, h)], VID, 48), cil(0, 0, h * .42, r * .48, h * .46, 'hierro', b=.5, n=6), cil(0, 0, h * .2, r * .62, 1, 'aluminio', b=.2), cil(0, 0, h * .66, r * .62, 1, 'aluminio', b=.2))
    for s in (-1, 1): bajo(p, tubo([(s * r * .56, 0, h * .18), (s * r * .56, 0, h * .7)], .5, 'aluminio', res=2), tubo([(s * r * .3, r * .54, h * .2), (s * r * .3, r * .54, h * .62), (0, r * .54, h * .68)], .6, FIL, res=2), tubo([(s * r * .3, -r * .54, h * .2), (s * r * .3, -r * .54, h * .62), (0, -r * .54, h * .68)], .6, FIL, res=2))
    bajo(p, gira([(r * .8, h * .87), (r * .55, h * .935), (r * .2, h * .975), (0, h * .985)], 'aluminio', 32))
for q in ((-138, -190, 17, 92), (-18, -205, 17, 98), (28, -150, 13, 70), (-120, -290, 21, 128), (-40, -330, 21, 134), (60, -280, 19, 112), (-150, -110, 11, 56)): lampara(*q)
bajo(RAD, caja(84, 160, 14, 96, -260, -190, 'hierro', 2), caja(94, 150, 24, 86, -188, -172, 'cobre', 3), cil(118, 60, -110, 16, 40, 'aluminio', b=1.5)); q = cil(110, 48, -330, 22, 68, 'aluminio', 'y', b=2); bajo(RAD, q); [bajo(RAD, anillo_) for anillo_ in [tubo([(-90 + 15 * math.cos(w_), 15.5 + 1.8 * k, -345 + 15 * math.sin(w_)) for w_ in np.linspace(0, 6.283, 40, endpoint=False)], .9, 'cobre', True, 2) for k in range(18)]]
for i, (c_, x0, x1, z0, z1) in enumerate((('a01810', -60, 90, -120, -250), ('c99a1a', -150, -20, -150, -240), ('1c5a8a', 20, 110, -100, -200), ('1f6a3a', -165, -90, -230, -330))): mk = mat('cable', c_, .4)[0]; bajo(RAD, tubo([(x0 + (x1 - x0) * u + 9 * math.sin(u * 7 + i), 16 + 16 * math.sin(math.pi * u) * (.4 + .3 * i), z0 + (z1 - z0) * u) for u in np.linspace(0, 1, 40)], 1.5, mk, res=3))
MINI = guitarra_en(-78, 14 + 203 * .168, -196, .168, 0, 0, RAD); MINI.rotation_euler = (-.1, .12, .03)
LI = [luzr(-60, 198, -120, 46, 40, 6.5, 'ffb666', (-78, 90, -196)), luzr(-160, 150, -330, 30, 120, 11, '6fa6ff', (-70, 90, -190)), luzr(60, 190, -330, 60, 40, 2.6, 'ff8a3a', (-60, 60, -190)), luzr(-76, 60, -14, 120, 90, .9, 'ffd9ae', (-78, 80, -196))]; ELI = [l.data.energy for l in LI]; [setattr(l, 'visible_camera', False) for l in LI]
pint = particulas(110, ((-165, 100), (20, 200), (-330, -40)), 'ffcf90', 1.2, (.12, .34), 4); [setattr(o, 'parent', RAD) for o, *_ in pint]
INT = [o for o in S.collection.objects if o not in n0]

# ---- la pieza
def rugosa(n, c1, c2, esc, rug, rel): m, nt, b = mat(n, c1, rug, spec=.25); x = nodo(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=6); nt.links.new(coords(nt, esc), x.inputs[0]); nt.links.new(rampa(nt, x.outputs[0], [(.35, c1), (.65, c2)]).outputs[0], b.inputs['Base Color']); relieve(nt, b, x.outputs[0], rel, .02); return m
M['pared'] = rugosa('pared', '2a3040', '363d50', (.8, .8, .8), .85, .15); M['piso'] = madera('piso', '2a140a', '6b3a1c', (5, .35, 5), .34, .3, .12); M['blanco'] = rugosa('blanco', '9fa8a8', 'c4c9c4', (2, 2, 2), .45, .05); M['cortina'] = rugosa('cortina', '2b1d2c', '3d2a3b', (6, 6, 1), .9, .3); M['roble'] = madera('roble', '4a240e', '8a4a1f', (7, 7, .7), .36, .3, .1)
for i in range(22): x0 = -1400 + i * 128; bajo(None, caja(x0, x0 + 126, -1900, 960, -18, 0, 'piso', 1.2, (R.uniform(-900, 900), R.uniform(-4000, 4000), 0)))
VX0, VX1, VZ0, VZ1, YP = -330, 470, 900, 2130, 900  # hueco de la ventana y pared del fondo
caja(-1400, VX0, YP, YP + 90, 0, 2700, 'pared', 0); caja(VX1, 1400, YP, YP + 90, 0, 2700, 'pared', 0); caja(VX0, VX1, YP, YP + 90, 0, VZ0, 'pared', 0); caja(VX0, VX1, YP, YP + 90, VZ1, 2700, 'pared', 0); caja(-1400, -1310, -1900, YP, 0, 2700, 'pared', 0); caja(1310, 1400, -1900, YP, 0, 2700, 'pared', 0); caja(-1400, 1400, -1900, YP + 90, 2700, 2760, 'pared', 0); caja(-1400, 1400, YP - 14, YP, 0, 110, 'blanco', 3)
for x0, x1, z0, z1 in ((VX0 - 60, VX0 + 6, VZ0 - 60, VZ1 + 60), (VX1 - 6, VX1 + 60, VZ0 - 60, VZ1 + 60), (VX0, VX1, VZ1 - 6, VZ1 + 60)): caja(x0, x1, YP - 20, YP + 4, z0, z1, 'blanco', 4)
caja(VX0 - 90, VX1 + 90, YP - 70, YP + 20, VZ0 - 34, VZ0, 'blanco', 6)
for x0, x1, z0, z1 in ((VX0, VX0 + 44, VZ0, VZ1), (VX1 - 44, VX1, VZ0, VZ1), (48, 92, VZ0, VZ1), (VX0, VX1, VZ0, VZ0 + 50), (VX0, VX1, VZ1 - 44, VZ1), (VX0, VX1, 1300, 1326), (VX0, VX1, 1710, 1736)): q = 3 if x1 - x0 > 100 else 0; caja(x0, x1, YP + 26 + q, YP + 62 - q, z0, z1, 'blanco', 3)
# afuera: noche de ciudad desenfocada (una imagen: rinde mucho más que cientos de discos de luz)
def ciudad(w=1500, h=1700):  # x -2000..2200, z 300..5060
    y_, x_ = np.mgrid[0:h, 0:w].astype(np.float32); z_ = 300 + y_ * 2.8; k = np.clip((z_ - 500) / 3300, 0, 1)[..., None]; I = np.array([.035, .055, .115]) * (1 - k) ** 1.6 + np.array([.004, .008, .022]); g = np.random.default_rng(12)
    for x0, an, al in zip(range(0, w, 62), g.uniform(50, 120, 40), g.uniform(120, 420, 40)): m_ = 1 / (1 + np.exp((np.abs(x_ - x0) - an / 2) / 5)) / (1 + np.exp((y_ - al) / 5)); I = I * (1 - .55 * m_[..., None])  # edificios apenas
    CO = np.array([(1, .42, .1), (1, .58, .24), (1, .27, .05), (.36, .56, 1), (1, .09, .05), (.2, .42, 1)])
    for i in range(190):
        x0, y0, r = g.uniform(0, w), 40 + 470 * g.random() ** 1.7, g.uniform(8, 34); X0, X1, Y0, Y1 = int(max(0, x0 - r - 6)), int(min(w, x0 + r + 6)), int(max(0, y0 - r - 6)), int(min(h, y0 + r + 6)); d = np.hypot(x_[Y0:Y1, X0:X1] - x0, y_[Y0:Y1, X0:X1] - y0); a_ = np.clip((r - d) / 2.5, 0, 1) * (.62 + .38 * (d / r) ** 3); I[Y0:Y1, X0:X1] += a_[..., None] * CO[int(g.random() ** 1.6 * 6)] * g.uniform(.1, .42) * (18 / r) ** .6
    im = bpy.data.images.new('ciudad', w, h, float_buffer=True); im.colorspace_settings.name = 'Linear Rec.709' if 'Linear Rec.709' in [q.name for q in im.colorspace_settings.bl_rna.properties['name'].enum_items] else 'Non-Color'; im.pixels.foreach_set(np.concatenate([I.astype(np.float32), np.ones((h, w, 1), np.float32)], 2).ravel()); im.pack(); return im
m, nt, b = mat('cielo', '000000', 1, spec=0); tx = nodo(nt, 'ShaderNodeTexImage', image=ciudad(), extension='EXTEND'); nt.links.new(coords(nt, (1, 1, 1), 'UV'), tx.inputs[0]); nt.links.new(tx.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.
o = malla('cielo', [(-2000, 4300, 300), (2200, 4300, 300), (2200, 4300, 5060), (-2000, 4300, 5060)], [(0, 1, 2, 3)], m); uv = o.data.uv_layers.new(); [setattr(uv.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
m, nt, b = mat('gota', 'b9c8d8', 0, spec=.5); b.inputs['Transmission Weight'].default_value = 1; b.inputs['IOR'].default_value = 1.33; b.inputs['Emission Color'].default_value = lin('9cc0ee'); b.inputs['Emission Strength'].default_value = .16; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1); dg = bpy.data.meshes.new('gota'); bm.to_mesh(dg); dg.materials.append(m); dg.polygons.foreach_set('use_smooth', [True] * len(dg.polygons)); GOT = []
for i in range(430):
    o = bpy.data.objects.new('g', dg); s = 1.1 + 4.6 * R.random() ** 3.5; o.scale = (s * E, s * .45 * E, s * R.uniform(1, 1.35) * E); o.location = (R.uniform(VX0 + 40, VX1 - 40) * E, (YP + 30) * E, R.uniform(VZ0 + 50, VZ1 - 40) * E); S.collection.objects.link(o)
    if i < 60: o.scale = (2.9 * E, 1.5 * E, 6.5 * E); GOT.append((o, o.location.z / E, R.uniform(70, 210), R.uniform(0, 6))); e2 = bpy.data.objects.new('g', dg); la = R.uniform(4, 9); e2.scale = (.42, .5, la); e2.location = (0, 0, la * .96); e2.parent = o; S.collection.objects.link(e2)
for s, x0 in ((-1, VX0 - 190), (1, VX1 - 60)):
    q = np.linspace(0, 1, 160); xs = x0 + 250 * q; ys = YP - 128 + 24 * np.sin(q * 6.283 * 6.5 + .6 * np.sin(q * 20)); k = len(q); o = malla('cort', [(x, y + (12 if j else 0), z) for j, z in enumerate((2260, 130)) for x, y in zip(xs, ys)], [(i, i + 1, i + 1 + k, i + k) for i in range(k - 1)], 'cortina'); o.modifiers.new('s', 'SOLIDIFY').thickness = .03
bajo(None, cil(70, YP - 122, 2270, 11, 1400, 'oro2', 'x', b=2))
# mesa, silla, lámpara de pie y lo de la pieza
caja(-790, -230, 210, 600, 596, 628, 'mesa', 7); caja(-765, -255, 235, 575, 520, 596, 'mesa', 3, (30, 400, 90)); [caja(x, x + 38, y, y + 38, 0, 524, 'mesa', 6, (0, 0, 300 + x)) for x in (-770, -288) for y in (232, 540)]; caja(-560, -460, 228, 236, 535, 580, 'mesa', 3, (0, 77, 0)); cil(-510, 224, 558, 9, 14, 'oro', 'y', b=2)
SX, SY = 300, 380; SIL = vacio(SX, SY, 0); SIL.rotation_euler = (0, 0, -.3)
bajo(SIL, placa('asiento', suave([(-205, -195), (0, -212), (205, -195), (214, 0), (190, 190), (0, 200), (-190, 190), (-214, 0)], 10), 424, 450, 'roble', 9), *[tubo([(x * 1.12, y * 1.12, 0), (x * 1.02, y * 1.02, 230), (x * .92, y * .92, 432)], 15, 'roble') for x in (-180, 180) for y in (-170, 170)], *[tubo([(x, 168, 440), (x * 1.02, 196, 700), (x * 1.04, 238, 980)], 14, 'roble') for x in (-172, 172)], *[tubo([(-172 * k, y, z), (0, y + 24, z + 8), (172 * k, y, z)], 13, 'roble') for y, z, k in ((234, 960, 1.04), (212, 840, 1.03), (196, 720, 1.02))], *[tubo([(x * 1.07, -185, 150), (x * 1.07, 185, 150)], 9, 'roble') for x in (-180, 180)], tubo([(-194, 0, 150), (194, 0, 150)], 9, 'roble'))
GRA = guitarra_en(8, -30, 450 + 203 * math.sin(math.radians(77)), 1, 0, 0, SIL); GRA.rotation_euler = (math.radians(77), .05, 0)
LX, LY = 690, 640; cil(LX, LY, 12, 150, 24, 'hierro', b=8); cil(LX, LY, 760, 9, 1500, 'oro2', b=1); m, nt, b = mat('pantalla', 'e8c89a', .9); PAN = b.inputs['Emission Strength']; b.inputs['Emission Color'].default_value = lin('ff9a45'); PO = gira([(210, 1380), (140, 1640)], m, 96); PO.location = (LX * E, LY * E, 0); PO.modifiers.new('s', 'SOLIDIFY').thickness = .02; [setattr(tubo([(LX + r * math.cos(w_), LY + r * math.sin(w_), z) for w_ in np.linspace(0, 6.283, 90, endpoint=False)], 4, 'oro2', True), 'name', 'aro') for r, z in ((210, 1380), (140, 1640))]
def punto(x, y, z, w, col, r): l = bpy.data.lights.new('p', 'POINT'); l.energy = w; l.color = lin(col)[:3]; l.shadow_soft_size = r * E; o = bpy.data.objects.new('p', l); S.collection.objects.link(o); o.location = (x * E, y * E, z * E); return o
LAM = punto(LX, LY, 1490, 1, 'ff9d4a', 45); LAK = area(560, -260, 1750, 420, 420, 1, 'ffb067', (300, 340, 900)); LAK.visible_camera = LAK.visible_glossy = False
SP = bpy.data.lights.new('s', 'SPOT'); SP.color = lin('8fb4ff')[:3]; SP.spot_size = 1.0; SP.spot_blend = .3; SP.shadow_soft_size = .5; so = bpy.data.objects.new('s', SP); S.collection.objects.link(so); so.location = (13, 40, 38); so.rotation_euler = (Vector((0, 1, 4)) - so.location).to_track_quat('-Z', 'Y').to_euler(); SP.energy = 520000
LV = area(70, YP + 130, 1500, 760, 1150, 4600, '7ea6ea', (60, -600, 700)); LV.visible_camera = LV.visible_glossy = LV.visible_transmission = so.visible_transmission = so.visible_glossy = False; LF = area(-300, -1700, 1900, 1200, 1200, 1100, '6f8fc8', (0, 400, 700)); LF.visible_camera = LF.visible_glossy = False; LRA = luzr(-20, 120, 260, 200, 120, 3., 'ffa850', (-20, 100, 0)); LRA.visible_camera = LRA.visible_glossy = False
for k_, (w_, c_) in enumerate(((1, '5a1712'), (.93, 'b08a52'), (.9, '16303a'), (.8, 'b08a52'), (.785, '6a1d14'), (.45, 'b08a52'), (.43, '16303a'))): o = caja(-820 * w_ - 0, 820 * w_, -560 * (1 - (1 - w_) * 1.46), 560 * (1 - (1 - w_) * 1.46), k_ * .6, 8 + k_ * .6, rugosa('alf%d' % k_, c_, c_, (40, 40, 40), .95, .5), 0); o.location = (.4, -2.6, 0)
for i in range(17): c_ = R.choice(('7a1f16', '1c3f55', 'c28a3a', '20201f', 'd8cbb0', '3a5a3a', '5a2a4a')); q = caja(-775 + i * 13, -775 + i * 13 + 9, 190, 500, 0, 312, mat('lp', c_, .6)[0], .6); q.rotation_euler = (0, -.13, 0); q.location.x += -.42 + i * 0; q.location.z = .02
bajo(None, gira([(0, 632), (36, 632), (40, 640), (41, 716), (38, 718), (36, 712), (35, 646), (0, 642)], mat('taza', 'c9b48a', .3, capa=.6)[0], 72)); tz = S.collection.objects[-1]; tz.location = (-2.72, 2.72, -.04); q = tubo([(41 + 24 * math.sin(w_), 0, 678 + 24 * math.cos(w_)) for w_ in np.linspace(.1, 3.04, 24)], 5, tz.data.materials[0]); q.location = tz.location; q.rotation_euler = (0, 0, -.6)
caja(-720, -430, YP - 24, YP, 1330, 1730, 'negro', 4); caja(-706, -444, YP - 27, YP - 22, 1344, 1716, mat('lam', 'd8c8a4', .7)[0], 0); [anillo_ for anillo_ in [setattr(anillo(0, 0, r, r + 9, 0, mat('tin', c_, .7)[0]), 'matrix_world', Matrix.Translation(Vector((-575, YP - 29, 1540)) * E) @ Matrix.Rotation(math.pi / 2, 4, 'X')) for r, c_ in ((18, 'a8341c'), (44, '1c3f55'), (70, 'c28a3a'), (96, '20201f'))]]
PIEZA_POL = particulas(150, ((-700, 800), (-900, 700), (500, 1900)), 'ffd9a8', .25, (.5, 1.5), 8)

# ---- cámara: un solo vuelo. (segundo, dónde, a dónde mira, lente, foco, f)
VU = [(0, L_(30, 128, 84), L_(82, 171, 0), 36, L_(72, 150, 0), .8), (4.6, L_(84, 130, 88), L_(112, 168, 0), 36, L_(112, 151, 0), .8), (6.2, L_(-20, 118, 108), L_(-58, 108, 0), 30, L_(-58, 108, -5), .8), (7.3, L_(-76, 104, 2), L_(-78, 100, -200), 27, L_(-78, 90, -150), .9), (8.4, L_(-96, 56, -52), L_(-80, 104, -200), 25, L_(-78, 80, -190), 1.1), (11., L_(-34, 74, -78), L_(-80, 100, -200), 25, L_(-78, 90, -190), 1.1),
      (12.2, L_(-74, 104, 2), L_(-74, 104, -200), 26, L_(-74, 104, -120), 1.), (13.7, L_(40, 180, 470), L_(10, 118, 0), 27, L_(0, 110, 0), 1.2), (16.4, (-60, -760, 1010), (130, 500, 990), 26, (200, 380, 900), 1.4), (18.9, (70, -640, 990), (270, 380, 930), 27, (290, 340, 850), 1.2), (21.6, (440, -640, 1080), (250, 400, 960), 26, (290, 340, 900), 1.2), (25.2, (60, -1330, 1060), (-60, 420, 960), 25, (0, 350, 900), 1.6), (27.4, (-40, -1250, 1050), (-80, 420, 950), 25, (0, 350, 900), 1.6), (29.6, L_(60, 210, 560), L_(40, 140, 0), 30, L_(40, 130, 0), 1.2), (31.6, L_(30, 128, 84), L_(82, 171, 0), 36, L_(72, 150, 0), .8)]
FIN = 31.6
def vuelo(t):  # hermite con pendientes suaves
    ts = [k[0] for k in VU]; A = [np.array([*k[1], *k[2], k[3], *k[4], math.log(k[5])], float) for k in VU]; m = [np.zeros(11)]
    for i in range(1, len(A) - 1): d0 = (A[i] - A[i - 1]) / (ts[i] - ts[i - 1]); d1 = (A[i + 1] - A[i]) / (ts[i + 1] - ts[i]); m.append(np.where(d0 * d1 > 0, 2 * d0 * d1 / (d0 + d1 + 1e-12), 0))
    m.append(np.zeros(11)); i = max(0, min(len(ts) - 2, sum(q <= t for q in ts) - 1)); h = ts[i + 1] - ts[i]; u = min(1, (t - ts[i]) / h)
    p = (2 * u ** 3 - 3 * u * u + 1) * A[i] + (u ** 3 - 2 * u * u + u) * h * m[i] + (-2 * u ** 3 + 3 * u * u) * A[i + 1] + (u ** 3 - u * u) * h * m[i + 1]; mira(tuple(p[:3]), tuple(p[3:6]), (0, 0, 1), p[6], tuple(p[7:10]), math.exp(p[10]), 0)
def dial(t):  # la aguja busca y se queda en GUITARRA; al final vuelve a donde empezó
    P = [(0, 60), (.9, 74), (1.3, 73), (2.2, 90), (2.7, 88), (3.4, 104), (3.8, 101), (4.6, 114), (29.4, 114), (31.6, 60)]
    for (a_, x0), (b_, x1) in zip(P, P[1:]):
        if t <= b_: return x0 + (x1 - x0) * sm(t, a_, b_)
    return P[-1][1]
def cuadro_P(t):
    x = dial(t); AGU.location.x = x * E; hz.location = (x * E, 150 * E, -1.5 * E); B2.rotation_euler.z = -(x - 60) * .11; lz2.default_value = 3 + 9 * sm(t, 4.4, 4.9) * (1 - sm(t, 29.4, 31)); tit = .92 + .08 * math.sin(t * 9) * math.sin(t * 23); lz.default_value = 3. * tit
    den = 5. < t < 13.; [setattr(o, 'hide_render', not den) for o in INT]; FON.hide_render = den; ABRE.default_value = sm(t, 5.2, 6.2) * (1 - sm(t, 12.5, 13.)); fl.default_value = 26 * (.9 + .1 * math.sin(t * 7)); k = sm(t, 7.4, 8.8)
    for l, e0 in zip(LI, ELI): l.data.energy = e0 * (.75 + .25 * k + .12 * math.sin(t * 5.2))
    p = sm(t, 18.75, 19.5); p = p * (1 - .75 * sm(t, 28.2, 31.2)) if t > 20 else p; f2 = 1 + .1 * math.sin(t * 3.1); LAM.data.energy = 3400 * p * f2; LAK.data.energy = 900 * p; PAN.default_value = 1.0 * p * f2
    c2 = sm(t, 12.2, 13.6) * (1 - sm(t, 29.6, 31.4)); LMA.data.energy = 9 * (1 - c2) + .8 * c2; LMB.data.energy = 2.2 * (1 - c2) + .3 * c2; LRA.data.energy = 26 * c2
    amp = .9 * sm(t, 4.6, 5) if t < 13 else .95 * sm(t, 18.8, 19)
    for i, (o, B_) in enumerate(zip(CU, BASE)):
        for q, b0 in zip(o.data.splines[0].points, B_):
            y = b0.y / E
            if 0 < y < 645: q.co.x = b0.x + E * amp * (2.3 - i * .18) * (math.sin(math.pi * y / 645) * math.cos(t * (5.2 + i * .9) + i) + .5 * math.sin(2 * math.pi * y / 645) * math.cos(t * (10.4 + i) + i))
    for o, z0, v, f_ in GOT: a0 = VZ0 + 55; al = VZ1 - 50 - a0; o.location.z = (a0 + (z0 - a0 - t * v * (.55 + .45 * math.sin(t * 1.3 + f_))) % al) * E
    flota(pint, t); flota(PIEZA_POL, t); vuelo(t)
if os.environ.get('SUELTOS'):
    os.makedirs(sal, exist_ok=True); ajustes(1080, 1920)
    for n in map(int, os.environ['SUELTOS'].split()): cuadro_P(n / 30); S.render.filepath = f'{sal}/P_{n:03}.png'; bpy.ops.render.render(write_still=True)
else: filma(sal, toma, *map(int, sys.argv[3:6]))  # no usar "a": guitarra.py la pisa
