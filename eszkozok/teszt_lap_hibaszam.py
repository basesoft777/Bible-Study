#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_lap_hibaszam.py -- F241-KI16.4: a lapszintű hibaszám kapujának (E56, `eszkozok/lap_hibaszam.py`) tesztjei.

T1–T7: a terv 5. pontjának hét bukási feltétele, mindegyik egy bukó esettel és a zöld párjával; T8: a teljes zöld út
(kivételes tábla, egyező sha, nincs növekedés, KI18-kapu); T9: a TEREMT-001/ANTROP-001 „nem nő” és a kivétel-szabály
(a kivétel nem nulla; a kész állapot csak kivétel nélkül). Mind szintetikus fixtúrán: ideiglenes git-repó, csonk
számláló-modulok, kézzel írt lapok; lapgen nincs. A negatív eset a fontosabb: a hibás kapu mindent átenged.

Futtatás: python eszkozok/teszt_lap_hibaszam.py
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lap_hibaszam as LH  # noqa: E402

TS = '2026-12-21T00:00:00Z'

# Csonk számláló: a lap minden `HIBA <OK>` sora egy találat; a modul csak a saját okait adja.
CSONK = '''# -*- coding: utf-8 -*-
OK_IDK = %r


def talalatok(lap_id, szoveg):
    ki = []
    for n, s in enumerate(szoveg.split('\\n'), 1):
        s = s.strip()
        if s.startswith('HIBA ') and s[5:] in OK_IDK:
            ki.append((s[5:], n, s))
    return ki
'''

HIBAOK_FEJ = 'ok_id\tleiras\tlanc_pont\tszamlalo\telotte\tutana\tallapot\tproveniencia'


class Repo:
    """Ideiglenes git-repó a kapu fixtúrájához; a `main` ág az alap (az origin/main helyett)."""

    def __init__(self):
        self.dir = tempfile.mkdtemp(prefix='lap_hibaszam_')
        self.git('init', '-q', '-b', 'main')
        self.mero = os.path.join(self.dir, 'eszkozok', 'ki16_szamlalo')
        self.lapok = tempfile.mkdtemp(prefix='lap_hibaszam_lap_')
        self.ir('eszkozok/lapgen/gen.py', "BE = 'adat/be.tsv'\nKAPU = 'adat/hibaokok.tsv'\n")
        self.ir('adat/be.tsv', 'id\tertek\n1\ta\n')
        self.ir('adat/terv_taskok.tsv', 'szal\ttask\n')
        self.ir('motivumok/HAMART-001.md', '# HAMART-001\n')
        self.ir('docs.md', 'x\n')
        self.ir(LH.TABLA, '# lap_hibaszam\n' + '\t'.join(LH.TABLA_OSZLOPOK) + '\n')
        self.ir(LH.KIVETELEK, '# kivételek\n' + '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n')
        self.ir(LH.HIBAOKOK, HIBAOK_FEJ + '\n')
        for nev in LH.MERO_MODULOK:
            self.ir('eszkozok/ki16_szamlalo/%s.py' % nev, CSONK % (LH.OKOK_RETEG[nev],))
        self.commit('alap')
        self.git('checkout', '-q', '-b', 'pr')

    def git(self, *args):
        return subprocess.check_output(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'core.autocrlf=false']
                                       + list(args), cwd=self.dir, stderr=subprocess.DEVNULL).decode('utf-8')

    def ir(self, ut, szoveg):
        p = os.path.join(self.dir, *ut.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def olvas(self, ut):
        with open(os.path.join(self.dir, *ut.split('/')), encoding='utf-8') as f:
            return f.read()

    def commit(self, uzenet):
        self.git('add', '-A')
        self.git('commit', '-q', '--allow-empty', '-m', uzenet)
        return self.git('rev-parse', 'HEAD').strip()

    def lap(self, lap_id, hibak=(), extra=''):
        """A lap írása a lapmappába: a `hibak` okonként egy-egy `HIBA <OK>` sor."""
        p = os.path.join(self.lapok, 'lexikon', '%s_TUDOMANYOS.md' % lap_id)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write('# %s\n\nSzöveg.%s\n' % (lap_id, extra) + ''.join('HIBA %s\n' % o for o in hibak))

    def lapok_ir(self, hibak=None):
        hibak = hibak or {}
        for l in LH.LAPOK:
            self.lap(l, hibak.get(l, ()))

    def mer(self, hibak=None, uzenet='mérés'):
        self.lapok_ir(hibak)
        LH.meres(self.dir, self.lapok, 'HEAD', mero_konyvtar=self.mero, ts=TS)
        return self.commit(uzenet)

    def kapu(self, **kw):
        kw.setdefault('alap', 'main')
        kw.setdefault('mero_konyvtar', self.mero)
        return LH.ellenoriz(self.dir, **kw)

    def alapra_olvaszt(self):
        """A pr ág a main-re (mint egy merge), új pr ág nyílik."""
        self.git('checkout', '-q', 'main')
        self.git('merge', '-q', '--no-ff', '-m', 'merge', 'pr')
        self.git('branch', '-q', '-D', 'pr')
        self.git('checkout', '-q', '-b', 'pr')

    def torol(self):
        shutil.rmtree(self.dir, ignore_errors=True)
        shutil.rmtree(self.lapok, ignore_errors=True)


def feltetelek(buk):
    return sorted({b[0] for b in buk})


ALAP_HIBAK = {'HAMART-001': ('KI-ATLAG', 'KI-ATLAG', 'PROZA-TENY'), 'ISTENTISZT-001': ('NEV-DOMAIN',),
              'TEREMT-001': ('F-TART', 'F-TART'), 'ANTROP-001': ('K-INDOK',)}


class Alap(unittest.TestCase):
    def setUp(self):
        self.r = Repo()

    def tearDown(self):
        self.r.torol()

    def alapmeres(self):
        """Mérés a pr ágon, beolvasztva a main-re: a további PR-ok alapja."""
        self.r.mer(ALAP_HIBAK)
        self.r.alapra_olvaszt()


class T1Elavult(Alap):
    def test_bukik_lapbemenet_a_meres_utan(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tb\n')
        self.r.commit('lapbemenet a mérés után')
        buk, _ = self.r.kapu()
        self.assertIn('F1', feltetelek(buk))

    def test_bukik_merő_a_meres_utan(self):
        self.alapmeres()
        self.r.ir('eszkozok/ki16_szamlalo/adat.py', CSONK % (LH.OKOK_RETEG['adat'],) + '# szűkítés\n')
        self.r.commit('mérő a mérés után')
        buk, _ = self.r.kapu()
        self.assertIn('F1', feltetelek(buk))

    def test_bukik_nincs_meres_lapbemenet_valtozott(self):
        # „nem tudom” sosem zöld: a lapbemenet változott, mérés nincs -- a CI-módban is BUKÁS
        self.r.ir('motivumok/HAMART-001.md', '# HAMART-001\nÚj mondat.\n')
        self.r.commit('próza, mérés nélkül')
        buk, _ = self.r.kapu(kotelezo=False, valtozott=['motivumok/HAMART-001.md'])
        self.assertIn('F1', feltetelek(buk))

    def test_bukik_cli_ures_tabla(self):
        self.r.ir('docs.md', 'y\n')
        self.r.commit('csak doku')
        buk, _ = self.r.kapu(kotelezo=True)
        self.assertIn('F1', feltetelek(buk))

    def test_bukik_merés_eltunt(self):
        self.alapmeres()
        self.r.ir(LH.TABLA, '\t'.join(LH.TABLA_OSZLOPOK) + '\n')
        self.r.commit('a mérés törölve')
        buk, _ = self.r.kapu(kotelezo=False, valtozott=[LH.TABLA])
        self.assertIn('F1', feltetelek(buk))

    def test_bukik_feloldhatatlan_alap(self):
        buk, _ = self.r.kapu(alap='nincs-ilyen-ref')
        self.assertIn('F1', feltetelek(buk))

    def test_zold_lapbemenet_a_meres_elott(self):
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tb\n')
        self.r.commit('lapbemenet')
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu()
        self.assertEqual(buk, [])

    def test_zold_nem_lapbemenet_a_meres_utan(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir('adat/terv_taskok.tsv', 'szal\ttask\n241\tKI16.4\n')   # kapu-/tervtábla, nem lapbemenet
        self.r.ir('adat/hibaokok.tsv', HIBAOK_FEJ + '\n')
        self.r.commit('tervtábla')
        buk, _ = self.r.kapu()
        self.assertEqual(buk, [])


class T2Kezi(Alap):
    def test_bukik_kezzel_irt_szam(self):
        self.r.mer(ALAP_HIBAK)
        t = self.r.olvas(LH.TABLA).replace('KI-ATLAG\tHAMART-001\t2\t', 'KI-ATLAG\tHAMART-001\t1\t')
        self.r.ir(LH.TABLA, t)
        self.r.commit('kézi szám')
        buk, _ = self.r.kapu()
        self.assertIn('F2', feltetelek(buk))

    def test_bukik_kezi_proveniencia(self):
        self.r.mer(ALAP_HIBAK)
        sorok = self.r.olvas(LH.TABLA).split('\n')
        sorok = [s if not s.startswith('KI-ATLAG\tHAMART-001') else '\t'.join(s.split('\t')[:5] + ['manual']) for s in sorok]
        self.r.ir(LH.TABLA, '\n'.join(sorok))
        self.r.commit('manual')
        buk, _ = self.r.kapu()
        self.assertIn('F2', feltetelek(buk))

    def test_bukik_hianyzo_talalatlista(self):
        fej = self.r.mer(ALAP_HIBAK)
        lista = [f for f in os.listdir(os.path.join(self.r.dir, *LH.LISTA_MAPPA.split('/')))]
        self.assertEqual(len(lista), 1)
        os.remove(os.path.join(self.r.dir, *LH.LISTA_MAPPA.split('/'), lista[0]))
        self.r.commit('lista törölve %s' % fej[:7])
        buk, _ = self.r.kapu()
        self.assertIn('F2', feltetelek(buk))

    def test_bukik_lapon_ujraszamolva_mas(self):
        self.r.mer(ALAP_HIBAK)
        self.r.lap('HAMART-001', ('KI-ATLAG',))   # a lap ma más, mint a mért
        buk, _ = self.r.kapu(elonezet=self.r.lapok)
        self.assertIn('F2', feltetelek(buk))

    def test_bukik_hianyzo_szamlalo_modul(self):
        self.r.mer(ALAP_HIBAK)
        ures = tempfile.mkdtemp(prefix='lap_hibaszam_mero_')
        try:
            buk, _ = self.r.kapu(elonezet=self.r.lapok, mero_konyvtar=ures)
        finally:
            shutil.rmtree(ures, ignore_errors=True)
        self.assertIn('F2', feltetelek(buk))

    def test_zold_gep_irta(self):
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu(elonezet=self.r.lapok)
        self.assertEqual(buk, [])


class T3No(Alap):
    def test_bukik_novekedes(self):
        self.alapmeres()
        hibak = dict(ALAP_HIBAK, **{'ISTENTISZT-001': ('NEV-DOMAIN', 'NEV-DOMAIN')})
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tc\n')
        self.r.commit('lapbemenet')
        self.r.mer(hibak)
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F3'])

    def test_zold_csokkenes(self):
        self.alapmeres()
        hibak = dict(ALAP_HIBAK, **{'HAMART-001': ('KI-ATLAG', 'PROZA-TENY')})
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tc\n')
        self.r.commit('lapbemenet')
        self.r.mer(hibak)
        buk, _ = self.r.kapu()
        self.assertEqual(buk, [])


class T4KeszOk(Alap):
    def test_bukik_zart_ok_maradt(self):
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu(zart=['KI-ATLAG'])
        self.assertEqual(feltetelek(buk), ['F4'])

    def test_bukik_hibaokok_kesz(self):
        self.r.ir(LH.HIBAOKOK, HIBAOK_FEJ + '\nNEV-DOMAIN\tx\tgenerator\tpython x\t2\t0\tkesz\tmanual\n')
        self.r.commit('kész ok')
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F4'])

    def test_zold_zart_ok_nulla(self):
        hibak = dict(ALAP_HIBAK, **{'HAMART-001': ('PROZA-TENY',)})
        self.r.mer(hibak)
        buk, allapot = self.r.kapu(zart=['KI-ATLAG'])
        self.assertEqual(buk, [])
        self.assertEqual(allapot[('KI-ATLAG', 'HAMART-001')], 'KÉSZ')

    def test_zold_kesz_ok_csak_nem_kiadando_lapon(self):
        self.r.mer(ALAP_HIBAK)   # F-TART csak a TEREMT-001-en: a 4. feltétel a két kiadandó lapra szól
        buk, _ = self.r.kapu(zart=['F-TART'])
        self.assertEqual(buk, [])


def kivetel_sor(ok, lap, db, dontes='DT-F241kikapu', idezet='-', indok='a hely nem hiba ezen a lapon'):
    return '\t'.join((ok, lap, str(db), dontes, idezet, indok, 'manual'))


class T5Kivetel(Alap):
    def kivetel(self, sor):
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + sor + '\n')
        self.r.commit('kivétel')

    def test_bukik_indok_nelkul(self):
        self.r.mer(ALAP_HIBAK)
        self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='-', idezet='-'))
        buk, _ = self.r.kapu(zart=['KI-ATLAG'])
        self.assertIn('F5', feltetelek(buk))
        self.assertIn('F4', feltetelek(buk))   # az indokolatlan kivétel nem takar

    def test_bukik_ures_idezet(self):
        self.r.mer(ALAP_HIBAK)
        self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='', idezet='„ ”'))
        buk, _ = self.r.kapu(zart=['KI-ATLAG'])
        self.assertIn('F5', feltetelek(buk))

    def test_zold_dt_szammal(self):
        self.r.mer(ALAP_HIBAK)
        self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='DT1240'))
        buk, allapot = self.r.kapu(zart=['KI-ATLAG'])
        self.assertEqual(buk, [])
        self.assertEqual(allapot[('KI-ATLAG', 'HAMART-001')], 'KIVÉTEL')

    def test_zold_szerkesztoi_idezettel(self):
        self.r.mer(ALAP_HIBAK)
        self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='-', idezet='„maradhat így”'))
        buk, _ = self.r.kapu(zart=['KI-ATLAG'])
        self.assertEqual(buk, [])


class T6MeroEsJavitas(Alap):
    def test_bukik_egy_diffben(self):
        self.r.ir('eszkozok/ki16_szamlalo/generator.py', CSONK % (LH.OKOK_RETEG['generator'],) + '# új minta\n')
        self.r.ir('eszkozok/lapgen/gen.py', "BE = 'adat/be.tsv'\nKAPU = 'adat/hibaokok.tsv'\n# javítás\n")
        self.r.commit('mérő + javítás')
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F6'])

    def test_bukik_ci_modban_is(self):
        buk, _ = self.r.kapu(kotelezo=False, valtozott=['eszkozok/ki16_szamlalo/adat.py', 'adat/be.tsv'])
        self.assertIn('F6', feltetelek(buk))

    def test_zold_csak_mero(self):
        self.r.ir('eszkozok/ki16_szamlalo/generator.py', CSONK % (LH.OKOK_RETEG['generator'],) + '# új minta\n')
        self.r.commit('mérő')
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu()
        self.assertEqual(buk, [])

    def test_zold_merő_teszt_es_javitas(self):
        # a mérő tesztfájlja nem a mérő
        buk, _ = self.r.kapu(kotelezo=False, valtozott=['eszkozok/ki16_szamlalo/teszt_adat.py', 'docs.md'])
        self.assertEqual(buk, [])


class T7Sema(Alap):
    def test_bukik_fejlec(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir(LH.TABLA, self.r.olvas(LH.TABLA).replace('\tlap_sha256\t', '\tsha\t'))
        self.r.commit('rossz fejléc')
        self.assertIn('F7', feltetelek(self.r.kapu()[0]))

    def test_bukik_hianyzo_par(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir(LH.TABLA, '\n'.join(s for s in self.r.olvas(LH.TABLA).split('\n') if not s.startswith('LXX-TOKEN\tANTROP-001')))
        self.r.commit('hiányzó pár')
        self.assertIn('F7', feltetelek(self.r.kapu()[0]))

    def test_bukik_rossz_sha_es_ismeretlen_ok(self):
        self.r.mer(ALAP_HIBAK)
        t = self.r.olvas(LH.TABLA).replace('PROZA-TENY\tANTROP-001', 'PROZA-X\tANTROP-001')
        self.r.ir(LH.TABLA, t)
        self.r.commit('ismeretlen ok')
        self.assertIn('F7', feltetelek(self.r.kapu()[0]))

    def test_bukik_kivetel_sema(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir(LH.KIVETELEK, 'ok_id\tlap\n')
        self.r.commit('rossz kivétel-fejléc')
        self.assertIn('F7', feltetelek(self.r.kapu()[0]))

    def test_bukik_hianyzo_kiveteltabla(self):
        self.r.mer(ALAP_HIBAK)
        os.remove(os.path.join(self.r.dir, *LH.KIVETELEK.split('/')))
        self.r.commit('kivételtábla törölve')
        self.assertIn('F7', feltetelek(self.r.kapu()[0]))

    def test_zold_jo_sema(self):
        self.r.mer(ALAP_HIBAK)
        self.assertEqual(self.r.kapu()[0], [])


class T8ZoldUt(Alap):
    def test_teljes_zold_ut(self):
        # alapmérés a main-en; a javító PR csökkent, kivétellel zár, a KI18 sha-egyezéssel nyit
        self.alapmeres()
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tjavitva\n')
        self.r.commit('javítás')
        hibak = {'HAMART-001': ('KI-ATLAG',), 'ISTENTISZT-001': (), 'TEREMT-001': ('F-TART',), 'ANTROP-001': ('K-INDOK',)}
        self.r.mer(hibak)
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n'
                  + kivetel_sor('KI-ATLAG', 'HAMART-001', 1, dontes='DT-F241kikapu', idezet='„ez marad”') + '\n')
        self.r.commit('kivétel')
        buk, allapot = self.r.kapu(elonezet=self.r.lapok, zart=list(LH.OKOK_RETEG['generator']))
        self.assertEqual(buk, [])
        buk, allapot = self.r.kapu(ki18=True, egyezes=self.r.lapok)
        self.assertEqual(buk, [])
        self.assertEqual(allapot[('KI-ATLAG', 'HAMART-001')], 'KIVÉTEL')
        self.assertEqual(allapot[('NEV-DOMAIN', 'ISTENTISZT-001')], 'KÉSZ')
        # a KI18-lap eltér a mérttől: megállás
        self.r.lap('ISTENTISZT-001', (), extra=' Más.')
        buk, _ = self.r.kapu(ki18=True, egyezes=self.r.lapok)
        self.assertEqual(feltetelek(buk), ['EGYEZES'])

    def test_ki18_bukik_nyitott_okkal(self):
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu(ki18=True)
        self.assertEqual(feltetelek(buk), ['F4'])

    def test_ci_nem_erintett_diff_nem_mer(self):
        buk, allapot = self.r.kapu(kotelezo=False, valtozott=['docs.md', 'adat/terv_taskok.tsv'])
        self.assertEqual((buk, allapot), ([], {}))

    def test_ci_ures_tabla_kapufajl_valtozott_alapon_sincs_meres(self):
        # a KI16.4 PR-ja: a kapu fájljai változnak, lapbemenet nem, az alapon nincs mérés -- nincs mit nem tudni
        buk, _ = self.r.kapu(kotelezo=False, valtozott=[LH.TABLA, LH.KIVETELEK, 'eszkozok/lap_hibaszam.py'])
        self.assertEqual(buk, [])

    def test_cli(self):
        self.r.mer(ALAP_HIBAK)
        p = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lap_hibaszam.py'),
                            '--kapu', '--alap', 'nincs-ilyen'], cwd=self.r.dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.assertEqual(p.returncode, 2)


class T9NemNoEsKivetel(Alap):
    def test_teremt_antrop_nem_no(self):
        self.alapmeres()
        for lap, ok in (('TEREMT-001', 'F-TART'), ('ANTROP-001', 'K-INDOK')):
            hibak = dict(ALAP_HIBAK, **{lap: ALAP_HIBAK[lap] + (ok,)})
            self.r.ir('adat/be.tsv', 'id\tertek\n1\t%s\n' % lap)
            self.r.commit('lapbemenet ' + lap)
            self.r.mer(hibak)
            buk, _ = self.r.kapu()
            self.assertEqual(feltetelek(buk), ['F3'], lap)
            self.r.git('reset', '-q', '--hard', 'main')

    def test_kivetel_nem_engedi_a_novekedest(self):
        self.alapmeres()
        hibak = dict(ALAP_HIBAK, **{'TEREMT-001': ('F-TART', 'F-TART', 'F-TART')})
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tx\n')
        self.r.commit('lapbemenet')
        self.r.mer(hibak)
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('F-TART', 'TEREMT-001', 3) + '\n')
        self.r.commit('kivétel a TEREMT-re')
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F3', 'F7'])

    def test_kivetel_nem_nulla(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('KI-ATLAG', 'HAMART-001', 0) + '\n')
        self.r.commit('0-s kivétel')
        buk, _ = self.r.kapu(zart=['KI-ATLAG'])
        self.assertIn('F7', feltetelek(buk))
        self.assertIn('F4', feltetelek(buk))

    def test_kivetel_kevesebbet_takar(self):
        self.r.mer(ALAP_HIBAK)   # KI-ATLAG a HAMART-001-en: 2
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('KI-ATLAG', 'HAMART-001', 1) + '\n')
        self.r.commit('szűk kivétel')
        buk, allapot = self.r.kapu(zart=['KI-ATLAG'])
        self.assertEqual(feltetelek(buk), ['F4'])
        self.assertEqual(allapot[('KI-ATLAG', 'HAMART-001')], 'NYITOTT')

    def test_kesz_csak_kivetel_nelkul(self):
        hibak = dict(ALAP_HIBAK, **{'HAMART-001': ('PROZA-TENY',)})
        self.r.mer(hibak)
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('KI-ATLAG', 'HAMART-001', 1) + '\n')
        self.r.commit('felesleges kivétel')
        buk, allapot = self.r.kapu(zart=['KI-ATLAG'])
        self.assertEqual(feltetelek(buk), ['F4'])
        self.assertEqual(allapot[('KI-ATLAG', 'HAMART-001')], 'KÉSZ')


class SzabalyBekotes(unittest.TestCase):
    """Az E56 a `szabalyok.py`-ban: idegen gyökéren nem mér; a repó gyökerén az érintetlen diff üres."""

    def test_e56_bekotve(self):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ellenorzes'))
        import szabalyok as SZ
        self.assertIn('E56', SZ.SZABALYOK_FUGGVENYEI)
        self.assertIn('E56', SZ.FAJLSZINTU_SZABALYOK)
        self.assertEqual(SZ.SZINT['E56'], 'HIBA')
        tmp = tempfile.mkdtemp(prefix='lap_hibaszam_sz_')
        try:
            self.assertEqual(SZ.e56_lap_hibaszam(['adat/be.tsv'], root=tmp), [])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        r = Repo()
        try:
            r.ir('eszkozok/lap_hibaszam.py', '# jelölő\n')
            r.ir('motivumok/HAMART-001.md', '# HAMART-001\nÚj.\n')
            r.commit('próza mérés nélkül')
            r.git("update-ref", "refs/remotes/origin/main", "main")
            t = SZ.e56_lap_hibaszam(['motivumok/HAMART-001.md'], root=r.dir)
            self.assertTrue(t and all(x.szabaly == 'E56' for x in t), t)
            self.assertEqual(SZ.e56_lap_hibaszam(['docs.md'], root=r.dir), [])
        finally:
            r.torol()


if __name__ == '__main__':
    unittest.main(verbosity=1)
