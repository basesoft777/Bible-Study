#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Őrző teszt az `sdbh_nev` saját sornaplóhoz (`beolvaszt.py` `SAJAT_SORNAPLOK`, DT-F241dnw): négy SDBH-doménnév, soronként öt
mező, összesen 20 cella. A sorok nem a tanúkapun mentek át (a magyar doménnévnek nincs két független tanúja), ezért a napló zárt:

- pontosan a `beolvaszt.py` `SDBH_NEV_KULCSOK` × `SDBH_NEV_MEZOK` 20 cellája áll benne, mindegyik egyszer, `csere` sorként;
- a húsz (kulcs, mező, régi, új) lenyomata itt rögzített: a naplóval és a táblával együtt átírt érték is bukás;
- a `regi` az `alap` commit teljes cellája, és a visszajátszás után az alapbeli SDBH-sorok a mai tábla sorai: nyers
  alakban, vagy a számkiosztás naplója szerint minden feloldható helyőrzőjükben feloldva (DT-F241dog).

Bővítés vagy visszavonás csak új döntéssel, a lenyomat átírásával lehetséges.

    python eszkozok/teszt_sdbh_nev.py
"""
import hashlib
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
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok', 'beolvaszto'))
import beolvaszt as B  # noqa: E402

ORZO = 'eszkozok/teszt_sdbh_nev.py'
NAPLO = 'naplok/BEOLVASZTAS/sdbh_nev/naplo.tsv'
CELLAK_SHA1 = '5318d64d75a3624665178ab4a2f3d34a30185d67'
KULCS_OSZLOPOK = ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo')


def _ut(gyoker, rel):
    return os.path.join(gyoker, *rel.split('/'))


def lenyomat(sorok):
    """A húsz cella lenyomata: a (kulcs, mező, régi, új) négyesek rendezve."""
    return hashlib.sha1('\n'.join(sorted('\t'.join(s[o] for o in ('kulcs', 'mezo', 'regi', 'uj')) for s in sorok))
                        .encode('utf-8')).hexdigest()


def sdbh_sorok(tabla):
    """{kulcs: a teljes sor} a fordítástábla SDBH-soraira."""
    return {tuple(tabla.cella(i, o) for o in KULCS_OSZLOPOK): tabla.sorok[i] for i in tabla.adat_sorok()
            if tabla.sorok[i].startswith('SDBH\t')}


def orzo_hiba(gyoker, cellak_sha1=CELLAK_SHA1):
    """Az `sdbh_nev` napló hibája, vagy None."""
    try:
        n = B.Naplo.olvas(_ut(gyoker, NAPLO))
        f = n.fejmezok()
        if (n.lanc, f.get('fajta'), f.get('orzo')) != (B.SDBH_NEV_LANC, B.SAJAT_SORNAPLO, ORZO):
            return 'a napló fejléce nem ennek az őrnek a saját sornaplója'
        vart = sorted((k, m) for k in B.SDBH_NEV_KULCSOK for m in B.SDBH_NEV_MEZOK)
        if sorted((s['kulcs'], s['mezo']) for s in n.sorok) != vart:
            return 'a napló nem pontosan a zárt %d cellát írja' % len(vart)
        rossz = [s['azon'] for s in n.sorok if (s['fajta'], s['tabla'], s['pozicio']) != ('csere', B.FORDITASOK, '0')]
        if rossz:
            return 'nem teljes cellát cserélő sor: %s' % ', '.join(rossz)
        if lenyomat(n.sorok) != cellak_sha1:
            return 'a húsz cella régi vagy új értéke nem a rögzített'
        B.alap_ellenoriz(gyoker, n.alap)
        alap = B.Tablak(gyoker, B.git_olvaso(gyoker, n.alap)).tabla(B.FORDITASOK)
        for s in n.sorok:
            if alap.cella(alap.keres(s['kulcs']), s['mezo']) != s['regi']:
                return '%s: a `regi` nem az alap teljes cellája' % s['azon']
        lejatszott = sdbh_sorok(B._sajat_visszajatszas(gyoker, n).tablak.tabla(B.FORDITASOK))
        mai = sdbh_sorok(B.Tablak(gyoker).tabla(B.FORDITASOK))
        terkep = B.szamfeloldas(gyoker)
    except B.Hiba as e:
        return str(e)
    # a számkiosztás a táblát átírja, a naplót nem: a lejátszott sor nyers vagy feloldott alakja is jó (DT-F241dog)
    elter = [k for k, sor in lejatszott.items() if mai.get(k) not in (sor, B.feloldott(sor, terkep))]
    if elter:
        return '%d SDBH-sor eltér a naplótól (%s …)' % (len(elter), ' '.join(elter[0]))
    return None


class Repo(unittest.TestCase):
    """A repó mai állapota."""

    def test_naplo(self):
        self.assertIsNone(orzo_hiba(GYOKER))

    def test_zart_lista(self):
        self.assertEqual((len(B.SDBH_NEV_KULCSOK), len(B.SDBH_NEV_MEZOK)), (4, 5))
        self.assertEqual([x for x in B.SAJAT_SORNAPLOK if x[0] == B.SDBH_NEV_LANC],
                         [(B.SDBH_NEV_LANC, B.FORDITASOK, ORZO, NAPLO)])
        self.assertIn(ORZO, B.bekotott_tesztek(GYOKER))


class Szukites(unittest.TestCase):
    """Ideiglenes repón, a valódi napló húsz sorával: a jó eset átmegy, minden szűkítés külön bukik."""

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.g = d.name
        self.sorok = [dict(s) for s in B.Naplo.olvas(_ut(GYOKER, NAPLO)).sorok]
        self.fej = KULCS_OSZLOPOK + ('forras_hash',) + B.SDBH_NEV_MEZOK[:4] + ('terminologia_verzio', 'megjegyzes')
        self.alapra('regi')
        self.tabla_ir('uj')
        self.naplo_ir(self.sorok)

    def git(self, *argv):
        return subprocess.run(['git', '-C', self.g, '-c', 'user.name=t', '-c', 'user.email=t@t'] + list(argv), check=True,
                              capture_output=True).stdout.decode().strip()

    def ir(self, rel, szoveg):
        os.makedirs(os.path.dirname(_ut(self.g, rel)), exist_ok=True)
        with open(_ut(self.g, rel), 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def tabla_ir(self, mi, otodik='Ötödik'):
        """A fordítástábla: a négy sor a naplósorok `regi` vagy `uj` értékeivel, egy BDB-sor és egy ötödik SDBH-sor."""
        ki = ['\t'.join(self.fej), '\t'.join(['BDB', 'H1', 'H1', 'teljes', 'forditas_hu', '-', 'apa', 'a', 'm', 'd', 'v5', ''])]
        for k in sorted(B.SDBH_NEV_KULCSOK):
            sor = dict(B.kulcs_bont(k), forras_hash='-', terminologia_verzio='v5')
            sor.update((s['mezo'], s[mi]) for s in self.sorok if s['kulcs'] == k)
            ki.append('\t'.join(sor[o] for o in self.fej))
        ki.append('\t'.join(['SDBH', 'H9999', '1', 'domen', 'glosszak_hu', '-', otodik, 'a', 'm', 'd', 'v5', '']))
        self.ir(B.FORDITASOK, '\n'.join(ki) + '\n')

    def alapra(self, mi):
        self.tabla_ir(mi)
        self.git('init', '-q')
        self.git('add', '-A')
        self.git('commit', '-q', '-m', 'alap')
        self.sha = self.git('rev-parse', 'HEAD')

    def naplo_ir(self, sorok, lanc=B.SDBH_NEV_LANC):
        """A sorok új azonosítóval, a megadott lánc nevén."""
        ki = ['%s | lanc=%s | alap=%s | fogyasztó nem olvassa | fajta=%s | orzo=%s' % (
            B.NAPLO_CIM, lanc, self.sha, B.SAJAT_SORNAPLO, ORZO), '\t'.join(B.NAPLO_OSZLOPOK)]
        for i, s in enumerate(sorok, 1):
            ki.append('\t'.join(dict(s, azon=B.azonosito(lanc, i), lanc=lanc)[o] for o in B.NAPLO_OSZLOPOK))
        self.ir(NAPLO, '\n'.join(ki) + '\n')

    def lejatszik(self):
        return B._sajat_visszajatszas(self.g, B.Naplo.olvas(_ut(self.g, NAPLO))).tablak.tabla(B.FORDITASOK)

    def cserelve(self, mezo, i=0, **uj):
        """A naplósorok másolata; a `mezo` i-edik sora az `uj` értékekkel."""
        ki = [dict(s) for s in self.sorok]
        [s for s in ki if s['mezo'] == mezo][i].update(uj)
        return ki

    def test_jo_eset_bajtra(self):
        self.assertIsNone(orzo_hiba(self.g))
        with open(_ut(self.g, B.FORDITASOK), 'rb') as f:
            self.assertEqual(self.lejatszik().bajtok(), f.read())

    def test_otodik_kulcs(self):
        otodik = B.SDBH_NEV_KULCS % ('H9999', '1')
        with self.assertRaisesRegex(B.Hiba, 'zárt'):
            B.tabla_csalad(B.FORDITASOK, otodik, B.SDBH_NEV_LANC)
        self.tabla_ir('uj', otodik='más')
        plusz = dict(self.sorok[0], kulcs=otodik, mezo='forditas_hu', regi='Ötödik', uj='más')
        self.naplo_ir(self.sorok + [plusz])
        with self.assertRaisesRegex(B.Hiba, 'zárt'):
            self.lejatszik()
        self.assertIn('nem pontosan a zárt', orzo_hiba(self.g))
        self.naplo_ir(self.sorok)                                   # az ötödik sor napló nélkül átírva
        self.assertIn('eltér a naplótól', orzo_hiba(self.g))

    def test_hatodik_mezo(self):
        self.naplo_ir(self.sorok + [dict(self.sorok[0], mezo='terminologia_verzio', regi='v5', uj='v6')])
        with self.assertRaisesRegex(B.Hiba, 'mező'):
            self.lejatszik()
        self.assertIn('nem pontosan a zárt', orzo_hiba(self.g))

    def test_eltero_regi(self):
        rossz = self.cserelve('forditas_hu', regi='Más')
        self.naplo_ir(rossz)
        self.assertIn('nem a rögzített', orzo_hiba(self.g))
        self.assertIn('nem az alap teljes cellája', orzo_hiba(self.g, lenyomat(rossz)))
        with self.assertRaisesRegex(B.Hiba, 'nem a `regi` áll'):
            self.lejatszik()

    def test_eltero_uj(self):
        rossz = self.cserelve('forditas_hu', uj='Más')
        self.naplo_ir(rossz)
        self.assertIn('nem a rögzített', orzo_hiba(self.g))
        self.assertIn('eltér a naplótól', orzo_hiba(self.g, lenyomat(rossz)))
        self.sorok = rossz                                          # a tábla a naplóval együtt átírva
        self.tabla_ir('uj')
        self.assertIsNone(orzo_hiba(self.g, lenyomat(rossz)))
        self.assertIn('nem a rögzített', orzo_hiba(self.g))

    def test_szamfeloldas(self):
        regi_uj = 'lásd DT-F9ab'
        self.sorok = self.cserelve('forditas_hu', uj=regi_uj)
        self.naplo_ir(self.sorok)
        lista = lenyomat(self.sorok)

        def tabla_feloldva(szoveg):
            self.tabla_ir('uj')
            with open(_ut(self.g, B.FORDITASOK), encoding='utf-8', newline='') as f:
                s = f.read()
            self.assertEqual(s.count(regi_uj), 1)
            self.ir(B.FORDITASOK, s.replace(regi_uj, szoveg))

        fej = 'helyorzo\tvegleges\tdatum\tforras'
        sor = 'DT-F9ab\tDT7\t2026-12-28\tszamkiosztas.py'
        tabla_feloldva(regi_uj)                                     # az ideiglenes alak napló nélkül és naplóval is jó
        self.assertIsNone(orzo_hiba(self.g, lista))
        tabla_feloldva('lásd DT7')
        self.assertIn('eltér a naplótól', orzo_hiba(self.g, lista))  # számkiosztási napló nélkül nincs feloldás
        self.ir('adat/szamkiosztas_naplo.tsv', fej + '\n' + sor + '\n')
        self.assertIsNone(orzo_hiba(self.g, lista))
        for rossz in ('lásd DT8', 'lasd DT7', 'lásd DT7.'):
            tabla_feloldva(rossz)
            self.assertIn('eltér a naplótól', orzo_hiba(self.g, lista))
        tabla_feloldva('lásd DT7')                                  # ellentmondó napló: nem oldódik fel
        self.ir('adat/szamkiosztas_naplo.tsv', '\n'.join([fej, sor, sor.replace('DT7', 'DT8')]) + '\n')
        self.assertIn('eltér a naplótól', orzo_hiba(self.g, lista))

    def test_szamfeloldas_szigoru(self):
        regi_uj = 'lásd DT-F9ab és DT-F9ac'
        self.sorok = self.cserelve('forditas_hu', uj=regi_uj)
        self.naplo_ir(self.sorok)
        lista = lenyomat(self.sorok)
        self.tabla_ir('uj')
        with open(_ut(self.g, B.FORDITASOK), encoding='utf-8', newline='') as f:
            eredeti = f.read()
        self.assertEqual(eredeti.count(regi_uj), 1)

        def proba(cella, *sorok):
            self.ir(B.FORDITASOK, eredeti.replace(regi_uj, cella))
            self.ir('adat/szamkiosztas_naplo.tsv', '\n'.join(['helyorzo\tvegleges\tdatum\tforras'] + [
                '%s\t%s\t2026-12-28\tszamkiosztas.py' % s for s in sorok]) + '\n')
            return orzo_hiba(self.g, lista)

        a, b = ('DT-F9ab', 'DT7'), ('DT-F9ac', 'DT8')
        self.assertIsNone(proba('lásd DT7 és DT8', a, b))
        self.assertIn('eltér a naplótól', proba('lásd DT7 és DT-F9ac', a, b))     # részben feloldott cella
        self.assertIn('eltér a naplótól', proba('lásd  DT7 és DT8', a, b))        # szóközeltérés
        self.assertIn('eltér a naplótól', proba('lásd DT7 és DT8 ', a, b))
        for vegleges in ('DT7 (hamis allitas)', 'N7', ' DT7', 'DT7 ', 'DT', ''):
            rossz = ('DT-F9ab', vegleges)
            cella = 'lásd %s és DT8' % vegleges
            self.assertIn('eltér a naplótól', proba(cella, rossz, b), vegleges)
            self.assertIn('eltér a naplótól', proba('lásd DT7 és DT8', a, rossz, b), vegleges)

    def test_ketlap_es_mas_lanc(self):
        k = sorted(B.SDBH_NEV_KULCSOK)[0]
        for lanc in ('ketlap', 'bdb_pr', None):
            with self.assertRaisesRegex(B.Hiba, 'kulcsában'):
                B.tabla_csalad(B.FORDITASOK, k, lanc)
        self.naplo_ir(self.sorok, lanc='ketlap')                    # kézzel írt naplósor
        with self.assertRaisesRegex(B.Hiba, 'kulcsában'):
            self.lejatszik()
        s = self.sorok[0]                                           # beadás: a csere-sornak nincs lánca
        with self.assertRaisesRegex(B.Hiba, 'kulcsában'):
            B.csere_ellenoriz(dict(s, elofordulas='1/1', proveniencia='manual', _sor=1), 'l')

    def test_a_lanc_mas_szotarat_nem_irhat(self):
        with self.assertRaisesRegex(B.Hiba, 'zárt'):
            B.tabla_csalad(B.FORDITASOK, 'szotar=BDB|strong=H1', B.SDBH_NEV_LANC)
        with self.assertRaisesRegex(B.Hiba, 'zárt'):
            B.tabla_csalad('adat/bdb_szakaszok.tsv', 'strong=H1|sorszam=1', B.SDBH_NEV_LANC)
        with self.assertRaisesRegex(B.Hiba, 'zárt'):                # a zárt kulcs egyike, más táblában
            B.tabla_csalad('adat/bdb_szakaszok.tsv', sorted(B.SDBH_NEV_KULCSOK)[0], B.SDBH_NEV_LANC)

    def test_az_or_fejlece_es_a_reszcsere(self):
        self.naplo_ir(self.cserelve('forditas_hu', pozicio='1'))
        self.assertIn('nem teljes cellát cserélő sor', orzo_hiba(self.g))
        self.naplo_ir(self.sorok)
        with open(_ut(self.g, NAPLO), encoding='utf-8', newline='') as f:
            szoveg = f.read()
        self.ir(NAPLO, szoveg.replace('orzo=' + ORZO, 'orzo=eszkozok/teszt_sornaplok.py', 1))
        self.assertIn('fejléce nem ennek az őrnek', orzo_hiba(self.g))


if __name__ == '__main__':
    unittest.main()
