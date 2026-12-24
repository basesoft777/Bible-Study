#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F241 KI16.7: a csere.tsv és a pr1355_atvitel.tsv ellenőrzése. A készítő szkript kódját nem használja.

    python naplok/KI16_7_ELOKESZITES/ellenoriz.py            ellenőrzés; kilépési kód 1, ha hiba van
    python naplok/KI16_7_ELOKESZITES/ellenoriz.py --proba    bukó próba: minden elrontott változatnak buknia kell

Beírás előtt a gyűjtőág akkori fejére újra kell futtatni: a régi szövegek sha1-e a mai táblához mérődik.
TSV: split('\\t')."""
import collections
import hashlib
import json
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(ITT))
sys.path.insert(0, os.path.join(GY, 'eszkozok'))
import szerep_kizart as SZKZ  # noqa: E402
from lapgen import szokincs  # noqa: E402
from lapgen.bemenet import olvasoi_indok  # noqa: E402

BLOKK = {'HAMART-001': 'naplok/F123_teljesseg_HAMART-001_blokkok.tsv',
         'TEREMT-001': 'naplok/F239_U1_TEREMT-001_teljesseg_blokkok.tsv',
         'ALVIL-001': 'naplok/F123_teljesseg_ALVIL-001_blokkok.tsv'}
MERES = {'HAMART-001': 'naplok/F123_teljesseg_HAMART-001.tsv',
         'TEREMT-001': 'naplok/F239_U1_TEREMT-001_teljesseg.tsv',
         'ALVIL-001': 'naplok/F123_teljesseg_ALVIL-001.tsv'}
IK = r'(?:meg|el|ki|be|fel|le|össze|szét)?'
SZO = {'átok': IK + r'(?:átok|átk)', 'erőszak': 'erőszak', 'erőszakos': 'erőszakos', 'tövis': 'tövis',
       'romlás': r'roml(?!adék)', 'elront': 'elront', 'megront': 'megront', 'romol': 'romol(?!hat)', 'megromol': 'megrom[lo]',
       'romolhatatlan': 'romolhatatlan', 'romolhatatlanság': 'romolhatatlanság', 'mély': 'mély(?!ség|ed)',
       'mélyed': 'mélyed', 'mélység': 'mélység(?!es)', 'mélységes': 'mélységes', 'örvény': 'örvény', 'fenék': 'fenék',
       'koporsó': 'koporsó', 'sír': r'sír(?!ás|bolt|göd|dog|domb|emlék|ánk|o-)', 'sírás': 'sírás', 'sírbolt': 'sírbolt',
       'sírgödör': 'sírgöd', 'sírdomb': 'sírdomb', 'síremlék': 'síremlék', 'síránkozik': 'síránkoz',
       'sírdogál': 'sírdogál', 'síródal': 'síródal'}
SZOLISTA = r'((?:»[^«»]+«(?:, illetve |, | vagy )?)+)'
NEV = r'(\S+) \(([^)]+)\)'
BIZTOS = re.compile(r'(Itt|Ezekben a versekben) (?:az?) %s (?:a (héber|görög)|az (arámi)) %s fordítása\.'
                    r'( A Mt 7:16-ban a bogáncs szava is áll, de a vers nem utal vissza a láncra\.)?' % (SZOLISTA, NEV))
BIZONYTALAN = re.compile(r'A Károliban (itt|ezekben a versekben) is %s áll, de (a versben nincs|egyikben sincs) ott (.+)\.'
                         % SZOLISTA)
ELOTAG = re.compile(r'^Összesítő sor (\d+) versre \((?:a sor igehelye a blokk egy verse áll|az első itt áll)\): ')
NEV_KIVETEL = {'H6009': 'a szótő a TAHOT-ban עָמֹק, a mondat a mai sor עָמַק alakját tartja'}
# a kérdéscsomag 1. a)–j) és 2. pontjának szövege, szó szerint; kulcs: (motívum, régi sor igehelye, Strong)
JOVAHAGYOTT = {
    ('HAMART-001', '2Kir 22:19', 'H7045'): (8, 'Ezekben a versekben az »átok« a héber קְלָלָה (kelálá) fordítása.'),
    ('HAMART-001', '4Móz 22:11', 'H6895'): (10, 'Ezekben a versekben az »átok« a héber קָבַב (kávav) fordítása.'),
    ('HAMART-001', 'Péld 10:15', 'H4288'): (4, 'Ezekben a versekben a »romlás« a héber מְחִתָּה (mechittá) fordítása.'),
    ('HAMART-001', '2Krón 25:18', 'H2336'): (4, 'Ezekben a versekben a »tövis« a héber חוֹחַ (chóach) fordítása.'),
    ('HAMART-001', '4Móz 5:21', 'H0423'): (8, 'Ezekben a versekben az »átok« a héber אָלָה (álá) fordítása.'),
    ('TEREMT-001', '1Móz 2:21', 'H8639'): (6, 'Ezekben a versekben a »mély« a héber תַּרְדֵּמָה (tardémá) fordítása.'),
    ('TEREMT-001', 'Ez 26:20', 'H8482'): (5, 'Ezekben a versekben a »mélység«, illetve »mély« a héber תַּחְתִּי (tachtí) fordítása.'),
    ('HAMART-001', '1Móz 34:2', 'H2555'): (9, 'A Károliban ezekben a versekben is »erőszak« áll, de egyikben sincs ott a חָמָס (chámász).'),
    ('HAMART-001', '1Kir 11:27', 'H7843+G5351+G5356'): (58, 'A Károliban ezekben a versekben is »romlás«, »elront«, »megront«, »romol« vagy »megromol« áll, de egyikben sincs ott sem a שָׁחַת (sáchat), sem a φθείρω (ftheiró), sem a φθορά (fthora).'),
    ('TEREMT-001', '2Sám 22:17', 'H8415+G0012'): (5, 'A Károliban ezekben a versekben is »mélység« vagy »mélységes« áll, de egyikben sincs ott sem a תְּהוֹם (tehóm), sem az ἄβυσσος (abüsszosz).'),
    ('HAMART-001', 'Ján 19:2', 'G0173'): (9, 'Ezekben a versekben a »tövis« a görög ἄκανθα (akantha) fordítása. A Mt 7:16-ban a bogáncs szava is áll, de a vers nem utal vissza a láncra.'),
}
# ismert, indokolt eltérés a jóváhagyott szövegtől
ELTERO_JOVAHAGYOTT = {('TEREMT-001', 'Ez 26:20', 'H8482'): 'a g) pont »mély« szava az öt vers egyikében sem áll'}


def sha1(s):
    return hashlib.sha1(s.encode('utf-8')).hexdigest()


def betuk(s):
    """Mássalhangzók, ill. ékezet nélküli betűk: az alapalak összevetéséhez."""
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c)[0] == 'L').lower()


def tabla(ut):
    with open(os.path.join(GY, ut), encoding='utf-8') as f:
        s = [x.rstrip('\r') for x in f.read().split('\n') if x and not x.startswith('#')]
    fej = s[0].split('\t')
    return [dict(zip(fej, x.split('\t'))) for x in s[1:]]


class Forras:
    def __init__(self):
        self.karoli = {r['Igehely']: r['Károli-szöveg (teljes vers)'] for r in tabla('konkordancia/Karoli_1908.tsv')}
        self.tok, self.lemma = collections.defaultdict(set), collections.defaultdict(set)
        for ut in ('konkordancia/TAHOT_kivonat.tsv', 'konkordancia/TAGNT_kivonat.tsv'):
            for r in tabla(ut):
                self.tok[r['Igehely']].add(r['Strong-szám'])
                self.lemma[r['Strong-szám']].add(betuk(r['Szótő']))
        self.valt = collections.defaultdict(set)
        for r in tabla('konkordancia/TAGNT_valtozatok.tsv'):
            self.valt[r['igehely']].add(r['strong'])
        with open(os.path.join(GY, 'adat', 'jeloltek.tsv'), encoding='utf-8') as f:
            self.jel = [x.split('\t') for x in f.read().split('\n')]
        self.o = {k: i for i, k in enumerate(self.jel[1])}
        self.halo = {}
        for m, ut in MERES.items():
            p = next(r['proveniencia'] for r in tabla(ut) if r['halo'] == 'strong')
            self.halo[m] = set(re.search(r'strong=([^ ]+)', p).group(1).split('+'))
        self.blokk = {m: tabla(ut) for m, ut in BLOKK.items()}
        self.kulon = {(s[0], s[1]) for s in self.jel if len(s) > 2 and 'külön sor' in s[self.o['forras_kereses']]}
        with open(os.path.join(GY, 'naplok', 'INDOK_ITELET', 'karoli_sorlista.jsonl'), encoding='utf-8') as f:
            self.sorlista = {r['sor']: r['versek'] for r in map(json.loads, f)}
        self.okok = {m: SZKZ.okok(m) for m in BLOKK}


def szavai(szoveg):
    return re.findall(r'[^\W\d_]+(?:-[^\W\d_]+)*', szoveg.lower())


def nevek_egyeznek(f, strongok, nevek):
    """A megnevezett alapalakok betűi egyeznek-e a Strongok TAHOT/TAGNT-szótövével, sorrendben."""
    return len(strongok) == len(nevek) and all(s in NEV_KIVETEL or betuk(n) in f.lemma[s] for s, n in zip(strongok, nevek))


def ellenoriz(f, sorok):
    h, jelzes = [], []
    volt = collections.defaultdict(collections.Counter)
    kulcs, regi_sor = collections.Counter(), collections.OrderedDict()
    for r in sorok:
        m, n, vs = r['id'], int(r['uj_versszam']), [v for v in r['versek'].split('; ') if v]
        nevje = '%s %s (%s. sor)' % (m, r['uj_igehely'] or r['regi_igehely'], r['regi_sor'])
        j = f.jel[int(r['regi_sor']) - 1]
        regi = j[f.o['indoklas']] if len(j) > f.o['indoklas'] else ''
        if (j[0], j[1], j[f.o['jelolt_tipus']], j[f.o['cel_id']]) != (m, r['regi_igehely'], r['jelolt_tipus'], r['cel_id']):
            h.append('régi kulcs: %s' % nevje)
        if sha1(regi) != r['regi_indoklas_sha1'] or regi != r['regi_indoklas']:
            h.append('régi szöveg: %s' % nevje)
        if sha1(j[f.o['forras_kereses']]) != r['regi_forras_kereses_sha1']:
            h.append('régi forrás-mező: %s' % nevje)
        regi_sor[int(r['regi_sor'])] = (m, int(r['regi_versszam']), regi)
        if r['sorsa'] == 'megszunik':
            if vs or n or r['uj_indoklas']:
                h.append('megszűnő sor tartalommal: %s' % nevje)
            continue
        kulcs[(m, r['uj_igehely'])] += 1
        volt[m].update(vs)
        if len(vs) != n or r['uj_igehely'] not in vs or r['fajta'] != ('egyverses' if n == 1 else 'többverses'):
            h.append('versszám, kulcs vagy fajta: %s' % nevje)
        if SZKZ.csoport_versszam(r['uj_forras_kereses']) != n:
            h.append('a forrás-mező versszáma: %s' % nevje)
        if not r['proveniencia'].startswith('scope='):
            h.append('proveniencia: %s' % nevje)
        t = r['uj_indoklas']
        if r['bizonyossag'] == 'nyitva':
            if t or not r['nyitott']:
                h.append('nyitott sor szöveggel vagy indok nélkül: %s' % nevje)
            continue
        e = ELOTAG.match(t)
        if not e or int(e.group(1)) != n:
            h.append('előtag: %s' % nevje)
            continue
        if t != unicodedata.normalize('NFC', t):
            h.append('nem NFC alak: %s' % nevje)
        test, strongok = t[e.end():], r['strong'].split('+')
        if r['bizonyossag'] == 'biztos':
            x = BIZTOS.fullmatch(test)
            if not x:
                h.append('minta (biztos): %s' % nevje)
                continue
            szam, szok, nevek = x.group(1) == 'Itt', x.group(2), [x.group(5)]
            for v in vs:
                if strongok[0] not in f.tok[v]:
                    h.append('biztos, de a %s nem áll a versben: %s, %s' % (strongok[0], nevje, v))
            if (x.group(7) is not None) != ('Mt 7:16' in vs):
                h.append('a Mt 7:16 megjegyzése: %s' % nevje)
        elif r['bizonyossag'] == 'bizonytalan':
            x = BIZONYTALAN.fullmatch(test)
            if not x or (x.group(1) == 'itt') != (x.group(3) == 'a versben nincs'):
                h.append('minta (bizonytalan): %s' % nevje)
                continue
            szam, szok = x.group(1) == 'itt', x.group(2)
            nevek = [a for a, _ in re.findall(NEV, x.group(4))]
            if len(re.findall(r'\bsem az? ', x.group(4))) != (len(nevek) if len(nevek) > 1 else 0):
                h.append('a „sem” kötés: %s' % nevje)
            for v in vs:
                for s in strongok:
                    if s in f.tok[v] or s in f.valt[v]:
                        h.append('bizonytalan, de a %s ott áll: %s, %s' % (s, nevje, v))
                for s in sorted(f.halo[m] & (f.tok[v] | f.valt[v]) - set(strongok)):
                    h.append('bizonytalan, de a háló %s szava ott áll: %s, %s' % (s, nevje, v))
        else:
            h.append('ismeretlen bizonyosság: %s' % nevje)
            continue
        if szam != (n == 1):
            h.append('egyes/többes szám: %s' % nevje)
        if not nevek_egyeznek(f, strongok, nevek):
            h.append('a megnevezett szó és a Strong-szám: %s' % nevje)
        szok = re.findall('»([^«]+)«', szok)
        for v in vs:
            if v not in f.karoli or not f.tok[v]:
                h.append('ismeretlen vers: %s, %s' % (nevje, v))
            elif not any(re.match(SZO[w], y) for w in szok for y in szavai(f.karoli[v])):
                h.append('a magyar szó nem áll a versben: %s, %s' % (nevje, v))
        for w in szok:
            if not any(re.match(SZO[w], y) for v in vs for y in szavai(f.karoli.get(v, ''))):
                h.append('a »%s« a sor egyik versében sem áll: %s' % (w, nevje))
        h += ['lapgen-kapu: %s: %s' % (nevje, q) for q in olvasoi_indok.olvasoi_hibak(test, n == 1)
              + sorted(set(szokincs.talalatok(test)))]
        a, b = SZKZ.elutasitas_oka(regi, f.okok[m]), SZKZ.elutasitas_oka(t, f.okok[m])
        if a != b:
            jelzes.append('az elutasítási ok címkéje változna: %s: „%s” → „%s”' % (nevje, a, b))
    # versmegmaradás: a régi sorok versei (a blokklistákból, nem a készítőtől) = az új sorok versei, mind egyszer
    regi_v = collections.defaultdict(set)
    for s, (m, n, regi) in regi_sor.items():
        fk = f.jel[s - 1][f.o['forras_kereses']]
        b = re.search(r'blokk=([^),\s]+)', fk).group(1)
        lista = {re.sub('^JSir ', 'Sir ', x['igehely']) for x in f.blokk[m]
                 if x['blokk'] == b and x.get('halo', 'karoli') == 'karoli'}
        if 'külön sorban áll' in fk:
            lista &= set(f.sorlista[s])
        if len(lista) != n or int(ELOTAG.match(regi).group(1)) != n or lista != set(f.sorlista[s]):
            h.append('a régi sor versszáma: %s %d. sor (%d, %d)' % (m, s, len(lista), n))
        regi_v[m] |= lista
    if set(regi_sor) != set(f.sorlista):
        h.append('hiányzó régi sor: %s' % sorted(set(regi_sor) ^ set(f.sorlista)))
    for m in BLOKK:
        for v in sorted(regi_v[m] - set(volt[m])):
            h.append('elveszett vers: %s %s' % (m, v))
        for v in sorted(set(volt[m]) - regi_v[m]):
            h.append('idegen vers: %s %s' % (m, v))
        h += ['több új sorban álló vers: %s %s' % (m, v) for v, c in volt[m].items() if c > 1]
    masok = {(s[0], s[1]) for i, s in enumerate(f.jel, 1)
             if len(s) > f.o['jelolt_tipus'] and s[f.o['jelolt_tipus']] == 'elofordulas' and i not in regi_sor}
    h += ['ismétlődő új kulcs: %s %s' % k for k, c in kulcs.items() if c > 1 or k in masok]
    for (m, hely, st), (n, szoveg) in JOVAHAGYOTT.items():
        t = [r for r in sorok if (r['id'], r['regi_igehely'], r['strong']) == (m, hely, st)]
        if len(t) != 1 or int(t[0]['uj_versszam']) != n:
            h.append('a jóváhagyott sor nincs meg: %s %s %s' % (m, hely, st))
        elif ELOTAG.sub('', t[0]['uj_indoklas']) != unicodedata.normalize('NFC', szoveg):
            if (m, hely, st) in ELTERO_JOVAHAGYOTT:
                jelzes.append('eltér a jóváhagyott szövegtől: %s %s: %s' % (m, hely, ELTERO_JOVAHAGYOTT[(m, hely, st)]))
            else:
                h.append('eltér a jóváhagyott szövegtől: %s %s' % (m, hely))
    return h, jelzes


def pr1355_hibak(sorok):
    h, mai = [], {}
    for r in sorok:
        if r['tabla'] not in mai:
            with open(os.path.join(GY, r['tabla']), encoding='utf-8') as f:
                mai[r['tabla']] = f.read().split('\n')
        regi, uj = r['regi_sor'].replace('⇥', '\t'), r['uj_sor'].replace('⇥', '\t')
        if (regi and sha1(regi) != r['regi_sor_sha1']) or sha1(uj) != r['uj_sor_sha1']:
            h.append('sha1: %s %s' % (r['tabla'], r['kulcs']))
        if r['allapot'] == 'atviheto' and (mai[r['tabla']][int(r['gyujtoag_sora']) - 1] != regi):
            h.append('a gyűjtőág sora eltér: %s %s' % (r['tabla'], r['kulcs']))
        if r['allapot'] == 'uj_sor' and uj in mai[r['tabla']]:
            h.append('az új sor már bent van: %s %s' % (r['tabla'], r['kulcs']))
        if r['allapot'] not in ('atviheto', 'uj_sor'):
            h.append('nem átvihető: %s %s (%s)' % (r['tabla'], r['kulcs'], r['allapot']))
    return h


def proba(f, sorok):
    """Bukó próba: minden elrontott másolatnak a várt hibát kell adnia."""
    def sor(**k):
        return next(i for i, r in enumerate(sorok) if all(r[a] == b for a, b in k.items()))
    alka = sor(id='HAMART-001', regi_igehely='4Móz 5:21')
    kel = sor(id='HAMART-001', uj_igehely='2Kir 22:19')
    nagy = sor(id='HAMART-001', regi_igehely='1Kir 11:27', bizonyossag='bizonytalan')
    egy = sor(id='HAMART-001', uj_igehely='2Kor 12:7')
    tov = sor(id='HAMART-001', uj_igehely='Ján 19:2')

    def cserel(i, mezo, a, b):
        def g(s):
            assert a in s[i][mezo], (mezo, a)
            s[i][mezo] = s[i][mezo].replace(a, b, 1)
        return g

    def vers_cserel(i, uj):
        def g(s):
            l = s[i]['versek'].split('; ')
            l[-1] = uj
            s[i]['versek'] = '; '.join(l)
        return g
    esetek = [
        ('téves Strong-szám a biztos sorban', 'nem áll a versben', cserel(egy, 'strong', 'G4647', 'G0173')),
        ('téves alapalak a mondatban', 'a megnevezett szó és a Strong-szám', cserel(egy, 'uj_indoklas', unicodedata.normalize('NFC', 'σκόλοψ'), 'ἄκανθα')),
        ('téves magyar szó', 'a magyar szó nem áll a versben', cserel(egy, 'uj_indoklas', '»tövis«', '»romlás«')),
        ('bizonytalan sorba motívumszós vers kerül (1Móz 6:11, H7843)', 'ott áll', vers_cserel(nagy, '1Móz 6:11')),
        ('kimaradó megnevezett szó', 'a megnevezett szó és a Strong-szám', cserel(nagy, 'uj_indoklas', unicodedata.normalize('NFC', ', sem a φθορά (fthora)'), '')),
        ('elveszett vers', 'elveszett vers', vers_cserel(alka, '4Móz 5:21')),
        ('két sorban álló vers (Jer 42:18 a kelálá sorában is)', 'több új sorban', vers_cserel(kel, 'Jer 42:18')),
        ('rossz versszám az előtagban', 'előtag', cserel(alka, 'uj_indoklas', 'sor 8 versre', 'sor 9 versre')),
        ('elavult régi szöveg', 'régi szöveg', cserel(alka, 'regi_indoklas_sha1', sorok[alka]['regi_indoklas_sha1'][:6], '000000')),
        ('törölt Mt 7:16-megjegyzés', 'Mt 7:16', cserel(tov, 'uj_indoklas', ' A Mt 7:16-ban a bogáncs szava is áll, de a vers '
                                                        'nem utal vissza a láncra.', '')),
        ('kitalált mondat', 'minta (biztos)', cserel(egy, 'uj_indoklas', 'fordítása.', 'fordítása, nem a motívumé.')),
        ('kihagyott régi sor', 'hiányzó régi sor', lambda s: s.pop(egy)),
    ]
    rossz = 0
    for nev, vart, ront in esetek:
        s = [dict(r) for r in sorok]
        ront(s)
        h, _ = ellenoriz(f, s)
        jo = any(vart in x for x in h)
        rossz += not jo
        print('%s  %s (%d hiba)' % ('BUKIK, helyes' if jo else 'ÁTMENT, HIBÁS PRÓBA', nev, len(h)))
    return rossz


def main():
    f = Forras()
    sorok = tabla('naplok/KI16_7_ELOKESZITES/csere.tsv')
    h, jelzes = ellenoriz(f, sorok)
    h += pr1355_hibak(tabla('naplok/KI16_7_ELOKESZITES/pr1355_atvitel.tsv'))
    for x in h:
        print('HIBA:', x)
    for x in jelzes:
        print('JELZÉS:', x)
    el = [r for r in sorok if r['sorsa'] != 'megszunik']
    vs = collections.Counter()
    for r in el:
        vs[r['bizonyossag']] += int(r['uj_versszam'])
    print('régi sor %d, új sor %d, megszűnő %d; sorok: %s; versek: %s; motívumonként: %s' % (
        len({r['regi_sor'] for r in sorok}), len(el), len(sorok) - len(el),
        dict(collections.Counter(r['bizonyossag'] for r in el)), dict(vs),
        {m: (sum(r['id'] == m for r in el), sum(int(r['uj_versszam']) for r in el if r['id'] == m)) for m in BLOKK}))
    print('hiba: %d, jelzés: %d' % (len(h), len(jelzes)))
    if '--proba' in sys.argv:
        r = proba(f, sorok)
        print('bukó próba: %s' % ('mind bukik' if not r else '%d nem bukott' % r))
        return 1 if h or r else 0
    return 1 if h else 0


if __name__ == '__main__':
    sys.exit(main())
