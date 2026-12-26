"""A `versmegf_javitas` (F117, DT-F117a–e) egységtesztje. Futtatás: python eszkozok/teszt_versmegf_javitas.py

Két rész: (1) szintetikus táblán a felülírás, a pótlás, a rendezés, a halmaz-őr és a bemenet-ellenőrzés;
(2) a repó generált tábláján (a KK4 kimenetén) a javított sorok — egy pótolt fejezet, egy KEZI-pár, a Dán 3:31,
egy D-eltolás, egy D′-szomszéd, egy változatlan sor és egy KEZI + igehely_mt sor, valamint a Jóel F146-sorai
(DT398) — és az idempotencia; (3) F241 (KI23.13): a versszám-javítás értékei, láncpróbája, az üres sorok igazolása, az
összevont versek listája, a napló-őr (pozitív és negatív), a csere-napló visszajátszása és visszavonása; (4) KI23.3:
a zár (üres javítótáblával is védi a 436 sort), a zár előállítója és a KK4 megállása a kanonikus célra. A tesztek a mai
(436 soros) és a kiürített javítótáblával is zöldek.
"""
import hashlib
import os
import re
import shutil
import subprocess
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
sys.path.insert(0, os.path.join(V.ROOT, 'naplok', 'BEOLVASZTAS', 'tobbi'))
import versmegf_zar as Z  # noqa: E402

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
        zar = V.zar_betolt()
        self.assertEqual(len(zar), 436)   # + 64: F241.Z16 (Jób 41, 4Móz 30, Hós 12)
        self.assertEqual(sum(1 for v in zar.values() if v[0] == V.FORRAS), 346)
        self.assertEqual(sum(1 for v in zar.values() if v[0] == V.FORRAS_F146), 90)
        elo = V._naplo_elo(V.NAPLO)
        sorok = {k: '\t'.join(p) for k, p in self.t.items()}
        for k, (forras, h) in zar.items():
            if k not in elo:
                self.assertEqual((self.t[k][4], V.sor_hash(sorok[k])), (forras, h), k)
        jav = V.betolt()                  # a javítótábla vagy üres, vagy pontosan a zárolt 436
        if jav:
            self.assertEqual(sorted(jav), sorted(zar))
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


def ideiglenes(teszt, szoveg):
    f = tempfile.NamedTemporaryFile('w', encoding='utf-8', suffix='.tsv', delete=False, newline='\n')
    f.write(szoveg)
    f.close()
    teszt.addCleanup(os.unlink, f.name)
    return f.name


def olvas_bajt(ut):
    with open(ut, 'rb') as f:
        return f.read()


class Zar(unittest.TestCase):
    """KI23.3: a zár a javítótábla kiürülése után is védi a 436 javítósort (javitas={} = üres javítótábla)."""

    KULCS = 'Hós 14:1'

    @classmethod
    def setUpClass(cls):
        cls.sorok = tabla_sorok()
        cls.zar_sorok = olvas_bajt(V.ZAR).decode('utf-8').split('\n')[:-1]

    def _atir(self, mezok):
        ki = []
        for l in self.sorok:
            p = l.split('\t')
            if p[0] == self.KULCS:
                for mezo, ertek in mezok.items():
                    p[V.FEJ.index(mezo)] = ertek
                l = '\t'.join(p)
            ki.append(l)
        self.assertNotEqual(ki, self.sorok)
        return ki

    def test_ures_javitotabla_betolt(self):
        p = ideiglenes(self, '# teszt\n' + FEJ + '\tproveniencia\n')
        self.assertEqual(V.betolt(p), {})

    def test_ures_javitotabla_pozitiv(self):
        V.naplo_or(self.sorok, javitas={})

    def test_ures_javitotabla_torolt_sor(self):
        with self.assertRaisesRegex(V.HalmazOrHiba, self.KULCS):
            V.naplo_or([l for l in self.sorok if not l.startswith(self.KULCS + '\t')], javitas={})

    def test_ures_javitotabla_atirt_mezo(self):
        for mezo in V.FEJ[1:]:
            with self.subTest(mezo=mezo), self.assertRaisesRegex(V.HalmazOrHiba, self.KULCS):
                V.naplo_or(self._atir({mezo: 'x'}), javitas={})

    def test_zar_hianyzik(self):
        with self.assertRaisesRegex(V.HalmazOrHiba, 'hiányzik'):
            V.naplo_or(self.sorok, javitas={}, zar=os.path.join(tempfile.gettempdir(), 'nincs_ilyen_versmegf_zar.tsv'))

    def test_zar_ures_vagy_hibas(self):
        jo = self.zar_sorok
        fej, adat = jo[:3], jo[3:]
        k, forras, h = adat[0].split('\t')
        esetek = {
            'üres': [],
            'csak fejléc': fej,
            'csonka (435 sor)': jo[:-1],
            'rossz oszlopfej': fej[:2] + ['kulcs\tforras\tsor_hash'] + adat,
            'nincs GENERÁLT': jo[1:],
            'rossz hash': fej + ['\t'.join([k, forras, h[:-1]])] + adat[1:],
            'két oszlop': fej + ['\t'.join([k, h])] + adat[1:],
            'idegen forras': fej + ['\t'.join([k, 'manual', h])] + adat[1:],
            'kettős kulcs': fej + adat[:-1] + adat[:1],
            'belső üres sor': fej + [''] + adat,
        }
        for nev, sorok in esetek.items():
            with self.subTest(nev):
                p = ideiglenes(self, ''.join(s + '\n' for s in sorok))
                with self.assertRaisesRegex(V.HalmazOrHiba, 'zárfájlja'):
                    V.naplo_or(self.sorok, javitas={}, zar=p)

    def test_elo_naplosor_atmegy(self):
        # egy zárolt sort élő csere-naplósor ír (ideiglenes naplóban): ott a (b) pont véd, a zár-hash nem számít
        _alap, naplo = N.naplo_bont(N.olvas(N.NAPLO))
        regi = dict(zip(V.FEJ, next(l for l in self.sorok if l.startswith(self.KULCS + '\t')).split('\t')))
        uj = {'igehely_mt': '14:2', 'forras': V.FORRAS_F241}
        csere = '%s-%05d' % (N.LANC, len(naplo) + 1)
        sorok = []
        for i, (mezo, ertek) in enumerate(uj.items()):
            s = dict(naplo[0], azon='%s-%05d' % (N.LANC, len(naplo) + 1 + i), kulcs='igehely_karoli=' + self.KULCS,
                     mezo=mezo, regi=regi[mezo], uj=ertek, vonatkozik=csere if i else '',
                     fajta='szarmaztatott' if i else 'csere')
            sorok.append(s)
        szoveg = N.olvas(N.NAPLO) + N.naplo_szoveg(None, sorok, fejlec=False)
        elo = ideiglenes(self, szoveg)
        V.naplo_or(self._atir(uj), path=elo, javitas={})
        with self.assertRaisesRegex(V.HalmazOrHiba, self.KULCS):      # a napló értéke nem áll a táblában
            V.naplo_or(self.sorok, path=elo, javitas={})
        vissza = dict(sorok[0], azon='%s-%05d' % (N.LANC, len(naplo) + 3), fajta='visszavonas', vonatkozik=csere)
        halott = ideiglenes(self, szoveg + N.naplo_szoveg(None, [vissza], fejlec=False))
        V.naplo_or(self.sorok, path=halott, javitas={})                 # visszavonás után újra a zár véd
        with self.assertRaisesRegex(V.HalmazOrHiba, self.KULCS):
            V.naplo_or(self._atir(uj), path=halott, javitas={})

    def test_ures_javitotabla_javit_bajtra(self):
        with mock.patch.object(V, 'betolt', return_value={}), mock.patch.object(V, 'naplo_or', wraps=V.naplo_or) as n:
            ki = V.javit(self.sorok, naplo=_csendes)
        n.assert_called_once()
        self.assertEqual(('\n'.join(ki) + '\n').encode('utf-8'), olvas_bajt(V.TABLA))

    def _javitotabla(self):
        """A zárolt 436 sorból visszaépített javítótábla (a valódi kiürítése után is használható)."""
        t = tabla_dict()
        return ideiglenes(self, FEJ + '\tproveniencia\n' + ''.join(
            '\t'.join(t[k]) + '\tscope=teszt\n' for k in V.zar_betolt()))

    def test_zar_eloallito_determinisztikus(self):
        p = self._javitotabla()
        self.assertEqual(Z.general(p).encode('utf-8'), olvas_bajt(V.ZAR))
        self.assertFalse(Z.ir(javitas=p))
        Z.ellenoriz()                                                  # a mai javítótáblával (üressel is)
        Z.ellenoriz(javitas=ideiglenes(self, FEJ + '\tproveniencia\n'))

    def test_zar_eloallito_megall(self):
        ures = ideiglenes(self, FEJ + '\tproveniencia\n')
        with self.assertRaisesRegex(Z.ZarHiba, 'üres'):
            Z.general(ures)
        mas = ideiglenes(self, 'más tartalom\n')
        with self.assertRaisesRegex(Z.ZarHiba, 'nem írom felül'):
            Z.ir(mas, javitas=self._javitotabla())
        self.assertEqual(olvas_bajt(mas), 'más tartalom\n'.encode('utf-8'))
        rontott = olvas_bajt(self._javitotabla()).decode('utf-8').replace('\t14:1\tMT\t', '\t14:2\tKEZI\t', 1)
        with self.assertRaisesRegex(Z.ZarHiba, 'eltér a javítótáblától'):
            Z.general(ideiglenes(self, rontott))


class KK4Kanonikus(unittest.TestCase):
    """KI23.3: a KK4-generátor a kanonikus táblát nem írhatja (ideiglenes fán, folyamatként futtatva)."""

    UZENET = 'KK4: MEGÁLLT'

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.d = os.path.realpath(d.name)
        for resz in (('naplok', 'KAROLI_KK4_tabla_veglegesit.py'), ('konkordancia', 'Karoli_versmegfeleltetes.tsv')):
            os.makedirs(os.path.join(self.d, resz[0]))
            shutil.copy(os.path.join(V.ROOT, *resz), os.path.join(self.d, *resz))
        self.tabla = os.path.join(self.d, 'konkordancia', 'Karoli_versmegfeleltetes.tsv')

    def _futtat(self, kimenet=None, cwd=None):
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8')
        env.pop('KK4_KIMENET', None)
        if kimenet is not None:
            env['KK4_KIMENET'] = kimenet
        return subprocess.run([sys.executable, os.path.join(self.d, 'naplok', 'KAROLI_KK4_tabla_veglegesit.py')],
                              cwd=cwd or self.d, env=env, capture_output=True, encoding='utf-8', timeout=60)

    def test_kanonikus_cel_megall(self):
        elott = hashlib.sha1(olvas_bajt(self.tabla)).hexdigest()
        esetek = {'alapértelmezett': (None, None),
                  'abszolút': (self.tabla, None),
                  'kerülő út': ('../konkordancia/./Karoli_versmegfeleltetes.tsv', os.path.join(self.d, 'naplok'))}
        link = os.path.join(self.d, 'link.tsv')
        try:
            os.symlink(self.tabla, link)
            esetek['jelképes link'] = (link, None)
        except OSError:
            pass                                                       # jogosultság nélküli Windows
        for nev, (kimenet, cwd) in esetek.items():
            with self.subTest(nev):
                r = self._futtat(kimenet, cwd)
                self.assertNotEqual(r.returncode, 0)
                self.assertIn(self.UZENET, r.stderr)
                self.assertNotIn('Traceback', r.stderr)
                self.assertEqual(hashlib.sha1(olvas_bajt(self.tabla)).hexdigest(), elott)

    def test_mas_cel_nem_all_meg(self):
        r = self._futtat(os.path.join(self.d, 'proba.tsv'))
        self.assertNotIn(self.UZENET, r.stderr)
        self.assertIn('KAROLI_KK1b', r.stderr)                          # a lánc elindult (itt nincs bemenete)


class KK4Lanc(unittest.TestCase):
    """KI23.3: a KK4-lánc (más célfájlra) a mai táblát adja bájtra, a héber versszámokkal együtt, üres javítótáblával
    is. Ideiglenes fán, folyamatként futtatva."""

    FAJLOK = ('naplok/KAROLI_KK4_tabla_veglegesit.py', 'naplok/KAROLI_KK1b_kulcstabla_tervezet.tsv',
              'naplok/BEOLVASZTAS/versszam/naplo.tsv', 'naplok/BEOLVASZTAS/versszam/versszam_naplo.py',
              'naplok/BEOLVASZTAS/tobbi/versmegf_zar.tsv', 'eszkozok/versmegf_javitas.py',
              'eszkozok/f91_versmegf_javit.py', 'eszkozok/zsolt_felirat_halmaz.py',
              'konkordancia/Karoli_versmegfeleltetes.tsv', 'konkordancia/Karoli_versmegfeleltetes_javitas.tsv',
              'konkordancia/Karoli_1908.tsv', 'konkordancia/KJV_Strongs_teljes.tsv',
              'konkordancia/LXX_OS/psalms-lxx.tsv')

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.d = d.name
        for rel in self.FAJLOK:
            os.makedirs(os.path.dirname(self._ut(rel)), exist_ok=True)
            shutil.copy(os.path.join(V.ROOT, *rel.split('/')), self._ut(rel))
        self.kimenet = os.path.join(self.d, 'proba.tsv')

    def _ut(self, rel):
        return os.path.join(self.d, *rel.split('/'))

    def _urit(self):
        ut = self._ut('konkordancia/Karoli_versmegfeleltetes_javitas.tsv')
        sorok = olvas_bajt(ut).decode('utf-8').split('\n')
        fej = next(i for i, s in enumerate(sorok) if s.startswith('igehely_karoli\t'))
        with open(ut, 'wb') as f:
            f.write(('\n'.join(sorok[:fej + 1]) + '\n').encode('utf-8'))

    def _futtat(self):
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8', KK4_KIMENET=self.kimenet)
        return subprocess.run([sys.executable, self._ut('naplok/KAROLI_KK4_tabla_veglegesit.py')], cwd=self.d, env=env,
                              capture_output=True, encoding='utf-8', timeout=120)

    def _azonos(self):
        r = self._futtat()
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        self.assertEqual(olvas_bajt(self.kimenet), olvas_bajt(V.TABLA))

    def test_teli_javitotablaval(self):
        self._azonos()

    def test_ures_javitotablaval(self):
        self._urit()
        self._azonos()

    def test_elirt_zarolt_sor_megall(self):
        self._urit()
        ut = self._ut('konkordancia/Karoli_versmegfeleltetes.tsv')
        s = olvas_bajt(ut).decode('utf-8')
        regi = next(l for l in s.split('\n') if l.startswith('Hós 14:1\t'))
        with open(ut, 'wb') as f:
            f.write(s.replace(regi, regi + ' x').encode('utf-8'))
        r = self._futtat()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('KK4: MEGÁLLT', r.stderr)
        self.assertFalse(os.path.exists(self.kimenet))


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
