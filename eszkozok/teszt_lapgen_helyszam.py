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
    ('TEREMT-001', '5', 'eltűnt, de a sablon ugyanaz', 'S3', 'k.ugyanaz', 'lap'),         # eltűnt, a kulcs a nyomban áll, a soraiban nincs: JAVÍTVA (E6)
    ('TEREMT-001', '10', 'eltűnt, kulcs nélkül', 'S3', '-', 'lap'),                       # eltűnt, igazolás nélkül (nincs kulcs)
    ('HAMART-001', '6', 'régi prózamező', 'S1', 'proza:miert_fontos', 'lap'),            # a mező szövege megváltozott: JAVÍTVA
    ('HAMART-001', '7', 'félkövér szöveg', 'S2', 'k.elo', 'lap'),                        # a jelölés kiesik: ÉL
    ('HAMART-001', '8', 'külső hely', 'S1', 'k.elo', 'kulso'),                            # nem a lapon látszik: nem számít
    ('ISTENTISZT-001', '9', 'eltűnt indoklás', 'S2', 'proza:indoklas_kh', 'lap'),        # indoklás-mező, a mező szövege változatlan: nem igazolt
    # E2: a jegyzetjel csúszik, a hely él
    ('HAMART-001', '11', '| (o) nem a motívumhoz |', 'S4', 'proza:indoklas_kh', 'lap'),
    # E5: két hely, a kulcs soraiban az idézet egyszer áll: az első ÉL, a második JAVÍTVA
    ('HAMART-001', '12', 'ismétlődő hiba', 'S3', 'k.csop', 'lap'),
    ('HAMART-001', '13', 'ismétlődő hiba', 'S3', 'k.csop', 'lap'),
    # E5: kulcs nélküli hely: laptávú ÉL
    ('HAMART-001', '14', 'kulcs nélküli élő', 'S2', '-', 'lap'),
    # E3: a gyűjtősor (ISMETLODO): a minta a mai lapon 2× áll: ÉL; 1× áll: JAVÍTVA
    ('ISTENTISZT-001', '20', 'ISMETLODO', 'S2', '-', 'lap', 'összesen 5 hely a részben; grep-minta: a [HG][0-9]{4} szót fordítja; x'),
    ('TEREMT-001', '21', 'ISMETLODO', 'S2', '-', 'lap', 'összesen 3 hely; grep-minta: ezekben a versekben (zárójeles megjegyzés); y'),
]


def szoveg_ir(ut, szoveg):
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)


def nyom(sorok):
    """[(sor, kulcs, szoveg)] -> nyomfájl-szöveg."""
    return NYOM_FEJ + '\n' + '\n'.join('hely\tTUDOMANYOS\t%s\t0\t1\th1\t-\t-\t%s\tproza\t-\t-\t-\t%s' % (s, k, t)
                                       for s, k, t in sorok) + '\n'


def sorokba(sorok):
    """{sorszám: szöveg} -> lapszöveg (a hiányzó sorok üresek: a nyom sorszáma a lap sora)."""
    return '\n'.join(sorok.get(i, '') for i in range(1, max(sorok) + 1)) + '\n'


def lapok_keszit(gyoker, lapok, nyomok):
    for azon in H.LAPOK:
        szoveg_ir(os.path.join(gyoker, 'lexikon', '%s_TUDOMANYOS.md' % azon), lapok.get(azon, 'üres lap\n'))
        szoveg_ir(os.path.join(gyoker, 'lexikon', '%s_nyom.tsv' % azon), nyom(nyomok.get(azon, [])))


def helylista_szoveg(helyek=HELYEK):
    sorok = ['# proveniencia', HELY_FEJ]
    for h in helyek:
        lap, sor, idezet, suly, kulcs, alap = h[:6]
        baj = h[6] if len(h) > 6 else 'baj'
        sorok.append('\t'.join([lap, 'sz', sor, idezet, baj, suly, 'r', kulcs, '-', 'h1', 'sablon', 'egyedi', alap, '-', '-']))
    return '\n'.join(sorok) + '\n'


class Teszt:
    def __init__(self):
        self.tmp = tempfile.mkdtemp(prefix='teszt_helyszam_')
        self.hibak = []
        self.db = 0
        t = self.tmp
        # a mai lap: egy élő idézet, egy félkövér jelölésű, a javított/ugyanaz sablonmondat már új szöveggel; a sorok számozása a nyomé
        lapok = {
            'TEREMT-001': sorokba({3: 'Első: élő hibás mondat.', 4: 'Új sablonszöveg áll itt.', 5: 'Más mondat.',
                                   6: 'ezekben a versekben egy sor.'}),
            'HAMART-001': sorokba({6: 'az <!-- rejtett -->új prózamező.', 7: 'A **félkövér** szöveg áll.',
                                   11: '| 2Krón 34:27 | (o) | (p) nem a motívumhoz |', 12: 'ismétlődő hiba áll itt',
                                   13: 'másik sor, abban nincs', 14: 'kulcs nélküli élő sor'}),
            'ISTENTISZT-001': sorokba({9: 'Az indoklás szövege változatlan.', 20: 'a H1234 szót fordítja', 21: 'a G5678 szót fordítja'}),
        }
        nyomok = {
            'TEREMT-001': [('3', 'k.elo', 'élő hibás mondat'), ('4', 'k.javitott', 'Új sablonszöveg áll itt.'),
                           ('5', 'k.ugyanaz', 'Más mondat.')],
            'HAMART-001': [('6', 'proza:miert_fontos', 'az új prózamező'), ('7', 'k.elo', 'félkövér szöveg'),
                           ('11', 'proza:indoklas_kh', '(p) nem a motívumhoz'), ('12', 'k.csop', 'ismétlődő hiba áll itt'),
                           ('13', 'k.csop', 'másik sor, abban nincs')],
            'ISTENTISZT-001': [('9', 'proza:indoklas_kh', 'Az indoklás szövege változatlan.')],
        }
        self.lap = os.path.join(t, 'lapok')
        lapok_keszit(self.lap, lapok, nyomok)
        # a Z19-kori lap: a régi szövegek még álltak
        z19_lapok = {'TEREMT-001': sorokba({3: 'Első: élő hibás mondat.', 4: 'régi sablonszöveg', 5: 'eltűnt, de a sablon ugyanaz',
                                            6: 'ezekben a versekben a.', 7: 'ezekben a versekben b.'}),
                     'HAMART-001': sorokba({6: 'a régi prózamező', 7: 'A **félkövér** szöveg áll.',
                                            11: '| 2Krón 34:27 | (o) | (o) nem a motívumhoz |', 12: 'ismétlődő hiba', 13: 'ismétlődő hiba'}),
                     'ISTENTISZT-001': sorokba({9: 'Az indoklás szövege változatlan.', 20: 'a H1234 szót fordítja',
                                                21: 'a G5678 szót fordítja', 22: 'a H4321 szót fordítja'})}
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
                  'k.ugyanaz\tUgyanaz a sablon\t-\t-\t-\t-\nk.csop\tx\t-\t-\t-\t-\n')
        self.sablon_z19 = os.path.join(t, 'sablon_z19.tsv')
        szoveg_ir(self.sablon_z19, SABLON_FEJ + '\nk.elo\tx\t-\t-\t-\t-\nk.javitott\trégi sablonszöveg\t-\t-\t-\t-\n'
                  'k.ugyanaz\tUgyanaz a sablon\t-\t-\t-\t-\nk.csop\tx\t-\t-\t-\t-\n')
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


def tobbes_proba(tmp, nev, sorok, jegyzetek=()):
    """Az `idezet=ezekben a versekben` hely állapota egy kis mintalapon. `sorok`: a kulcs táblasorainak „Miért” cellái;
    `jegyzetek`: a tábla utáni jegyzetsorok (az 1. sor előtt egy idegen, korábbi szakaszbeli `(e)` jegyzet áll)."""
    lapsorok = {1: '(e) A közös ok alapján kizárt 7 versből itt csak az első szerepel.'}
    for i, cella in enumerate(sorok):
        lapsorok[2 + i] = '| 1Móz 34:%d | %s | A Károliban ezekben a versekben is »átok« áll. |' % (i + 1, cella)
    for i, j in enumerate(jegyzetek):
        lapsorok[2 + len(sorok) + i] = j
    kulcs = 'proza:indoklas_kh'
    gyoker = os.path.join(tmp, nev)
    lapok_keszit(gyoker, {'HAMART-001': sorokba(lapsorok)},
                 {'HAMART-001': [(str(2 + i), kulcs, 'x') for i in range(len(sorok))]})
    hely = H.tsv_be(helylista_szoveg([('HAMART-001', '2', 'ezekben a versekben', 'S3', kulcs, 'lap')]))
    return H.merd(gyoker, helyek=hely, fajtak={}, z19_dir=None, sablon_mai={}, sablon_z19={})[0]['allapot']


def main():
    t = Teszt()
    try:
        # 1. a helyenkénti döntés
        d = H.merd(t.lap, helyek=H.tsv_be(H.olvas(t.helylista)), fajtak={}, z19_dir=t.z19,
                   sablon_mai=H.sablon_szovegek(H.olvas(t.sablon_mai)), sablon_z19=H.sablon_szovegek(H.olvas(t.sablon_z19)))
        allapot = {x['sor']: x['allapot'] for x in d}
        t.egyenlo('az idézet áll: él', allapot['3'], 'elo')
        t.egyenlo('eltűnt, a sablonszöveg változott: javítva', allapot['4'], 'javitva')
        t.egyenlo('eltűnt, a kulcs a nyomban áll, a soraiban az idézet nincs: javítva (E6)', allapot['5'], 'javitva')
        t.egyenlo('eltűnt, kulcs nélkül, igazolás nélkül: nem igazolt', allapot['10'], 'nem_igazolt')
        t.egyenlo('E2: a jegyzetjel csúszik ((o)->(p)): él', allapot['11'], 'elo')
        t.egyenlo('E5: a csoport első helye él', allapot['12'], 'elo')
        t.egyenlo('E5: a csoport második helye (az idézet a kulcs soraiban 1×) javítva', allapot['13'], 'javitva')
        t.egyenlo('E5: kulcs nélküli hely laptávú, él', (allapot['14'], {x['sor']: x['ok'] for x in d}['14']), ('elo', 'laptávú'))
        t.egyenlo('E3: a gyűjtősor mintája 2× áll: él', allapot['20'], 'elo')
        t.egyenlo('E3: a gyűjtősor mintája 1× áll: javítva', allapot['21'], 'javitva')
        t.egyenlo('E3: az ok kiírja a mai és a Z19-kori számot', ('mai 2×' in {x['sor']: x['ok'] for x in d}['20'],
                                                                  'Z19-kori 3×' in {x['sor']: x['ok'] for x in d}['20']), (True, True))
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
        t.egyenlo('élő/lap', elo, {'TEREMT-001': 1, 'HAMART-001': 4, 'ISTENTISZT-001': 1})
        t.egyenlo('a külső hely nem számít a lapon', sum(elo.values()), 6)
        szam, kulso = H.osszesit(d)
        t.egyenlo('külső sor külön', kulso[('HAMART-001', 'S1')], 1)
        t.egyenlo('javítva-szám', szam[('OSSZES', 'osszes', 'osszes')], [6, 5, 2])
        # E2: a maszk az idézetben és a lapon is
        t.egyenlo('maszk: (o) és (p) ugyanaz', H.latszo('| (o) nem a motívumhoz |'), H.latszo('(p) nem a motívumhoz'))
        t.egyenlo('maszk: lábjegyzet és ‹K1›', H.latszo('szó<sup class="lj"><a href="#j-2-1">[1]</a></sup> ‹K1› vége [2]'), 'szó vége')
        t.egyenlo('maszk: a hivatkozás szövege marad', H.latszo('[4.2. pont](#x)'), '4.2. pont')
        # E6: nyom nélküli (táblaösszevetés nélküli) alap: a sablon-tábla-összevetés opcionális
        d2 = H.merd(t.lap, helyek=H.tsv_be(H.olvas(t.helylista)), fajtak={}, z19_dir=t.z19, tabla_osszevet=True,
                    sablon_mai=H.sablon_szovegek(H.olvas(t.sablon_mai)), sablon_z19=H.sablon_szovegek(H.olvas(t.sablon_z19)))
        t.egyenlo('táblaösszevetéssel is ugyanaz az állapot', {x['sor']: x['allapot'] for x in d2}, allapot)

        # F282: az „ezekben a versekben” többes száma csoportos sorokon nem hiba
        egy = 'A közös ok alapján kizárt 9 versből itt csak az első szerepel'
        t.egyenlo('F282 (a): minden sor csoportot mond (cellában és jegyzetben): nem él', tobbes_proba(
            t.tmp, 'f282a', [egy, '(j) (e)'], ['(e) A közös ok alapján kizárt 5 versből itt csak az első szerepel.']), 'javitva')
        t.egyenlo('F282 (b): csoport nélküli sor többes számmal: él', tobbes_proba(t.tmp, 'f282b1', ['(j)']), 'elo')
        t.egyenlo('F282 (b): 1 kizárt vers nem csoport: él', tobbes_proba(
            t.tmp, 'f282b2', ['A közös ok alapján kizárt 1 versből itt csak az első szerepel']), 'elo')
        t.egyenlo('F282 (b): a sor UTÁNI jegyzet számít, a korábbi szakasz azonos betűjű jegyzete nem', tobbes_proba(
            t.tmp, 'f282b3', ['(e)'], ['(e) A Treasury of Scripture Knowledge utalása.']), 'elo')
        t.egyenlo('F282 (c): egyetlen csoport nélküli sor a csoportosak között: él', tobbes_proba(
            t.tmp, 'f282c', [egy, '(j)', egy]), 'elo')

        # 2. a tábla írása és olvasása; az `ok` cella megmarad az újraíráskor
        kod, ki, hiba = t.fut('--ir')
        t.egyenlo('--ir kilépés', kod, 0)
        szoveg = H.olvas(t.tabla)
        t.egyenlo('az első sor a proveniencia', szoveg.split('\n')[0].startswith('# scope='), True)
        t.egyenlo('a proveniencia ts-t mond', ' | ts=' in szoveg.split('\n')[0], True)
        t.egyenlo('a tábla fejléce', szoveg.split('\n')[1], '\t'.join(H.OSZLOPOK))
        elo_t, _ok = H.tabla_be(szoveg)
        t.egyenlo('a tábla `elo` számai', {l: elo_t[l] for l in H.LAPOK}, {'TEREMT-001': 1, 'HAMART-001': 4, 'ISTENTISZT-001': 1})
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
        # jóváhagyás: a munkafabeli tábla `ok` cellájában, a jóváhagyott számhoz kötve (E4)
        teremt = 'TEREMT-001\tosszes\tosszes\t1\t3\t1\t-\t'
        t.egyenlo('a minta jóváhagyás-csere érvényes', teremt in szoveg, True)

        def jovahagyott(ok):
            return szoveg.replace(teremt, teremt + ok)
        szoveg_ir(t.tabla, jovahagyott('jóváhagyta: DT1234 (lap jóváhagyott száma: 1)'))
        kod, ki, hiba = t.fut('--kapu', '--alap-tabla', alap)
        t.egyenlo('kapu: jóváhagyással a növekedés átmegy (1 <= 1)', kod, 0)
        szoveg_ir(t.tabla, jovahagyott('jóváhagyta: DT-F282a (lap jóváhagyott száma: 1)'))
        kod, ki, hiba = t.fut('--kapu', '--alap-tabla', alap)
        t.egyenlo('kapu: az ágon a helyőrzős DT-F<nn><betű> is jó', kod, 0)
        szoveg_ir(t.tabla, jovahagyott('jóváhagyta: DT1234'))
        kod, ki, hiba = t.fut('--kapu', '--alap-tabla', alap)
        t.egyenlo('kapu: a számhoz nem kötött (régi alakú) jóváhagyás nem érvényes', kod, 1)
        szoveg_ir(t.tabla, jovahagyott('jóváhagyta: DT1234 (lap jóváhagyott száma: 0)'))
        kod, ki, hiba = t.fut('--kapu', '--alap-tabla', alap)
        t.egyenlo('kapu: az élő szám a jóváhagyott fölé nő: bukik (a jóváhagyás nem ragad)', (kod, 'csak 0-ig érvényes' in hiba), (1, True))
        # az --ir a jóváhagyást törli, ha az új szám kisebb a jóváhagyottnál; ha nem kisebb, megmarad
        szoveg_ir(t.tabla, jovahagyott('jóváhagyta: DT1234 (lap jóváhagyott száma: 5)'))
        t.fut('--ir')
        t.egyenlo('--ir törli a jóváhagyást, ha az új szám (1) kisebb a jóváhagyottnál (5)', 'jóváhagyta' in H.olvas(t.tabla), False)
        szoveg_ir(t.tabla, jovahagyott('jóváhagyta: DT1234 (lap jóváhagyott száma: 1)'))
        t.fut('--ir')
        t.egyenlo('--ir megőrzi a jóváhagyást, ha az új szám nem kisebb a jóváhagyottnál', 'jóváhagyta: DT1234 (lap jóváhagyott száma: 1)' in H.olvas(t.tabla), True)
        # a `nem_igazolt` növekedése JELZÉS (nem HIBA), helyenként egy sorral (E6)
        szoveg_ir(alap, szoveg.replace('TEREMT-001\tosszes\tosszes\t1\t3\t1\t', 'TEREMT-001\tosszes\tosszes\t1\t3\t0\t'))
        kod, ki, hiba = t.fut('--kapu', '--alap-tabla', alap)
        t.egyenlo('kapu: a nem_igazolt növekedése JELZÉS, nem HIBA', (kod, 'JELZÉS' in hiba and 'TEREMT-001 sor 10' in hiba), (0, True))
        szoveg_ir(alap, szoveg.replace('TEREMT-001\tosszes\tosszes\t1\t', 'TEREMT-001\tosszes\tosszes\t5\t'))
        szoveg_ir(t.tabla, szoveg)
        # hiányzó viszonyítási sor: hiba
        szoveg_ir(alap, '# x\n' + '\t'.join(H.OSZLOPOK) + '\n')
        kod, ki, hiba = t.fut('--kapu', '--alap-tabla', alap)
        t.egyenlo('kapu: hiányzó alap-sor bukik', kod, 1)

        # 4. --pr-torzs
        torzs = os.path.join(t.tmp, 'torzs.md')
        szoveg_ir(torzs, 'Mérce: hibahely T/H/I 1/4/1\n\nA PR leírása.\n')
        kod, ki, hiba = t.fut('--pr-torzs', torzs)
        t.egyenlo('pr-törzs: egyezés', kod, 0)
        szoveg_ir(torzs, 'Mérce: hibahely T/H/I 1/2/1\n')
        kod, ki, hiba = t.fut('--pr-torzs', torzs)
        t.egyenlo('pr-törzs: eltérés', kod, 1)
        szoveg_ir(torzs, 'A PR leírása.\nMérce: hibahely T/H/I 1/4/1\n')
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
