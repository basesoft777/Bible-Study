"""A `versmegf_javitas` (F117, DT-F117a–e) egységtesztje. Futtatás: python eszkozok/teszt_versmegf_javitas.py

Két rész: (1) szintetikus táblán a felülírás, a pótlás, a rendezés, a halmaz-őr és a bemenet-ellenőrzés;
(2) a repó generált tábláján (a KK4 kimenetén) a javított sorok — egy pótolt fejezet, egy KEZI-pár, a Dán 3:31,
egy D-eltolás, egy D′-szomszéd, egy változatlan sor és egy KEZI + igehely_mt sor, valamint a Jóel F146-sorai
(DT398) — és az idempotencia; (3) F241 (KI23.13): a versszám-javítás értékei, láncpróbája, az üres sorok igazolása, az
összevont versek listája, a napló-őr (pozitív és negatív), a csere-napló visszajátszása és visszavonása.
"""
import os
import re
import sys
import tempfile
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import versmegf_javitas as V  # noqa: E402

VERSSZAM = os.path.join(V.ROOT, 'naplok', 'BEOLVASZTAS', 'versszam')
sys.path.insert(0, VERSSZAM)
sys.dont_write_bytecode = True
import versszam_naplo as N  # noqa: E402

FEJ = '\t'.join(V.FEJ)


def _csendes(*_a, **_k):
    pass


def tabla_sorok():
    with open(V.TABLA, encoding='utf-8', newline='') as f:
        s = f.read().split('\n')
    return s[:-1] if s and s[-1] == '' else s


def tabla_dict():
    return {l.split('\t')[0]: l.split('\t') for l in tabla_sorok() if l and not l.startswith('#') and not l.startswith('igehely_karoli\t')}


class Szintetikus(unittest.TestCase):
    ALAP = ['# GENERÁLT: teszt', FEJ,
            'Jón 1:1\t1:1\t\tKJV\tszamlalas\t',
            'Jón 2:1\t2:1\t2:1\tMT\ttvtms\t',
            'Jón 2:2\t2:2\t2:2\tMT\ttvtms\t']
    JAV = {'Jón 2:1': ('1:17', '2:1', 'MT', V.FORRAS, 'elozo: x'),
           'Jón 2:10': ('2:9', '2:10', 'MT', V.FORRAS, 'potolt: nincs_sor')}

    def test_felulir_potol_rendez(self):
        uj = V.javit(self.ALAP, javitas=self.JAV, naplo=_csendes)
        adat = [l for l in uj if not l.startswith('#') and l != FEJ]
        self.assertEqual([l.split('\t')[0] for l in adat], ['Jón 1:1', 'Jón 2:1', 'Jón 2:10', 'Jón 2:2'])
        self.assertEqual(adat[1], 'Jón 2:1\t1:17\t2:1\tMT\t%s\telozo: x' % V.FORRAS)
        self.assertEqual(adat[0], self.ALAP[2])   # változatlan
        self.assertEqual(adat[3], self.ALAP[4])   # változatlan
        self.assertEqual(sum(1 for l in uj if l.startswith(V.JEGYZET_ELO)), 1)

    def test_idempotens(self):
        uj = V.javit(self.ALAP, javitas=self.JAV, naplo=_csendes)
        self.assertEqual(V.javit(uj, javitas=self.JAV, naplo=_csendes), uj)

    def test_halmaz_or_negativ_kivul_valtozott(self):
        # F117.8 (8): a halmazon kívüli változás a valódi őrön elbukik
        uj = V.javit(self.ALAP, javitas=self.JAV, naplo=_csendes)
        rossz = [l.replace('Jón 1:1\t1:1\t', 'Jón 1:1\t1:2\t') if l.startswith('Jón 1:1\t') else l for l in uj]
        self.assertNotEqual(rossz, uj)
        with self.assertRaises(V.HalmazOrHiba):
            V.halmaz_or(self.ALAP, rossz, self.JAV.keys())
        V.halmaz_or(self.ALAP, uj, self.JAV.keys())   # a helyes kimenet átmegy

    def test_halmaz_or_negativ_torles_idegen_fejlec(self):
        uj = V.javit(self.ALAP, javitas=self.JAV, naplo=_csendes)
        with self.assertRaises(V.HalmazOrHiba):      # törölt halmazon kívüli sor
            V.halmaz_or(self.ALAP, [l for l in uj if not l.startswith('Jón 2:2\t')], self.JAV.keys())
        with self.assertRaises(V.HalmazOrHiba):      # idegen új kulcs
            V.halmaz_or(self.ALAP, uj + ['Jón 3:1\t3:1\t\tKJV\tszamlalas\t'], self.JAV.keys())
        with self.assertRaises(V.HalmazOrHiba):      # megváltozott (nem-F117) fejlécsor
            V.halmaz_or(self.ALAP, ['# GENERÁLT: más'] + uj[1:], self.JAV.keys())

    def test_belso_ures_sor_hiba(self):
        rossz = self.ALAP[:3] + [''] + self.ALAP[3:]
        with self.assertRaises(V.UresSorHiba):
            V.javit(rossz, javitas=self.JAV, naplo=_csendes)
        # a záró üres sor (fájlvégi sorvég) megengedett
        V.javit(self.ALAP + [''], javitas=self.JAV, naplo=_csendes)

    def test_rendezetlen_tabla_megall(self):
        rossz = self.ALAP[:2] + [self.ALAP[3], self.ALAP[2]]
        with self.assertRaises(AssertionError):
            V.javit(rossz, javitas=self.JAV, naplo=_csendes)

    def _bemenet(self, sor):
        f = tempfile.NamedTemporaryFile('w', encoding='utf-8', suffix='.tsv', delete=False, newline='\n')
        f.write('# teszt\n' + FEJ + '\tproveniencia\n' + sor + '\n')
        f.close()
        self.addCleanup(os.unlink, f.name)
        return f.name

    def test_bemenet_kjv_osztaly_mt_nelkul(self):
        p = self._bemenet('Jón 2:1\t2:1\t2:1\tKJV\t%s\t-\tscope=manual' % V.FORRAS)
        with self.assertRaises(AssertionError):
            V.betolt(p)

    def test_bemenet_kezi_mt_kell(self):
        p = self._bemenet('Hós 2:1\t2:2\t\tKEZI\t%s\t-\tscope=manual' % V.FORRAS)
        with self.assertRaises(AssertionError):
            V.betolt(p)

    def test_bemenet_f146_kezi_kjv_azonos(self):
        # DT398: macula_mt_f146-sorban a KEZI a Károli = KJV ≠ MT esetet is jelenti
        p = self._bemenet('Jóel 2:32	2:32	3:5	KEZI	%s	-	scope=gepi' % V.FORRAS_F146)
        self.assertEqual(V.betolt(p)['Jóel 2:32'][:3], ('2:32', '3:5', 'KEZI'))

    def test_bemenet_f146_kezi_mt_kell(self):
        for sor in ('Jóel 2:32	2:32		KEZI	%s	-	scope=gepi', 'Jóel 2:32	2:32	2:32	KEZI	%s	-	scope=gepi'):
            p = self._bemenet(sor % V.FORRAS_F146)
            with self.assertRaises(AssertionError):
                V.betolt(p)

    def test_bemenet_f117_kezi_kjv_azonos_tilos(self):
        # az F117-sorokra a DT-F117e szabály marad (KEZI: igehely_kjv ≠ Károli-szám)
        p = self._bemenet('Jóel 2:32	2:32	3:5	KEZI	%s	-	scope=gepi' % V.FORRAS)
        with self.assertRaises(AssertionError):
            V.betolt(p)

    def test_bemenet_rossz_forras(self):
        p = self._bemenet('Jón 2:3\t2:2\t2:3\tMT\tkezi\t-\tscope=manual')
        with self.assertRaises(AssertionError):
            V.betolt(p)


class GeneraltTabla(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = tabla_dict()

    def sor(self, k):
        self.assertIn(k, self.t, k)
        return self.t[k][1:5]

    def test_potolt_fejezet_hos_14(self):
        self.assertEqual(self.sor('Hós 14:1'), ['13:16', '14:1', 'MT', V.FORRAS])
        self.assertEqual(self.sor('Hós 14:10'), ['14:9', '14:10', 'MT', V.FORRAS])
        self.assertEqual(sum(1 for k in self.t if k.startswith('Hós 14:')), 10)

    def test_kezi_par_pred_9_21(self):
        self.assertEqual(self.sor('Préd 9:21'), ['10:1', '10:1', 'KEZI', V.FORRAS])
        self.assertEqual(self.sor('Jób 39:34'), ['40:1', self.t['Jób 39:34'][2], 'KEZI', V.FORRAS])

    def test_dan_3_31(self):
        self.assertEqual(self.sor('Dán 3:31'), ['4:1', '3:31', 'MT', V.FORRAS])

    def test_d_eltolas_jon_2_3(self):
        self.assertEqual(self.sor('Jón 2:3'), ['2:2', '2:3', 'MT', V.FORRAS])
        self.assertEqual(self.sor('Ézs 3:1'), ['2:22', '2:22', 'KEZI', V.FORRAS])

    def test_d_vesszo_szomszed_1kir_22_45(self):
        self.assertEqual(self.sor('1Kir 22:45'), ['22:44', '22:45', 'MT', V.FORRAS])
        # 2-1 (DT-F117c (3) (a)): két Károli-vers ugyanazon a KJV-versen
        self.assertEqual(self.t['1Kir 22:43'][1], '22:43')
        self.assertEqual(self.t['1Kir 22:44'][1], '22:43')

    def test_valtozatlan_sor(self):
        self.assertEqual(self.t['1Móz 1:1'][1:5], ['1:1', '', 'KJV', 'szamlalas'])
        self.assertEqual(self.t['1Kir 22:42'][4] != V.FORRAS, True)

    def test_kezi_mt_sor_hos_2_1(self):
        # DT-F117e: KEZI kitöltött igehely_mt-vel — Károli ≠ KJV és ≠ MT
        self.assertEqual(self.sor('Hós 2:1'), ['2:2', '2:4', 'KEZI', V.FORRAS])

    def test_javitas_halmaz_teljes(self):
        jav = V.betolt()
        self.assertEqual(len(jav), 436)   # + 64: F241.Z16 (Jób 41, 4Móz 30, Hós 12)
        self.assertEqual(sum(1 for v in jav.values() if v[3] == V.FORRAS), 346)
        self.assertEqual(sum(1 for v in jav.values() if v[3] == V.FORRAS_F146), 90)
        for k, (kjv, mt, osz, forras, megj) in jav.items():
            self.assertEqual(self.t[k][1:6], [kjv, mt, osz, forras, megj], k)

    def test_idempotens_a_tablan(self):
        sorok = tabla_sorok()
        self.assertEqual(V.javit(sorok, naplo=_csendes), sorok)

    def test_fejlec_jegyzet(self):
        jegyzet = [l for l in tabla_sorok() if l.startswith(V.JEGYZET_ELO)]
        self.assertEqual(len(jegyzet), 1)
        self.assertIn('KEZI kitöltött igehely_mt-vel', jegyzet[0])
        self.assertIn('346 sor', jegyzet[0])
        f146 = [l for l in tabla_sorok() if l.startswith(V.JEGYZET_F146)]
        self.assertEqual(len(f146), 1)
        self.assertIn('90 sor', f146[0])
        self.assertIn('Jóel 2: 5 sor, Jóel 3: 21 sor', f146[0])
        self.assertIn('Jób 41: 34 sor', f146[0])

    def test_joel_f146(self):
        # DT398: Károli 2:28–32 = MT 3:1–5, Károli 3:1–21 = MT 4:1–21; a 2:27 változatlan
        self.assertEqual(self.sor('Jóel 2:28'), ['2:28', '3:1', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.sor('Jóel 2:32'), ['2:32', '3:5', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.sor('Jóel 3:1'), ['3:1', '4:1', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.sor('Jóel 3:21'), ['3:21', '4:21', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.t['Jóel 2:27'][1:5], ['2:27', '', 'KJV', 'szamlalas'])
        self.assertEqual(sum(1 for k in self.t if k.startswith('Jóel ') and self.t[k][4] == V.FORRAS_F146), 26)


    def test_job41_4moz30_hos12_f241z16(self):
        # DT-F241zzb/c: Károli = KJV ≠ MT; Jób 41:1–8 = MT 40:25–32, 41:9–34 = MT 41:1–26; 4Móz 30:n = MT 30:n+1;
        # Hós 12:n = MT 12:n+1; a szomszéd fejezetek változatlanok
        self.assertEqual(self.sor('Jób 41:1'), ['41:1', '40:25', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.sor('Jób 41:8'), ['41:8', '40:32', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.sor('Jób 41:9'), ['41:9', '41:1', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.sor('Jób 41:32'), ['41:32', '41:24', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.sor('Jób 41:34'), ['41:34', '41:26', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.sor('4Móz 30:1'), ['30:1', '30:2', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.sor('4Móz 30:16'), ['30:16', '30:17', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.sor('Hós 12:1'), ['12:1', '12:2', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.sor('Hós 12:14'), ['12:14', '12:15', 'KEZI', V.FORRAS_F146])
        self.assertEqual(self.t['Ézs 8:22'][1:5], ['8:22', '', 'KJV', 'szamlalas'])
        for fej, n in (('Jób 41:', 34), ('4Móz 30:', 16), ('Hós 12:', 14)):
            self.assertEqual(sum(1 for k in self.t if k.startswith(fej) and self.t[k][4] == V.FORRAS_F146), n, fej)

    def test_f241_ertekek(self):
        for k, mt in (('Mal 4:1', '3:19'), ('Ézs 9:1', '8:23'), ('Ézs 9:2', '9:1'), ('Ézs 9:20', '9:19'),
                      ('1Krón 6:1', '5:27'), ('1Krón 6:16', '6:1'), ('4Móz 13:34', '13:33'), ('Préd 9:12', '9:10')):
            self.assertEqual(self.sor(k)[1:], [mt, 'KEZI', V.FORRAS_F241], k)
        self.assertEqual(self.sor('4Móz 13:1'), ['12:16', '12:16', 'KEZI', V.FORRAS_F241])

    def test_f241_potolt_sorok(self):
        for k in ('4Móz 13:1', 'Jób 39:1', 'Jób 39:2', 'Jób 39:3', 'Préd 2:1', 'Préd 9:1', 'Préd 9:2', 'Préd 12:1',
                  'Préd 12:2'):
            self.assertEqual(self.sor(k)[2:], ['KEZI', V.FORRAS_F241], k)
            self.assertIn('potolt: nincs_sor', self.t[k][5], k)

    def test_f241_neh_7_68_nyitott(self):
        # az üres igehely_mt itt nem azonosat jelent: KEZI osztály, NYITOTT megjegyzés
        self.assertEqual(self.sor('Neh 7:68'), ['7:68', '', 'KEZI', V.FORRAS_F241])
        self.assertIn('NYITOTT', self.t['Neh 7:68'][5])
        import lexikon_general as LG
        LG._versmegf_cache = None
        mt, ok = LG.karoli_mt_vers('Neh 7:68')
        self.assertIsNone(mt)
        self.assertIn('nincs megadva', ok)

    def test_f241_kjv_valtozatlan(self):
        # a naplózott versek igehely_kjv-je = az `elozo:` első mezője; pótoltnál a naplóban beírt KJV-pár
        sorok = N.naplo_bont(N.olvas(N.NAPLO))[1]
        beirt = {N.vers(s): s['uj'] for s in sorok if s['mezo'] == 'igehely_kjv'}
        n = 0
        for k, p in self.t.items():
            if p[4] != V.FORRAS_F241:
                continue
            m = re.match(r'^elozo: ([^|]*)\|', p[5])
            self.assertTrue(m or p[5].startswith('potolt: nincs_sor'), k)
            self.assertEqual(p[1], m.group(1) if m else beirt[k], k)
            n += 1
        self.assertEqual(n, len(N.elo_cserek(sorok)))

    def test_ures_igazolt(self):
        # minden üres igehely_mt-jű sor igazoltan azonos, egyedül a nyitott Neh 7:68 nem
        with open(os.path.join(VERSSZAM, 'ures_igazolt.tsv'), encoding='utf-8') as f:
            sorok = [s.rstrip('\n') for s in f if s.strip() and not s.startswith('#')]
        self.assertEqual(sorok[0], 'igehely_karoli')
        ig = sorok[1:]
        self.assertEqual(len(ig), len(set(ig)))
        ures = {k for k, p_ in self.t.items() if not p_[2]}
        self.assertEqual(sorted(ures - set(ig)), ['Neh 7:68'])
        self.assertEqual(sorted(set(ig) - ures), [])

    def test_osszevont_versek(self):
        # a lista az Ézs 64:1 kivételével pontosan a láncpróba átugrott második MT-versei
        with open(os.path.join(VERSSZAM, 'osszevont_versek.tsv'), encoding='utf-8') as f:
            sorok = [s.rstrip('\n').split('\t') for s in f if s.strip() and not s.startswith('#')][1:]
        d = {p[0]: p[1:4] for p in sorok}
        self.assertEqual(d.pop('Ézs 64:1'), ['63:19', '64:1', ''])
        for k, (elso, _masodik, cella) in d.items():
            self.assertEqual(self.t[k][2], cella, k)
            self.assertEqual(cella or k.rsplit(' ', 1)[1], elso, k)
        self.assertEqual(sorted((k.rsplit(' ', 1)[0], v[1]) for k, v in d.items()),
                         sorted((k.rsplit(' ', 1)[0], m[0]) for k, (_l, m) in Lancproba.KIVETEL.items() if m))


class NaploOr(unittest.TestCase):
    """F241: tábla = javítótábla + versszám-napló."""

    @classmethod
    def setUpClass(cls):
        cls.sorok = tabla_sorok()
        cls.alap_sha, cls.naplo = N.naplo_bont(N.olvas(N.NAPLO))

    def _modosit(self, kulcs, mezo, ertek):
        ki = []
        for l in self.sorok:
            p = l.split('\t')
            if p[0] == kulcs:
                p[V.FEJ.index(mezo)] = ertek
                l = '\t'.join(p)
            ki.append(l)
        self.assertNotEqual(ki, self.sorok)
        return ki

    def _alap_sorok(self):
        """Az alap-tábla sorai a naplóból visszaszámolva (git-előzmény nélkül): a KK4-lánc mai kimenete."""
        fej, adat = [], {}
        for l in self.sorok:
            if l.startswith('#') or l.startswith('igehely_karoli\t'):
                if not l.startswith('# F241 javítás'):
                    fej.append(l)
            else:
                adat[l.split('\t')[0]] = l.split('\t')
        for s in reversed(self.naplo):
            k = N.vers(s)
            self.assertEqual(adat[k][V.FEJ.index(s['mezo'])], s['uj'], s['azon'])
            adat[k][V.FEJ.index(s['mezo'])] = s['regi']
        return fej + ['\t'.join(adat[k]) for k in sorted(adat) if adat[k][0]]

    def test_pozitiv(self):
        self.assertEqual(V.naplo_or(self.sorok), len(N.elo_cserek(self.naplo)))

    def test_regi_ertek_visszairva(self):
        with self.assertRaisesRegex(V.HalmazOrHiba, 'Mal 4:1'):
            V.naplo_or(self._modosit('Mal 4:1', 'igehely_mt', ''))

    def test_potolt_sor_torolve(self):
        with self.assertRaisesRegex(V.HalmazOrHiba, 'Préd 9:1'):
            V.naplo_or([l for l in self.sorok if not l.startswith('Préd 9:1\t')])

    def test_idegen_f241_sor(self):
        with self.assertRaisesRegex(V.HalmazOrHiba, '1Móz 1:1'):
            V.naplo_or(self._modosit('1Móz 1:1', 'forras', V.FORRAS_F241))

    def test_javitotabla_sora_elirva(self):
        with self.assertRaisesRegex(V.HalmazOrHiba, 'Hós 14:1'):
            V.naplo_or(self._modosit('Hós 14:1', 'igehely_mt', '14:2'))

    def test_kk4_ujrafuttatas_megall(self):
        alap = self._alap_sorok()
        with self.assertRaisesRegex(V.HalmazOrHiba, 'visszaírása tilos'):
            V.javit(alap, naplo=_csendes)

    def test_javit_hivja_az_oroket(self):
        with mock.patch.object(V, 'halmaz_or') as h, mock.patch.object(V, 'naplo_or') as n:
            ki = V.javit(self.sorok, naplo=_csendes)
        h.assert_called_once()
        n.assert_called_once()
        self.assertEqual(n.call_args[0][0], ki)

    def test_visszavonas_proba(self):
        # egy meglévő és egy pótolt soron, memóriában: a fájlok nem változnak
        elott = (N.olvas(N.NAPLO), N.olvas(V.TABLA))
        cserek = N.elo_cserek(self.naplo)
        for vers, potolt in (('Mal 4:1', False), ('Préd 9:1', True)):
            uj = N.visszavonas_sorok(self.naplo, cserek[vers], 'próba')
            adat = {l.split('\t')[0]: l.split('\t') for l in self.sorok
                    if not l.startswith('#') and not l.startswith('igehely_karoli\t')}
            N.alkalmaz(adat, uj)
            alap = {l.split('\t')[0]: l.split('\t') for l in self._alap_sorok() if not l.startswith('#')}
            self.assertEqual(vers not in adat, potolt, vers)
            self.assertEqual(adat.get(vers), alap.get(vers), vers)
            self.assertNotIn(vers, N.elo_cserek(self.naplo + uj))
            with self.assertRaises(N.Hiba):
                N.visszavonas_sorok(self.naplo + uj, cserek[vers], 'kétszer')
        self.assertEqual((N.olvas(N.NAPLO), N.olvas(V.TABLA)), elott)

    def test_visszajatszas_bajtra(self):
        try:
            alap = N.git_fajl(self.alap_sha, N.TABLA_REL)
        except N.Hiba as e:
            self.skipTest('nincs meg az alap commit: %s' % e)
        self.assertIsNone(N.elteres(N.visszajatszas(alap, self.naplo), N.olvas(V.TABLA)))


class Lancproba(unittest.TestCase):
    """A kész tábla MT-oszlopa (üres = Károli-szám) könyvenként, Károli-sorrendben a Macula lineáris versindexén +1-gyel
    lép; a kivételek pontos listája: az összevont Károli-versek átugrott második MT-verse és a nyitott Neh 7:68."""

    # Károli-vers, amelynél a lépés nem +1 (a megelőző vers MT-verse után): (lépés, átugrott MT-versek)
    KIVETEL = {
        'Hós 2:1': (2, ['2:3']),          # Hós 1:11 = MT 2:2+2:3
        'Hós 12:1': (2, ['12:1']),        # Hós 11:11 = MT 11:11+12:1
        'Jób 17:1': (2, ['17:1']),        # Jób 16:22 = MT 16:22+17:1
        'Jób 37:1': (2, ['37:1']),        # Jób 36:33 = MT 36:33+37:1
        '1Krón 12:5': (2, ['12:5']),      # 1Krón 12:4 = MT 12:4+12:5
        '4Móz 26:2': (2, ['26:1']),       # 4Móz 26:1 = MT 25:19+26:1
        '4Móz 30:1': (2, ['30:1']),       # 4Móz 29:39 = MT 29:39+30:1
        'Péld 12:1': (2, ['12:1']),       # Péld 11:31 = MT 11:31+12:1
        'Préd 3:1': (2, ['2:26']),        # Préd 2:26 = MT 2:25+2:26
        'Ézs 10:1': (2, ['9:20']),        # Ézs 9:20 = MT 9:19+9:20
        'Neh 7:69': (0, []),              # Neh 7:68 (lovak) nincs a WLC-ben: üres, nyitott; MT 7:68 = Károli 7:69
    }

    def test_lanc(self):
        konk = os.path.dirname(V.TABLA)
        t = tabla_dict()
        konyvek = {k.rsplit(' ', 1)[0] for k in t}
        kar = {}
        with open(os.path.join(konk, 'Karoli_1908.tsv'), encoding='utf-8') as f:
            for s in f:
                m = re.match(r'^(.+) (\d+):(\d+)\t', s)
                if m and m.group(1) in konyvek:
                    kar.setdefault(m.group(1), []).append((int(m.group(2)), int(m.group(3))))
        self.assertEqual(sum(len(v) for v in kar.values()), len(t))
        mt = {}
        for fn in sorted(os.listdir(konk)):
            if not (fn.startswith('Macula_heber_') and fn.endswith('.tsv')):
                continue
            fej, konyv, versek, elozo_ref = None, None, set(), None
            with open(os.path.join(konk, fn), encoding='utf-8') as f:
                for s in f:
                    if s.startswith('#'):
                        continue
                    p = s.split('\t', 3)          # xml_id, ref, karoli, ...
                    if fej is None:
                        fej = p[:3]
                        self.assertEqual(fej, ['xml_id', 'ref', 'karoli'])
                        continue
                    ref = p[1].partition('!')[0]
                    if ref != elozo_ref:
                        elozo_ref = ref
                        c, v = ref.split(' ')[1].split(':')
                        versek.add((int(c), int(v)))
                    if konyv is None and p[2]:
                        konyv = p[2].split(';')[0].rsplit(' ', 1)[0]   # csak fájl -> könyv
            mt[konyv] = sorted(versek)
        sertes = {}
        for konyv, versek in sorted(kar.items()):
            ix = {v: i for i, v in enumerate(mt[konyv])}
            elozo = -1
            for c, v in sorted(versek):
                k = '%s %d:%d' % (konyv, c, v)
                ertek = t[k][2] or '%d:%d' % (c, v)
                i = ix.get(tuple(int(x) for x in ertek.split(':')))
                self.assertIsNotNone(i, '%s: az MT %s nincs a Maculában' % (k, ertek))
                if i - elozo != 1:
                    sertes[k] = (i - elozo, ['%d:%d' % m for m in mt[konyv][elozo + 1:i]])
                elozo = i
            self.assertEqual(elozo, len(mt[konyv]) - 1, '%s: a könyv vége nem fedett' % konyv)
        self.assertEqual(sertes, self.KIVETEL)


if __name__ == '__main__':
    unittest.main()
