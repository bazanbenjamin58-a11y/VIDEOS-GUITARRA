"""542 Por qué el piano tiene 88 teclas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=542, nombre='Por qué el piano tiene 88 teclas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 70),
           texto='¿Por qué el piano tiene ochenta y ocho teclas? El primero tenía cincuenta y cuatro. Los compositores pedían más y más, hasta que Steinway llegó a las ochenta y ocho, hacia mil ochocientos ochenta. Y ahí frenaron: más allá, el oído casi no distingue la nota. ¡Igual existe uno de ciento ocho! ¿Cuántas usás vos?')


def dibujo(tp, w, h, t, ki):
    B = (8, 14, 28)
    if TT:
        a = P.paso(t, TT, "p", dur=0.5)
        b = P.paso(t, TT, "s", dur=1.6)
        c = P.paso(t, TT, "c", dur=0.8)
        n = 88 if a <= 0 else 88 - 34 * a + 34 * b + 20 * c
        et = "¡RÉCORD: 108!" if c > 0.5 else "STEINWAY, 1880" if b > 0.02 else "EL PRIMERO, 1700" if a > 0.5 else "¿POR QUÉ 88?"
    else:
        q = t % 7
        n = 54 + 34 * smooth(min(1, max(0, q - 1.6) / 1.4)) + 20 * smooth(min(1, max(0, q - 4.4) / 0.8))
        et = "¡RÉCORD: 108!" if q > 4.8 else "STEINWAY, 1880" if q > 1.7 else "EL PRIMERO, 1700"
    P.tit(tp, w, et, COLOR, m=38)
    tp.rect(34, 82, 446, 360, fill=(24, 32, 56))
    bl = n * 52 / 88
    kw = min(7.0, 372 / bl)
    W = bl * kw
    x0, x1 = 240 - W / 2, 240 + W / 2
    yk0, yk1 = 262, 330
    # piano de cola visto de arriba
    tp.poly(P.suave([(x0 - 2, yk0), (x0 - 2, 210), (x0 + 2, 132), (x0 + W * 0.16, 100), (x0 + W * 0.4, 112), (x0 + W * 0.56, 168), (x0 + W * 0.8, 200), (x1 - 4, 218), (x1 + 2, yk0)]), fill=(52, 60, 92), outline=COLOR, w=5)
    cu = 16
    for i in range(cu):
        u = i / (cu - 1)
        xx = x0 + 10 + (W - 26) * u
        top = 128 + 88 * u ** 0.7 + 8
        on = int(t * 6) % cu == (i * 5) % cu
        am = 2 * math.sin(t * 60) if on else 0
        tp.line([(xx, 252), (xx + am, (252 + top) / 2), (xx, min(248, top))], 2.4 if on else 1.6, (255, 226, 130) if on else (130, 146, 190))
    tp.rect(x0 - 8, yk0 - 8, x1 + 8, yk1 + 6, fill=B, outline=COLOR, w=4)
    N = int(round(bl))
    kk = W / N
    for i in range(N):
        on = int(t * 7) % N == (i * 7) % N
        tp.rect(x0 + i * kk, yk0, x0 + (i + 1) * kk - 0.9, yk1, fill=(255, 214, 90) if on else WHITE)
    for i in range(N - 1):
        if (i + 5) % 7 in (0, 1, 3, 4, 5):
            tp.rect(x0 + (i + 1) * kk - kk * 0.32, yk0, x0 + (i + 1) * kk + kk * 0.26, yk0 + 41, fill=B)
    # contador
    tp.rect(316, 94, 438, 166, fill=(12, 18, 34), outline=COLOR, w=5, r=12)
    tp.text(377, 121, "%d" % round(n), "arialblack", 44, COLOR)
    tp.text(377, 152, "TECLAS", "arialblack", 17, WHITE)
    # flechas que empujan
    if 54.5 < n < 87.5 or 88.5 < n < 107.5:
        g = 5 * math.sin(t * 12)
        for d in (-1, 1):
            xx = 240 + d * (W / 2 + 22 + g)
            if 40 < xx < 440:
                tp.poly([(xx, 280), (xx + d * 16, 296), (xx, 312)], fill=(255, 214, 90))
    tp.text(76, 346, "GRAVE", "arialblack", 16, (150, 170, 220))
    tp.text(402, 346, "AGUDO", "arialblack", 16, (150, 170, 220))


SPEC = P.spec(
    542, "cian", "pop", ['¿POR QUÉ EL', 'PIANO TIENE', '88 TECLAS?'], 'El primero', 'ochenta', '¿POR QUÉ?',
    fondos=[(None, 90), ('compositores', 91), ('ciento ocho', 87)],
    poses=[(None, 'señala'), ('ochenta', 'susto'), ('El primero', 'explica'), ('Steinway', 'explica'), ('ciento ocho', 'festeja'), ('usas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El primero', 'compositores', 'EL PRIMERO', 'TENÍA 54'), ('compositores', 'ahi', 'HACIA 1880', 'LLEGÓ A 88'), ('ahi', 'usas', 'MÁS ALLÁ, EL OÍDO', 'SE PIERDE')],
    preg=('usas', '¿Cuántas teclas', 'usás vos?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'El primero', 's': 'Steinway', 'c': 'ciento ocho'})
