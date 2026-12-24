"""340 El videojuego que entró a la biblioteca."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=340, nombre='El videojuego que entró a la biblioteca', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 60),
           texto='¡La música de Mario Bros está guardada en la Biblioteca del Congreso de Estados Unidos! La compuso Koji Kondo, en mil novecientos ochenta y cinco, para una consola con apenas cinco canales de sonido. En dos mil veintitrés fue la primera música de un videojuego en entrar al registro. ¿La tarareaste recién?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "NIVEL 1", AC)
    s = 9
    for i in range(48):
        for k in range(3):
            c = (190, 104, 52) if (i + k * 2) % 4 else (120, 60, 30)
            tp.rect(24 + i * s, 328 + k * s, 24 + i * s + s - 1, 328 + k * s + s - 1, fill=c)
    v = (t * 1.25) % 1
    alto = 4 * v * (1 - v)
    golpe = max(0, 1 - abs(v - 0.5) * 7)
    for j, x in enumerate((168, 222, 276)):
        y = 158 - (12 * golpe if j == 1 else 0)
        tp.rect(x, y, x + 52, y + 52, fill=(255, 190, 50) if j == 1 else (206, 116, 58), outline=(20, 28, 22), w=4)
        if j == 1:
            tp.circle(x + 20, y + 36, 7, fill=(120, 60, 10))
            tp.rect(x + 24, y + 12, x + 29, y + 36, fill=(120, 60, 10))
            tp.rect(x + 24, y + 12, x + 39, y + 18, fill=(120, 60, 10))
        else:
            tp.line([(x, y + 26), (x + 52, y + 26)], 3, (120, 60, 30))
            tp.line([(x + 26, y), (x + 26, y + 26)], 3, (120, 60, 30))
    px = ["..RRRRR...", ".RRRRRRRR.", ".MMPPNP...", "MPMPPPNPP.", ".MPPPPNN..", "..PPPPP...", ".AABAAB...", "AAABBBBAA.", "PPBBBBBBPP", "..BB..BB..", ".MMM..MMM."]
    col = {"R": (70, 130, 240), "M": (90, 52, 28), "P": (244, 200, 156), "N": (30, 24, 24), "A": (255, 150, 60), "B": (60, 180, 110)}
    x0, y0 = 248 - 35, 251 - 40 * alto + 0
    for r, fila in enumerate(px):
        for q, ch in enumerate(fila):
            if ch in col:
                tp.rect(x0 + q * 7, y0 + r * 7, x0 + q * 7 + 7, y0 + r * 7 + 7, fill=col[ch])
    if v > 0.5:
        k = (v - 0.5) / 0.5
        P.nota(tp, 246 + 40 * k, 140 - 6 * math.sin(math.pi * k), 0.9, AC)
    for j in range(3):
        k = abs(math.cos(t * 4 + j))
        tp.ellipse(82 + j * 0 - 15 * k, 128 + j * 58 - 18, 82 + 15 * k, 128 + j * 58 + 18, fill=(255, 214, 70), outline=(150, 100, 20), w=3)
    tp.rect(372, 236, 424, 328, fill=(60, 190, 90), outline=(20, 28, 22), w=4)
    tp.rect(362, 214, 434, 242, fill=(60, 190, 90), outline=(20, 28, 22), w=4)
    tp.rect(380, 246, 390, 326, fill=(150, 236, 150))
    tp.text(398, 120, "x%02d" % (int(t * 4) % 100), "arialblack", 34, (255, 214, 70))


SPEC = P.spec(
    340, "lima", "pop", ['LA MÚSICA DE', 'MARIO ENTRÓ A LA', 'BIBLIOTECA'], 'La compuso', 'Congreso', '¡EN SERIO!',
    fondos=[(None, 141), ('para una', 119), ('En dos', 107)],
    poses=[(None, 'señala'), ('Congreso', 'susto'), ('La compuso', 'explica'), ('para una', 'explica'), ('En dos', 'festeja'), ('La tarareaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La compuso', 'para una', 'KOJI KONDO,', '1985'), ('para una', 'En dos', 'SOLO CINCO CANALES', 'DE SONIDO'), ('En dos', 'La tarareaste', 'LA PRIMERA DE', 'UN VIDEOJUEGO')],
    preg=('La tarareaste', '¿La tarareaste', 'recién?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
