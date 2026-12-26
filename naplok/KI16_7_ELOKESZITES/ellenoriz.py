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
                    r'( .+)?' % (SZOLISTA, NEV))
# a biztos mondat után csak ez a három, jóváhagyott megjegyzés állhat (D102; DT-F241kelob); kulcs: a vers
MEGJEGYZES = {
    ('HAMART-001', 'Mt 7:16'): ' A Mt 7:16-ban a bogáncs szava is áll, de a vers nem utal vissza a láncra.',
    ('TEREMT-001', 'Jób 41:31'): ' A Jób 41:31-ben a görög fordítás erre a szóra az ἄβυσσος szót használja, de a héberben '
                                 'nem a tehóm áll; a többi négy versben (például a Mik 7:19 és a Neh 9:11) a görög '
                                 'fordítás sem az ἄβυσσος szót használja.',
    ('TEREMT-001', 'Ézs 44:27'): ' A Septuaginta többlete: a görög fordítás itt az ἄβυσσος szót használja, a héber '
                                 'szövegben viszont nem a tehóm áll.',
}
LXX_IGEN, LXX_NEM = {'Jób 41:31', 'Ézs 44:27'}, {'Mik 7:19', 'Neh 9:11', 'Zsolt 68:23', 'Zsolt 107:24'}
# a nyitva hagyott nyolc vers és a változatlan szövegű Ján 7:49 (DT-F241keloc)
NYITVA = {('ALVIL-001', v) for v in ('Ez 26:20', 'Ez 31:14', 'Ez 32:23', 'Ez 32:24', 'Ján 11:31', 'Bír 21:2', '2Kir 20:3',
                                     'Mk 7:26')}
MARAD = {('HAMART-001', 'Ján 7:49')}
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


# az ISTENTISZT-001 öt összesítő sorának feltétele: a DT-F241kelod szövege
IST_FELTETEL = ('A motívumhoz az a vers tartozik, amelyben a név segítségül hívásának nyelvi szerkezete áll, és a név helyén az Úr '
                'megnevezése: a héberben a קָרָא (kárá) ige a בְּשֵׁם (besém, »a nevén«) vonzattal, a görögben az ἐπικαλέω (epikaleó) '
                'ige az ὄνομα (onoma) szóval. Ahol a név helyén csak névmási rag áll („nevedet”), az a vers nem tartozik ide. '
                'Kimondott kivétel a Kármel-hegyi jelenet (1Kir 18:25–26), ahol Baál neve áll, ellenpontként.')
IST_LEIRAS = 'a név után névmási rag, névmás vagy más név áll, vagy egyik sem'      # az 5. minta megjegyzése (DT-F241keloh)
TOKENEK = collections.defaultdict(list)     # vers → a TAHOT, ill. a TAGNT tokenjei sorrendben (a `Forras` tölti)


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
                TOKENEK[r['Igehely']].append((r['Strong-szám'], r['Rövid jelentés']))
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
        self.regi_okok = {m: SZKZ.okok(m) for m in BLOKK}
        self.okok = self.uj_okok(tabla('naplok/KI16_7_ELOKESZITES/okok_csere.tsv'))
        self.lxx = collections.defaultdict(set)
        mappa = os.path.join(GY, 'konkordancia', 'LXX_OS')
        for n in sorted(os.listdir(mappa)):
            if n.endswith('.tsv'):
                with open(os.path.join(mappa, n), encoding='utf-8') as g:
                    for x in g:
                        c = x.split('\t')
                        if len(c) > 7 and c[2] in LXX_IGEN | LXX_NEM:
                            self.lxx[c[2]].add(betuk(c[7]))

    @staticmethod
    def uj_okok(cserek):
        """A mintaszótár az okok_csere.tsv alkalmazása után (a fájl nem változik)."""
        with open(os.path.join(GY, 'adat', 'elutasitasi_okok.tsv'), encoding='utf-8') as g:
            L = [x.rstrip('\r') for x in g.read().split('\n')]
        for r in cserek:
            i = int(r['tabla_sora']) - 1
            regi, uj = r['regi_sor'].replace('⇥', '\t'), r['uj_sor'].replace('⇥', '\t')
            assert L[i] == regi and sha1(regi) == r['regi_sor_sha1'] and sha1(uj) == r['uj_sor_sha1'], r['tabla_sora']
            L[i] = uj
        s = [x.split('\t') for x in L if x and not x.startswith('#')][1:]
        return {m: [(re.compile(c[2], re.I), c[3]) for c in sorted((c for c in s if c[1] in ('*', m)),
                                                                   key=lambda c: int(c[0]))] for m in BLOKK}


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
        if r['bizonyossag'] in ('nyitva', 'marad'):
            kell = NYITVA if r['bizonyossag'] == 'nyitva' else MARAD
            if not {(m, v) for v in vs} <= kell or (r['bizonyossag'] == 'nyitva') != bool(r['nyitott']):
                h.append('nem engedett nyitott vagy változatlan sor: %s' % nevje)
            if t != re.sub(r'^Összesítő sor \d+ versre', 'Összesítő sor %d versre' % n, regi):
                h.append('a változatlan szöveg eltér a maitól: %s' % nevje)
            jelzes += ['a mai szöveg lapgen-kapuhibája a szűkített sorban: %s: %s' % (nevje, q)
                       for q in olvasoi_indok.olvasoi_hibak(ELOTAG.sub('', t), n == 1)]
            continue
        if r['nyitott'] or {(m, v) for v in vs} & (NYITVA | MARAD):
            h.append('nyitott vers kész sorban: %s' % nevje)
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
            kell = [MEGJEGYZES[(m, v)] for v in vs if (m, v) in MEGJEGYZES]
            if (x.group(7) or '') != unicodedata.normalize('NFC', ''.join(kell)):
                h.append('a jóváhagyott megjegyzés: %s' % nevje)
            if 'a többi négy versben' in (x.group(7) or '') and set(vs) != {'Jób 41:31'} | LXX_NEM:
                h.append('a megjegyzés „többi négy” verse: %s' % nevje)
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
        a, b = SZKZ.elutasitas_oka(regi, f.regi_okok[m]), SZKZ.elutasitas_oka(t, f.okok[m])
        if a != b:
            h.append('az elutasítási ok címkéje változna: %s: „%s” → „%s”' % (nevje, a, b))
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
    # a két minta cseréje a többi jelöltsor címkéjét sem változtathatja meg
    for s in f.jel:
        if len(s) > f.o['jelolt_tipus'] and s[0] in BLOKK and s[f.o['dontes']] == 'elutasítva' \
                and s[f.o['jelolt_tipus']] == 'elofordulas':
            i = s[f.o['indoklas']]
            if SZKZ.elutasitas_oka(i, f.regi_okok[s[0]]) != SZKZ.elutasitas_oka(i, f.okok[s[0]]):
                h.append('a mintacsere más sor címkéjét is változtatja: %s %s' % (s[0], s[1]))
    h += ['a görög fordítás (LXX) mást mutat: %s' % v for v in sorted(LXX_IGEN | LXX_NEM)
          if not f.lxx[v] or (betuk('ἄβυσσος') in f.lxx[v]) != (v in LXX_IGEN)]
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


def blokk_hibak(f, sorok, cserek):
    """A blokklisták a blokk_csere.tsv után: minden új sor kulcsa pontosan a `versek` tagjait adja."""
    h, L = [], {}
    for m, ut in BLOKK.items():
        with open(os.path.join(GY, ut), encoding='utf-8') as g:
            L[ut] = [x.rstrip('\r') for x in g.read().split('\n')]
    for r in cserek:
        x = L[r['fajl']][int(r['fajl_sora']) - 1]
        if x is None or sha1(x) != r['sor_sha1']:
            h.append('blokklista régi sora: %s %s' % (r['fajl'], r['fajl_sora']))
            continue
        c = x.split('\t')
        i = c.index(r['regi_blokk'])
        L[r['fajl']][int(r['fajl_sora']) - 1] = None if r['muvelet'] == 'torles' else '\t'.join(c[:i] + [r['uj_blokk']] + c[i + 1:])
    for r in sorok:
        if r['sorsa'] == 'megszunik':
            continue
        s = [x.split('\t') for x in L[BLOKK[r['id']]] if x and not x.startswith('#')]
        fej, b = s[0], re.search(r'blokk=([^),\s]+)', r['uj_forras_kereses']).group(1)
        t = [re.sub('^JSir ', 'Sir ', c[fej.index('igehely')]) for c in s[1:]
             if c[fej.index('blokk')] == b and ('halo' not in fej or c[fej.index('halo')] == 'karoli')]
        t = [v for v in t if v not in ('Jób 33:22', 'Zsolt 88:5', 'Ézs 14:19', 'Jób 16:22') or r['id'] != 'ALVIL-001']
        if sorted(t) != sorted(r['versek'].split('; ')):
            h.append('a blokklista tagjai: %s %s (%s): %d, a sorban %s' % (r['id'], r['uj_igehely'], b, len(t), r['uj_versszam']))
    return h


def arva_hibak(sorok, arvak):
    """Az árva olvasói indoklások listája pontos: minden sora mai táblasor, és egy új szöveg hash-e sem egyezik vele."""
    h = []
    with open(os.path.join(GY, 'adat', 'olvasoi_indoklasok.tsv'), encoding='utf-8') as g:
        L = g.read().split('\n')
    uj, regi = collections.defaultdict(set), collections.defaultdict(set)
    for r in sorok:
        for hova, t in ((uj, r['uj_indoklas']), (regi, r['regi_indoklas'])):
            if t:
                hova[r['id']] |= {olvasoi_indok.indok_hash(q) for q in olvasoi_indok.lathato_reszek(t)}
    lista = {(r['id'], r['indoklas_hash']) for r in arvak}
    h += ['árva sor sha1: %s' % r['tabla_sora'] for r in arvak if sha1(L[int(r['tabla_sora']) - 1]) != r['sor_sha1']]
    for x in L:
        c = x.split('\t')
        if len(c) > 2 and c[1] in regi[c[0]] and ((c[0], c[1]) in lista) == (c[1] in uj[c[0]]):
            h.append('árva olvasói indoklás: %s %s' % (c[0], c[1]))
    return h


def pr1355_hibak(sorok):
    h, mai = [], {}
    for r in sorok:
        if r['tabla'] not in mai:
            with open(os.path.join(GY, r['tabla']), encoding='utf-8') as f:
                mai[r['tabla']] = f.read().split('\n')
        regi, uj = r['regi_sor'].replace('⇥', '\t'), r['uj_sor'].replace('⇥', '\t')
        if (regi and sha1(regi) != r['regi_sor_sha1']) or sha1(uj) != r['uj_sor_sha1']:
            h.append('sha1: %s %s' % (r['tabla'], r['kulcs']))
        # a beírás kulcsa a teljes régi sor: pontosan egyszer kell állnia, a sorszáma nem számít
        if r['allapot'] == 'atviheto' and mai[r['tabla']].count(regi) != 1:
            h.append('a régi sor nem pontosan egyszer áll a gyűjtőágon: %s %s (%d)' % (
                r['tabla'], r['kulcs'], mai[r['tabla']].count(regi)))
        if r['allapot'] == 'uj_sor' and uj in mai[r['tabla']]:
            h.append('az új sor már bent van: %s %s' % (r['tabla'], r['kulcs']))
        if r['allapot'] not in ('atviheto', 'uj_sor'):
            h.append('nem átvihető: %s %s (%s)' % (r['tabla'], r['kulcs'], r['allapot']))
    return h + ist_hibak(sorok) + ist_feltetel_hibak(sorok) + ist_leiras_hibak(sorok)


def csere_utan(sorok, ut):
    """A tábla sorai a lista cseréi után, mezőkre bontva."""
    with open(os.path.join(GY, ut), encoding='utf-8') as f:
        s = f.read().split('\n')
    cs = {r['regi_sor'].replace('⇥', '\t'): r['uj_sor'].replace('⇥', '\t') for r in sorok if r['tabla'] == ut and r['regi_sor']}
    return [cs.get(x, x).split('\t') for x in s]


def besem_utan(vers):
    """Mi áll a TAHOT-ban a versben a קָרָא (H7121) mellett álló בְּשֵׁם (H9003 + H8034) után: `rag`, `nev`, `egyik_sem`, `Jahve`; üres,
    ha a szerkezet nincs a versben. A két szó távolsága legfeljebb 8 token (a mérés ablaka)."""
    t = TOKENEK[vers]
    ki = set()
    for i, (st, _) in enumerate(t):
        if st == 'H8034' and i and t[i - 1][0] == 'H9003' and any(x[0] == 'H7121' for x in t[max(0, i - 8):i + 9]):
            kov = t[i + 1] if i + 1 < len(t) else ('', '')
            ki.add('Jahve' if kov[0] == 'H3068' else 'rag' if 'H9020' <= kov[0] <= 'H9030' else
                   'nev' if kov[1][:1].isupper() else 'egyik_sem')
    return ki


def ist_leiras_hibak(sorok):
    """A „nem az Úr neve áll a név után” ok leírása (az 5. minta megjegyzése, a lapon a névtábla cellakezdő alakja) a címke minden
    sorára igaz: a csoportra (`ist_feltetel_hibak`) és az egyenkénti sorokra (101. minta) a TAHOT, ill. a TAGNT szerint."""
    h, cimke = [], 'nem az Úr neve áll a név után'
    okok = [c for c in csere_utan(sorok, 'adat/elutasitasi_okok.tsv') if len(c) > 4 and c[1] in ('*', 'ISTENTISZT-001')]
    megj = [c[4] for c in okok if c[0] == '5' and c[1] == 'ISTENTISZT-001']
    alak = [c[2] for c in csere_utan(sorok, 'adat/olvasoi_nevtabla.tsv') if c[:2] == ['ok_leiras_cella', cimke]]
    if megj != [IST_LEIRAS] or alak != ['A' + IST_LEIRAS[1:]]:
        h.append('ISTENTISZT-001: az ok leírása eltér: %s | %s' % (megj, alak))
    egyen, csoport = [], []
    for c in csere_utan(sorok, 'adat/jeloltek.tsv'):
        if len(c) > 4 and c[0] == 'ISTENTISZT-001' and c[3] == 'elutasítva':
            o = next((x for x in sorted(okok, key=lambda x: int(x[0])) if re.search(x[2], c[4], re.I)), None)
            if o and o[3].replace(' (összesítő sor)', '') == cimke:
                (csoport if '(blokk=' in c[2] else egyen).append(c[1])
    for v in egyen:
        t = TOKENEK[v]
        gorog = any(t[i][0] == 'G3686' and any(x[0] in ('G4771', 'G3778') for x in t[i + 1:i + 3]) for i in range(len(t)))
        b = besem_utan(v)
        if not gorog and not (b and b <= {'rag', 'nev'}):
            h.append('ISTENTISZT-001: az ok leírása nem igaz: %s (%s)' % (v, ', '.join(sorted(b)) or 'nincs szerkezet'))
    if csoport != ['2Móz 31:2'] or len(egyen) != 13:
        h.append('ISTENTISZT-001: az ok nem 1 csoportos és 13 egyenkénti soré: %s, %d' % (csoport, len(egyen)))
    return h


def ist_feltetel_hibak(sorok):
    """Az öt összesítő sor feltétele bájtra a szerkesztő szövege (DT-F241kelod, kelof), a régi feltétel sehol nem marad; az első
    mondat és a zárás a mai (a 2Móz 31:2 bővített indokával, DT-F241kelog); az elutasítási ok nem változik; a bővített indok a
    csoport mind a 14 versére igaz a TAHOT szerint."""
    h, uj = [], {}
    for c in csere_utan(sorok, 'adat/jeloltek.tsv'):
        if len(c) > 4 and c[0] == 'ISTENTISZT-001':
            if 'a hívás az Úr nevére irányul' in c[4]:
                h.append('ISTENTISZT-001: a régi feltétel áll: ' + c[1])
            if '(blokk=' in c[2]:
                uj[c[1]] = c
    with open(os.path.join(GY, 'adat', 'jeloltek.tsv'), encoding='utf-8') as f:
        ma = {c[1]: c for c in (x.split('\t') for x in f.read().split('\n')) if c[0] == 'ISTENTISZT-001' and len(c) > 4 and c[1] in uj}

    def ok(tabla_sorai, indoklas):
        return next((c[0] for c in sorted((c for c in tabla_sorai if len(c) > 3 and c[1] in ('*', 'ISTENTISZT-001')),
                                          key=lambda c: int(c[0])) if re.search(c[2], indoklas, re.I)), None)
    okok_ma, okok_uj = csere_utan([], 'adat/elutasitasi_okok.tsv'), csere_utan(sorok, 'adat/elutasitasi_okok.tsv')
    if set(uj) != {'1Móz 1:5', '1Móz 2:19', '2Móz 18:4', '1Móz 41:52', '2Móz 31:2'}:
        h.append('ISTENTISZT-001: nem öt összesítő sor: %s' % sorted(uj))
    for hely, c in uj.items():
        m = re.fullmatch(r'(.*?) (A motívumhoz .*) Ezért egyik sem tartozik ide\.', c[4])
        if not m or m.group(2) != IST_FELTETEL:
            h.append('ISTENTISZT-001: a feltétel nem a szerkesztő szövege: ' + hely)
        eleje = ma[hely][4].split(' A motívumhoz ')[0]
        if hely == '2Móz 31:2':
            eleje = eleje.replace('sor 12 versre', 'sor 14 versre').replace('más név.', 'más név, vagy sem rag, sem név nem áll.')
        if hely != '1Móz 41:52' and (not m or m.group(1) != eleje):
            h.append('ISTENTISZT-001: az első mondat eltér: ' + hely)
        if ok(okok_ma, ma[hely][4]) != ok(okok_uj, c[4]):
            h.append('ISTENTISZT-001: az elutasítási ok változna: ' + hely)
    versek = {c[1] for c in csere_utan(sorok, 'naplok/F123_teljesseg_ISTENTISZT-001_blokkok.tsv') if c[0] == 'besem_JHVH_nelkul'}
    mi = collections.Counter()
    for v in sorted(versek):
        b = besem_utan(v)
        mi.update(b)
        if len(b) != 1 or 'Jahve' in b:
            h.append('ISTENTISZT-001: a 2Móz 31:2 indoka nem igaz: %s (%s)' % (v, ', '.join(sorted(b)) or 'nincs szerkezet'))
    if len(versek) != 14 or mi != {'rag': 6, 'nev': 3, 'egyik_sem': 5}:
        h.append('ISTENTISZT-001: a 2Móz 31:2 csoportja nem 6 + 3 + 5 vers: %s' % dict(mi))
    return h


def ist_hibak(sorok):
    """Az ISTENTISZT-001 összesítő sorainak versszáma a csere után: a blokklista különböző versei, a két mondatban és a
    mérés jegyzőkönyvében is; a hat blokk együtt 470 vers."""
    def utana(ut):
        return csere_utan(sorok, ut)
    h, versek = [], collections.defaultdict(set)
    for c in utana('naplok/F123_teljesseg_ISTENTISZT-001_blokkok.tsv'):
        if len(c) == 4 and c[0] != 'blokk':
            versek[c[0]].add(c[1])
    md = '\n'.join(x[0] for x in utana('naplok/F123_teljesseg_ISTENTISZT-001.md'))
    kesz = set()
    for c in utana('adat/jeloltek.tsv'):
        m = re.search(r'ISTENTISZT-001_blokkok\.tsv \(blokk=(\w+)\)', c[2]) if len(c) > 4 and c[0] == 'ISTENTISZT-001' else None
        if not m:
            continue
        b, n = m.group(1), len(versek[m.group(1)])
        kesz.add(b)
        if not re.search(r': %d vers, az első itt' % n, c[2]) or not c[4].startswith('Összesítő sor %d versre ' % n) or \
                '| %s | %d |' % (b, n) not in md or c[1] not in versek[b]:
            h.append('ISTENTISZT-001 versszám: %s (%s): a blokklistán %d vers' % (c[1], b, n))
    # az `lxx_szenvedo_hely` 14 verse egyenként áll a döntésnaplóban, összesítő sora nincs
    if kesz != set(versek) - {'lxx_szenvedo_hely'} or sum(map(len, versek.values())) != len(set().union(*versek.values())) or \
            sum(map(len, versek.values())) != 470:
        h.append('ISTENTISZT-001: a blokkok összege nem 470: %s' % {b: len(v) for b, v in versek.items()})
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
    job = sor(id='TEREMT-001', uj_igehely='Jób 41:31')
    ezs = sor(id='TEREMT-001', uj_igehely='Ézs 44:27')
    jan = sor(id='HAMART-001', uj_igehely='Ján 7:49')
    alv = sor(id='ALVIL-001', uj_igehely='Ez 26:20')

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
        ('törölt Mt 7:16-megjegyzés', 'a jóváhagyott megjegyzés', cserel(tov, 'uj_indoklas', ' A Mt 7:16-ban a bogáncs szava is áll, de a vers '
                                                        'nem utal vissza a láncra.', '')),
        ('kitalált mondat', 'minta (biztos)', cserel(egy, 'uj_indoklas', 'fordítása.', 'fordítása, nem a motívumé.')),
        ('törölt Septuaginta-megjegyzés (Jób 41:31)', 'a jóváhagyott megjegyzés',
         cserel(job, 'uj_indoklas', 'sem az', 'az')),
        ('más elutasítási címke (Ézs 44:27)', 'címkéje változna', cserel(ezs, 'uj_indoklas', 'Septuaginta többlete', 'görög szöveg')),
        ('átírt Ján 7:49', 'a változatlan szöveg eltér', cserel(jan, 'uj_indoklas', 'farizeusok', 'papok')),
        ('átírt nyitott ALVIL-sor', 'a változatlan szöveg eltér', cserel(alv, 'uj_indoklas', 'verem', 'sír')),
        ('kihagyott régi sor', 'hiányzó régi sor', lambda s: s.pop(egy)),
    ]
    rossz = 0
    bl = tabla('naplok/KI16_7_ELOKESZITES/blokk_csere.tsv')
    ar = tabla('naplok/KI16_7_ELOKESZITES/arva_olvasoi_indoklasok.tsv')
    mentett, f.okok = f.okok, f.regi_okok
    for nev, h in (('hiányzó blokk-csere', blokk_hibak(f, sorok, bl[1:])), ('hiányzó árva sor', arva_hibak(sorok, ar[1:])),
                   ('szűkítetlen 119-es és 99-es minta',
                    [x for x in ellenoriz(f, sorok)[0] if 'címkéje változna' in x])):
        rossz += not h
        print('%s  %s (%d hiba)' % ('BUKIK, helyes' if h else 'ÁTMENT, HIBÁS PRÓBA', nev, len(h)))
    pr = tabla('naplok/KI16_7_ELOKESZITES/pr1355_atvitel.tsv')

    def nelkul(kulcs):
        s = [r for r in pr if kulcs not in r['tabla'] + ' ' + r['kulcs']]
        assert len(s) < len(pr), kulcs
        return s

    def elront(hely, a, b):
        s = [dict(r) for r in pr]
        r = next(r for r in s if r['kulcs'] == 'ISTENTISZT-001 / ' + hely)
        assert a in r['uj_sor'], a
        r['uj_sor'] = r['uj_sor'].replace(a, b, 1)
        r['uj_sor_sha1'] = sha1(r['uj_sor'].replace('⇥', '\t'))
        return s
    for nev, vart, s in (
            ('hiányzó átsorolás a blokklistán', 'versszám', nelkul('ISTENTISZT-001_blokkok.tsv')),
            ('az Ézs 40:26 egyik sora marad a régi blokkban', 'összege nem 470', nelkul('Ézs 40:26 / szotar')),
            ('hiányzó feltétel-csere (1Móz 2:19)', 'a régi feltétel áll', nelkul('1Móz 2:19')),
            ('átírt feltétel (2Móz 18:4)', 'nem a szerkesztő szövege', elront('2Móz 18:4', 'csak névmási rag', 'névmási rag')),
            ('átírt első mondat (1Móz 1:5)', 'az első mondat eltér', elront('1Móz 1:5', 'meghívás', 'hívogatás')),
            ('bővítetlen indok (2Móz 31:2)', 'az első mondat eltér', elront('2Móz 31:2', ', vagy sem rag, sem név nem áll.', '.')),
            ('az elutasítási ok változna (2Móz 31:2)', 'az elutasítási ok változna', elront('2Móz 31:2', 'nem az Úr neve', 'más név')),
            ('bővítetlen ok-leírás a névtáblában', 'az ok leírása eltér', nelkul('ok_leiras_cella / nem az Úr neve')),
            ('oda nem illő vers a csoportban (1Móz 12:8)', '2Móz 31:2 indoka nem igaz',
             [dict(r, uj_sor=r['uj_sor'].replace('Zsolt 80:19', '1Móz 12:8')) if r['kulcs'].startswith('kulon_kontextus / Zsolt') else r
              for r in pr])):
        h = pr1355_hibak(s)
        jo = any(vart in x for x in h)
        rossz += not jo
        print('%s  %s (%d hiba)' % ('BUKIK, helyes' if jo else 'ÁTMENT, HIBÁS PRÓBA', nev, len(h)))
    f.okok = mentett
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
    h += blokk_hibak(f, sorok, tabla('naplok/KI16_7_ELOKESZITES/blokk_csere.tsv'))
    h += arva_hibak(sorok, tabla('naplok/KI16_7_ELOKESZITES/arva_olvasoi_indoklasok.tsv'))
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
