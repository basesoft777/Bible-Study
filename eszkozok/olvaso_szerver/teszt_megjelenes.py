"""A Megjelenés (betűkészlet, színséma, mód; F-BETU, 2026-11-16) tesztjei: unittest.

Futtatás: `python eszkozok/teszt_futtat.py --fajl teszt_megjelenes` (a CLAUDE.md szerint csak a tesztfuttatóval).

- a 20 téma (10 séma × világos/sötét) kontrasztja, gépi WCAG 2.1 AA mérés: a szöveg-párok ≥ 4,5:1, a vonal ≥ 3:1, a műfajszínek
  (a kánon-sáv és a könyvválasztó kiválasztott gombja, ahol a felirat a panel színével áll a műfajszínen) a három új sémában ≥ 4,5:1,
  a Klasszikusban (a mai tokenek változatlanul) ≥ 3:1;
- CSP: a betűk csak saját fájlból (a `fonts.css` minden `url()`-je relatív, létező fájl a `statikus/fonts/` alatt; minden családnak
  van OFL-licencszövege; a CSP külső forrást nem enged);
- a token-blokk: minden betűkészlet × séma × mód (a rendszer módot világos és sötét rendszer-beállítással) a várt tokenekre
  oldódik fel (egy kis kaszkád-feloldóval, böngésző nélkül);
- a regiszter-őr (az új osztályok a regiszterben vagy a kizárt listán);
- pardes.db és Flask mellett: mind a 4 × 4 × 3 kombináció (a sütikkel) kirajzol, a `<html>` jelölői a választottak, az ETag
  választásonként más, a lap-gyorsítótár nem szaporodik.
A tesztek csak olvasnak; a repóba nem írnak.
"""
import os
import re
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

D = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(D)).replace('\\', '/') + '/'
sys.path.insert(0, D)

import arculat

try:
    import flask  # noqa: F401
    VAN_FLASK = True
except ImportError:
    VAN_FLASK = False

DB = os.environ.get('PARDES_DB') or (GY + 'pardes.db')
VAN_DB = os.path.exists(DB)
FONTS = os.path.join(D, 'statikus', 'fonts')


def fenyesseg(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def kontraszt(a, b):
    x, y = fenyesseg(a), fenyesseg(b)
    return (max(x, y) + 0.05) / (min(x, y) + 0.05)


# a mért párok (a SZINSEMAK_PALETTA_2026-11-16.md szerint): (előtér, háttér, küszöb, mire)
PAROK = [('fg', 'bg', 4.5, 'szöveg a lapon'), ('fg', 'panel', 4.5, 'szöveg a panelen'), ('fg', 'accent-soft', 4.5, 'szöveg a kijelölésen'),
         ('muted', 'bg', 4.5, 'másodlagos a lapon'), ('muted', 'panel', 4.5, 'másodlagos a panelen'),
         ('accent', 'bg', 4.5, 'kiemelés a lapon'), ('accent', 'panel', 4.5, 'kiemelés a panelen'),
         ('accent', 'accent-soft', 4.5, 'versszám a kijelölésen'), ('gold', 'gold-soft', 4.5, 'modell-kimenet címke'),
         ('gold', 'panel', 4.5, 'modell-kimenet a panelen'), ('bg', 'accent', 4.5, 'a kiválasztott mód gombja (lap színű felirat a kiemelésen)'),
         ('low', 'bg', 3.0, 'low vonal a lapon')]
MUFAJ = ('g-apok', 'g-bolcs', 'g-ev', 'g-kis', 'g-lev', 'g-prof', 'g-tor', 'g-tort')


class TestKontraszt(unittest.TestCase):
    """Mind a 20 téma átmegy a WCAG 2.1 AA-n (gépi mérés a token-fájl értékein)."""

    @classmethod
    def setUpClass(cls):
        cls.adat = arculat.Arculat.betolt().adat

    def test_husz_tema(self):
        self.assertEqual(len(arculat.SZINEK) * len(arculat.TEMAK), 20)

    def test_szoveg_parok(self):
        hibak = []
        for sz in arculat.SZINEK:
            for t in arculat.TEMAK:
                c = arculat.szinek(self.adat, sz, t)
                for elo, hat, kuszob, mire in PAROK:
                    k = kontraszt(c[elo], c[hat])
                    if k < kuszob:
                        hibak.append('%s-%s: %s (%s/%s) %.2f < %.1f' % (sz, t, mire, elo, hat, k, kuszob))
        self.assertEqual(hibak, [])

    def test_mufajszinek(self):
        hibak = []
        for sz in arculat.SZINEK:
            kuszob = 3.0 if sz == 'klasszikus' else 4.5
            for t in arculat.TEMAK:
                c = arculat.szinek(self.adat, sz, t)
                for g in MUFAJ:
                    for hat in ('bg', 'panel'):
                        k = kontraszt(c[g], c[hat])
                        if k < kuszob:
                            hibak.append('%s-%s: %s/%s %.2f < %.1f' % (sz, t, g, hat, k, kuszob))
        self.assertEqual(hibak, [])

    def test_a_klasszikus_a_mai_tokenek(self):
        """A Klasszikus séma a `szin` csoport: a séma-felülírások között nincs. A lap (világos) és a panel (sötét) a vászon erősebb
        lap–panel elválású módosítása szerint (a sötét lap és a világos panel a mai)."""
        self.assertNotIn('klasszikus', self.adat['szinsema'])
        self.assertEqual(self.adat['szin']['bg'], {'light': '#efece4', 'dark': '#151918'})
        self.assertEqual(self.adat['szin']['panel'], {'light': '#fffdf8', 'dark': '#2b312f'})

    def test_az_arnyek_nem_vilagos(self):
        """Az árnyék (color-mix az arnyek tokenből) minden témában sötét: sötét módban fekete, világosban a séma fg-je, szükség esetén sötétítve."""
        for sz in arculat.SZINEK:
            for t in arculat.TEMAK:
                self.assertLess(fenyesseg(arculat.szinek(self.adat, sz, t)['arnyek']), 0.05, (sz, t))


class TestBetuk(unittest.TestCase):
    """CSP: a betűk saját fájlból; minden készlet minden szerepe ismert, helyben tárolt családdal kezdődik."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(D, 'statikus', 'fonts.css'), encoding='utf-8') as f:
            cls.css = f.read()
        cls.csaladok = set(re.findall(r"font-family: '([^']+)'", cls.css))

    def test_nincs_kulso_forras(self):
        self.assertNotIn('@import', self.css)
        self.assertNotRegex(self.css, r'(?i)https?:|//[a-z]')
        for u in re.findall(r'url\(([^)]+)\)', self.css):
            self.assertRegex(u, r'^fonts/[A-Za-z0-9-]+\.woff2$', u)
            self.assertTrue(os.path.exists(os.path.join(D, 'statikus', u)), u)

    def test_a_csp_kulso_forrast_nem_enged(self):
        with open(os.path.join(D, 'alkalmazas.py'), encoding='utf-8') as f:
            csp = re.search(r'^CSP = "([^"]+)"', f.read(), re.M).group(1)
        self.assertIn("default-src 'self'", csp)
        self.assertNotIn('font-src', csp)              # a default-src 'self' érvényes a betűkre
        self.assertNotRegex(csp, r'https?:')

    def test_minden_woff2_hivatkozott_es_minden_csaladnak_licence(self):
        fajlok = {f for f in os.listdir(FONTS) if f.endswith('.woff2')}
        hiv = {u[len('fonts/'):] for u in re.findall(r'url\(([^)]+)\)', self.css)}
        self.assertEqual(sorted(fajlok - hiv), [], 'hivatkozatlan betűfájl')
        for cs in self.csaladok:
            ofl = os.path.join(FONTS, 'OFL-%s.txt' % cs.replace(' ', ''))
            self.assertTrue(os.path.exists(ofl), cs)
            with open(ofl, encoding='utf-8') as f:
                self.assertIn('SIL OPEN FONT LICENSE Version 1.1', f.read(), cs)

    def test_minden_keszlet_helyben_tarolt_csaladdal(self):
        adat = arculat.Arculat.betolt().adat
        for b in arculat.BETUK:
            for szerep, stack in arculat.betucsaladok(adat, b).items():
                elso = re.match(r'"([^"]+)"', stack).group(1)
                self.assertIn(elso, self.csaladok, '%s.%s: %s' % (b, szerep, elso))

    def test_a_gorog_es_a_heber_reszhalmaz(self):
        """Görög szerepű családnak van görög (és a politonikushoz greek-ext) részhalmaza; héber szerepűnek héber."""
        adat = arculat.Arculat.betolt().adat
        for b in arculat.BETUK:
            cs = arculat.betucsaladok(adat, b)
            gr = re.match(r'"([^"]+)"', cs['gr']).group(1).replace(' ', '')
            he = re.match(r'"([^"]+)"', cs['he']).group(1).replace(' ', '')
            for resz in ('greek', 'greek-ext'):
                self.assertTrue(any(f.startswith(gr + '-normal-') and f.endswith('-%s.woff2' % resz) for f in os.listdir(FONTS)), (b, gr, resz))
            self.assertTrue(any(f.startswith(he + '-') and f.endswith('-hebrew.woff2') for f in os.listdir(FONTS)), (b, he))


def _szabalyok(css):
    """A token-blokk szabályai: [(attribútum-feltételek, csak sötét rendszer-beállításnál?, {változó: érték})], forrássorrendben."""
    ki = []
    media = False
    for sor in css.splitlines():
        s = sor.strip()
        if s.startswith('@media (prefers-color-scheme: dark)'):
            media = True
            continue
        if s == '}' and media and not sor.startswith('  '):
            media = False
            continue
        m = re.match(r'^:root((?:\[[a-z-]+="[a-z]+"\])*) \{ (.*) \}$', s)
        if m:
            felt = dict(re.findall(r'\[([a-z-]+)="([a-z]+)"\]', m.group(1)))
            ki.append((felt, media, dict(re.findall(r'(--[a-z0-9-]+): ([^;]+);', m.group(2)))))
    gy = css[css.index(':root {'):]
    gy = gy[:gy.index('\n}')]
    ki.insert(0, ({}, False, dict(re.findall(r'(--[a-z0-9-]+): ([^;]+);', gy))))
    return ki


def felold(szabalyok, attr, rendszer_sotet):
    """A látott CSS-változók egy `<html>`-jelölő-készletre (specificitás = a feltételek száma, egyenlőnél a forrássorrend)."""
    illo = [(len(f), i, d) for i, (f, med, d) in enumerate(szabalyok)
            if all(attr.get(k) == v for k, v in f.items()) and (not med or rendszer_sotet)]
    ki = {}
    for _, _, d in sorted(illo, key=lambda x: (x[0], x[1])):
        ki.update(d)
    return ki


class TestTokenBlokk(unittest.TestCase):
    """Mind a 4 × 4 × 3 kombináció (a rendszer mód kétféle rendszer-beállítással) a várt tokenekre oldódik fel."""

    @classmethod
    def setUpClass(cls):
        cls.a = arculat.Arculat.betolt()
        cls.sz = _szabalyok(cls.a.css)

    def test_minden_kombinacio(self):
        db = 0
        for b in arculat.BETUK:
            for sz in arculat.SZINEK:
                for mod in arculat.MODOK:
                    for rendszer_sotet in (False, True):
                        attr = {'data-betu': b, 'data-szin': sz, 'data-mod': mod}
                        v = felold(self.sz, attr, rendszer_sotet)
                        tema = 'dark' if mod == 'sotet' or (mod == 'rendszer' and rendszer_sotet) else 'light'
                        for n, e in arculat.szinek(self.a.adat, sz, tema).items():
                            self.assertEqual(v['--' + n], e, (b, sz, mod, rendszer_sotet, n))
                        for n, e in arculat.betucsaladok(self.a.adat, b).items():
                            self.assertEqual(v['--font-' + n], e, (b, sz, mod, n))
                        # a pöttyök a látott módot mutatják
                        self.assertEqual(v['--minta-papir-lap'], arculat.szinek(self.a.adat, 'papir', tema)['bg'])
                        self.assertEqual(v['--fs-torzs'], self.a.adat['betumeret']['torzs'])
                        db += 1
        self.assertEqual(db, 4 * 10 * 3 * 2)

    def test_jelolo_nelkul_az_alap(self):
        """Jelölő nélkül (régi, gyorsítótárazott lap) az alap: mostani betű, klasszikus séma, világos."""
        v = felold(self.sz, {}, True)
        self.assertEqual(v['--bg'], self.a.adat['szin']['bg']['light'])
        self.assertEqual(v['--font-text'], self.a.adat['betucsalad']['text'])

    def test_a_nyitocimke(self):
        self.assertEqual(arculat.html_nyito(arculat.ALAP), '<html lang="hu" data-betu="mostani" data-szin="klasszikus" data-mod="vilagos">')
        self.assertEqual(arculat.ervenyes('x', '<script>', None), arculat.ALAP)
        self.assertEqual(arculat.ervenyes('a', 'pala', 'sotet'), {'betu': 'a', 'szin': 'pala', 'mod': 'sotet'})

    def test_a_sablon_nyitocimkeje_az_alap(self):
        """A szerver a kész lapban a pontos alap-nyitócímkét cseréli: a sablon ugyanezt rajzolja (a tartalom a megj kontextusból)."""
        with open(os.path.join(D, 'sablonok', 'alap.html'), encoding='utf-8') as f:
            t = f.read()
        self.assertIn('<html lang="hu" data-betu="{{ megj.betu }}" data-szin="{{ megj.szin }}" data-mod="{{ megj.mod }}">', t)
        self.assertNotIn('data-tema', t)

    def test_a_kliens(self):
        with open(os.path.join(D, 'statikus', 'tema.js'), encoding='utf-8') as f:
            tema = f.read()
        with open(os.path.join(D, 'statikus', 'olvaso.js'), encoding='utf-8') as f:
            olv = f.read()
        for k in ('betu', 'szin', 'mod'):
            for v in getattr(arculat, {'betu': 'BETUK', 'szin': 'SZINEK', 'mod': 'MODOK'}[k]):
                self.assertIn("'%s'" % v, tema, v)
        self.assertIn("localStorage.getItem('pardes_tema')", tema)          # a régi választás egyszeri átvétele
        self.assertIn("'pardes_' + k + '='", olv)
        self.assertNotIn("data-tema", tema + olv)
        for tilos in ('innerHTML', 'eval(', 'document.write', '.cssText'):
            self.assertNotIn(tilos, tema, tilos)


class TestRegiszterOr(unittest.TestCase):
    def test_az_uj_osztalyok_ismertek(self):
        import regiszter_or
        biz = regiszter_or.bizonyossag_ertekek(DB) if VAN_DB else None
        reg, kizart = regiszter_or.regiszter_adat()
        self.assertEqual(regiszter_or.ellenoriz(regiszter_or.felmeres(biz=biz), reg, kizart), [])
        for o in ('megjelenes', 'megj-betu', 'megj-szin', 'megj-minta', 'megj-potty-lap', 'megj-mod'):
            self.assertTrue(o in reg or o in kizart, o)


# =====================================================================================================================
@unittest.skipUnless(VAN_DB and VAN_FLASK, 'nincs pardes.db vagy Flask')
class TestKirajzolas(unittest.TestCase):
    """A szerver a sütiből a választott megjelenéssel adja a lapot (első kirajzolás, villanás nélkül)."""

    @classmethod
    def setUpClass(cls):
        import alkalmazas
        cls.app = alkalmazas.letrehoz(db_ut=DB, kiadas='belso')
        cls.cache = cls.app.extensions['pardes']['cache']

    def kliens(self, betu=None, szin=None, mod=None):
        c = self.app.test_client()
        for n, v in (('pardes_betu', betu), ('pardes_szin', szin), ('pardes_mod', mod)):
            if v is not None:
                c.set_cookie(n, v)
        return c

    def test_mind_a_120_kombinacio(self):
        etagek = set()
        for b in arculat.BETUK:
            for sz in arculat.SZINEK:
                for mod in arculat.MODOK:
                    r = self.kliens(b, sz, mod).get('/1Moz/1')
                    self.assertEqual(r.status_code, 200, (b, sz, mod))
                    t = r.get_data(as_text=True)
                    self.assertTrue(t.startswith('<!doctype html>\n<html lang="hu" data-betu="%s" data-szin="%s" data-mod="%s">' % (b, sz, mod)), (b, sz, mod))
                    self.assertEqual(t.count('<html '), 1)
                    self.assertIn('class="megjelenes"', t)
                    etagek.add(r.headers['ETag'])
                    r.close()
        self.assertEqual(len(etagek), 4 * 10 * 3)

    def test_ervenytelen_suti_az_alap(self):
        t = self.kliens('"><script>', 'x', 'y').get('/1Moz/1').get_data(as_text=True)
        self.assertIn(arculat.html_nyito(arculat.ALAP), t)
        self.assertNotIn('"><script>', t)

    def test_a_tobbi_lapon_a_beallitasokban(self):
        for ut in ('/', '/szo/H0430', '/kereses'):
            t = self.kliens('b', 'pala', 'sotet').get(ut).get_data(as_text=True)
            self.assertIn('data-betu="b" data-szin="pala" data-mod="sotet"', t, ut)
            self.assertEqual(t.count('class="megjelenes"'), 1, ut)
        t = self.kliens().get('/1Moz/1').get_data(as_text=True)
        self.assertEqual(t.count('class="megjelenes"'), 1)                  # a fejezet-lapon csak az Aa-ban
        aa = t[t.index('class="aa-menu"'):t.index('class="beall-menu"')]
        self.assertIn('class="megjelenes"', aa)
        self.assertNotIn('data-aa-betu', t)                                  # a régi betűcsalád-választó kivezetve

    def test_a_valasztott_gomb_lenyomva(self):
        """A szerver a lapot az alap jelölőkkel gyorsítótárazza; a gombok állapotát a kliens a jelölőkből állítja (olvaso.js)."""
        t = self.kliens().get('/1Moz/1').get_data(as_text=True)
        self.assertIn('data-megj="betu" data-ertek="mostani" aria-pressed="true"', t)
        self.assertIn('data-megj="mod" data-ertek="vilagos" aria-pressed="true"', t)

    def test_a_cache_nem_szaporodik_es_304_valasztason_belul(self):
        c = self.kliens('a', 'papir', 'vilagos')
        r1 = c.get('/1Moz/2')
        n = len(self.cache._d)
        r2 = self.kliens('c', 'olajzold', 'sotet').get('/1Moz/2')
        self.assertEqual(len(self.cache._d), n)
        self.assertNotEqual(r1.headers['ETag'], r2.headers['ETag'])
        r3 = c.get('/1Moz/2', headers={'If-None-Match': r1.headers['ETag']})
        self.assertEqual(r3.status_code, 304)
        r4 = self.kliens('c', 'olajzold', 'sotet').get('/1Moz/2', headers={'If-None-Match': r1.headers['ETag']})
        self.assertEqual(r4.status_code, 200)
        for r in (r1, r2, r3, r4):
            r.close()


if __name__ == '__main__':
    unittest.main(verbosity=2)
