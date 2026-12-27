#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lap_keszit.py — a nyolcadik beírás soros cserelistája (F241-KI23.26). Az `adat/` és a `motivumok/` fájljait NEM írja.

    python naplok/BEOLVASZTAS/ismert/lap_keszit.py --gyoker <munkafa a próza-lépés beírása UTÁN>

A `--gyoker` fájljaiból csak olvas, kulcs szerint; a régi oldal a teljes mai sor (mondatnál a mondat). Kimenet: `lap_csere.tsv`
(a két lépés, `ismert_szotar` és `ismert_lap`, a `lepes` oszlopban) és `kodkonyv_javaslat.tsv` (angol címkék, jóváhagyásra). A szövegek
forrása: NYITOTT_HELYEK_SZERKESZTONEK_2026-12-26.md (a szerkesztő elfogadta, 2026-12-27) és NYITOTT_HELYEK_ITELET_2026-12-26.tsv.
A tabulátor a listában ⇥. TSV: split('\\t'); csv modul nincs."""
import argparse
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
FEJ = ['azonosito', 'pont', 'lepes', 'fajl', 'muvelet', 'kulcs', 'regi', 'uj', 'dontes', 'ki_dontott']
SZERK = 'a szerkesztő, 2026-12-27 („Igen, az olvasás előtt”)'
KAP = 'technikai (a kapitány; a szerkesztő 2026-12-27-i igenje a 12 egyértelmű javításra is szól)'
VEGR = 'technikai (a végrehajtó, claude-opus-5-6); a kapitány nézi át'
SABLON_DONTES = 'a szerkesztő, 2026-12-27 („Igen, az olvasás előtt”; F241-KI23.26, %s; %s, a kapitány továbbította)'
OK_PROV = 'scope=manual | forras=F241-KI23.26, %s: %s | ts=2026-12-27'
JEL, ELOF, OKOK, SAB, NEV = ('adat/%s.tsv' % x for x in ('jeloltek', 'elofordulasok', 'elutasitasi_okok', 'lapgen_sablonok',
                                                          'olvasoi_nevtabla'))
OK_EREDET = ('az elutasítási ok címkéje (adat/elutasitasi_okok.tsv) cellakezdő alakban, a 3. szakasz táblájának „Indok” cellájában '
             '(S9a; a régi lap a cella elején nagybetűsített)')


class Fa:
    def __init__(self, gyoker):
        self.gy, self.t = gyoker, {}

    def sorok(self, ut):
        if ut not in self.t:
            with open(os.path.join(self.gy, *ut.split('/')), encoding='utf-8', newline='') as f:
                self.t[ut] = f.read().replace('\r\n', '\n').split('\n')
        return self.t[ut]

    def fej(self, ut):
        return next(x for x in self.sorok(ut) if x and not x.startswith('#')).split('\t')

    def sor(self, ut, **kulcs):
        fej = self.fej(ut)
        jo = [x for x in self.sorok(ut) if x and not x.startswith('#')
              and all(x.split('\t')[fej.index(k)] == v for k, v in kulcs.items())]
        if len(jo) != 1:
            sys.exit('%s %s: %d sorra illik' % (ut, kulcs, len(jo)))
        return dict(zip(fej, jo[0].split('\t')))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--gyoker', required=True, help='munkafa a próza-lépés beírása után')
    fa, ki = Fa(ap.parse_args().gyoker), []

    def ir(azon, pont, lepes, ut, muv, kulcs, regi, uj, dontes, ki_d):
        ki.append([azon, pont, lepes, ut, muv, kulcs, regi.replace('\t', '⇥'), uj.replace('\t', '⇥'), dontes, ki_d])

    def csere(azon, pont, ut, kulcs, mezok, dontes, ki_d, lepes='ismert_lap'):
        """Mezőcsere egy soron: `mezok` {oszlop: (régi részlet, új részlet) vagy a teljes új érték}."""
        m = fa.sor(ut, **kulcs)
        fej, regi = fa.fej(ut), dict(m)
        for o, v in mezok.items():
            if isinstance(v, tuple):
                if m[o].count(v[0]) != 1:
                    sys.exit('%s %s.%s: a régi szöveg %d-szer áll: %s' % (azon, kulcs, o, m[o].count(v[0]), v[0]))
                m[o] = m[o].replace(*v)
            else:
                m[o] = v
        ir(azon, pont, lepes, ut, 'csere', ' | '.join('%s=%s' % x for x in kulcs.items()), '\t'.join(regi[o] for o in fej),
           '\t'.join(m[o] for o in fej), dontes, ki_d)

    def uj_sor(azon, pont, ut, utana, ertekek, dontes, ki_d):
        """Új sor a megadott (egyetlen) sor után; a `regi` a horgonysor teljes szövege."""
        fej = fa.fej(ut)
        h = fa.sor(ut, **utana)
        assert len(ertekek) == len(fej), (azon, len(ertekek), len(fej))
        ir(azon, pont, 'ismert_lap', ut, 'uj_sor', 'utána: ' + ' | '.join('%s=%s' % x for x in utana.items()),
           '\t'.join(h[o] for o in fej), '\t'.join(ertekek), dontes, ki_d)

    def ok_uj(azon, pont, motivum, sorrend, minta, cimke, megj, utana, dontes, ki_d, forras):
        uj_sor(azon, pont, OKOK, utana, [str(sorrend), motivum, minta, cimke, megj, OK_PROV % (pont, forras)], dontes, ki_d)

    def ref(kulcs, dt):
        r = fa.sor(JEL, **kulcs)['dontes_ref']
        return ' · '.join([r] * bool(r) + [dt])

    A, B, C, D = 'DT-F241isma', 'DT-F241ismb', 'DT-F241ismc', 'DT-F241ismd'
    # ---- szótári tábla, amelyet a közös beolvasztó nem ír: a jelölés előtt
    csere('I25', '25. technikai sor', 'adat/forditasok.tsv',
          dict(szotar='TBESG', strong='G1093', entry_id='G1093', jelentes_szam='rovid', mezo='glosszak_hu'),
          {'forditas_hu': 'föld', 'megjegyzes': fa.sor('adat/forditasok.tsv', szotar='TBESG', strong='G1093', entry_id='G1093',
                                                       jelentes_szam='rovid', mezo='glosszak_hu')['megjegyzes']
           + ' · F241-KI23.26: „föld: bolygó” helyett „föld”: a TBESG.txt három sora (earth: planet / country / soil) közül az első '
             'szűkítése az 1Móz 3:19, 3:23 talajára nem áll | scope=manual | forras=konkordancia/TBESG.txt G1093 | ts=2026-12-27'},
          C, KAP, 'ismert_szotar')
    CIM = 'adat/szotar_szakasz_cimke.tsv'
    for n, st, bdb, sz, uj in (('a', 'H0423', 'BDB472', '-/3/-', 'átok (Istentől vagy emberektől)'),
                               ('b', 'H6975', 'BDB7382', '-/1/-', 'tövisbokor')):
        csere('I11' + n, '11. pont', CIM, dict(szotar='BDB', strong=st, bdb_id=bdb, szakasz=sz), {'cimke_hu': uj}, A, SZERK, 'ismert_szotar')

    # ---- a közös sablontábla
    def sab(azon, pont, kulcs, regi, uj, dontes=A, ki_d=SZERK, **mas):
        csere(azon, pont, SAB, dict(kulcs=kulcs),
              dict({'mondat': (regi, uj), 'dontes': SABLON_DONTES % (pont, dontes)} if ki_d == SZERK else {'mondat': (regi, uj)}, **mas),
              dontes, ki_d)
    UTANUK = ('Utánuk a szócikk magyar fordítása következik: a motívum helyeihez tartozó jelentések teljes szövege, a többiből csak az '
              'első szavak („…”); a teljes szócikk a szó-lapon olvasható. A motívum igehelyei kiemelve szerepelnek.')
    sab('I01a', '1. pont', 's4.p2.bevezeto.dolt.heber', 'Utánuk a teljes szócikk magyar fordítása olvasható, a nyelvtani alakokkal és az '
        'igehelyekkel; a motívum igehelyei kiemelve szerepelnek.', UTANUK)
    sab('I01b', '1. pont', 's4.p2.bevezeto.dolt.gorog', 'Utánuk a teljes szócikk magyar fordítása olvasható, a görög alakokkal, a '
        'klasszikus párhuzamokkal és az igehelyekkel; a motívum igehelyei kiemelve szerepelnek.', UTANUK)
    sab('I01c', '1. pont', 's4.p2.app.cim', 'A teljes szótári szócikk', 'A szótári szócikk')
    csere('I02', '2. pont', 'adat/motivum_kapcsolatok.tsv', dict(id_a='HAMART-001', igehely_a='1Móz 12:3', id_b='ISTENTISZT-001', igehely_b='1Móz 12:8'),
          {'funkcio': ('A megfordított lánc után az első oltár és hívás', 'A megfordított lánc után Ábrám először hívja segítségül az Úr nevét')}, A, SZERK)
    sab('I03a', '3. pont', 's5.itelet.nincs_par', 'nincs újszövetségi pár', 'nem az itt vizsgált újszövetségi szavak egyike', eredet='uj')
    sab('I03b', '3. pont', 's5.osszesites.eset.nincs_par', '{n} eset, ahol a görög szó a motívum újszövetségi helyein nem fordul elő',
        '{n} eset, ahol a görög szó nem tartozik az itt vizsgált újszövetségi szavak közé')
    sab('I03c', '3. pont', 's5.hid.nincs_par.tobbi', 'A többi szóhoz a motívum újszövetségi helyein nem társul azonos szó ({n} vers).',
        'A többi szó görög megfelelője nem tartozik az itt vizsgált újszövetségi szavak közé ({n} vers).')
    for n, k, veg in (('a', 's4.p6.szo.nincs_par', ', ezért egyezés nem várható.'), ('b', 's4.p6.szo.nincs_par.helyek', ', ezért egyezés nem várható.'),
                      ('c', 's4.p6.szo.nincs_par.ures', '.'), ('d', 's4.p6.szo.nincs_par.ures.helyek', '.')):
        sab('I04' + n, '4. pont', k, 'az itt vizsgált újszövetségi szavak között nincs párja' + veg,
            'a görög fordítás alapján az itt vizsgált újszövetségi szavak között nem mutatható ki párja.')
    t = fa.sor(SAB, kulcs='d11.targy')
    uj_sor('I05a', '5. pont', SAB, dict(kulcs='d11.targy'),
           ['d11.targy.tematikus', t['mondat'].replace('{elemek|, | és } terjedt ki.', '{elemek|, | és } terjedt ki, továbbá {tematikus}.'),
            t['parameterek'].replace('elemek:lista(lathato),', 'elemek:lista(lathato), tematikus:nev(kereses_tematikus),'), t['szakasz'], 'uj',
            SABLON_DONTES % ('5. pont', A)], A, SZERK)
    uj_sor('I05b', '5. pont', NEV, dict(tipus='kereses_megszoritas'),
           ['kereses_tematikus', 'HAMART-001', 'három tematikus szóra: a gonoszság, a gyász és az eskü-átok szavára',
            'uj; a keresett, de nem lánc-szavak (H7451, H0056, H0423; motivumok/HAMART-001.md, Módszertan) az 1.1 pontban; %s' % A], A, SZERK)

    # ---- 6. pont: Ézs 24:5-6 (DT938)
    csere('I06a', '6. pont', 'adat/motivumok.tsv', dict(id='HAMART-001'),
          {'negativ_kriterium': ('(árar és adámá) együtt áll, mint az 1Móz 3:17-ben.', '(árar és adámá) együtt áll, mint az 1Móz 3:17-ben. '
                                 'Kivétel az Ézs 24:5-6 is, mert ott az átok a földet és minden lakóját éri, nem egy megnevezett népet.')},
          B, 'a szerkesztő, 2026-12-27 („maradjon”; „Mehet így”; DT938)')
    csere('I06b', '6. pont', ELOF, dict(id='HAMART-001', igehely='Ézs 24:5-6'),
          {'kapcsolodas': ('a hely ezért tematikus, nem lexikai kapcsolatként tartozik ide.', 'a hely ezért tematikus, nem lexikai '
                           'kapcsolatként tartozik ide. A vers az örök szövetség megszegéséről szól, mégis ide tartozik: az átok a földet és '
                           'lakóit éri. Az „örök szövetség” kifejezés (berít ólám) az özönvíz után is áll, ott minden élőlényre szól (1Móz '
                           '9:16), és a fejezet az özönvíz képével folytatódik: „az egek csatornái megnyílnak” (Ézs 24:18; vö. 1Móz 7:11). '
                           'Hogy Ézsaiás melyik szövetségre gondol, azt a szöveg nem mondja meg.'),
           'proveniencia': fa.sor(ELOF, id='HAMART-001', igehely='Ézs 24:5-6')['proveniencia']
           + ' · scope=TAHOT-teljes+TAGNT-teljes | forras=lekerdez.py kollokacio H1285 H5769 (n=29; köztük 1Móz 9:16, Ézs 24:5) és H0699 '
             'H6605 (n=3: 1Móz 7:11, Mal 3:10, Ézs 24:18); a szöveg: a szerkesztő, 2026-12-27 („Mehet így”; %s) | ts=2026-12-27T09:15Z' % B},
          B, 'a szerkesztő, 2026-12-27 („maradjon”; „Mehet így”; DT938)')

    # a három új mondat a próza zárásának állítás-listájában (`zaras.py`: ítélet nélküli mondattal nem ír); a versekhez mérve
    AL = 'naplok/KI16_8_ELOKESZITES/allitasok.tsv'
    KV, TV = ('konkordancia/%s.tsv [Igehely=%%s]' % x for x in ('Karoli_1908', 'TAHOT_kivonat'))
    ESOR = 'adat/elofordulasok.tsv [id=HAMART-001 & igehely=Ézs 24:5-6]'
    elozo = 'HK070'
    for azon, mondat, indok, versek in (
            ('HK070a', 'A vers az örök szövetség megszegéséről szól, mégis ide tartozik: az átok a földet és lakóit éri.',
             'Ézs 24:5: „megtörték az örök szövetséget”; 24:6: az átok a földet emészti, és „lakolnak a rajta lakók”', ('Ézs 24:5', 'Ézs 24:6')),
            ('HK070b', 'Az „örök szövetség” kifejezés (berít ólám) az özönvíz után is áll, ott minden élőlényre szól (1Móz 9:16), és a fejezet az '
             'özönvíz képével folytatódik: „az egek csatornái megnyílnak” (Ézs 24:18; vö. 1Móz 7:11).',
             'H1285+H5769: 1Móz 9:16, Ézs 24:5; H0699+H6605: 1Móz 7:11, Ézs 24:18; az idézet egyezik', ('Ézs 24:18', '1Móz 9:16', '1Móz 7:11')),
            ('HK070c', 'Hogy Ézsaiás melyik szövetségre gondol, azt a szöveg nem mondja meg.', 'az Ézs 24:5-6 nem nevezi meg a szövetséget',
             ('Ézs 24:5', 'Ézs 24:6'))):
        ki.append([azon, '6. pont', 'ismert_lap', AL, 'uj_sor', 'utána: azonosito=' + elozo, elozo_sor if elozo != 'HK070' else
                   '⇥'.join(fa.sor(AL, azonosito='HK070')[o] for o in fa.fej(AL)),
                   '⇥'.join([azon, 'HAMART-001', 'kapcsolodas', 'Ézs 24:5-6', mondat, 'tény', 'igaz', indok,
                             '; '.join([ESOR] + [KV % v for v in versek] + [TV % v for v in versek]), '–', '–']), B, VEGR])
        elozo, elozo_sor = azon, ki[-1][7]

    # ---- a kizárt helyek
    k = dict(id='HAMART-001', igehely='Jel 12:16')
    csere('I07a', '7. pont', JEL, k,
          {'indoklas': 'A föld itt az asszonyt segíti: megnyitja a száját, és elnyeli a sárkány folyóvizét; vér nincs a versben. A hely nem '
                       'az átok, a föld és a romlás láncát folytatja.', 'dontes_ref': ref(k, A)}, A, SZERK)
    ok_uj('I07b', '7. pont', 'HAMART-001', 128, 'elnyeli a sárkány folyóvizét', 'csak tematikus párhuzam, lexikai kapcsolat nélkül',
          'a kapcsolat tartalmi, a szó nem közös', dict(sorrend='127', id='HAMART-001'), D, VEGR, 'a Jel 12:16 új indoka a meglévő okhoz (%s)' % D)
    ok_uj('I08a', '8. pont', 'HAMART-001', 100, 'nem a föld gyászol', 'bálvány miatti gyász, nem a föld gyásza',
          'Samaria lakói Bét-Aven borjúját siratják; nem a föld gyászol, és a lánc szava nem áll a versben', dict(sorrend='126', id='HAMART-001'),
          A, SZERK, 'saját ok a Hós 10:5-nek (%s; a szerkesztő, 2026-12-27)' % A)
    uj_sor('I08b', '8. pont', NEV, dict(tipus='ok_cella', kulcs='a föld gyásza vagy pusztulása a lánc szava nélkül'),
           ['ok_cella', 'bálvány miatti gyász, nem a föld gyásza', 'Bálvány miatti gyász, nem a föld gyásza', OK_EREDET], A, SZERK)
    csere('I09', '9. pont', ELOF, dict(id='HAMART-001', igehely='1Móz 9:11'),
          {'funkcio': ('a szövetség kizárja a föld újabb elvesztését', 'a szövetség kizárja, hogy özönvíz újra elveszítse a földet')}, A, SZERK)
    # 10. pont: mondat a kézi forrásban (a próza-lépés HM103-a után)
    r10 = 'A helyeket három keresés ellenőrzi; a számok a 2026. november 12-i mérésé.'
    db = '\n'.join(fa.sorok('motivumok/HAMART-001.md')).count(r10)
    if db != 1:
        sys.exit('10. pont: a mondat %d-szer áll' % db)
    ir('I10a', '10. pont', 'ismert_lap', 'motivumok/HAMART-001.md', 'mondat', 'HM103', r10,
       'A helyeket három keresés ellenőrzi; a három keresés versszáma a 2026. november 12-i mérésé.', A, SZERK)
    csere('I10b', '10. pont', 'naplok/KI16_8_ELOKESZITES/javasolt_mondatok.tsv', dict(azonosito='HM103'),
          {'uj_mondat': (r10, 'A helyeket három keresés ellenőrzi; a három keresés versszáma a 2026. november 12-i mérésé.'),
           'allapot': 'jóváhagyva (a szerkesztő, 2026-12-27: „Igen, az olvasás előtt”; a 2026-12-24-i alak pontosítása)'}, A, SZERK)
    uj_sor('I12', '12. pont', 'adat/tematikus_temak.tsv', dict(id='HAMART-001', tema_id='NAVE-0312'),
           ['HAMART-001', 'Nave', 'NAVE-0312|Arts of', 'ANTEDILUVIANS / Arts of', 'kizart',
            'altétel: a tárgymutató az 1Móz 6:14–22 egészére, a bárka építésére utal; a motívum verse (6:17) csak a tartomány belsejében áll',
            'scope=manual | forras=F241-KI23.26, 12. pont: a sor kimarad (%s; a szerkesztő, 2026-12-27) | ts=2026-12-27' % A], A, SZERK)
    for v in ('21', '22', '23', '24'):
        k = dict(id='ISTENTISZT-001', igehely='1Móz 25:' + v)
        csere('I13_' + v, '13. pont', JEL, k,
              {'indoklas': 'A névadás előzménye: a 25:21-ben Izsák könyörög, a 25:22–24 az ikrek terhességéről szól; a hívás igéje és a név '
                           'szava egyikben sem áll.', 'dontes_ref': ref(k, A)}, A, SZERK)
    ok_uj('I13_ok', '13. pont', 'ISTENTISZT-001', 6, '^a névadás előzménye', 'a névadás előzménye',
          'a 25:21-ben Izsák könyörög, a 25:22–24 az ikrek terhességéről szól; a hívás igéje és a név szava egyikben sem áll',
          dict(sorrend='5', id='ISTENTISZT-001'), A, SZERK, 'saját ok az 1Móz 25:21–24-nek, a „névadás” (40.) mintája előtt (%s; a szerkesztő, 2026-12-27)' % A)
    uj_sor('I13_nev', '13. pont', NEV, dict(tipus='ok_cella', kulcs='névadás'), ['ok_cella', 'a névadás előzménye', 'A névadás előzménye', OK_EREDET], A, SZERK)
    csere('I14', '14. pont', 'adat/kapcsolatok.tsv', dict(forras_igehely='2Móz 33:19', cel_igehely='2Móz 34:5', id='ISTENTISZT-001'),
          {'indoklas': 'Ugyanaz a jelenet: a 33:19 ígérete és a 34:5 jelenete, azonos szerkezettel (kárá + besém + Jahve).'}, A, SZERK)
    s = fa.sor(SAB, kulcs='s4.p3.sor')
    uj_sor('I15', '15. pont', SAB, dict(kulcs='s4.p3.sor'),
           ['s4.p3.sor.cikkek', s['mondat'].replace('{reszek', 'kapcsolódó szócikkek: {reszek'), s['parameterek'], s['szakasz'], 'uj',
            SABLON_DONTES % ('15. pont', A)], A, SZERK)

    # ---- a technikai sorok (a szótári hat a csere/ismert_szotar.tsv-ben, a 16. és a 135. csak kód)
    for n, v in (('a', 'Ef 2:1'), ('b', 'Ef 2:3')):
        k = dict(id='HAMART-001', igehely=v)
        csere('I27' + n, '27. technikai sor', JEL, k,
              {'indoklas': ('„Természet szerint a harag fiai” —', 'Az Ef 2:3-mal egy szakasz („természet szerint haragnak fiai valánk”) —'
                            if n == 'a' else '„természet szerint haragnak fiai valánk” —'), 'dontes_ref': ref(k, C)}, C, KAP)
    csere('I27c', '27. technikai sor', OKOK, dict(sorrend='111', id='HAMART-001'), {'minta': ('harag fiai', 'harag(?:nak)? fiai')}, C, VEGR)
    P = 'f22/valaszok/sonnet/Ezs.jsonl'
    for ut in ('adat/karoli_strong/parok_Ezs.tsv', 'adat/karoli_strong/szavak_Ezs.tsv'):
        f = fa.sorok(ut)[0]
        assert f.startswith('# proveniencia') and f.count(P + ', ') == 1
        ir('I128_fej_' + ut.split('/')[-1][:5], '128. technikai sor', 'ismert_lap', ut, 'csere', 'proveniencia-sor', f,
           f.replace(P + ', ', P + ', f22/valaszok/sonnet/Ezs_javito.jsonl, '), C, KAP)
    uj_sor('I128_par', '128. technikai sor', 'adat/karoli_strong/parok_Ezs.tsv', dict(vers='Ézs 43:22', hu_sorszam='5'),
           ['Ézs 43:22', '6', 'segítségül', '5', fa.sor('adat/karoli_strong/parok_Ezs.tsv', vers='Ézs 43:22', hu_sorszam='5')['er_szo'], 'H7121',
            'alacsony', 'S'], C, KAP)
    SZ = 'adat/karoli_strong/szavak_Ezs.tsv'
    csere('I128_hu', '128. technikai sor', SZ, dict(vers='Ézs 43:22', oldal='hu', sorszam='6'),
          {'allapot': 'parositva', 'partner_sorszam': '5', 'strong': 'H7121'}, C, KAP)
    csere('I128_er', '128. technikai sor', SZ, dict(vers='Ézs 43:22', oldal='er', sorszam='5'), {'partner_sorszam': '5,6'}, C, KAP)
    sab('I138', '138. technikai sor', 's4.p2.app.fejcim.arami.vege', '({strong}: {i}. szócikk a {n} közül)', '(a szótár {i}. szócikke a {n} közül)',
        C, KAP, parameterek='i:szam, n:szam')

    def kiir(nev, sorok, megj):
        with open(os.path.join(ITT, nev), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# GENERÁLT: naplok/BEOLVASZTAS/ismert/lap_keszit.py — kézzel nem szerkesztendő; ⇥ = tabulátor; %s\n' % megj)
            f.write('# proveniencia: scope=NYITOTT_HELYEK 2026-12-26, 1–15. pont és a 12 technikai sor; Ézs 24:5-6 | forras=manual, a régi '
                    'oldal a hét beírás utáni szimulált állapoté | ts=2026-12-27\n')
            f.write('\n'.join('\t'.join(s) for s in [FEJ] + sorok) + '\n')
        print('%s: %d sor' % (nev, len(sorok)))
    kiir('lap_csere.tsv', ki, 'uj_sor: a `regi` a horgonysor, az új sor utána áll')
    lap, ki = ki, []
    KK = 'adat/nyilt_kodkonyv.tsv'
    for azon, utana, cimke, en in (
            ('K08', 'a föld gyásza vagy pusztulása a lánc szava nélkül', 'bálvány miatti gyász, nem a föld gyásza', 'mourning over an idol, not the mourning of the land'),
            ('K13', 'névadás', 'a névadás előzménye', 'the events leading up to the name-giving')):
        fej = fa.fej(KK)
        h = fa.sor(KK, ertek=utana)
        ir(azon, azon[1:].lstrip('0') + '. pont', 'ismert_lap', KK, 'uj_sor', 'utána: ertek=' + utana, '\t'.join(h[o] for o in fej),
           '\t'.join(['kizarasok.tsv', 'kizaras_oka', cimke, 'Kizárási ok: %s.' % cimke, 'Reason for exclusion: %s.' % en, en,
                      OK_PROV % (azon[1:].lstrip('0') + '. pont', 'a zárt érték angol címkéje, javaslat (%s; claude-opus-5-6)' % D)]), D,
           'JÓVÁHAGYÁSRA VÁR (angol szöveg)')
    kiir('kodkonyv_javaslat.tsv', ki, 'csak jóváhagyás után írható be (`beir_ismert.py --lista`)')


if __name__ == '__main__':
    main()
