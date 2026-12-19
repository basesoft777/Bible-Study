#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_gepsor.py -- a gép közös FIFO-sorának (`eszkozok/gepsor.py`) tesztjei. A sor ideiglenes könyvtárban fut (a `~/.pardes/`-hez
nem nyúl).

Futtatás a repó gyökeréből:
    python eszkozok/teszt_gepsor.py
"""

import contextlib
import io
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)

import gepsor  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GEP = gepsor.socket.gethostname()
PLAT = gepsor.platform_jel()


class GepsorTeszt(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix='gepsor_teszt_')
        self.kv = os.path.join(self.tmp, 'gepsor')
        self.uzenetek = []
        self._env = {k: os.environ.pop(k, None) for k in ('GITHUB_ACTIONS', gepsor.TARTVA_VALTOZO, gepsor.ZAR_TARTVA_VALTOZO, gepsor.HELYEK_VALTOZO, gepsor.ROVID_HELYEK_VALTOZO)}

    def tearDown(self):
        for k, v in self._env.items():
            if v is not None:
                os.environ[k] = v
            else:
                os.environ.pop(k, None)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _jegy(self, nev, **adat):
        os.makedirs(self.kv, exist_ok=True)
        alap = {'pid': 4242, 'indulas': 1, 'gep': GEP, 'platform': PLAT, 'leiras': 'más futás', 'ts': time.time(),
                'kezdet': 'most', 'munkakonyvtar': 'x'}
        alap.update(adat)
        with open(os.path.join(self.kv, nev), 'w', encoding='utf-8') as f:
            json.dump(alap, f)
        return nev

    def _sor(self, **kw):
        kw.setdefault('kiir', self.uzenetek.append)
        kw.setdefault('alvas', lambda mp: None)
        kw.setdefault('helyek', 1)
        return gepsor.Sor('teszt', konyvtar=self.kv, **kw)

    # --- alapeset -------------------------------------------------------------------------------------------------------
    def test_ures_sor_azonnal_fut_es_kilepeskor_torli_a_jegyet(self):
        with self._sor() as s:
            self.assertEqual(gepsor.jegyek(self.kv), [s.jegy])
            self.assertEqual(os.environ.get(gepsor.TARTVA_VALTOZO), s.jegy)
        self.assertEqual(gepsor.jegyek(self.kv), [])
        self.assertIsNone(os.environ.get(gepsor.TARTVA_VALTOZO))

    def test_a_jegy_atomi_es_teljes(self):
        s = self._sor()
        nev = s.beall()
        adat = gepsor.jegy_olvas(self.kv, nev)
        self.assertEqual(adat['pid'], os.getpid())
        self.assertEqual(adat['gep'], GEP)
        self.assertEqual(adat['platform'], PLAT)
        self.assertEqual([n for n in os.listdir(self.kv) if n.endswith('.tmp')], [])

    def test_github_es_ujrabelepes_nem_all_sorba(self):
        os.environ['GITHUB_ACTIONS'] = 'true'
        with self._sor() as s:
            self.assertIsNone(s.jegy)
        os.environ.pop('GITHUB_ACTIONS')
        os.environ[gepsor.TARTVA_VALTOZO] = 'kulso'
        with self._sor() as s:
            self.assertIsNone(s.jegy)
        self.assertEqual(gepsor.jegyek(self.kv), [])

    def test_zar_alatt_nem_all_sorba(self):
        """Holtpont-védelem: a helyi ellenőrzés-zár alatt futó folyamat nem áll sorba (különben az E28 a sorra, a sor eleje a zárra várna)."""
        os.environ[gepsor.ZAR_TARTVA_VALTOZO] = 'zar-azon'
        with self._sor() as s:
            self.assertIsNone(s.jegy)
        self.assertEqual(gepsor.jegyek(self.kv), [])
        self.assertTrue(any('holtpont-védelem' in u for u in self.uzenetek), self.uzenetek)

    def test_a_helyi_zar_jelzi_a_tartast(self):
        """A `HelyiZar` a tartás alatt beállítja a `PARDES_ZAR_TARTVA`-t (a gyerekfolyamatok öröklik), kilépéskor törli."""
        import importlib.util
        spec = importlib.util.spec_from_file_location('futtat_zar', os.path.join(ITT, 'ellenorzes', 'futtat.py'))
        sys.path.insert(0, os.path.join(ITT, 'ellenorzes'))
        FT = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(FT)
        self.assertEqual(FT.ZAR_TARTVA_VALTOZO, gepsor.ZAR_TARTVA_VALTOZO)
        with FT.HelyiZar('teszt', ut=os.path.join(self.tmp, 'zar', 'ellenorzes.zar'), kiir=lambda s: None):
            self.assertTrue(os.environ.get(gepsor.ZAR_TARTVA_VALTOZO))
            with self._sor() as s:
                self.assertIsNone(s.jegy)
        self.assertIsNone(os.environ.get(gepsor.ZAR_TARTVA_VALTOZO))

    # --- várakozás, sorrend ---------------------------------------------------------------------------------------------
    def test_elo_elozo_utan_var_es_sorra_kerul(self):
        elo = self._jegy('00000000000000000001_4242_aa.jegy')
        korok = []

        def alvas(_mp):
            korok.append(1)
            if len(korok) == 3:
                os.remove(os.path.join(self.kv, elo))   # az előző végzett

        with self._sor(alvas=alvas, folyamat_fn=lambda pid: (True, 1)) as s:
            self.assertEqual(gepsor.jegyek(self.kv), [s.jegy])
        self.assertEqual(len(korok), 3)
        self.assertTrue(any('2. a gép sorában' in u for u in self.uzenetek), self.uzenetek)
        self.assertTrue(any('sorra került' in u for u in self.uzenetek))

    def test_fifo_a_kesobb_erkezo_nem_elozi_meg(self):
        s1 = self._sor(folyamat_fn=lambda pid: (True, None))
        s1.beall()
        time.sleep(0.01)
        s2 = self._sor(folyamat_fn=lambda pid: (True, None))
        s2.beall()
        self.assertEqual(s1.elottem(), [])
        self.assertEqual([n for n, _ in s2.elottem()], [s1.jegy])

    # --- halott jegy ----------------------------------------------------------------------------------------------------
    def test_halott_pid_jegyet_torli(self):
        self._jegy('00000000000000000001_4242_aa.jegy')
        with self._sor(folyamat_fn=lambda pid: (pid == os.getpid(), None)) as s:
            self.assertEqual(gepsor.jegyek(self.kv), [s.jegy])
        self.assertTrue(any('halott jegy törölve' in u for u in self.uzenetek), self.uzenetek)

    def test_ujrahasznosult_pid_halottnak_szamit(self):
        self._jegy('00000000000000000001_4242_aa.jegy', indulas=111)
        el, ok = gepsor.jegy_el(gepsor.jegy_olvas(self.kv, '00000000000000000001_4242_aa.jegy'),
                                folyamat_fn=lambda pid: (True, 222))
        self.assertFalse(el)
        self.assertIn('újrahasznosult', ok)

    def test_elo_pid_jegyet_soha_nem_torli(self):
        nev = self._jegy('00000000000000000001_4242_aa.jegy', ts=time.time() - 10 * 3600)   # tíz órás, de él
        self.assertFalse(gepsor.halott_torol(self.kv, nev, folyamat_fn=lambda pid: (True, 1)))
        self.assertIn(nev, gepsor.jegyek(self.kv))
        # a váró is csak jelez (FIGYELEM), nem töröl
        korok = []

        def alvas(_mp):
            korok.append(1)
            if len(korok) == 2:
                raise KeyboardInterrupt

        s = self._sor(alvas=alvas, folyamat_fn=lambda pid: (True, 1))
        with self.assertRaises(KeyboardInterrupt):
            s.__enter__()
        self.assertIn(nev, gepsor.jegyek(self.kv))
        self.assertTrue(any('FIGYELEM' in u and 'nem törli' in u for u in self.uzenetek), self.uzenetek)

    def test_torles_elott_ujraolvas(self):
        """A pid ellenőrzése a törlés pillanatában történik: ha az első nézéskor halott, de a törlés előtti újraolvasáskor él
        (pl. a vizsgálat közben más tartalom), nem töröl."""
        nev = self._jegy('00000000000000000001_4242_aa.jegy')
        hivasok = []

        def folyamat_fn(pid):
            hivasok.append(pid)
            return (True, 1)

        self.assertFalse(gepsor.halott_torol(self.kv, nev, folyamat_fn=folyamat_fn))
        self.assertEqual(hivasok, [4242])
        self.assertIn(nev, gepsor.jegyek(self.kv))

    def test_mas_gep_vagy_platform_jegyet_nem_torli(self):
        n1 = self._jegy('00000000000000000001_4242_aa.jegy', gep='masik-gep')
        n2 = self._jegy('00000000000000000002_4242_bb.jegy', platform='nt' if PLAT == 'posix' else 'posix')
        halott = lambda pid: (False, None)  # noqa: E731
        self.assertFalse(gepsor.halott_torol(self.kv, n1, folyamat_fn=halott))
        self.assertFalse(gepsor.halott_torol(self.kv, n2, folyamat_fn=halott))
        self.assertEqual(gepsor.jegyek(self.kv), [n1, n2])

    def test_olvashatatlan_jegyet_nem_torli(self):
        os.makedirs(self.kv, exist_ok=True)
        with open(os.path.join(self.kv, '00000000000000000001_1_aa.jegy'), 'w') as f:
            f.write('{nem json')
        self.assertFalse(gepsor.halott_torol(self.kv, '00000000000000000001_1_aa.jegy', folyamat_fn=lambda pid: (False, None)))

    # --- alacsony elsőbbség (--hatul) ------------------------------------------------------------------------------------
    def test_hatul_ures_sorban_azonnal_fut_es_futas_kozben_rendes_jegy(self):
        with self._sor(hatul=True) as s:
            self.assertTrue(s.jegy.endswith(gepsor.JEGY_UTOTAG))
            self.assertEqual(gepsor.jegyek(self.kv), [s.jegy])
            # aki most áll be, a futó hátsó munka mögött vár
            uj = self._sor(folyamat_fn=lambda pid: (True, None))
            uj.beall()
            self.assertEqual([n for n, _ in uj.elottem()], [s.jegy])
            os.remove(os.path.join(self.kv, uj.jegy))
        self.assertEqual(os.listdir(self.kv), [])

    def test_varakozo_hatsot_a_rendes_atugorja_es_a_regi_kod_nem_latja(self):
        h = self._sor(hatul=True, folyamat_fn=lambda pid: (True, None))
        h.beall()
        self.assertTrue(h.jegy.endswith(gepsor.HATUL_UTOTAG))
        self.assertEqual(gepsor.jegyek(self.kv), [])   # a régi kód csak a .jegy-et listázza: nem vár rá
        time.sleep(0.01)
        r = self._sor(folyamat_fn=lambda pid: (True, None))
        r.beall()
        self.assertEqual(r.elottem(), [])               # a később érkező rendes jegy nem vár a hátsóra
        self.assertEqual([n for n, _ in h.elottem()], [r.jegy])   # a hátsó a mögötte álló rendesre is vár

    def test_hatul_var_amig_rendes_jegy_van_es_utana_indul(self):
        elo = self._jegy('00000000000000000001_4242_aa.jegy')
        korok = []

        def alvas(_mp):
            korok.append(1)
            if len(korok) == 1:
                self._jegy('99999999999999999999_4243_bb.jegy')   # közben valaki beáll (mögé)
            if len(korok) == 2:
                os.remove(os.path.join(self.kv, elo))
            if len(korok) == 4:
                os.remove(os.path.join(self.kv, '99999999999999999999_4243_bb.jegy'))

        with self._sor(hatul=True, alvas=alvas, folyamat_fn=lambda pid: (True, 1)) as s:
            self.assertEqual(gepsor.jegyek(self.kv), [s.jegy])
        self.assertEqual(len(korok), 4)
        self.assertTrue(any('hátul' in u for u in self.uzenetek), self.uzenetek)

    def test_hatul_indulaskor_beallt_rendes_jegyre_visszaall(self):
        h = self._sor(hatul=True, folyamat_fn=lambda pid: (True, None))
        h.beall()
        self._jegy('99999999999999999999_4243_bb.jegy')
        varok = h._hatul_indul()
        self.assertEqual([n for n, _ in varok], ['99999999999999999999_4243_bb.jegy'])
        self.assertTrue(h.jegy.endswith(gepsor.HATUL_UTOTAG))
        self.assertEqual(gepsor.jegyek(self.kv, gepsor.HATUL_UTOTAG), [h.jegy])

    def test_hatsok_egymas_kozt_erkezesi_sorrendben(self):
        h1 = self._sor(hatul=True, folyamat_fn=lambda pid: (True, None))
        h1.beall()
        time.sleep(0.01)
        h2 = self._sor(hatul=True, folyamat_fn=lambda pid: (True, None))
        h2.beall()
        self.assertEqual(h1.elottem(), [])
        self.assertEqual([n for n, _ in h2.elottem()], [h1.jegy])

    def test_halott_hatso_jegy_torlodik(self):
        self._jegy('00000000000000000001_4242_aa.hatul', hatul=True)
        with self._sor(hatul=True, folyamat_fn=lambda pid: (pid == os.getpid(), None)) as s:
            self.assertEqual(gepsor.jegyek(self.kv, gepsor.HATUL_UTOTAG), [])
            self.assertEqual(gepsor.jegyek(self.kv), [s.jegy])

    # --- valódi folyamatok ----------------------------------------------------------------------------------------------
    def test_valodi_folyamat_azonossag(self):
        el, indulas = gepsor.folyamat(os.getpid())
        self.assertTrue(el)
        p = subprocess.Popen([sys.executable, '-c', 'pass'])
        p.wait()
        el2, _ = gepsor.folyamat(p.pid)
        # a halott pid-et a rendszer újra kioszthatja; ha mégis él, más az indulási ideje
        if el2:
            self.assertNotEqual(gepsor.folyamat(p.pid)[1], indulas)
        self.assertFalse(gepsor.folyamat(0)[0])
        self.assertFalse(gepsor.folyamat('x')[0])

    def test_valodi_halott_folyamat_jegye_felszabadul(self):
        kod = ('import sys; sys.path.insert(0, %r); import gepsor; s = gepsor.Sor("halott", konyvtar=%r); s.beall(); '
               'print(s.jegy)') % (ITT, self.kv)
        r = subprocess.run([sys.executable, '-c', kod], capture_output=True, encoding='utf-8')
        halott_jegy = r.stdout.strip()
        self.assertIn(halott_jegy, gepsor.jegyek(self.kv))
        with self._sor(folyamat_fn=gepsor.folyamat) as s:
            self.assertEqual(gepsor.jegyek(self.kv), [s.jegy])

    def test_valodi_folyamatok_sorrendben_futnak(self):
        """Három folyamat egymás után áll be; a futásuk nem fedi át egymást, és az érkezés sorrendjében fut."""
        naplo = os.path.join(self.tmp, 'naplo.txt')
        kod = ('import sys, time; sys.path.insert(0, %r); import gepsor\n'
               'with gepsor.Sor(sys.argv[1], konyvtar=%r, varakozas=0.05):\n'
               '    open(%r, "a").write("be " + sys.argv[1] + "\\n"); time.sleep(0.4)\n'
               '    open(%r, "a").write("ki " + sys.argv[1] + "\\n")\n') % (ITT, self.kv, naplo, naplo)
        procok = []
        for i in range(3):
            env = dict(os.environ)
            env.pop(gepsor.TARTVA_VALTOZO, None)
            env.pop(gepsor.ZAR_TARTVA_VALTOZO, None)
            procok.append(subprocess.Popen([sys.executable, '-c', kod, str(i)], env=env))
            # a következő csak akkor indul, ha az előző jegye már a sorban van
            hatar = time.time() + 20
            while len(gepsor.jegyek(self.kv)) < i + 1 and time.time() < hatar:
                time.sleep(0.02)
        for p in procok:
            self.assertEqual(p.wait(timeout=60), 0)
        with open(naplo) as f:
            sorok = f.read().split()
        self.assertEqual(sorok, ['be', '0', 'ki', '0', 'be', '1', 'ki', '1', 'be', '2', 'ki', '2'])
        self.assertEqual(gepsor.jegyek(self.kv), [])

    # --- várakozási napló (F252) ----------------------------------------------------------------------------------------
    def test_naplo_belep_indul_vege(self):
        elo = self._jegy('00000000000000000001_4242_aa.jegy')
        korok = []

        def alvas(_mp):
            korok.append(1)
            if len(korok) == 2:
                os.remove(os.path.join(self.kv, elo))

        with self._sor(alvas=alvas, folyamat_fn=lambda pid: (True, 1)) as s:
            jegy = s.jegy.rsplit('.', 1)[0]
        sorok = gepsor.naplo_olvas(gepsor.naplo_utvonal(self.kv))
        self.assertEqual([r['esemeny'] for r in sorok], ['belep', 'indul', 'vege'])
        self.assertEqual({r['jegy'] for r in sorok}, {jegy})
        self.assertEqual({r['mod'] for r in sorok}, {'rendes'})
        ossz = gepsor.naplo_osszesit(sorok)[jegy]
        self.assertEqual(ossz['vart_mp'], 4.0)   # két kör, 2 mp-es várakozás
        self.assertIsNotNone(ossz['futott_mp'])
        self.assertEqual(ossz['worktree'], os.getcwd())
        self.assertEqual(os.path.dirname(gepsor.naplo_utvonal(self.kv)), self.tmp)   # a sorkönyvtár mellett, nem benne

    def test_naplo_hatso_jegy_modja(self):
        with self._sor(hatul=True):
            pass
        sorok = gepsor.naplo_olvas(gepsor.naplo_utvonal(self.kv))
        self.assertEqual([(r['esemeny'], r['mod']) for r in sorok], [('belep', 'hatul'), ('indul', 'hatul'), ('vege', 'hatul')])

    def test_naplo_tabulatort_es_sortorest_semlegesit(self):
        gepsor.naplo_ir(self.kv, 'belep', 'j1', 'rendes', 'a\tb\nc')
        sorok = gepsor.naplo_olvas(gepsor.naplo_utvonal(self.kv))
        self.assertEqual(len(sorok), 1)
        self.assertEqual(sorok[0]['leiras'], 'a b c')

    def test_naplo_irasi_hiba_csendes(self):
        def hibas_open(*a, **k):
            raise OSError('írási hiba (teszt)')

        gepsor.open = hibas_open   # a modul `open`-je: a hiba platformtól és jogosultságtól függetlenül kikényszerítve
        try:
            gepsor.naplo_ir(self.kv, 'belep', 'j1', 'rendes', 'x')   # nem dob kivételt
        finally:
            del gepsor.open
        self.assertFalse(os.path.exists(gepsor.naplo_utvonal(self.kv)))

    def test_naplo_masodik_fejlec_nem_adatsor(self):
        ut = gepsor.naplo_utvonal(self.kv)
        gepsor.naplo_ir(self.kv, 'belep', 'j1', 'rendes', 'x')
        with open(ut, 'a', encoding='utf-8', newline='\n') as f:
            f.write('\t'.join(gepsor.NAPLO_FEJ) + '\n')   # egy másik első író fejléce
        gepsor.naplo_ir(self.kv, 'vege', 'j1', 'rendes', 'x', vart=0, futott=1)
        self.assertEqual([r['esemeny'] for r in gepsor.naplo_olvas(ut)], ['belep', 'vege'])

    def test_naplo_parancs(self):
        os.environ[gepsor.KONYVTAR_VALTOZO] = self.tmp
        try:
            self.assertEqual(gepsor.main(['naplo']), 0)
            self.assertEqual(gepsor.main(['futtat', '--', sys.executable, '-c', 'pass']), 0)
            self.assertEqual(gepsor.main(['naplo', '--nap', '1']), 0)
        finally:
            os.environ.pop(gepsor.KONYVTAR_VALTOZO, None)
        self.assertEqual(len(gepsor.naplo_olvas(gepsor.naplo_utvonal(self.kv))), 3)

    def test_futtat_parancs_kilepesi_kodja(self):
        os.environ[gepsor.KONYVTAR_VALTOZO] = self.tmp
        try:
            self.assertEqual(gepsor.main(['futtat', '--leiras', 'x', '--', sys.executable, '-c', 'import sys; sys.exit(3)']), 3)
            self.assertEqual(gepsor.main(['futtat', '--', sys.executable, '-c', 'pass']), 0)
            self.assertEqual(gepsor.main(['futtat']), 2)
            self.assertEqual(gepsor.main(['futtat', '--hatul', '--', sys.executable, '-c', 'import sys; sys.exit(4)']), 4)
            self.assertEqual(gepsor.main(['allapot']), 0)
        finally:
            os.environ.pop(gepsor.KONYVTAR_VALTOZO, None)
        self.assertEqual(gepsor.jegyek(self.kv), [])

    # --- helyek és kizárólagos futás (F254) ------------------------------------------------------------------------------
    def _beall(self, **kw):
        """Beállított (még nem váró) jegy; a sorrend az érkezésé."""
        kw.setdefault('folyamat_fn', lambda pid: (True, None))
        s = self._sor(**kw)
        s.beall()
        time.sleep(0.005)
        return s

    def test_helyek_szama_beallitasbol(self):
        self.assertEqual(gepsor.helyek_szama(self.kv), 1)   # nincs beállítás: 1
        os.makedirs(self.tmp, exist_ok=True)
        ut = os.path.join(self.tmp, gepsor.BEALLITAS_NEV)   # a sorkönyvtár mellett
        with open(ut, 'w', encoding='utf-8') as f:
            json.dump({'helyek': 3}, f)
        self.assertEqual(gepsor.helyek_szama(self.kv), 3)
        for rossz in ('{nem json', '[]', '{"helyek": "x"}', '{"helyek": 0}', '{"helyek": -2}'):
            with open(ut, 'w', encoding='utf-8') as f:
                f.write(rossz)
            self.assertEqual(gepsor.helyek_szama(self.kv), 1, rossz)
        with open(ut, 'w', encoding='utf-8') as f:
            json.dump({'helyek': 3}, f)
        os.environ[gepsor.HELYEK_VALTOZO] = '2'              # a környezeti változó erősebb
        try:
            self.assertEqual(gepsor.helyek_szama(self.kv), 2)
            os.environ[gepsor.HELYEK_VALTOZO] = 'sok'
            self.assertEqual(gepsor.helyek_szama(self.kv), 1)
        finally:
            os.environ.pop(gepsor.HELYEK_VALTOZO, None)
        self.assertEqual(gepsor.Sor('x', konyvtar=self.kv).helyek, 3)   # a Sor ebből veszi

    def test_egy_hely_a_regi_viselkedes(self):
        s1, s2 = self._beall(), self._beall()
        self.assertEqual(s1.elottem(), [])
        self.assertEqual([n for n, _ in s2.elottem()], [s1.jegy])

    def test_harom_hely_harom_rendes_fut_a_negyedik_var(self):
        sorok = [self._beall(helyek=3) for _ in range(4)]
        for s in sorok[:3]:
            self.assertEqual(s.elottem(), [])
        self.assertEqual([n for n, _ in sorok[3].elottem()], [s.jegy for s in sorok[:3]])
        os.remove(os.path.join(self.kv, sorok[1].jegy))   # a második végez: a negyedik a harmadik hely lesz
        self.assertEqual(sorok[3].elottem(), [])

    def test_kizarolagos_mellett_rendes_mehet(self):
        k = self._beall(helyek=3, kizarolagos=True)
        r1, r2 = self._beall(helyek=3), self._beall(helyek=3)
        self.assertEqual(k.elottem(), [])
        self.assertEqual(r1.elottem(), [])
        self.assertEqual(r2.elottem(), [])
        self.assertTrue(gepsor.jegy_olvas(self.kv, k.jegy)['kizarolagos'])
        self.assertFalse(gepsor.jegy_olvas(self.kv, r1.jegy)['kizarolagos'])

    def test_ket_kizarolagos_nem_fut_egyszerre(self):
        k1 = self._beall(helyek=3, kizarolagos=True)
        r = self._beall(helyek=3)
        k2 = self._beall(helyek=3, kizarolagos=True)
        self.assertEqual([n for n, _ in k2.elottem()], [k1.jegy])   # a rendes közte nem akadály, csak a kizárólagos
        os.remove(os.path.join(self.kv, k1.jegy))
        self.assertEqual(k2.elottem(), [])
        self.assertEqual(r.elottem(), [])

    def test_varakozo_kizarolagos_mogott_a_rendes_a_helyek_szerint_megy(self):
        k1 = self._beall(helyek=3, kizarolagos=True)
        k2 = self._beall(helyek=3, kizarolagos=True)   # vár k1-re
        r3 = self._beall(helyek=3)
        r4 = self._beall(helyek=3)
        self.assertEqual(r3.elottem(), [])             # a harmadik hely: mehet a várakozó k2 mellett is
        self.assertEqual([n for n, _ in r4.elottem()], [k1.jegy, k2.jegy, r3.jegy])   # nincs negyedik hely
        os.remove(os.path.join(self.kv, k1.jegy))
        self.assertEqual(k2.elottem(), [])
        self.assertEqual(r4.elottem(), [])

    def test_kizarolagos_egy_hellyel_is_fifo(self):
        k1, k2 = self._beall(kizarolagos=True), self._beall(kizarolagos=True)
        self.assertEqual(k1.elottem(), [])
        self.assertEqual([n for n, _ in k2.elottem()], [k1.jegy])

    def test_hatul_tobb_hellyel_szabad_helyre_indul(self):
        r = self._beall(helyek=3)                       # fut egy rendes
        h = self._beall(helyek=3, hatul=True)
        self.assertEqual(h.elottem(), [])               # van szabad hely, és senki nem vár
        self.assertEqual(h._hatul_indul(), [])
        self.assertTrue(h.jegy.endswith(gepsor.JEGY_UTOTAG))
        self.assertEqual(gepsor.jegyek(self.kv), sorted([r.jegy, h.jegy]))
        uj = self._beall(helyek=3)                      # aki most áll be, mehet a harmadik helyen
        self.assertEqual(uj.elottem(), [])

    def test_hatul_nem_indul_ha_nincs_szabad_hely_vagy_valaki_var(self):
        h = self._beall(helyek=2, hatul=True)
        r1, r2 = self._beall(helyek=2), self._beall(helyek=2)
        self.assertEqual([n for n, _ in h.elottem()], [r1.jegy, r2.jegy])   # tele a két hely
        os.remove(os.path.join(self.kv, r2.jegy))
        self.assertEqual(h.elottem(), [])
        # várakozó kizárólagos: van szabad hely, de valaki vár -> a hátsó nem indul
        k2 = self._beall(helyek=3, kizarolagos=True)
        k3 = self._beall(helyek=3, kizarolagos=True)
        os.remove(os.path.join(self.kv, r1.jegy))
        os.remove(os.path.join(self.kv, h.jegy))   # az első hátsó végzett
        h3 = self._beall(helyek=3, hatul=True)
        self.assertEqual([n for n, _ in h3.elottem()], [k2.jegy, k3.jegy])
        os.remove(os.path.join(self.kv, k3.jegy))
        self.assertEqual(h3.elottem(), [])

    def test_hatul_kizarolagos_nem_indul_kizarolagos_mellett(self):
        k = self._beall(helyek=3, kizarolagos=True)
        h = self._beall(helyek=3, hatul=True, kizarolagos=True)
        self.assertEqual([n for n, _ in h.elottem()], [k.jegy])
        hn = self._beall(helyek=3, hatul=True)           # a nem kizárólagos hátsó mehet a kizárólagos mellett
        os.remove(os.path.join(self.kv, h.jegy))
        self.assertEqual(hn.elottem(), [])

    def test_hatul_indulaskor_helyek_miatt_visszaall(self):
        h = self._beall(helyek=2, hatul=True)
        self._jegy('00000000000000000001_4243_aa.jegy', kizarolagos=False)
        self._jegy('00000000000000000002_4244_bb.jegy', kizarolagos=False)
        self.assertEqual(len(h._hatul_indul()), 2)       # a hátsóval három jegy lenne két helyen
        self.assertTrue(h.jegy.endswith(gepsor.HATUL_UTOTAG))

    def test_regi_kodu_jegy_kizarolagosnak_szamit(self):
        regi = self._jegy('00000000000000000001_4242_aa.jegy')   # nincs `kizarolagos` mező
        self.assertTrue(gepsor._kizarolagos(gepsor.jegy_olvas(self.kv, regi)))
        r = self._beall(helyek=3, folyamat_fn=lambda pid: (True, 1))
        k = self._beall(helyek=3, kizarolagos=True, folyamat_fn=lambda pid: (True, 1))
        self.assertEqual(r.elottem(), [])                       # a rendes mehet a régi jegy mellett (van hely)
        self.assertEqual([n for n, _ in k.elottem()], [regi])   # a kizárólagos a régi futásra vár

    def test_regi_kodu_jegy_a_masodik_helytol_varonak_szamit(self):
        a = self._jegy('00000000000000000001_4242_aa.jegy', kizarolagos=False)
        regi = self._jegy('00000000000000000002_4243_bb.jegy')
        sor = [(n, gepsor.jegy_olvas(self.kv, n)) for n in (a, regi)]
        self.assertEqual(gepsor.varakozok(sor, 3), {regi})
        self.assertEqual(gepsor.varakozok(sor[1:], 3), set())

    def test_holtpont_nincs_regi_es_uj_vegyesen(self):
        """Modell-szimuláció (a valódi `akadalyok`-kal, fájlrendszer és hátsó jegy nélkül; azokat a fenti tesztek fedik). Véletlen érkezések és befejezések régi (csak az első jegyre váró), új rendes és új kizárólagos jegyekkel: minden állapotban
        indulhat valaki (a sor elején álló mindig), soha nem fut több a helyeknél, és két kizárólagos (régi is) nem fut egyszerre."""
        rnd = random.Random(254)
        for helyek in (1, 2, 3, 5):
            for _kor in range(60):
                sor, futok, szam = [], [], 0   # sor: [(név, adat, típus)] érkezési sorrendben; futok: nevek
                for _lepes in range(80):
                    esemeny = rnd.random()
                    if esemeny < 0.45 and szam < 25:
                        tipus = rnd.choice(('regi', 'rendes', 'kizarolagos'))
                        adat = {} if tipus == 'regi' else {'kizarolagos': tipus == 'kizarolagos'}
                        szam += 1
                        sor.append(('%04d' % szam, adat, tipus))
                    elif futok and esemeny < 0.8:
                        n = rnd.choice(futok)
                        futok.remove(n)
                        sor = [x for x in sor if x[0] != n]
                    # aki indulhat, elindul (a kód szabálya)
                    for i, (n, adat, tipus) in enumerate(sor):
                        if n in futok:
                            continue
                        elotte = [(m, a) for m, a, _t in sor[:i]]
                        if tipus == 'regi':
                            indul = i == 0                                   # a régi kód: csak az első jegy fut
                        else:
                            indul = not gepsor.akadalyok(elotte, helyek, adat['kizarolagos'])
                        if indul:
                            futok.append(n)
                    fut_tipusok = {n: t for n, _a, t in sor if n in futok}
                    self.assertLessEqual(len(futok), helyek)
                    self.assertLessEqual(sum(1 for t in fut_tipusok.values() if t != 'rendes'), 1, fut_tipusok)
                    if sor:
                        self.assertIn(sor[0][0], futok)                      # a sor eleje mindig fut: nincs holtpont

    def test_valodi_folyamatok_ket_hellyel_atfedik_egymast(self):
        self._valodi_folyamatok(helyek=2, kizarolagos=False, var_atfedes=True)

    def test_valodi_folyamatok_ket_kizarolagos_nem_fedi_at_egymast(self):
        self._valodi_folyamatok(helyek=2, kizarolagos=True, var_atfedes=False)

    def _valodi_folyamatok(self, helyek, kizarolagos, var_atfedes):
        naplo = os.path.join(self.tmp, 'idok.txt')
        kod = ('import sys, time; sys.path.insert(0, %r); import gepsor\n'
               'with gepsor.Sor(sys.argv[1], konyvtar=%r, varakozas=0.05, kizarolagos=%r):\n'
               '    t0 = time.time(); time.sleep(0.8); t1 = time.time()\n'
               '    open(%r, "a").write("%%s %%f %%f\\n" %% (sys.argv[1], t0, t1))\n') % (ITT, self.kv, kizarolagos, naplo)
        env = dict(os.environ)
        env[gepsor.HELYEK_VALTOZO] = str(helyek)
        for k in (gepsor.TARTVA_VALTOZO, gepsor.ZAR_TARTVA_VALTOZO):
            env.pop(k, None)
        procok = [subprocess.Popen([sys.executable, '-c', kod, str(i)], env=env) for i in range(2)]
        for p in procok:
            self.assertEqual(p.wait(timeout=60), 0)
        with open(naplo) as f:
            idok = sorted((float(m[1]), float(m[2])) for m in (sor.split() for sor in f if sor.strip()))
        self.assertEqual(len(idok), 2)
        atfed = idok[1][0] < idok[0][1]
        self.assertEqual(atfed, var_atfedes, idok)
        self.assertEqual(gepsor.jegyek(self.kv), [])

    def test_futtat_parancs_kizarolagos_kapcsolo(self):
        os.environ[gepsor.KONYVTAR_VALTOZO] = self.tmp
        try:
            kod = ('import sys, os, json; sys.path.insert(0, %r); import gepsor; '
                   'kv = gepsor.sor_konyvtar(); j = os.path.join(kv, os.environ[gepsor.TARTVA_VALTOZO]); '
                   'sys.exit(0 if json.load(open(j))["kizarolagos"] else 5)') % ITT
            self.assertEqual(gepsor.main(['futtat', '--kizarolagos', '--', sys.executable, '-c', kod]), 0)
            self.assertEqual(gepsor.main(['futtat', '--', sys.executable, '-c', kod]), 5)
            self.assertEqual(gepsor.main(['allapot']), 0)
        finally:
            os.environ.pop(gepsor.KONYVTAR_VALTOZO, None)

    def test_kizarolagos_rendes_jegy_alatt_figyelmeztet(self):
        """Újrabelépés: a külső rendes jegy alatt a belső kizárólagos `Sor` inaktív, de FIGYELEM-sort ír (F254)."""
        kulso = self._beall(helyek=3)
        os.environ[gepsor.TARTVA_VALTOZO] = kulso.jegy
        belso = self._sor(kizarolagos=True)
        self.assertFalse(belso.aktiv)
        self.assertTrue(any('FIGYELEM' in u and 'kizárólagos futás rendes jegy alatt' in u for u in self.uzenetek), self.uzenetek)
        os.environ.pop(gepsor.TARTVA_VALTOZO)
        self.uzenetek.clear()
        kulso_k = self._beall(helyek=3, kizarolagos=True)
        os.environ[gepsor.TARTVA_VALTOZO] = kulso_k.jegy
        self._sor(kizarolagos=True)
        self.assertEqual(self.uzenetek, [])

    def test_hatul_akadaly_es_indul_ugyanazt_a_feltetelt_nezi(self):
        """Régi kódú jegy a 2. helyen, 3 hely: a hátsó jegy nem indul (nem ír és nevez vissza 2 mp-enként)."""
        a = self._jegy('00000000000000000002_4242_aa.jegy', kizarolagos=False)
        self._jegy('00000000000000000003_4243_bb.jegy')   # régi kódú: nincs `kizarolagos`
        h = self._beall(helyek=3, hatul=True, folyamat_fn=lambda pid: (True, 1))
        self.assertNotEqual(h.elottem(), [])
        self.assertIn(a, gepsor.jegyek(self.kv))

    def test_allapot_kiirja_a_helyeket_es_a_varakozot(self):
        self._jegy('00000000000000000001_4242_aa.jegy', kizarolagos=True)
        self._jegy('00000000000000000002_4243_bb.jegy', kizarolagos=True)
        os.environ[gepsor.KONYVTAR_VALTOZO] = self.tmp
        os.environ[gepsor.HELYEK_VALTOZO] = '3'
        try:
            import io
            import contextlib
            ki = io.StringIO()
            with contextlib.redirect_stdout(ki):
                gepsor.main(['allapot'])
        finally:
            os.environ.pop(gepsor.KONYVTAR_VALTOZO, None)
            os.environ.pop(gepsor.HELYEK_VALTOZO, None)
        szoveg = ki.getvalue()
        self.assertIn('Helyek száma: 3', szoveg)
        self.assertIn('2. vár', szoveg)
        self.assertIn('[kizárólagos]', szoveg)

    # --- rövid sáv (F217, E2–E39) ---------------------------------------------------------------------------------------
    def test_rovid_helyek_szama_beallitasbol(self):
        self.assertEqual(gepsor.rovid_helyek_szama(self.kv), 0)   # nincs beállítás: a sáv zárva
        os.makedirs(self.tmp, exist_ok=True)
        ut = os.path.join(self.tmp, gepsor.BEALLITAS_NEV)   # a sorkönyvtár mellett
        with open(ut, 'w', encoding='utf-8') as f:
            json.dump({'rovid_helyek': 2}, f)
        self.assertEqual(gepsor.rovid_helyek_szama(self.kv), 2)
        for rossz in ('{nem json', '[]', '{"rovid_helyek": "x"}', '{"rovid_helyek": -2}'):
            with open(ut, 'w', encoding='utf-8') as f:
                f.write(rossz)
            self.assertEqual(gepsor.rovid_helyek_szama(self.kv), 0, rossz)
        with open(ut, 'w', encoding='utf-8') as f:
            json.dump({'rovid_helyek': 2}, f)
        os.environ[gepsor.ROVID_HELYEK_VALTOZO] = '3'        # a környezeti változó erősebb
        try:
            self.assertEqual(gepsor.rovid_helyek_szama(self.kv), 3)
            os.environ[gepsor.ROVID_HELYEK_VALTOZO] = 'sok'
            self.assertEqual(gepsor.rovid_helyek_szama(self.kv), 0)
        finally:
            os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)
        self.assertEqual(gepsor.Sor('x', konyvtar=self.kv).rovid_helyek, 2)   # a Sor ebből veszi

    def test_rovid_jegy_a_kulon_savon_lathatatlan_a_rendes_nek(self):
        os.environ[gepsor.ROVID_HELYEK_VALTOZO] = '1'
        try:
            r = self._sor(rovid=True, folyamat_fn=lambda pid: (True, None))
            r.beall()
            self.assertTrue(r.jegy.endswith(gepsor.ROVID_UTOTAG))
            self.assertTrue(gepsor.jegy_olvas(self.kv, r.jegy).get('rovid'))
            self.assertEqual(r.mod, 'rovid')
            self.assertEqual(gepsor.jegyek(self.kv), [])                       # a rendes nézés nem látja (nem vár rá)
            self.assertEqual(gepsor.jegyek(self.kv, gepsor.ROVID_UTOTAG), [r.jegy])
        finally:
            os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)

    def test_rovid_zart_sav_rendes_jegykent_var(self):
        r = self._sor(rovid=True, folyamat_fn=lambda pid: (True, None))   # alap: 0 rövid hely
        r.beall()
        self.assertFalse(r.rovid)                                        # a rövid sáv zárva: rendes jegyként áll
        self.assertEqual(r.mod, 'rendes')
        self.assertTrue(r.jegy.endswith(gepsor.JEGY_UTOTAG))
        self.assertIn(r.jegy, gepsor.jegyek(self.kv))                    # a rendes nézés látja: rá is vár

    def test_rovid_zart_sav_a_rovidek_kozt_fifo(self):
        r1, r2 = self._beall(rovid=True), self._beall(rovid=True)
        self.assertEqual(r1.elottem(), [])
        self.assertEqual([n for n, _ in r2.elottem()], [r1.jegy])          # a sáv zárva: rendes FIFO, a rövid is egymásra vár

    def test_rovid_nyilt_sav_fifo(self):
        os.environ[gepsor.ROVID_HELYEK_VALTOZO] = '2'
        try:
            r1, r2, r3 = self._beall(rovid=True), self._beall(rovid=True), self._beall(rovid=True)
            self.assertEqual(r1.elottem(), [])
            self.assertEqual(r2.elottem(), [])
            self.assertEqual([n for n, _ in r3.elottem()], [r1.jegy, r2.jegy])   # kettőnél többen: FIFO
            os.remove(os.path.join(self.kv, r1.jegy))
            self.assertEqual(r3.elottem(), [])   # egy már kész: r2 és r3 befér a két rövid helyre
        finally:
            os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)

    def test_rovid_nem_var_a_hosszu_kizarolagosra(self):
        os.environ[gepsor.ROVID_HELYEK_VALTOZO] = '1'
        try:
            k = self._beall(kizarolagos=True)                 # hosszú, kizárólagos fut
            r = self._beall(rovid=True)                       # a rövid a saját sávján mehet mellette
            self.assertEqual([n for n, _ in r.elottem()], [])
            self.assertEqual(k.elottem(), [])                 # a rövid a kizárólagost sem zavarja
        finally:
            os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)

    def test_rovid_sav_nem_ront_a_kizarolagos_vedelmen(self):
        os.environ[gepsor.ROVID_HELYEK_VALTOZO] = '1'
        try:
            k1 = self._beall(helyek=3, kizarolagos=True)
            r = self._beall(helyek=3, rovid=True)
            k2 = self._beall(helyek=3, kizarolagos=True)
            self.assertEqual([n for n, _ in k2.elottem()], [k1.jegy])   # a rövid nem nyit második kizárólagos futást
            os.remove(os.path.join(self.kv, k1.jegy))
            self.assertEqual(k2.elottem(), [])
            self.assertEqual([n for n, _ in r.elottem()], [])
        finally:
            os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)

    def test_rovid_halott_jegyet_torol(self):
        os.environ[gepsor.ROVID_HELYEK_VALTOZO] = '1'
        try:
            self._jegy('00000000000000000001_4242_aa.rovid', rovid=True)
            with self._sor(rovid=True, folyamat_fn=lambda pid: (pid == os.getpid(), None)) as s:
                self.assertEqual(gepsor.jegyek(self.kv, gepsor.ROVID_UTOTAG), [s.jegy])
        finally:
            os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)

    def test_futtat_rovid_kapcsolo(self):
        os.environ[gepsor.KONYVTAR_VALTOZO] = self.tmp
        os.environ[gepsor.ROVID_HELYEK_VALTOZO] = '2'
        try:
            kod = ('import sys, os, json; sys.path.insert(0, %r); import gepsor; '
                   'j = os.environ[gepsor.TARTVA_VALTOZO]; '
                   'd = json.load(open(os.path.join(gepsor.sor_konyvtar(), j))); '
                   'sys.exit(0 if j.endswith(gepsor.ROVID_UTOTAG) and d.get("rovid") and not d.get("kizarolagos") else 5)') % ITT
            self.assertEqual(gepsor.main(['futtat', '--rovid', '--', sys.executable, '-c', kod]), 0)
        finally:
            os.environ.pop(gepsor.KONYVTAR_VALTOZO, None)
            os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)

    def test_allapot_a_rovid_savot_is_mutatja(self):
        os.environ[gepsor.ROVID_HELYEK_VALTOZO] = '1'
        os.environ[gepsor.KONYVTAR_VALTOZO] = self.tmp
        try:
            rendes = self._jegy('00000000000000000001_4242_aa.jegy')
            r1 = self._jegy('00000000000000000002_4242_bb.rovid', rovid=True)
            r2 = self._jegy('00000000000000000003_4242_cc.rovid', rovid=True)
            nevek = [n for n, _a, _el, _ok in gepsor.allapot(self.kv, folyamat_fn=lambda pid: (True, None))]
            self.assertEqual(nevek, [rendes, r1, r2])                    # a rövid jegy is látszik
            elok = [(r1, {}), (r2, {})]
            self.assertEqual(gepsor.rovid_varakozok(elok, 1), {r2})       # egy rövid hely: a második vár
            self.assertEqual(gepsor.rovid_varakozok(elok, 2), set())
            self.assertEqual(gepsor.rovid_varakozok(elok, 0), {r2})       # zárt sáv: az első futónak számít
            ki = io.StringIO()
            with contextlib.redirect_stdout(ki):
                self.assertEqual(gepsor.main(['allapot']), 0)
            self.assertIn('rövid helyek: 1', ki.getvalue())
            self.assertEqual(sum(1 for sor in ki.getvalue().splitlines() if sor.startswith('r')), 2)
        finally:
            os.environ.pop(gepsor.KONYVTAR_VALTOZO, None)
            os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)

    def test_rovid_nem_ejti_el_a_kizarolagost_es_a_hatsot(self):
        os.environ[gepsor.ROVID_HELYEK_VALTOZO] = '2'
        try:
            k = self._sor(rovid=True, kizarolagos=True, folyamat_fn=lambda pid: (True, None))
            self.assertFalse(k.rovid)
            self.assertTrue(k.kizarolagos)                     # a lapgen-osztályú futás soha nem kerül a rövid sávba
            k.beall()
            self.assertTrue(k.jegy.endswith(gepsor.JEGY_UTOTAG))
            h = self._sor(rovid=True, hatul=True, folyamat_fn=lambda pid: (True, None))
            self.assertFalse(h.rovid)
            self.assertTrue(h.hatul)
            self.assertEqual(gepsor.main(['futtat', '--rovid', '--kizarolagos', '--', sys.executable, '-c', 'pass']), 2)
            self.assertEqual(gepsor.main(['futtat', '--rovid', '--hatul', '--', sys.executable, '-c', 'pass']), 2)
        finally:
            os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)

    def test_rovid_jegy_alatt_a_kizarolagos_futas_sorba_all(self):
        os.environ[gepsor.TARTVA_VALTOZO] = '00000000000000000001_1_aa.rovid'
        try:
            belso = self._sor(kizarolagos=True)
            self.assertTrue(belso.aktiv)                       # nem bújhat a rövid jegy mögé
            os.environ[gepsor.TARTVA_VALTOZO] = '00000000000000000001_1_aa.jegy'
            self.assertFalse(self._sor(kizarolagos=True).aktiv)   # rendes külső jegy alatt a régi viselkedés (újrabelépés)
        finally:
            os.environ.pop(gepsor.TARTVA_VALTOZO, None)

    def test_rovid_varakozo_a_jegy_sajat_helyszamaval(self):
        r1 = ('00000000000000000001_1_aa.rovid', {'rovid_helyek': 2})
        r2 = ('00000000000000000002_2_bb.rovid', {'rovid_helyek': 2})
        r3 = ('00000000000000000003_3_cc.rovid', {'rovid_helyek': 2})
        self.assertEqual(gepsor.rovid_varakozok([r1, r2, r3], 0), {r3[0]})   # a hívó 0-ja nem minősíti várónak a 2. futót
        self.assertEqual(gepsor.rovid_varakozok([r1, r2], 1), set())
        regi = [('00000000000000000001_1_aa.rovid', {}), ('00000000000000000002_2_bb.rovid', {})]
        self.assertEqual(gepsor.rovid_varakozok(regi, 1), {'00000000000000000002_2_bb.rovid'})   # mező nélkül: a hívóé
        os.environ[gepsor.ROVID_HELYEK_VALTOZO] = '3'
        try:
            r = self._sor(rovid=True, folyamat_fn=lambda pid: (True, None))
            r.beall()
            self.assertEqual(gepsor.jegy_olvas(self.kv, r.jegy).get('rovid_helyek'), 3)
        finally:
            os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)

    def test_allapot_besorolja_a_rovid_futot_es_varot(self):
        os.environ[gepsor.ROVID_HELYEK_VALTOZO] = '1'
        os.environ[gepsor.KONYVTAR_VALTOZO] = self.tmp
        try:
            self._jegy('00000000000000000002_4242_bb.rovid', rovid=True, rovid_helyek=1, pid=os.getpid(), indulas=None)
            self._jegy('00000000000000000003_4242_cc.rovid', rovid=True, rovid_helyek=1, pid=os.getpid(), indulas=None)
            ki = io.StringIO()
            with contextlib.redirect_stdout(ki):
                gepsor.main(['allapot'])
            sorok = [x for x in ki.getvalue().splitlines() if x.startswith('r')]
            self.assertEqual(len(sorok), 2)
            self.assertTrue(sorok[0].startswith('r. fut') and sorok[1].startswith('r2. vár'), sorok)
        finally:
            os.environ.pop(gepsor.KONYVTAR_VALTOZO, None)
            os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)


class LeszedTeszt(unittest.TestCase):
    """`gepsor.py leszed` (F265): a session a saját repója várakozó (kérésre futó) jegyeit leveszi; idegenhez nem nyúl."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix='gepsor_leszed_')
        self.kv = os.path.join(self.tmp, 'gepsor')
        self.saj = os.path.join(self.tmp, 'sajat_worktree')
        self.idegen = os.path.join(self.tmp, 'idegen_worktree')
        os.makedirs(self.kv)
        os.makedirs(os.path.join(self.saj, 'eszkozok'))
        self.leallitott = []
        self._env = {k: os.environ.pop(k, None) for k in (gepsor.HELYEK_VALTOZO,)}

    def tearDown(self):
        for k, v in self._env.items():
            if v is not None:
                os.environ[k] = v
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _jegy(self, nev, mk, pid=4242, **adat):
        alap = {'pid': pid, 'indulas': 1, 'gep': GEP, 'platform': PLAT, 'leiras': 'futás', 'ts': time.time(),
                'kezdet': 'most', 'munkakonyvtar': mk, 'kizarolagos': True, 'hatul': False}
        alap.update(adat)
        with open(os.path.join(self.kv, nev), 'w', encoding='utf-8') as f:
            json.dump(alap, f)
        return nev

    def _leszed(self, **kw):
        kw.setdefault('folyamat_fn', lambda pid: (True, 1))
        kw.setdefault('megol', lambda pid: self.leallitott.append(pid) or True)
        kw.setdefault('kiir', None)
        return dict(gepsor.leszed(konyvtar=self.kv, gyoker=self.saj, **kw))

    def test_a_sajat_varakozo_jegy_le_a_futo_es_az_idegen_marad(self):
        fut = self._jegy('00000000000000000001_1_aa.jegy', self.idegen, pid=11)
        sajat_vár = self._jegy('00000000000000000002_2_bb.jegy', self.saj, pid=22)
        idegen_vár = self._jegy('00000000000000000003_3_cc.jegy', self.idegen, pid=33)
        ki = self._leszed()
        self.assertIn('levéve', ki[sajat_vár])
        self.assertEqual(gepsor.jegyek(self.kv), [fut, idegen_vár])
        self.assertEqual(self.leallitott, [])

    def test_a_sajat_futo_csak_futoval_all_le_idegen_futo_soha(self):
        sajat_fut = self._jegy('00000000000000000001_1_aa.jegy', self.saj, pid=11)
        ki = self._leszed()
        self.assertIn('kihagyva', ki[sajat_fut])
        self.assertEqual(gepsor.jegyek(self.kv), [sajat_fut])
        ki = self._leszed(futo=True)
        self.assertIn('leállítva', ki[sajat_fut])
        self.assertEqual(self.leallitott, [11])
        self.assertEqual(gepsor.jegyek(self.kv), [])
        idegen_fut = self._jegy('00000000000000000002_2_bb.jegy', self.idegen, pid=22)
        self.assertEqual(self._leszed(futo=True), {})
        self.assertEqual(self.leallitott, [11])
        self.assertEqual(gepsor.jegyek(self.kv), [idegen_fut])

    def test_ujrahasznosult_pid_futojat_nem_allitja_le(self):
        nev = self._jegy('00000000000000000001_1_aa.jegy', self.saj, pid=11, indulas=111)
        ki = self._leszed(futo=True, folyamat_fn=lambda pid: (True, 222))
        self.assertTrue(nev not in ki or 'kihagyva' in ki[nev] or 'halott' in ki[nev])
        self.assertEqual(self.leallitott, [])

    def test_a_fo_klon_alatti_idegen_worktree_jegye_marad(self):
        """A VPS-en a worktree-k a fő klón alatt állnak: a fő klónból futtatott `leszed` nem veheti le az ő jegyüket."""
        os.makedirs(os.path.join(self.saj, '.claude', 'worktrees', 'masik'))
        with open(os.path.join(self.saj, '.claude', 'worktrees', 'masik', '.git'), 'w') as f:
            f.write('gitdir: x')
        self._jegy('00000000000000000001_1_aa.jegy', self.idegen, pid=11)
        alatta = self._jegy('00000000000000000002_2_bb.jegy', os.path.join(self.saj, '.claude', 'worktrees', 'masik'), pid=22)
        sajat_alk = self._jegy('00000000000000000003_3_cc.jegy', os.path.join(self.saj, 'eszkozok'), pid=33)
        ki = self._leszed()
        self.assertNotIn(alatta, ki)
        self.assertIn('levéve', ki[sajat_alk])
        self.assertIn(alatta, gepsor.jegyek(self.kv))

    def test_futo_nem_ismert_indulasi_idovel_nem_all_le(self):
        nev = self._jegy('00000000000000000001_1_aa.jegy', self.saj, pid=11, indulas=None)
        ki = self._leszed(futo=True, folyamat_fn=lambda pid: (True, None))
        self.assertIn('kihagyva', ki[nev])
        self.assertEqual(self.leallitott, [])
        self.assertEqual(gepsor.jegyek(self.kv), [nev])

    def test_rovid_varakozo_le_a_futo_rovid_marad(self):
        os.environ[gepsor.ROVID_HELYEK_VALTOZO] = '1'
        try:
            r_fut = self._jegy('00000000000000000001_1_aa.rovid', self.saj, pid=11, rovid=True, kizarolagos=False)
            r_var = self._jegy('00000000000000000002_2_bb.rovid', self.saj, pid=22, rovid=True, kizarolagos=False)
            ki = self._leszed()
            self.assertIn('kihagyva: fut', ki[r_fut])
            self.assertIn('levéve', ki[r_var])
            self.assertEqual(gepsor.jegyek(self.kv, gepsor.ROVID_UTOTAG), [r_fut])
            self.assertEqual(self.leallitott, [])
        finally:
            os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)

    def test_rovid_futo_leallitasa_rovid_modkent_naplozva(self):
        r = self._jegy('00000000000000000001_1_aa.rovid', self.saj, pid=11, rovid=True, kizarolagos=False, rovid_helyek=1)
        ki = self._leszed(futo=True)
        self.assertIn('leállítva', ki[r])
        sorok = gepsor.naplo_olvas(gepsor.naplo_utvonal(self.kv))
        self.assertEqual([x['mod'] for x in sorok], ['rovid'])

    def test_rovid_futo_masik_helyszammal_sem_torlodik(self):
        # a futók 2 hellyel indultak, a leszed hívója változó nélkül (0) fut: a 2. futó nem minősül várónak
        os.environ.pop(gepsor.ROVID_HELYEK_VALTOZO, None)
        r1 = self._jegy('00000000000000000001_1_aa.rovid', self.saj, pid=11, rovid=True, kizarolagos=False, rovid_helyek=2)
        r2 = self._jegy('00000000000000000002_2_bb.rovid', self.saj, pid=22, rovid=True, kizarolagos=False, rovid_helyek=2)
        ki = self._leszed()
        self.assertIn('kihagyva: fut', ki[r1])
        self.assertIn('kihagyva: fut', ki[r2])
        self.assertEqual(gepsor.jegyek(self.kv, gepsor.ROVID_UTOTAG), [r1, r2])

    def test_mas_gep_jegye_es_a_sajat_folyamat_jegye_marad(self):
        mas = self._jegy('00000000000000000001_1_aa.jegy', self.saj, pid=11, gep='masik-gep')
        en = self._jegy('00000000000000000002_%d_bb.jegy' % os.getpid(), self.saj, pid=os.getpid())
        ki = self._leszed(futo=True)
        self.assertIn('kihagyva', ki[mas])
        self.assertIn('kihagyva', ki[en])
        self.assertEqual(gepsor.jegyek(self.kv), [mas, en])
        self.assertEqual(self.leallitott, [])

    def test_halott_sajat_jegy_torlodik_es_a_szaraz_futas_nem_valtoztat(self):
        halott = self._jegy('00000000000000000001_1_aa.jegy', self.saj, pid=11)
        ki = self._leszed(szaraz=True, folyamat_fn=lambda pid: (False, None))
        self.assertIn('törölné', ki[halott])
        self.assertEqual(gepsor.jegyek(self.kv), [halott])
        ki = self._leszed(folyamat_fn=lambda pid: (False, None))
        self.assertIn('törölve', ki[halott])
        self.assertEqual(gepsor.jegyek(self.kv), [])

    def test_naplozza_a_levetelt(self):
        self._jegy('00000000000000000001_1_aa.jegy', self.idegen, pid=11)
        self._jegy('00000000000000000002_2_bb.jegy', self.saj, pid=22)
        self._leszed()
        sorok = gepsor.naplo_olvas(gepsor.naplo_utvonal(self.kv))
        self.assertEqual([s['esemeny'] for s in sorok], ['vege'])


class ElavultTeszt(unittest.TestCase):
    """Az elavult várakozó jegyek kiesése (újabb `futtat` jegy ugyanarra a célra); ál-jegyekkel."""
    setUp, tearDown, _jegy, _sor = GepsorTeszt.setUp, GepsorTeszt.tearDown, GepsorTeszt._jegy, GepsorTeszt._sor

    def _futtat_sor(self, **kw):
        kw.setdefault('futtat', True)
        return self._sor(**kw)

    def test_uj_futtat_jegy_kivaltja_a_regi_varakozot(self):
        self._jegy('00000000000000000001_1_aa.jegy', pid=os.getpid(), indulas=None, kizarolagos=True, futtat=True,
                   munkakonyvtar='W1', ag='claude/x')            # az élő "futó" (a teszt folyamata)
        self._jegy('00000000000000000002_2_bb.jegy', pid=os.getpid(), indulas=None, kizarolagos=False, futtat=True,
                   munkakonyvtar='W1', ag='claude/x')            # a régi várakozó
        self._jegy('00000000000000000003_3_cc.jegy', pid=os.getpid(), indulas=None, kizarolagos=False, futtat=True,
                   munkakonyvtar='W1', ag='claude/x')            # az új jegy
        s = self._futtat_sor(ag='claude/x')
        s.jegy = '00000000000000000002_2_bb.jegy'
        s._naplo_jegy = '00000000000000000002_2_bb'
        self.assertEqual(s._valtja(), '00000000000000000003_3_cc')
        with self.assertRaises(gepsor.Elavult) as cm:
            s._elavult_kilep(s._valtja())
        self.assertIn('elavult, kiváltotta: 00000000000000000003_3_cc', str(cm.exception))
        self.assertNotIn('00000000000000000002_2_bb.jegy', gepsor.jegyek(self.kv))
        naplo = gepsor.naplo_olvas(gepsor.naplo_utvonal(self.kv))
        self.assertEqual([(n['esemeny'], n['leiras']) for n in naplo], [('elavult', 'elavult, kiváltotta: 00000000000000000003_3_cc')])
        self.assertTrue(any('elavult, kiváltotta' in u for u in self.uzenetek))

    def test_varakozo_belepes_kozben_kilep_elavult_kivetellel(self):
        self._jegy('00000000000000000001_1_aa.jegy', pid=os.getpid(), indulas=None, kizarolagos=True, futtat=True, munkakonyvtar='W1')
        ujak = []

        def alvas(mp):                     # a várakozás alatt új jegy érkezik ugyanarra a munkakönyvtárra
            if not ujak:
                ujak.append(self._jegy('99999999999999999999_9_zz.jegy', pid=os.getpid(), indulas=None, kizarolagos=False,
                                       futtat=True, munkakonyvtar=os.getcwd()))
        s = self._futtat_sor(alvas=alvas, kizarolagos=True)
        self._jegy('00000000000000000001_1_aa.jegy', pid=os.getpid(), indulas=None, kizarolagos=True, futtat=True,
                   munkakonyvtar='W1')
        with self.assertRaises(gepsor.Elavult):
            with s:
                self.fail('a kiváltott jegy nem futhat')
        self.assertEqual(gepsor.jegyek(self.kv), ['00000000000000000001_1_aa.jegy', '99999999999999999999_9_zz.jegy'])

    def test_uj_rovid_jegy_kivaltja_a_regi_varakozot(self):
        self._jegy('00000000000000000002_2_bb.rovid', pid=os.getpid(), indulas=None, futtat=True, rovid=True,
                   munkakonyvtar='W1', ag='claude/x')
        self._jegy('00000000000000000003_3_cc.rovid', pid=os.getpid(), indulas=None, futtat=True, rovid=True,
                   munkakonyvtar='W1', ag='claude/x')
        s = self._futtat_sor(ag='claude/x')
        s.jegy = '00000000000000000002_2_bb.rovid'
        self.assertEqual(s._valtja(), '00000000000000000003_3_cc')

    def test_masik_munkakonyvtar_es_masik_ag_nem_valt(self):
        self._jegy('00000000000000000001_1_aa.jegy', pid=os.getpid(), indulas=None, futtat=True, munkakonyvtar='W1', ag='a')
        self._jegy('00000000000000000003_3_cc.jegy', pid=os.getpid(), indulas=None, futtat=True, munkakonyvtar='W2', ag='b')
        s = self._futtat_sor(ag='a')
        s.jegy = '00000000000000000001_1_aa.jegy'
        self.assertIsNone(s._valtja())

    def test_azonos_ag_masik_munkakonyvtarral_is_valt(self):
        self._jegy('00000000000000000001_1_aa.jegy', pid=os.getpid(), indulas=None, futtat=True, munkakonyvtar='W1', ag='a')
        self._jegy('00000000000000000003_3_cc.jegy', pid=os.getpid(), indulas=None, futtat=True, munkakonyvtar='W2', ag='a')
        s = self._futtat_sor(ag='a')
        s.jegy = '00000000000000000001_1_aa.jegy'
        self.assertEqual(s._valtja(), '00000000000000000003_3_cc')

    def test_nem_valt_es_nem_futtat_jegy_erintetlen(self):
        self._jegy('00000000000000000001_1_aa.jegy', pid=os.getpid(), indulas=None, futtat=True, nem_valt=True, munkakonyvtar='W1')
        self._jegy('00000000000000000003_3_cc.jegy', pid=os.getpid(), indulas=None, futtat=True, munkakonyvtar='W1')
        s = self._futtat_sor(nem_valt=True)         # a régi viselkedés kapcsolóval
        s.jegy = '00000000000000000001_1_aa.jegy'
        self.assertIsNone(s._valtja())
        # az újabb jegy nem `futtat` (kódból belépő Sor), vagy maga `nem_valt`: nem vált ki
        self._jegy('00000000000000000003_3_cc.jegy', pid=os.getpid(), indulas=None, munkakonyvtar='W1')
        s2 = self._futtat_sor()
        s2.jegy = '00000000000000000001_1_aa.jegy'
        self.assertIsNone(s2._valtja())
        self._jegy('00000000000000000003_3_cc.jegy', pid=os.getpid(), indulas=None, futtat=True, nem_valt=True, munkakonyvtar='W1')
        self.assertIsNone(s2._valtja())

    def test_halott_ujabb_jegy_nem_valt(self):
        self._jegy('00000000000000000001_1_aa.jegy', pid=os.getpid(), indulas=None, futtat=True, munkakonyvtar='W1')
        self._jegy('00000000000000000003_3_cc.jegy', pid=4242, indulas=1, futtat=True, munkakonyvtar='W1')
        s = self._futtat_sor(folyamat_fn=lambda pid: (pid == os.getpid(), None))
        s.jegy = '00000000000000000001_1_aa.jegy'
        self.assertIsNone(s._valtja())

    def test_futo_elavult_jegyet_nem_allitja_le_csak_jelez(self):
        self._jegy('00000000000000000001_1_aa.jegy', pid=os.getpid(), indulas=None, kizarolagos=False, futtat=True,
                   munkakonyvtar=os.getcwd(), leiras='régi futás')
        with self._futtat_sor(ag='', helyek=2) as s:
            self.assertTrue(any('elavult FUTÓ jegy' in u and 'régi futás' in u for u in self.uzenetek), self.uzenetek)
            self.assertIn('00000000000000000001_1_aa.jegy', gepsor.jegyek(self.kv))   # a régi jegy érintetlen

    def test_futo_elavult_rovid_jegyrol_is_jelez(self):
        self._jegy('00000000000000000001_1_aa.rovid', pid=os.getpid(), indulas=None, kizarolagos=False, futtat=True,
                   rovid=True, rovid_helyek=1, munkakonyvtar=os.getcwd(), leiras='régi rövid futás')
        with self._futtat_sor(ag='', helyek=2) as s:
            self.assertTrue(any('elavult FUTÓ jegy' in u and 'régi rövid futás' in u for u in self.uzenetek), self.uzenetek)
            self.assertIn('00000000000000000001_1_aa.rovid', gepsor.jegyek(self.kv, gepsor.ROVID_UTOTAG))   # érintetlen

    def test_futtat_kilepesi_kod_elavultnal_3(self):
        self.assertEqual(gepsor.ELAVULT_KOD, 3)
        env = dict(os.environ, PARDES_ZAR_KONYVTAR=self.tmp)
        env.pop('GITHUB_ACTIONS', None)
        env.pop(gepsor.TARTVA_VALTOZO, None)
        env.pop(gepsor.ZAR_TARTVA_VALTOZO, None)
        sor_kv = os.path.join(self.tmp, 'gepsor')
        os.makedirs(sor_kv, exist_ok=True)
        with open(os.path.join(sor_kv, '00000000000000000001_1_aa.jegy'), 'w', encoding='utf-8') as f:
            json.dump({'pid': os.getpid(), 'indulas': None, 'gep': GEP, 'platform': PLAT, 'leiras': 'foglalt', 'ts': time.time(),
                       'munkakonyvtar': 'x', 'kizarolagos': True}, f)
        p = subprocess.Popen([sys.executable, os.path.join(ITT, 'gepsor.py'), 'futtat', '--leiras', 'régi', '--', sys.executable, '-c', 'pass'],
                             env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=self.tmp)
        deadline = time.time() + 30
        while time.time() < deadline and len(gepsor.jegyek(sor_kv)) < 2:
            time.sleep(0.2)
        with open(os.path.join(sor_kv, '99999999999999999999_9_zz.jegy'), 'w', encoding='utf-8') as f:
            json.dump({'pid': os.getpid(), 'indulas': None, 'gep': GEP, 'platform': PLAT, 'leiras': 'új', 'ts': time.time(),
                       'munkakonyvtar': os.path.realpath(self.tmp), 'kizarolagos': False, 'futtat': True}, f)
        try:
            p.communicate(timeout=30)
            kod = p.returncode
        finally:
            if p.poll() is None:
                p.kill()
                p.communicate()
        self.assertEqual(kod, 3)


class FejKotesTeszt(unittest.TestCase):
    """A jegy a munkakönyvtár HEAD-jéhez kötődik (DT-F296); a HEAD-et a `fej_fn` adja (ál-fej), egy teszt valódi git-tel."""
    setUp, tearDown, _jegy, _sor = GepsorTeszt.setUp, GepsorTeszt.tearDown, GepsorTeszt._jegy, GepsorTeszt._sor

    def _foglalt(self):
        self._jegy('00000000000000000001_1_aa.jegy', pid=os.getpid(), indulas=None, kizarolagos=True, futtat=True, munkakonyvtar='W1')

    def test_a_jegy_rogziti_a_fejet(self):
        with self._sor(futtat=True, ag='', fej_fn=lambda k: 'a' * 40) as s:
            self.assertEqual(gepsor.jegy_olvas(self.kv, s.jegy)['fej'], 'a' * 40)

    def test_a_sor_is_kot_es_a_kapcsolo_oldja(self):
        with self._sor(fej_fn=lambda k: 'a' * 40) as s:          # kódból belépő Sor (kapu, lapgen-futtató): kötött
            self.assertEqual(gepsor.jegy_olvas(self.kv, s.jegy)['fej'], 'a' * 40)
        with self._sor(fej_kotes=False, fej_fn=lambda k: 'a' * 40) as s:
            self.assertEqual(gepsor.jegy_olvas(self.kv, s.jegy)['fej'], '')
        os.environ[gepsor.FEJ_KOTES_NELKUL_VALTOZO] = '1'
        try:
            with self._sor(fej_fn=lambda k: 'a' * 40) as s:
                self.assertEqual(gepsor.jegy_olvas(self.kv, s.jegy)['fej'], '')
        finally:
            os.environ.pop(gepsor.FEJ_KOTES_NELKUL_VALTOZO, None)

    def test_sor_elmozdult_fejjel_elavultfej_kivetel(self):
        self._foglalt()
        fej = ['a' * 40]

        def alvas(mp):
            fej[0] = 'b' * 40
        with self.assertRaises(gepsor.ElavultFej):
            with self._sor(kizarolagos=True, alvas=alvas, fej_fn=lambda k: fej[0]):
                self.fail('nem futhat')

    def test_a_hivato_fejet_ad_a_sorba_allas_elotti_elmozdulas_is_kiesik(self):
        self._foglalt()          # a hívó még a régi fejet olvasta; a sorba álláskor a HEAD már más
        with self.assertRaises(gepsor.ElavultFej):
            with self._sor(kizarolagos=True, fej='a' * 40, fej_fn=lambda k: 'b' * 40):
                self.fail('nem futhat')

    def test_ures_git_olvasas_a_ciklusban_nem_itel(self):
        self._foglalt()
        hivas = []

        def fej(k):
            hivas.append(1)
            return 'a' * 40 if len(hivas) == 1 else ''       # a beálláskor olvasható, utána hibás olvasás
        n = []

        def alvas(mp):
            n.append(1)
            os.remove(os.path.join(self.kv, '00000000000000000001_1_aa.jegy'))
        with self._sor(kizarolagos=True, alvas=alvas, fej_fn=fej):
            pass
        self.assertEqual(len(n), 1)

    def test_elmozdult_fej_varakozas_kozben_kilep_es_torli_a_jegyet(self):
        self._foglalt()
        fej = ['a' * 40]
        alvasok = []

        def alvas(mp):                      # a várakozás alatt a fej elmozdul
            alvasok.append(mp)
            fej[0] = 'b' * 40
        uzenetek = self.uzenetek
        s = self._sor(futtat=True, ag='', kizarolagos=True, alvas=alvas, fej_fn=lambda k: fej[0])
        with self.assertRaises(gepsor.ElavultFej) as cm:
            with s:
                self.fail('az elavult fejű jegy nem futhat')
        self.assertIn('ELAVULT FEJ: ' + 'a' * 9 + ' → ' + 'b' * 9 + '; add be újra a végleges fejen', str(cm.exception))
        self.assertEqual(gepsor.jegyek(self.kv), ['00000000000000000001_1_aa.jegy'])
        naplo = gepsor.naplo_olvas(gepsor.naplo_utvonal(self.kv))
        self.assertEqual([n['esemeny'] for n in naplo], ['belep', 'elavult'])
        self.assertTrue(any('ELAVULT FEJ' in u for u in uzenetek))
        self.assertIsInstance(gepsor.ElavultFej('x'), gepsor.Elavult)

    def test_valtozatlan_fej_nem_akadalyoz(self):
        self._foglalt()
        n = []

        def alvas(mp):
            n.append(1)
            if len(n) == 2:
                os.remove(os.path.join(self.kv, '00000000000000000001_1_aa.jegy'))
        with self._sor(futtat=True, ag='', kizarolagos=True, alvas=alvas, fej_fn=lambda k: 'a' * 40):
            pass
        self.assertEqual(len(n), 2)

    def test_fej_kotes_nelkul_az_elmozdult_fej_nem_szamit(self):
        self._foglalt()
        fej = ['a' * 40]
        n = []

        def alvas(mp):
            n.append(1)
            fej[0] = 'b' * 40
            os.remove(os.path.join(self.kv, '00000000000000000001_1_aa.jegy'))
        with self._sor(futtat=True, ag='', kizarolagos=True, alvas=alvas, fej_kotes=False, fej_fn=lambda k: fej[0]):
            pass

    def test_fej_elavult_fuggveny(self):
        mk = self.tmp
        self.assertIsNone(gepsor._fej_elavult({'fej': 'a', 'munkakonyvtar': mk}, lambda k: 'a'))
        self.assertEqual(gepsor._fej_elavult({'fej': 'a', 'munkakonyvtar': mk}, lambda k: 'b'), ('a', 'b'))
        self.assertIsNone(gepsor._fej_elavult({'fej': 'a', 'munkakonyvtar': mk}, lambda k: ''))        # nem olvasható: nem ítél
        self.assertIsNone(gepsor._fej_elavult({'fej': 'a', 'munkakonyvtar': os.path.join(mk, 'nincs')}, lambda k: 'b'))
        self.assertIsNone(gepsor._fej_elavult('nincs', lambda k: 'b'))

    def test_regi_formatumu_jegyfajl_fej_nelkul_ervenyes(self):
        self._jegy('00000000000000000001_1_aa.jegy', pid=os.getpid(), indulas=None, futtat=True, munkakonyvtar=self.tmp)  # nincs `fej`
        adat = gepsor.jegy_olvas(self.kv, '00000000000000000001_1_aa.jegy')
        self.assertIsNone(gepsor._fej_elavult(adat, lambda k: 'b'))
        sor = gepsor.allapot(self.kv)
        self.assertEqual(len(sor), 1)

    def test_nem_git_munkakonyvtar_fej_nelkul_figyelmeztetessel(self):
        regi = os.getcwd()
        os.chdir(self.tmp)                 # a tmp nem git-munkafa
        try:
            with self._sor(futtat=True, ag='') as s:        # valódi `git rev-parse HEAD`
                self.assertEqual(gepsor.jegy_olvas(self.kv, s.jegy)['fej'], '')
        finally:
            os.chdir(regi)
        self.assertTrue(any('fej-kötés nélkül' in u for u in self.uzenetek), self.uzenetek)

    def test_valodi_git_fej_rogzitese(self):
        regi = os.getcwd()
        repo = os.path.join(self.tmp, 'repo')
        os.makedirs(repo)
        try:
            env = dict(os.environ, GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t@t', GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t@t')
            for cmd in (['init', '-q'], ['commit', '-q', '--allow-empty', '-m', 'a']):
                subprocess.run(['git'] + cmd, cwd=repo, env=env, check=True, capture_output=True)
            os.chdir(repo)
            fej = gepsor._git_fej(repo)
            self.assertEqual(len(fej), 40)
            with self._sor(futtat=True, ag='') as s:
                self.assertEqual(gepsor.jegy_olvas(self.kv, s.jegy)['fej'], fej)
        finally:
            os.chdir(regi)

    def test_allapot_jelzi_az_elavult_fejet_a_futo_jegyen(self):
        self._jegy('00000000000000000001_1_aa.jegy', pid=os.getpid(), indulas=None, futtat=True, munkakonyvtar=self.tmp, fej='a' * 40,
                   leiras='futo kapu')
        env = dict(os.environ, PARDES_ZAR_KONYVTAR=self.tmp)
        rep = os.path.join(self.tmp, 'repo2')
        os.makedirs(rep)
        genv = dict(env, GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t@t', GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t@t')
        for cmd in (['init', '-q'], ['commit', '-q', '--allow-empty', '-m', 'a']):
            subprocess.run(['git'] + cmd, cwd=rep, env=genv, check=True, capture_output=True)
        self._jegy('00000000000000000002_2_bb.jegy', pid=os.getpid(), indulas=None, futtat=True, munkakonyvtar=rep, fej='c' * 40,
                   leiras='elavult kapu')
        env.pop(gepsor.HELYEK_VALTOZO, None)
        r = subprocess.run([sys.executable, os.path.join(ITT, 'gepsor.py'), 'allapot'], env=env, capture_output=True, text=True,
                           encoding='utf-8')
        self.assertIn('futo kapu', r.stdout)
        sorok = [x for x in r.stdout.splitlines() if 'elavult kapu' in x]
        self.assertEqual(len(sorok), 1, r.stdout)
        self.assertIn('[ELAVULT FEJ: ' + 'c' * 9, sorok[0])
        self.assertNotIn('ELAVULT FEJ', [x for x in r.stdout.splitlines() if 'futo kapu' in x][0])

    def test_futtat_kilepesi_kod_elmozdult_fejnel_4(self):
        self.assertEqual(gepsor.ELAVULT_FEJ_KOD, 4)
        self._foglalt()
        hivasok = []

        def fej(k=None):
            hivasok.append(1)
            return 'a' * 40 if len(hivasok) == 1 else 'b' * 40
        regi_env, regi_fn, regi_alvas = os.environ.get(gepsor.KONYVTAR_VALTOZO), gepsor._git_fej, gepsor.time.sleep
        os.environ[gepsor.KONYVTAR_VALTOZO] = self.tmp
        gepsor._git_fej = fej
        gepsor.time.sleep = lambda mp: None
        try:
            self.assertEqual(gepsor.main(['futtat', '--kizarolagos', '--', sys.executable, '-c', 'pass']), 4)
        finally:
            gepsor._git_fej, gepsor.time.sleep = regi_fn, regi_alvas
            if regi_env is None:
                os.environ.pop(gepsor.KONYVTAR_VALTOZO, None)
            else:
                os.environ[gepsor.KONYVTAR_VALTOZO] = regi_env
        self.assertEqual(gepsor.jegyek(self.kv), ['00000000000000000001_1_aa.jegy'])


if __name__ == '__main__':
    unittest.main(verbosity=1)
