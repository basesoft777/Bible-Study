#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV (F241-KI23.9): a BDB-cserék verspróbája a TAHOT-on. Könyvtár és két mérés; adatot nem ír.

Verspróba: a csere változó héber futamai (egész szavakként, mássalhangzósan, az előtag-morfémák a szó részei; a
geresszel rövidített szó a versbeli szó eleje, illetve a szócikk címszava) állnak-e a szakaszban idézett versek
valamelyikében; puszta igehely-csere esetén a hivatkozott versben áll-e a szócikk Strong-száma.
`python vers_proba.py`: a pe_mem cserék mérése (pe_mem_versproba.tsv) és a Sefaria szórendi megbízhatósága
(sefaria_szorend.tsv). TSV: split / join.
"""
import collections
import glob
import json
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(ITT))
sys.path[:0] = [os.path.join(GY, 'eszkozok', 'beolvaszto'), ITT]
import beolvaszt as B  # noqa: E402
import beolvaszt_maqqef_javit as M  # noqa: E402
from valodi_sorrend_proba import szavak  # noqa: E402

MAPPA = 'naplok/BEOLVASZTAS/bdb_pr/'
EN_UT, HU_UT = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
ANGOL = ('Genesis=1Móz Exodus=2Móz Leviticus=3Móz Numbers=4Móz Deuteronomy=5Móz Joshua=Józs Judges=Bír Ruth=Ruth '
         'I_Samuel=1Sám II_Samuel=2Sám I_Kings=1Kir II_Kings=2Kir I_Chronicles=1Krón II_Chronicles=2Krón Ezra=Ezsd '
         'Nehemiah=Neh Esther=Eszt Job=Jób Psalms=Zsolt Proverbs=Péld Ecclesiastes=Préd Song_of_Songs=Én Isaiah=Ézs '
         'Jeremiah=Jer Lamentations=JSir Ezekiel=Ez Daniel=Dán Hosea=Hós Joel=Jóel Amos=Ám Obadiah=Abd Jonah=Jón '
         'Micah=Mik Nahum=Náh Habakkuk=Hab Zephaniah=Zof Haggai=Hag Zechariah=Zak Malachi=Mal Psa=Zsolt Isa=Ézs '
         'Neh=Neh Deut=5Móz Exod=2Móz Josh=Józs Judg=Bír Chr=Krón Kin=Kir Sam=Sám')
nfc = lambda t: unicodedata.normalize('NFC', t)
BETU = re.compile('[\u05d0-\u05ea\ufb1d-\ufb4f]')
FUTAM = re.compile('[\u0591-\u05c7\u05d0-\u05f4\ufb1d-\ufb4f]+(?: [\u0591-\u05c7\u05d0-\u05f4\ufb1d-\ufb4f]+)*')
HIV = re.compile(r'(?<![\w:])(?:((?:[1-5] ?)?[A-ZÁÉÍÓÖŐÚÜ][A-Za-záéíóöőúüű]+)\.? ?)?(\d{1,3})[:·](\d{1,3})')


def futamok(t):
    return [nfc(f) for f in FUTAM.findall(t) if BETU.search(f)]


def valtozo(regi, uj):
    """(csak a régiben, csak az újban álló héber futamok)."""
    a, b = futamok(regi), futamok(uj)
    return [x for x in a if x not in b], [x for x in b if x not in a]


def strong_kulcs(st):
    return int(re.match(r'[HG]0*(\d+)', st)[1])


class Versek:
    def __init__(self):
        konyv = M.konyvtabla()
        konyv.update({a.replace('_', ''): h for a, h in (x.split('=') for x in ANGOL.split())})
        konyv.update({h: h for h in list(konyv.values())})
        # a BDB-szöveg hosszú angol nevei („1 Chronicles”, „2 Samuel”)
        for x in ANGOL.split():
            a_, h_ = x.split('=')
            for r_, n_ in (('II_', '2'), ('I_', '1')):
                if a_.startswith(r_):
                    konyv[n_ + a_[len(r_):]] = h_
        konyv.update({'1Ki': '1Kir', '2Ki': '2Kir', '1Kings': '1Kir', '2Kings': '2Kir', '1Samuel': '1Sám', '2Samuel': '2Sám', 'Psalm': 'Zsolt'})
        self.konyv = konyv
        sorok = collections.OrderedDict()
        self.lemma = {}
        for s in M.olvas(M.ut('konkordancia', 'TAHOT_kivonat.tsv'))[1:]:
            p = s.rstrip('\r').split('\t')
            if len(p) > 4:
                sorok.setdefault(p[0], []).append((p[1], p[2], p[4]))
        self.vers = {}
        for hely, toks in sorok.items():
            w, elo = [], None                                # szó: [mássalhangzók, nyers, {Strong: lemma}]
            for st, alak, lemma in toks:
                m = re.match(r'H0*(\d+)', st)
                k = int(m[1]) if m else 0
                a = M.nv(alak)
                if re.match(r'H900[1-9]$|H9010$', st):
                    elo = elo or ['', '', {}]
                    elo[0] += a
                    elo[1] += alak
                    continue
                if st.startswith('H90') and w and not elo:
                    w[-1][0] += a
                    w[-1][1] += alak
                    continue
                elo = elo or ['', '', {}]
                elo[2][k] = M.nv(lemma)
                w.append([elo[0] + a, elo[1] + alak, elo[2]])
                self.lemma.setdefault(k, M.nv(lemma))
                elo = None
            self.vers[hely] = w
        # a TAHOT könyvjelei három könyvnél eltérnek a BDB-szövegben és a normalizáló táblában használttól
        for tahot, kanon in (('Sir', 'JSir'), ('Ámós', 'Ám'), ('Sof', 'Zof')):
            for hely in [h for h in self.vers if h.startswith(tahot + ' ')]:
                self.vers[kanon + hely[len(tahot):]] = self.vers[hely]
        self._szakasz = {}

    def hivek(self, t):
        """[(pozíció, igehely)] a szövegben; a könyv a megelőző hivatkozásból öröklődik."""
        ki, konyv = [], None
        for m in HIV.finditer(t):
            if m[1]:
                konyv = self.konyv.get(m[1].replace(' ', ''), konyv if m[1] in ('Qr', 'Kt') else None)
            if konyv:
                ki.append((m.start(), '%s %d:%d' % (konyv, int(m[2]), int(m[3]))))
        return ki

    def idezett(self, szoveg, p):
        """A szövegben idézett, a TAHOT-ban meglévő versek, a `p` helytől mért távolság szerint."""
        ki = []
        for q, h in sorted(self.hivek(szoveg), key=lambda x: abs(x[0] - p)):
            if h in self.vers and h not in ki:
                ki.append(h)
        return ki

    def talal(self, hely, futam, st):
        """A futam a vers egész szavaiként: a talált versbeli szavak nyers alakja, különben None."""
        k, v = strong_kulcs(st), self.vers[hely]
        minta = szavak(futam)
        if not minta:
            return None

        def illik(w, b, rov):
            if not rov:
                return w[0] == b
            return w[0].startswith(b) or (k in w[2] and (w[2][k].startswith(b)
                                                         or w[2][k].startswith(b.lstrip('והבלמכש') or b)))
        for i in range(len(v) - len(minta) + 1):
            if all(illik(w, b, r) for w, (b, r) in zip(v[i:], minta)):
                return ''.join(w[1] for w in v[i:i + len(minta)])
        return None

    def proba(self, st, idezett, regi, uj, elozo, utana):
        """{'eredmeny': uj|regi|mindketto|egyik_sem|nincs_vers, 'uj': [(vers, idézet)], 'regi': [...],
        'versek': [a döntésben érintett versek]}."""
        hr, hu = valtozo(regi, uj)
        ki = {'uj': [], 'regi': [], 'versek': []}
        if hr or hu:
            def keres(f):
                return next(((h, q) for h in idezett for q in [self.talal(h, f, st)] if q), None)
            for nev, futamlista in (('uj', hu), ('regi', hr)):
                t = [keres(f) for f in futamlista]
                if t and all(t):
                    ki[nev] = t
            van_vers = bool(idezett)
        else:
            def hiv(d):
                t = elozo + d + utana
                return {h for q, h in self.hivek(t) if q < len(elozo) + len(d)
                        and HIV.match(t, q) and HIV.match(t, q).end() > len(elozo)}
            a, b = hiv(regi), hiv(uj)
            k = strong_kulcs(st)
            for nev, halmaz in (('uj', b - a), ('regi', a - b)):
                t = [(h, ''.join(w[1] for w in self.vers[h] if k in w[2])) for h in sorted(halmaz) if h in self.vers]
                if t and all(q for _h, q in t):
                    ki[nev] = t
                ki['versek'] += [h for h, _ in t]
            van_vers = bool(ki['versek'])
        ki['eredmeny'] = ('nincs_vers' if not van_vers else 'mindketto' if ki['uj'] and ki['regi'] else
                          'uj' if ki['uj'] else 'regi' if ki['regi'] else 'egyik_sem')
        for h, _q in ki['uj'] + ki['regi']:
            if h not in ki['versek']:
                ki['versek'].append(h)
        if not ki['versek']:
            ki['versek'] = idezett[:3]
        return ki

    def szoveg(self, hely):
        return ' '.join(w[1] for w in self.vers[hely])


class Naplo:
    """A közös napló csere-sorai a cellájukkal és a szakaszukban idézett versekkel."""

    def __init__(self, versek):
        self.v = versek
        with open(os.path.join(GY, MAPPA, 'naplo.tsv'), encoding='utf-8', newline='') as f:
            self.sorok = f.read().split('\n')
        self.ix = {c: i for i, c in enumerate(self.sorok[1].split('\t'))}
        self.ma = B.Tablak(GY)
        self._i, en = {}, self.ma.tabla(EN_UT)
        self.szakasz = {(en.cella(i, 'strong'), en.cella(i, 'sorszam')): en.cella(i, 'szoveg')
                        for i in en.adat_sorok()}
        self.parok = collections.defaultdict(list)
        for _n, r in self.cserek():
            if r['tabla'] == EN_UT:
                st, sz = self.kulcs(r)
                self.parok[(st,) + tuple(map(tuple, valtozo(r['regi'], r['uj'])))].append(sz)

    def cserek(self):
        for n in range(2, len(self.sorok)):
            m = self.sorok[n].split('\t')
            if len(m) == len(self.ix) and m[self.ix['fajta']] == 'csere':
                yield n, {c: m[i] for c, i in self.ix.items()}

    def kulcs(self, r):
        k = B.kulcs_bont(r['kulcs'])
        return k['strong'], k.get('sorszam') or k.get('jelentes_szam', '')

    def cella(self, r):
        k = (r['tabla'], r['kulcs'])
        t = self.ma.tabla(r['tabla'])
        if k not in self._i:
            self._i[k] = t.keres(r['kulcs'])
        return t.cella(self._i[k], r['mezo'])

    def idezett(self, r):
        """A csere szakaszában idézett versek. Magyar sornál az angol szakaszé; a `teljes` sornál az azonos héber
        változást hordozó angol szakaszoké, ennek híján a csere 300 karakteres környezetéé."""
        st, sz = self.kulcs(r)
        p, cella = int(r['pozicio']), self.cella(r)
        if r['tabla'] == EN_UT:
            return self.v.idezett(cella, p)
        cimek = [sz[2:]] if sz.startswith('sz') else self.parok.get(
            (st,) + tuple(map(tuple, valtozo(r['regi'], r['uj']))), [])
        ki = []
        for c in cimek:
            t = self.szakasz.get((st, c), '')
            ki += [h for h in self.v.idezett(t, len(t) // 2) if h not in ki]
        return ki or self.v.idezett(cella[max(p - 300, 0):p + 300], min(p, 300))

    def proba(self, r):
        p, cella = int(r['pozicio']), self.cella(r)
        return self.v.proba(self.kulcs(r)[0], self.idezett(r), r['regi'], r['uj'], cella[max(p - 300, 0):p],
                            cella[p + len(r['uj']):p + len(r['uj']) + 12])


def idez(parok):
    return ' | '.join('%s: %s' % (h, q) for h, q in parok)


def tsv_ir(nev, megj, fej, sorok):
    for n, s_ in enumerate(sorok):     # a repóba csak rövid Sefaria-idézet kerülhet (a szerkesztő, 2026-12-23)
        for t in ' ;; '.join(map(str, s_)).split(' ;; '):
            i = t.find('SEFARIA_BDB::')
            if i >= 0 and len(t[i:].split('::', 3)[-1].split('\t')[0]) > 300:
                raise SystemExit('HIBA: %s %d. sor: 300 karakternél hosszabb Sefaria-idézet' % (nev, n + 3))
    with open(os.path.join(GY, MAPPA, nev), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(['# ' + megj, '\t'.join(fej)] + ['\t'.join(' '.join(x.split()) if '\t' in x or '\n' in x
                                                            else x for x in s) for s in sorok]) + '\n')


def sefaria_szorend(v, mappa):
    """A Sefaria-cikkek héber szópárjai a saját definíció-szövegükben idézett versek ellen."""
    stat, ellene = collections.Counter(), []
    latott = set()
    for f in sorted(glob.glob(os.path.join(mappa, '*.json'))):
        with open(f, encoding='utf-8') as g:
            adat = json.load(g)
        for e in adat if isinstance(adat, list) else []:
            if not isinstance(e, dict) or e.get('parent_lexicon') not in ('BDB Dictionary', 'BDB Aramaic Dictionary') \
                    or e.get('rid') in latott:
                continue
            latott.add(e.get('rid'))
            for s in B._szovegertekek(e, {'definition'}):
                versek = []
                for ref in re.findall(r'data-ref="([^"]+)"', s):
                    m = re.match(r'(.+?) (\d+)[:.](\d+)', ref)
                    k = m and v.konyv.get(m[1].replace(' ', ''))
                    h = k and '%s %d:%d' % (k, int(m[2]), int(m[3]))
                    if h and h in v.vers and h not in versek:
                        versek.append(h)
                if not versek:
                    continue
                for fu in futamok(B._CIMKE_RX.sub('', s)):
                    w = [x for x in (M.nv(t) for t in re.split('[ ־]+', fu)) if x]
                    gereszes = '׳' in fu
                    for a, b in zip(w, w[1:]):
                        if a == b or (gereszes and min(len(a), len(b)) < 2):
                            continue
                        egyenes = next((h for h in versek if szopar(v.vers[h], a, b)), None)
                        fordit = next((h for h in versek if szopar(v.vers[h], b, a)), None)
                        if egyenes and fordit:
                            stat['mindkét sorrend áll'] += 1
                        elif egyenes:
                            stat['egyező'] += 1
                        elif fordit:
                            stat['ellentétes'] += 1
                            ellene.append([e.get('rid'), os.path.basename(f), a + ' ' + b, fordit,
                                           v.szoveg(fordit)])
                        else:
                            stat['nem ellenőrizhető'] += 1
    return stat, ellene


def szopar(vers, a, b):
    return any(x[0] == a and y[0] == b for x, y in zip(vers, vers[1:]))


def main():
    v = Versek()
    n = Naplo(v)
    ki, stat = [], collections.Counter()
    for _i, r in n.cserek():
        if 'pe_mem' not in r['ok'].split('+') or 'SEFARIA_BDB::' in r['tanuk']:
            continue
        ny = 'angol' if r['tabla'] == EN_UT else 'magyar'
        hr, hu = valtozo(r['regi'], r['uj'])
        p = n.proba(r)
        if not (hr or hu):
            itelet = 'eldonthetetlen'
        elif p['regi']:
            itelet = 'regi_all' if not p['uj'] else 'mindketto_all'
        elif p['uj']:
            itelet = 'uj_igazolt'
        else:
            itelet = 'eldonthetetlen'
        stat[(ny, itelet)] += 1
        st, sz = n.kulcs(r)
        ki.append([r['azon'], ny, st, sz, r['regi'], r['uj'], itelet, idez(p['uj']), idez(p['regi'])])
    tsv_ir('pe_mem_versproba.tsv', 'A Sefaria által nem igazolt pe_mem cserék verspróbája (F241-KI23.9). Mérés, írás '
           'nélkül. scope=naplo.tsv pe_mem | forras=archivum/bdb_egyreteg/vers_proba.py, TAHOT_kivonat.tsv | '
           'ts=2026-12-23',
           ['azon', 'nyelv', 'strong', 'szakasz', 'regi', 'uj', 'itelet', 'uj_vers', 'regi_vers'], ki)
    for k, x in sorted(stat.items()):
        print('pe_mem', k, x)
    mappa = os.environ.get('PARDES_TANU_BDB') or os.path.expanduser('~/tanu_archivum/pardes_tanu/bdb/api')
    s, ellene = sefaria_szorend(v, mappa)
    ossz = s['egyező'] + s['ellentétes']
    print(dict(s), 'ellentétes arány: %d / %d = %.2f%%' % (s['ellentétes'], ossz, 100 * s['ellentétes'] / ossz))
    tsv_ir('sefaria_szorend.tsv', 'A Sefaria héber szópárjai, amelyek a definícióban idézett versben csak fordítva '
           'állnak (F241-KI23.9). egyező=%d ellentétes=%d mindkettő=%d nem_ellenőrizhető=%d | scope=a helyi '
           'Sefaria-archívum BDB-cikkei | forras=vers_proba.py, TAHOT_kivonat.tsv | ts=2026-12-23'
           % (s['egyező'], s['ellentétes'], s['mindkét sorrend áll'], s['nem ellenőrizhető']),
           ['rid', 'fajl', 'sefaria_szopar_massalhangzos', 'vers', 'vers_szoveg'], ellene)
    osszegzes(stat, s)
    return 0


def osszegzes(stat, s):
    """A két mérés szakasza a naplo_osszegzes.md végén (a sefaria_tanu_meres.py után futtatandó)."""
    with open(os.path.join(GY, MAPPA, 'kategoriak.tsv'), encoding='utf-8') as f:
        kat = [x.split('\t') for x in f.read().split('\n')[2:] if x]
    md = ['', '## Verspróba és a Sefaria szórendje', '',
          'A szerkesztő döntése (2026-12-23) végre van hajtva (`nyitott_cserek.tsv`); a `visszaallitas_javaslat.tsv` '
          'a döntés előtti javaslat. Vak minták: `vak/`.', '',
          'scope=naplo.tsv, a helyi Sefaria-archívum | forras=archivum/bdb_egyreteg/vers_proba.py, TAHOT_kivonat.tsv '
          '| ts=2026-12-23', '',
          '| pe_mem, Sefaria által nem igazolt | új igazolt | régi áll | mindkettő áll | dönthetetlen |',
          '|---|---|---|---|---|']
    for ny in ('angol', 'magyar'):
        md.append('| %s | %s |' % (ny, ' | '.join(str(stat[(ny, k)]) for k in
                                                  ('uj_igazolt', 'regi_all', 'mindketto_all', 'eldonthetetlen'))))
    md += ['', '| heber_sorrend cserék | Sefaria-cikkel | a régi sorrend is áll | csak a régi áll |', '|---|---|---|---|']
    for ny in ('angol', 'magyar'):
        k = [x[5][0] for x in kat if x[1] == ny and 'heber_sorrend' in x[4].split('+')]
        md.append('| %s | %d | %d | %d |' % (ny, len(k) - k.count('7'), k.count('5'), k.count('4')))
    ossz = s['egyező'] + s['ellentétes']
    md += ['', 'A Sefaria szórendje a TAHOT ellen (teljes anyag: a BDB-cikkek héber szópárjai a saját '
           'definíció-szövegükben idézett versekkel): egyező %d, ellentétes %d, azaz **%.2f%%** ellentétes; mindkét '
           'sorrend áll %d, nem ellenőrizhető %d. Név szerint: `sefaria_szorend.tsv`. Korlát: a BDB maga is idéz '
           'átrendezve vagy kihagyással, és a ritka, verssel nem fedett helyekről a szám nem mond semmit.'
           % (s['egyező'], s['ellentétes'], 100 * s['ellentétes'] / ossz, s['mindkét sorrend áll'],
              s['nem ellenőrizhető']), '']
    ut = os.path.join(GY, MAPPA, 'naplo_osszegzes.md')
    with open(ut, encoding='utf-8') as f:
        regi = f.read().split('\n## Verspróba és a Sefaria szórendje')[0]
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(regi.rstrip('\n') + '\n' + '\n'.join(md))


if __name__ == '__main__':
    sys.exit(main())
