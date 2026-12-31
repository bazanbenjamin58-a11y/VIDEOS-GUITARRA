"""Escenas del 723 (el golpe de Creep): python3 escenas.py SALIDA TOMA DESDE HASTA PASO
A golpe de púa · B guitarra tranquila · H perilla del ampli · K castiga las cuerdas · I parlante · J carretes · V agujas y REC · M la púa espera (termina donde empieza A) · L el cuerpo en penumbra · G guitarra entera"""
import sys, os
AQ3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'proyectos3d', 'web'); sal, toma, de, a, paso = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6]); GUIT = toma in 'ABKLGM'; ACABADO = 'noche'
exec(compile(open(AQ3 + '/estudio.py').read(), 'estudio', 'exec'))
FRIO, AZUL, CALIDO = 'b9d4ff', '2f74ff', 'ffb46a'
if GUIT:
    electrica(); LA = area(-620, 330, 520, 60, 1300, 240, FRIO, (0, 200, 0)); LB = area(600, 400, 260, 60, 1100, 230, AZUL, (0, 200, 0)); LC = area(60, -560, 330, 700, 60, 70, CALIDO, (0, 60, 0)); LD = area(-80, 1500, 520, 60, 500, 80, FRIO, (0, 600, 0)); LE = area(-60, 250, 800, 700, 22, 60, 'f2f6ff', (0, 250, 0))
    base = [l.data.energy for l in (LA, LB, LC, LD, LE)]; T_, tb = fondo(('020a1c', '0c3f8a'), .6); pol = particulas(240, ((-420, 420), (-350, 1000), (25, 520)), 'a8c8ff', .5); PU = pua(.2 if toma in 'AM' else .95)
    if toma in 'AK': gol = particulas(150, ((0, 1), (0, 1), (0, 1)), 'ffd9a8', 1.6, (.12, .42), 9)
    elif toma != 'M': PU.location.z = -50
    def prende(*k):
        for l, b0, q in zip((LA, LB, LC, LD, LE), base, k): l.data.energy = b0 * q
def cuadro_A(t):
    H = (.15, .45); u = t / 4.3; d = destello(t, H, 4); golpe(t, H, 3.4); pasa_pua(PU, t, H); salta(gol, t, H, ((-28, 28), (70, 130), (8, 14))); LE.location.y = (-150 + 520 * sm(u)) * E; prende(.75 + .8 * d, 1.5 + 1.2 * d, 1.3 + 1.5 * d, .6, 1.4); tb.inputs['Emission Strength'].default_value = .4 + .5 * d; flota(pol, t); k = sacude(t, H, 1.6)
    mira(L3((-66, -58, 62 + k), (-30, -86, 48), u), L3((2, 128, 12 + k), (2, 210, 6), u), (.08 + k * .01, .1, 1), 34, L3((0, 92, 12), (0, 60, 10), sm(u, .1, .6)), .9)
def cuadro_B(t):
    u = sm(t / 2.6); vibra(t, .35); prende(.8, .9, .5, .9, .5); LE.location.y = (700 - 260 * u) * E; tb.inputs['Emission Strength'].default_value = .5; flota(pol, t)
    mira(L3((-110, 770, 190), (-84, 640, 150), u), L3((4, 430, 4), (2, 330, 4), u), (.12, -.1, 1), 34, L3((0, 560, 12), (0, 470, 12), u), 1.0)
def cuadro_K(t):
    H = (1.38, 1.68); u = sm(t / 2.2); d = destello(t, H, 4); golpe(t, H, 3.8); pasa_pua(PU, t, H, z=27 + 30 * (1 - sm(t, 0, 1.25)), dx=46); salta(gol, t, H, ((-28, 28), (70, 130), (8, 14))); prende(.55 + 1.1 * d, 1. + 1.4 * d, .9 + 1.6 * d, .5, .8 + d); LE.location.y = (330 - 230 * u) * E; tb.inputs['Emission Strength'].default_value = .3; flota(pol, t); k = sacude(t, H, 2)
    mira(L3((-150, -40, 350), (-84 + k, 8, 215), u), L3((-6, 104, 8), (0, 102 + k, 10), u), (.3, 1, .2), 40, (0, 100, 14), 1.1)
def cuadro_L(t):
    u = sm(t / 3.); vibra(t, .6 * math.exp(-t * .4)); prende(.5 + .3 * u, 1.6, .8, .5, .9); LE.location.y = (-240 + 640 * sm(t / 3.)) * E; tb.inputs['Emission Strength'].default_value = .5; flota(pol, t)
    mira(L3((-330, -270, 210), (-250, -150, 250), u), L3((10, 60, -10), (0, 110, -10), u), (.05, .3, 1), 36, (0, 60, 4), 1.4)
def cuadro_G(t):
    u = t / 3.1; vibra(t, .5 * math.exp(-t * .6)); k = (.35 + .65 * sm(t, .7, 1.4)) * (1 - .8 * sm(t, 2.6, 3.05)); prende(1.1 * k, 1.5 * k, 1.1 * k, k, 1. * k); LE.location.y = (100 + 300 * u) * E; tb.inputs['Emission Strength'].default_value = .8 * k; flota(pol, t)
    mira(L3((-230, -120, 1010), (-110, -200, 800), sm(u)), L3((-4, 175, 0), (0, 135, 0), sm(u)), (.2, .92, .25), 38, (0, 90, 5), 1.8, -.05)
def cuadro_M(t):
    u = min(1, t / 3.75); k = .3 + .7 * sm(u); prende(.75 * k, 1.5 * k, 1.3 * k, .6 * k, 1.4 * k); LE.location.y = (380 - 530 * sm(u)) * E; tb.inputs['Emission Strength'].default_value = .4 * k; flota(pol, t - 3.75); PU.location = (-44 * E, 100 * E, (38.55 + 75 * (1 - sm(t, .3, 3.3))) * E); PU.rotation_euler = (0, .528 + .35 * (1 - sm(t, .3, 3.3)), 0)
    mira(L3((-160, -190, 175), (-66, -58, 62), sm(u)), L3((0, 104, 10), (2, 128, 12), sm(u)), (.08, .1, 1), 34, (0, 92, 12), .9)
if toma == 'H':
    K, jb = ampli(); area(-420, 260, 300, 60, 500, 90, FRIO, (0, 0, 0)); LR = area(420, 160, 170, 60, 420, 70, AZUL, (0, 0, 0)); area(-40, -330, 240, 500, 40, 48, CALIDO, (0, 0, 0)); LB2 = area(-20, 40, 420, 420, 24, 26, 'ffffff', (0, 10, 0)); lj = area(262, 8, 60, 20, 20, 1, 'ff3a12', (150, 0, 0)); pol = particulas(90, ((-260, 260), (-150, 200), (30, 260)), 'a8c8ff', .4, (.08, .3)); fondo(('020a1c', '0c3f8a'), .4)
def cuadro_H(t):
    v = 3 + 7 * sm(t, .55, 2.35); K[2].rotation_euler.z = giro_v(v); q = (v - 3) / 7; jb.default_value = .8 + 5 * q; lj.data.energy = .4 + 5 * q; LB2.location.y = (150 - 230 * t / 3.2) * E; flota(pol, t); u = sm(t / 3.3)
    mira(L3((-105, -235, 190), (-52, -165, 165), u), L3((2, -4, 6), (-10, 4, 8), u), (.06, .4, 1), 40, (-15, 2, 18), 1.0, -.02)
if toma == 'I':
    mueve = parlante(); area(-420, 200, 230, 60, 600, 120, FRIO, (0, 0, -10)); LR = area(430, 60, 120, 60, 500, 150, AZUL, (0, 0, -10)); LC = area(20, -420, 260, 600, 50, 75, CALIDO, (0, 0, -20)); lc = area(-60, 120, 420, 260, 30, 50, 'f2f6ff', (0, 0, -30)); fondo(('020a1c', '0c3f8a'), .4); pol = particulas(80, ((-220, 220), (-200, 220), (20, 240)), 'a8c8ff', .4, (.08, .3)); gol = particulas(240, ((0, 1), (0, 1), (0, 1)), 'ffdcae', 1.3, (.16, .62), 9)
def cuadro_I(t):
    H = (.68, 1.76); d = destello(t, H, 5); mueve(9 * sum(math.exp(-(t - h) * 6.5) * math.sin((t - h) * 44 + .5) for h in H if t >= h)); random.seed(4)
    for i, (o, p, f) in enumerate(gol):  # el polvo descansa en el cono y salta
        h = H[0] if i % 9 < 5 else H[1]; s = t - h; r = 30 + 84 * random.random() ** .7; q = random.uniform(0, 6.28); vz = random.uniform(60, 330); v = random.uniform(-20, 60); vida = random.uniform(1., 2.); o.hide_render = s > vida; z0 = -50 * ((118 - r) / 82) ** .88 + 1.4
        e = (1 - math.exp(-max(0, s) * 2.6)) / 2.6; o.location = Vector(((r + v * e) * math.cos(q), (r + v * e) * math.sin(q), max(z0, z0 + vz * e - 46 * max(0, s) ** 2))) * E
    LC.data.energy = 0.75 * (1 + 1.6 * d) * 100 / 1; LR.data.energy = LR0 * (1 + d); flota(pol, t); u = sm(t / 2.5); k = sacude(t, H, 2.6)
    mira(L3((-70, -330, 205 + k), (-20, -262, 170 + k), u), L3((0, -6, -22), (0, 2, -18), u), (0, .25, 1), 36, (0, -30, -28), 1.0, -.02)
if toma == 'I': LR0 = LR.data.energy
if toma in 'JV':
    RD, AG, rb = grabador(); area(-480, 260, 330, 60, 700, 120, FRIO, (0, 60, 0)); area(480, 80, 220, 60, 600, 120, AZUL, (0, 0, 0)); area(0, -620, 300, 700, 50, 60, CALIDO, (0, -100, 0)); LT = area(0, 200, 520, 600, 30, 80, 'f2f6ff', (0, 60, 0)); fondo(('020a1c', '0c3f8a'), .5); pol = particulas(120, ((-320, 320), (-380, 300), (40, 320)), 'a8c8ff', .4, (.08, .32))
def cinta_(t):
    RD[0].rotation_euler.z = 1.2 + t * 1.15; RD[1].rotation_euler.z = .4 + t * 1.6; rb.default_value = 1.6 + 1.2 * math.sin(t * 4.2) ** 2; flota(pol, t)
def cuadro_J(t):
    cinta_(t); u = sm(t / 3.4); LT.location.y = (330 - 330 * u) * E
    mira(L3((-262, -130, 190), (-215, -235, 330), u), L3((-112, 104, 6), (-30, 92, 4), u), (.06, .35, 1), 36, L3((-150, 60, 18), (-140, 60, 18), u), 1.2, -.02)
def cuadro_V(t):
    cinta_(t + 3.4); G = (.42, .72, 1.5); n = .3 + .07 * math.sin(t * 5.1) + .05 * math.sin(t * 8.7 + 1); n += sum(.68 * math.exp(-(t - g) * 3.2) * min(1, (t - g) * 14) for g in G if t >= g); [aguja(p, n - .05 * i) for i, p in enumerate(AG)]; u = sm(t / 2.2); LT.location.y = (60 - 240 * u) * E
    mira(L3((-160, -640, 285), (-118, -600, 235), u), L3((-104, -240, 4), (-96, -240, 4), u), (.04, .35, 1), 36, L3((-150, -255, 10), (-90, -258, 10), u), 1.2, -.02)
filma(sal, toma, de, a, paso)
