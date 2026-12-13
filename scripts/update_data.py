#!/usr/bin/env python3
"""Aggiorna www/data.json (classifiche e risultati) da fonti pubbliche.
Solo libreria standard. Ogni blocco e' indipendente: se una fonte fallisce
si tiene il dato precedente e si stampa un avviso (exit 0)."""
import json, re, sys, urllib.request, datetime as dt, html
from zoneinfo import ZoneInfo

DATA = 'www/data.json'
UA = {'User-Agent': 'Mozilla/5.0 (basket-tv updater)'}
ROME = ZoneInfo('Europe/Rome')
NOW = dt.datetime.now(ROME)
TODAY = NOW.strftime('%Y-%m-%d')

def get(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode('utf-8', 'replace')

def getj(url):
    return json.loads(get(url))

# ---------------- NBA (ESPN, JSON pubblico) ----------------
def nba_standings(j):
    out = {}
    for ch in j.get('children', []):
        name = ch.get('name', '')
        conf = 'est' if 'East' in name else 'ovest' if 'West' in name else None
        if not conf:
            continue
        rows = []
        for e in ch.get('standings', {}).get('entries', []):
            st = {s.get('name'): s.get('value') for s in e.get('stats', [])}
            w, l = st.get('wins'), st.get('losses')
            if w is None or l is None:
                continue
            rows.append([e['team']['displayName'], int(w), int(l)])
        rows.sort(key=lambda r: (-(r[1] / max(1, r[1] + r[2])), -r[1]))
        out[conf] = rows
    if len(out.get('est', [])) != 15 or len(out.get('ovest', [])) != 15:
        raise ValueError('NBA: attese 15+15 squadre, trovate %s' % {k: len(v) for k, v in out.items()})
    return out

def nba_results(j, label_date):
    rows = []
    for ev in j.get('events', []):
        comp = (ev.get('competitions') or [{}])[0]
        if not comp.get('status', {}).get('type', {}).get('completed'):
            continue
        t = {c['homeAway']: c for c in comp.get('competitors', [])}
        if 'home' in t and 'away' in t:
            rows.append([label_date, t['away']['team']['displayName'], t['home']['team']['displayName'],
                         '%s-%s' % (t['away']['score'], t['home']['score'])])
    return rows

def update_nba(d):
    base = 'https://site.api.espn.com/apis/v2/sports/basketball/nba/standings'
    s = nba_standings(getj(base))
    c = d.setdefault('classifiche', {}).setdefault('nba', {})
    c.update({'est': s['est'], 'ovest': s['ovest'], 'data': TODAY, 'src': 'ESPN',
              'agg': 'aggiornamento automatico %s' % NOW.strftime('%H:%M')})
    res = []
    for back in (0, 1, 2):
        day = (NOW - dt.timedelta(days=back)).strftime('%Y%m%d')
        try:
            r = nba_results(getj('https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=' + day),
                            '%s-%s-%s' % (day[:4], day[4:6], day[6:]))
        except Exception as e:
            print('NBA risultati %s: %s' % (day, e)); r = []
        res += r
        if res and back >= 1:
            break
    if res:
        d['risultati_nba'] = {'rows': res}
    print('NBA ok: %d risultati' % len(res))

# ---------------- Eurolega (feed incrowdsports, JSON pubblico) ----------------
EL_NAMES = [('milan', 'Olimpia Milano'), ('virtus', 'Virtus Bologna'), ('olymp', 'Olympiacos'),
            ('panathin', 'Panathinaikos'), ('fener', 'Fenerbahçe'), ('valencia', 'Valencia'),
            ('dubai', 'Dubai'), ('partizan', 'Partizan'), ('paris', 'Paris'), ('real madrid', 'Real Madrid'),
            ('zvezda', 'Stella Rossa'), ('red star', 'Stella Rossa'), ('hapoel', 'Hapoel Tel Aviv'),
            ('barcelona', 'Barcellona'), ('zalgiris', 'Zalgiris'), ('žalgiris', 'Zalgiris'), ('efes', 'Efes'),
            ('besik', 'Besiktas'), ('beşik', 'Besiktas'), ('bayern', 'Bayern'), ('baskonia', 'Baskonia'),
            ('maccabi', 'Maccabi Tel Aviv'), ('asvel', 'ASVEL'), ('villeurbanne', 'ASVEL')]

def el_short(n):
    k = (n or '').lower()
    for key, v in EL_NAMES:
        if key in k:
            return v
    return n

def pick(o, *keys):
    for k in keys:
        if isinstance(o, dict) and o.get(k) is not None:
            return o[k]
    return None

def el_parse(j):
    items = j.get('data') if isinstance(j, dict) else j
    games = []
    for g in items or []:
        home = pick(g, 'home', 'local', 'homeTeam'); away = pick(g, 'away', 'road', 'awayTeam')
        if not isinstance(home, dict) or not isinstance(away, dict):
            continue
        hs, as_ = pick(home, 'score', 'points'), pick(away, 'score', 'points')
        played = bool(pick(g, 'played')) or str(pick(g, 'status') or '').lower() in ('result', 'finished', 'final')
        if hs in (None, '') or as_ in (None, ''):
            played = False
        rnd = pick(g, 'round', 'roundNumber', 'gameday')
        if isinstance(rnd, dict):
            rnd = pick(rnd, 'round', 'number')
        games.append({'round': int(rnd) if rnd is not None else None, 'date': str(pick(g, 'date', 'startDate') or '')[:10],
                      'home': el_short(pick(home, 'name', 'clubName', 'code')), 'away': el_short(pick(away, 'name', 'clubName', 'code')),
                      'hs': int(hs) if played else None, 'as': int(as_) if played else None, 'played': played})
    if not [g for g in games if g['played']]:
        raise ValueError('Eurolega: nessuna partita giocata nel feed (struttura cambiata?)')
    return games

def el_standings(games):
    t = {}
    for g in games:
        if not g['played']:
            continue
        for n in (g['home'], g['away']):
            t.setdefault(n, [0, 0])
        w, l = (g['home'], g['away']) if g['hs'] > g['as'] else (g['away'], g['home'])
        t[w][0] += 1; t[l][1] += 1
    rows = [[n, v[0], v[1]] for n, v in t.items()]
    rows.sort(key=lambda r: (-(r[1] / max(1, r[1] + r[2])), -r[1], r[0]))
    if len(rows) != 20:
        raise ValueError('Eurolega: attese 20 squadre, trovate %d' % len(rows))
    return rows

def update_el(d):
    url = 'https://feeds.incrowdsports.com/provider/euroleague-feeds/v2/competitions/E/seasons/E2026/games?teamCode=&limit=500'
    games = el_parse(getj(url))
    rows = el_standings(games)
    played = [g for g in games if g['played'] and g['round']]
    last = max(g['round'] for g in played)
    lastd = max(g['date'] for g in played)
    d['classifiche']['el'] = {'data': lastd or TODAY, 'agg': 'dopo il %d° turno (automatico)' % last, 'src': 'Euroleague feed', 'rows': rows}
    d['risultati_el'] = {'giornata': last, 'rows': [[g['date'], g['home'], g['away'], '%d-%d' % (g['hs'], g['as'])]
                                                    for g in sorted(played, key=lambda g: g['date']) if g['round'] == last]}
    print('Eurolega ok: turno %d, %d squadre' % (last, len(rows)))

# ---------------- LBA (scraping best effort, Eurosport) ----------------
LBA_NAMES = [('virtus', 'Virtus Bologna'), ('napoli', 'Napoli Basketball'), ('milano', 'Olimpia Milano'),
             ('varese', 'Varese'), ('maxima', 'Maxima Roma'), ('treviso', 'Treviso'), ('venezia', 'Venezia'),
             ('verona', 'Verona'), ('udine', 'Udine'), ('trent', 'Trento'), ('trieste', 'Trieste'),
             ('tortona', 'Tortona'), ('derthona', 'Tortona'), ('reggio', 'Reggio Emilia'), ('scafati', 'Scafati'),
             ('cant', 'Cantù'), ('roma', 'BC Roma')]

def lba_short(n):
    k = n.lower()
    for key, v in LBA_NAMES:
        if key in k:
            return v
    return n.strip()

def lba_parse(page):
    txt = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', page)))
    txt = re.sub(r'\s+', ' ', txt)
    pat = re.compile(r"(?:^|\s)(\d{1,2})\s+([A-Za-zÀ-ÿ.' ]{3,40}?)\s+[A-Z]{3}\s+(?:(?:win|lost|draw)\s+){1,5}(\d+)\s+(\d+)\s+(\d+)\s+(\d+(?:\.\d+)?)")
    rows, seen = [], set()
    for m in pat.finditer(txt):
        pos, name, g, v, p = int(m.group(1)), lba_short(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))
        if name in seen or v + p != g:
            continue
        seen.add(name); rows.append([pos, name, 2 * v, v, p, None, None])
    rows.sort(key=lambda r: r[0])
    if len(rows) != 16:
        raise ValueError('LBA: attese 16 squadre, trovate %d' % len(rows))
    return rows

def update_lba(d):
    rows = lba_parse(get('https://www.eurosport.it/basket/serie-a-basket/classifica.shtml'))
    old = {r[1]: r for r in d['classifiche']['lba']['rows']}
    for r in rows:   # PF/PS non disponibili dalla fonte: azzerati (la UI mostra '–')
        pass
    d['classifiche']['lba'] = {'data': TODAY, 'agg': 'aggiornamento automatico (solo V-P)', 'src': 'Eurosport', 'rows': rows}
    print('LBA ok: %d squadre' % len(rows))

def main():
    d = json.load(open(DATA, encoding='utf-8'))
    before = json.dumps(d, sort_keys=True)
    for name, fn in (('NBA', update_nba), ('Eurolega', update_el), ('LBA', update_lba)):
        try:
            fn(d)
        except Exception as e:
            print('ATTENZIONE %s non aggiornata: %s' % (name, e), file=sys.stderr)
    if json.dumps(d, sort_keys=True) != before:
        d['aggiornato'] = TODAY
        json.dump(d, open(DATA, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print('data.json aggiornato')
    else:
        print('nessuna modifica')

if __name__ == '__main__':
    main()
