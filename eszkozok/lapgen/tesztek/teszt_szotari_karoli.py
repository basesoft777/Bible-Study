"""A 4.13 (Károli-megfelelők) és a 4.14 (rejtett és hamis párhuzam) pont: a számítás szabályai és a lap.

A szabályok a régi `szerep_karoli.py` logikáját követik (a HAMART-lapon a két pont bájtra egyezik a referenciával:
a regresszió méri); itt a szabályok külön, kis bemeneten állnak, és a két mintalap számai az adatból.
"""
import unittest

import kozos
from kozos import MINTALAPOK
from lapgen import bemenet, fo, ismetles, konfig
from lapgen.bemenet import karoli_szo as karoli_be
from lapgen.bemenet import szavak as szavak_be
from lapgen.megjelenites.md.iro import MEGJEGYZES
from lapgen.szamitas import szotari_karoli
from lapgen.szoveg import MotivumId

import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_LAPOK = {}


def lap(azonosito):
    if azonosito not in _LAPOK:
        _LAPOK[azonosito] = kozos.lap_keszit(azonosito)
    return _LAPOK[azonosito]


def lathato(sor):
    return ''.join(sor.szoveg[k:v] for k, v, f in sor.tartomanyok if f != MEGJEGYZES)


def pont(azonosito, cim):
    """A pont látható sorai a címétől a következő címsorig vagy a blokk végéig."""
    sorok = lap(azonosito).nezetek[konfig.NEZET_TUDOMANYOS]
    kezd = next(i for i, s in enumerate(sorok) if s.szoveg.startswith('#### ') and cim in s.szoveg)
    veg = next(i for i, s in enumerate(sorok) if i > kezd and (s.szoveg.startswith('#') or 'GENERÁLT-VÉGE' in s.szoveg))
    return [lathato(s) for s in sorok[kezd:veg]]


class Bemenet(unittest.TestCase):
    def test_szotari_alak_es_egyezes(self):
        """A szótári alak a táblából jön, kisbetűvel; a táblában nem álló szó szótári alakja maga a szó. A ragozott
        alak a kulcsszóval egyezik, ha vele kezdődik, és utána legfeljebb három betű áll."""
        alakok = karoli_be.b55_szotari_alakok(bemenet.Bemenet(kozos.GYOKER))
        self.assertEqual(alakok.lemma('földet'), 'föld')
        self.assertEqual(alakok.lemma('Xyzabc'), 'xyzabc')
        self.assertTrue(alakok.egyezik('hívnám', 'hív', konfig.KAROLI_ELOTAG_MARADEK))
        self.assertFalse(alakok.egyezik('rendeléseit', 'rend', konfig.KAROLI_ELOTAG_MARADEK))

    def test_gk19_minden_par_szamit(self):
        """GK-19: a Károli–Strong párosítás minden párja számít, szűrő nélkül: a vers párjainak száma a tábla
        sorainak száma. A tartomány-kulcsra és a nem párosított könyvre az eredmény kimondottan üres."""
        b = bemenet.Bemenet(kozos.GYOKER)
        parositas = szavak_be.b54_karoli_parok(b)
        utvonal = next(u for u in b._utvonalak('B54') if u.endswith('parok_1Moz.tsv'))
        tabla = b._tabla('B54', utvonal=utvonal, oszlopok=('vers', 'hu_szo', 'strong'))
        v = tabla.oszlop('vers')
        self.assertEqual(len(parositas.parok('1Móz 3:17')), sum(1 for sor in tabla.sorok if sor[v] == '1Móz 3:17'))
        self.assertTrue(parositas.parok('1Móz 3:17'))
        self.assertEqual(tuple(parositas.parok('1Móz 4:10-11')), ())
        self.assertEqual(tuple(parositas.parok('Nincs 1:1')), ())

    def test_a_ket_pont_csak_jovahagyott_motivumon_epul(self):
        """A két pontot csak a motívum saját, aktív sora kapcsolja be; a minden motívumra szóló (`*`) sor és a nem
        aktív sor nem (a régi szabály: a funkció motívumonként jóváhagyott)."""
        b = bemenet.Bemenet(kozos.GYOKER)
        self.assertTrue(karoli_be.b53_karoli_pontok(b, MotivumId('HAMART-001')))
        self.assertFalse(karoli_be.b53_karoli_pontok(b, MotivumId('NINCS-999')))
        repo = kozos.alap_minirepo(
            jegyzek_sorok=[('B53', 'adat/funkcio_kapcsolok.tsv', 'k', 'igen', '-', '-', 'aktiv', '-', '-', 'manual')],
            tovabbi={'adat/funkcio_kapcsolok.tsv': kozos.tsv(
                ('kapcsolo', 'id', 'allapot'), ('KAROLI_MEGFELELOK', '*', 'aktiv'),
                ('KAROLI_MEGFELELOK', 'PROBA-001', 'aktiv'), ('KAROLI_MEGFELELOK', 'PROBA-002', 'felfuggesztve'))})
        try:
            mini = bemenet.Bemenet(repo.gyoker)
            self.assertTrue(karoli_be.b53_karoli_pontok(mini, MotivumId('PROBA-001')))
            self.assertFalse(karoli_be.b53_karoli_pontok(mini, MotivumId('PROBA-002')))
            self.assertFalse(karoli_be.b53_karoli_pontok(mini, MotivumId('PROBA-003')))
        finally:
            repo.torol()

    def test_nyelvtani_szo(self):
        nyelvtani = karoli_be.b69_nyelvtani(bemenet.Bemenet(kozos.GYOKER))
        self.assertIn('H9001', nyelvtani)
        self.assertNotIn('H0127', nyelvtani)


class ALapon(unittest.TestCase):
    def test_a_szamok_osszeadodnak(self):
        """4.13: a szócsaládok listájának sorai és a bevezető száma egyezik; minden sor helyszáma a felsorolt
        igehelyek száma. 4.14: a hamis párhuzam könyvenkénti listájának összege a kimondott versszám."""
        for azonosito in MINTALAPOK:
            modell = lap(azonosito)
            sorok13 = pont(azonosito, 'Károli-megfelelők')
            csaladok = [s for s in sorok13 if s.startswith('- **')]
            self.assertIn('a Károli %d különböző magyar szót használ' % len(csaladok), sorok13[2], azonosito)
            for sor in csaladok:
                szam = int(sor.split('** (')[1].split(')')[0])
                self.assertEqual(szam, len(sor.rsplit(': ', 1)[1].split(', ')), sor[:40])
            sorok14 = pont(azonosito, 'Rejtett / hamis párhuzam')
            konyvsorok = [s for s in sorok14 if s.startswith('- ') and s.endswith(' vers')]
            osszeg = sum(int(s.rsplit(' — ', 1)[1].split(' ')[0]) for s in konyvsorok)
            if konyvsorok:   # a mai s4.p14.hamis.cim (a szerkesztő, 2026-11-25)
                self.assertIn('**Hamis párhuzam:** %d olyan Károli-vers következik könyvenként' % osszeg,
                              '\n'.join(sorok14), azonosito)
            if konyvsorok:
                self.assertIn('<summary>A %d vers</summary>' % osszeg, '\n'.join(sorok14), azonosito)
            self.assertTrue(modell.nezetek)

    def test_egy_mennyiseg_egy_hely(self):
        """4.14 (az integrátor, 2026-12-01, (A1); Sol 7.): a rejtett és a hamis párhuzam száma csak a törzsben áll;
        a bevezető „… nincs” mondata pontosan akkor áll, amikor a törzs 0-t mondó címe elmarad; a kulcsszólista
        egyszer áll; „Következtetés:” címke nincs."""
        for azonosito in MINTALAPOK:
            szoveg = '\n'.join(pont(azonosito, 'Rejtett / hamis párhuzam'))
            van_rejtett = '**Rejtett párhuzam** (a motívum szava áll, de a Károli nem a kulcsszóval fordítja) —' in szoveg
            self.assertNotEqual(van_rejtett, '**Rejtett párhuzam** nincs' in szoveg, azonosito)
            van_hamis = 'olyan Károli-vers következik könyvenként' in szoveg
            self.assertNotEqual(van_hamis, '**Hamis párhuzam** nincs' in szoveg, azonosito)
            self.assertNotIn('— 0 hely.', szoveg, azonosito)
            self.assertNotIn('**Hamis párhuzam:** 0 olyan', szoveg, azonosito)
            self.assertNotIn('Szavanként jellemző magyar megfelelő', szoveg, azonosito)
            self.assertNotIn('Következtetés:', szoveg, azonosito)
            self.assertNotRegex(szoveg, r'\): \d+ (hely|vers), ', azonosito)   # a bevezető nem ismétli a számot

    def test_gk19_nincs_bizonyossagi_cimke_es_paronkenti_jeloles(self):
        """GK-19: a két pont látható szövegében nincs bizonyossági címke, százalékos párosítási pontosság és
        páronkénti jelölés (a párosítás pontossága egyszer, a Módszertanban áll)."""
        for azonosito in MINTALAPOK:
            szoveg = '\n'.join(pont(azonosito, 'Károli-megfelelők') + pont(azonosito, 'Rejtett / hamis párhuzam'))
            for tiltott in ('95,06', 'bizonyosság', 'megbízhatóság:', 'javaslat-állapot', '*jelölt:'):
                self.assertNotIn(tiltott, szoveg, '%s: %s' % (azonosito, tiltott))

    def test_a_forrassor_a_nevtablabol_jon(self):
        """A három nyelvfüggetlen pont (4.12, 4.13, 4.14) záró forrássora olvasói forrásneveket sorol fel (fájlnév
        nélkül); a belső proveniencia megjegyzésben áll mögötte."""
        for azonosito in MINTALAPOK:
            sorok = lap(azonosito).nezetek[konfig.NEZET_TUDOMANYOS]
            forrassorok = [s for s in sorok if s.szoveg.startswith('*(forrás: ')]
            self.assertEqual(len(forrassorok), 3, azonosito)
            for sor in forrassorok:
                lathato_resz = lathato(sor)
                self.assertNotIn('.tsv', lathato_resz)
                self.assertNotIn('proveniencia', lathato_resz)
                self.assertIn('<!-- eredeti: *(proveniencia: scope=', sor.szoveg)

    def test_a_hamart_szamai(self):
        """A HAMART-lap ismert számai (a jóváhagyott lap szerint): 23 szócsalád (F270, HF26: a motívum szavához nem
        tartozó „szín” és „elátkoz” kiesik; előtte 25), 2 kulcsszavas szó, 1 rejtett párhuzam, 2066 hamis párhuzam
        (F270, HF11: a héber kulcsszó csak ószövetségi versen mér; előtte 2310).
        F241 D19 (K36, HF95): 22 szócsalád — az „elveszessek” szótári alakja „elveszt”, így az „elvesztésére”
        családjába olvad (előtte 23)."""
        szoveg13 = '\n'.join(pont('HAMART-001', 'Károli-megfelelők'))
        szoveg14 = '\n'.join(pont('HAMART-001', 'Rejtett / hamis párhuzam'))
        self.assertIn('A motívum 49 helye közül 48 helyen áll a motívum szavának Károli-megfelelője; ezeken a Károli 22 '
                      'különböző magyar szót használ', szoveg13)   # F241-D23 M2
        # DT-F280b (F280.19, 1.9): „2 szónak” a „2-nak” helyett
        self.assertIn('a motívum 15 szava közül 2 szónak van', szoveg14)
        self.assertIn('— 1 hely.', szoveg14)
        # F241 D23 (DT-F241w): a hamis párhuzam a teljes Károliban keres, szövetségi szűrés nélkül: 2066 -> 2289; a csapat-ág
        # (#1198) Károli-adata után 2294 (a main régi, szövetségi alapú értéke ugyanott 2066 -> 2067);
        # M7 (DT-F241zy): 5 vers fölött összegző mondat, a teljes lista a lenyílóban
        self.assertIn('<summary>A 2294 vers</summary>', szoveg14)
        # DT-F241zzj: a HAMART kombinációi egyszavasak, ezért az „eredetiben nem a motívum szava” alak áll
        self.assertIn('A Károliban 2294 vers van, amelyben a magyar kulcsszó áll, de az eredetiben nem a motívum szava; '
                      'például 1Móz 1:1, 1Móz 1:2, 1Móz 1:10, 1Móz 1:11 és 1Móz 1:12.', szoveg14)
        self.assertIn('**Hamis párhuzam** (a magyar kulcsszó áll, de az eredetiben nem a motívum szava): ', szoveg14)
        self.assertIn('a hozzá tartozó eredeti szó nem.', szoveg14)

    def test_a_hamis_parhuzam_szoveg_a_kombinacio_szoarany_szerint(self):
        """F241 D23 (DT-F241zzj, integrátori döntés 2026-12-13): egyszavas kombináció (HAMART; a TEREMT-lapon a pont nem áll) → „nem a motívum
        szava”, többszavas kombináció (ISTENTISZT: קָרָא + שֵׁם; vegyes lapon is) → „a motívum szókapcsolata nem”;
        a címke, a listafej és az összegző mondat együtt vált."""
        kapcs = ('de az eredetiben a motívum szókapcsolata nem', 'a hozzá tartozó eredeti szókapcsolat nem.')
        szo = ('de az eredetiben nem a motívum szava', 'a hozzá tartozó eredeti szó nem.')
        for azonosito, varazs, tiltott in (('ISTENTISZT-001', kapcs, szo), ('HAMART-001', szo, kapcs)):
            szoveg = '\n'.join(pont(azonosito, 'Rejtett / hamis párhuzam'))
            for resz in varazs:
                self.assertIn(resz, szoveg, azonosito)
            for resz in tiltott:
                self.assertNotIn(resz, szoveg, azonosito)


class SzamitasSzabalyai(unittest.TestCase):
    def test_szocsalad_olvadas(self):
        """A ragozott maradék a rövidebb, legalább öt betűs szótári alakba olvad; a rövidebb alapba nem."""
        f = type('F', (), {'b': bemenet.Bemenet(kozos.GYOKER)})()
        sz = szotari_karoli._Szamolo(f)
        ig = lambda kod: bemenet.b63_konyvek(f.b).igehely(kod)   # noqa: E731
        tetelek = [('erőszak', ['erőszak'], [ig('1Móz 6:13')]),
                   ('erőszakossággal', ['erőszakossággal'], [ig('Ez 8:17')]),
                   ('úr', ['Úr'], [ig('1Móz 4:26')]), ('úrnak', ['Úrnak'], [ig('1Móz 12:8')])]
        csaladok = {lemma: (alakok, [h.kod for h in helyek]) for lemma, alakok, helyek in sz.szocsalad(tetelek)}
        self.assertEqual(csaladok['erőszak'], (['erőszak', 'erőszakossággal'], ['1Móz 6:13', 'Ez 8:17']))
        self.assertIn('úrnak', csaladok)   # az „úr” két betűs: abba nem olvad semmi

    def test_az_azonos_helylista_nem_ismetles_a_lapon(self):
        """A 4.13 két szócsaládja ugyanazt a hosszú igehely-listát hordozza („hív” és „segítségül” az
        ISTENTISZT-lapon: 18-18 hely): a figyelő ezt nem jelzi, mert a felsorolás nem próza. (A szabály két
        irányát a `teszt_ismetles.py` méri kis bemeneten.)"""
        sorok = lap('ISTENTISZT-001').nezetek[konfig.NEZET_TUDOMANYOS]
        listak = [n for n, s in enumerate(sorok, start=1) if s.szoveg.startswith('- **') and '** (18) — ' in s.szoveg]
        self.assertGreaterEqual(len(listak), 2)
        erintett = [t for t in ismetles.ismetlesek(sorok) if {n for n, _hol in t.helyek} <= set(listak)]
        self.assertEqual(erintett, [])


if __name__ == '__main__':
    unittest.main()
