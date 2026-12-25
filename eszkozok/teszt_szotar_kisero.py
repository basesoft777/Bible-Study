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


def lsor(sorszam, regi='a', uj='ab', elof='1/1', ok='szorend', hash_='0' * 40, kod='SZS', tabla='adat/t.tsv'):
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
        self.szoveg('naplok/F241_IRANYITAS.md', '### D1 — proba (2026)\n')
        self.szoveg('DONTESEK.md', '| DT650 | x |\n')
        self.szoveg('dontesek/uj/' + 'ag.md', '| DT-F241proba | x |\n')

    def szoveg(self, nev, tartalom):
        os.makedirs(os.path.dirname(self.ut(nev)) or self.gy, exist_ok=True)
        with open(self.ut(nev), 'w', encoding='utf-8') as f:
            f.write(tartalom)

    def tearDown(self):
        self.tmp.cleanup()

    def ut(self, n):
        return os.path.join(self.gy, n)

    def lista(self, nev, sorok, fej=LISTA_FEJ):
        K.tsv_ir(self.ut(nev), fej, sorok)

    def naplo(self, sorok, nev='naplo.tsv', tobblet=()):
        ki = []
        for i, r in enumerate(sorok, 1):
            poz = str(10 * int(r['elofordulas'].split('/')[0]))
            s = dict(r, azon='p-%05d' % i, lanc='p', fajta='csere', pozicio=poz, vonatkozik='')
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
        K.tsv_ir(self.ut('vak.tsv'), fej, [dict(csoport='S', strong='H0001', sorszam=str(n), regi='a', uj='ab',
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
        fejlec = K.tsv_olvas(self.ut('terkep.tsv'))[2]
        for sorok in (t[:-1], t + t[:1]):
            K.tsv_ir(self.ut('terkep.tsv'), K.TERKEP_FEJ, sorok, fejlec)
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


class Ellenor1514(Alap):
    """A PR #1514 független ellenőrének 1–12. tétele."""

    dontes, kapu, git = Kapu.dontes, Kapu.kapu, Koteg.git

    def koteg(self, *extra):
        return self.futtat('koteg', '--lista', 'l.tsv', '--ki', self.ut('koteg.tsv'), *(list(extra) + Koteg.KEZI))

    def dontes_jo(self):
        self.dontes([dict(lanc='p', ok='szorend', csoport='SZS', dontesszam='D1', mondat_helye='-')])

    def test_01_felcserelt_azonos_sorok_bukik(self):
        self.lista('l.tsv', self.sorok[:2] + [self.sorok[3], self.sorok[2]])
        kod, ki = self.terkep()
        self.assertEqual(kod, 2, ki)
        self.assertIn('nem egyértelmű', ki)
        self.assertFalse(os.path.exists(self.ut('terkep.tsv')))

    def test_01_elutasitott_majd_ujra_beadott_csak_az_elso_listaval_bukik(self):
        a, b = self.sorok[2], self.sorok[3]
        self.lista('l.tsv', [a, b])                     # az A listában: 1/2 (elutasítva), 2/2 (beírva)
        self.naplo([b, a])                              # a napló: előbb a 2/2, aztán a B listából az 1/2
        kod, ki = self.terkep()
        self.assertEqual(kod, 2, ki)

    def test_02_reszben_elutasitott_lista_terkepezheto(self):
        rossz = lsor(9)
        self.lista('l.tsv', self.sorok + [rossz])
        fej = ('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia', 'okkod')
        self.lista('el.tsv', [dict(rossz, okkod='egytanus')], fej)
        kod, ki = self.terkep('--elutasitott', 'l.tsv=el.tsv')
        self.assertEqual(kod, 0, ki)
        self.assertEqual(len(self.terkep_sorok()), 4)
        self.assertIn('elutasított, kihagyva: 1', ki)
        self.lista('el.tsv', [dict(lsor(8), okkod='egytanus')], fej)         # nem illő elutasított sor
        self.assertEqual(self.terkep('--elutasitott', 'l.tsv=el.tsv')[0], 2)

    def test_03_par_eltero_versjeloles_es_jelek(self):
        en = lsor(1, regi='Lev 6:22', uj='Lev 6:23', elof='1/1')
        hu = lsor(1, regi='3Móz 6:22', uj='3Móz 6:23', elof='1/1', tabla='adat/forditasok.tsv')
        e2, e3, h3, egyedul = lsor(2, regi='x', uj='xy'), lsor(3, regi='y', uj='yz'), \
            lsor(3, regi='q', uj='qz', tabla='adat/forditasok.tsv'), lsor(5)
        e3b = lsor(3, regi='w', uj='wz')
        sorok = [en, hu, e2, e3, e3b, h3, egyedul]
        self.lista('l.tsv', sorok)
        self.naplo(sorok)
        kod, ki = self.terkep()
        self.assertEqual(kod, 0, ki)
        par = [r['par'] for r in self.terkep_sorok()]
        self.assertEqual(par, ['p-00002', 'p-00001', 'nincs_par', 'nem_egyertelmu', 'nem_egyertelmu', 'nem_egyertelmu',
                               'nincs_par'])

    def test_04_sorlista_es_sornaplo(self):
        fej = ('azon', 'muvelet', 'tabla', 'hely', 'regi', 'uj', 'sor_hash', 'ok', 'tanuk', 'indok', 'proveniencia')
        sorok = [dict(azon='kh-0000%d' % i, muvelet='sor_torles', tabla='k.tsv', hely=str(i), regi='r%d' % i, uj='',
                      sor_hash=str(i) * 40, ok='KH_KIESIK', tanuk='HunKar+MEK', indok='i', proveniencia='scope=x | ts=y')
                 for i in (1, 2)]
        self.lista('s.tsv', sorok, fej)
        naplo = [dict(azon='karoli_kh-%05d' % i, lanc='karoli_kh', fajta='csere', tabla='k.tsv',
                      kulcs='hely=%s|sor_hash=%s|lista_azon=%s' % (s['hely'], s['sor_hash'], s['azon']),
                      mezo=s['muvelet'], pozicio='0', regi=s['regi'], uj=s['uj'], ok=s['ok'], tanuk=s['tanuk'],
                      indok='i', proveniencia=s['proveniencia'], vonatkozik='') for i, s in enumerate(sorok, 1)]
        K.tsv_ir(self.ut('sn.tsv'), NAPLO_FEJ, naplo,
                 ['# BEOLVASZTÁSI NAPLÓ | lanc=karoli_kh | alap=' + 'a' * 40 + ' | fajta=sajat_sornaplo'])
        kod, ki = self.futtat('terkep', '--lista', 's.tsv', '--naplo', 'sn.tsv', '--ki', self.ut('t.tsv'))
        self.assertEqual(kod, 0, ki)
        self.dontes([dict(lanc='kh', ok='KH_KIESIK', csoport='HunKar+MEK', dontesszam='DT650', mondat_helye='-')])
        kod, ki = self.futtat('ellenoriz', '--naplo', 'sn.tsv', '--terkep', 't.tsv', '--dontes', 'dontes.tsv')
        self.assertEqual(kod, 0, ki)

    def test_05_elavult_terkep_bukik(self):
        self.terkep()
        self.dontes_jo()
        self.assertEqual(self.kapu()[0], 0)
        self.naplo([dict(r, uj='ac') for r in self.sorok])              # másik tartalom, ugyanazok az azonosítók
        kod, ki = self.kapu()
        self.assertEqual(kod, 2, ki)
        self.assertIn('elavult', ki)

    def test_05_valtozott_vagy_hianyzo_lista_es_ures_naplo_bukik(self):
        self.terkep()
        self.dontes_jo()
        self.lista('l.tsv', self.sorok + [lsor(9)])
        self.assertEqual(self.kapu()[0], 2)
        os.remove(self.ut('l.tsv'))
        self.assertEqual(self.kapu()[0], 2)
        self.naplo([])
        K.tsv_ir(self.ut('terkep.tsv'), K.TERKEP_FEJ, [])
        self.assertEqual(self.kapu()[0], 2)

    def test_05_bdb_pr_alaku_terkep(self):
        sorok = [dict(r, azon='bdb_pr-%05d' % i, lanc='bdb_pr', fajta='csere', pozicio=str(i), vonatkozik='')
                 for i, r in enumerate(self.sorok, 1)]
        K.tsv_ir(self.ut('bp.tsv'), NAPLO_FEJ, sorok, ['# BEOLVASZTÁSI NAPLÓ | lanc=bdb_pr | alap=' + 'a' * 40])
        K.tsv_ir(self.ut('at.tsv'), ('vegleges_azon', 'korabbi_azon'),
                 [dict(vegleges_azon=s['azon'], korabbi_azon=s['azon']) for s in sorok])
        self.dontes([dict(lanc='bdb_pr', ok='szorend', csoport='SZS', dontesszam='D1', mondat_helye='-')])
        kod, ki = self.futtat('ellenoriz', '--naplo', 'bp.tsv', '--terkep', 'at.tsv', '--dontes', 'dontes.tsv')
        self.assertEqual(kod, 0, ki)
        self.assertIn('nem ellenőrzött', ki)

    def test_06_csak_letezo_dontesazonosito(self):
        self.terkep()
        for szam, hely in (('?', '-'), ('', 'később'), ('D999', 'x'), ('nincs', '-'), ('D1, D999', 'x')):
            self.dontes([dict(lanc='p', ok='szorend', csoport='SZS', dontesszam=szam, mondat_helye=hely)])
            self.assertEqual(self.kapu()[0], 1, (szam, hely))
        for szam in ('DT650', 'DT-F241proba', 'D1, DT650'):
            self.dontes([dict(lanc='p', ok='szorend', csoport='SZS', dontesszam=szam, mondat_helye='x')])
            self.assertEqual(self.kapu()[0], 0, szam)
        self.dontes([dict(lanc='p', ok='szorend', csoport='SZS', dontesszam=n, mondat_helye='x') for n in
                     ('D1', 'DT650')])
        self.assertEqual(self.kapu()[0], 1)

    def test_07_generatorbol_jovo_valtozas(self):
        self.git('init', '-q')
        self.git('add', 'l.tsv')
        self.git('commit', '-q', '-m', '1')
        self.szoveg('x.txt', 'x')
        self.git('add', 'x.txt')
        self.git('commit', '-q', '-m', '2')
        self.szoveg('l.tsv', 'a\tb\n1\t2\n')
        self.git('add', 'l.tsv')
        self.git('commit', '-q', '-m', '3')
        kod, ki = self.koteg('--generator', '--lanc', 'bdb_jel', '--commit', 'HEAD')
        self.assertEqual(kod, 0, ki)
        r = K.tsv_olvas(self.ut('koteg.tsv'))[1][0][1]
        self.assertEqual((r['sorok'], r['naplo_azon_elso'], len(r['beiro_commit'])), ('1', '-', 40))

    def test_08_visszavont_majd_ujrairt_naplo(self):
        self.git('init', '-q')
        self.git('add', 'l.tsv', 'naplo.tsv')
        self.git('commit', '-q', '-m', '1')
        self.git('rm', '-q', 'naplo.tsv')
        self.git('commit', '-q', '-m', 'vissza')
        sorok = self.sorok + [lsor(9)]
        self.lista('l.tsv', sorok)
        self.naplo(sorok)
        self.git('add', 'l.tsv', 'naplo.tsv')
        self.git('commit', '-q', '-m', '3')
        self.terkep()
        kod, ki = self.koteg('--naplo', 'naplo.tsv', '--terkep', 'terkep.tsv')
        self.assertEqual(kod, 0, ki)


class Ellenor1514Masodik(Alap):
    """A PR #1514 második körének Ú1–Ú9 tétele, és a térképből kimaradt sorok pótlása."""

    dontes, kapu, git, dontes_jo = Kapu.dontes, Kapu.kapu, Koteg.git, Ellenor1514.dontes_jo
    koteg = Ellenor1514.koteg

    def tabla(self, nev, fej, sorok, elosorok=()):
        os.makedirs(os.path.dirname(self.ut(nev)), exist_ok=True)
        K.tsv_ir(self.ut(nev), fej, sorok, elosorok)

    def adattablak(self, angol='angol', magyar='magyar', generalt=True):
        self.tabla('adat/bdb_szakaszok.tsv', ('strong', 'sorszam', 'szoveg'),
                   [dict(strong='H1', sorszam='4', szoveg=angol)])
        self.tabla('adat/forditasok.tsv', ('szotar', 'strong', 'jelentes_szam', 'mezo', 'forditas_hu'),
                   [dict(szotar='BDB', strong='H1', jelentes_szam='sz4', mezo='forditas_hu', forditas_hu=magyar)])
        self.tabla('adat/bdb_szakasz_hu.tsv', ('strong', 'sorszam', 'szoveg_hu'),
                   [dict(strong='H1', sorszam='4', szoveg_hu=magyar)],
                   ['# GENERÁLT: x.py', '# forras: adat/forditasok.tsv@abc'] if generalt else [])

    def alap_sor(self, nev, sorok):
        b = next(x for x in K.ALAP_BEALLITAS if x['fajl'].endswith(nev))
        self.tabla(b['fajl'], tuple(sorok[0]), sorok)
        return K.nyitott_fajl(b, self.gy, K.Tablak(self.gy))[0]

    def test_u1_sima_cellakulcsos_sajat_sornaplo_olvashato(self):
        naplo = [dict(azon='p-%05d' % i, lanc='versszam', fajta='csere', tabla=r['tabla'], kulcs='igehely_karoli=1Kir 4:21',
                      mezo=r['mezo'], pozicio='0', regi=r['regi'], uj=r['uj'], ok=r['ok'], tanuk=r['tanuk'], indok='i',
                      proveniencia=r['proveniencia'], vonatkozik='') for i, r in enumerate(self.sorok, 1)]
        self.tabla('v/naplo.tsv', NAPLO_FEJ, naplo,
                   ['# BEOLVASZTÁSI NAPLÓ | lanc=versszam | alap=' + 'a' * 40 + ' | fajta=sajat_sornaplo'])
        lanc, _alap, cserek = K.naplo_olvas('v/naplo.tsv', None, self.gy)
        self.assertEqual((lanc, len(cserek)), ('versszam', 4))

    def test_u2_a_naplo_utolso_soraban_allo_egysoros_lista(self):
        self.lista('l.tsv', self.sorok[:1])
        self.naplo(self.sorok[:1])
        self.git('init', '-q')
        self.git('add', 'l.tsv', 'naplo.tsv')
        self.git('commit', '-q', '-m', 'x')
        self.assertEqual(self.terkep()[0], 0)
        kod, ki = self.koteg('--naplo', 'naplo.tsv', '--terkep', 'terkep.tsv')
        self.assertEqual(kod, 0, ki)

    def test_u3_masodik_generatoros_kotegsor(self):
        self.git('init', '-q')
        for i in range(3):
            self.szoveg('l.tsv', 'a\tb\n%d\t2\n' % i)
            self.git('add', 'l.tsv')
            self.git('commit', '-q', '-m', str(i))
            if i:
                kod, ki = self.koteg('--generator', '--lanc', 'bdb_jel', '--commit', 'HEAD')
                self.assertEqual(kod, 0, ki)
        self.assertEqual(len(K.tsv_olvas(self.ut('koteg.tsv'))[1]), 2)
        self.assertEqual(self.koteg('--generator', '--lanc', 'bdb_jel', '--commit', 'HEAD')[0], 2)   # ugyanaz a commit
        self.szoveg('x.txt', 'x')
        self.git('add', 'x.txt')
        self.git('commit', '-q', '-m', 'mas')
        kod, ki = self.koteg('--generator', '--lanc', 'bdb_jel', '--commit', 'HEAD')                 # a lista nem változott
        self.assertEqual(kod, 2, ki)

    def test_u4_elvetett_alak_nem_javaslat(self):
        self.adattablak()
        sor = self.alap_sor('bdb_pr/nyitott_konyvfeloldas.tsv', [dict(
            strong='H1', szakasz='4', hibas_alak='angol', javitott_alak='rossz', itelet='mai_alak_jo', ok='o')])[0]
        self.assertEqual((sor['javasolt_uj'], sor['elvetett_uj']), ('-', 'rossz'))
        kotes = self.alap_sor('bdb_pr/nyitott_kotesek.tsv', [dict(
            nyelv='en', strong='H1', hely='4', mai_alak='angol', elvetett_kotes='rossz', ok='o')])[0]
        self.assertEqual((kotes['javasolt_uj'], kotes['elvetett_uj']), ('-', 'rossz'))
        masik = dict(kotes, javasolt_uj='rossz', elvetett_uj='-')
        K.elvetett_kivesz([kotes, masik])
        self.assertEqual((masik['javasolt_uj'], masik['elvetett_uj']), ('-', 'rossz'))

    def test_u5_szarmaztatott_tabla_nem_celhely_es_nem_okoz_ketertelmuseget(self):
        sorok = [dict(nyelv='magyar', strong='H1', szakasz='4', mai_alak='magyar', elvetett_alak='x', osztaly='o',
                      ok='o', javasolt_alak='m', tanu_idezet='t')]
        self.adattablak()
        sor = self.alap_sor('bdb_pr/nyitott_cserek.tsv', sorok)[0]
        self.assertEqual((sor['tabla'], sor['helyezheto']), ('adat/forditasok.tsv', 'igen'))
        rafe = self.alap_sor('bdb_pr/nyitott_rafe.tsv', [dict(
            nyelv='magyar', strong='H1', cella='4/szakasz_hu', mai_alak='magyar', regi_megjelenites='x', db='1')])[0]
        self.assertEqual((rafe['tabla'], rafe['helyezheto']), ('adat/forditasok.tsv', 'igen'))
        self.adattablak(generalt=False)                                          # kézi tábla továbbra is célhely
        self.assertIn('bdb_szakasz_hu', self.alap_sor('bdb_pr/nyitott_cserek.tsv', sorok)[0]['tabla'])

    def test_u6_a_helyoszlopok_egyutt_allnak(self):
        self.adattablak(generalt=False)
        sor = self.alap_sor('bdb_pr/nyitott_kieg.tsv', [dict(
            nyelv='angol, magyar', strong='H1', szakasz='4', mai='nincs ilyen', javasolt='j', ok='o', tanu='t')])[0]
        self.assertEqual(len({len(sor[m].split(' ;; ')) for m in ('tabla', 'kulcs', 'mezo')}), 1)

    def test_u7_a_terkep_a_commitot_rogziti_nem_az_agnevet(self):
        self.git('init', '-q')
        self.git('add', 'l.tsv', 'naplo.tsv')
        self.git('commit', '-q', '-m', 'x')
        self.git('branch', 'lista-ag')
        self.assertEqual(self.terkep('--ref', 'lista-ag')[0], 0)
        self.git('branch', '-D', 'lista-ag')
        self.dontes_jo()
        kod, ki = self.kapu()
        self.assertEqual(kod, 0, ki)

    def test_u8_visszatero_regi_alak(self):
        egy = dict(lsor(1, regi='x', uj='y'), indok='elso')
        vissza = dict(lsor(1, regi='z', uj='x'), indok='vissza')
        ujra = dict(lsor(1, regi='x', uj='y'), indok='masodik')
        self.lista('l.tsv', [egy, vissza, ujra])
        self.naplo([egy, vissza, ujra])
        kod, ki = self.terkep()
        self.assertEqual(kod, 0, ki)

    def test_u9_terkepsor_nelkuli_par_is_hianyzik(self):
        cserek = [dict(azon='p-1', ok='szorend', tanuk='TAHOT::x', proveniencia='')]
        nelkul, _t, _i, hiany = K.ellenoriz_adat([('p', cserek)], [], set())
        self.assertEqual((nelkul, sum(hiany.values())), (['p-1'], 1))

    def test_potlas_listasorhoz_es_visszavonthoz(self):
        naplo = [dict(r, azon='bdb_pr-%05d' % i, lanc='bdb_pr', fajta='csere', pozicio='1', vonatkozik='')
                 for i, r in enumerate(self.sorok, 1)]
        vissza = dict(naplo[3], azon='bdb_pr-00009', fajta='visszavonas', vonatkozik='bdb_pr-00004')
        self.tabla('b/naplo.tsv', NAPLO_FEJ, naplo + [vissza], ['# BEOLVASZTÁSI NAPLÓ | lanc=bdb_pr | alap=' + 'a' * 40])
        self.tabla('b/at.tsv', ('vegleges_azon', 'korabbi_azon'),
                   [dict(vegleges_azon=s['azon'], korabbi_azon=s['azon']) for s in naplo[:2]])
        potlas = ['potlas', '--naplo', 'b/naplo.tsv', '--alap-terkep', 'b/at.tsv', '--lista', 'l.tsv',
                  '--ki', self.ut('kt.tsv')]
        self.lista('l.tsv', [self.sorok[2]])
        kod, ki = self.futtat(*potlas)
        self.assertEqual(kod, 0, ki)
        sorok = [r for _n, r in K.tsv_olvas(self.ut('kt.tsv'))[1]]
        self.assertEqual([(r['naplo_azon'], r['lista_fajl'], r['lista_sor']) for r in sorok],
                         [('bdb_pr-00003', 'l.tsv', '2'), ('bdb_pr-00004', 'visszavont', '-')])
        self.dontes([dict(lanc='bdb_pr', ok='szorend', csoport='SZS', dontesszam='D1', mondat_helye='-')])
        kapu = ['ellenoriz', '--naplo', 'b/naplo.tsv', '--terkep', 'b/at.tsv', '--terkep', 'kt.tsv',
                '--dontes', 'dontes.tsv']
        kod, ki = self.futtat(*kapu)
        self.assertEqual(kod, 0, ki)
        self.lista('l.tsv', [self.sorok[2], lsor(9)])                            # idegen listasor: megáll
        self.assertEqual(self.futtat(*potlas)[0], 2)


class Ellenor1514Nyitott(Alap):
    beallit, nyitott = Nyitott.beallit, Nyitott.nyitott

    def test_09_tobbszor_allo_regi_alak_nem_egyertelmu(self):
        self.beallit()
        K.tsv_ir(self.ut('t.tsv'), ('strong', 'sorszam', 'szoveg'), [dict(strong='H1', sorszam='1', szoveg='régi régi')])
        self.assertEqual(self.nyitott()[0], 0)
        s = [r for _n, r in K.tsv_olvas(self.ut('ki.tsv'))[1]]
        self.assertEqual(s[0]['helyezheto'], 'nem_egyertelmu')

    def test_12_elgepelt_celtabla_vagy_oszlop_bukik(self):
        self.beallit()
        for mezo, ertek in (('tabla', 'elgepelt.tsv'), ('mezo', 'nincs_ilyen_oszlop')):
            self.beallit()
            with open(self.ut('b.json'), encoding='utf-8') as f:
                b = json.load(f)
            b['fajlok'][0]['mezok'][mezo] = ertek
            with open(self.ut('b.json'), 'w', encoding='utf-8') as f:
                json.dump(b, f)
            self.assertEqual(self.nyitott()[0], 2, mezo)

    def _alap(self, nev, fej, sorok):
        b = next(x for x in K.ALAP_BEALLITAS if x['fajl'].endswith(nev))
        os.makedirs(os.path.dirname(self.ut(b['fajl'])), exist_ok=True)
        K.tsv_ir(self.ut(b['fajl']), fej, sorok)
        os.makedirs(self.ut('adat'), exist_ok=True)
        K.tsv_ir(self.ut('adat/bdb_szakaszok.tsv'), ('strong', 'sorszam', 'szoveg'),
                 [dict(strong='H1', sorszam='4', szoveg='angol')])
        K.tsv_ir(self.ut('adat/forditasok.tsv'), ('szotar', 'strong', 'jelentes_szam', 'mezo', 'forditas_hu'),
                 [dict(szotar='BDB', strong='H1', jelentes_szam='sz4', mezo='forditas_hu', forditas_hu='magyar')])
        K.tsv_ir(self.ut('adat/bdb_szakasz_hu.tsv'), ('strong', 'sorszam', 'szoveg_hu'),
                 [dict(strong='H1', sorszam='4', szoveg_hu='masik')])
        return K.nyitott_fajl(b, self.gy, K.Tablak(self.gy))[0]

    def test_10_magyar_bdb_sor_a_forditastablara(self):
        sor = self._alap('bdb_igehely/nyitott.tsv', ('csoport', 'strong', 'sorszam', 'hanyadik', 'regi', 'uj', 'ok',
                                                     'tanuk'),
                         [dict(csoport='KOT', strong='H1', sorszam='sz4/forditas_hu', hanyadik='1', regi='magyar',
                               uj='m', ok='o', tanuk='t')])[0]
        self.assertEqual((sor['tabla'], sor['helyezheto'], sor['elofordulas']), ('adat/forditasok.tsv', 'igen', '1'))

    def test_11_bdb_pr_lanc(self):
        nevek = {x['fajl'].rsplit('/', 1)[-1] for x in K.ALAP_BEALLITAS if x['lanc'] == 'bdb_pr'}
        self.assertEqual(nevek, {'nyitott_%s.tsv' % n for n in ('cserek', 'kieg', 'konyvfeloldas', 'kotesek', 'rafe',
                                                                'szorend_atrendez')})
        sor = self._alap('bdb_pr/nyitott_rafe.tsv', ('nyelv', 'strong', 'cella', 'mai_alak', 'regi_megjelenites', 'db'),
                         [dict(nyelv='magyar', strong='H1', cella='sz4/forditas_hu', mai_alak='magyar',
                               regi_megjelenites='x', db='1')])[0]
        self.assertEqual((sor['lanc'], sor['tabla'], sor['helyezheto']), ('bdb_pr', 'adat/forditasok.tsv', 'igen'))


class DontesTerkep(unittest.TestCase):
    """13–18. tétel: a repó döntéstérképe."""

    @classmethod
    def setUpClass(cls):
        gy = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        cls.gy = gy
        cls.sorok = [r for _n, r in K.tsv_olvas('naplok/BEOLVASZTAS/dontes_terkep.tsv', None, gy)[1]]
        cls.d = {(r['lanc'], r['ok'], r['csoport']): r for r in cls.sorok}

    def szam(self, *kulcs):
        return self.d[kulcs]['dontesszam']

    def test_13_kezi44(self):
        self.assertEqual(self.szam('bdb_igehely', 'igehely', 'KEZI44'), 'D86')

    def test_14_kh(self):
        self.assertEqual(self.szam('kh', 'KH_KIESIK', 'HunKar+MEK'), 'DT650')
        self.assertEqual(self.szam('kh', 'KH_JELOLT', 'HunKar+MEK'), 'DT650')
        self.assertEqual(self.szam('kh', 'KH_MEK_UJ', 'MEK'), 'DT650, DT651')
        self.assertEqual(self.szam('kh', 'KH_KETTOZOTT', 'HunKar'), 'DT707')

    def test_15_lxx(self):
        self.assertEqual(self.szam('lxx', 'lxx_strong_masik_lemma', 'LXX_OS'), 'D56')

    def test_16_kisero(self):
        self.assertEqual(self.szam('bdb_igehely', 'igehely', 'KISERO'), 'D62')

    def test_17_ig44u(self):
        r = self.d[('bdb_igehely', 'igehely', 'IG44U')]
        self.assertEqual(r['dontesszam'], 'D96, D62')
        self.assertIn('H1984', r['mondat_helye'])

    def test_18_mondat_helye(self):
        for cs, resz in (('IG2K', 'KI23_5_dontesek.md'), ('IG2SZ', 'KI23_5_dontesek.md')):
            self.assertIn(resz, self.d[('bdb_igehely', 'igehely', cs)]['mondat_helye'])
        self.assertIn('KI23_5_dontesek.md', self.d[('bdb_igehely', 'szorend', 'SZSH')]['mondat_helye'])
        self.assertIn('egyedül is elég', self.d[('bdb_igehely', 'szorend', 'SZ87')]['mondat_helye'])

    def test_bdb_pr_naplo_kapuja_zold(self):
        ut = 'naplok/BEOLVASZTAS/'
        ki, hiba = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(hiba):
            kod = K.main(['ellenoriz', '--naplo', ut + 'bdb_pr/naplo.tsv', '--terkep', ut + 'bdb_pr/azon_terkep.tsv',
                          '--terkep', ut + 'bdb_pr/kisero_terkep.tsv', '--dontes', ut + 'dontes_terkep.tsv'])
        self.assertEqual(kod, 0, ki.getvalue() + hiba.getvalue())

    def test_minden_dontesazonosito_letezik(self):
        _van, hibak = K.dontes_hibak(self.sorok, K.dontes_azonositok(self.gy))
        self.assertEqual(hibak, [])


if __name__ == '__main__':
    unittest.main()
