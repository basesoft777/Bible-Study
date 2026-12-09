#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_lapgen_helyszam.py -- F282: az `eszkozok/lapgen_helyszam.py` tesztje kis, kézzel írt mintalapon és mintahelylistán.

Ismerten helyes és ismerten rossz példa: él / javítva / eltűnt, ok nem igazolt; kapu (növekedés bukik, fogyás átmegy,
jóváhagyással átmegy); `--pr-torzs` egyezés és eltérés. Futtatás: python eszkozok/teszt_lapgen_helyszam.py
"""
import contextlib
import io
import os
import shutil
import sys
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lapgen_helyszam as H  # noqa: E402

HELY_FEJ = ('lap\tszakasz\tsor\tidezet\tbaj\tsulyossag\tresz\tkulcs\tosztaly\thivas\tfajtak\tjelleg\talap\tadat_ellenorzes\tadat_indok')
NYOM_FEJ = 'tipus\tnezet\tsor\tkezdet\tveg\thivas\tszulo\tjel\tkulcs\tfajta\thivo\tertekek\tosztaly\tszoveg'
SABLON_FEJ = 'kulcs\tmondat\tparameterek\tszakasz\teredet\tdontes'

# a mintahelyek: (lap, sor, idezet, sulyossag, kulcs, alap)
HELYEK = [
    ('TEREMT-001', '3', 'élő hibás mondat', 'S1', 'k.elo', 'lap'),                       # az idézet áll: ÉL
    ('TEREMT-001', '4', 'régi sablonszöveg', 'S2', 'k.javitott', 'lap'),                 # eltűnt, a sablon megváltozott: JAVÍTVA
    ('TEREMT-001', '5', 'eltűnt, de a sablon ugyanaz', 'S3', 'k.ugyanaz', 'lap'),         # eltűnt, igazolás nélkül
    ('HAMART-001', '6', 'régi prózamező', 'S1', 'proza:miert_fontos', 'lap'),            # a mező szövege megváltozott: JAVÍTVA
    ('HAMART-001', '7', 'félkövér szöveg', 'S2', 'k.elo', 'lap'),                        # a jelölés kiesik: ÉL
    ('HAMART-001', '8', 'külső hely', 'S1', 'k.elo', 'kulso'),                            # nem a lapon látszik: nem számít
    ('ISTENTISZT-001', '9', 'eltűnt indoklás', 'S2', 'proza:indoklas_kh', 'lap'),        # indoklás-mező, a mező szövege változatlan: nem igazolt
]


def szoveg_ir(ut, szoveg):
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)


def nyom(sorok):
    """[(sor, kulcs, szoveg)] -> nyomfájl-szöveg."""
    return NYOM_FEJ + '\n' + '\n'.join('hely\tTUDOMANYOS\t%s\t0\t1\th1\t-\t-\t%s\tproza\t-\t-\t-\t%s' % (s, k, t)
                                       for s, k, t in sorok) + '\n'


def lapok_keszit(gyoker, lapok, nyomok):
    for azon in H.LAPOK:
        szoveg_ir(os.path.join(gyoker, 'lexikon', '%s_TUDOMANYOS.md' % azon), lapok.get(azon, 'üres lap\n'))
        szoveg_ir(os.path.join(gyoker, 'lexikon', '%s_nyom.tsv' % azon), nyom(nyomok.get(azon, [])))


def helylista_szoveg(helyek=HELYEK):
    sorok = ['# proveniencia', HELY_FEJ]
    for lap, sor, idezet, suly, kulcs, alap in helyek:
        sorok.append('\t'.join([lap, 'sz', sor, idezet, 'baj', suly, 'r', kulcs, '-', 'h1', 'sablon', 'egyedi', alap, '-', '-']))
    return '\n'.join(sorok) + '\n'


class Teszt:
    def __init__(self):
        self.tmp = tempfile.mkdtemp(prefix='teszt_helyszam_')
        self.hibak = []
        self.db = 0
        t = self.tmp
        # a mai lap: egy élő idézet, egy félkövér jelölésű, a javított/ugyanaz sablonmondat már új szöveggel
        lapok = {
            'TEREMT-001': '# Cím\n\nElső: élő hibás mondat.\nÚj sablonszöveg áll itt.\nMás mondat.\n',
            'HAMART-001': 'A **félkövér** szöveg áll, és <!-- rejtett -->az új prózamező.\n',
            'ISTENTISZT-001': 'Az indoklás szövege változatlan.\n',
        }
        nyomok = {
            'TEREMT-001': [('3', 'k.elo', 'élő hibás mondat'), ('4', 'k.javitott', 'Új sablonszöveg áll itt.'),
                           ('5', 'k.ugyanaz', 'Más mondat.')],
            'HAMART-001': [('6', 'proza:miert_fontos', 'az új prózamező'), ('7', 'k.elo', 'félkövér szöveg')],
            'ISTENTISZT-001': [('9', 'proza:indoklas_kh', 'Az indoklás szövege változatlan.')],
        }
        self.lap = os.path.join(t, 'lapok')
        lapok_keszit(self.lap, lapok, nyomok)
        # a Z19-kori lap: a régi szövegek még álltak
        z19_lapok = {'TEREMT-001': 'Első: élő hibás mondat.\nrégi sablonszöveg\neltűnt, de a sablon ugyanaz\n',
                     'HAMART-001': 'A **félkövér** szöveg áll, és a régi prózamező.\n',
                     'ISTENTISZT-001': 'Az indoklás szövege változatlan.\n'}
        z19_nyomok = {'TEREMT-001': [('3', 'k.elo', 'élő hibás mondat'), ('4', 'k.javitott', 'régi sablonszöveg'),
                                     ('5', 'k.ugyanaz', 'eltűnt, de a sablon ugyanaz')],
                      'HAMART-001': [('6', 'proza:miert_fontos', 'régi prózamező'), ('7', 'k.elo', 'félkövér szöveg')],
                      'ISTENTISZT-001': [('9', 'proza:indoklas_kh', 'Az indoklás szövege változatlan.')]}
        self.z19 = os.path.join(t, 'z19')
        lapok_keszit(self.z19, z19_lapok, z19_nyomok)
        self.helylista = os.path.join(t, 'helylista.tsv')
        szoveg_ir(self.helylista, helylista_szoveg())
        self.sablon_mai = os.path.join(t, 'sablon_mai.tsv')
        szoveg_ir(self.sablon_mai, SABLON_FEJ + '\nk.elo\tx\t-\t-\t-\t-\nk.javitott\tÚj sablonszöveg áll itt.\t-\t-\t-\t-\n'
                  'k.ugyanaz\tUgyanaz a sablon\t-\t-\t-\t-\n')
        self.sablon_z19 = os.path.join(t, 'sablon_z19.tsv')
        szoveg_ir(self.sablon_z19, SABLON_FEJ + '\nk.elo\tx\t-\t-\t-\t-\nk.javitott\trégi sablonszöveg\t-\t-\t-\t-\n'
                  'k.ugyanaz\tUgyanaz a sablon\t-\t-\t-\t-\n')
        self.tabla = os.path.join(t, 'tabla.tsv')

    def torol(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def egyenlo(self, nev, kapott, vart):
        self.db += 1
        if kapott != vart:
            self.hibak.append('%s: kapott %r, várt %r' % (nev, kapott, vart))

    def fut(self, *argv):
        """(kilépési kód, stdout, stderr)."""
        ki, hiba = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(hiba):
            kod = H.main(['--lapok', self.lap, '--z19-lapok', self.z19, '--helylista', self.helylista,
                          '--sablon-tabla', self.sablon_mai, '--z19-sablon-tabla', self.sablon_z19,
                          '--tabla', self.tabla] + list(argv))
        return kod, ki.getvalue(), hiba.getvalue()


def main():
    t = Teszt()
    try:
        # 1. a helyenkénti döntés
        d = H.merd(t.lap, helyek=H.tsv_be(H.olvas(t.helylista)), fajtak={}, z19_dir=t.z19,
                   sablon_mai=H.sablon_szovegek(H.olvas(t.sablon_mai)), sablon_z19=H.sablon_szovegek(H.olvas(t.sablon_z19)))
        allapot = {x['sor']: x['allapot'] for x in d}
        t.egyenlo('az idézet áll: él', allapot['3'], 'elo')
        t.egyenlo('eltűnt, a sablonszöveg változott: javítva', allapot['4'], 'javitva')
        t.egyenlo('eltűnt, a sablon ugyanaz: nem igazolt', allapot['5'], 'nem_igazolt')
        t.egyenlo('a prózamező megváltozott: javítva', allapot['6'], 'javitva')
        t.egyenlo('a markdown-jelölés kiesik: él', allapot['7'], 'elo')
        t.egyenlo('külső hely: kulso', allapot['8'], 'kulso')
        t.egyenlo('indoklás-mező, a szöveg változatlan, de az idézet nincs: nem igazolt', allapot['9'], 'nem_igazolt')
        osztaly = {x['sor']: x['osztaly'] for x in d}
        t.egyenlo('forrásosztály: sablon', osztaly['3'], 'sablon')
        t.egyenlo('forrásosztály: próza', osztaly['6'], 'proza')
        t.egyenlo('forrásosztály: indoklás-mező', osztaly['9'], 'indoklas_mezo')
        t.egyenlo('forrásosztály: adat', H.forrasosztaly('idezet:B18', {}, {}), 'adat')
        t.egyenlo('forrásosztály: ismeretlen (nincs kulcs)', H.forrasosztaly('-', {}, {}), 'ismeretlen')
        t.egyenlo('a kulcs nélküli hely nem javítható kulcs alapján', H.javitva_ok(
            {'kulcs': '-', 'sor': '1'}, 'ismeretlen', H.Lap(t.lap, 'TEREMT-001'), None, {}, {})[0], False)
        elo = H.elo_laponkent(d)
        t.egyenlo('élő/lap', elo, {'TEREMT-001': 1, 'HAMART-001': 1, 'ISTENTISZT-001': 0})
        t.egyenlo('a külső hely nem számít a lapon', sum(elo.values()), 2)
        szam, kulso = H.osszesit(d)
        t.egyenlo('külső sor külön', kulso[('HAMART-001', 'S1')], 1)
        t.egyenlo('javítva-szám', szam[('OSSZES', 'osszes', 'osszes')], [2, 2, 2])

        # 2. a tábla írása és olvasása; az `ok` cella megmarad az újraíráskor
        kod, ki, hiba = t.fut('--ir')
        t.egyenlo('--ir kilépés', kod, 0)
        szoveg = H.olvas(t.tabla)
        t.egyenlo('az első sor a proveniencia', szoveg.split('\n')[0].startswith('# scope='), True)
        t.egyenlo('a proveniencia ts-t mond', ' | ts=' in szoveg.split('\n')[0], True)
        t.egyenlo('a tábla fejléce', szoveg.split('\n')[1], '\t'.join(H.OSZLOPOK))
        elo_t, _ok = H.tabla_be(szoveg)
        t.egyenlo('a tábla `elo` számai', {l: elo_t[l] for l in H.LAPOK}, {'TEREMT-001': 1, 'HAMART-001': 1, 'ISTENTISZT-001': 0})
        t.egyenlo('a külső hely külön sorban áll', any(s.split('\t')[1] == 'kulso' for s in szoveg.split('\n')[2:] if s), True)

        # 3. a kapu: ugyanaz / fogyás / növekedés / jóváhagyott növekedés
        alap = os.path.join(t.tmp, 'alap.tsv')
        shutil.copy(t.tabla, alap)
        kod, ki, hiba = t.fut('--kapu', '--alap-tabla', alap)
        t.egyenlo('kapu: változatlan átmegy', kod, 0)
        szoveg_ir(alap, szoveg.replace('TEREMT-001\tosszes\tosszes\t1\t', 'TEREMT-001\tosszes\tosszes\t5\t'))
        kod, ki, hiba = t.fut('--kapu', '--alap-tabla', alap)
        t.egyenlo('kapu: fogyás átmegy', kod, 0)
        t.egyenlo('kapu: fogyásnál kiírja, hogy --ir kell', '--ir' in hiba, True)
        szoveg_ir(alap, szoveg.replace('TEREMT-001\tosszes\tosszes\t1\t', 'TEREMT-001\tosszes\tosszes\t0\t'))
        kod, ki, hiba = t.fut('--kapu', '--alap-tabla', alap)
        t.egyenlo('kapu: növekedés bukik', kod, 1)
        t.egyenlo('kapu: a növekedés lapja megnevezve', 'TEREMT-001' in hiba and 'nőtt' in hiba, True)
        # jóváhagyás: a munkafabeli tábla `ok` cellájában
        jovahagyott = szoveg.replace('TEREMT-001\tosszes\tosszes\t1\t1\t1\t-\t',
                                     'TEREMT-001\tosszes\tosszes\t1\t1\t1\t-\tjóváhagyta: DT1234')
        t.egyenlo('a minta jóváhagyás-csere érvényes', jovahagyott != szoveg, True)
        szoveg_ir(t.tabla, jovahagyott)
        kod, ki, hiba = t.fut('--kapu', '--alap-tabla', alap)
        t.egyenlo('kapu: jóváhagyással a növekedés átmegy', kod, 0)
        # a --ir után az `ok` cella megmarad
        t.fut('--ir')
        t.egyenlo('--ir megőrzi az `ok` cellát', 'jóváhagyta: DT1234' in H.olvas(t.tabla), True)
        # hiányzó viszonyítási sor: hiba
        szoveg_ir(alap, '# x\n' + '\t'.join(H.OSZLOPOK) + '\n')
        kod, ki, hiba = t.fut('--kapu', '--alap-tabla', alap)
        t.egyenlo('kapu: hiányzó alap-sor bukik', kod, 1)

        # 4. --pr-torzs
        torzs = os.path.join(t.tmp, 'torzs.md')
        szoveg_ir(torzs, 'Mérce: hibahely T/H/I 1/1/0\n\nA PR leírása.\n')
        kod, ki, hiba = t.fut('--pr-torzs', torzs)
        t.egyenlo('pr-törzs: egyezés', kod, 0)
        szoveg_ir(torzs, 'Mérce: hibahely T/H/I 1/2/0\n')
        kod, ki, hiba = t.fut('--pr-torzs', torzs)
        t.egyenlo('pr-törzs: eltérés', kod, 1)
        szoveg_ir(torzs, 'A PR leírása.\nMérce: hibahely T/H/I 1/1/0\n')
        kod, ki, hiba = t.fut('--pr-torzs', torzs)
        t.egyenlo('pr-törzs: nem az első sorban (hiány)', kod, 1)

        # 5. hívási hiba: hiányzó lap
        ki, hiba = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(hiba):
            kod = H.main(['--lapok', os.path.join(t.tmp, 'nincs'), '--helylista', t.helylista, '--tabla', t.tabla,
                          '--z19-sablon-tabla', t.sablon_z19, '--sablon-tabla', t.sablon_mai])
        t.egyenlo('hiányzó lapkönyvtár: 2-es kilépés', kod, 2)
        # a lap nélküli hívás: --hianyzo-kihagy nélkül 2, vele 0 (KIHAGYVA)
        ki, hiba = io.StringIO(), io.StringIO()
        ures = os.path.join(t.tmp, 'ures')
        os.makedirs(ures)
        with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(hiba):
            kod = H.main(['--lapok', ures, '--helylista', t.helylista, '--tabla', t.tabla, '--kapu'])
        t.egyenlo('friss lap nélkül a kapu hívási hiba', kod, 2)
        ki = io.StringIO()
        with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(io.StringIO()):
            kod = H.main(['--lapok', ures, '--helylista', t.helylista, '--tabla', t.tabla, '--kapu', '--hianyzo-kihagy'])
        t.egyenlo('--hianyzo-kihagy: 0 és KIHAGYVA', (kod, 'KIHAGYVA' in ki.getvalue()), (0, True))
    finally:
        t.torol()
    if t.hibak:
        for h in t.hibak:
            print('BUKÁS  %s' % h)
        print('%d/%d bukott' % (len(t.hibak), t.db))
        return 1
    print('RENDBEN  %d ellenőrzés' % t.db)
    return 0


if __name__ == '__main__':
    sys.exit(main())
