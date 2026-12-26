#!/usr/bin/env python
"""A Thayer igehely → jelentéspont táblájának tesztjei (F132 M2, eszkozok/thayer_jelolt/vers_jelentes.py).

Futtatás: python eszkozok/thayer_jelolt/teszt_vers_jelentes.py   (a kiírt adat/thayer_vers_jelentes.tsv-t és a
adat/thayer_szakaszok.tsv-t olvassa; a determinizmus-teszt a --ellenoriz módot hívja).
"""
import collections
import os
import subprocess
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import bont  # noqa: E402
import vers_jelentes as V  # noqa: E402

GYOKER = os.path.dirname(os.path.dirname(ITT))
TABLA = V.KI_UT
SZAKASZ = bont.KI_UT


def olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        s = f.read().split('\n')
    fej = s[2].split('\t')
    return fej, [dict(zip(fej, x.split('\t'))) for x in s[3:] if x]


_C = {}


def alap(prov):
    """A proveniencia a versszám-átváltás jele nélkül (241 KI23.4)."""
    for jel in V.ATVALT_JEL.values():
        prov = prov.replace(', %s)' % jel, ')')
    return prov


def folytatas(r):
    p = alap(r['proveniencia'])
    return '(fejléc, folytatas)' in p or '(fejléc, folytatas, filemon_atkulcs)' in p


def szoveg_ref(r):
    # F0.81 A1: a jelöletlen szöveges (Júdás-)hivatkozás — nem bcv-sor, a szócikk bcv-sorai után áll
    return 'szoveg_hivatkozas' in r['proveniencia']


def adat():
    if not _C:
        _C['fej'], _C['sorok'] = olvas(TABLA)
        _, sz = olvas(SZAKASZ)
        _C['szak'] = {(r['strong'], r['sorszam']): r for r in sz}
        _C['lex'] = bont.lexikon_beolvas()
    return _C


class Tabla(unittest.TestCase):
    def test_fejlec(self):
        self.assertEqual(adat()['fej'], V.FEJLEC)
        with open(TABLA, encoding='utf-8') as f:
            self.assertTrue(f.readline().startswith('# GENERÁLT: eszkozok/thayer_jelolt/vers_jelentes.py --ts '))

    def test_minden_bcv_a_tablaban(self):
        # a bcv-sorok (folytatás nélkül) száma szócikkenként a nyers HTML bcv-száma; a folytatás-sorok külön számolva
        # (ELLENOR_SZOTARI_GERINC 2.: a jelöletlen folytatás felvétele)
        a = adat()
        n = collections.Counter(r['strong'] for r in a['sorok'] if not folytatas(r) and not szoveg_ref(r))
        ossz = 0
        for sp, (_, d) in a['lex'].items():
            db = len(V.BCV.findall(d))
            ossz += db
            self.assertEqual(n.get(sp, 0), db, sp)
        self.assertEqual(ossz, 63953)
        nf = sum(1 for r in a['sorok'] if folytatas(r))
        self.assertEqual(nf, 478)
        # F0.81 A1: + a „Jude 1:N” szöveges hivatkozások (242 kezdőhely + láncuk) a bcv-sorok után
        ns = sum(1 for r in a['sorok'] if szoveg_ref(r))
        self.assertEqual(ns, 248)
        self.assertEqual(len(a['sorok']), 63953 + 478 + 248)

    def test_f071_a1_filemon_es_judas(self):
        a = adat()
        # a Filemon a TAGNT-tal dől el (a forrásmodul a Filemont Filippi 1:N-ként linkelte): az ὀνίνημι a Filemon 20-ban áll
        g = [(r['konyv'], r['fejezet'], r['vers']) for r in a['sorok'] if r['strong'] == 'G3685']
        self.assertIn(('Filem', '1', '20'), g)
        self.assertNotIn(('Fil', '1', '20'), g)
        self.assertEqual(sum(1 for r in a['sorok'] if r['konyv'] == 'Filem'), 133)   # 134 - 1 hamis (G1487, 241 KI23.4)
        for r in a['sorok']:
            if r['konyv'] == 'Filem':
                self.assertIn('filemon_atkulcs', r['proveniencia'])
                self.assertEqual(r['karoli_vers'], 'Filem 1:%s' % r['vers'])
        # a Júdás: a szöveges hivatkozás a szócikk bcv-sorai után, a meglévő sorok sorszáma érintetlen
        j = [r for r in a['sorok'] if r['konyv'] == 'Júd']
        self.assertEqual(len(j), 248)
        self.assertTrue(all(szoveg_ref(r) for r in j))
        self.assertTrue(all(r['karoli_vers'] == 'Júd 1:%s' % r['vers'] for r in j if r['karoli_vers']))
        self.assertEqual(sum(1 for r in j if not r['karoli_vers']), 0)

    def test_folytatas_kozvetlenul_a_bcv_utan(self):
        # minden folytatás-sor ugyanabban a szakaszban és könyvben áll, mint az előtte álló sor (a lánc a </ref> után)
        elozo = None
        for r in adat()['sorok']:
            if folytatas(r):
                self.assertEqual((elozo['strong'], elozo['szakasz'], elozo['konyv']),
                                 (r['strong'], r['szakasz'], r['konyv']), r)
            elozo = r

    def test_folytatasok_lanc(self):
        raw = '<ref onclick="bcv(44,9,14)">Act 9:14</ref>,21; 22:16>; <ref onclick="bcv(45,10,13)">Rom 10:13</ref>; x'
        poz = raw.index('</ref>') + len('</ref>')
        self.assertEqual(V.folytatasok(raw, poz, 9), [(9, 21), (22, 16)])
        poz2 = raw.index('</ref>', poz) + len('</ref>')
        self.assertEqual(V.folytatasok(raw, poz2, 10), [])
        # tartomány: nem bontja ki, utána a lánc folytatódik
        self.assertEqual(V.folytatasok('</ref>-25, 26; x', 6, 18), [(18, 26)])
        # könyvnév vagy kettőspont után nincs folytatás
        self.assertEqual(V.folytatasok('</ref>, 2 Esdr. 10:2', 6, 72), [])
        self.assertEqual(V.folytatasok('</ref>, 34: (', 6, 7), [])
        # nem </ref> után induló számsor (Cyril 7, 1, 35) nem kerül a táblába. A Cyril a G1941 7. szakaszában
        # áll (F131.18, ELLENOR_SZOTARI_GERINC_2 2e.: a korábbi `szakasz != '7'` szűrés az esetet kizárta, az
        # állítás üres volt): a 7. szakasz folytatás-sora pontosan a két ApCsel-hely, Cyril-számból nincs sor
        g7 = [r for r in adat()['sorok'] if r['strong'] == 'G1941' and r['szakasz'] == '7']
        self.assertTrue(g7)
        self.assertEqual([(r['konyv'], r['fejezet'], r['vers']) for r in g7 if 'folytatas' in r['proveniencia']],
                         [('ApCsel', '9', '21'), ('ApCsel', '22', '16')])
        self.assertNotIn('folytatas', ' '.join(r['proveniencia'] for r in adat()['sorok']
                                               if r['strong'] == 'G1941' and r['szakasz'] != '7'))

    def test_sorszam_folytonos(self):
        per = collections.defaultdict(list)
        for r in adat()['sorok']:
            per[r['strong']].append(int(r['sorszam']))
        for sp, l in per.items():
            self.assertEqual(l, list(range(1, len(l) + 1)), sp)

    def test_szakasz_es_utvonal_a_szakasztablaval(self):
        a = adat()
        for r in a['sorok']:
            sz = a['szak'].get((r['strong'], r['szakasz']))
            self.assertIsNotNone(sz, (r['strong'], r['szakasz']))
            self.assertEqual(sz['utvonal'], r['utvonal'])

    def test_karoli_vers(self):
        kv = set(V.konyvek().values())
        kk = V.karoli_kulcsok()
        ures = 0
        for r in adat()['sorok']:
            self.assertIn(r['konyv'], kv)
            if 'atvaltas)' in r['proveniencia'] or 'nincs_link)' in r['proveniencia']:
                # 241 KI23.4: az átváltott helyen a konyv/fejezet/vers a Thayer száma, a karoli_vers a tábláé (vagy üres)
                self.assertTrue(not r['karoli_vers'] or r['karoli_vers'] in kk, r)
            elif r['karoli_vers']:
                self.assertIn(r['karoli_vers'], kk)
                self.assertEqual(r['karoli_vers'],
                                 '%s %s:%s' % (V.KAROLI_KONYV.get(r['konyv'], r['konyv']), r['fejezet'], r['vers']))
            elif 'nem_bibliai' in r['proveniencia']:
                pass  # F203 (N124): nem bibliai mű hivatkozása — a vers létezhet, mégsem bibliai hely
            else:
                ures += 1
                self.assertNotIn('%s %s:%s' % (V.KAROLI_KONYV.get(r['konyv'], r['konyv']), r['fejezet'], r['vers']), kk)
        self.assertLess(ures, 100)

    def test_g0027_ascensio_nem_bibliai(self):
        # F203 (N124): G0027 „(cf. Ascensio Isa. (edited by Dillmann) Luk 7:23; Luk 8:18, Luk 8:25, etc.)” — a forrás bcv-je a mű
        # fejezet:versét Lukácsnak jelöli; a sor megmarad, Károli-vers nélkül, `nem_bibliai` jelöléssel; a többi Lukács-hely marad
        g = {r['sorszam']: r for r in adat()['sorok'] if r['strong'] == 'G0027'}
        for n in ('12', '13', '14'):
            self.assertEqual((g[n]['konyv'], g[n]['karoli_vers']), ('Luk', ''), n)
            self.assertIn('nem_bibliai', g[n]['proveniencia'])
        self.assertEqual(g['11']['karoli_vers'], 'Luk 20:13')
        nb = [r for r in adat()['sorok'] if 'nem_bibliai' in r['proveniencia']]
        self.assertEqual(len(nb), 3)

    def test_nem_bibliai_zarojel(self):
        raw = 'x (cf. Ascensio Isa. (edited by Dillmann) <ref onclick="bcv(42,7,23)">Luk 7:23</ref>); <ref onclick="bcv(42,1,1)">Luk 1:1</ref>'
        self.assertTrue(V.nem_bibliai(raw, raw.index('<ref')))
        self.assertFalse(V.nem_bibliai(raw, raw.rindex('<ref')))

    def test_g1941_motivumhelyek(self):
        # napló M2: a 10 motívumhelyből 7-et idéz bcv-vel; 1Pét 1:17 az 1. pont alatt, a többi az 5. alatt
        # ELLENOR_SZOTARI_GERINC 2.: az „Act 9:14,21; 22:16” jelöletlen folytatása (9:21, 22:16) is sor, `folytatas` jellel
        g = [r for r in adat()['sorok'] if r['strong'] == 'G1941']
        self.assertEqual(len(g), 45)
        hely = {r['karoli_vers']: (r['szakasz'], r['utvonal']) for r in g}
        self.assertEqual(hely['1Pét 1:17'], ('3', '-/1/-'))
        for h in ('1Kor 1:2', '2Tim 2:22', 'ApCsel 2:21', 'ApCsel 9:14', 'Róm 10:12', 'Róm 10:13',
                  'ApCsel 9:21', 'ApCsel 22:16'):
            self.assertEqual(hely[h], ('7', '-/5/-'), h)
        self.assertEqual(sorted(r['karoli_vers'] for r in g if folytatas(r)), ['ApCsel 22:16', 'ApCsel 9:21'])
        self.assertNotIn('Róm 10:14', hely)

    def test_proveniencia(self):
        for r in adat()['sorok']:
            self.assertIn(alap(r['proveniencia']).split(' | ')[:2],
                          (['scope=%s' % r['strong'], 'forras=thayer_jelolt/vers_jelentes.py (fejléc)'],
                           ['scope=%s' % r['strong'], 'forras=thayer_jelolt/vers_jelentes.py (fejléc, folytatas)'],
                           # F0.81 A1: Filemon-átkulcsolás és jelöletlen Júdás-szöveg
                           ['scope=%s' % r['strong'], 'forras=thayer_jelolt/vers_jelentes.py (fejléc, filemon_atkulcs)'],
                           ['scope=%s' % r['strong'], 'forras=thayer_jelolt/vers_jelentes.py (fejléc, folytatas, filemon_atkulcs)'],
                           ['scope=%s' % r['strong'], 'forras=thayer_jelolt/vers_jelentes.py (fejléc, szoveg_hivatkozas)'],
                           ['scope=%s' % r['strong'], 'forras=thayer_jelolt/vers_jelentes.py (fejléc, szoveg_hivatkozas, folytatas)'],
                   # F203 (N124): a nem bibliai mű hivatkozása
                   ['scope=%s' % r['strong'], 'forras=thayer_jelolt/vers_jelentes.py (fejléc, nem_bibliai)'],
                   ['scope=%s' % r['strong'], 'forras=thayer_jelolt/vers_jelentes.py (fejléc, folytatas, nem_bibliai)']))

    def test_konyvszam_lekepezes(self):
        kv = V.konyvek()
        self.assertEqual((kv[1], kv[40], kv[44], kv[66]), ('1Móz', 'Mt', 'ApCsel', 'Jel'))
        self.assertEqual(len(kv), 66)


ARANY = os.path.join(GYOKER, 'adat', 'thayer_aranyminta.tsv')
# a mért, de nem javított osztályok (naplok/F186_jelentes.md): K3 — a záró szinonima-jegyzet (a táblában nincs `zaro` érték,
# N-F186a); K4 — forrás-torzulás („5 B a Hebraism”). Soronként: U014 (K2b) — a „d. at the end)” hamis fej a második körben
# felismerve, de a forrás a „c.” alatti görög α-t félkövér „a.”-ként írja, így az útvonal B.II/3/a (a visszaugró betű
# szabálya a korpuszon több valódi fejet nyelt el, ezért nincs bevezetve)
# A seed-203 (a kapu mérése, 194/200) maradék osztályai mérve, nem javítva (a javítás új független mérést kívánna): K1d (belső
# fej a „Rec.” után), K2c (további utalás-töredék alakok: „b. e. above)”, „c. and d.;”, „d. drei erst.”), K2d (félkövér fej
# zárójeles etimológiában), K5 (görög α félkövér latin „a.”-ként; az U014 is ez).
# A seed-204 (valóban vak mérés, 196/200) maradéka: K2c (további utalás-töredékek), K1e (új betűsor a bekezdésen belül, a várt
# következő betű helyett „a.”) — mérve, nem javítva (az orkesztrátori döntés szerint a seed-204 után nincs további javítókör).
# F203 (N125, N126): a K2c (utalás-töredék), a K2d (zárójeles etimológia) és a K1d („Rec.” után) javítva — a seed-203/204 hét
# sora (V007, V042, V069, V092, V095, W020, W089, W118) az arany értéken; a K1e és a K5 a „visszaugró betű” mechanizmusa, nincs
# javítva (naplok/F203_jelentes.md).
NEM_JAVITOTT = {'K3', 'K4', 'K1e', 'K5'}
NEM_JAVITOTT_SOR = {'U014'}
# F07 A10 (b): G1473 — az egyedüli `I.` az angol „I” glossza, nem romai fej (bont.py angol_en_glossza): a seed-201 T127 (Luk 1:43)
# útvonala `I/2/-` helyett `-/2/-`; a kézi aranyminta-tábla érintetlen, a mai elvárás itt áll
ARANY_FELULIR = {'T127': '-/2/-'}
# 241 KI23.4: a V051 (G2190) aranysora a hamis „Luk 1:1”-et rögzítette; az igazolt vers Luk 1:71 (a csereterv versszám-sora)
ARANY_HELY_FELULIR = {'V051': 'Luk 1:71'}


def arany():
    with open(ARANY, encoding='utf-8', newline='') as f:
        s = [x for x in f.read().split('\n') if x and not x.startswith('#')]
    fej = s[0].split('\t')
    return [dict(zip(fej, x.split('\t'))) for x in s[1:]]


def jp(u):
    return 'fej' if u in ('tagolatlan', '-/-/-') else u


class Aranyminta(unittest.TestCase):
    """F186 T2: a vak mérés arany értékei (adat/thayer_aranyminta.tsv) a mai táblán, hibaosztályonként."""

    def sor(self, r):
        return {(x['strong'], x['sorszam']): x for x in adat()['sorok']}[(r['strong'], r['sorszam'])]

    def _osztaly(self, osztaly):
        ki = [r for r in arany() if r['osztaly'] == osztaly]
        self.assertTrue(ki, osztaly)
        for r in ki:
            self.assertEqual(jp(self.sor(r)['utvonal']), r['arany_utvonal'], '%s %s' % (r['azon'], r['strong']))
        return ki

    def test_k1_bekezdesen_beluli_fej(self):
        # seed-201: T007, T025, T029, T044, T114, T147, T159, T171, T191
        self.assertEqual(len(self._osztaly('K1')), 9)

    def test_k2_hamis_bekezdes_eleji_fej(self):
        # seed-201: T145
        self.assertEqual(len(self._osztaly('K2')), 1)

    def test_k1b_vesszo_es_to_utan(self):
        # seed-202 (második kör): U009, U034, U140, U180
        self.assertEqual(len(self._osztaly('K1b')), 4)

    def test_k1c_j_kimarad(self):
        # seed-202 (második kör): U036, U165
        self.assertEqual(len(self._osztaly('K1c')), 2)

    def test_k2c_utalas_toredek(self):
        # F203: seed-203 V042, V069, V095; seed-204 W020, W089, W118
        self.assertEqual(len(self._osztaly('K2c')), 6)

    def test_k2d_zarojeles_etimologia(self):
        # F203: seed-203 V092
        self.assertEqual(len(self._osztaly('K2d')), 1)

    def test_k1d_rec_utan(self):
        # F203: seed-203 V007
        self.assertEqual(len(self._osztaly('K1d')), 1)

    def test_minden_arany_sor(self):
        # a K1/K2 javítás nem ront el más sort: minden nem K3 sor könyv/verse és jelentéspontja az arany érték
        rossz = []
        for r in arany():
            s = self.sor(r)
            if '%s %s:%s' % (s['konyv'], s['fejezet'], s['vers']) != ARANY_HELY_FELULIR.get(r['azon'], r['arany_konyv_vers']):
                rossz.append((r['azon'], 'könyv/vers'))
            if r['osztaly'] not in NEM_JAVITOTT and r['azon'] not in NEM_JAVITOTT_SOR and jp(s['utvonal']) != ARANY_FELULIR.get(r['azon'], r['arany_utvonal']):
                rossz.append((r['azon'], s['utvonal'], r['arany_utvonal']))
        self.assertEqual(rossz, [])

    def test_nincs_egymast_koveto_azonos_utvonal(self):
        # ELLENOR_F186_2 1–2.: a szakasztáblában két egymást követő szakasz nem áll ugyanazon az útvonalon (a `cim` kivételével)
        _, sz = olvas(SZAKASZ)
        rossz = [(a['strong'], a['sorszam']) for a, b in zip(sz, sz[1:])
                 if a['strong'] == b['strong'] and a['utvonal'] == b['utvonal'] and a['utvonal'] != 'cim']
        self.assertEqual(rossz, [])

    def test_1kor_2_14_g4151_egy_4a_szakaszban(self):
        # ELLENOR_F186_2 1d: a G4151 1Kor 2:14 (sorszám 217) a 4.a egyetlen szakaszában áll, amely a „b. bb.; γεννάω” töredéket
        # is tartalmazza — így a lap a példahelyet abban a blokkban keresi, ahol az áll
        a = adat()
        s = {(x['strong'], x['sorszam']): x for x in a['sorok']}[('G4151', '217')]
        self.assertEqual((s['konyv'], s['fejezet'], s['vers'], s['utvonal']), ('1Kor', '2', '14', '-/4/a'))
        sor = a['szak'][('G4151', s['szakasz'])]
        self.assertEqual(sor['utvonal'], '-/4/a')
        self.assertIn('γεννάω', sor['szoveg'])
        self.assertIn('1Co 2:14', sor['szoveg'])

    def test_szakasz_mutat_az_utvonalra(self):
        # a vers-sor `szakasz`-a a szakasztábla azon sorára mutat, amelynek az útvonala a vers-soré (a belső fej is szakasz)
        a = adat()
        for r in arany():
            s = self.sor(r)
            self.assertEqual(a['szak'][(s['strong'], s['szakasz'])]['utvonal'], s['utvonal'], r['azon'])


class Atvaltas(unittest.TestCase):
    """241 KI23.4: a versszám-átváltás táblájának alkalmazása (`vers_jelentes.atvalt`)."""

    PROV = 'scope=G0001 | forras=thayer_jelolt/vers_jelentes.py (fejléc%s) | ts=x'
    KK = {'Zsolt 34:13', 'Mk 4:15', 'Fil 1:18'}

    def sor(self, n, konyv, f, v, kar, jel=''):
        return ['G0001', n, '2', konyv, f, v, kar, '-', self.PROV % jel]

    def tabla(self, n, fajta, szam, uj='', kar='', szakasz='2'):
        return {('G0001', n): {'fajta': fajta, 'szakasz': szakasz, 'thayer_szam': szam, 'thayer_uj': uj,
                               'karoli_vers': kar}}

    def test_szamozas_csak_a_karoli_verset_irja(self):
        s = [self.sor('1', 'Zsolt', '33', '13', 'Zsolt 33:13')]
        V.atvalt(s, self.tabla('1', 'szamozas', 'Zsolt 33:13', kar='Zsolt 34:13'), self.KK)
        self.assertEqual(s[0][3:7], ['Zsolt', '33', '13', 'Zsolt 34:13'])
        self.assertIn('(fejléc, atvaltas)', s[0][8])

    def test_nincs_link_ures(self):
        s = [self.sor('1', 'Dán', '4', '2', 'Dán 4:2')]
        V.atvalt(s, self.tabla('1', 'nincs_link', 'Dán 4:2'), self.KK)
        self.assertEqual(s[0][6], '')
        self.assertIn('(fejléc, nincs_link)', s[0][8])

    def test_hamis_vers_es_filemon(self):
        s = [self.sor('1', 'Mk', '4', '1', 'Mk 4:1'), self.sor('2', 'Filem', '1', '18', 'Filem 1:18', ', filemon_atkulcs')]
        t = self.tabla('1', 'hamis_vers', 'Mk 4:1', 'Mk 4:15', 'Mk 4:15')
        t.update(self.tabla('2', 'hamis_filemon', 'Filem 1:18', 'Fil 1:18', 'Fil 1:18'))
        V.atvalt(s, t, self.KK)
        self.assertEqual(s[0][3:7], ['Mk', '4', '15', 'Mk 4:15'])
        self.assertIn('(fejléc, hamis_vers_javitva)', s[0][8])
        self.assertEqual(s[1][3:7], ['Fil', '1', '18', 'Fil 1:18'])
        self.assertIn('(fejléc, hamis_filemon_javitva)', s[1][8])

    def test_elteres_es_fel_nem_hasznalt_sor_megall(self):
        sorok = [self.sor('1', 'Zsolt', '33', '13', 'Zsolt 33:13')]
        for t in (self.tabla('1', 'szamozas', 'Zsolt 33:14', kar='Zsolt 34:13'),
                  self.tabla('1', 'szamozas', 'Zsolt 33:13', kar='Zsolt 34:13', szakasz='3'),
                  self.tabla('1', 'szamozas', 'Zsolt 33:13', kar='Zsolt 999:1'),
                  self.tabla('9', 'szamozas', 'Zsolt 33:13', kar='Zsolt 34:13')):
            with self.assertRaises(ValueError):
                V.atvalt([list(x) for x in sorok], t, self.KK)

    def test_tabla_minden_sora_a_kimenetben(self):
        t = V.atvaltas_tabla()
        ki = {(r['strong'], r['sorszam']): r for r in adat()['sorok']}
        for k, d in t.items():
            self.assertEqual(ki[k]['karoli_vers'], d['karoli_vers'], k)
            self.assertIn(', %s)' % V.ATVALT_JEL[d['fajta']], ki[k]['proveniencia'], k)


class Determinizmus(unittest.TestCase):
    def test_ellenoriz(self):
        r = subprocess.run([sys.executable, os.path.join(ITT, 'vers_jelentes.py'), '--ellenoriz'],
                           capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == '__main__':
    unittest.main(verbosity=1)
