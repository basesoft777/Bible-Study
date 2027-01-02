"""F241-KU28.9 (terv 6. lépés): az igehely-fajtájú jelzések eldöntése a TAHOT-tal: igehelyek.py <W> <api>

A leletek.tsv minden `igehely` jelzésére megnézi, a szócikk Strong-száma a mai vagy a javasolt versben áll-e. Kimenet:
naplok/SZOTAR_ALAP/masodik/igehelyek.tsv, egy sor egy jelzés: `itelet` (javasolt_igazolt / mai_igazolt / mindketto /
egyik_sem / nem_merheto) és `allapot`. A `jelolt` sort két független tanú hozza: a TAHOT-vers és a Sefaria-BDB helyben egyező
részlete; ezt a beolvasztó a mért tanúk küszöbe nélkül is elfogadja. Adattáblát nem ír. TSV: split/join."""
import collections
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alap as AL  # noqa: E402
B, lista, szures = AL.B, AL.lista, AL.szures

OSZLOPOK = ('id', 'itelet', 'allapot', 'strong', 'sorszam', 'kezdet', 'cella_sha1', 'regi', 'uj', 'mai_helyek', 'javasolt_helyek',
            'mai_talalat', 'javasolt_talalat', 'esely', 'sefaria_allapot', 'sefaria_rid', 'sefaria_idezet', 'tanuk')
ITELET = {(True, False): 'javasolt_igazolt', (False, True): 'mai_igazolt', (True, True): 'mindketto', (False, False): 'egyik_sem'}
TOVABB = re.compile(r'\s?[,–-]\s?(\d{1,3})(?![\d:])')            # „4:24, 33”, „3:3-4”: további versek ugyanabban a fejezetben


def hivatkozasok(cella):
    """[(könyv, fejezet, vers)] a szöveg rendjében; a könyv öröklődik, a vessző vagy kötőjel utáni versszám is hivatkozás"""
    konyv, ki = None, []
    for m in lista.HIV.finditer(cella):
        if m.group(1):
            konyv = lista.KONYV.get(lista._kulcs(m.group(1)))
        if not konyv:
            continue
        ki.append((konyv, int(m.group(2)), int(m.group(3))))
        p = m.end()
        while True:
            x = TOVABB.match(cella, p)
            if not x:
                break
            ki.append((konyv, int(m.group(2)), int(x.group(1))))
            p = x.end()
    return ki


def kulonbseg(regi, uj):
    """(eltűnő, megjelenő hivatkozások) a két cella között"""
    a, b = map(collections.Counter, (hivatkozasok(regi), hivatkozasok(uj)))
    return list((a - b).elements()), list((b - a).elements())


def dont(mai, javasolt):
    """`mai`, `javasolt`: versenként áll-e ott a Strong; a javasolt oldalon mindnek állnia kell"""
    if not javasolt:
        return 'nem_merheto'
    return ITELET[all(javasolt), any(mai)]


class Versek:
    """a Strong versei; a BDB száma héber (MT) számozású, a TAHOT-é a Károlié"""

    def __init__(self, A):
        self.A = A
        self.fejezet = collections.Counter(h.rsplit(':', 1)[0] for h in A.letezik if ':' in h)

    def alakok(self, h):
        szo = '%s %d:%d' % h
        return [self.A.mt.get((h[0], szo.split(' ', 1)[1]), szo), szo]

    def all(self, strong, h, tag):
        """áll-e a Strong a versben; `tag`: bármelyik számozás szerint (a mai hely óvatos mércéje), különben csak az MT szerint"""
        v = self.A.strong_vers.get(strong[:5], ())
        return any(x in v for x in self.alakok(h)[:2 if tag else 1])

    def esely(self, strong, h):
        """a javasolt vers fejezetének hányad részében áll a Strong: ennyi a véletlen egyezés esélye"""
        fej = self.alakok(h)[0].rsplit(':', 1)[0]
        return sum(x.startswith(fej + ':') for x in self.A.strong_vers.get(strong[:5], ())) / max(1, self.fejezet[fej])


def fajlok(api):
    """a Sefaria-szócikk azonosítója -> az archívum fájlneve"""
    ki = {}
    for f in sorted(glob.glob(os.path.join(api, '*.json'))):
        for e in json.load(open(f, encoding='utf-8')) or []:
            if isinstance(e, dict) and str(e.get('parent_lexicon', '')).startswith('BDB') and e.get('rid'):
                ki.setdefault(e['rid'], os.path.basename(f))
    return ki


def sefaria_tetel(J, fajl, idezet, uj):
    """a Sefaria-tanútétel: az új hivatkozás száma körüli leghosszabb részlet, amelyet a beolvasztó is megtalál; különben ''"""
    w = idezet.split()
    for i, x in enumerate(w):
        if any(re.search(r'(?<![\d:])%d:%d(?!\d)' % h[1:], x) for h in uj):
            for n in (4, 3, 2, 1):
                q = lista.idezet_alak(' '.join(w[max(0, i - n):i + n + 1]))
                if any('%d:%d' % h[1:] in q for h in uj) and J.idezet_megvan('SEFARIA_BDB', fajl, q):
                    return 'SEFARIA_BDB::%s::igazol::%s' % (fajl, q)
    return ''


def epit(A, API):
    V, F, ki = Versek(A), fajlok(API), []
    for i, L in A.L.items():
        if L['fajta'] != 'igehely':
            continue
        k = L['strong'], L['sorszam']
        c = A.cel[k]
        r = dict(dict.fromkeys(OSZLOPOK, ''), id=i, itelet='nem_merheto', strong=k[0], sorszam=k[1], cella_sha1=AL.sha(c), regi=L['idezet'], uj=L['javitas'])
        ki.append(r)
        regi_c, eredet, hol = A.regi_szoveg(k)
        assert L['cella_sha1'] == AL.sha(regi_c), i
        hely = AL.pontos_hely(regi_c, L['idezet'], int(L['kezdet']))
        if hely is None or not L['javitas']:
            r['allapot'] = 'hely_nem_talalhato' if hely is None else 'nincs_javaslat'
            continue
        muv = [AL.athelyez(regi_c, c, eredet, hol, m) for m in AL.muveletek(regi_c[hely[0]:hely[1]], L['javitas'], hely[0])]
        if None in muv or all(m == 'kesz' for m in muv):
            r['allapot'] = 'elo_javitas' if None in muv else 'mar_beirva' if muv else 'nincs_valtozas'
            continue
        muv = sorted(m for m in muv if m != 'kesz')
        s, e = AL.szohatar(c, muv[0][0], max(m[1] for m in muv))
        uj, p = '', s
        for a, b, x in muv:
            uj, p = uj + c[p:a] + x, b
        uj += c[p:e]
        r.update(kezdet=s, regi=c[s:e], uj=uj)
        el, meg = kulonbseg(c, c[:s] + uj + c[e:])
        mai, jav = [V.all(k[0], h, True) for h in el], [V.all(k[0], h, False) for h in meg]
        rids = A.par(k[0])[1]
        al, rid, idezet = A.kereso.allapot(rids, c, s, e, c[s:e], uj) if rids else ('nincs_szocikk', '', '')
        nev = lambda hh, tal: '; '.join('%s %d:%d' % h for h, x in zip(hh, tal) if x)
        r.update(itelet=dont(mai, jav), mai_helyek=nev(el, [1] * len(el)), javasolt_helyek=nev(meg, [1] * len(meg)), mai_talalat=nev(el, mai),
                 javasolt_talalat=nev(meg, jav), esely='%.2f' % max([V.esely(k[0], h) for h in meg] or [0]), sefaria_allapot=al,
                 sefaria_rid=rid, sefaria_idezet=idezet)
        if r['itelet'] != 'javasolt_igazolt':
            r['allapot'] = 'kint'
        elif al == 'regi_all_helyben':
            r['allapot'] = 'sefaria_a_mait'                 # DT-F241dpr: ahol a Sefaria a mait támogatja, nem javítunk
        elif AL.megjegyzes(c[s:e], uj) or any(uj.count(a) - uj.count(b) != c[s:e].count(a) - c[s:e].count(b) for a, b in ('()', '[]')):
            r['allapot'] = 'megjegyzes_vagy_zarojel'
        elif not el:
            r['allapot'] = 'nincs_mai_hivatkozas'           # nem hibás hivatkozás cseréje, hanem beszúrás
        elif any(B.valtozo_heber(c, s, c[s:e], uj)):
            r['allapot'] = 'heber_szo_is_valtozik'
        else:
            v = [V.alakok(h)[0] for h in meg]
            szo = {h: next(a for st, a in A.tahot.v[h] if st.startswith(k[0][:5])) for h in v}
            tahot = ['TAHOT::%s::igazol::%s' % x for x in dict.fromkeys(szo.items())]
            sef = sefaria_tetel(A.J, F[rid], idezet, meg) if al.startswith('igazolt') else ''
            r['tanuk'] = ' ;; '.join(([sef] if sef else []) + tahot)
            r['allapot'] = 'jelolt' if sef else 'egy_tanu'
            if sef:
                sor = dict(tabla=lista.BDB, kulcs='strong=%s|sorszam=%s' % k, mezo='szoveg', regi=c[s:e], uj=uj, ok='igehely', tanuk=r['tanuk'],
                           indok='x', proveniencia='x')
                jo, ok = B.tanu_itelet(sor, A.J, A.W)
                if not jo:
                    r['allapot'] = 'kapu:' + B.okkod(ok)
    return ki


def jeloltek(W):
    """a beírásra jelölt igehelyek a cserelista bemeneti alakjában (`tanuk`: a két tanú tétele)"""
    return [dict(r, leletek=r['id'], fajta='igehely', ut='igehely', kezi='-', helyek='') for r in
            AL.t(W + AL.KI + 'igehelyek.tsv') if r['allapot'] == 'jelolt']


def main(W, API):
    A = AL.Alap(W, API)
    sorok = epit(A, API)
    AL.I.tsv(W + AL.KI + 'igehelyek.tsv', OSZLOPOK, sorok,
             '# proveniencia: scope=leletek.tsv %d igehely-jelzése az 1. adag utáni bdb_szakaszok.tsv-n | forras=TAHOT_kivonat.tsv (a szócikk Strong-száma), '
             'Sefaria-BDB helyi archívum; masodik/igehelyek.py | ts=2026-12-30\n' % len(sorok))
    C = collections.Counter
    print('igehely', len(sorok), dict(C(r['itelet'] for r in sorok).most_common()))
    print('nem mérhető', dict(C(r['allapot'] or 'nincs feloldható javasolt hivatkozás' for r in sorok if r['itelet'] == 'nem_merheto').most_common()))
    print('javasolt igazolt', dict(C(r['allapot'] for r in sorok if r['itelet'] == 'javasolt_igazolt').most_common()))
    print('Sefaria ítéletenként', {x: dict(C(r['sefaria_allapot'] for r in sorok if r['itelet'] == x).most_common()) for x in ITELET.values()})
    for x in ('jelolt', 'egy_tanu'):
        S = sorted(float(r['esely']) for r in sorok if r['allapot'] == x)
        if S:
            print(x, 'véletlen egyezés esélye: medián %.2f, átlag %.2f' % (S[len(S) // 2], sum(S) / len(S)))


if __name__ == '__main__':
    main(*sys.argv[1:3])
