"""594 El Spotify de los barrios."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=594, nombre='El Spotify de los barrios', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 80),
           texto='¡Este fue el Spotify de los barrios! Es un organito: una caja con manivela, y adentro, un cilindro lleno de púas. Cada púa abre un tubo, y suena una nota. ¿Querías otras canciones? ¡Había que cambiarle el cilindro! Así se paseó el tango por las calles de Buenos Aires, cuando casi nadie tenía música en casa. ¿Viste uno alguna vez?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "p"), 2.3)
    B = (64, 38, 24)
    P.tit(tp, w, ("DALE A LA MANIVELA", "CADA PÚA, UNA NOTA", "PASABA EL TANGO")[k], AC, m=42)
    s = math.sin(t * 2)
    if k == 1:
        tp.rect(40, 82, 440, 360, fill=(250, 226, 176))
        tp.rect(70, 226, 410, 330, fill=(200, 134, 80), outline=B, w=5, r=12)
        for i in range(1, 8):
            tp.line([(70 + i * 42.5, 230), (70 + i * 42.5, 326)], 2, (170, 106, 60))
        g = (t * 26) % 24
        son = set()
        for i in range(8):
            x = 91 + i * 42.5
            for j in range(-1, 5):
                if (i * 5 + (j - int(t * 26 // 24)) * 3) % 7 < 2:
                    y = 226 + j * 24 + g
                    if 232 < y < 324:
                        tp.circle(x, y, 6, fill=(255, 230, 150), outline=B, w=2.6)
                    if 224 < y < 246:
                        son.add(i)
        tp.line([(410, 278), (430, 278)], 12, B)
        for i in range(8):
            x = 91 + i * 42.5
            h = 74 - i * 5
            on = i in son
            tp.rect(x - 13, 196 - h, x + 13, 196, fill=(255, 206, 90) if on else (214, 180, 130), outline=B, w=4, r=4)
            tp.rect(x - 7, 178, x + 7, 186, fill=B)
            tp.line([(x, 200), (x, 222 - (8 if on else 0))], 5, B)
            if on:
                P.nota(tp, x - 4, max(128, 196 - h - 4), 0.62, (190, 60, 50))
    else:
        tp.rect(40, 82, 440, 360, fill=(246, 206, 150) if k == 0 else (90, 100, 150))
        for i, c in enumerate(((214, 100, 80), (90, 150, 170), (230, 180, 90))):
            x = 40 + i * 134
            tp.rect(x, 116 + 14 * (i % 2), x + 133, 322, fill=c if k == 0 else tuple(int(v_ * 0.6) for v_ in c), outline=B, w=3)
            for d in (24, 80):
                tp.rect(x + d, 140 + 14 * (i % 2), x + d + 30, 186 + 14 * (i % 2), fill=(255, 236, 170) if k else (240, 244, 250), outline=B, w=3)
        tp.rect(40, 318, 440, 360, fill=(170, 160, 160) if k == 0 else (110, 106, 124))
        ma = P.figura(tp, 118, 350, 1.0, (70, 90, 120), pelo=(210, 206, 200), brazos=(24, 62 + 14 * math.sin(t * 5)), codos=(20, 34), boca=0.8, falda=None, largo=False, pant=(80, 70, 80), sombrero=(60, 50, 60), borde=B)
        tp.line([(208, 262), (184, 262)], 9, B)
        a = t * 5
        hx, hy = 184 + 2 * math.cos(a), 262 + 24 * math.sin(a)
        tp.line([(184, 262), (hx, hy)], 9, B)
        tp.circle(hx - 6, hy, 9, fill=(200, 60, 50), outline=B, w=3)
        tp.rect(208, 214, 330, 306, fill=(176, 70, 54), outline=B, w=5, r=6)
        tp.rect(220, 226, 318, 268, fill=(250, 226, 170), outline=B, w=3)
        for i in range(6):
            tp.rect(226 + i * 15, 230 + (i % 3) * 4, 236 + i * 15, 264, fill=(214, 160, 70), outline=B, w=2)
        tp.text(269, 288, "TANGO", "arialblack", 17, (255, 230, 150))
        for x in (232, 308):
            tp.line([(x, 306), (x, 330)], 8, B)
            tp.circle(x, 338, 16, fill=(230, 190, 110), outline=B, w=5)
        P.notas(tp, t * 0.7, 226, 312, 128, 198, 4, (190, 50, 50) if k == 0 else (255, 226, 130), 0.9)
        if k == 2:
            for j, (x, ro, pe) in enumerate(((362, (40, 40, 56), (40, 30, 30)), (408, (200, 50, 60), (70, 40, 30)))):
                P.monigote(tp, x + 3 * s, 350, 1.0, ro, pelo=pe, brazos=(70, 24) if j else (24, 70), boca=0.4, borde=B)
        else:
            for j, x in enumerate((366, 412)):
                P.monigote(tp, x, 350 - 4 * abs(math.sin(t * 5 + j)), 0.8, ((240, 180, 70), (90, 150, 110))[j], pelo=((70, 44, 34), (190, 130, 70))[j], brazos=(120, 120), boca=0.9, borde=B)


SPEC = P.spec(
    594, "lacre", "milonga", ['EL SPOTIFY', 'DE LOS', 'BARRIOS'], 'organito', 'barrios', '¿¡SPOTIFY!?',
    fondos=[(None, 98), ('cilindro', 80), ('tango', 115)],
    poses=[(None, 'señala'), ('barrios', 'susto'), ('organito', 'explica'), ('Cada pua', 'explica'), ('tango', 'festeja'), ('Viste uno', 'señala')],
    dibujo=dibujo,
    tarjetas=[('organito', 'Querias', 'EL ORGANITO:', 'PÚAS Y MANIVELA'), ('Querias', 'se paseo', 'OTROS TEMAS:', 'OTRO CILINDRO'), ('se paseo', 'Viste uno', 'EL TANGO SALIÓ', 'A LA CALLE')],
    preg=('Viste uno', '¿Viste uno', 'alguna vez?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'cilindro', 'p': 'se paseo'})
