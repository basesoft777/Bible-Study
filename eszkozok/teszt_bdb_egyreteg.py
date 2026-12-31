"""teszt_bdb_egyreteg.py — a BDB egyrétegű adata (F241-BDB1): a javítások a gondozott táblában, javítóréteg nincs.

Futtatás: python eszkozok/teszt_bdb_egyreteg.py
"""
import collections
import importlib.util
import os
import re
import sqlite3
import sys
import unicodedata
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(ITT)
for _p in (ITT, os.path.join(ITT, 'bdb_jelolt'), os.path.join(ITT, 'olvaso_szerver')):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import bont  # noqa: E402
import hibaok_szamlalo as HS  # noqa: E402
import lekerdezesek as Q  # noqa: E402
import szakasz_bemenet as SB  # noqa: E402
import teszt_bdb_nyitott_seged as NY  # noqa: E402


def nfd(s):
    return unicodedata.normalize('NFD', s)


def _sorok(rel):
    with open(os.path.join(GYOKER, 'adat', rel), encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r') for x in f.read().split('\n') if x and not x.startswith('#')]
    fej = s[0].split('\t')
    return [dict(zip(fej, x.split('\t'))) for x in s[1:]]


class Adat(unittest.TestCase):
    """Az egykor megjelenítéskor illesztett javított olvasói alakok a beírt adaton."""

    @classmethod
    def setUpClass(cls):
        cls.sz = collections.defaultdict(dict)
        for r in _sorok('bdb_szakaszok.tsv'):
            cls.sz[r['strong']][r['sorszam']] = nfd(' '.join(y for y in (r['jel'], r['szoveg']) if y))
        cls.hu = collections.defaultdict(dict)
        for r in _sorok('forditasok.tsv'):
            if r['szotar'] == 'BDB':
                cls.hu[r['strong']][r['jelentes_szam']] = nfd(r['forditas_hu'])

    def _van(self, tabla, strong, alak):
        """A javított alak a Strong valamelyik szövegében; a nyitott (visszaállított) helyen a `mai_alak`-kal."""
        lista = [d for (st, _n), v in NY.cserek('angol' if tabla is self.sz else 'magyar').items() if st == strong for d in v]
        alakok = {nfd(alak), nfd(NY.mai_alakban(alak, lista))}
        self.assertTrue(any(a in t for a in alakok for t in tabla[strong].values()), '%s: %s' % (strong, alak))

    def test_h8034_hivatkozas_a_szakaszban_a_bemenetben_es_a_magyarban(self):
        t = self.sz['H8034']['7']
        self.assertIn('26:25', t)
        self.assertNotIn('26:35', t)
        x = next(x for x in SB.szakaszok('H8034') if x['sorszam'] == 7)
        self.assertIn('26:25', x['szoveg'])
        self.assertNotIn('26:35', x['szoveg'])
        hu = self.hu['H8034'].get('sz7') or self.hu['H8034']['teljes']
        self.assertIn('26:25', hu)
        self.assertNotIn('26:35', hu)

    def test_nincs_torz_atiras_es_a_magyar_seol(self):
        for tabla in (self.sz, self.hu):
            self.assertEqual([st for st, v in tabla.items() for t in v.values()
                              if any(j in t for j in ('Sh®', '®°', '†or', 'Leµi'))], [])
        self.assertTrue(any(nfd('Seól') in t for v in self.hu.values() for t in v.values()))
        self.assertTrue(any(nfd('Sheʾôl') in t for v in self.sz.values() for t in v.values()))

    def test_heber_alakok(self):
        self._van(self.sz, 'H0127', 'אֶת־פִּיהָ')                  # pe/mem + maqqéf (4Móz 16:30)
        self._van(self.hu, 'H0127', 'אֶת־פִּיהָ')
        self._van(self.sz, 'H0127', 'פְּנֵי הָא׳')
        self._van(self.sz, 'H4480', 'מִפֶּה אֶל־פֶּה')              # Ezsd 9:11 (TAHOT: nincs maqqéf a מִפֶּה után)
        self._van(self.sz, 'H1245', 'דבר י׳ Amos 8:12')

    def test_ket_kezi_sorrend(self):
        self._van(self.sz, 'H2638', 'אָדָם ח׳־לֵב')
        self._van(self.sz, 'H3801', 'כּ׳־בַּד קֹדֶשׁ')

    def test_h7121_zarojel(self):
        self._van(self.hu, 'H7121', 'felolvastatni (vö. Qal 4)')
        self._van(self.hu, 'H7121', 'megidéztetni (vö. Qal 5):')
        self._van(self.sz, 'H7121', 'be summoned (compare Qal 5):')

    def test_atiras_es_sorrend_konkret_helyei(self):
        self._van(self.hu, 'H7121', '(a Korán)')
        self._van(self.sz, 'H7121', '(the Qorʾân)')
        self._van(self.hu, 'H2416', 'Lehi felé')
        self._van(self.sz, 'H7121', 'בְּקוֺל גְּדוֺל')
        self._van(self.hu, 'H7121', 'בְּקוֺל גְּדוֺל')
        self._van(self.sz, 'H2048', 'הֵ֫תֶל (בִּי')
        self._van(self.sz, 'H3588', 'גַּם, גַּם כִּי')              # F241-KU28.7: a Sefaria szerinti alak

    def test_maqqef_helyen_allo_alef_nincs(self):
        db, _lap, peldak = HS.szamol_bdb_maqqef_alef()
        self.assertEqual((db, peldak), (0, []))


class RegiMegjelenites(unittest.TestCase):
    """A megszűnt futásidejű javítás HATÁSA (F241-KI23.9): az archivált függvény és tábla itt csak mérce. A gondozott
    szövegen nem maradhat olyan hely, amelyet a régi megjelenítés még átírt volna, kivéve a név szerint nyitottakat."""

    @classmethod
    def setUpClass(cls):
        mappa = os.path.join(GYOKER, 'archivum', 'bdb_egyreteg')
        spec = importlib.util.spec_from_file_location('arch_bdb_rovidites', os.path.join(mappa, 'bdb_rovidites.py'))
        cls.A = A = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(A)
        A.JAVITAS_UT = os.path.join(mappa, 'bdb_forras_javitas.tsv')
        cls.parok = A._javitasok_tobb(('heber_sorrend', 'atiras', 'zarojel'))
        cls.betu = A._betu_szamol(None)
        cls.cellak = [('angol', r['strong'], r['sorszam'], ' '.join(y for y in (r['jel'], r['szoveg']) if y))
                      for r in _sorok('bdb_szakaszok.tsv')]
        cls.cellak += [('magyar', r['strong'], r['jelentes_szam'] + '/' + r['mezo'], r['forditas_hu'])
                       for r in _sorok('forditasok.tsv') if r['szotar'] == 'BDB']
        cls.cellak += [('magyar', r['strong'], r['sorszam'] + '/szakasz_hu', r['szoveg_hu'])
                       for r in _sorok('bdb_szakasz_hu.tsv')]
        cls.nyitott = collections.defaultdict(list)
        for nyelv in ('angol', 'magyar'):
            for (st, _n), lista in NY.cserek(nyelv).items():
                cls.nyitott[(nyelv, st)] += [nfd(d['mai_alak']) for d in lista]
        ut = os.path.join(GYOKER, 'naplok', 'BEOLVASZTAS', 'bdb_pr', 'nyitott_kotesek.tsv')
        with open(ut, encoding='utf-8', newline='') as f:
            s = [x.rstrip('\r') for x in f.read().split('\n') if x and not x.startswith('#')]
        for x in s[1:]:
            d = dict(zip(s[0].split('\t'), x.split('\t')))
            cls.nyitott[({'en': 'angol', 'hu': 'magyar'}[d['nyelv']], d['strong'])].append(nfd(d['mai_alak']))

    def setUp(self):
        # az archivált betöltő a hiányzó táblára üreset ad: az üres mérce nem lehet zöld
        self.assertTrue(all(self.parok.values()) and self.betu and self.cellak)

    def _nyitott_helyen(self, nyelv, strong, szoveg, i, e):
        t = nfd(szoveg)
        i, e = len(nfd(szoveg[:i])), len(nfd(szoveg[:e]))
        for alak in self.nyitott[(nyelv, strong)]:
            k = t.find(alak)
            while alak and k >= 0:
                if k < e and i < k + len(alak):
                    return True
                k = t.find(alak, k + 1)
        return False

    # Az EGYETLEN név szerint, szöveghez kötött nyitott zárójel-eltérés (F241-KI23.9, a kapitány döntése 2026-12-23,
    # gazda: KI23.7): a Sefaria „(cf. Qal 4)”-et ír, de a nyitó zárójelhez nincs szerkesztett tanú, ezért a gondozott
    # szöveg nyers marad; a megjelenítésben az adat/szotar_hu_javitas.tsv H7121|40 sora pótolja.
    # (cellák, a mai pontos darab, a három szabály szerinti darab, gazda)
    NYITOTT_ZAROJEL = ((('magyar', 'H7121', 'teljes/forditas_hu'), ('magyar', 'H7121', '40/szakasz_hu')),
                       'felolvastatni vö. Qal 4)', 'felolvastatni (vö. Qal 4)', 'KI23.7')

    def _atirna(self, ny, st, t):
        A = self.A
        return (A.atiras_javit(t, st, self.parok['atiras'], magyar=ny == 'magyar') != t
                or A.zarojel_javit(t, st, self.parok['zarojel']) != t or A.maqqef_alef_javit(t) != t)

    def test_atiras_zarojel_alef_nem_ir_at(self):
        cellak, mai, javitott, gazda = self.NYITOTT_ZAROJEL
        for kulcs in cellak:
            talalat = [t for ny, st, n, t in self.cellak if (ny, st, n) == kulcs]
            elavult = 'elavult nyitott tétel (%s): %s' % (gazda, '|'.join(kulcs))
            self.assertEqual(len(talalat), 1, elavult)
            t = talalat[0]
            self.assertEqual(t.count(mai), 1, elavult + ': a szöveg megváltozott')
            self.assertTrue(self._atirna(kulcs[0], kulcs[1], t), elavult + ': már nem tér el, törlendő')
            # a cella minden más eltérése továbbra is bukás
            self.assertFalse(self._atirna(kulcs[0], kulcs[1], t.replace(mai, javitott)), '|'.join(kulcs))
        rossz = [(ny, st, n) for ny, st, n, t in self.cellak
                 if (ny, st, n) not in cellak and self._atirna(ny, st, t)]
        self.assertEqual(rossz, [])

    # F241-KI23.5 (ki23_5.tsv SZ2 H3967 sz4, SZS H5920 sz45): a tanúval megerősített rendben a régi szórendpár még
    # illeszkedne, ezért a hely név szerint, a teljes szókapcsolathoz kötve áll: {cella: (mai szókapcsolat, a pár találata)}
    KI235_REND = {
        **{k: ('כְּלֵי כֶסֶף מֵאָה לְכִּכָּרִים', 'כֶסֶף מֵאָה') for k in (
            ('angol', 'H3967', '4'), ('magyar', 'H3967', 'sz4/forditas_hu'), ('magyar', 'H3967', '4/szakasz_hu'))},
        **{k: ('אל ֗֗֗ אל ֗֗֗ על', 'אל ֗֗֗ על') for k in (
            ('angol', 'H5920', '45'), ('magyar', 'H5920', 'sz45/forditas_hu'), ('magyar', 'H5920', '45/szakasz_hu'))},
        # F241-KU28.9: a H9005 „often מזמור לדוד” (Zsolt 3:1, Sefaria BDB04760) a jó rend; a régi pár a „לדוד מזמור 24:1” helyé
        ('angol', 'H9005', '29'): ('often מזמור לדוד a Psalm', 'מזמור לדוד'),
        **{k: ('gyakran מזמור לדוד Dávidé', 'מזמור לדוד') for k in (
            ('magyar', 'H9005', 'teljes/forditas_hu'), ('magyar', 'H9005', '29/szakasz_hu'))}}

    def test_a_sorrend_parok_a_szovegben_allnak(self):
        rossz = []
        igazolt = []
        for ny, st, n, t in self.cellak:
            parok = self.parok['heber_sorrend'].get(st, [])
            for i, e, _cel in self.A._sorrend_menet(t, parok):
                # ahol egy célalak már átfed a találattal, a régi függvény a saját eredményét írná tovább
                kesz = any(k < e and i < k + len(c) for _r, c in parok
                           for k in [m.start() for m in re.finditer('(?=%s)' % re.escape(c), t)])
                if not kesz and not self._nyitott_helyen(ny, st, t, i, e):
                    mondat, talalat = self.KI235_REND.get((ny, st, n), (None, None))
                    k = t.find(mondat) if mondat else -1
                    if t[i:e] == talalat and t.count(mondat) == 1 and k <= i and e <= k + len(mondat):
                        igazolt.append((ny, st, n))
                    else:
                        rossz.append((ny, st, n, t[i:e]))
        self.assertEqual(rossz, [])
        self.assertEqual(sorted(igazolt), sorted(self.KI235_REND), 'elavult KI235_REND tétel')

    def test_a_betujavitas_a_szovegben_all(self):
        rossz = []
        for ny, st, n, t in self.cellak:
            tabla = self.betu.get(st, {})
            rossz += [(ny, st, n, m.group(0)) for m in self.A._TOKEN_RE.finditer(t)
                      if nfd(m.group(0)) in tabla and not self._nyitott_helyen(ny, st, t, m.start(), m.end())]
        self.assertEqual(rossz, [])

    def test_a_rafe_maqqef_a_szovegben_all(self):
        # A tanú nélküli helyek név szerint nyitottak (nyitott_rafe.tsv, gazda: KI23.5): új hely és elavult tétel is bukás.
        rossz = collections.Counter()
        for ny, st, n, t in self.cellak:
            if self.A.maqqef_javit(t) == t:
                continue
            for m in re.finditer(r'\S*\u05bf\S*(?: \S+)?', t):
                if self.A.maqqef_javit(m.group(0)) != m.group(0) \
                        and not self._nyitott_helyen(ny, st, t, m.start(), m.end()):
                    rossz[(ny, st, n, m.group(0))] += 1
        with open(os.path.join(GYOKER, 'naplok', 'BEOLVASZTAS', 'bdb_pr', 'nyitott_rafe.tsv'), encoding='utf-8',
                  newline='') as f:
            s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
        lista = collections.Counter({tuple(x[:4]): int(x[5]) for x in s[1:]})
        self.assertGreater(len(lista), 0)
        self.assertEqual(sorted((rossz - lista).items()), [], 'listán kívüli hely')
        self.assertEqual(sorted((lista - rossz).items()), [], 'elavult nyitott tétel (KI23.5)')


class EllenoriKor(unittest.TestCase):
    """F241-KI23.9, az 1. független ellenőrzés E1–E3 javításai. A zárt listák a beolvasztott csere-TSV-k a
    `naplok/BEOLVASZTAS/bdb_pr/listak/` alatt: `ellenori_kor_javitas.tsv`, `ellenori_kor_tiltott.tsv` (a tiltólistáról
    levett helyek javításai), `olvasoi_osszevetes.tsv` (az olvasói összevetésben romló, két tanús helyek) és
    `olvasoi_vers_szerint.tsv` (DT-F241kibdbf 2.: a vers az alakot, a Sefaria a szót és a helyet igazolja; a
    szakaszok névsora zárt: `VERS_SZERINT`)."""

    LISTA = 'naplok/BEOLVASZTAS/bdb_pr/listak/ellenori_kor_javitas.tsv'
    DARAB = 36
    TILTOTT_LISTA = 'naplok/BEOLVASZTAS/bdb_pr/listak/ellenori_kor_tiltott.tsv'
    TILTOTT_DARAB = 17
    OSSZEVETES_LISTA = 'naplok/BEOLVASZTAS/bdb_pr/listak/olvasoi_osszevetes.tsv'
    OSSZEVETES_DARAB = 14
    VERS_LISTA = 'naplok/BEOLVASZTAS/bdb_pr/listak/olvasoi_vers_szerint.tsv'
    VERS_DARAB = 20
    VERS_SZERINT = {('H3486', '2'), ('H3856', '6'), ('H4480', '9'), ('H4480', '14'), ('H4480', '39'), ('H4709', '6'),
                    ('H4839', '2'), ('H5384', '2'), ('H6307', '2'), ('H6631', '4')}
    BETU_IS = {'H4709', 'H6307'}                 # itt az igazolt betű is változik, a többinél csak a sorrend és a szóköz
    # F241-KI23.5: a lista sorai, amelyek helyét a ki23_5.tsv tovább javította: {(lista, kulcs): (új alak, eltűnt alak)}
    KI235 = {
        (OSSZEVETES_LISTA, 'strong=H5057|sorszam=6'): ('1Chr 12:28', '1Chr 12:27'),          # IG2K H5057: héber számozás
        (OSSZEVETES_LISTA, 'strong=H8193|sorszam=4'):                                        # SZ2 H8193: szórend
            ('קָרַץ שׂ׳ Prov 16:30', 'שׂ ׳קָרַץ'),
        (OSSZEVETES_LISTA, 'szotar=BDB|strong=H8193|entry_id=H8193|jelentes_szam=teljes|mezo=forditas_hu'):
            ('קָרַץ שׂ׳ Péld 16:30', 'שׂ ׳קָרַץ'),
        (LISTA, 'strong=H4634|sorszam=4'): ('מ׳ אֱלֹהִים חַיִּים', 'אֱלּהִים'),               # F241-KU28.7: a lámed pontozása
        (LISTA, 'szotar=BDB|strong=H4634|entry_id=H4634|jelentes_szam=sz4|mezo=forditas_hu'):
            ('מ׳ אֱלֹהִים חַיִּים', 'אֱלּהִים')}
    JAVITOTABLAS = {('H7230', '3', '3Móz 27:16', 'Ez 27:16'), ('H7243', '4', 'Ezsd 10:14', 'Ez 10:14'),
                    ('H8045', '6', '2Kir 14:16', '2Sám 14:16')}

    @classmethod
    def setUpClass(cls):
        cls.en = {(r['strong'], r['sorszam']): r['szoveg'] for r in _sorok('bdb_szakaszok.tsv')}
        cls.hu = {(r['strong'], r['jelentes_szam']): r['forditas_hu'] for r in _sorok('forditasok.tsv')
                  if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu'}
        cls.listak = []
        for rel, db in ((cls.LISTA, cls.DARAB), (cls.TILTOTT_LISTA, cls.TILTOTT_DARAB),
                        (cls.OSSZEVETES_LISTA, cls.OSSZEVETES_DARAB), (cls.VERS_LISTA, cls.VERS_DARAB)):
            with open(os.path.join(GYOKER, *rel.split('/')), encoding='utf-8', newline='') as f:
                s = [x.rstrip('\r') for x in f.read().split('\n') if x and not x.startswith('#')]
            cls.listak.append((rel, db, [dict(zip(s[0].split('\t'), x.split('\t'))) for x in s[1:]]))

    def _cella(self, r):
        k = dict(x.split('=', 1) for x in r['kulcs'].split('|'))
        if r['mezo'] == 'szoveg':
            return self.en[(k['strong'], k['sorszam'])]
        return self.hu[(k['strong'], k['jelentes_szam'])]

    def test_a_javitott_alak_all_a_rossz_nem(self):
        felhasznalt = set()
        for rel, db, lista in self.listak:
            self.assertEqual(len(lista), db, rel)
            for r in lista:
                t = nfd(self._cella(r))
                if (rel, r['kulcs']) in self.KI235:
                    uj, eltunt = self.KI235[(rel, r['kulcs'])]
                    felhasznalt.add((rel, r['kulcs']))
                    self.assertNotIn(nfd(r['uj']), t, 'elavult KI235 tétel: ' + r['kulcs'])
                    self.assertIn(nfd(uj), t, r['kulcs'])
                    self.assertNotIn(nfd(eltunt), t, r['kulcs'])
                else:
                    self.assertIn(nfd(r['uj']), t, r['kulcs'])
                self.assertNotIn(nfd(r['regi']), t, r['kulcs'])
        self.assertEqual(felhasznalt, set(self.KI235))

    def test_vers_szerinti_lista_zart(self):
        lista = next(x for rel, _db, x in self.listak if rel == self.VERS_LISTA)
        self.assertEqual({(r['proveniencia'].split('=', 1)[1].split(' ')[0], re.search(r' sz(\d+) ', r['proveniencia']).group(1))
                          for r in lista}, self.VERS_SZERINT)
        betuk = lambda t: sorted(re.findall('[\u05d0-\u05ea]', t))
        for r in lista:
            st = re.search(r'strong=(H\d+)', r['kulcs']).group(1)
            self.assertIn((st, re.search(r' sz(\d+) ', r['proveniencia']).group(1)), self.VERS_SZERINT)
            if st not in self.BETU_IS:
                self.assertEqual(betuk(r['regi']), betuk(r['uj']), r['kulcs'])

    def test_a_harom_konyvcsere_a_javitotablaban(self):
        # DT-F241kibdbf 1.: a szövegben a nyers könyv áll, az olvasói alakot név szerint a javítótábla adja (KI23.5)
        tabla = {(r['strong'], r['kulcs'], r['hibas_alak'], r['javitott_alak']) for r in _sorok('szotar_hu_javitas.tsv')
                 if r['szotar'] == 'BDB'}
        self.assertEqual(self.JAVITOTABLAS - tabla, set())
        for st, kulcs, hibas, jo in self.JAVITOTABLAS:
            t = self.hu.get((st, 'sz' + kulcs)) or self.hu[(st, 'teljes')]
            self.assertIn(hibas, t)
            self.assertNotIn(' ' + jo, t)

    def test_h5532_vers_es_ketszer(self):
        for t, jo in ((self.en[('H5532', '3')], 'Job 22:2 2t.'), (self.hu[('H5532', 'sz3')], 'Jób 22:2 2-szer')):
            self.assertIn(jo, t)
            self.assertNotIn('22:22', t)

    def test_h8611_a_nyers_szorend_all(self):
        for t in (self.en[('H8611', '2')], self.hu[('H8611', 'sz2')]):
            # F241-KI23.7: a szórend a nyersé, a jel a szó végén (rovidites_jel.tsv; naplok/BEOLVASZTAS/foproba/VART_ERTEKEK.tsv)
            self.assertIn(nfd('וְת׳ לְפָנִים'), nfd(t))
            self.assertNotIn(nfd('לְפָנִים וְת׳'), nfd(t))


class NincsJavitoreteg(unittest.TestCase):
    KIVETEL = (
        'folt_kapu.py',                                                # a megszűnt táblák sorkulcs-listája (folt-őr)
        os.path.join('thayer_jelolt', 'forras_javit.py'),              # csak a docstring mintaként nevezi meg
        # F241-KI23.9: az alábbiak a BDB egyréteg kódfeladatában nem írható mappák (külön feladat igazítja őket):
        os.path.join('beolvaszto', 'teszt_beolvaszto.py'),             # a beolvasztás próbája a törölt táblát is megnevezi
        os.path.join('ki16_szamlalo', 'adat.py'),                      # L11-SORREND forrása még a törölt tábla
        os.path.join('adatmero', 'adatmero.py'),                       # L11 / L12 mérő bemenete
        os.path.join('adatmero', 'teszt_adatmero.py'),
        os.path.join('minoseg', 'minoseg.py'),                         # a törölt tábla sorkulcsa a diff-őrben
        os.path.join('minoseg', 'teszt_minoseg.py'),
        # a #1480 kapui: a megszűnt táblát ismert megszűnésként, az utódjával együtt nevezik meg
        'teszt_folt_kapu.py',
        os.path.join('lapgen', 'regresszio.py'),                       # MEGSZUNT_BEMENET: megszűnt bemenet -> utód
        os.path.join('lapgen', 'tesztek', 'teszt_regresszio.py'),
        os.path.join('lapgen', 'tesztek', 'teszt_szerkezet.py'),
        os.path.join('elszamolas', 'elszamolas.py'),                   # régi állapotok elszámolása; nem írható itt
        os.path.join('elszamolas', 'jelentes.py'),
        os.path.join('elszamolas', 'teszt_elszamolas.py'),
        'teszt_bdb_egyreteg.py',                                       # RegiMegjelenites: az archivált tábla mint mérce
    )

    def _fajlok(self):
        for d, _dirs, nevek in os.walk(ITT):
            for n in nevek:
                if n.endswith('.py'):
                    ut = os.path.join(d, n)
                    yield os.path.relpath(ut, ITT), ut

    def test_javitotablara_nem_hivatkozik_elo_kod(self):
        szo = 'bdb_forras' + '_javitas'
        talalt = []
        for rel, ut in self._fajlok():
            if rel in self.KIVETEL:
                continue
            with open(ut, encoding='utf-8') as f:
                if szo in f.read():
                    talalt.append(rel)
        self.assertEqual(talalt, [])

    def test_az_eredet_mezot_csak_a_vers_jelentes_olvassa(self):
        rx = re.compile(r"""[\w\])]\[\s*['"]eredet['"]\s*\]\s*(?!=[^=])|get\(\s*['"]eredet['"]""")
        # a `lapgen/bemenet/nyelv.py` `eredet` mezője szófejtés (más tábla), a `glossza_api_koteg.py`-é a futás eredete
        mas_tabla = (os.path.join('lapgen', 'bemenet', 'nyelv.py'), 'glossza_api_koteg.py')
        talalt = []
        for rel, ut in self._fajlok():
            if rel.startswith('thayer_jelolt') or os.path.basename(rel).startswith(('teszt_', 'test_')) or rel in mas_tabla:
                continue
            with open(ut, encoding='utf-8') as f:
                if rx.search(f.read()):
                    talalt.append(rel)
        self.assertEqual(talalt, [os.path.join('olvaso_szerver', 'bdb_vers_jelentes.py')])


class Egyesit(unittest.TestCase):
    """A `bont.py --import` háromutas egyesítése (kulcs: strong + sorszam)."""

    @staticmethod
    def _s(n, szoveg, **kw):
        return dict({'strong': 'H0001', 'sorszam': str(n), 'szoveg': szoveg}, **kw)

    def test_a_harom_ag(self):
        sajat = [self._s(1, 'a', eredet='nyers'), self._s(2, 'b javitott', eredet='javitott:x'),
                 self._s(3, 'c javitott', eredet='javitott:y')]
        regi = [self._s(1, 'a'), self._s(2, 'b'), self._s(3, 'c')]
        uj = [self._s(1, 'a uj'), self._s(2, 'b'), self._s(3, 'c javitott')]
        ki, stat = bont.egyesit(sajat, regi, uj)
        self.assertEqual([(x['szoveg'], x['eredet']) for x in ki],
                         [('a uj', 'nyers'), ('b javitott', 'javitott:x'), ('c javitott', 'javitott:y')])
        self.assertEqual(stat['uj_nyers'], 1)

    def test_utkozesnel_megall(self):
        with self.assertRaises(bont.Utkozes) as h:
            bont.egyesit([self._s(1, 'mienk', eredet='javitott:x')], [self._s(1, 'regi')], [self._s(1, 'uj')])
        self.assertEqual(h.exception.lista[0][:2], ('H0001', '1'))

    def test_kezi_utvonal_nem_vesz_el_csendben(self):
        for mezo in ('utvonal', 'belso_fejek'):
            sajat = [self._s(1, 'a', eredet='javitott:x', **{mezo: 'kezi'})]
            regi = [self._s(1, 'a', **{mezo: 'gepi'})]
            for uj in ([self._s(1, 'a uj', **{mezo: 'gepi'})], []):
                with self.assertRaises(bont.Utkozes) as h:
                    bont.egyesit(sajat, regi, uj)
                self.assertIn(mezo, h.exception.lista[0][2])
            # az új bontás ugyanazt hozza: nincs veszteség
            ki, _stat = bont.egyesit(sajat, regi, [self._s(1, 'a uj', **{mezo: 'kezi'})])
            self.assertEqual(ki[0][mezo], 'kezi')

    def test_folytatas_jelu_sor_valtozott_forrasa_utkozes(self):
        for jel, utk in (('utalas', True), ('zarojel', True), ('', False)):
            sajat = [self._s(1, 'a', eredet='nyers', folytatas=jel)]
            for uj in ([self._s(1, 'a uj')], []):
                if utk:
                    with self.assertRaises(bont.Utkozes) as h:
                        bont.egyesit(sajat, [self._s(1, 'a')], uj)
                    self.assertIn('folytatas', h.exception.lista[0][2])
                else:
                    bont.egyesit(sajat, [self._s(1, 'a')], uj)
            # változatlan forrásnál a jel marad, a gondozott szöveg javítása mellett is
            sajat[0]['szoveg'] = 'a javitott'
            self.assertEqual(bont.egyesit(sajat, [self._s(1, 'a')], [self._s(1, 'a')])[0][0]['folytatas'], jel)

    def test_duplikalt_kulcs_hangos(self):
        jo, ketto = [self._s(1, 'a', eredet='nyers')], [self._s(1, 'a', eredet='nyers'), self._s(1, 'b', eredet='nyers')]
        for sajat, regi, uj in ((ketto, jo, jo), (jo, ketto, jo), (jo, jo, ketto)):
            with self.assertRaises(bont.Utkozes) as h:
                bont.egyesit(sajat, regi, uj)
            self.assertIn('duplikált kulcs', h.exception.lista[0][2])

    def test_a_gondozott_tabla_nem_irhato_felul(self):
        self.assertTrue(bont.gondozott_e(bont.KI_UT))


class BdbAngol(unittest.TestCase):
    def test_a_szakasztabla_elsobbsege(self):
        con = sqlite3.connect(':memory:')
        con.execute('CREATE TABLE bdb (strong TEXT, teljes_szocikk TEXT)')
        con.execute('CREATE TABLE bdb_szakaszok (strong TEXT, sorszam TEXT, jel TEXT, szoveg TEXT)')
        con.executemany('INSERT INTO bdb VALUES (?, ?)', [('H1', 'nyers'), ('H2', 'nyers ketto')])
        con.executemany('INSERT INTO bdb_szakaszok VALUES (?, ?, ?, ?)',
                        [('H1', '10', '', 'harom'), ('H1', '2', '1', 'ketto'), ('H1', '1', '', 'egy')])
        self.assertEqual(Q.bdb_angol(con, 'H1'), 'egy 1 ketto harom')
        self.assertEqual(Q.bdb_angol(con, 'H2'), 'nyers ketto')
        self.assertIsNone(Q.bdb_angol(con, 'H3'))

    def test_gyakorisag_a_cimszo_es_a_jel_utan(self):
        con = sqlite3.connect(':memory:')
        con.execute('CREATE TABLE bdb_szakaszok (strong TEXT, sorszam TEXT, jel TEXT, szoveg TEXT, gyakorisag TEXT)')
        con.executemany('INSERT INTO bdb_szakaszok VALUES (?, ?, ?, ?, ?)',
                        [('H1', '1', '', 'I. אָבַל verb mourn', '39'), ('H1', '2', 'a.', 'אבל text', '9,19'), ('H1', '3', '', 'x', 'k')])
        self.assertEqual(Q.bdb_angol(con, 'H1'), 'I. אָבַל_39 verb mourn a._9_19 אבל text x')

    def test_gyakorisag_a_nyers_helyen(self):
        con = sqlite3.connect(':memory:')
        con.execute('CREATE TABLE bdb_szakaszok (strong TEXT, sorszam TEXT, jel TEXT, szoveg TEXT, gyakorisag TEXT)')
        con.execute('CREATE TABLE bdb (strong TEXT, teljes_szocikk TEXT)')
        con.executemany('INSERT INTO bdb_szakaszok VALUES (?, ?, ?, ?, ?)',
                        [('H1', '1', '', 'אָב אֵם noun; 1 x. 2', '5,7,9'), ('H1', '2', 'a.', 'מֵאַחֲרֵי text', '57'),
                         ('H1', '3', '', 'יהוה i.e. word', 'c. 6823')])
        con.execute("INSERT INTO bdb VALUES ('H1', 'אָב_5 אֵם_7 noun; 1 x. 2_9 a. מֵאַחֲרֵי_57 text יהוה_c. 6823 i.e.')")
        self.assertEqual(Q.bdb_angol(con, 'H1'),
                         'אָב_5 אֵם_7 noun; 1 x. 2_9 a. מֵאַחֲרֵי_57 text יהוה_c. 6823 i.e. word')

    def test_hianyzo_szakasztabla_hangos_hiba(self):
        con = sqlite3.connect(':memory:')
        con.execute('CREATE TABLE bdb (strong TEXT, teljes_szocikk TEXT)')
        con.execute("INSERT INTO bdb VALUES ('H1', 'nyers')")
        with self.assertRaisesRegex(RuntimeError, 'bdb_szakaszok'):
            Q.bdb_angol(con, 'H1')

if __name__ == '__main__':
    unittest.main(verbosity=1)
