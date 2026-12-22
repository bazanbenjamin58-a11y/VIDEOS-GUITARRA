"""136 Mi universo en guitarra con 4 acordes — estrofa en Sol (solo progresión, sin melodía ni letra)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=136,
    tipo='acordes',
    cierre='GUARDALO Y PRACTICALO',
    compas=4,
    titulo='MI UNIVERSO',
    bajada='CON 4 ACORDES',
    bpm=80,
    estilo='pop',
    cuerpo=(60, 50, 90),
    luces=((60, 30, 130), (20, 60, 120)),
    acordes='SOL:4 DO:2 SOL:2 LA_m:4 RE:4 SOL:4 DO:2 SOL:2 LA_m:4 RE:4 ',
    golpes=((0, 'd'), (2, 'd'), (3, 'd'), (3.5, 'u')))
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/136 Mi universo en guitarra con 4 acordes.mp4")
