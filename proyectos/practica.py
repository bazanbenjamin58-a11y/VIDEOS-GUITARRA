"""Piezas para los videos de práctica (desde el #110): diagramas de acorde, mástil y armado del SPEC."""
import math
from palitos import *
import comun, formato36 as F
from personajes import guitar
from comun import WHITE

ROJO = (225, 45, 55)
VERDE = (45, 175, 85)
TIZA = (240, 240, 230)
#             oscuro          color          tarjeta         tinta          acento          estilo
PALETAS = dict(
    azul=((15, 35, 80), (255, 205, 60), WHITE, (20, 30, 60), (30, 100, 220), "blanca"),
    pizarra=((40, 70, 55), (255, 170, 60), (40, 70, 55), TIZA, (255, 170, 60), "pizarra"),
    cian=((14, 16, 24), (70, 220, 255), (22, 24, 34), WHITE, (70, 220, 255), "neon"),
    rojo=((90, 20, 30), (255, 135, 105), (255, 250, 240), (60, 20, 25), (210, 45, 45), "cuaderno"),
    verde=((18, 60, 45), (170, 240, 60), WHITE, (20, 40, 30), (35, 130, 50), "blanca"),
    violeta=((30, 16, 55), (255, 130, 230), (32, 20, 52), WHITE, (255, 130, 230), "neon"),
    naranja=((74, 32, 10), (255, 176, 66), WHITE, (54, 26, 12), (226, 96, 22), "blanca"),
    turquesa=((8, 54, 62), (122, 240, 226), (255, 253, 245), (10, 48, 56), (0, 136, 142), "cuaderno"),
    oro=((30, 23, 12), (255, 208, 96), (32, 27, 20), WHITE, (255, 208, 96), "neon"),
    lima=((18, 32, 22), (190, 255, 86), (22, 32, 26), WHITE, (190, 255, 86), "neon"),
    lacre=((62, 34, 14), (255, 190, 92), (244, 226, 184), (66, 38, 18), (176, 58, 34), "pergamino"),
)


def sub(pal, size=74):
    o, c = PALETAS[pal][:2]
    return dict(comun.SUB, size=size, hi=c, stroke_col=o, shadow=o)


def spec(num, pal, musica, gancho, hasta, error, sello, fondos, poses, dibujo, tarjetas, preg, sfx="chime",
         lado="izq", transicion="barrido", ambiente="luces"):
    o, c, card, tinta, ac, est = PALETAS[pal]
    sello_col = ac if est in ("blanca", "cuaderno", "pergamino") else (200, 60, 40)
    der = lado == "der"
    s = -1 if der else 1

    def tarj(a, b, l1, l2):
        s1, s2 = (min(m, 520 / (0.68 * len(l))) for m, l in ((46, l1), (42, l2)))
        return F.tarjeta(a, b, l1, l2, ac, s1=s1, s2=s2, w=620, h=180, x=540 + 40 * s, ang=-2 * s)
    fin = F.pregunta_card(*preg)
    fin.update(x=540 + 40 * s, ang=2 * s)
    return dict(
        num=num, acabado=True, musica=musica, vivo=True, transicion=transicion, ambiente=ambiente,
        pos_x=830 if der else 250, espejo=der,
        tema=dict(barra=o, num=c, num_txt=o, gancho_borde=o, card=card, borde=o if est in ("blanca", "cuaderno", "pergamino") else c,
                  tinta=tinta, estilo=est, acento=ac),
        gancho=[(g, c if i == 1 else WHITE) for i, g in enumerate(gancho)],
        gancho_hasta=hasta, error=error, sello=(sello, sello_col), sello_sfx=sfx,
        fondos=fondos, poses=poses, caras=[(None, None, "feliz")],
        cards=[F.heroe(dibujo, preg[0], x=540 + 165 * s, w=480, h=380, y=1050, ang=-2 * s)]
        + [tarj(*x) for x in tarjetas] + [fin])


def fase(t, TT, claves, previa=1.8):
    """en qué tramo del guion va el dibujo: 0 antes de claves[0], 1 después, 2 después de claves[1]...
    Las claves son los momentos guardados con tt={"clave": "palabra"}; sin voz (vista previa) va rotando solo."""
    if not TT:
        return int(t / previa) % (len(claves) + 1)
    return sum(t >= TT[k] - 0.1 for k in claves)


def paso(t, TT, clave, vuelta=None, dur=0.45):
    """0 -> 1 cuando la voz dice la palabra (y vuelve a 0 en `vuelta`, si se pasa); sin voz (vista previa) va y viene solo"""
    if not TT:
        return ida_vuelta(t)
    k = smooth(max(0, min(1, (t - TT[clave] + 0.1) / dur)))
    return k * (1 - smooth(max(0, min(1, (t - TT[vuelta] + 0.1) / dur)))) if vuelta else k


def tramo(t, TT, clave, corte, ciclo, repite=False):
    """reloj de un dibujo de dos partes: va por [0, corte) hasta que la voz dice la palabra y por [corte, ciclo) después;
    al llegar al final de cada parte se queda quieto, o la repite"""
    if not TT:
        return t % ciclo
    u, a, b = (t, 0, corte) if t < TT[clave] - 0.1 else (t - TT[clave] + 0.1, corte, ciclo - corte)
    return a + (u % b if repite else min(u, b - 1e-3))


def ida_vuelta(t, quieto=0.9, viaje=0.45):
    """0 -> 1 -> 0 con pausas"""
    c = 2 * (quieto + viaje)
    u = t % c
    if u < quieto:
        return 0.0
    if u < quieto + viaje:
        return smooth((u - quieto) / viaje)
    if u < 2 * quieto + viaje:
        return 1.0
    return 1 - smooth((u - 2 * quieto - viaje) / viaje)


def diagrama(tp, puntos, tinta, x0=130, y0=115, dx=44, dy=58, trastes=4, arriba=None):
    """diagrama de acorde: 6ª a la izquierda. puntos: (cuerda, traste, letra, color)"""
    x1, y1 = x0 + 5 * dx, y0 + trastes * dy
    for i in range(trastes + 1):
        tp.line([(x0, y0 + i * dy), (x1, y0 + i * dy)], 10 if i == 0 else 3, tinta)
    for i in range(6):
        tp.line([(x0 + i * dx, y0), (x0 + i * dx, y1)], 5 - i * 0.5, tinta)
    for s, m, col in arriba or ():
        x = x0 + (6 - s) * dx
        if m == "X":
            tp.line([(x - 11, y0 - 36), (x + 11, y0 - 14)], 6, col)
            tp.line([(x + 11, y0 - 36), (x - 11, y0 - 14)], 6, col)
        else:
            tp.circle(x, y0 - 25, 11, outline=col, w=5)
    for s, f, l, col in puntos:
        x, y = x0 + (6 - s) * dx, y0 + (f - 0.5) * dy
        tp.circle(x, y, 21, fill=col)
        tp.text(x, y, l, "arialblack", 24, WHITE)


def mastil(tp, w, puntos, tinta, primero=1, trastes=5, y0=105, dy=36, x0=45):
    """mástil acostado: 1ª cuerda arriba, 6ª abajo. puntos: (cuerda, traste, letra, color)"""
    x1, y1 = w - 25, y0 + 5 * dy
    dx = (x1 - x0) / trastes
    tp.rect(x0, y0 - 14, x1, y1 + 14, fill=(105, 65, 40), r=6)
    for i in range(trastes + 1):
        x = x0 + i * dx
        tp.line([(x, y0 - 14), (x, y1 + 14)], 9 if i == 0 and primero == 1 else 5, (225, 225, 230))
        if i < trastes:
            tp.text(x + dx / 2, y1 + 40, str(primero + i), "arialblack", 26, tinta)
    for s in range(6):
        tp.line([(x0, y0 + s * dy), (x1, y0 + s * dy)], 2 + s * 0.7, (235, 215, 170))
    for s, f, l, col in puntos:
        x, y = x0 + (f - primero + 0.5) * dx, y0 + (s - 1) * dy
        tp.circle(x, y, 19, fill=col, outline=WHITE, w=3)
        if l:
            tp.text(x, y, l, "arialblack", 21, WHITE)


# ---------- piezas sueltas para los dibujos (desde el #166) ----------
def tit(tp, w, s, col, y=46, m=46):
    """título de la tarjeta: se achica solo para entrar"""
    tp.text(w / 2, y, s, "arialblack", min(m, (w - 46) / (0.7 * len(s))), col)


def nota(tp, x, y, s, col):
    """corchea; x, y = cabeza"""
    tp.circle(x, y, 13 * s, fill=col)
    tp.line([(x + 11 * s, y), (x + 11 * s, y - 52 * s), (x + 30 * s, y - 36 * s)], max(3, 6 * s), col)


def notas(tp, t, x0, x1, y0, y1, n, col, s=0.8):
    """notas que suben y se van, siempre de la más baja de las dos alturas a la más alta"""
    y0, y1 = max(y0, y1), min(y0, y1)
    for j in range(n):
        u = (t * 0.45 + j / n) % 1
        k = s * min(1, u * 5, (1 - u) * 5)
        if k > 0.1:
            nota(tp, x0 + (x1 - x0) * ((j * 0.62) % 1) + 14 * math.sin(u * 7 + j), y0 + (y1 - y0) * u, k, col)


def vibra(tp, x0, x1, y, a, t, g, col, v=42):
    """cuerda acostada que vibra con amplitud a"""
    tp.line([(x0 + (x1 - x0) * j / 40, y + a * math.sin(math.pi * j / 40) * math.sin(j * 0.7 + t * v)) for j in range(41)], g, col)


def onda(tp, x0, x1, y, a, t, col, g=6, freq=0.06, corte=0):
    pts = []
    for x in range(int(x0), int(x1) + 1, 4):
        s = math.sin((x - x0) * freq - t * 9)
        if corte:
            s = max(-corte, min(corte, s)) / corte
        pts.append((x, y + a * s))
    tp.line(pts, g, col)


def corazon(tp, x, y, r, col):
    tp.poly([(x + r * 0.0625 * 16 * math.sin(a) ** 3,
              y - r * 0.0625 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)))
             for a in [i * math.pi / 24 for i in range(48)]], fill=col)


def pua(tp, x, y, s, col, borde=None, ang=0):
    pts = [(0, 34), (-15, 12), (-28, -14), (-24, -27), (0, -32), (24, -27), (28, -14), (15, 12)]
    q = math.radians(ang)
    tp.poly([(x + s * (a * math.cos(q) - b * math.sin(q)), y + s * (a * math.sin(q) + b * math.cos(q))) for a, b in pts],
            fill=col, outline=borde, w=4)


def rollo(tp, x0, y0, x1, y1, lineas, col=(60, 40, 20), size=34):
    """pergamino con texto"""
    papel, sombra = (244, 226, 184), (205, 175, 120)
    tp.rect(x0, y0, x1, y1, fill=papel)
    for y in (y0, y1):
        tp.rect(x0 - 16, y - 15, x1 + 16, y + 15, fill=sombra, outline=(120, 85, 45), w=4, r=14)
    dy = (y1 - y0 - 40) / max(1, len(lineas))
    for i, s in enumerate(lineas):
        tp.text((x0 + x1) / 2, y0 + 20 + dy * (i + 0.5), s, "arialblack", min(size, (x1 - x0 - 24) / (0.7 * len(s))), col)


def trompeta(tp, x, y, s, col, borde, ang=0):
    q = math.radians(ang)

    def p(a, b):
        return (x + s * (a * math.cos(q) - b * math.sin(q)), y + s * (a * math.sin(q) + b * math.cos(q)))
    tp.line([p(-110, 0), p(70, 0)], 18 * s, borde)
    tp.poly([p(40, -8), p(95, -20), p(125, -46), p(125, 46), p(95, 20), p(40, 8)], fill=col, outline=borde, w=5)
    tp.line([p(-108, 0), p(60, 0)], 9 * s, col)
    tp.circle(*p(-114, 0), 12 * s, fill=col, outline=borde, w=4)


def rayos(tp, x, y, r0, r1, n, col, t, g=6):
    for j in range(n):
        q = 2 * math.pi * j / n + t * 0.6
        tp.line([(x + r0 * math.cos(q), y + r0 * math.sin(q)), (x + r1 * math.cos(q), y + r1 * math.sin(q))], g, col)


def carita(tp, x, y, r, col, feliz=1.0, borde=(30, 30, 40)):
    """feliz de -1 a 1"""
    tp.circle(x, y, r, fill=col, outline=borde, w=5)
    for s in (-1, 1):
        tp.circle(x + s * r * 0.36, y - r * 0.2, r * 0.11, fill=borde)
    tp.line([(x + r * 0.5 * k / 6, y + r * 0.38 + feliz * r * 0.26 * (1 - (k / 6) ** 2) - feliz * r * 0.08) for k in range(-6, 7)], r * 0.1, borde)


def lerp3(a, b, k):
    k = max(0, min(1, k))
    return tuple(int(x + (y - x) * k) for x, y in zip(a, b))


def giro(x, y, s=1.0, ang=0):
    """para dibujar piezas giradas: devuelve f(a, b), que lleva puntos propios a la tarjeta"""
    q = math.radians(ang)
    c, n = math.cos(q) * s, math.sin(q) * s
    return lambda a, b: (x + a * c - b * n, y + a * n + b * c)


def disco(tp, x, y, r, col, t, vueltas=0.5):
    """vinilo que gira"""
    tp.circle(x, y, r, fill=(20, 20, 26), outline=(70, 70, 82), w=3)
    for k in (0.84, 0.68, 0.52):
        tp.circle(x, y, r * k, outline=(62, 62, 74), w=2)
    q = t * vueltas * 2 * math.pi
    for d in (0, math.pi):
        tp.line([(x + r * k * math.cos(q + d + j), y + r * k * math.sin(q + d + j)) for k, j in ((0.44, 0), (0.92, 0.06))], 4, (110, 110, 126))
    tp.circle(x, y, r * 0.36, fill=col)
    tp.circle(x + r * 0.22 * math.cos(q), y + r * 0.22 * math.sin(q), r * 0.055, fill=WHITE)
    tp.circle(x, y, r * 0.05, fill=(20, 20, 26))


def oscuro(borde):
    """color de ojos y boca: el del borde, salvo que el borde sea claro (sobre la piel no se verían)"""
    return borde if sum(borde[:3]) < 390 else (34, 34, 44)


def monigote(tp, x, y, s, ropa, pelo=(52, 34, 26), piel=(236, 188, 150), brazos=(18, 18), boca=0.0, borde=(28, 28, 38), pant=None, espalda=False):
    """personita genérica de apoyo (no es el conductor). x, y = pies; brazos en grados: 0 colgando, 90 al costado, 180 arriba"""
    pant = pant or tuple(int(c * 0.45) for c in ropa)
    for g, dx in ((5 * s, 1), (0, 0)):
        o = bool(dx)
        for d in (-1, 1):
            tp.line([(x + d * 9 * s, y - 46 * s), (x + d * 10 * s, y - 4 * s)], 14 * s + g, borde if o else pant)
        for d, a in zip((-1, 1), brazos):
            q = math.radians(a)
            x0, y0 = x + d * 18 * s, y - 84 * s
            x1, y1 = x0 + d * 36 * s * math.sin(q), y0 + 36 * s * math.cos(q)
            tp.line([(x0, y0), (x1, y1)], 11 * s + g, borde if o else ropa)
            tp.circle(x1, y1, 7 * s + g / 2, fill=borde if o else piel)
        tp.rect(x - 21 * s - g / 2, y - 96 * s - g / 2, x + 21 * s + g / 2, y - 38 * s + g / 2, fill=borde if o else ropa, r=11 * s)
        tp.circle(x, y - 116 * s, 20 * s + g / 2, fill=borde if o else (pelo if espalda else piel))
    if espalda:
        return
    tp.poly([(x + 20.5 * s * math.cos(a), y - 116 * s + 20.5 * s * math.sin(a)) for a in [math.pi + 0.12 + i * (math.pi - 0.24) / 14 for i in range(15)]]
            + [(x + 10 * s, y - 124 * s), (x - 6 * s, y - 126 * s)], fill=pelo)
    for d in (-1, 1):
        tp.circle(x + d * 7 * s, y - 116 * s, 2.4 * s, fill=oscuro(borde))
    if boca > 0.06:
        tp.ellipse(x - 5 * s, y - 107 * s - 5 * s * boca, x + 5 * s, y - 107 * s + 5 * s * boca, fill=(120, 30, 40))
    else:
        tp.line([(x - 5 * s, y - 107 * s), (x, y - 105 * s), (x + 5 * s, y - 107 * s)], 2.4 * s, oscuro(borde))


def teclado(tp, x0, y0, x1, y1, n, activas=(), col=(255, 150, 60), borde=(28, 28, 38)):
    """piano de frente, n teclas blancas; activas = índices de teclas blancas apretadas"""
    a = (x1 - x0) / n
    for i in range(n):
        tp.rect(x0 + i * a, y0, x0 + (i + 1) * a, y1, fill=col if i in activas else WHITE, outline=borde, w=3, r=4)
    for i in range(n - 1):
        if i % 7 not in (2, 6):
            tp.rect(x0 + (i + 1) * a - a * 0.3, y0, x0 + (i + 1) * a + a * 0.3, y0 + (y1 - y0) * 0.6, fill=(26, 26, 32), r=4)


def libro(tp, x, y, s, lineas, tapa, hoja=(252, 246, 228), tinta=(60, 44, 30), size=26):
    """libro abierto, con texto en las dos hojas: lineas = (izquierda, derecha), cada una lista de renglones"""
    tp.poly([(x - 172 * s, y - 92 * s), (x, y - 76 * s), (x + 172 * s, y - 92 * s), (x + 172 * s, y + 96 * s), (x, y + 112 * s), (x - 172 * s, y + 96 * s)], fill=tapa)
    for d in (-1, 1):
        tp.poly([(x, y - 82 * s), (x + d * 80 * s, y - 104 * s), (x + d * 160 * s, y - 98 * s), (x + d * 160 * s, y + 82 * s), (x + d * 80 * s, y + 76 * s), (x, y + 98 * s)], fill=hoja)
        ls = lineas[0 if d < 0 else 1]
        for i, l in enumerate(ls):
            yy = y + (i - (len(ls) - 1) / 2) * 38 * s
            if l:
                tp.text(x + d * 81 * s, yy, l, "arialblack", min(size, 138 / (0.7 * len(l))) * s, tinta)
            else:
                tp.line([(x + d * 26 * s, yy), (x + d * 138 * s, yy)], 4 * s, (206, 194, 168))
    tp.line([(x, y - 82 * s), (x, y + 98 * s)], 4 * s, (190, 176, 146))


def cartel(tp, x, y, w, h, s, fondo, col, ang=0, size=40, borde=None):
    """cartelito girado con texto"""
    f = giro(x, y, 1, ang)
    tp.poly([f(-w / 2, -h / 2), f(w / 2, -h / 2), f(w / 2, h / 2), f(-w / 2, h / 2)], fill=fondo, outline=borde, w=5)
    tp.text(x, y, s, "arialblack", min(size, (w - 16) / (0.7 * len(s))), col)


def suave(pts, n=6):
    """puntos de una silueta cerrada con curvas (Catmull-Rom) en vez de esquinas"""
    m, out = len(pts), []
    for i in range(m):
        a, b, c, d = pts[i - 1], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        for k in range(n):
            u = k / n
            out.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u
                                    + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u ** 3) for j in (0, 1)))
    return out


def zapatilla(tp, x, y, s, ang, col, borde):
    """zapatilla de costado mirando a la derecha; (x, y) es el talón apoyado y ang la levanta"""
    f = giro(x, y, s, ang)
    cuerpo = suave([f(-4, -8), f(-7, -34), f(-2, -56), f(10, -60), f(26, -57), f(34, -42), f(52, -31), f(76, -25), f(89, -15), f(88, -7)])
    tp.poly(cuerpo, fill=col, outline=borde, w=4)
    tp.poly([f(-10, -10), f(92, -10), f(92, 0), f(-10, 0)], fill=WHITE, outline=borde, w=3)
    for i in range(3):
        a, b = f(33 + i * 9, -47 + i * 5.5), f(27 + i * 9, -33 + i * 5)
        tp.line([a, b], 4, WHITE)
    tp.line([f(0, -44), f(20, -42)], 4, WHITE)


def figura(tp, x, y, s, ropa, pelo=(60, 38, 30), piel=(238, 194, 158), brazos=(18, 18), codos=(0, 0), boca=0.0, borde=(28, 28, 38),
           falda="corta", largo=True, pant=None, manga=None, barba=None, sombrero=None, guita=None, paso_=0.0, gira=0.0, lentes=False, ojos=True,
           faja=None, panio=None, corona=None):
    """persona de frente, más detallada que monigote; (x, y) = pies, s=1 son unos 205 px de alto.
    falda: "corta", "larga" (hasta el piso) o None (pantalón); brazos: 0 colgando, 90 al costado, 180 arriba; codos: suma al antebrazo.
    guita: tipo de guitarra ("criolla", "acustica", "electrica"…) o None. boca < 0: triste.
    Para historias bíblicas: faja (cinturón de tela), panio (paño en la cabeza) y corona, cada uno con su color. Devuelve las dos manos."""
    G = lambda v, m=2: max(m, v * s)
    Q = lambda a, b: (x + a * s, y + b * s)
    manga = manga or ropa
    hx = gira * 5
    if panio:
        tp.poly(suave([Q(-31 + hx, -122), Q(-40 + hx, -160), Q(-29 + hx, -200), Q(0 + hx, -212), Q(29 + hx, -200), Q(40 + hx, -160), Q(31 + hx, -122)]), fill=panio, outline=borde, w=G(4))
    elif largo:
        tp.poly(suave([Q(-28 + hx, -124), Q(-37 + hx, -160), Q(-26 + hx, -198), Q(0 + hx, -209), Q(26 + hx, -198), Q(37 + hx, -160), Q(28 + hx, -124)]), fill=pelo, outline=borde, w=G(4))
    for d in (-1, 1):
        q = paso_ * d
        if falda is None:
            tp.line([Q(d * 13, -74), Q(d * 15 + q, -8)], G(25), borde)
            tp.line([Q(d * 13, -74), Q(d * 15 + q, -10)], G(17), pant or (44, 48, 66))
        elif falda == "corta":
            tp.line([Q(d * 11, -76), Q(d * 12 + q, -6)], G(17), borde)
            tp.line([Q(d * 11, -76), Q(d * 12 + q, -7)], G(10), piel)
        if falda != "larga":
            a, b = Q(d * 15 + q, -4)
            tp.ellipse(a - G(12), b - G(6), a + G(12), b + G(6), fill=borde)
    if falda == "corta":
        cu = [(-20, -146), (20, -146), (22, -106), (41, -60), (-41, -60), (-22, -106)]
    elif falda == "larga":
        cu = [(-20, -146), (20, -146), (22, -106), (36, -54), (46 + paso_, -3), (-46 + paso_, -3), (-36, -54), (-22, -106)]
    else:
        cu = [(-30, -64), (-33, -122), (-15, -146), (15, -146), (33, -122), (30, -64)]
    tp.poly(suave([Q(*c) for c in cu]), fill=ropa, outline=borde, w=G(5))
    if faja:
        tp.poly([Q(-25, -102), Q(25, -102), Q(27, -88), Q(-27, -88)], fill=faja, outline=borde, w=G(3))
    hom = 21 if falda else 27
    manos = []
    if guita:
        guitar(tp, x + 4 * s, y - 88 * s, 0.37 * s, 66, guita)
        cad = [[Q(-hom, -130), Q(-54, -94), Q(-12, -82 + brazos[0] * 0.12)], [Q(hom, -130), Q(52, -100), Q(74, -118)]]
    else:
        cad = []
        for d, a, c in ((-1, brazos[0], codos[0]), (1, brazos[1], codos[1])):
            a1, a2 = math.radians(a), math.radians(a + c)
            e = (d * (hom + 35 * math.sin(a1)), -130 + 35 * math.cos(a1))
            cad.append([Q(d * hom, -130), Q(*e), Q(e[0] + d * 34 * math.sin(a2), e[1] + 34 * math.cos(a2))])
    for c in cad:
        tp.line(c, G(18), borde)
        tp.line(c, G(11), manga)
        tp.circle(c[2][0], c[2][1], G(8), fill=piel, outline=borde, w=G(3))
        manos.append(c[2])
    tp.circle(*Q(hx, -174), G(27), fill=piel, outline=borde, w=G(4))
    if barba:
        tp.poly(suave([Q(-26 + hx, -174), Q(-23 + hx, -150), Q(0 + hx, -138), Q(23 + hx, -150), Q(26 + hx, -174), Q(12 + hx, -164), Q(-12 + hx, -164)]), fill=barba, outline=borde, w=G(3))
    tp.poly(suave([Q(-29 + hx, -168), Q(-31 + hx, -190), Q(-14 + hx, -207), Q(14 + hx, -207), Q(31 + hx, -190), Q(29 + hx, -168), Q(17 + hx, -188), Q(-4 + hx, -193), Q(-19 + hx, -185)]), fill=pelo, outline=borde, w=G(3))
    if panio:
        tp.poly(suave([Q(-32 + hx, -164), Q(-35 + hx, -190), Q(-16 + hx, -212), Q(16 + hx, -212), Q(35 + hx, -190), Q(32 + hx, -164), Q(23 + hx, -186), Q(0 + hx, -192), Q(-23 + hx, -186)]), fill=panio, outline=borde, w=G(3))
        tp.line([Q(-31 + hx, -189), Q(-15 + hx, -198), Q(15 + hx, -198), Q(31 + hx, -189)], G(5), faja or borde)
    if corona:
        tp.poly([Q(-27 + hx, -190), Q(-30 + hx, -224), Q(-15 + hx, -208), Q(0 + hx, -229), Q(15 + hx, -208), Q(30 + hx, -224), Q(27 + hx, -190)], fill=corona, outline=borde, w=G(3))
        for d in (-1, 0, 1):
            tp.circle(*Q(d * 15 + hx, -198), G(3.4), fill=(214, 60, 70))
    if sombrero:
        tp.poly(suave([Q(-19 + hx, -190), Q(-16 + hx, -219), Q(16 + hx, -219), Q(19 + hx, -190)]), fill=sombrero, outline=borde, w=G(3))
        tp.ellipse(*Q(-44 + hx, -199), *Q(44 + hx, -183), fill=sombrero, outline=borde, w=G(3))
    m = hx * 1.6
    osc = oscuro(borde)
    for d in (-1, 1):
        if ojos:
            tp.circle(*Q(d * 9 + m, -172), G(3.2), fill=osc)
        else:
            tp.arc(*Q(d * 9 + m, -174), G(5), 10, 170, G(2.6), osc)
        if lentes:
            tp.circle(*Q(d * 11 + m, -172), G(9), outline=osc, w=G(3))
    if boca > 0.05:
        a, b = Q(m, -157)
        tp.ellipse(a - G(6), b - G(2 + 3 * boca), a + G(6), b + G(2 + 5 * boca), fill=(170, 44, 54), outline=osc, w=G(2))
    elif boca < 0:
        tp.arc(*Q(m, -151), G(8), 210, 330, G(3), osc if barba is None else (250, 236, 226))
    else:
        tp.arc(*Q(m, -163), G(8), 25, 155, G(3), osc if barba is None else (250, 236, 226))
    return manos


def lira(tp, x, y, s, col, borde, ang=0, t=0.0, cuerdas=(250, 240, 214)):
    """arpa chica de mano (el kinor de David); (x, y) = centro, s=1 son unos 100 px de alto; pasándole t vibran las cuerdas"""
    f, G = giro(x, y, s, ang), lambda v: max(1.6, v * s)
    for g, c in ((13, borde), (7, col)):
        for d in (-1, 1):
            tp.line([f(d * 14, 32), f(d * 31, 18), f(d * 38, -8), f(d * 35, -30), f(d * 28, -48)], G(g), c)
        tp.line([f(-37, -47), f(37, -47)], G(g), c)
    for i in range(6):
        u = -19 + i * 7.6
        tp.line([f(u, -44), f(u * 0.85 + (1.8 * math.sin(t * 40 + i) if t else 0), -6), f(u * 0.7, 30)], G(2), cuerdas)
    tp.poly([f(-25, 22), f(25, 22), f(18, 45), f(-18, 45)], fill=col, outline=borde, w=G(4))
