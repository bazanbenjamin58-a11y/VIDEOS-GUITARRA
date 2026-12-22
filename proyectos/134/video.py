"""134 No hay lugar más alto en guitarra — estrofa, llevada a Sol (solo progresión, sin melodía ni letra)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=134,
    tipo='acordes',
    cierre='GUARDALO Y PRACTICALO',
    compas=4,
    titulo='NO HAY LUGAR MÁS ALTO',
    bajada='ESTROFA: 4 ACORDES',
    bpm=72,
    estilo='pop',
    cuerpo=(40, 60, 140),
    luces=((40, 50, 150), (130, 80, 160)),
    acordes='SOL:4 RE:4 MI_m:4 DO:4 SOL:4 RE:4 MI_m:4 DO:4 ',
    golpes=((0, 'd'), (1, 'd'), (2, 'd'), (2.5, 'u'), (3, 'd'), (3.5, 'u')))
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/134 No hay lugar más alto en guitarra.mp4")
