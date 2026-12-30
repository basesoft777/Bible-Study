"""nevsor.py — a KI23.5-höz utalt névsorok sorsa a mai szövegben, név szerint (F241; írás nélkül).

Listák: a KI22.9 652+3 igehelye (benne a 46 gyanús magyar), a KI23.9 vakon eldöntetlen könyv- és versszámsorai, a nyitott „harmadik
alak”, a nem létező versre mutató kulcsok, a „valószínű” BDB-ítéletek, az ellentmondó sorok, a kihagyott-lista 88 + 9 + 3 sora, a
DT445 87 gyanús szórendje, a terv kiesett 160 szórendje, a KI22.9 293 szórendje. Ítéletet nem hoz: a mai angol és magyar szöveg
állapotát és a saját mérés (igehely.py, szorend.py) csoportját teszi a sor mellé. Kimenet: nevsor.tsv, nevsor_osszesito.tsv."""
import collections
import os
import re

from kozos import REPO, ir, itt, macula, magyar, pv, st, szakaszok, tsv
import kozos
import igehely as IG
from szorend import atomok
from valtozas import hu_lista

C = collections.Counter
ELSZ = os.environ.get('KI235_ELSZAMOLAS') or next((p for p in (
    os.path.join(REPO, 'naplok/ELSZAMOLAS_meres/sorok.tsv'),
    'D:/Claude/Bible-Study/f241-gyujto-akadalyok/naplok/ELSZAMOLAS_meres/sorok.tsv') if os.path.exists(p)), '')
IGO = collections.defaultdict(list)
for _r in itt('igehely_osszes.tsv'):
    IGO[_r['strong'], _r['regi_vers']].append(_r)
IRHATO = {(m.group(1), d['regi'], d['uj']) for d in itt('valtozas.tsv') if 'szakaszok' in d['tabla']
          for m in [re.match(r'strong=(\w+)\|', d['kulcs'])]}
_EN, _HU = {}, {}


def en(strong):
    if strong not in _EN:
        _EN[strong] = {x['vers'] for x in IG.hivatkozasok(strong)} if strong in szakaszok() else set()
    return _EN[strong]


def hu(strong):
    """A magyar cellák hivatkozásai; ahol sz-sorok vannak, a régi `teljes` sor nem számít."""
    if strong not in _HU:
        s = magyar().get(strong, [])
        if any(x[1].startswith('sz') for x in s):
            s = [x for x in s if x[1].startswith('sz')]
        _HU[strong] = {h[:3] for x in s for h in hu_lista(x[2])}
    return _HU[strong]


def sor(lista, strong, ma, helyes, itelet=''):
    a, b = pv(ma), pv(helyes)
    e = ('régi' if a in en(strong) else '') + ('+' if a in en(strong) and b in en(strong) else '') + ('új' if b and b in en(strong) else '')
    h = ('régi' if a in hu(strong) else '') + ('+' if a in hu(strong) and b in hu(strong) else '') + ('új' if b and b in hu(strong) else '')
    G = IGO.get((strong, ma), [])
    cs = '|'.join(sorted({'%s→%s' % (g['csoport'], g['uj_vers'] or '?') for g in G}))
    irh = [g for g in G if (strong, g['regi'], g['uj']) in IRHATO and g['csoport'] != 'nyitott']
    if not a:
        s = 'nem igehely alakú sor'
    elif irh and b and any(g['uj_vers'] == helyes for g in irh):
        s = 'írható, a javasolt alakkal'
    elif irh:
        s = 'írható, MÁS alakkal'
    elif a not in en(strong) and b in en(strong):
        s = 'az angolban rendezve' + ('' if a not in hu(strong) else ', a magyarban a régi áll')
    elif a not in en(strong):
        s = 'a régi hely a mai angolban nem áll'
    elif G:
        s = 'nyitott: ' + G[0]['dontes'] + (' (%s)' % G[0]['akadaly'] if G[0]['akadaly'] else '')
    elif a in macula() and IG.VS[a] & IG.strongok(strong):
        s = 'a mai hely jó: a szó a versben áll'
    else:
        s = 'nyitott: a mai helyet tanú igazolja, vagy tanú nélkül eldöntetlen'
    if a and b and a in en(strong) and b not in en(strong) and a not in hu(strong) and b in hu(strong) and not irh:
        s += ' || A MAGYAR ELTÉR: ott a javaslat áll'
    return [lista, strong, ma, helyes, itelet, e or '-', h or '-', cs or '-', s]


def futtat():
    ki = []
    for d in tsv('naplok/TANU_meres/igehely.tsv'):
        ki.append(sor('KI22.9 ' + ('beírható' if d['beirhato'] == 'igen' else d['osztaly']), d['strong'], d['regi'], d['uj'], d['osztaly']))
    for d in tsv('naplok/BEOLVASZTAS/bdb_pr/vak/konyvszam_itelet.tsv'):
        if d['gazda'] == 'KI23.5':
            m = re.search(r'alak: (?:\S+ \S+ \S+ )?(\d?[A-ZÁÉÍÓÖŐÚÜŰa-záéíóöőúüű]+ \d+:\d+)', d['indok'])
            ki.append(sor('KI23.9 vakon eldöntetlen', d['strong'], d['nyers'], m.group(1) if m else '', d['eredmeny']))
    for d in tsv('naplok/BEOLVASZTAS/bdb_pr/nyitott_cserek.tsv'):
        if d['javasolt_alak'] and 'került be' not in d['ok']:
            j = d['javasolt_alak']
            jo = d['mai_alak'] in szakaszok().get(d['strong'], {}).get(d['szakasz'], {}).get('szoveg', '') or \
                any(d['mai_alak'] in x[2] for x in magyar().get(d['strong'], []))
            ki.append(['KI23.9 nyitott harmadik alak', d['strong'], d['mai_alak'], d['elvetett_alak'], j[:160], d['nyelv'], d['szakasz'], '-',
                       'a mai szövegben áll' if jo else 'a mai szövegben nem áll'])
    nl = collections.OrderedDict()
    for strong in szakaszok():
        for x in IG.hivatkozasok(strong):
            v = x['vers']
            if v[0] in IG.OT and v not in macula() and not x['okkod'].startswith('sigla'):
                nl.setdefault((strong, st(v)), 1)
    for s, v in nl:
        g = IGO.get((s, v), [{}])[0]
        ki.append(sor('nem létező vers (mai szöveg)', s, v, g.get('uj_vers', '')))
    if ELSZ:
        lat = set()
        for d in tsv(ELSZ):
            if d['szotar'] != 'BDB' or not pv(d['ma']):
                continue
            l = 'elszámolás: valószínű' if d['itelet'] == 'valoszinu' else 'elszámolás: ellentmondó' if d['ok'] == 'ellentmondas' \
                and not d['tabla'].startswith(('naplok/TANU_meres', 'naplok/KOZVETETT')) else \
                'elszámolás: kihagyott, ' + d['itelet'] if 'BDB_kihagyott' in d['tabla'] and d['itelet'] in (
                    'nem_all_a_magyarban', 'nem_fej_vers_alak', 'tobbszor_all_a_szakaszban') else ''
            k = (l, d['strong'], d['ma'], d['helyes'])
            if l and k not in lat:
                lat.add(k)
                ki.append(sor(l, d['strong'], d['ma'], d['helyes'] if pv(d['helyes']) else '', d['itelet']))
    SZ = {(d['strong'], d['sorszam'], tuple(x[0] for x in atomok(d['mai']))): d for d in itt('szorend_osszes.tsv')}

    def sz(l, d, mai):
        q = SZ.get((d['strong'], d['sorszam'], tuple(x[0] for x in atomok(mai))))
        ki.append([l, d['strong'], mai, q['uj'] if q else '', d['sorszam'], '-', '-', q['csoport'] if q else '-',
                   (q['dontes'] + (': ' + q['akadaly'] if q['akadaly'] else '')) if q else 'a mai jelöltek közt nincs (a KI23.9 javította, vagy a szöveg változott)'])
    for d in tsv('naplok/KOZVETETT_TANU_meres/valodi_sorrend_gyanus.tsv'):
        sz('DT445 gyanús szórend', d, d['mai'])
    for d in tsv('naplok/TANU_meres/szorend_202.tsv'):
        sz({'kiesett': 'a terv kiesett szórendjei', 'uj': 'KI22.9 új szórend', 'kozos': 'KI22.9 közös szórend'}[d['halmaz']], d, d['mai_alak'])
    ir('nevsor.tsv', 'a KI23.5-höz utalt névsorok', ['adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv', 'naplok/TANU_meres/igehely.tsv',
       'naplok/TANU_meres/szorend_202.tsv'], ['lista', 'strong', 'mai', 'javaslat', 'itelet_vagy_szakasz', 'angolban', 'magyarban',
       'sajat_meres', 'allapot'], [[re.sub(r'[\t\n]', ' ', str(x)) for x in s] for s in ki])
    c = C((s[0], re.sub(r'\(.*', '', s[8]).strip()) for s in ki)
    ir('nevsor_osszesito.tsv', 'a névsorok állapota', ['adat/bdb_szakaszok.tsv'], ['lista', 'allapot', 'sor'],
       [[a, b, n] for (a, b), n in sorted(c.items(), key=lambda x: (x[0][0], -x[1]))])
    for (a, b), n in sorted(c.items(), key=lambda x: (x[0][0], -x[1])):
        print('   ', n, '|', a, '|', b)


if __name__ == '__main__':
    print('névsorok; elszámolás:', ELSZ or 'NEM ELÉRHETŐ')
    futtat()
