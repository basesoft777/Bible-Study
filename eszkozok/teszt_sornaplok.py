#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Őrző teszt a KI23.3 saját sornaplóihoz (`beolvaszt.py` `SAJAT_SORNAPLOK`): az utómérés ezeket nem a tanúkapuval, hanem
ezzel a teszttel méri, ezért a teszt a naplót és a mai táblát veti össze.

- `lsj_uritett` (cellanapló): a naplósorok az `alap` commit celláiból indulva sorban lejátszhatók, és a mai cella a
  végállapot; az `ok` mindig `lsj_potszoveg_torles`, a csere új értéke üres.
- `karoli_kh`, `lxx_hid` (sorműveletek, `naplok/BEOLVASZTAS/tobbi/sornaplo.py`): a mai tábla = alap + élő naplósorok,
  bájtra, és a visszafejtett alap az `alap` commit táblája.

Hiányzó naplónál sem marad őrizetlen a beírás (a napló törlése nem némíthatja el az őrt):
- kiürítés: üres cella csak a `lsj_potszoveg_csere.tsv` listáján állhat, és napló nélkül ott sem; a listán kívüli, a lista
  `alap` commitjához képest kiürült cella bukás;
- sorműveletek: a sorlista (`kh_sorlista.tsv`, `hid_sorlista.tsv`) minden törlendő / módosítandó régi sora annyi példányban
  áll a mai táblában, ahányban a lista `alap` commitjában.
Naplóval: minden kiürítő naplósor kulcsa a listán áll, és a listán kívül egy cella sem ürülhetett ki a napló alapja óta.

    python eszkozok/teszt_sornaplok.py
"""
import collections
import contextlib
import hashlib
import io
import os
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _ut in (os.path.join(GYOKER, 'eszkozok'), os.path.join(GYOKER, 'eszkozok', 'beolvaszto'),
            os.path.join(GYOKER, 'naplok', 'BEOLVASZTAS', 'tobbi')):
    if _ut not in sys.path:
        sys.path.insert(0, _ut)
import beolvaszt as B  # noqa: E402
import sornaplo as N  # noqa: E402

ORZO = 'eszkozok/teszt_sornaplok.py'
LSJ = 'konkordancia/LSJ_teljes.tsv'
LSJ_MEZO = 'Teljes_szocikk'
LSJ_OK = 'lsj_potszoveg_torles'
LSJ_LISTA = 'naplok/BEOLVASZTAS/tobbi/lsj_potszoveg_csere.tsv'
SORLANCOK = {'karoli_kh': 'konkordancia/Karoli_kereszthivatkozasok.tsv', 'lxx_hid': 'adat/kulso/lxx_bridge.tsv'}
SORLISTAK = {'karoli_kh': 'naplok/BEOLVASZTAS/tobbi/kh_sorlista.tsv',
             'lxx_hid': 'naplok/BEOLVASZTAS/tobbi/hid_sorlista.tsv'}


def _ut(gyoker, rel):
    return os.path.join(gyoker, *rel.split('/'))


def _naplo_ut(gyoker, lanc):
    return _ut(gyoker, 'naplok/BEOLVASZTAS/%s/naplo.tsv' % lanc)


def _fej_hiba(n, lanc):
    f = n.fejmezok()
    if n.lanc != lanc or f.get('fajta') != B.SAJAT_SORNAPLO or f.get('orzo') != ORZO:
        return '%s: a napló fejléce nem ennek az őrnek a saját sornaplója' % lanc
    return None


def kiuritesi_lista(gyoker):
    """-> (a kiürítésre szánt cellák kulcsai, a lista `alap` commitja vagy None); hiányzó listánál (None, None)."""
    ut = _ut(gyoker, LSJ_LISTA)
    if not os.path.isfile(ut):
        return None, None
    bajtok = B.fajl_bajtok(ut)
    kulcsok = [r['kulcs'] for r in B.tsv_sorok(bajtok, B.CSERE_OSZLOPOK, LSJ_LISTA, zaro=B.CSERE_ZARO)]
    cim = bajtok.decode('utf-8-sig').split('\n')[0].rstrip('\r')
    fej = N.fejmezok(cim) if cim.startswith('#') else {}
    return set(kulcsok), fej.get('alap')


def _cellak(tabla):
    """{kulcs: cella} a LSJ-táblából."""
    return {'Strong_padded=' + tabla.cella(i, 'Strong_padded'): tabla.cella(i, LSJ_MEZO) for i in tabla.adat_sorok()}


def _listan_kivul_urult(gyoker, sha, mai, lista):
    """A mai üres cellák, amelyek a `sha` commitban nem voltak üresek, és nincsenek a kiürítési listán."""
    B.alap_ellenoriz(gyoker, sha)
    alap = _cellak(B.Tablak(gyoker, B.git_olvaso(gyoker, sha)).tabla(LSJ))
    return [k for k, v in _cellak(mai).items() if v == '' and alap.get(k, '') != '' and k not in lista]


def uritett_hiba(gyoker):
    """A `lsj_uritett` lánc hibája, vagy None."""
    lanc = 'lsj_uritett'
    ut = _naplo_ut(gyoker, lanc)
    mai = B.Tablak(gyoker).tabla(LSJ)
    lista, lista_alap = kiuritesi_lista(gyoker)
    if not os.path.isfile(ut):
        if lista is None:
            return None
        ures = []
        for k in sorted(lista):
            i = mai.keres_mind(B.kulcs_bont(k))
            if len(i) == 1 and mai.cella(i[0], LSJ_MEZO) == '':
                ures.append(k)
        if ures:
            return '%d kiürített LSJ-cella napló nélkül (%s …)' % (len(ures), ', '.join(ures[:3]))
        if not lista_alap:
            return '%s: a kiürítési lista fejlécében nincs `alap=`' % lanc
        sha, naplosorok = lista_alap, []
    else:
        n = B.Naplo.olvas(ut)
        baj = _fej_hiba(n, lanc)
        if baj:
            return baj
        if lista is None:
            return '%s: a kiürítési lista hiányzik (%s): a naplósorok nem ellenőrizhetők' % (lanc, LSJ_LISTA)
        B.alap_ellenoriz(gyoker, n.alap)
        sha, naplosorok = n.alap, n.sorok
    alap = B.Tablak(gyoker, B.git_olvaso(gyoker, sha)).tabla(LSJ) if naplosorok else None
    cellak = {}
    for s in naplosorok:
        if (s['tabla'], s['mezo']) != (LSJ, LSJ_MEZO) or s['ok'] != LSJ_OK or \
                s['fajta'] not in ('csere', 'visszavonas'):
            return '%s: %s: nem kiürítő naplósor' % (lanc, s['azon'])
        if s['fajta'] == 'csere' and s['uj'] != '':
            return '%s: %s: a kiürítés új értéke nem üres' % (lanc, s['azon'])
        k = s['kulcs']
        if k not in lista:
            return '%s: %s: a kulcs nincs a kiürítési listán (%s)' % (lanc, s['azon'], k)
        most = cellak[k] if k in cellak else alap.cella(alap.keres(k), LSJ_MEZO)
        if most != s['regi']:
            return '%s: %s: a `regi` nem a cella előző állapota (%s)' % (lanc, s['azon'], k)
        cellak[k] = s['uj']
    elter = [k for k, v in cellak.items() if mai.cella(mai.keres(k), LSJ_MEZO) != v]
    if elter:
        return '%s: %d cella eltér a naplótól (%s …)' % (lanc, len(elter), ', '.join(elter[:3]))
    kivul = _listan_kivul_urult(gyoker, sha, mai, lista)
    if kivul:
        return '%s: %d cella a kiürítési listán kívül üres (%s …)' % (lanc, len(kivul), ', '.join(kivul[:3]))
    return None


def lista_hiba(gyoker, lanc, tabla):
    """Napló nélkül: a sorlista törlendő / módosítandó régi sorai mind a mai táblában állnak-e, annyi példányban, ahányban
    a lista `alap` commitjának táblájában? Hiba, vagy None (hiányzó listánál is None)."""
    ut = _ut(gyoker, SORLISTAK[lanc])
    if not os.path.isfile(ut):
        return None
    try:
        fej, sorok = N.lista_olvas(ut)
        if fej['tabla'] != tabla:
            return '%s: a sorlista nem a(z) %s táblához tartozik' % (lanc, tabla)
        regiek = [N.dekod(e['regi']) for e in sorok if e['muvelet'] != 'sor_beszuras']
        mai = collections.Counter(N.olvas_tabla(_ut(gyoker, tabla))[0])
        B.alap_ellenoriz(gyoker, fej['alap'])
        alapszoveg = B.git_olvaso(gyoker, fej['alap'])(tabla).decode('utf-8')
    except (B.Hiba, N.Hiba, OSError, UnicodeDecodeError) as e:
        return '%s: %s' % (lanc, e)
    alap = collections.Counter(x.rstrip('\r') for x in alapszoveg.split('\n'))
    hiany = [r for r in dict.fromkeys(regiek) if not alap[r] or mai[r] < alap[r]]
    if hiany:
        return '%s: napló nélkül a sorlista %d régi sora hiányzik a mai táblából (pl. %r)' % (
            lanc, len(hiany), hiany[0][:60])
    return None


def sorlanc_hiba(gyoker, lanc, tabla):
    """A sorműveletes sornapló hibája, vagy None."""
    ut = _naplo_ut(gyoker, lanc)
    if not os.path.isfile(ut):
        return lista_hiba(gyoker, lanc, tabla)
    try:
        n = B.Naplo.olvas(ut)
        baj = _fej_hiba(n, lanc)
        if baj:
            return baj
        B.alap_ellenoriz(gyoker, n.alap)
        fej = N.allapot(gyoker, ut)[0]
        if fej['tabla'] != tabla or n.tablak() - {tabla}:
            return '%s: a napló nem a(z) %s táblát írja' % (lanc, tabla)
        if hashlib.sha256(B.git_olvaso(gyoker, n.alap)(tabla)).hexdigest() != fej['alap_sha256']:
            return '%s: a napló alapja nem az `alap` commit táblája' % lanc
    except (B.Hiba, N.Hiba, OSError) as e:
        return '%s: %s' % (lanc, e)
    return None


class Repo(unittest.TestCase):
    """A repó mai állapota."""

    def test_listak_megvannak(self):
        """A listák nélkül a napló nélküli ág semmit nem mérne."""
        for rel in (LSJ_LISTA,) + tuple(SORLISTAK.values()):
            self.assertTrue(os.path.isfile(_ut(GYOKER, rel)), rel)

    def test_kiurites(self):
        self.assertIsNone(uritett_hiba(GYOKER))

    def test_sorlancok(self):
        for lanc, tabla in SORLANCOK.items():
            self.assertIsNone(sorlanc_hiba(GYOKER, lanc, tabla), lanc)


class Ellenpelda(unittest.TestCase):
    """Ideiglenes repón: a jó állapot átmegy, a naplón kívüli módosítás és a napló nélküli ürítés bukik."""

    def setUp(self):
        self._d = tempfile.TemporaryDirectory()
        self.addCleanup(self._d.cleanup)
        self.g = self._d.name
        self.ir(LSJ, 'Strong_padded\t%s\nG0001\tx pótszöveg\nG0002\ty\n' % LSJ_MEZO)
        self.ir(SORLANCOK['lxx_hid'], 'hebrew_strong\tgreek_strong\tcount\nH1\tG1\t2\nH2\tG2\t3\n')
        for argv in (['init', '-q'], ['add', '-A'],
                     ['-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'alap']):
            subprocess.run(['git', '-C', self.g] + argv, check=True, capture_output=True)
        self.sha = subprocess.run(['git', '-C', self.g, 'rev-parse', 'HEAD'], check=True,
                                  capture_output=True).stdout.decode().strip()

    def ir(self, rel, szoveg):
        os.makedirs(os.path.dirname(_ut(self.g, rel)), exist_ok=True)
        with open(_ut(self.g, rel), 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def lista_ir(self, *kulcsok):
        """A kiürítési lista a temp repón, a fejlécben az alap committal."""
        regi = {'G0001': 'x pótszöveg', 'G0002': 'y'}
        self.ir(LSJ_LISTA, '# GENERÁLT: teszt | alap=%s\n' % self.sha + '\t'.join(B.CSERE_OSZLOPOK) + '\n' + ''.join(
            '\t'.join((LSJ, 'Strong_padded=' + k, LSJ_MEZO, '1/1', regi[k], '', LSJ_OK, '-', 't', 'manual')) + '\n'
            for k in kulcsok))

    def lsj(self, g1, g2):
        self.ir(LSJ, 'Strong_padded\t%s\nG0001\t%s\nG0002\t%s\n' % (LSJ_MEZO, g1, g2))

    def naplo_ir(self, *sorok):
        """sorok: (kulcs, régi) párok — egy-egy kiürítő naplósor."""
        adat = []
        for n, (k, regi) in enumerate(sorok, 1):
            sor = dict(azon='lsj_uritett-%05d' % n, lanc='lsj_uritett', fajta='csere', tabla=LSJ, kulcs='Strong_padded=' + k,
                       mezo=LSJ_MEZO, pozicio='0', regi=regi, uj='', ok=LSJ_OK, tanuk='-', indok='t',
                       proveniencia='manual', vonatkozik='')
            adat.append('\t'.join(sor[o] for o in B.NAPLO_OSZLOPOK) + '\n')
        self.ir('naplok/BEOLVASZTAS/lsj_uritett/naplo.tsv', '%s | lanc=lsj_uritett | alap=%s | fogyasztó nem olvassa | '
                'fajta=%s | orzo=%s\n%s\n%s' % (B.NAPLO_CIM, self.sha, B.SAJAT_SORNAPLO, ORZO,
                                                '\t'.join(B.NAPLO_OSZLOPOK), ''.join(adat)))

    def test_kiurites(self):
        self.lista_ir('G0001')
        self.assertIsNone(uritett_hiba(self.g))
        self.naplo_ir(('G0001', 'x pótszöveg'))
        self.assertIn('eltér', uritett_hiba(self.g))                    # napló van, a cella még a régi
        self.lsj('', 'y')
        self.assertIsNone(uritett_hiba(self.g))
        os.remove(_naplo_ut(self.g, 'lsj_uritett'))
        self.assertIn('napló nélkül', uritett_hiba(self.g))

    def test_listan_kivuli_naplosor_bukik(self):
        """Az ellenőr 5. ellenpéldája: a nem kiürítésre szánt cella kiürítve, hozzá egy naplósor is."""
        self.lista_ir('G0001')
        self.lsj('', '')
        self.naplo_ir(('G0001', 'x pótszöveg'), ('G0002', 'y'))
        self.assertIn('nincs a kiürítési listán', uritett_hiba(self.g))

    def test_listan_kivuli_ures_cella_naplo_nelkuli_sorral(self):
        self.lista_ir('G0001')
        self.lsj('', '')
        self.naplo_ir(('G0001', 'x pótszöveg'))
        self.assertIn('listán kívül üres', uritett_hiba(self.g))

    def test_listan_kivuli_ures_cella_naplo_nelkul(self):
        self.lista_ir('G0001')
        self.assertIsNone(uritett_hiba(self.g))
        self.lsj('x pótszöveg', '')
        self.assertIn('listán kívül üres', uritett_hiba(self.g))

    def sorlista_ir(self, lanc, rel, alap, *sorok):
        with open(_ut(self.g, SORLISTAK[lanc]), 'wb') as f:
            f.write(N.lista_szoveg('hid', rel, alap, '\n', list(sorok), 's', 'f', 'hid', commit=self.sha).encode('utf-8'))

    def test_sorlanc(self):
        rel, lanc = SORLANCOK['lxx_hid'], 'lxx_hid'
        alap = ['hebrew_strong\tgreek_strong\tcount', 'H1\tG1\t2', 'H2\tG2\t3']
        os.makedirs(os.path.dirname(_ut(self.g, SORLISTAK[lanc])), exist_ok=True)
        self.sorlista_ir(lanc, rel, alap, N.bejegyzes('sor_modositas', rel, '2', alap[1], 'H1\tG1\t9', 'T', 't', 't',
                                                      'manual'))
        self.assertIsNone(sorlanc_hiba(self.g, lanc, rel))               # beírás előtt, napló nélkül
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(N.main(['alkalmaz', _ut(self.g, SORLISTAK[lanc]), _naplo_ut(self.g, lanc), '--ir', '--gyoker',
                                     self.g]), 0)
        self.assertIsNone(sorlanc_hiba(self.g, lanc, rel))
        os.remove(_naplo_ut(self.g, lanc))
        self.assertIn('napló nélkül', sorlanc_hiba(self.g, lanc, rel))  # beírás után törölt napló
        self.ir(rel, 'hebrew_strong\tgreek_strong\tcount\nH1\tG1\t9\nH2\tG2\t4\n')
        self.assertIsNotNone(sorlanc_hiba(self.g, lanc, rel))

    def test_sorlanc_naploval_a_naplon_kivuli_modositast_eszreveszi(self):
        rel, lanc = SORLANCOK['lxx_hid'], 'lxx_hid'
        alap = ['hebrew_strong\tgreek_strong\tcount', 'H1\tG1\t2', 'H2\tG2\t3']
        lista = os.path.join(self.g, 'l.tsv')
        sor = N.bejegyzes('sor_modositas', rel, '2', alap[1], 'H1\tG1\t9', 'T', 't', 't', 'manual')
        with open(lista, 'wb') as f:
            f.write(N.lista_szoveg('hid', rel, alap, '\n', [sor], 's', 'f', 'hid', commit=self.sha).encode('utf-8'))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(N.main(['alkalmaz', lista, _naplo_ut(self.g, lanc), '--ir', '--gyoker', self.g]), 0)
        self.assertIsNone(sorlanc_hiba(self.g, lanc, rel))
        self.ir(rel, 'hebrew_strong\tgreek_strong\tcount\nH1\tG1\t9\nH2\tG2\t4\n')
        self.assertIsNotNone(sorlanc_hiba(self.g, lanc, rel))

    def test_kettozott_sorbol_a_masodik_torlese_naplo_nelkul_bukik(self):
        """A kellő példányszám: a kettőzött sor második példányát törlő lista napló nélkül csak a két példány mellett jó."""
        rel, lanc = SORLANCOK['lxx_hid'], 'lxx_hid'
        alap = ['hebrew_strong\tgreek_strong\tcount', 'H1\tG1\t2', 'H1\tG1\t2']
        self.ir(rel, '\n'.join(alap) + '\n')
        for argv in (['add', '-A'], ['-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'kettozott']):
            subprocess.run(['git', '-C', self.g] + argv, check=True, capture_output=True)
        self.sha = subprocess.run(['git', '-C', self.g, 'rev-parse', 'HEAD'], check=True,
                                  capture_output=True).stdout.decode().strip()
        os.makedirs(os.path.dirname(_ut(self.g, SORLISTAK[lanc])), exist_ok=True)
        self.sorlista_ir(lanc, rel, alap, N.bejegyzes('sor_torles', rel, '3', alap[2], None, 'T', 't', 't', 'manual'))
        self.assertIsNone(sorlanc_hiba(self.g, lanc, rel))
        self.ir(rel, '\n'.join(alap[:2]) + '\n')
        self.assertIn('napló nélkül', sorlanc_hiba(self.g, lanc, rel))


if __name__ == '__main__':
    unittest.main()
