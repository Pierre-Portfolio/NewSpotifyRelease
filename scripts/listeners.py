#!/usr/bin/env python3
"""Relève les auditeurs par mois des artistes suivis et les écrit EN DUR dans index.html (`ML_FIXED`).

    python3 scripts/listeners.py artistes-suivis-AAAA-MM-JJ.txt

Entrée = le .txt de Musique → Tri des Following → « Télécharger mes artistes suivis » (toute ligne
contenant un lien open.spotify.com/artist/<id>). Une page par artiste, une seule à la fois, avec une
pause ; 429 ⇒ on attend ce que Spotify demande. Reprise : les relevés sont gardés à côté du .txt
(<fichier>.json), relancer ne relit que ce qui manque. Effacer ce .json pour tout relever de nouveau.
"""
import datetime, json, pathlib, random, re, sys, time, urllib.error, urllib.request

PAUSE = (1.5, 3.0)      # secondes entre deux pages
MAX_WAIT = 900          # au-delà, Spotify nous met dehors : on s'arrête, relancer plus tard
INDEX = pathlib.Path(__file__).resolve().parent.parent / 'index.html'


def read(aid):
    """Auditeurs par mois, ou None si la page ne donne pas le chiffre."""
    req = urllib.request.Request(f'https://open.spotify.com/artist/{aid}', headers={'User-Agent': 'curl/8'})
    with urllib.request.urlopen(req, timeout=30) as r:
        m = re.search(r'([\d,]+) monthly listeners?\b', r.read().decode('utf-8', 'replace'))
    return int(m[1].replace(',', '')) if m else None


def main():
    src = pathlib.Path(sys.argv[1])
    ids = list(dict.fromkeys(re.findall(r'open\.spotify\.com/artist/([A-Za-z0-9]{22})', src.read_text('utf-8'))))
    if not ids:
        sys.exit('Aucun lien d’artiste dans ce fichier.')
    store = src.with_name(src.name + '.json')
    got = json.loads(store.read_text()) if store.exists() else {}
    todo, missing = [i for i in ids if i not in got], []
    for k, aid in enumerate(todo, 1):
        for attempt in range(4):
            try:
                n = read(aid)
                break
            except urllib.error.HTTPError as e:
                n, wait = None, 30 * 2 ** attempt
                if e.code == 404:
                    break
                if e.code == 429:
                    ra = e.headers.get('Retry-After') or ''
                    wait = max(wait, int(ra) if ra.isdigit() else 0)
                if wait > MAX_WAIT:
                    sys.exit(f'Spotify demande {wait} s d’attente : arrêt à {k - 1}/{len(todo)}, relancer plus tard.')
            except OSError:
                n, wait = None, 30 * 2 ** attempt
            print(f'  {aid} : nouvel essai dans {wait} s', flush=True)
            time.sleep(wait)
        if n is None:
            missing.append(aid)
        else:
            got[aid] = n
            store.write_text(json.dumps(got))
        if k % 50 == 0 or k == len(todo):
            print(f'{k}/{len(todo)} lus, {len(missing)} sans chiffre', flush=True)
        if k < len(todo):
            time.sleep(random.uniform(*PAUSE))
    fixed = json.dumps({'at': datetime.date.today().isoformat(), 'n': {i: got[i] for i in ids if i in got}}, separators=(',', ':'))
    html, hits = re.subn(r'(?m)^const ML_FIXED = .*$', lambda _: f'const ML_FIXED = {fixed};', INDEX.read_text('utf-8'))
    if hits != 1:
        sys.exit('Ligne « const ML_FIXED = » introuvable dans index.html.')
    INDEX.write_text(html, 'utf-8')
    print(f'{len(ids)} artistes, {len([i for i in ids if i in got])} chiffres écrits. Sans chiffre : {missing or "aucun"}')


if __name__ == '__main__':
    main()
