#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: a `sornaplo.py` tesztje — szintetikus táblán és a valódi adat ideiglenes másolatán; a repóba nem ír.

    python naplok/BEOLVASZTAS/tobbi/teszt_sornaplo.py
"""
import collections
import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import sornaplo as N  # noqa: E402
sys.path.insert(0, os.path.join(N.ROOT, 'eszkozok', 'beolvaszto'))

REL = 't.tsv'
ALAP = ['fej', 'a\t1', 'b\t2', 'a\t1', 'c\t3']


def fut(*argv):
    """-> (kód, kimenet+hiba)."""
    ki = io.StringIO()
    with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(ki):
        kod = N.main(list(argv))
    return kod, ki.getvalue()


def bajt(ut):
    return N.olvas_bajt(ut)


def torol(hely, sor):
    return N.bejegyzes('sor_torles', REL, hely, sor, None, 'T', 'teszt', 'törlés', 'manual')


def beszur(hely, sor):
    return N.bejegyzes('sor_beszuras', REL, hely, None, sor, 'T', 'teszt', 'beszúrás', 'manual')


def modosit(hely, regi, uj):
    return N.bejegyzes('sor_modositas', REL, hely, regi, uj, 'T', 'teszt', 'módosítás', 'manual')


class Szintetikus(unittest.TestCase):
    def setUp(self):
        self._d = tempfile.TemporaryDirectory()
        self.addCleanup(self._d.cleanup)
        self.d = self._d.name
        self.tabla = os.path.join(self.d, REL)
        self.naplo = os.path.join(self.d, 'sn.tsv')
        self.ir_tabla(ALAP)
        self.n = 0

    def ir_tabla(self, sorok, eol='\n'):
        with open(self.tabla, 'wb') as f:
            f.write(N.tabla_bajt(sorok, eol))

    def lista(self, *sorok, eol='\n'):
        self.n += 1
        ut = os.path.join(self.d, 'l%d.tsv' % self.n)
        with open(ut, 'wb') as f:
            f.write(N.lista_szoveg('proba', REL, ALAP, eol, [dict(s) for s in sorok], 'teszt', 'teszt', 't').encode())
        return ut

    def alkalmaz(self, lista, ir=True):
        return fut('alkalmaz', lista, self.naplo, '--gyoker', self.d, *(['--ir'] if ir else []))

    def visszavon(self, azon, ir=True):
        return fut('visszavon', self.naplo, azon, '--indok', 'teszt', '--gyoker', self.d, *(['--ir'] if ir else []))

    def sorok(self):
        return N.olvas_tabla(self.tabla)[0]

    def rendben(self):
        kod, ki = fut('ellenoriz', self.naplo, '--gyoker', self.d)
        self.assertEqual(kod, 0, ki)

    def vegyes(self):
        return self.lista(torol('3', 'b\t2'), modosit('5', 'c\t3', 'c\t9'), beszur('5.1', 'x\t1'),
                          beszur('5.2', 'y\t\\"ő\\'), beszur('0.1', 'e\t0'))

    def test_proba_nem_ir(self):
        lista, elotte = self.vegyes(), bajt(self.tabla)
        for argv in ((lista, '--gyoker', self.d), ('proba', lista, '--gyoker', self.d)):
            kod, ki = fut(*argv)
            self.assertEqual(kod, 0, ki)
        self.assertEqual(self.alkalmaz(lista, ir=False)[0], 0)
        self.assertEqual(bajt(self.tabla), elotte)
        self.assertFalse(os.path.exists(self.naplo))
        self.assertEqual(self.alkalmaz(lista)[0], 0)
        t, n = bajt(self.tabla), bajt(self.naplo)
        self.assertEqual(self.visszavon('mind', ir=False)[0], 0)
        self.assertEqual((bajt(self.tabla), bajt(self.naplo)), (t, n))

    def test_torles_beszuras_modositas_es_visszavonas(self):
        elotte = bajt(self.tabla)
        kod, ki = self.alkalmaz(self.vegyes())
        self.assertEqual(kod, 0, ki)
        self.assertEqual(self.sorok(), ['e\t0', 'fej', 'a\t1', 'a\t1', 'c\t9', 'x\t1', 'y\t\\"ő\\'])
        self.rendben()
        naplo1, utana = bajt(self.naplo), bajt(self.tabla)
        # egy sor visszavonása (a törlésé), majd kétszer: hiba, írás nélkül
        self.assertEqual(self.visszavon('proba-00001')[0], 0)
        self.assertEqual(self.sorok(), ['e\t0', 'fej', 'a\t1', 'b\t2', 'a\t1', 'c\t9', 'x\t1', 'y\t\\"ő\\'])
        self.rendben()
        t, n = bajt(self.tabla), bajt(self.naplo)
        self.assertTrue(n.startswith(naplo1), 'a napló csak bővülhet')
        for azon in ('proba-00001', 'proba-00006', 'proba-09999'):
            self.assertEqual(self.visszavon(azon)[0], 1, azon)
        self.assertEqual((bajt(self.tabla), bajt(self.naplo)), (t, n))
        self.assertEqual(self.visszavon('mind')[0], 0)
        self.assertEqual(bajt(self.tabla), elotte)
        self.rendben()
        self.assertEqual(self.visszavon('mind')[0], 1)
        # újraalkalmazás visszavonás után ugyanazt adja
        self.assertEqual(self.alkalmaz(self.vegyes())[0], 0)
        self.assertEqual(bajt(self.tabla), utana)
        self.rendben()

    def test_beszurasok_sorrendje_ujraalkalmazas_utan(self):
        lista = self.lista(beszur('5.1', 'x'), beszur('5.2', 'y'))
        self.assertEqual(self.alkalmaz(lista)[0], 0)
        self.assertEqual(self.visszavon('proba-00001')[0], 0)
        self.assertEqual(self.alkalmaz(self.lista(beszur('5.1', 'x')))[0], 0)
        self.assertEqual(self.sorok()[-2:], ['x', 'y'])

    def test_kettozott_sorbol_a_megnevezett_peldany(self):
        for hely, vart in (('4', ['fej', 'a\t1', 'b\t2', 'c\t3']), ('2', ['fej', 'b\t2', 'a\t1', 'c\t3'])):
            self.ir_tabla(ALAP)
            if os.path.exists(self.naplo):
                os.remove(self.naplo)
            self.assertEqual(self.alkalmaz(self.lista(torol(hely, 'a\t1')))[0], 0)
            self.assertEqual(self.sorok(), vart)
            self.assertEqual(self.visszavon('proba-00001')[0], 0)
            self.assertEqual(self.sorok(), ALAP)

    def test_elavult_es_ketertelmu_megall(self):
        elotte = bajt(self.tabla)
        for lista, szo in ((self.lista(torol('3', 'b\t9')), 'elavult'),
                           (self.lista(torol('2', 'b\t2')), 'elavult'),
                           (self.lista(torol('', 'a\t1')), 'kétértelmű'),
                           (self.lista(torol('', 'z')), 'elavult hash'),
                           (self.lista(torol('3', 'b\t2'), modosit('3', 'b\t2', 'b\t5')), 'már törli'),
                           (self.lista(beszur('9.1', 'x')), 'kívül')):
            kod, ki = self.alkalmaz(lista)
            self.assertEqual(kod, 1, ki)
            self.assertIn(szo, ki)
        self.assertEqual(bajt(self.tabla), elotte)
        self.assertFalse(os.path.exists(self.naplo))
        # egyetlen előfordulású sor üres hellyel is egyértelmű
        egy = self.lista(torol('', 'b\t2'))
        self.ir_tabla(ALAP + ['d\t4'])
        kod, ki = self.alkalmaz(egy)
        self.assertEqual(kod, 1, ki)
        self.assertIn('elavult lista', ki)
        self.assertEqual(fut('ujramer', egy, '--gyoker', self.d)[0], 1)
        self.ir_tabla(ALAP)
        self.assertEqual(self.alkalmaz(egy)[0], 0)
        self.assertEqual(self.alkalmaz(egy)[0], 1, 'kétszer ugyanaz a lista')

    def test_naplon_kivuli_modositast_eszreveszi(self):
        self.assertEqual(self.alkalmaz(self.lista(torol('3', 'b\t2')))[0], 0)
        self.ir_tabla(['fej', 'a\t1', 'a\t1', 'c\t4'])
        naplo = bajt(self.naplo)
        self.assertEqual(fut('ellenoriz', self.naplo, '--gyoker', self.d)[0], 1)
        self.assertEqual(self.visszavon('proba-00001')[0], 1)
        self.assertEqual(bajt(self.naplo), naplo)

    def test_crlf_sorveg_marad(self):
        self.ir_tabla(ALAP, '\r\n')
        elotte = bajt(self.tabla)
        self.assertEqual(self.alkalmaz(self.lista(beszur('5.1', 'x'), eol='\r\n'))[0], 0)
        self.assertEqual(bajt(self.tabla), elotte + b'x\r\n')
        self.assertEqual(self.visszavon('mind')[0], 0)
        self.assertEqual(bajt(self.tabla), elotte)


    def test_kozos_naploalak(self):
        """A naplót a közös beolvasztó naplóolvasója is olvassa, saját sornaplóként."""
        import beolvaszt as B
        self.assertEqual(N.NAPLO_OSZLOPOK, B.NAPLO_OSZLOPOK)
        self.assertEqual(self.alkalmaz(self.vegyes())[0], 0)
        self.assertEqual(self.visszavon('mind')[0], 0)
        n = B.Naplo.olvas(self.naplo)
        self.assertEqual(n.fejmezok()['fajta'], B.SAJAT_SORNAPLO)
        self.assertEqual(n.fejmezok()['orzo'], N.ORZO)
        self.assertEqual(n.tablak(), {REL})
        self.assertEqual({s['fajta'] for s in n.sorok}, {'csere', 'visszavonas'})
        self.assertEqual(len(n.sorok), 10)


class AlapCommit(unittest.TestCase):
    """A lista `alap=` commitja a `--gyoker` fa történetéből jön (a független ellenőr 11. tétele)."""

    def git(self, g, *argv):
        return subprocess.run(['git', '-C', g, '-c', 'user.name=t', '-c', 'user.email=t@t'] + list(argv), check=True,
                              capture_output=True).stdout.decode().strip()

    def test_a_gyoker_fa_commitja(self):
        with tempfile.TemporaryDirectory() as g:
            ut = os.path.join(g, *REL.split('/'))
            os.makedirs(os.path.dirname(ut), exist_ok=True)
            with open(ut, 'wb') as f:
                f.write(b'a\tb\n1\t2\n')
            self.git(g, 'init', '-q')
            self.git(g, 'config', 'core.autocrlf', 'false')
            self.git(g, 'add', '-A')
            self.git(g, 'commit', '-qm', 'alap')
            self.assertEqual(N.alap_commit(REL, gyoker=g), self.git(g, 'rev-parse', 'HEAD'))
            with open(ut, 'ab') as f:
                f.write(b'3\t4\n')
            with self.assertRaisesRegex(N.Hiba, 'eltér az utolsó módosító commitban'):
                N.alap_commit(REL, gyoker=g)


def beirt_naplo(lanc):
    """A repóban álló (beírt) sornapló útja, vagy None."""
    ut = os.path.join(N.ROOT, 'naplok', 'BEOLVASZTAS', lanc, 'naplo.tsv')
    return ut if os.path.isfile(ut) else None


class Valodi(unittest.TestCase):
    """A repó tábláinak ideiglenes másolatán. Beírás után (a lánc naplója megvan) a lista már nem alkalmazható: akkor a
    teszt a naplót méri, és a teljes visszavonással visszakapott táblát veti össze a napló `alap` commitjának táblájával."""

    def setUp(self):
        self._d = tempfile.TemporaryDirectory()
        self.addCleanup(self._d.cleanup)
        self.d = self._d.name

    def masol(self, rel):
        ut = os.path.join(self.d, *rel.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        shutil.copyfile(os.path.join(N.ROOT, *rel.split('/')), ut)
        return ut

    def kor(self, lista, tarolt):
        """alkalmaz + ellenoriz; a tárolt lista (ha van) a mai fán bájtra ugyanez. -> (tábla, napló, alap-bájtok)."""
        if os.path.exists(tarolt):
            self.assertEqual(bajt(lista), bajt(tarolt), 'a tárolt lista elavult')
        tabla = os.path.join(self.d, *N.lista_olvas(lista)[0]['tabla'].split('/'))
        naplo, alap = os.path.join(self.d, 'sn.tsv'), bajt(tabla)
        for argv in (('alkalmaz', lista, naplo, '--ir'), ('ellenoriz', naplo)):
            kod, ki = fut(*argv, '--gyoker', self.d)
            self.assertEqual(kod, 0, ki)
        return tabla, naplo, alap

    def vissza(self, tabla, naplo, alap):
        elotte = bajt(naplo)
        for argv in (('visszavon', naplo, 'mind', '--indok', 'teszt', '--ir'), ('ellenoriz', naplo)):
            kod, ki = fut(*argv, '--gyoker', self.d)
            self.assertEqual(kod, 0, ki)
        self.assertEqual(bajt(tabla), alap)
        self.assertTrue(bajt(naplo).startswith(elotte))

    def beiras_utan(self, lanc):
        naplo = beirt_naplo(lanc)
        fej = N.naplo_olvas(naplo)[0]
        self.assertEqual(fej['lanc'], lanc)
        tabla = self.masol(fej['tabla'])
        masolat = os.path.join(self.d, 'sn.tsv')
        shutil.copyfile(naplo, masolat)
        for argv in (('ellenoriz', masolat), ('visszavon', masolat, 'mind', '--indok', 'teszt', '--ir'),
                     ('ellenoriz', masolat)):
            kod, ki = fut(*argv, '--gyoker', self.d)
            self.assertEqual(kod, 0, ki)
        alap = subprocess.run(['git', '-C', N.ROOT, 'show', '%s:%s' % (fej['alap'], fej['tabla'])], check=True,
                              capture_output=True).stdout
        self.assertEqual(bajt(tabla), alap)

    def test_kh(self):
        if beirt_naplo('karoli_kh'):
            return self.beiras_utan('karoli_kh')
        import karoli_kh_szuro as K
        rel = 'konkordancia/Karoli_kereszthivatkozasok.tsv'
        self.masol(rel)
        lista = os.path.join(self.d, 'kh.tsv')
        kod, ki = fut('lista', 'kh', '--ki', lista, '--gyoker', self.d)
        self.assertEqual(kod, 0, ki)

        def lanc(ut):
            eredeti = K.NYERS
            K.NYERS, K._NYERS_SOROK = ut, None
            try:
                jo = K.egyedi(K._nyers_sorok() + K.mek_sorok())
                jo = [r for r in jo if K.elfogad(r['Igehely'], r['Kapcsolódó igehely'])]
                return ''.join('\t'.join(r[o] for o in N.KH_FEJ) + '\n' for r in jo).encode()
            finally:
                K.NYERS, K._NYERS_SOROK = eredeti, None

        elotte = lanc(os.path.join(self.d, *rel.split('/')))
        tabla, naplo, alap = self.kor(lista, os.path.join(ITT, 'kh_sorlista.tsv'))
        sorok = N.olvas_tabla(tabla)[0]
        self.assertEqual(len(sorok) - 1, 23979)
        db = collections.Counter(tuple(s.split('\t')[:2]) for s in sorok[1:])
        self.assertEqual([k for k, v in db.items() if v > 1], [], 'kettőzött STEP-kulcs')
        self.assertEqual(lanc(tabla), elotte, 'a fogyasztói lánc kimenete (sorrenddel) változott')
        self.vissza(tabla, naplo, alap)

    def test_hid(self):
        if beirt_naplo('lxx_hid'):
            return self.beiras_utan('lxx_hid')
        import lxx_strong_javitas as L
        self.masol('adat/kulso/lxx_bridge.tsv')
        tokenek = os.path.join(self.d, 'tok.tsv')
        self.assertEqual(fut('tokenek', '--ki', tokenek)[0], 0)
        self.assertEqual(len(N.tokenek_olvas(tokenek)), 89)
        lista = os.path.join(self.d, 'hid.tsv')
        kod, ki = fut('lista', 'hid', '--tokenek', tokenek, '--ki', lista, '--gyoker', self.d)
        self.assertEqual(kod, 0, ki)
        tabla, naplo, alap = self.kor(lista, os.path.join(ITT, 'hid_sorlista.tsv'))
        vart = N.hid_szamol(N.ROOT, N.tokenek_olvas(tokenek))[0]
        self.assertEqual(N.olvas_tabla(tabla)[0][1:],
                         ['\t'.join((r['hebrew_strong'], r['greek_strong'], r['count'])) for r in vart])
        self.assertIs(L.macula_tokenek.__module__, L.__name__, 'a csere visszaállt')
        self.vissza(tabla, naplo, alap)


if __name__ == '__main__':
    unittest.main()
