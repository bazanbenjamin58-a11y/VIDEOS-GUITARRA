"""Prepara cada publicación de Mundo Guitarra (Instagram, página de Facebook y TikTok) y lleva la cuenta.

python3 herramientas/publica.py          vista previa: qué toca ahora y qué sigue (no cambia nada)
python3 herramientas/publica.py sale     arranca la pasada: parámetros listos para execute_action, anota "enviando" y lo sube a GitHub
python3 herramientas/publica.py marca instagram 117 facebook 117 123 tiktok 117     anota lo confirmado y lo sube
python3 herramientas/publica.py reserva 210 158     los guarda para una colaboración: no salen hasta usar `colab` o `suelta`
python3 herramientas/publica.py colab 210 usuario   el otro aceptó: sale en la próxima pasada con la invitación de colaborador
python3 herramientas/publica.py suelta 210          vuelve a la cola común, primero en salir
Claves: número de video, id de carrusel (carruseles.json) o historia_NN (historias.json).
Estados: pendiente > enviando > publicado. En TikTok: enviando > enviado > publicado, cuando tiktok_audio.py comprobó el sonido (o audio_mal).
No publica nada por sí sola: eso lo hace Claude con Windsor. Horas en hora de Argentina."""
import ast, datetime as D, json, os, re, subprocess, sys, time

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
COLA, CARRUSELES, HISTORIAS, PASADA = (os.path.join(RAIZ, f) for f in ('cola_publicacion.json', 'carruseles.json', 'historias.json', 'pasada.json'))
HORAS = ['09:47', '12:47', '15:47', '18:47', '20:47', '22:47']
CUENTA = {'instagram': ('instagram', '17841427154665383'), 'facebook': ('facebook_organic', '1477187898804599'),
          'tiktok': ('tiktok_organic', '_000pKmXlhkW61Do1VVBb8LfNlr58FHlKvaJ')}
# Cuántos reparte cada red por día (medido el 26/12/2026): los primeros 6 tienen vistas y del séptimo en adelante, cero. En TikTok el corte
# siguió todo el día siguiente, así que van 3 por día, separados, y solo lo que ya funcionó en Instagram. La revisión semanal suma a la lista.
TOPE = {'facebook': 6, 'tiktok': 3}
HORAS_TIKTOK = (9, 10, 11, 15, 16, 17, 20, 21)  # pasadas de las 9:47, 15:47 y 20:47
TIKTOK_DESDE = '2026-12-27'
# Windsor renueva su copia de los comentarios cada unas 8 horas en Instagram y Facebook y cada 6 en TikTok (medido del 24 al 27/12): entre medio trae lo mismo
LECTURAS = False   # 28/12: Windsor pasó al plan gratis y no deja leer. Si el usuario paga el plan, poner True
LEER = {**dict.fromkeys((9, 10, 11), 'Instagram, Facebook y TikTok'), **dict.fromkeys((18, 19), 'Instagram y Facebook'),
        **dict.fromkeys((15, 16, 17, 22, 23), 'TikTok')}
FB_AVISADOS = '2446650846139329'.split()  # final del comment_id de los comentarios de Facebook cuya respuesta ya se le pasó al usuario
TIKTOK = '48 120 110 02 56 90 91 34 23 05 59 49 17 13 01 21 58 93 12 19 92 31 20 25 54 33 18 98 16 62 282 212 302 153 61 217 113 115 209 202 137 112 121 114 141 199'.split()  # hasta el 62, por números de Instagram; desde el 282, por tema (desde el 28/12 no se leen números)
FRASES = {'facebook': ('Seguí Mundo Guitarra y', 'Más curiosidades en Mundo Guitarra', 'Seguí Mundo Guitarra para más'),
          'tiktok': ('Seguinos y', 'Más curiosidades en el perfil', 'Seguinos para más')}


def ahora():
    return D.datetime.now(D.timezone(D.timedelta(hours=-3)))


def lee(archivo=COLA):
    crudo = open(archivo).read()
    return crudo, json.loads(crudo)


def graba(crudo, C, archivo=COLA):
    sangria = len(re.search(r'\n( +)', crudo).group(1))
    with open(archivo + '.n', 'w') as f:
        f.write(json.dumps(C, ensure_ascii=False, indent=sangria) + ('\n' if crudo.endswith('\n') else ''))
    os.replace(archivo + '.n', archivo)


def texto_para(red, caption, aviso='Animación y voz hechas con IA.'):
    """Facebook y TikTok no tienen por esta vía la etiqueta de IA de Instagram: se dice en el texto. Y cada una invita a seguir su propia cuenta."""
    if red == 'instagram': return caption
    lineas = [l for l in caption.split('\n') if not l.startswith(('Música y efectos:', 'Música:'))]
    tags, cuerpo = [l for l in lineas if l.startswith('#')], '\n'.join(l for l in lineas if not l.startswith('#'))
    for viejo, nuevo in zip(('Seguí @mundoguitarrab y', 'Más curiosidades en @mundoguitarrab', 'Seguí @mundoguitarrab para más'), FRASES[red]):
        cuerpo = cuerpo.replace(viejo, nuevo)
    if not any(f in cuerpo for f in FRASES[red]):
        cuerpo = cuerpo.rstrip() + f'\n\n{FRASES[red][0]} aprendé algo nuevo de guitarra todos los días 🎸'
    cuerpo = re.sub(r'\n{3,}', '\n\n', cuerpo.replace('@mundoguitarrab', 'Mundo Guitarra')).strip()
    return cuerpo + f'\n\n{aviso}\n\n' + ' '.join(tags)


def accion(red, x):
    """(acción de Windsor, parámetros) para un video, un carrusel o una historia."""
    if 'url' in x:
        if red == 'instagram': return 'create_video_post', {'video_url': x['url'], 'caption': x['caption'], 'share_to_feed': True, 'is_ai_generated': True, **({'collaborators': [x['colab']]} if x.get('colab') else {})}
        if red == 'facebook': return 'create_reel', {'video_url': x['url'], 'description': texto_para(red, x['caption'])}
        return 'create_video_post', {'video_url': x['url'], 'caption': texto_para(red, x['caption'])}
    if 'items' in x:
        if red == 'instagram': return 'create_carousel_post', {'items': x['items'], 'caption': x['caption'], 'is_ai_generated': True}
        return 'create_multi_photo_post', {'photos': [{'image_url': i['image_url']} for i in x['items']], 'message': texto_para(red, x['caption'], 'Imágenes hechas con IA.')}
    return ('create_story' if red == 'instagram' else 'create_photo_story'), {'image_url': x['image_url'], **({'user_tags': [{'username': x['etiqueta']}]} if red == 'instagram' and x.get('etiqueta') else {})}


def clave(x): return x.get('num') or x['id']


def estado(x, red): return x.get(red) or 'pendiente'


def cuentas(h):
    """Videos que ya salieron hoy en las redes con tope."""
    p = json.load(open(PASADA)) if os.path.exists(PASADA) else {}
    return {r: p.get('hoy', {}).get(r, 0) if p.get('dia') == h.strftime('%Y-%m-%d') else 0 for r in TOPE}


def toca(h, C, K, H):
    """Lista de (red, pieza) de esta pasada."""
    L, hoy, van = [], h.strftime('%Y-%m-%d'), cuentas(h)
    pend = [v for v in C if estado(v, 'instagram') == 'pendiente']
    if pend: L.append(('instagram', pend[0]))
    fb = [v for v in pend[:1] or C if estado(v, 'facebook') == 'pendiente' and estado(v, 'instagram') != 'reservado']  # sin nada nuevo, lo que Facebook todavía no tuvo
    if van['facebook'] < TOPE['facebook']: L += [('facebook', v) for v in fb[:1]]
    d = {v['num']: v for v in C}
    if h.hour in HORAS_TIKTOK and hoy >= TIKTOK_DESDE and van['tiktok'] < TOPE['tiktok']:
        L += [('tiktok', d[n]) for n in TIKTOK if n in d and estado(d[n], 'instagram') == 'publicado' and estado(d[n], 'tiktok') == 'pendiente'][:1]
    for c in K:
        if c['dia'] < hoy or (c['dia'] == hoy and h.hour >= 12):
            faltan = [(r, c) for r in ('instagram', 'facebook') if estado(c, r) == 'pendiente']
            if faltan: L += faltan; break
    L += [(r, x) for x in H if x['dia'] == hoy and h.hour >= x.get('hora', 0) for r in ('instagram', 'facebook') if estado(x, r) == 'pendiente']
    return L


def guion(num):
    f = os.path.join(RAIZ, 'proyectos', num, 'video.py')
    if not os.path.exists(f): f = os.path.join(RAIZ, 'proyectos', num.lstrip('0'), 'video.py')
    try:
        for n in ast.walk(ast.parse(open(f).read())):
            if isinstance(n, ast.keyword) and n.arg == 'texto': return ast.literal_eval(n.value)
    except (OSError, ValueError): pass
    return f'leer {os.path.relpath(f, RAIZ)}'


def imprime(red, x):
    a, p = accion(red, x)
    con, cuenta = CUENTA[red]
    print(f"\n{red.upper()} {clave(x)} | connector {con}, account {cuenta}, action {a}\n{json.dumps(p, ensure_ascii=False)}")
    if red == 'instagram' and 'items' in x: print('PRIMER COMENTARIO del carrusel: ' + x['comentario'])


def sigue(h, C, desde=0):
    pend = [v for v in C if estado(v, 'instagram') == 'pendiente'][desde:]
    prox = [x for x in HORAS if x > (h + D.timedelta(minutes=30)).strftime('%H:%M')] if h.hour < 23 else []
    hora = f'a las {prox[0]}' if prox else f'mañana a las {HORAS[0]}'
    return (f"#{pend[0]['num']} {pend[0]['titulo']}" if pend else None), hora, len(pend)


def sube(asunto):
    g = lambda *a: subprocess.run(['git', '-C', RAIZ, *a], capture_output=True, text=True, timeout=120)
    g('add', *[f for f in (COLA, CARRUSELES, HISTORIAS, PASADA) if os.path.exists(f)])
    if g('diff', '--cached', '--quiet').returncode == 0: return
    r = g('commit', '-q', '-m', asunto + '\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n'
      'Claude-Session: https://claude.ai/code/session_011irzyc1qxRW5GYt5rwz7Ve')
    if r.returncode: print('NO SE PUDO ANOTAR (git commit): ' + (r.stderr or r.stdout).strip()[-200:]); return
    for i in range(4):
        g('pull', '-q', '--rebase', '--autostash', 'origin', 'main'); r = g('push', '-q', 'origin', 'main')
        if r.returncode == 0: print('(anotado en GitHub)'); return
        time.sleep(2 ** (i + 1))
    print('NO SE PUDO SUBIR LA ANOTACIÓN: ' + r.stderr.strip()[-200:])


def sale():
    h = ahora()
    archivos = {f: lee(f) for f in (COLA, CARRUSELES, HISTORIAS)}
    C, K, H = (archivos[f][1] for f in (COLA, CARRUSELES, HISTORIAS))
    curso = [(r, x) for X in (C, K, H) for x in X for r in CUENTA if x.get(r) == 'enviando']
    antes = json.load(open(PASADA)) if os.path.exists(PASADA) else {}
    hace = (h - D.datetime.fromisoformat(antes['hora'])).total_seconds() / 60 if antes else 1e9
    if curso and hace < 60:
        print(f"SIGUE LA PASADA que arrancó hace {hace:.0f} minutos. Falta marcar esto (si no sabés si salió, mirá get_action_history):"); nuevas = []
    else:
        if curso: print('QUEDÓ A MEDIAS de otra pasada. Antes de mandarlo mirá get_action_history de esa red: si ya salió, solo marcalo.')
        nuevas = toca(h, C, K, H)
    for r, x in curso: imprime(r, x)
    if nuevas or not curso: print('\nTOCA AHORA:' if nuevas else 'NO QUEDA NADA PENDIENTE')
    for r, x in nuevas: imprime(r, x)
    todas = curso + nuevas
    vid = next((x for r, x in todas if r == 'instagram' and 'url' in x), None)
    if vid: print(f"\nGUION del #{vid['num']}: {guion(vid['num'])}")
    if any(v.get('tiktok') == 'enviado' for v in C): print('\nAUDIO DE TIKTOK por controlar: python3 herramientas/tiktok_audio.py')
    if todas:
        print('\nMARCAR lo confirmado: python3 herramientas/publica.py marca ' + ' '.join(r + ' ' + ' '.join(clave(x) for q, x in todas if q == r) for r in CUENTA if any(q == r for q, _ in todas)))
    prox, hora, n = sigue(h, C, 1 if vid in [x for _, x in nuevas] else 0)
    if vid:
        carr = next((x for r, x in todas if 'items' in x), None)
        t = re.sub(r'[^\w\s¿?¡!:,.…$%/()-]', '', vid['titulo']).strip()
        t += ' + un carrusel' if carr else ''; t += '' if t[-1] in '!?….' else '.'
        redes = 'Instagram y Facebook' if ('facebook', vid) in todas else 'Instagram'
        tk = ', '.join('#' + x['num'] for r, x in todas if r == 'tiktok')
        print(f"NOTIFICACIÓN: Ya salió el #{vid['num']} en {redes}: {t}{f' En TikTok, el {tk}.' if tk else ''} Próximo: {(prox or 'ninguno').split()[0]} {hora}")
    if not any(v['num'] in TIKTOK and estado(v, 'instagram') == 'publicado' and estado(v, 'tiktok') == 'pendiente' for v in C if v not in [x for _, x in nuevas]):
        print('AVISO: a TikTok no le quedan videos probados. Sumá a la lista TIKTOK de publica.py los que mejor anduvieron en Instagram.')
    redes = LEER.get(h.hour, '') if LECTURAS else ''
    print(f"COMENTARIOS: {f'en esta pasada, {redes}: una sola lectura por red y sin los nuestros' if redes else ('en esta pasada no se leen, porque Windsor tiene la misma copia' if LECTURAS else 'NO se leen en ninguna red (plan gratis de Windsor, el usuario eligió solo publicar): saltear el paso 7')}.")
    if 'Facebook' in redes:
        print(f"  Los de Facebook se leen pero no se pueden contestar (Meta no le dio a Windsor el permiso pages_manage_engagement). Si hay uno nuevo, dejale al usuario la respuesta lista para pegar, avisale con PushNotification y sumalo a FB_AVISADOS. Ya avisados: {', '.join(FB_AVISADOS)}")
    print(f'Quedan {n} en Instagram después de este.')
    if nuevas:
        van = cuentas(h)
        for r, x in nuevas:
            x[r] = 'enviando'
            if r in van and 'url' in x: van[r] += 1
        for f, (crudo, X) in archivos.items(): graba(crudo, X, f)
        json.dump({'hora': h.isoformat(timespec='seconds'), 'dia': h.strftime('%Y-%m-%d'), 'hoy': van}, open(PASADA, 'w'))
        sube('Pasada ' + h.strftime('%d/%m %H:%M'))


def marca(args):
    archivos, red, hechos = {f: lee(f) for f in (COLA, CARRUSELES, HISTORIAS)}, None, []
    for a in args:
        if a in CUENTA: red = a; continue
        f = COLA if a.isdigit() else HISTORIAS if a.startswith('historia_') else CARRUSELES
        x = next((x for x in archivos[f][1] if clave(x) == a), None)
        assert red and x, f'no entiendo {a}'
        x[red] = 'enviado' if red == 'tiktok' else 'publicado'; hechos.append(f'{red} {a}')
        if red == 'instagram' and 'url' in x: x['salio'] = ahora().isoformat(timespec='minutes')
    for f, (crudo, X) in archivos.items(): graba(crudo, X, f)
    print('marcado: ' + ', '.join(hechos)); sube('Publicado: ' + ', '.join(hechos))


def aparta(orden, args):
    crudo, C = lee()
    nums = args[:1] if orden == 'colab' else args
    for n in nums:
        v = next(v for v in C if v.get('num') == n)
        if estado(v, 'instagram') not in ('pendiente', 'reservado'): sys.exit(f'#{n} está {estado(v, "instagram")}: no se toca')
        v['instagram'] = 'reservado' if orden == 'reserva' else 'pendiente'
        if orden == 'colab': v['colab'] = args[1].lstrip('@')
        if orden != 'reserva':
            C.remove(v); C.insert(next((i for i, w in enumerate(C) if estado(w, 'instagram') == 'pendiente'), len(C)), v)
    graba(crudo, C); print(orden, *args); sube(f'Cola: {orden} ' + ' '.join(nums))


def previa():
    h = ahora(); C, K, H = (lee(f)[1] for f in (COLA, CARRUSELES, HISTORIAS))
    for r, x in toca(h, C, K, H): print(f"{r:10} {clave(x):14} {x['titulo']}")
    enc = [f'{r} {clave(x)}' for X in (C, K, H) for x in X for r in CUENTA if x.get(r) == 'enviando']
    if enc: print('enviando:', ', '.join(enc))
    prox, hora, n = sigue(h, C, 1); print(f'después: {prox}, {hora} | quedan {n + 1} en Instagram')


if __name__ == '__main__':
    if sys.argv[1:2] == ['sale']: sale()
    elif sys.argv[1:2] == ['marca'] and len(sys.argv) > 3: marca(sys.argv[2:])
    elif sys.argv[1:2] and sys.argv[1] in ('reserva', 'colab', 'suelta') and len(sys.argv) > 2 + (sys.argv[1] == 'colab'): aparta(sys.argv[1], sys.argv[2:])
    elif len(sys.argv) == 1: previa()
    else: sys.exit(__doc__)
