"""503 La mano que abarcaba doce teclas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=503, nombre='La mano que abarcaba doce teclas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 66),
           texto='¡Este pianista llegaba a doce teclas blancas con una sola mano! Era Serguéi Rajmáninov. Vos, con suerte, llegás a ocho o nueve. Por eso sus acordes son gigantes. ¿Y si tenés la mano chica? Tocá las notas de a una, bien rápido: se llama arpegiar. ¡En la guitarra también sirve! ¿Hasta dónde llega tu mano?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("vos", "arp"), 2.2)
    B = (52, 26, 22)
    P.tit(tp, w, ("ÉL: 12 TECLAS", "VOS: 8 O 9", "UNA POR UNA")[k], (150, 40, 30), m=42)
    tp.rect(40, 82, 440, 360, fill=(250, 238, 214))
    n = 14
    x0, x1, y0, y1 = 48, 432, 226, 352
    a_ = (x1 - x0) / n
    if TT:
        e = P.paso(t, TT, "vos", dur=0.6)
    else:
        e = 0.0 if k == 0 else 1.0
    fin = 11 - 3 * smooth(e)
    acorde = (0, 4, 7, 9, 11) if k == 0 else (0, 2, 4, 6, 8)
    act = acorde if k < 2 else (acorde[int(t * 7) % 5],)
    for i in range(n):
        on = (i - 1) in act
        tp.rect(x0 + i * a_, y0, x0 + (i + 1) * a_ - 2, y1 + 0, fill=(250, 190, 90) if on else (255, 255, 252), outline=B, w=3, r=4)
    for i in range(n - 1):
        if i % 7 in (0, 1, 3, 4, 5):
            xx = x0 + (i + 1) * a_ - 1
            tp.rect(xx - 8, y0, xx + 8, y0 + 74, fill=(40, 28, 30), r=3)
    # la mano: palma y cinco dedos abiertos
    izq = x0 + 1.5 * a_
    der = izq + fin * a_
    cx = (izq + der) / 2
    py = 142
    ab = (der - izq) / 2
    P_ = [(izq, 258)] + [(izq + (der - izq) * u_, 246 - 8 * math.sin(math.pi * u_)) for u_ in (0.3, 0.52, 0.75)] + [(der, 258)]
    bas = [(cx - 40, py + 26), (cx - 26, py + 34), (cx - 4, py + 38), (cx + 18, py + 34), (cx + 38, py + 24)]
    piel = (240, 202, 166)
    tp.rect(cx - 30, 84, cx + 30, py + 10, fill=(60, 60, 84), outline=B, w=5)
    tp.rect(cx - 34, 106, cx + 34, 122, fill=(250, 250, 250), outline=B, w=4, r=4)
    for c_, g_ in ((B, 27), (piel, 19)):
        for i in range(5):
            up = 0
            if k == 2 and i != int(t * 7) % 5:
                up = -14
            q = P_[i]
            mx = (bas[i][0] + q[0]) / 2 + (-12 if i == 0 else 12 if i == 4 else 0)
            my = (bas[i][1] + q[1]) / 2 - 14
            tp.line([bas[i], (mx, my + up * 0.5), (q[0], q[1] + up)], g_, c_)
            tp.circle(q[0], q[1] + up, g_ / 2, fill=c_)
        tp.poly(P.suave([(cx - 46, py - 6), (cx + 46, py - 6), (cx + 48, py + 34), (cx, py + 48), (cx - 48, py + 34)]), fill=c_) if c_ == piel else tp.poly(P.suave([(cx - 50, py - 10), (cx + 50, py - 10), (cx + 52, py + 37), (cx, py + 53), (cx - 52, py + 37)]), fill=c_)
    # medida
    tp.line([(izq, 330), (der, 330)], 5, (190, 50, 40))
    for q, s in ((izq, 1), (der, -1)):
        tp.poly([(q - s * 2, 330), (q + s * 13, 322), (q + s * 13, 338)], fill=(190, 50, 40))
    tp.rect(cx - 25, 314, cx + 25, 346, fill=(190, 50, 40), outline=B, w=3, r=7)
    tp.text(cx, 330, str(int(round(fin)) + 1), "arialblack", 25, WHITE)
    if k == 2:
        P.notas(tp, t, 60, 130, 210, 100, 3, (190, 50, 40), 0.8)
        P.notas(tp, t + 0.5, 340, 420, 210, 100, 3, (190, 50, 40), 0.8)


SPEC = P.spec(
    503, "lacre", "vals", ['UNA SOLA MANO', 'ABARCABA', '12 TECLAS'], 'Serguei', 'doce', '¡DOCE!',
    fondos=[(None, 90), ('acordes', 91), ('guitarra', 88)],
    poses=[(None, 'señala'), ('doce', 'susto'), ('Serguei', 'explica'), ('chica', 'explica'), ('sirve', 'festeja'), ('llega tu', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Serguei', 'chica', 'RAJMÁNINOV:', '12 TECLAS BLANCAS'), ('chica', 'guitarra', '¿MANO CHICA?', 'ARPEGIÁ'), ('guitarra', 'Hasta', 'EN LA GUITARRA', 'TAMBIÉN SIRVE')],
    preg=('Hasta', '¿Hasta dónde', 'llega tu mano?'),
    lado='der', transicion='fundido', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'vos': 'Vos', 'arp': 'Toca las'})
