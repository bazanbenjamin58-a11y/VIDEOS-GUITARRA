"""Tablas para la revisión semanal, con lo que devolvió Windsor (get_data) en esta sesión. No pide nada por su cuenta: lee el registro de la sesión.

python3 herramientas/semana.py        respuestas de las últimas 3 horas
Pedir antes, con los mínimos campos (sin textos: el video se reconoce por la hora en que salió, `salio` en la cola):
  instagram         timestamp, media_id, media_product_type, media_views, media_reach, media_saved, media_shares, media_like_count,
                    media_reel_avg_watch_time, media_reel_skip_rate   (en tramos de 5 o 6 días: 14 días juntos dan timeout)
  facebook_organic  reels_description, blue_reels_play_count, post_video_avg_time_watched
  tiktok_organic    video_id, video_create_datetime, video_caption, video_views_count, video_average_time_watched, video_likes, video_favorites, video_new_followers"""
import collections, datetime as D, glob, json, os, re, statistics as S, sys

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tanda')]
import publica as P, orden as O

VIEJOS = {'practica': '01 02 03 04 32 33 34 48 56 110 117 120 123 151', 'equipo': '05 12 13 17 18 19 20 21 23 25 31 49 90 91 92 93',
          'historia': '54 58 59 172', 'musica': '16 66 70 71 72 96 97', 'biblia': '62 67 98 346'}
TIPO = {**{n: t for t, L in VIEJOS.items() for n in L.split()}, **O.TIPOS}
ART = D.timezone(D.timedelta(hours=-3))
limpio = lambda s: re.sub(r'\W+', '', (s or '').split('\n')[0].lower())


def textos(o):
    if isinstance(o, dict):
        for v in o.values(): yield from textos(v)
    elif isinstance(o, list):
        for v in o: yield from textos(v)
    elif isinstance(o, str) and '"status":"done"' in o: yield o


def filas(horas=3):
    """Todas las filas de get_data de las últimas horas; si una se pidió dos veces, queda la última."""
    desde, R = (D.datetime.now(D.timezone.utc) - D.timedelta(hours=horas)).isoformat()[:19], {}
    for f in glob.glob('/root/.claude/projects/*/*.jsonl'):
        if os.path.getmtime(f) < D.datetime.now().timestamp() - horas * 3600: continue
        for l in open(f):
            if '_views' not in l and '_play_count' not in l: continue
            try: o = json.loads(l)
            except ValueError: continue
            if o.get('timestamp', '') < desde: continue
            for t in textos(o):
                try: d = json.loads(t).get('data') or []
                except ValueError: continue
                for x in d:
                    k = x.get('media_id') or x.get('video_id') or x.get('reels_description')
                    if k and ('media_views' in x or 'video_views_count' in x or 'blue_reels_play_count' in x): R[k] = {**R.get(k, {}), **x}
    return list(R.values())


def main():
    C = P.lee()[1]; titulo = {v['num']: v['titulo'] for v in C}
    por_texto = {limpio(v['titulo']): v['num'] for v in C}
    por_hora = [(D.datetime.fromisoformat(v['salio']), v['num']) for v in C if v.get('salio')]

    def numero(texto, cuando):
        n = por_texto.get(limpio(texto)) or next((n for t, n in por_texto.items() if texto and limpio(texto).startswith(t)), None)  # TikTok junta los renglones
        if n or not cuando or not por_hora: return n
        dif, n = min((abs((h - cuando).total_seconds()), n) for h, n in por_hora)
        return n if dif < 1500 else None

    ig, fb, tk = [], [], []
    for x in filas():
        if 'media_views' in x:
            h = D.datetime.strptime(x['timestamp'], '%Y-%m-%dT%H:%M:%S%z').astimezone(ART)
            ig.append((h, 'carrusel' if x.get('media_product_type') == 'FEED' else numero(x.get('media_caption'), h), x))
        elif 'video_views_count' in x:
            h = D.datetime.fromisoformat(x['video_create_datetime']).replace(tzinfo=D.timezone.utc).astimezone(ART); tk.append((h, numero(x.get('video_caption'), None), x))
        else: fb.append((numero(x['reels_description'], None), x))
    print('INSTAGRAM'); G = collections.defaultdict(list); hoy = P.ahora()
    for h, n, x in sorted(ig, key=lambda r: r[0]):
        t = 'carrusel' if n == 'carrusel' else TIPO.get(n, '?')
        if hoy - h > D.timedelta(hours=8): G[t, 'última semana' if hoy - h < D.timedelta(days=7) else 'semana anterior'].append(x)
        print(f"{h:%d/%m %H:%M} #{n or '?':8} {t:9} vistas {x['media_views']:5} alcance {x['media_reach']:5} guardados {x['media_saved']:3} compartidos {x['media_shares']:3} "
              f"{(x.get('media_reel_avg_watch_time') or 0) / 1000:4.1f}s se va {100 * (x.get('media_reel_skip_rate') or 0):2.0f}% {titulo.get(n, '')[:44]}")
    print('\nPOR TEMA (sin contar las últimas 8 horas)')
    for (t, s), L in sorted(G.items()):
        a = sum(x['media_reach'] for x in L) or 1
        print(f"{t:9} {s:15} {len(L):2} piezas | vistas: mitad en {S.median(x['media_views'] for x in L):5.0f}, total {sum(x['media_views'] for x in L):6} | "
              f"cada 1.000 alcanzados: {1000 * sum(x['media_saved'] for x in L) / a:4.1f} guardados, {1000 * sum(x['media_shares'] for x in L) / a:4.1f} compartidos")
    if fb: print('\nFACEBOOK (vistas por reel)\n' + '\n'.join(f"{x['blue_reels_play_count']:5} #{n or '?':4} {TIPO.get(n, '?'):9} {titulo.get(n, '')[:50]}" for n, x in sorted(fb, key=lambda r: -r[1]['blue_reels_play_count'])))
    if tk: print('\nTIKTOK\n' + '\n'.join(f"{h:%d/%m %H:%M} #{n or '?':4} vistas {x['video_views_count']:4} | {x.get('video_average_time_watched') or 0:4.1f}s | {x.get('video_likes', 0)} me gusta, {x.get('video_favorites', 0)} guardados, {x.get('video_new_followers', 0)} seguidores" for h, n, x in sorted(tk, key=lambda r: r[0])))


if __name__ == '__main__': main()
