#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A szotar_kisero.py tesztje: minden hibafajtára bukó próba. Ideiglenes git-repóban fut, a valódi adatot nem érinti."""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import szotar_kisero as K   # noqa: E402

LISTA_FEJ = ('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia',
             'regi_proba', 'cella_hash')
NAPLO_FEJ = ('azon', 'lanc', 'fajta', 'tabla', 'kulcs', 'mezo', 'pozicio', 'regi', 'uj', 'ok', 'tanuk', 'indok',
             'proveniencia', 'vonatkozik')


def lsor(sorszam, regi='a', uj='b', elof='1/1', ok='szorend', hash_='0' * 40, kod='SZS', tabla='adat/t.tsv'):
    return {'tabla': tabla, 'kulcs': 'strong=H0001|sorszam=%d' % sorszam, 'mezo': 'szoveg', 'elofordulas': elof,
            'regi': regi, 'uj': uj, 'ok': ok, 'tanuk': 'TAHOT::x', 'indok': 'i',
            'proveniencia': 'scope=KI23.5 %s H0001 sz%d | forras=x | ts=2026-12-24' % (kod, sorszam),
            'regi_proba': '-', 'cella_hash': hash_}


class Alap(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.gy = self.tmp.name
        self.sorok = [lsor(1), lsor(2), lsor(3, elof='1/2', hash_='1' * 40), lsor(3, elof='2/2', hash_='2' * 40)]
        self.lista('l.tsv', self.sorok)
        self.naplo(self.sorok)

    def tearDown(self):
        self.tmp.cleanup()

    def ut(self, n):
        return os.path.join(self.gy, n)

    def lista(self, nev, sorok, fej=LISTA_FEJ):
        K.tsv_ir(self.ut(nev), fej, sorok)

    def naplo(self, sorok, nev='naplo.tsv', tobblet=()):
        ki = []
        for i, r in enumerate(sorok, 1):
            s = dict(r, azon='p-%05d' % i, lanc='p', fajta='csere', pozicio='0', vonatkozik='')
            ki.append(s)
        ki += list(tobblet)
        K.tsv_ir(self.ut(nev), NAPLO_FEJ, ki, ['# BEOLVASZTÁSI NAPLÓ | lanc=p | alap=' + 'a' * 40])

    def futtat(self, *args):
        ki, hiba = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(hiba):
            kod = K.main(['--gyoker', self.gy] + list(args))
        return kod, ki.getvalue() + hiba.getvalue()

    def terkep(self, *extra):
        return self.futtat('terkep', '--lista', 'l.tsv', '--naplo', 'naplo.tsv', '--ki', self.ut('terkep.tsv'), *extra)

    def terkep_sorok(self):
        return [r for _n, r in K.tsv_olvas(self.ut('terkep.tsv'))[1]]


class Terkep(Alap):
    def test_jo_eset_es_ismetlodo_ot_mezo_sorrend_szerint(self):
        self.assertEqual(self.sorok[2]['regi'], self.sorok[3]['regi'])
        kod, ki = self.terkep()
        self.assertEqual(kod, 0, ki)
        t = self.terkep_sorok()
        self.assertEqual([r['naplo_azon'] for r in t], ['p-%05d' % i for i in range(1, 5)])
        self.assertEqual([(r['elofordulas'], r['cella_hash'][0]) for r in t[2:]], [('1/2', '1'), ('2/2', '2')])
        self.assertEqual(t[0]['csoport_vagy_lista_azon'], 'SZS')

    def test_felcserelt_sor_bukik(self):
        self.lista('l.tsv', [self.sorok[1], self.sorok[0]] + self.sorok[2:])
        kod, ki = self.terkep()
        self.assertEqual(kod, 2)
        self.assertIn('l.tsv 2. sor', ki)
        self.assertFalse(os.path.exists(self.ut('terkep.tsv')))

    def test_kimarado_sor_bukik(self):
        for lista in (self.sorok[:1] + self.sorok[2:], self.sorok[:-1]):
            self.lista('l.tsv', lista)
            kod, ki = self.terkep()
            self.assertEqual(kod, 2, ki)
            self.assertIn('eltérés', ki)

    def test_nem_csere_naplosor_kimarad(self):
        szarm = dict(self.sorok[0], azon='p-00099', lanc='p', fajta='szarmaztatott', pozicio='0', vonatkozik='')
        self.naplo(self.sorok, tobblet=[szarm])
        self.assertEqual(self.terkep()[0], 0)

    def test_tobb_lista_sorban(self):
        self.lista('a.tsv', self.sorok[:2])
        self.lista('b.tsv', self.sorok[2:])
        kod, ki = self.futtat('terkep', '--lista', 'a.tsv', '--lista', 'b.tsv', '--naplo', 'naplo.tsv',
                              '--ki', self.ut('terkep.tsv'))
        self.assertEqual(kod, 0, ki)
        self.assertEqual([r['lista_sor'] for r in self.terkep_sorok()], ['2', '3', '2', '3'])

    def test_itelet_csak_egyertelmu_kulcson(self):
        fej = ('csoport', 'strong', 'sorszam', 'regi', 'uj', 'itelet', 'azon')
        K.tsv_ir(self.ut('vak.tsv'), fej, [dict(csoport='S', strong='H0001', sorszam=str(n), regi='a', uj='b',
                                                itelet='igazolt', azon='S%d' % n) for n in (1, 3)])
        sorok = [dict(r, tabla='adat/x_szakaszok.tsv') for r in self.sorok]
        self.lista('l.tsv', sorok)
        self.naplo(sorok)
        self.assertEqual(self.terkep('--itelet', 'vak.tsv')[0], 0)
        t = self.terkep_sorok()
        self.assertEqual([r['itelet_azon'] for r in t], ['S1', '-', '-', '-'])      # a sz3 két listasoron áll

    def test_par(self):
        sorok = [lsor(1), lsor(1, tabla='adat/forditasok.tsv')]
        self.lista('l.tsv', sorok)
        self.naplo(sorok)
        self.assertEqual(self.terkep()[0], 0)
        self.assertEqual([r['par'] for r in self.terkep_sorok()], ['p-00002', 'p-00001'])


class Kapu(Alap):
    def dontes(self, sorok):
        K.tsv_ir(self.ut('dontes.tsv'), ('lanc', 'ok', 'csoport', 'dontesszam', 'mondat_helye'), sorok)

    def kapu(self):
        return self.futtat('ellenoriz', '--naplo', 'naplo.tsv', '--terkep', 'terkep.tsv', '--dontes', 'dontes.tsv')

    def test_rendben(self):
        self.terkep()
        self.dontes([dict(lanc='p', ok='szorend', csoport='SZS', dontesszam='D1', mondat_helye='-')])
        kod, ki = self.kapu()
        self.assertEqual(kod, 0, ki)

    def test_hianyzo_dontessor_bukik_es_listazza(self):
        self.terkep()
        self.dontes([dict(lanc='p', ok='szorend', csoport='MAS', dontesszam='D1', mondat_helye='-')])
        kod, ki = self.kapu()
        self.assertEqual(kod, 1)
        self.assertIn('p | szorend | SZS | 4', ki)

    def test_ures_dontessor_nem_eleg(self):
        self.terkep()
        self.dontes([dict(lanc='p', ok='szorend', csoport='SZS', dontesszam='', mondat_helye='-')])
        self.assertEqual(self.kapu()[0], 1)

    def test_hianyzo_es_ketszeres_terkepsor_bukik(self):
        self.terkep()
        self.dontes([dict(lanc='p', ok='szorend', csoport='SZS', dontesszam='D1', mondat_helye='-')])
        t = self.terkep_sorok()
        for sorok in (t[:-1], t + t[:1]):
            K.tsv_ir(self.ut('terkep.tsv'), K.TERKEP_FEJ, sorok)
            self.assertEqual(self.kapu()[0], 1)

    def test_parok_vaz_dontesszam_nelkul(self):
        kod, ki = self.futtat('parok', '--forras', 'p==l.tsv', '--ki', self.ut('p.tsv'))
        self.assertEqual(kod, 0, ki)
        p = [r for _n, r in K.tsv_olvas(self.ut('p.tsv'))[1]]
        self.assertEqual([(r['ok'], r['csoport'], r['darab'], r['dontesszam']) for r in p],
                         [('szorend', 'SZS', '4', '')])


class Koteg(Alap):
    KEZI = ['--task', 'KI1', '--iro-modell', 'm', '--ellenor-jelentes', 'e.md', '--vak-itelet-fajlok', '-',
            '--nyitott-fajlok', '-', '--tiltolista', '-', '--tanu-allapot', 't']

    def git(self, *a):
        subprocess.run(['git', '-C', self.gy, '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'core.autocrlf=false']
                       + list(a), check=True, capture_output=True)

    def koteg(self, kezi=None):
        return self.futtat('koteg', '--lista', 'l.tsv', '--naplo', 'naplo.tsv', '--terkep', 'terkep.tsv',
                           '--ki', self.ut('koteg.tsv'), *(self.KEZI if kezi is None else kezi))

    def test_gepi_mezok(self):
        self.git('init', '-q')
        self.git('add', 'l.tsv', 'naplo.tsv')
        self.git('commit', '-q', '-m', 'x')
        self.terkep()
        kod, ki = self.koteg()
        self.assertEqual(kod, 0, ki)
        r = K.tsv_olvas(self.ut('koteg.tsv'))[1][0][1]
        self.assertEqual((r['sorok'], r['naplo_azon_elso'], r['naplo_azon_utolso'], r['alap_commit']),
                         ('4', 'p-00001', 'p-00004', 'a' * 40))
        self.assertEqual(len(r['beiro_commit']), 40)
        self.assertEqual(self.koteg()[0], 2)        # ugyanaz a lista kétszer

    def test_hianyzo_kezi_mezo_bukik(self):
        self.terkep()
        kod, ki = self.koteg(self.KEZI[2:])
        self.assertEqual(kod, 2)
        self.assertIn('--task', ki)

    def test_lista_eltero_a_beiro_commitban_bukik(self):
        self.git('init', '-q')
        self.git('add', 'l.tsv', 'naplo.tsv')
        self.git('commit', '-q', '-m', 'x')
        self.terkep()
        with open(self.ut('l.tsv'), 'ab') as f:
            f.write(b'# utolagos\n')
        kod, ki = self.koteg()
        self.assertEqual(kod, 2)
        self.assertIn('pontos változata', ki)


class Nyitott(Alap):
    def beallit(self, extra=None):
        K.tsv_ir(self.ut('t.tsv'), ('strong', 'sorszam', 'szoveg'), [dict(strong='H1', sorszam='1', szoveg='xx régi yy')])
        K.tsv_ir(self.ut('ny.tsv'), ('strong', 'sorszam', 'regi', 'uj', 'ok', 'allapot'), [
            dict(strong='H1', sorszam='1', regi='régi', uj='új', ok='o', allapot='nyitott'),
            dict(strong='H1', sorszam='1', regi='nincs', uj='új', ok='o', allapot='nyitott'),
            dict(strong='H9', sorszam='1', regi='régi', uj='új', ok='o', allapot='kesz')])
        b = {'fajl': 'ny.tsv', 'lanc': 'p', 'szotar': 'BDB', 'mezok': {
            'tabla': 't.tsv', 'kulcs': 'strong={strong}|sorszam={sorszam}', 'mezo': 'szoveg', 'regi': '{regi}',
            'javasolt_uj': '{uj}', 'ok_szoveg': '{ok}'}}
        b.update(extra or {})
        with open(self.ut('b.json'), 'w', encoding='utf-8') as f:
            json.dump({'fajlok': [b]}, f)

    def nyitott(self):
        return self.futtat('nyitott', '--beallitas', 'b.json', '--lanc', 'p', '--ki', self.ut('ki.tsv'))

    def test_minden_sor_megmarad_es_helyezheto(self):
        self.beallit()
        kod, ki = self.nyitott()
        self.assertEqual(kod, 0, ki)
        s = [r for _n, r in K.tsv_olvas(self.ut('ki.tsv'))[1]]
        self.assertEqual([r['helyezheto'] for r in s], ['igen', 'nem', 'nem'])
        self.assertEqual(s[0]['cella_hash'], __import__('hashlib').sha1('xx régi yy'.encode('utf-8')).hexdigest())

    def test_szuro_szamolva(self):
        self.beallit({'szuro': {'allapot': ['nyitott']}})
        kod, ki = self.nyitott()
        self.assertIn('beolvasott 3 | kiszűrt 1 | kimenet 2', ki)

    def test_kapcsol_masik_fajlbol(self):
        K.tsv_ir(self.ut('k.tsv'), ('kulcs', 'regi'), [dict(kulcs='strong=H1', regi='régi')])
        self.beallit({'kapcsol': [{'fajl': 'k.tsv', 'kulcs': {'kulcs': 'strong={strong}'}, 'mezok': ['regi']}]})
        self.assertEqual(self.nyitott()[0], 0)

    def test_elveszett_sor_bukik(self):
        self.beallit()
        eredeti = K.tsv_bont

        def csonka(bajtok, nev):
            fej, adat, megj = eredeti(bajtok, nev)
            return fej, adat[:-1] if nev == 'ny.tsv' else adat, megj
        K.tsv_bont = csonka
        try:
            kod, ki = self.nyitott()
        finally:
            K.tsv_bont = eredeti
        self.assertEqual(kod, 2)
        self.assertIn('elveszett sor', ki)
        self.assertFalse(os.path.exists(self.ut('ki.tsv')))


if __name__ == '__main__':
    unittest.main()
