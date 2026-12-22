"""129 Tu nombre levantaré con 3 acordes — acordes de la estrofa, en Sol (solo progresión, sin la melodía)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=129,
    tipo='acordes',
    titulo='TU NOMBRE LEVANTARÉ',
    bajada='CON 3 ACORDES',
    cierre='GUARDALO Y PRACTICALO',
    bpm=88,
    estilo='pop',
    compas=4,
    luces=((150, 90, 30), (30, 90, 120)),
    acordes='SOL:2 DO:2 RE:2 DO:2 SOL:2 DO:2 RE:2 DO:2 SOL:2 DO:2 RE:2 DO:2 SOL:2 DO:2 RE:2 DO:2',
    golpes=((0, 'd'), (1, 'd'), (1.5, 'u'), (2, 'd'), (3, 'd'), (3.5, 'u')))
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/129 Tu nombre levantaré con 3 acordes.mp4")
