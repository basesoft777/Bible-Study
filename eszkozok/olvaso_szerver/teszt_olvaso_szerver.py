"""Az olvasói szerver tesztjei (#76 M2): unittest.

Futtatás (Python 3.12 alatt, a `pardes` WSL-disztribúció venv-jével; a Flask nélküli futtatás a Flask-os teszteket kihagyja):
    PARDES_DB=/home/basesoft/pardes/pardes.db python eszkozok/olvaso_szerver/teszt_olvaso_szerver.py
Környezeti változók:
    PARDES_DB          a pardes.db helye (alap: a repó gyökerének pardes.db-je); hiányában a DB-s tesztek kimaradnak
    PARDES_PILOT_JSON  az `adat.py` kimenete szakaszonként: <könyvtár>/<azonosító>/olvaso_pilot.json (1moz_1_25, zsolt_22);
                       hiányában a D2-teszt az `adat.py`-t ideiglenes könyvtárba futtatja (lassú: ~1-2 perc szakaszonként)

A tesztek csak olvasnak; a pardes.db-t nem módosítják, a repóba nem írnak.
"""
import math
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

D = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(D)).replace('\\', '/') + '/'
sys.path.insert(0, D)

import adatbazis
import blokkok
import hozzaferes
import lekerdezesek as q
import oldalak

try:
    import flask  # noqa: F401
    VAN_FLASK = True
except ImportError:
    VAN_FLASK = False

DB = os.environ.get('PARDES_DB') or (GY + 'pardes.db')
VAN_DB = os.path.exists(DB)
KONFIG = os.path.join(D, 'konfig')


def app_keszit(kiadas='belso', hozz=None):
    import alkalmazas
    return alkalmazas.letrehoz(db_ut=DB, kiadas=kiadas, hozzaferes=hozz)


# =====================================================================================================================
class TestHozzaferesKonfig(unittest.TestCase):
    """A hozzáférési szintek konfigurációból zárnak; a kódban csak a mechanizmus van."""

    def test_alap_konfig(self):
        h = hozzaferes.Hozzaferes.betolt(KONFIG)
        self.assertEqual(h.alap_szint, 'kutato')
        self.assertEqual(h.szint(), len(h.szintek) - 1)      # az első kiadásban mindenki mindent lát
        self.assertTrue(h.lathato('vers.tsk', h.szint()))

    def test_szint_zar(self):
        h = hozzaferes.Hozzaferes(['a', 'b', 'c'], 'a', {'x': 'c', 'y': 'b'}, 'a')
        self.assertFalse(h.lathato('x', 0))
        self.assertFalse(h.lathato('y', 0))
        self.assertTrue(h.lathato('y', 1))
        self.assertTrue(h.lathato('x', 2))
        self.assertTrue(h.lathato('ismeretlen_a_konfigban', 0))      # default szint

    def test_ismeretlen_blokk_a_legmagasabb_szintre_esik(self):
        h = hozzaferes.Hozzaferes(['a', 'b', 'c'], 'c', {}, 'a')
        self.assertFalse(h.lathato('nincs_a_regiszterben', 1, ismert=False))
        self.assertTrue(h.lathato('nincs_a_regiszterben', 2, ismert=False))

    def test_ismeretlen_blokk_azonosito_a_konfigban_indulasi_hiba(self):
        h = hozzaferes.Hozzaferes(['a', 'b'], 'a', {'vers.tsk': 'b', 'vers.tsl_elgepelve': 'b'}, 'a')
        with self.assertRaises(ValueError) as e:
            h.ellenoriz_blokkok(blokkok.BLOKK_ID)
        self.assertIn('vers.tsl_elgepelve', str(e.exception))
        hozzaferes.Hozzaferes(['a', 'b'], 'a', {'vers.tsk': 'b'}, 'a').ellenoriz_blokkok(blokkok.BLOKK_ID)   # érvényes: nem dob
        hozzaferes.Hozzaferes.betolt(KONFIG).ellenoriz_blokkok(blokkok.BLOKK_ID)                              # az alap konfig érvényes

    @unittest.skipUnless(VAN_DB, 'nincs pardes.db')
    def test_oldalgyar_nem_indul_elgepelt_konfiggal(self):
        h = hozzaferes.Hozzaferes(['a', 'b'], 'a', {'vers.nincs_ilyen': 'b'}, 'a')
        with self.assertRaises(ValueError):
            oldalak.OldalGyar(adatbazis.Adatbazis(DB, 'belso'), h)

    def test_hibas_konfig_megallit(self):
        with self.assertRaises(ValueError):
            hozzaferes.Hozzaferes(['a', 'b'], 'z', {}, 'a')            # ismeretlen alapértelmezett szint
        with self.assertRaises(ValueError):
            hozzaferes.Hozzaferes(['a', 'b'], 'a', {'x': 'q'}, 'a')    # ismeretlen blokk-szint
        with self.assertRaises(ValueError):
            hozzaferes.Hozzaferes(['a', 'a'], 'a', {}, 'a')            # ismétlődő szint


class TestSzabalyok(unittest.TestCase):
    """Statikus szabályok (N-F76c elő): az SQL csak a lekerdezesek.py-ban áll, paraméterezve."""

    def _forras(self, nev):
        with open(os.path.join(D, nev), encoding='utf-8') as f:
            return f.read()

    def test_sql_csak_a_lekerdezesekben(self):
        for nev in sorted(os.listdir(D)):
            # a bekotesi_leltar.py offline elemző eszköz (csak olvasható módban nyitott DB, nem a szerver futási útja)
            if not nev.endswith('.py') or nev in ('lekerdezesek.py', 'frissesseg.py', 'bekotesi_leltar.py') or nev.startswith('teszt_'):
                continue
            sorok = self._forras(nev).split('\n')
            for i, s in enumerate(sorok, 1):
                if '.execute(' in s and nev != 'adatbazis.py':
                    self.fail('%s:%d: .execute( a lekerdezesek.py-n kívül' % (nev, i))
                if nev == 'adatbazis.py' and '.execute(' in s and 'PRAGMA' not in s:
                    self.fail('%s:%d: nem PRAGMA .execute(' % (nev, i))

    def test_nincs_osszefuzott_sql(self):
        """A lekerdezesek.py-ban minden execute első argumentuma szöveg-literál vagy a helyőrző-lánccal összeállított;
        f-string és `%`-os formázás SQL-en nincs."""
        s = self._forras('lekerdezesek.py')
        self.assertNotRegex(s, r'execute\(\s*f["\']')
        self.assertNotRegex(s, r'execute\([^)]*["\']\s*%\s*[\(a-z]')
        self.assertNotIn(".format(", s.split('def _in(')[1].split('# ---')[0] if 'def _in(' in s else '')

    def test_jinja_autoescape(self):
        s = self._forras('oldalak.py')
        self.assertIn("select_autoescape(['html'])", s)

    def test_a_safe_csak_a_panel_toredekekre(self):
        for nev in os.listdir(os.path.join(D, 'sablonok')):
            with open(os.path.join(D, 'sablonok', nev), encoding='utf-8') as f:
                t = f.read()
            for m in re.finditer(r'\{\{\s*([^}]*?)\|safe', t):
                self.assertIn(m.group(1).strip(), ('szo_html', 'vers_html'), '%s: |safe: %s' % (nev, m.group(1)))

    def test_nincs_inline_script_vagy_stilus(self):
        for nev in os.listdir(os.path.join(D, 'sablonok')):
            with open(os.path.join(D, 'sablonok', nev), encoding='utf-8') as f:
                t = f.read()
            self.assertNotRegex(t, r'<script(?![^>]*\bsrc=)', nev)
            self.assertNotRegex(t, r'\sstyle=', nev)
            self.assertNotRegex(t, r'\son[a-z]+=', nev)

    def test_hnorm_konyv_slug(self):
        self.assertEqual(q.hnorm('h216'), 'H0216')
        self.assertEqual(q.hnorm('G1504a'), 'G1504A')
        self.assertIsNone(q.hnorm("H0216' OR 1=1--"))
        self.assertIsNone(q.hnorm('<script>'))
        self.assertIsNone(q.hnorm('H12345'))
        self.assertEqual(q.konyv_slug('1Móz'), '1Moz')

    def test_biztonsagos_vissza(self):
        f = oldalak.biztonsagos_vissza
        self.assertEqual(f('/1Moz/1?szo=H0216'), '/1Moz/1?szo=H0216')
        for rossz in ('//evil.com', 'http://evil.com', '/\\evil.com', 'javascript:alert(1)', '', None, '/x:y', 'evil', '/a\r\nb'):
            self.assertEqual(f(rossz), '/', repr(rossz))


class TestMaculaRegiAdatbazis(unittest.TestCase):
    """A `macula` az F115.4 előtt épült adatbázison (nincs `lxx_szo_forras` / `lxx_szo_rahlfs`) is fut: a két mező üres.
    Eset: a 2026-10-14-i pardes.db-n minden fejezetlap 500-at adott (`no such column: lxx_szo_forras`)."""
    ALAP = ('igehely TEXT, xml_id TEXT, szo TEXT, lemma TEXT, strong_nyers TEXT, morf TEXT, szofaj TEXT, gloss TEXT, '
            'lxx_szo TEXT, lxx_strong TEXT')
    SOR = ('1Móz 1:1', 'o010010010011', 'בְּ', 'בְּ', 'H9003', 'Rd', 'prep', 'in', 'ἐν', 'G1722')

    def _con(self, uj):
        con = sqlite3.connect(':memory:')
        con.execute('CREATE TABLE token_macula (%s%s)' % (self.ALAP, ', lxx_szo_forras TEXT, lxx_szo_rahlfs TEXT' if uj else ''))
        con.execute('INSERT INTO token_macula VALUES (%s)' % ', '.join('?' * (len(self.SOR) + (2 if uj else 0))),
                    self.SOR + (('ενς', 'ἐν') if uj else ()))
        return con

    def test_regi_sema_ures_lxx_forras(self):
        (m,) = q.macula(self._con(False), '1Móz 1:1')
        self.assertEqual((m['lxx'], m['lxx_strong'], m['lxx_forras'], m['lxx_rahlfs']), ('ἐν', q.hnorm('G1722'), '', ''))

    def test_uj_sema_valtozatlan(self):
        (m,) = q.macula(self._con(True), '1Móz 1:1')
        self.assertEqual((m['lxx_forras'], m['lxx_rahlfs']), ('ενς', 'ἐν'))


class TestBdbMagyarOsszefuzo(unittest.TestCase):
    """F128 (DT-F128a (a), DT-F128f (3), DT-F128g (a)): a `bdb_magyar` / `bdb_magyar_meta` a közös összefűzőn át — a
    szakaszonként fordított Strong szövege a `sz<sorszam>` sorok összefűzése (nem az utolsó sor), a jóváhagyott `kezi`
    `teljes` sor addig él, amíg a szakaszsorok nem mind `kezi`-k; a régi (egy `teljes` soros) Strong változatlan."""

    def _con(self, sorok):
        con = sqlite3.connect(':memory:')
        con.execute('CREATE TABLE forditasok (szotar TEXT, strong TEXT, entry_id TEXT, jelentes_szam TEXT, mezo TEXT, '
                    'forras_hash TEXT, forditas_hu TEXT, allapot TEXT, modell TEXT, datum TEXT, terminologia_verzio TEXT, '
                    'megjegyzes TEXT)')
        for st, jsz, hu, allapot, modell, datum in sorok:
            con.execute('INSERT INTO forditasok VALUES (?,?,?,?,?,?,?,?,?,?,?,?)',
                        ('BDB', st, st, jsz, 'forditas_hu', 'h', hu, allapot, modell, datum, 'v3', ''))
        return con

    def test_regi_teljes_sor_valtozatlan(self):
        con = self._con([('H7121', '2.c', 'részlet', 'kezi', '', '2026.09.01'),
                         ('H7121', 'teljes', 'egész\\nszöveg', 'kezi', 'claude-opus-5-5', '2026.10.01')])
        self.assertEqual(q.bdb_magyar(con, 'H7121'), 'egész\nszöveg')
        self.assertEqual(q.bdb_magyar_meta(con, 'H7121'), 'claude-opus-5-5, 2026.10.01')
        self.assertIsNone(q.bdb_magyar(con, 'H0002'))
        self.assertIsNone(q.bdb_magyar_meta(con, 'H0002'))

    def test_szakaszsorok_osszefuzve(self):
        con = self._con([('H0001', 'teljes', 'régi', 'elavult', 'claude-sonnet-5-5', '2026.10.01'),
                         ('H0001', 'sz2', 'apa', 'sonnet', 'claude-sonnet-5-5', '2026.10.22'),
                         ('H0001', 'sz1', 'H1. ab', 'sonnet', 'claude-opus-5-5', '2026.10.21')])
        self.assertEqual(q.bdb_magyar(con, 'H0001'), 'H1. ab apa')
        self.assertEqual(q.bdb_magyar_meta(con, 'H0001'), 'claude-opus-5-5 / claude-sonnet-5-5, 2026.10.22')

    def test_kezi_teljes_elsobbsege(self):
        con = self._con([('H8415', 'teljes', 'jóváhagyott', 'kezi', 'claude-opus-5-5', '2026.10.01'),
                         ('H8415', 'sz1', 'a', 'sonnet', 'claude-sonnet-5-5', '2026.10.22'),
                         ('H8415', 'sz2', 'b', 'sonnet', 'claude-sonnet-5-5', '2026.10.22')])
        self.assertEqual(q.bdb_magyar(con, 'H8415'), 'jóváhagyott')
        self.assertEqual(q.bdb_magyar_meta(con, 'H8415'), 'claude-opus-5-5, 2026.10.01')


@unittest.skipUnless(VAN_DB, 'nincs pardes.db')
class TestRegiszterEsAdatbazis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = adatbazis.Adatbazis(DB, 'belso')
        cls.con = cls.db.kapcsolat()
        cls.kozos = oldalak.Kozos(cls.con)

    def test_blokkszam_es_oldalak(self):
        # 46 = az M2 40 azonosítója (a pilot 39 mért adatblokkja; a 9. BSB/KJV két bejegyzés) + az M2b 6 új azonosítója: két szócsempe-blokk
        # (héber, LXX), az LXX versszintű együttelőfordulás, az „Ebben a versben” (szó-lap), az adatréteg-blokk háromra bontása (+2); a pilot kirajzolt blokk-készlete
        # a teszt_pilot_aranymintaval.py-ban van (a DT-F76e–i döntések kódja és tesztje kész, expectedFailure nincs)
        # +2 (F76.30–31): a bontott BDB-szócikk (szo.bdb_apparatus) és az „LXX többlet” blokk (vers.lxx_tobblet, „az adat még nincs a DB-ben”)
        # +1 (F99 M1): a „Rokon szavak (OSHL-gyökcsalád)” blokk (szo.oshl_csalad)
        # +1 (F121, DT393): az UBS DBH-jelentések szónézet-blokkja (szo.ubs_dbh)
        # +1 (F149): a „Tanulmányok erről a versről” blokk (vers.tanulmany)
        # -1 (F230): a külön `szo.bdb_magyar` blokk megszűnt (a magyar BDB a `szo.bdb_apparatus` kártyában áll)
        self.assertEqual(len(blokkok.REGISZTER), 50)
        self.assertEqual({b.oldal for b in blokkok.REGISZTER}, set(blokkok.OLDALAK))

    def test_minden_tablanak_van_licencsora(self):
        for b in blokkok.REGISZTER:
            for j in b.jelleg:
                self.assertIn(j, blokkok.JELLEG)
            sor = blokkok.forras_sor(b, self.kozos)            # hiány BlokkHiba
            self.assertTrue(sor.startswith('Forrás és licenc: '), b.id)
            for t in b.tablak:
                self.assertTrue(self.con.execute("SELECT 1 FROM sqlite_master WHERE name=?", (t,)).fetchone(), '%s: nincs %s tábla' % (b.id, t))

    # a blokk -> a pilot `sablon.html` SUGO-listájának címe; pontos=True: a blokknak saját pilot-címe van (a jellegek halmaza egyezik),
    # False: a pilot-cím több regiszter-blokkot fed (a blokk jellegei a pilot jellegeinek részhalmaza)
    PILOT_CIM = {
        'vers.karoli': ('Károli-szöveg', False), 'vers.par': ('Károli-szöveg', False), 'vers.eredeti': ('Héber szöveg', False),
        'vers.macula_morf': ('Ebben a versben', False), 'vers.macula_gorog': ('Ebben a versben', False), 'vers.lxx_szavak': ('Septuaginta', True),
        'vers.lxx_versszam': ('Versszámozás', False), 'vers.versszamozas': ('Versszámozás', True),
        'vers.bsb': ('Angol szó szavanként (BSB)', True), 'vers.kjv': ('Angol szó szavanként (KJV)', True), 'vers.nave': ('Témák (Nave)', True),
        'vers.tipnr': ('Tulajdonnevek (TIPNR)', True), 'vers.morf_hu': ('Héber szöveg', False), 'vers.motivum': ('Motívumadat (adatréteg)', True),
        'vers.kapcsolat': ('Igehely-kapcsolatok (adatréteg)', True), 'vers.lxx_dontes': ('LXX-fordítói döntések (adatréteg)', True),
        'vers.lxx_par': ('LXX versszintű együttelőfordulás', True), 'vers.heber_csempe': ('Héber szöveg', True), 'vers.lxx_csempe': ('Septuaginta', True),
        'szo.ebben': ('Ebben a versben', True), 'szo.bdb_apparatus': ('BDB-szócikk', True), 'vers.lxx_tobblet': ('LXX többlet és számozási eltérés', True),
        'vers.tsk': ('Kereszthivatkozások (TSK', True), 'vers.kh': ('Károli-kereszthivatkozások', True), 'vers.ubs': ('Ebben a versben', False),
        'szo.szotar': ('Szó adatai (héber)', False), 'szo.elofordulas': ('Szó adatai (héber)', False), 'szo.karoli_alakok': ('Szó adatai (héber)', False),
        'szo.bdb_angol': ('BDB-szócikk', False), 'szo.lxx_bridge': ('Görög megfelelő', True),
        'szo.sdbh': ('Szemantikai domén (SDBH)', True), 'szo.sece_h': ('SECE-szócikk (héber)', True), 'szo.oshl': ('TWOT- és BDB-azonosító', True),
        'szo.oshl_csalad': ('TWOT- és BDB-azonosító', False),   # F99 M1: a pilotnak nincs gyökcsalád-blokkja; az OSHL-cím jellegét örökli
        'szo.tbesh': ('Bővített Strong-szócikk', True), 'szo.tw_h': ('translationWords', True), 'szo.nyelvtani': ('Szó adatai (héber)', False),
        'szo.tbesg': ('Szó adatai (görög)', False), 'szo.thayer': ('Szótári szöveg (angol)', False), 'szo.usz': ('Az Újszövetségben', True),
        'szo.heber_hatter': ('Héber háttér', True), 'szo.sdgnt': ('Szemantikai domén (SDGNT)', True), 'szo.sece_g': ('SECE-szócikk (görög)', True),
        'szo.lsj': ('LSJ-szócikk', True), 'szo.mcged': ('Mounce-szótár', True), 'szo.ubs_dntg': ('UBS DNTG jelentések', True), 'szo.tw_g': ('translationWords', True),
        # a magyar Thayer/UBS DNTG jelentésnek nincs önálló SUGO-címe: a pilot README „Jelleg” táblája szerint modell-kimenet (#28)
    }

    @staticmethod
    def _pilot_jellegek():
        """A pilot sablon SUGO-listájából: {cím: set(jellegek)} (a sablon a mérvadó)."""
        with open(GY + 'eszkozok/olvaso_pilot/sablon.html', encoding='utf-8') as f:
            t = f.read()
        ki = {}
        for sor in t.split('\n'):
            m = re.match(r"^\s*\['([^']+)', \[.*\], \[((?:'[a-z]+'(?:, )?)+)\]\],?\s*$", sor)
            if m:
                ki[m.group(1)] = set(re.findall(r"'([a-z]+)'", m.group(2)))
        return ki

    def test_jelleg_egyezik_a_pilottal(self):
        """M0 3.4: a regiszter jellegei a pilot sablonjáéval egyeznek; eltérésnél a pilot a mérvadó."""
        pilot = self._pilot_jellegek()
        self.assertGreater(len(pilot), 30)
        for b in blokkok.REGISZTER:
            if b.id == 'szo.magyar_gorog':      # F187: a Thayer-rész vers -> jelentéspont jelölése gépi
                self.assertEqual(b.jelleg, ('modell', 'gepi'))
                continue
            if b.id == 'szo.ubs_dbh':          # F121 (DT393): nincs pilot-megfelelője; angol forrás + magyar modell-fordítás
                self.assertEqual(b.jelleg, ('forras', 'modell'))
                continue
            if b.id == 'vers.tanulmany':       # F149: nincs pilot-megfelelője; a tanulmány saját szöveg, a szakasz-jegyzék gépi
                self.assertEqual(b.jelleg, ('forras', 'gepi'))
                continue
            cim, pontos = self.PILOT_CIM[b.id]
            self.assertIn(cim, pilot, '%s: nincs ilyen pilot-cím: %s' % (b.id, cim))
            mine, theirs = set(b.jelleg), pilot[cim]
            if pontos:
                self.assertEqual(mine, theirs, '%s ↔ %s' % (b.id, cim))
            else:
                self.assertTrue(mine <= theirs, '%s ↔ %s: %s ⊄ %s' % (b.id, cim, mine, theirs))
        self.assertEqual(set(self.PILOT_CIM) | {'szo.magyar_gorog', 'szo.ubs_dbh', 'vers.tanulmany'}, set(blokkok.BLOKK_ID))

    def test_licenc_jelzesek(self):
        b = blokkok.BLOKK_ID['szo.mcged']
        self.assertIn('nem kereskedelmi', blokkok.forras_sor(b, self.kozos))
        self.assertIn('tisztázatlan', blokkok.forras_sor(blokkok.BLOKK_ID['vers.kjv'], self.kozos))
        self.assertIn('share-alike', blokkok.forras_sor(blokkok.BLOKK_ID['szo.sdbh'], self.kozos))

    def test_konyv_slug_egyedi(self):
        self.assertEqual(len(self.kozos.konyvek), 66)
        self.assertEqual(len({sl for _, sl, _, _ in self.kozos.konyvek}), 66)

    def test_csak_olvaso(self):
        with self.assertRaises(sqlite3.OperationalError):
            self.con.execute('CREATE TABLE x(a)')
        with self.assertRaises(sqlite3.OperationalError):
            self.con.execute("DELETE FROM vers WHERE igehely='1Móz 1:1'")

    def test_authorizer_tiltja_a_kizart_tablat(self):
        for kiadas, tabla, tiltott in (('belso', 'kjv', False), ('nyilvanos', 'kjv', True), ('nyilvanos', 'mcged', False),
                                      ('kereskedelmi', 'kjv', True), ('kereskedelmi', 'mcged', True)):
            db = adatbazis.Adatbazis(DB, kiadas)
            con = db.kapcsolat()
            if tiltott:
                with self.assertRaises(sqlite3.DatabaseError):
                    con.execute('SELECT COUNT(*) FROM %s' % tabla).fetchone()
                self.assertIn(tabla, db.kiserletek)
            else:
                self.assertGreater(con.execute('SELECT COUNT(*) FROM %s' % tabla).fetchone()[0], 0)
                self.assertEqual(db.kiserletek, [])
            db.bezar()

    def test_sql_injekcio_a_lekerdezesekben(self):
        rossz = ["1Móz 1:4' OR '1'='1", "'; DROP TABLE vers;--", 'x" OR 1=1 --', 'H0216 UNION SELECT 1']
        for r in rossz:
            self.assertIsNone(q.karoli_szoveg(self.con, r))
            self.assertEqual(q.tsk(self.con, r), [])
            self.assertEqual(q.fejezet_versek(self.con, r, 1), [])
            self.assertIsNone(q.strong_szotar(self.con, r))
            self.assertEqual(q.tw(self.con, r), [])
        self.assertEqual(self.con.execute('SELECT COUNT(*) FROM vers').fetchone()[0], 31158)


# =====================================================================================================================
@unittest.skipUnless(VAN_DB and VAN_FLASK, 'nincs pardes.db vagy Flask')
class TestLapok(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = app_keszit('belso')
        cls.c = cls.app.test_client()

    def get(self, u, **kw):
        return self.c.get(u, **kw)

    def test_kezdolap_valaszto_es_konyvek(self):
        r = self.get('/')
        self.assertEqual(r.status_code, 200)
        h = r.get_data(as_text=True)
        self.assertIn('<select name="konyv">', h)
        self.assertEqual(len(re.findall(r'<option value=', h)), 66)
        self.assertIn('href="/1Moz/1"', h)
        self.assertIn('name="fej"', h)
        self.assertIn('name="vers"', h)

    def test_konyv_fejezet_vers_lap(self):
        self.assertEqual(self.get('/1Moz').status_code, 200)
        r = self.get('/1Moz/1')
        h = r.get_data(as_text=True)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(re.findall(r'class="vers[ "]', h)), 31)
        r = self.get('/1Moz/1/4')
        h = r.get_data(as_text=True)
        self.assertEqual(r.status_code, 200)
        self.assertIn('data-igehely="1Móz 1:4"', h)

    def test_allando_cimek_retegekkel_es_regi_nezetnevekkel(self):
        """#134 (DT-F134f): a `?reteg=` és a régi `?nezet=` álnév ugyanazt a lapot adja; a body réteg-horga mutatja a réteget."""
        for u, horog in (('/1Moz/1/4', 'reteg-nincs'), ('/1Moz/1/4?reteg=il', 'reteg-il'), ('/1Moz/1/4?reteg=', 'reteg-nincs'),
                         ('/1Moz/1/4?nezet=olvaso', 'reteg-nincs'), ('/1Moz/1/4?nezet=interlinearis', 'reteg-il'),
                         ('/1Moz/1/4?nezet=munkaasztal', 'reteg-nincs')):
            r = self.get(u)
            self.assertEqual(r.status_code, 200, u)
            self.assertRegex(r.get_data(as_text=True), r'<body class="%s[ "]' % horog, u)
        self.assertEqual(oldalak.reteg_ervenyes('il,il, x'), 'il')
        self.assertEqual(oldalak.reteg_ervenyes('<script>'), '')
        self.assertEqual(oldalak.reteg_ervenyes(None), '')
        self.assertEqual(oldalak.RETEGEK, ('il',))                       # DT-F134g (c): nincs verslista-réteg

    def test_minden_vers_blokk_jelleggel_es_forrassal(self):
        h = self.get('/r/vers/1Moz/1/4').get_data(as_text=True)
        ids = re.findall(r'data-blokk="([^"]+)"', h)
        # a fülek sorrendjében (#134 M1, FULBLOKK): Vers · Kereszthiv. · Témák · Motívum; fülön belül a regiszter sorrendje
        sorrend = [k for k, _ in oldalak.VERS_FULEK]
        self.assertEqual(ids, sorted([b.id for b in blokkok.blokkok_oldalra('vers')], key=lambda i: sorrend.index(oldalak.FULBLOKK.get(i, 'vers'))))
        self.assertEqual(len(re.findall(r'<h3>[^<]*<span class="jelleg jelleg-', h)), len(ids))      # blokkonként legalább egy címke, a cím mellett (F231.17)
        self.assertEqual(len(re.findall(r'<p class="forras" title="Forrás és licenc: ', h)), len(ids))

    def test_szovegoszlop_jelleg_es_forras_retegekkel(self):
        for n in ('', 'il'):
            h = self.get('/1Moz/1/4?reteg=' + n).get_data(as_text=True)
            i = h.index('class="szoveg-jegy"')
            jegy = h[i:i + 2500]
            self.assertIn('jelleg-modell', jegy, n)
            self.assertIn('jelleg-forras', jegy, n)
            self.assertIn('Karoli_Strong_parok (token_par)', jegy, n)
            self.assertIn('Karoli_1908 (vers)', jegy, n)

    def test_minden_szo_blokk_jelleggel_es_forrassal(self):
        for strong, oldal in (('H0216', 'szo_h'), ('G0746', 'szo_g'), ('H9001', 'szo_h')):
            h = self.get('/r/szo/' + strong).get_data(as_text=True)
            ids = re.findall(r'data-blokk="([^"]+)"', h)
            # a vers-kontextust igénylő blokk (szo.ebben) önálló szó-lapon nem jelenik meg
            vart = [b.id for b in blokkok.blokkok_oldalra(oldal) if not b.vers_kell]
            # F230: az `ures_rejt` blokk (a nyers angol BDB, ha a kártya áll; a nyelvtani blokk tartalmas szónál) üres adatnál nem jelenik meg
            vart = [i for i in vart if i in ids or not blokkok.BLOKK_ID[i].ures_rejt]
            self.assertEqual(ids, vart, strong)
            self.assertEqual(len(re.findall(r'<h3>[^<]*<span class="jelleg jelleg-', h)), len(ids))
            self.assertEqual(len(re.findall(r'<p class="forras" title="Forrás és licenc: ', h)), len(ids))

    def test_szo_lap_vers_kontextussal_az_ebben_a_versben_blokkal(self):
        h = self.get('/1Moz/1/2?szo=H6440&ful=szo').get_data(as_text=True)
        self.assertIn('data-blokk="szo.ebben"', h)
        self.assertNotIn('data-blokk="szo.ebben"', self.get('/szo/H6440').get_data(as_text=True))
        self.assertNotIn('data-blokk="szo.ebben"', self.get('/r/szo/H6440').get_data(as_text=True))

    def test_usz_elofordulas_bontasa_lanc_elemre(self):
        """DT-F76d / DT133: a görög szó-lapon az előfordulás mellett látszik a „+” Strong-lánc eredetű rész (G4218: 54, ebből 25)."""
        con = self.app.extensions['pardes']['db'].kapcsolat()
        self.assertEqual(q.usz(con, 'G4218')[0], 54)
        self.assertEqual(q.usz_lanc(con, 'G4218'), 25)
        h = self.get('/r/szo/G4218').get_data(as_text=True)
        self.assertIn('54 előfordulás', h)
        self.assertIn('ebből 25 láncelemként', h)
        self.assertIn('az egész mezős előfordulás 29', h)
        # invariáns: összes = egész mezős + láncelem (több szóra, független számolás a nyers tábla egész mezős soraiból)
        for g in ('G2532', 'G0746', 'G3056', 'G1504', 'G4218', 'G1161'):
            egesz = con.execute("SELECT COUNT(*) FROM token_eredeti WHERE nyelv='G' AND strong_lanc=?", (g,)).fetchone()[0]
            self.assertEqual(q.usz(con, g)[0], egesz + q.usz_lanc(con, g), g)
        # lánc nélküli szónál nincs bontás-sor
        self.assertNotIn('láncelemként', self.get('/r/szo/G0746').get_data(as_text=True))

    def test_szo_lap_allando_cim(self):
        r = self.get('/szo/H0216')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(self.get('/szo/h216').status_code, 200)        # normalizált bemenet
        self.assertEqual(self.get('/szo/H9999').status_code, 404)
        self.assertEqual(self.get('/szo/xyz').status_code, 404)

    def test_ismeretlenek_404(self):
        for u in ('/NincsIlyen', '/1Moz/999', '/1Moz/1/999', '/r/vers/1Moz/1/999', '/r/szo/Q1', '/nezet/titkos', '/nincs/ilyen/ut/x'):
            self.assertEqual(self.get(u).status_code, 404, u)

    def test_pardes_db_nem_kerul_ki(self):
        for u in ('/pardes.db', '/pardes.db-wal', '/pardes.db-journal', '/adat/jeloltek.tsv', '/konkordancia/Karoli_1908.tsv',
                  '/statikus/../../../pardes.db', '/statikus/%2e%2e/%2e%2e/pardes.db', '/eszkozok/olvaso_szerver/adatbazis.py',
                  '/statikus/olvaso.py', '/static/pardes.db'):
            r = self.get(u)
            self.assertIn(r.status_code, (404, 400), u)
            self.assertNotIn(b'SQLite format 3', r.data[:100], u)
        r = self.get('/statikus/olvaso.css')
        self.assertEqual(r.status_code, 200)
        r.close()

    def test_statusz(self):
        r = self.get('/statusz')
        self.assertEqual(r.status_code, 200)
        j = r.get_json()
        self.assertEqual(j['kiadas'], 'belso')
        # a hash-sorok száma az építéstől függ (F99: +bdb_aranyminta, +bdb_vers_jelentes): a meta tábla saját számával vetjük össze
        con = adatbazis.Adatbazis(DB, 'belso').kapcsolat()
        vart = con.execute("SELECT COUNT(*) FROM meta WHERE kulcs LIKE 'hash:%'").fetchone()[0]
        con.close()
        self.assertGreaterEqual(vart, 73)
        self.assertEqual(j['meta_hash_sorok'], vart)
        self.assertRegex(j['epites_ts'], r'^\d{4}-\d\d-\d\dT')
        self.assertNotIn('igehely', r.get_data(as_text=True).lower().replace('adatbazis_kulcs', ''))   # nincs adat-tartalom

    def test_gyorsitotar_es_etag(self):
        a = self.get('/1Moz/1/3')
        b = self.get('/1Moz/1/3')
        self.assertEqual(b.headers['X-Cache'], 'HIT')
        self.assertEqual(a.headers['ETag'], b.headers['ETag'])
        r = self.get('/1Moz/1/3', headers={'If-None-Match': a.headers['ETag']})
        self.assertEqual(r.status_code, 304)
        self.assertEqual(b.headers['Cache-Control'], 'no-cache')      # belső kiadás
        # más réteg = más kulcs (a régi `?nezet=` álnéven is)
        c = self.get('/1Moz/1/3?nezet=interlinearis')
        self.assertNotEqual(self.get('/1Moz/1/3?reteg=il').headers['ETag'], a.headers['ETag'])
        self.assertNotEqual(c.headers['ETag'], a.headers['ETag'])

    def test_etag_es_gyorsitotar_kulcsa_tartalmazza_a_kod_verziojat(self):
        """Kódváltozás után a szerver nem adhat 304-et és nem szolgálhat ki régi lapot a gyorsítótárból (F76.30)."""
        gyar = self.app.extensions['pardes']['gyar']
        a = self.get('/1Moz/1/3')
        self.assertEqual(self.get('/1Moz/1/3').headers['X-Cache'], 'HIT')
        regi = gyar.kod_verzio
        try:
            gyar.kod_verzio = 'masik-kod-verzio'
            b = self.get('/1Moz/1/3', headers={'If-None-Match': a.headers['ETag']})
            self.assertEqual(b.status_code, 200)                         # a régi ETag-re már nem 304
            self.assertEqual(b.headers['X-Cache'], 'MISS')                # és nem a régi lap jön a gyorsítótárból
            self.assertNotEqual(b.headers['ETag'], a.headers['ETag'])
        finally:
            gyar.kod_verzio = regi
        self.assertEqual(self.get('/1Moz/1/3').headers['ETag'], a.headers['ETag'])
        self.assertIn(regi, str(self.get('/statusz').get_data(as_text=True)))

    def test_bdb_apparatus_jellege_a_bontas_nyelvetol_fugg(self):
        """F76.32 (E7): a „modell-kimenet” csak a magyar fordításból készült bontásnál áll a címkék között."""
        c = self.get
        hu = c('/r/szo/H6440').get_data(as_text=True)
        i = hu.index('data-blokk="szo.bdb_apparatus"')
        self.assertIn('jelleg-modell', hu[i:hu.index('</section>', i)])
        for s in ('H0002', 'H0003', 'H0005'):          # ahol nincs magyar BDB: angol bontás (vagy nincs szócikk)
            t = c('/r/szo/' + s).get_data(as_text=True)
            if 'data-blokk="szo.bdb_apparatus"' not in t:
                continue
            j = t.index('data-blokk="szo.bdb_apparatus"')
            blokk = t[j:t.index('</section>', j)]
            if 'Magyar fordítás nincs' in blokk:
                self.assertNotIn('jelleg-modell', blokk[:blokk.index('</h3>')], s)
                return
        self.skipTest('nincs angol-only BDB-szócikk a mintában')

    def test_bdb_jelentesszerkezet_jeloloi_a_szocikkbol(self):
        """A jelentésszerkezet jelölője a szócikké (H1242 בֹּקֶר: 1 → a.–h., 2), nem a böngésző 1, 2, 3 számozása: a lap a jelölőt a
        `data-jel` attribútumba írja, a stíluslap ezt mutatja (`list-style: none` + `content: attr(data-jel)`)."""
        t = self.get('/r/szo/H1242').get_data(as_text=True)
        i = t.index('data-blokk="szo.bdb_apparatus"')
        blokk = t[i:t.index('</section>', i)]
        # F213: a szókártya a jelölőt a `data-jel` attribútumba és a látható jelölő-címkébe (szk-jelszam) is írja
        self.assertEqual(re.findall(r'<li id="[^"]+" data-jel="([^"]*)" class="szk-jel', blokk), ['1', '2'])
        self.assertEqual(re.findall(r'<li id="[^"]+" data-jel="([a-z]\.)" class="szk-alpont', blokk), ['%s.' % b for b in 'abcdefgh'])
        jelek = blokk[blokk.index('</nav>'):]                              # a tartalomjegyzék után: a jelentések sorrendje
        self.assertEqual(re.findall(r'<span class="szk-jelszam">([^<]*)</span>', jelek)[:3], ['1', 'a.', 'b.'])
        css = open(os.path.join(D, 'statikus', 'olvaso.css'), encoding='utf-8').read()
        self.assertRegex(css, r'\.szk-jelentesek, \.szk-al \{[^}]*list-style: none')

    def test_bdb_jelmagyarazat(self):
        """A BDB rövidítései (konfig/bdb_jelek.tsv, kézi) a jelentések szövegében <abbr>-ral, a blokk végén a szócikkben előfordulók
        listája; a forrásjel csak zárójelben jelölő („(J)” igen, „J-ben” nem)."""
        t = self.get('/r/szo/H1242').get_data(as_text=True)
        i = t.index('data-blokk="szo.bdb_apparatus"')
        blokk = t[i:t.index('</section>', i)]
        self.assertIn('<abbr title="A. Klostermann">Klo</abbr>', blokk)
        self.assertIn('(<abbr title="jahvista forrás', blokk)
        self.assertIn('<details class="szk-jelmagyarazat"><summary>Jelmagyarázat</summary>', blokk)
        jm = blokk[blokk.index('<dl class="jelmagyarazat">'):blokk.index('</dl>')]
        jelek = re.findall(r'<dt>([^<]+)</dt>', jm)
        for j in ('J', 'P', 'Klo', 'We', 'Dr', 'Che'):
            self.assertIn(j, jelek)
        self.assertEqual(len(jelek), len(set(jelek)))
        self.assertNotIn('>J</abbr>-ben', blokk)
        jeles = blokkok._jeles
        self.assertEqual(str(jeles('Jelentés (J-ben) Dresden')), 'Jelentés (J-ben) Dresden')
        self.assertEqual(str(jeles('<b>')), '&lt;b&gt;')

    def test_szotari_jel_nem_jel_esetek(self):
        """F241-KI16: az olvasó jel-felismerése a lapgen végleges szabályát használja (`lapgen.bemenet.kartya._nem_jel`): a „^” utáni
        mű-sigla, a magyar „Ki” kérdőszó és a ponttal követett „Gr.”/„Th.”/„Syr.” nem kap szerzőcímet; „ᵑ7 Syr.” és „Dy Che Gr” igen;
        a ⅏ (U+214F, nem héber karakter) jelölődik."""
        jeles = lambda s: str(blokkok._jeles(s))
        # a „^” utáni mű-sigla (Dr^Sm = Driver: Notes on Samuel): csak a szerző jele jelölődik
        t = jeles('Dr^Sm 12')
        self.assertIn('>Dr</abbr>^Sm', t)
        self.assertEqual(t.count('<abbr'), 1)
        t = jeles('Bu^RS 3')
        self.assertIn('>Bu</abbr>^RS', t)
        self.assertEqual(t.count('<abbr'), 1)
        # magyar kérdőszó
        self.assertNotIn('<abbr', jeles('Ki a dicsőség királya ?'))
        self.assertNotIn('<abbr', jeles('Ki olyan, mint Isten?'))
        # ponttal követett Gr., Th., Syr.
        self.assertNotIn('<abbr', jeles('ZWiss. Th.'))
        self.assertNotIn('<abbr', jeles('Lex. Syr.'))
        # szövegtanú-jel után a Syr. a szír fordítás; pont nélküli Gr szerző marad
        self.assertIn('>Syr</abbr>', jeles('ᵑ7 Syr. szerint'))
        self.assertIn('>Gr</abbr>', jeles('Dy Che Gr'))
        # ⅏ jel, a héber határ csak a két héber blokk
        self.assertIn('>⅏</abbr>', jeles('⅏ szerint'))

    def test_bdb_egybetus_rovidites(self):
        """N-F131x: a BDB egybetűs rövidítései (a forrásban ׳י) a helyes alakban (י׳), <abbr class="rovidites">-ként, mint a lexikonlapon
        (közös jelölő: eszkozok/bdb_rovidites.py); a címszó feloldása a TBESH-lemma a jóváhagyott kiejtéssel. Minden BDB-blokkban."""
        t = self.get('/r/szo/H7121').get_data(as_text=True)
        latott = 0
        # F230: a nyers angol blokk ott áll, ahol a kártya nem látszik (hozzáférési szint): ugyanaz a jelölés
        h = hozzaferes.Hozzaferes(['nyilvanos', 'kutato'], 'nyilvanos', {'szo.bdb_apparatus': 'kutato'}, 'nyilvanos')
        t_angol = app_keszit('belso', hozz=h).test_client().get('/r/szo/H7121').get_data(as_text=True)
        for b, t in (('szo.bdb_apparatus', t), ('szo.bdb_angol', t_angol)):
            if 'data-blokk="%s"' % b not in t:
                continue
            latott += 1
            i = t.index('data-blokk="%s"' % b)
            blokk = t[i:t.index('</section>', i)]
            self.assertIn('<abbr class="rovidites" title="יְהוָה (Jahve), az Úr" tabindex="0">י׳</abbr>', blokk, b)
            if b != 'szo.bdb_angol':
                self.assertIn('<abbr class="rovidites" title="a címszó: קָרָא (kárá)" tabindex="0">ק׳</abbr>', blokk, b)
            szoveg = re.sub(r'<[^>]*>', ' ', blokk)
            self.assertIsNone(blokkok.bdb_rovidites.ROVIDITES_RE.search(szoveg), b)
        self.assertGreaterEqual(latott, 2)
        css = open(os.path.join(D, 'statikus', 'olvaso.css'), encoding='utf-8').read()
        self.assertRegex(css, r'abbr\.rovidites \{[^}]*background: var\(--gold-soft\)')
        self.assertRegex(css, r'abbr\.rovidites:focus::after \{[^}]*content: attr\(title\)')

    def test_bdb_rovidites_escape(self):
        """A jelölő a kész, escape-elt HTML szövegrészein dolgozik: a címkéhez (attribútum) nem nyúl, a cím escape-elve kerül be."""
        class K:
            def memo(self, kulcs, f):
                return '<i>"x"</i>', 'ק'
        h = blokkok._rovidites(K(), blokkok.Markup('<p title="׳י">a ׳ק &lt;b&gt;</p>'))
        self.assertEqual(str(h), '<p title="׳י">a <abbr class="rovidites" title="a címszó: &lt;i&gt;&#34;x&#34;&lt;/i&gt;" '
                                 'tabindex="0">ק׳</abbr> &lt;b&gt;</p>')
        # hivatkozáson belül nincs tabindex (a koppintás a hivatkozásé), utána újra van
        h = str(blokkok._rovidites(K(), blokkok.Markup('<a href="#x"><span>׳ק</span></a> ׳ק')))
        self.assertEqual(h.count('tabindex'), 1)
        self.assertTrue(h.startswith('<a href="#x"><span><abbr class="rovidites" title="a címszó: &lt;i&gt;&#34;x&#34;&lt;/i&gt;">ק׳</abbr>'))

    def test_bdb_proba_es_mert_pontossag(self):
        """DT-F99l (c), F185 DT-F185e: a BDB-blokkban a nyers mért pontosság és a konfidencia-intervallum áll (seed-103: 188/200,
        a szakasztábla hozzárendelése), a „próba” felirat nélkül, a kétes pontok jelölésének említésével."""
        t = self.get('/r/szo/H7451').get_data(as_text=True)
        self.assertNotIn('Gépi szeletelés', t)                          # F213: az elavult címke és bekezdés kivezetve
        self.assertNotIn('(próba)', t)
        self.assertIn('A BDB besorolása: 1Móz 2:9', self.get('/r/szo/H7451?ig=1Moz/2/9').get_data(as_text=True))     # DT914
        # F185 (DT-F185h, a felhasználó döntése): a mért pontosság a dobozban nem áll (az adat a konfigban marad)
        self.assertNotIn('Mért pontosság', t)
        self.assertNotIn('94,0%', t)
        self.assertNotIn('91,5%', t)

    def test_bdb_glossza_es_tartalomjegyzek(self):
        """F213: a jelentés glosszája a lexikonlap 4.2-es kártyájával közös szabályból (`szotari_glossza.olvasoi_glossza`); a
        tartalomjegyzék minden sora egy létező jelentés-azonosítóra ugrik; az azonosítók egyediek."""
        t = self.get('/r/szo/H0776').get_data(as_text=True)
        i = t.index('data-blokk="szo.bdb_apparatus"')
        blokk = t[i:t.index('</section>', i)]
        gl = re.findall(r'<details class="szk-jel-d" open><summary><span class="szk-jelszam">[^<]*</span><span class="szk-glossza">([^<]*)', blokk)
        self.assertEqual(gl[:3], ['föld, az egész föld', 'ország', 'talaj, a talaj felszíne'])
        # a szám a vers -> jelentés tábla feloldott, szűrt hivatkozásaié (a súgó ezt mondja; a pontos érték: TestF104BdbJeloles)
        self.assertRegex(blokk, r'<span class="helyek" title="a BDB ennél a pontnál[^"]*">\d+ hivatkozás</span>')
        tj = blokk[blokk.index('<nav class="szk-tj"'):blokk.index('</nav>')]
        celok = re.findall(r'href="#([^"]+)"', tj)
        self.assertEqual(len(celok), 5)
        idk = set(re.findall(r' id="([^"]+)"', blokk))
        self.assertEqual([c for c in celok if c not in idk], [])
        self.assertEqual(len(idk), len(re.findall(r' id="', blokk)), 'ismétlődő azonosító')
        t = self.get('/r/szo/H7451').get_data(as_text=True)
        cimek = re.findall(r'<span class="szk-glossza">([^<]*)</span>', t)
        self.assertIn('rossz, kellemetlen, ártalmas', cimek)
        i = cimek.index('rossz, kellemetlen, ártalmas')
        self.assertEqual(cimek[i:i + 3], ['rossz, kellemetlen, ártalmas', 'rossz, kellemetlen, fájdalmat, boldogtalanságot, nyomorúságot okozó',
                                         'rossz, nem tetsző'])

    def test_kod_verzio_valtozik_a_fajl_valtozasaval(self):
        import shutil
        tmp = tempfile.mkdtemp(prefix='kodverzio_')
        try:
            for n, t in (('a.py', 'x = 1\n'), ('b.html', '<p>b</p>'), ('c.css', 'a{}'), ('teszt_x.py', 'nem szamit')):
                with open(os.path.join(tmp, n), 'w', encoding='utf-8', newline='') as f:
                    f.write(t)
            gy = [(tmp, ('.py', '.html', '.css', '.js', '.toml'))]
            v1 = oldalak.kod_verzio(gy)
            self.assertEqual(v1, oldalak.kod_verzio(gy))                 # determinisztikus
            with open(os.path.join(tmp, 'teszt_x.py'), 'w', encoding='utf-8') as f:
                f.write('mas')
            self.assertEqual(v1, oldalak.kod_verzio(gy))                 # a teszt_*.py nem számít
            for n in ('a.py', 'b.html', 'c.css'):
                with open(os.path.join(tmp, n), 'a', encoding='utf-8') as f:
                    f.write(' ')
                v2 = oldalak.kod_verzio(gy)
                self.assertNotEqual(v1, v2, n)
                v1 = v2
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        self.assertEqual(len(oldalak.kod_verzio()), 16)                  # az alap: a szerver és a pilot bdb_szelet.py

    def test_szo_toredek_vers_kontextussal(self):
        h = self.get('/r/szo/H6440?ig=1Moz/1/2').get_data(as_text=True)
        self.assertIn('data-blokk="szo.ebben"', h)
        self.assertNotIn('data-blokk="szo.ebben"', self.get('/r/szo/H6440?ig=nincs/1/2').get_data(as_text=True))
        self.assertNotIn('data-blokk="szo.ebben"', self.get('/r/szo/H6440?ig=1Moz/1/2;drop').get_data(as_text=True))     # csak szigorú alak

    def test_biztonsagi_fejlecek(self):
        r = self.get('/')
        self.assertIn("script-src 'self'", r.headers['Content-Security-Policy'])
        self.assertNotIn("'unsafe-inline'", r.headers['Content-Security-Policy'])
        self.assertEqual(r.headers['X-Content-Type-Options'], 'nosniff')
        self.assertEqual(self.get('/robots.txt').get_data(as_text=True), 'User-agent: *\nDisallow: /\n')

    def test_ugras(self):
        r = self.get('/ugras?q=1Móz 1:4')
        self.assertEqual((r.status_code, r.headers['Location']), (302, '/1Moz/1/4'))
        self.assertEqual(self.get('/ugras?q=Zsolt 22').headers['Location'], '/Zsolt/22')
        self.assertEqual(self.get('/ugras?q=h216').headers['Location'], '/szo/H0216')
        self.assertEqual(self.get('/ugras?konyv=1Moz&fej=2&vers=3').headers['Location'], '/1Moz/2/3')
        self.assertEqual(self.get('/ugras?q=valami ismeretlen').status_code, 404)
        self.assertEqual(self.get('/ugras').status_code, 404)

    def test_interlinearis_pozicio_szerinti_illesztes(self):
        """1Móz 1:4: az „Isten” kétszer áll (3. és 10. szó), mindkettő H0430, de más eredeti szóalakkal (ékezet-jelek);
        a pozíció szerinti illesztés a saját párját adja, a „világosságot” (12.) két eredeti szót kap (H0996 + H0216)."""
        con = self.app.extensions['pardes']['db'].kapcsolat()
        szavak = q.fejezet_szavak(con, '1Móz', 1)['1Móz 1:4']
        d = {sz: (szo, parok) for sz, szo, parok in szavak}
        self.assertEqual(d[3][0], 'Isten')
        self.assertEqual(d[10][0], 'Isten')
        self.assertEqual([p[2] for p in d[3][1]], ['H0430'])
        self.assertEqual([p[2] for p in d[10][1]], ['H0430'])
        self.assertNotEqual(d[3][1][0][1], d[10][1][0][1])                 # eltérő eredeti szóalak
        self.assertEqual(d[3][1][0][0], 3)                                  # er_sorszam = 3
        self.assertEqual(d[10][1][0][0], 11)                                # er_sorszam = 11 (nem 3, ahogy Strong szerinti illesztés adná)
        self.assertEqual(sorted(p[2] for p in d[12][1]), ['H0216', 'H0996'])
        h = self.get('/1Moz/1/4?reteg=il').get_data(as_text=True)
        self.assertIn('il-szo', h)
        self.assertIn('אֱלֹהִ֛ים', h)
        self.assertIn('אֱלֹהִ֔ים', h)

    def test_interlinearis_parositatlan_sor_es_nt(self):
        h = self.get('/1Moz/1/4?reteg=il').get_data(as_text=True)
        self.assertIn('Párosítatlan eredeti szavak', h)       # pl. az אֶת (H0853)
        h = self.get('/Mt/1/1?reteg=il').get_data(as_text=True)
        # ÚSZ: az F22 óta (Mt: da0a8ea1) van token_par, tehát a párosított versen nincs „nincs párosítás” jelzés; a jelzés explicit üres, nem néma,
        # ha egy versnek mégsincs párja (a sablon `not v.van_par` ága)
        self.assertNotIn('nincs Károli–Strong párosítás', h)
        self.assertIn('il-szo', h)

    def _rokon(self, strong):
        h = self.get('/r/szo/' + strong).get_data(as_text=True)
        i = h.index('data-blokk="szo.oshl_csalad"')
        return h[i:h.index('</section>', i)]

    def test_rokon_szavak_oshl_gyokcsalad(self):
        """F99 M1: a gyök és a származékok Strong-linkkel (H1242 בֹּקֶר: gyök H1239, család H0951, H1241, H1243, H1244); az OSHL szerint
        családon kívüli szónál (H3915 לַיְלָה, single) kifejezett „nincs” felirat; a Strong nélküli gyök-bejegyzés (H7307: רוח) jelölve."""
        con = adatbazis.Adatbazis(DB, 'belso').kapcsolat()
        van_oszlop = 'etym_tipus' in {r[1] for r in con.execute('PRAGMA table_info(oshl_lexikalis_index)')}
        con.close()
        if not van_oszlop:
            self.skipTest('a pardes.db még a gyökcsalád-oszlopok nélkül épült (újraépítés kell)')
        b = self._rokon('H1242')
        self.assertIn('href="/szo/H1239"', b)
        for s in ('H0951', 'H1241', 'H1243', 'H1244'):
            self.assertIn('href="/szo/%s"' % s, b)
        self.assertIn('Nincs OSHL-gyökcsalád', self._rokon('H3915'))
        self.assertIn('single', self._rokon('H3915'))
        b = self._rokon('H7307')
        self.assertIn('Strong-szám nélküli gyök-bejegyzés', b)
        self.assertIn('href="/szo/H7306"', b)


@unittest.skipUnless(VAN_DB and VAN_FLASK, 'nincs pardes.db vagy Flask')
class TestNezetSuti(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = app_keszit('belso')

    def setUp(self):
        self.c = self.app.test_client()

    def test_retegkapcsolas_sutit_hoz_letre(self):
        """#134 (DT-F134f (b)): a réteg sütije csak kapcsoláskor jön létre (a DT146/4 rendje)."""
        r = self.c.get('/reteg/il/be?vissza=/1Moz/1')
        self.assertEqual(r.status_code, 302)
        self.assertEqual(r.headers['Location'], '/1Moz/1')
        self.assertEqual(r.headers['Cache-Control'], 'no-store')
        sc = r.headers['Set-Cookie']
        self.assertTrue(sc.startswith('pardes_reteg=il;'), sc)
        for jegy in ('SameSite=Lax', 'HttpOnly', 'Max-Age=31536000', 'Path=/'):
            self.assertIn(jegy, sc)
        # a következő kérés a megjegyzett réteget kapja; a kikapcsolás a sütit üresre írja
        self.assertIn('<body class="reteg-il"', self.c.get('/1Moz/1').get_data(as_text=True))
        r = self.c.get('/reteg/il/ki?vissza=/1Moz/1')
        self.assertTrue(r.headers['Set-Cookie'].startswith('pardes_reteg=;'), r.headers['Set-Cookie'])
        self.assertIn('<body class="reteg-nincs"', self.c.get('/1Moz/1').get_data(as_text=True))

    def test_suti_csak_kapcsolaskor_jon_letre(self):
        for u in ('/', '/1Moz', '/1Moz/1', '/1Moz/1/4', '/szo/H0216', '/statusz', '/ugras?q=H0216', '/1Moz/1?nezet=munkaasztal', '/1Moz/1?reteg=il',
                  '/1Moz/1?ful=info', '/1Moz/1/4?ful=kh', '/nincs', '/r/szo/H0216', '/r/vers/1Moz/1/4', '/reteg/titkos/be', '/nezet/titkos'):
            r = self.c.get(u)
            self.assertNotIn('Set-Cookie', r.headers, u)

    def test_reteg_parameter_felulirja_a_sutit(self):
        self.c.get('/reteg/il/be')
        self.assertIn('<body class="reteg-nincs"', self.c.get('/1Moz/1?reteg=').get_data(as_text=True))
        self.assertIn('<body class="reteg-nincs"', self.c.get('/1Moz/1?nezet=olvaso').get_data(as_text=True))
        self.assertIn('<body class="reteg-il"', self.c.get('/1Moz/1').get_data(as_text=True))
        r = self.c.get('/1Moz/1?reteg=')
        self.assertNotIn('Set-Cookie', r.headers)

    def test_ismeretlen_ertek_az_alapra_esik(self):
        self.c.set_cookie('pardes_reteg', 'valami<script>')
        h = self.c.get('/1Moz/1').get_data(as_text=True)
        self.assertIn('<body class="reteg-nincs"', h)
        self.assertNotIn('<script>', h.replace('<script src', ''))
        for u in ('/1Moz/1?reteg=%3Cscript%3E', '/1Moz/1?nezet=%3Cscript%3E'):
            self.assertIn('<body class="reteg-nincs"', self.c.get(u).get_data(as_text=True), u)

    def test_a_regi_nezet_suti_nem_hat(self):
        """DT-F134f (b): a régi `pardes_nezet` sütit a szerver nem olvassa."""
        self.c.set_cookie('pardes_nezet', 'interlinearis')
        self.assertIn('<body class="reteg-nincs"', self.c.get('/1Moz/1').get_data(as_text=True))

    def test_regi_nezet_cim_atiranyit_a_retegre(self):
        """DT-F134f (b): a `/nezet/<nev>` 302-vel a `vissza` címre, a nézetnek megfelelő réteggel; ismeretlen név: 404."""
        for nev, ertek in (('interlinearis', 'il'), ('olvaso', ''), ('munkaasztal', '')):
            r = self.c.get('/nezet/%s?vissza=/1Moz/1' % nev)
            self.assertEqual(r.status_code, 302, nev)
            self.assertEqual(r.headers['Location'], '/1Moz/1', nev)
            self.assertTrue(r.headers['Set-Cookie'].startswith('pardes_reteg=%s;' % ertek), r.headers['Set-Cookie'])
        self.assertEqual(self.c.get('/nezet/titkos').status_code, 404)
        self.assertEqual(self.c.get('/reteg/il/talan').status_code, 404)
        self.assertEqual(self.c.get('/reteg/lista/be').status_code, 404)          # DT-F134g (c): nincs verslista-réteg

    def test_vissza_whitelist(self):
        for rossz in ('//evil.com/x', 'http://evil.com', 'https://evil.com', '/\\evil.com'):
            for ut in ('/nezet/olvaso', '/reteg/il/be'):
                r = self.c.get(ut, query_string={'vissza': rossz})
                self.assertEqual(r.headers['Location'], '/', (ut, rossz))

    def test_retegkapcsolo_hivatkozas_es_nincs_nezetvalto(self):
        """DT294: a nézetváltó kikerült; a helyén a rétegkapcsoló (Interlineáris sor)."""
        h = self.c.get('/1Moz/1').get_data(as_text=True)
        self.assertIn('href="/reteg/il/be?vissza=/1Moz/1"', h)
        self.assertNotIn('nezetvalto', h)
        self.assertNotIn('href="/nezet/', h)
        self.assertNotIn('Munkaasztal', h)
        h = self.c.get('/1Moz/1?reteg=il').get_data(as_text=True)
        self.assertIn('class="reteg-kapcsolo aktiv" href="/reteg/il/ki?vissza=/1Moz/1"', h)


@unittest.skipUnless(VAN_DB and VAN_FLASK, 'nincs pardes.db vagy Flask')
class TestKiadasKapcsolo(unittest.TestCase):
    def _jar(self, kiadas):
        app = app_keszit(kiadas)
        c = app.test_client()
        html = {}
        for u in ('/r/vers/1Moz/1/4', '/r/vers/Zsolt/22/1', '/r/szo/G0746', '/r/szo/G3056', '/r/szo/H0216', '/1Moz/1/4', '/Mt/1/1', '/szo/G1504'):
            r = c.get(u)
            self.assertEqual(r.status_code, 200, (kiadas, u))
            html[u] = r.get_data(as_text=True)
        return app, html

    def test_belso_minden_blokk(self):
        app, h = self._jar('belso')
        self.assertIn('data-blokk="vers.kjv"', h['/r/vers/1Moz/1/4'])
        self.assertIn('data-blokk="szo.mcged"', h['/r/szo/G0746'])
        self.assertEqual(app.extensions['pardes']['db'].kiserletek, [])

    def test_nyilvanos_nincs_kjv(self):
        app, h = self._jar('nyilvanos')
        for u in ('/r/vers/1Moz/1/4', '/r/vers/Zsolt/22/1', '/1Moz/1/4'):
            self.assertNotIn('vers.kjv', h[u])
            self.assertIn('data-blokk="vers.bsb"', h['/r/vers/1Moz/1/4'])
        self.assertIn('data-blokk="szo.mcged"', h['/r/szo/G0746'])       # nyilvános kiadásban az MCGED marad
        self.assertEqual(app.extensions['pardes']['db'].kiserletek, [])   # nem volt olvasási kísérlet a tiltott táblára

    def test_kereskedelmi_nincs_kjv_es_mcged(self):
        app, h = self._jar('kereskedelmi')
        for u, t in h.items():
            self.assertNotIn('vers.kjv', t, u)
            self.assertNotIn('szo.mcged', t, u)
            self.assertNotIn('Mounce', t, u)
            self.assertNotIn('KJV_Strongs_teljes', t, u)
        self.assertEqual(app.extensions['pardes']['db'].kiserletek, [])
        self.assertIn('data-blokk="szo.tbesg"', h['/r/szo/G0746'])

    def test_kiadas_a_labjegyzetben_es_statuszban(self):
        app, h = self._jar('nyilvanos')
        self.assertIn('Kiadás: <b>nyilvanos</b>', h['/1Moz/1/4'])
        self.assertEqual(app.test_client().get('/statusz').get_json()['kiadas'], 'nyilvanos')

    def test_nyilvanos_cache_fejlec(self):
        app = app_keszit('nyilvanos')
        self.assertEqual(app.test_client().get('/1Moz/1').headers['Cache-Control'], 'public, max-age=300')

    def test_ismeretlen_kiadas_megallit(self):
        with self.assertRaises(ValueError):
            adatbazis.Adatbazis(DB, 'titkos')

    def test_authorizer_veszi_el_a_blokkot_nem_csak_a_megjelenites(self):
        """A kizárt blokk lekérdezése az authorizer miatt hibával áll meg: ha a regiszter-szűrés elromlana, nem szivárog."""
        db = adatbazis.Adatbazis(DB, 'nyilvanos')
        con = db.kapcsolat()
        K = oldalak.Kontekst(con, oldalak.Kozos(con), ig='1Móz 1:4')
        with self.assertRaises(sqlite3.DatabaseError):
            blokkok.BLOKK_ID['vers.kjv'].fetch(K)
        self.assertEqual(db.kiserletek, ['kjv'])


@unittest.skipUnless(VAN_DB and VAN_FLASK, 'nincs pardes.db vagy Flask')
class TestHozzaferesiSzintek(unittest.TestCase):
    def test_a_magasabb_szintu_blokk_nem_kerul_a_lapra_es_nem_fut(self):
        import unittest.mock as mock
        h = hozzaferes.Hozzaferes(['nyilvanos', 'kutato'], 'nyilvanos', {'vers.tsk': 'kutato', 'szo.bdb_apparatus': 'kutato'}, 'nyilvanos')
        app = app_keszit('belso', hozz=h)
        c = app.test_client()
        with mock.patch.object(q, 'tsk', side_effect=AssertionError('a tiltott blokk lekérdezése lefutott')):
            t = c.get('/r/vers/1Moz/1/4').get_data(as_text=True)
        self.assertNotIn('vers.tsk', t)
        self.assertIn('data-blokk="vers.kh"', t)
        s = c.get('/r/szo/H0216').get_data(as_text=True)
        self.assertNotIn('szo.bdb_magyar', s)
        self.assertIn('data-blokk="szo.bdb_angol"', s)

    def test_alapjelentes_es_szamlalo_a_blokk_szuresen_at(self):
        """F76.32 (E1): a szó-lap fejlécének magyar alapjelentése és a „BDB magyarul” számláló is a blokk-szűrésen megy át: tiltott szintnél vagy
        kizárt `forditasok` táblánál az angol Strong-glosszára esik vissza (és a számláló elmarad), nem szivárog és nem ad 500-at."""
        import unittest.mock as mock
        # (1) hozzáférési szint: a szo.bdb_magyar nem látható
        h = hozzaferes.Hozzaferes(['nyilvanos', 'kutato'], 'nyilvanos', {'szo.bdb_apparatus': 'kutato'}, 'nyilvanos')
        c = app_keszit('belso', hozz=h).test_client()
        r = c.get('/r/szo/H6440')
        self.assertEqual(r.status_code, 200)
        t = r.get_data(as_text=True)
        self.assertNotIn('arc, arcok is', t)                      # a magyar BDB-fejsor nem szivárog
        # F213 (DT-F213a): a fejlécben a magyar glossza áll (a TBESH-blokk szintjén, nem a BDB-én)
        self.assertRegex(t, r'<p class="alapjel" lang="hu"[^>]*data-forras="glossza"><span class="fcim">Alapjelentés</span> arc</p>')
        self.assertNotIn('data-blokk="szo.bdb_apparatus"', t)
        ch = c.get('/1Moz/1')
        self.assertEqual(ch.status_code, 200)
        self.assertNotIn('BDB magyarul', ch.get_data(as_text=True))
        # (2) kiadás: a forditasok tábla kizárt (az authorizer olvasni sem engedi): nincs 500
        with mock.patch.dict(adatbazis.TABLA_KIZARAS, {'forditasok': ('nyilvanos',)}):
            c2 = app_keszit('nyilvanos').test_client()
            r2 = c2.get('/r/szo/H6440')
            self.assertEqual(r2.status_code, 200)
            t2 = r2.get_data(as_text=True)
            self.assertNotIn('arc, arcok is', t2)
            self.assertIn('face', t2)
            ch2 = c2.get('/1Moz/1')
            self.assertEqual(ch2.status_code, 200)
            self.assertNotIn('BDB magyarul', ch2.get_data(as_text=True))
            self.assertEqual(c2.get('/1Moz/1/2?szo=H6440&ful=szo').status_code, 200)
        # (3) alap konfig: a magyar alapjelentés és a számláló megvan
        t3 = app_keszit('belso').test_client().get('/r/szo/H6440').get_data(as_text=True)
        self.assertIn('arc, arcok is', t3)

    def test_kod_verzio_a_kulso_konfigot_is_tartalmazza(self):
        import shutil
        import unittest.mock as mock
        tmp = tempfile.mkdtemp(prefix='konfig_')
        try:
            with open(os.path.join(tmp, 'hozzaferes.toml'), 'w', encoding='utf-8') as f:
                f.write('a = 1\n')
            with mock.patch.dict(os.environ, {'PARDES_KONFIG_DIR': tmp}):
                v1 = oldalak.kod_verzio()
                with open(os.path.join(tmp, 'hozzaferes.toml'), 'a', encoding='utf-8') as f:
                    f.write('b = 2\n')
                self.assertNotEqual(v1, oldalak.kod_verzio())
            self.assertNotEqual(v1, oldalak.kod_verzio())              # a külső konfig nélkül más
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_a_szint_a_gyorsitotar_kulcsaban_van(self):
        h1 = hozzaferes.Hozzaferes(['nyilvanos', 'kutato'], 'nyilvanos', {'vers.tsk': 'kutato'}, 'nyilvanos')
        h2 = hozzaferes.Hozzaferes(['nyilvanos', 'kutato'], 'kutato', {'vers.tsk': 'kutato'}, 'nyilvanos')
        a1, a2 = app_keszit('belso', hozz=h1), app_keszit('belso', hozz=h2)
        self.assertNotIn('vers.tsk', a1.test_client().get('/r/vers/1Moz/1/4').get_data(as_text=True))
        self.assertIn('vers.tsk', a2.test_client().get('/r/vers/1Moz/1/4').get_data(as_text=True))

    def test_alap_konfig_mindent_lat(self):
        app = app_keszit('belso')
        t = app.test_client().get('/r/vers/1Moz/1/4').get_data(as_text=True)
        self.assertEqual(len(re.findall(r'data-blokk=', t)), len(blokkok.blokkok_oldalra('vers')))


@unittest.skipUnless(VAN_DB and VAN_FLASK, 'nincs pardes.db vagy Flask')
class TestInjekcioEsXSS(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = app_keszit('belso')

    def setUp(self):
        self.c = self.app.test_client()

    def test_utvonal_injekcio(self):
        for u in ("/szo/H0216'%20OR%20'1'='1", "/szo/H0216;DROP%20TABLE%20vers", "/1Moz'%20OR%201=1--/1", "/1Moz/1/4'", "/r/szo/H0216'--",
                  "/szo/%3Cscript%3Ealert(1)%3C%2Fscript%3E", "/%3Cscript%3E"):
            r = self.c.get(u)
            self.assertIn(r.status_code, (404, 400), u)
            self.assertNotIn('<script>alert', r.get_data(as_text=True), u)

    def test_parameter_injekcio_es_xss(self):
        for u in ("/1Moz/1/4?szo=H0216'%20OR%201=1", '/1Moz/1/4?szo=<script>alert(1)</script>', '/1Moz/1/4?ful="><script>x</script>',
                  '/1Moz/1/4?nezet=<img src=x onerror=alert(1)>', '/ugras?q=<script>alert(1)</script>', "/ugras?q=' OR '1'='1", '/ugras?konyv=<b>&fej=1'):
            r = self.c.get(u)
            self.assertIn(r.status_code, (200, 302, 404), u)
            t = r.get_data(as_text=True)
            self.assertNotIn('<script>alert', t, u)
            self.assertNotIn('<script>x', t, u)
            self.assertNotIn('<img src=x', t, u)
        self.assertEqual(self.c.get('/1Moz/1/4?szo=H0216%27%20OR%201=1').status_code, 200)      # érvénytelen szo: figyelmen kívül marad
        self.assertEqual(self.app.extensions['pardes']['db'].kapcsolat().execute('SELECT COUNT(*) FROM vers').fetchone()[0], 31158)

    def test_adatbol_jovo_szoveg_escape_elve(self):
        """Szintetikus `<script>` érték a forrásadatban: minden blokk escape-eli."""
        import unittest.mock as mock
        rossz = '<script>alert("xss")</script> & <b>'
        with mock.patch.object(q, 'bdb_angol', return_value=rossz), mock.patch.object(q, 'bdb_magyar', return_value=rossz), \
                mock.patch.object(q, 'sece_h', return_value=rossz), mock.patch.object(q, 'tbesh', return_value=[(rossz, rossz, rossz, rossz, rossz)]), \
                mock.patch.object(q, 'tw', return_value=[('tw1', rossz, rossz, rossz)]):
            r = self.c.get('/szo/H0216')
        t = r.get_data(as_text=True)
        self.assertEqual(r.status_code, 200)
        self.assertNotIn('<script>alert', t)
        self.assertIn('&lt;script&gt;alert(&#34;xss&#34;)&lt;/script&gt;', t)
        with mock.patch.object(q, 'karoli_szoveg', return_value=rossz), mock.patch.object(q, 'nave', return_value=[(rossz, rossz, rossz, True, 1)]), \
                mock.patch.object(q, 'tipnr', return_value=[(rossz, rossz, 'H0001', rossz)]), mock.patch.object(q, 'tsk', return_value=[(rossz, 3)]):
            t = self.c.get('/r/vers/1Moz/1/4').get_data(as_text=True)
        self.assertNotIn('<script>alert', t)
        self.assertIn('&lt;script&gt;', t)

    def test_ismert_hibas_tw_cikk_escape_elve(self):
        """A `tW_szocikkek.tsv` ismert U+FFFD tartalmú cikke hibátlanul, escape-elve jelenik meg."""
        con = self.app.extensions['pardes']['db'].kapcsolat()
        sor = con.execute("SELECT strong, tw_id FROM tw_szocikkek WHERE instr(szoveg, char(65533)) > 0 LIMIT 1").fetchone()
        if not sor:
            self.skipTest('nincs U+FFFD tartalmú tW-cikk')
        s = sor[0].split('+')[0]
        r = self.c.get('/szo/' + s)
        self.assertEqual(r.status_code, 200)
        self.assertIn(sor[1], r.get_data(as_text=True))


@unittest.skipUnless(VAN_DB, 'nincs pardes.db')
class TestExportVaz(unittest.TestCase):
    def test_oldalak_szerver_nelkul(self):
        """Az `oldalak.py` a Flask nélkül is előállítja a lapot; az export váza egy könyv fejezeteit kiírja."""
        import export
        hozz = hozzaferes.Hozzaferes.betolt(KONFIG)
        gyar = oldalak.OldalGyar(adatbazis.Adatbazis(DB, 'belso'), hozz)
        with tempfile.TemporaryDirectory() as tmp:
            n = export.kiir(gyar, tmp, 'Ruth', hozz.szint())
            self.assertEqual(n, 4)
            with open(os.path.join(tmp, 'Ruth', '1.html'), encoding='utf-8') as f:
                self.assertIn('Ruth', f.read())

    def test_oldalak_nem_importal_flaskot(self):
        with open(os.path.join(D, 'oldalak.py'), encoding='utf-8') as f:
            self.assertNotRegex(f.read(), r'(?m)^\s*(?:import|from)\s+flask')


# =====================================================================================================================
# D2: egyezés a #60 pilot JSON-jával (TSV-ből készült `adat.py` kimenet) mindkét pilot-szakaszon
# =====================================================================================================================
def _pilot_json(szakasz, azon):
    import json
    kdir = os.environ.get('PARDES_PILOT_JSON')
    if kdir and os.path.exists(os.path.join(kdir, azon, 'olvaso_pilot.json')):
        with open(os.path.join(kdir, azon, 'olvaso_pilot.json'), encoding='utf-8') as f:
            return json.load(f)
    with tempfile.TemporaryDirectory(prefix='pilot_d2_') as tmp:
        subprocess.run([sys.executable, GY + 'eszkozok/olvaso_pilot/adat.py', '--szakasz', szakasz, '--kimenet', tmp], check=True,
                       capture_output=True)
        with open(os.path.join(tmp, 'olvaso_pilot.json'), encoding='utf-8') as f:
            return json.load(f)


def _forditasok_elavult(con):
    """Üres szöveg, ha a `pardes.db` a mai `adat/forditasok.tsv`-ből épült; különben a kihagyás indoka. A D2 a pilot JSON-t a TSV-ből építi,
    a szerver az adatbázisból olvas; a fordítás folyamatosan bővül (pl. a Thayer-sorok), ezért egy régebbi adatbázissal az összevetés
    nem a szerver hibáját mérné. Az építési állapot a `meta` `hash:forditasok` sorából jön (`<sorszám>|<sha256>`): a sorszám a TSV adatsoraival
    egyezik, ha az adatbázis friss (kihagyás, nem siker: az adatbázis elavult, építsd újra: `python eszkozok/sqlite_epit.py --mod teljes`)."""
    try:
        r = con.execute("SELECT ertek FROM meta WHERE kulcs='hash:forditasok'").fetchone()
        ut = GY + 'adat/forditasok.tsv'
        if not r or not os.path.isfile(ut):
            return ''
        db_sor = int(r[0].split('|')[0])
        with open(ut, encoding='utf-8') as f:
            tsv_sor = sum(1 for ln in f if ln.strip() and not ln.startswith('#')) - 1       # a fejléc nélkül
    except Exception as ex:                                                                  # a őr nem lehet a hiba oka
        return ''
    if db_sor != tsv_sor:
        return 'az adatbázis elavult — építsd újra: a forditasok táblában %d sor van, az adat/forditasok.tsv-ben %d' % (db_sor, tsv_sor)
    return ''


@unittest.skipUnless(VAN_DB and VAN_FLASK and os.path.exists(GY + 'konkordancia/Karoli_1908.tsv'), 'nincs pardes.db, Flask vagy konkordancia/ (a pilot TSV-ből épül)')
class TestD2PilotEgyezes(unittest.TestCase):
    """A szerver saját lekérdezései (`lekerdezesek.py`, `blokkok.py`) a #60 D2 összehasonlítójával (db_meres.py):
    ugyanaz a vers- és szó-adat, mint a TSV-ből készült pilot JSON. Az eltérések darabszáma blokkonként egyezik a
    `db_meres.py` saját (db_vers/db_szo/db_gorog) mérésével; ahol az eltérés dokumentált ok, az ok is egyezik."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, GY + 'eszkozok/olvaso_pilot')
        import db_meres
        cls.dm = db_meres
        cls.db = adatbazis.Adatbazis(DB, 'belso')
        cls.con = cls.db.kapcsolat()
        elavult = _forditasok_elavult(cls.con)
        if elavult:
            raise unittest.SkipTest(elavult)
        cls.kozos = oldalak.Kozos(cls.con)

    # a szerver lekérdezéseiből a db_meres.db_vers / db_szo / db_gorog alakú szótárak
    def szerver_vers(self, ig):
        con = self.con
        K = oldalak.Kontekst(con, self.kozos, ig=ig)
        # F230: a kiejtés a közös szolgáltatásé (nem a TAHOT-é): a D2 a DB nyers értékét méri a pilothoz, ezért itt a nyers TAHOT-átírás áll
        heber = [(q.hnorm(sn) or sn, alak, kiej) for sn, alak, kiej in con.execute(
            "SELECT strong_nyers, alak, kiejtes FROM token_eredeti WHERE igehely=? AND nyelv='H' ORDER BY sorszam", (ig,))]
        lxx, extra, _ = q.lxx_versszam(con, ig)
        return {'karoli': q.karoli_szoveg(con, ig), 'par': q.par(con, ig), 'heber': heber, 'tsk': q.tsk(con, ig), 'kh_db': q.kh_darab(con, ig),
                'versszam': q.versszamozas(con, ig), 'lxx': lxx, 'lxx_extra': extra, 'ubs': q.ubs_d2(con, ig, {h[0] for h in heber}),
                'macula': K.memo('macula', lambda: q.macula(con, ig)), 'lxx_szavak': q.lxx_szavak(con, ig),
                'lxx_formak': [], 'nave': q.nave(con, ig)}

    def szerver_szo(self, s):
        con = self.con
        K = oldalak.Kontekst(con, self.kozos, strong=s)
        b = blokkok._bdb_adat(K)
        sz = con.execute('SELECT szoto, kiejtes, szofaj, jelentes FROM strong_szotar WHERE strong=?', (s,)).fetchone()      # F230: a nyers DB-érték (a kiejtés tudatos eltérés)
        ossz, magas, top = q.karoli_alakok(con, s)
        db, kony = q.elofordulas(con, s)
        return {'szotar': tuple(sz[:4]) if sz else None, 'bdb_en': b['en'] or '', 'bdb_hu': b['hu'], 'alias': b['alias'], 'elofordulas': db, 'konyvek': kony,
                'karoli_osszes': ossz, 'karoli_magas': magas, 'karoli_top8': top, 'bridge': q.lxx_bridge_h(con, s)[:3], 'gramm': bool(q.nyelvtani(con, s))}

    def szerver_gorog(self, g):
        con = self.con
        tb = q.tbesg(con, g)
        db, vdb, _ = q.usz(con, g)
        # F215: a szerver a Thayer-szöveget a `thayer_forras_javitas` beszúrásaival adja (`q.thayer`); a pilot D2-mérce (a nyers TSV és
        # a nyers `thayer` tábla egyezése) a nyers táblát méri, ezért itt a nyers sor áll. A javított szöveg tesztje: `teszt_angol_javitott.py`.
        nyers = con.execute('SELECT teljes_szocikk FROM thayer WHERE strong=?', (g,)).fetchone()
        return {'tbesg': tb[3] if tb else '', 'tbesg_alak': tb[:3] if tb else None, 'thayer': nyers[0] if nyers else '', 'hu_db': len(q.magyar_gorog(con, g)),
                'usz_db': db, 'usz_versek_db': vdb, 'heber': q.lxx_bridge_g(con, g)[:5]}

    def _szakasz(self, szakasz, azon):
        dm = self.dm
        adat = _pilot_json(szakasz, azon)
        ossz = {}

        def felvesz(csoport, ki):
            for blokk, (eg, tv, dv, ok) in ki.items():
                k = '%s:%s' % (csoport, blokk)
                a = ossz.setdefault(k, [0, 0, 0])
                a[0] += 1
                if not eg:
                    a[1] += 1
                    # az egyetlen engedett eltérés: usz_elofordulas, dokumentált „+” Strong-lánc okkal (DT-F76d: elfogadva, a token_strong a helyes
                    # számlálás; DT133 külön, nyitott); minden más bukik
                    self.assertEqual(k, 'gorog_szo:usz_elofordulas', 'váratlan eltérés: %s (%s)' % (k, ok))
                    self.assertIn('a pilot TSV-útja a „+” Strong-láncok elemeit nem számolja', ok, 'az eltérésnek nincs/más az oka: %s %r' % (k, ok))
                    self.assertIn('DB-szám = TSV-szám + láncelem', ok)

        for v in adat['versek']:
            sz = self.szerver_vers(v['igehely'])
            ki_sz = dm.hasonlit_vers(self.con, v, db=sz)
            ki_dm = dm.hasonlit_vers(self.con, v)
            self.assertEqual({k: x[0] for k, x in ki_sz.items()}, {k: x[0] for k, x in ki_dm.items()}, v['igehely'])
            felvesz('vers', ki_sz)
        for l in adat['lapok'].values():
            ki_sz = dm.hasonlit_szo(self.con, l, db=self.szerver_szo(l['strong']))
            ki_dm = dm.hasonlit_szo(self.con, l)
            self.assertEqual({k: x[0] for k, x in ki_sz.items()}, {k: x[0] for k, x in ki_dm.items()}, l['strong'])
            felvesz('heber_szo', ki_sz)
        for g in adat['gor_lapok'].values():
            ki_sz = dm.hasonlit_gorog(self.con, g, db=self.szerver_gorog(g['strong']))
            ki_dm = dm.hasonlit_gorog(self.con, g)
            self.assertEqual({k: x[0] for k, x in ki_sz.items()}, {k: x[0] for k, x in ki_dm.items()}, g['strong'])
            felvesz('gorog_szo', ki_sz)
        return ossz

    def _ellenoriz(self, ossz):
        eltero = {k: v[1] for k, v in ossz.items() if v[1]}
        vizsgalt = sum(v[0] for v in ossz.values())
        print('\nD2: %d összevetés, eltérő blokk-csoport: %s' % (vizsgalt, eltero or 'nincs'))
        self.assertGreater(vizsgalt, 100)
        # a szerver lekérdezései a db_meres.py D2-jével azonos eredményt adnak (az assertEqual a ciklusokban); a pilot
        # TSV-úttal való eltérés tételes listája (dokumentált okokkal) a jelentésben: itt csak azt őrizzük, hogy nincs
        # eltérés a vers-szintű blokkok fő adatán
        self.assertTrue(set(eltero) <= {'gorog_szo:usz_elofordulas'}, 'váratlan eltérés: %s' % eltero)   # a dokumentált ok: a „+” Strong-láncok
        for k in ('vers:karoli_szoveg', 'vers:karoli_strong_parositas', 'vers:heber_szavak', 'vers:tsk_darab', 'vers:versszamozas', 'vers:nave'):
            self.assertEqual(ossz.get(k, [0, 0])[1], 0, k)

    def test_1moz_1_25(self):
        self._ellenoriz(self._szakasz('1Móz 1-25', '1moz_1_25'))

    def test_zsolt_22(self):
        self._ellenoriz(self._szakasz('Zsolt 22', 'zsolt_22'))


@unittest.skipUnless(VAN_DB and VAN_FLASK, 'nincs pardes.db vagy Flask')
class TestReszletekLapja(unittest.TestCase):
    """#134 M1: a részletek lapja — egy komponens, szó- és versmód, a fülek blokk-kiosztása (FULBLOKK), üres állapot rövid
    útmutatóval, forrással és számlálókkal (DT-F134l, nincs fejezet-kalauz), nincs „Másolás forrással” (DT-F134m)."""

    @classmethod
    def setUpClass(cls):
        cls.app = app_keszit('belso')
        cls.c = cls.app.test_client()

    def h(self, u):
        r = self.c.get(u)
        self.assertEqual(r.status_code, 200, u)
        return r.get_data(as_text=True)

    def test_ures_allapot_utmutato_forras_szamlalok(self):
        h = self.h('/1Moz/1')
        self.assertIn('data-mod="ures"', h)
        ures = h[h.index('<div class="lap-ures">'):h.index('class="lap-tartalom"')]
        for resz in ('Hogyan olvasd ezt az oldalt?', 'class="szoveg-jegy"', 'class="cimkek"', 'versszámra', 'aláhúzott szóra'):
            self.assertIn(resz, ures)
        self.assertIn('<body class="reteg-nincs">', h)                    # üres állapotban a lap nem nyitott (kis képernyőn rejtett)
        self.assertNotIn('Fejezet-kalauz', h)
        self.assertNotIn('Másolás forrással', h)
        self.assertIn('class="lap-info" href="/1Moz/1?ful=info"', h)
        h = self.h('/1Moz/1?ful=info')
        self.assertIn('data-mod="ures"', h)
        self.assertIn('<body class="reteg-nincs lap-nyitva">', h)

    def test_versmod_fulei_es_blokk_kiosztasa(self):
        h = self.h('/1Moz/1/3')
        self.assertIn('data-mod="vers"', h)
        self.assertIn('<body class="reteg-nincs lap-nyitva">', h)
        self.assertRegex(h, r'<b class="lap-cim-fo">1Móz 1:3</b> <span class="lap-cim-al">[^<]+</span>')
        self.assertEqual(re.findall(r'data-vful="(\w+)" aria-selected', h), ['vers', 'kh', 'temak', 'motivum'])
        self.assertNotIn('Másolás forrással', h)
        reszek = h.split('<div class="ful-tartalom" data-vful="')[1:]
        kiosztas = {r.split('"', 1)[0]: set(re.findall(r'data-blokk="([^"]+)"', r)) for r in reszek}
        self.assertEqual(kiosztas['kh'], {'vers.kh', 'vers.tsk'})
        self.assertEqual(kiosztas['temak'], {'vers.nave', 'vers.tipnr'})
        self.assertEqual(kiosztas['motivum'], {'vers.motivum', 'vers.kapcsolat', 'vers.tanulmany'})
        self.assertIn('vers.karoli', kiosztas['vers'])
        self.assertFalse(kiosztas['vers'] & set(oldalak.FULBLOKK))
        self.assertIn('<div class="ful-tartalom" data-vful="vers">', h)
        self.assertIn('<div class="ful-tartalom" data-vful="kh" hidden>', h)
        h = self.h('/1Moz/1/3?ful=kh')
        self.assertIn('<div class="ful-tartalom" data-vful="kh">', h)
        self.assertIn('<div class="ful-tartalom" data-vful="vers" hidden>', h)
        self.assertIn('data-ful="kh"', h)
        self.assertIn('href="/1Moz/1/3?ful=temak#v3"', h)                 # a fül JS nélkül is működik

    def test_szomod_es_valtas_a_versre(self):
        h = self.h('/1Moz/1/2?szo=H6440&ful=szo')
        self.assertIn('data-mod="szo"', h)
        self.assertIn('data-strong="H6440"', h)
        self.assertIn('<a class="lap-versre" href="/1Moz/1/2?ful=vers#v2">A vers: 1Móz 1:2 →</a>', h)
        self.assertRegex(h, r'<b class="lap-cim-fo">H6440 [^<]+</b>')
        # vers a címben, a szómód kérése (`ful=szo`) nélkül: versmód
        self.assertIn('data-mod="vers"', self.h('/1Moz/1/2?szo=H6440'))
        # vers nélkül, a fejezeten: szómód, „A vers” hivatkozás nélkül
        h = self.h('/1Moz/1?szo=H0216&ful=szo')
        self.assertIn('data-mod="szo"', h)
        self.assertNotIn('class="lap-versre"', h)
        # ismeretlen Strong-szám: üres állapot, nem hiba
        self.assertIn('data-mod="ures"', self.h('/1Moz/1?szo=H8999&ful=szo'))

    def test_toredekek_fejsor_adata(self):
        h = self.h('/r/vers/1Moz/1/3')
        self.assertIn('data-lapcim="1Móz 1:3"', h)
        self.assertRegex(h, r'data-lapal="[^"]+"')
        h = self.h('/r/szo/H0216?ig=1Moz/1/3')
        self.assertIn('data-lapcim="H0216 ', h)
        self.assertIn('href="/1Moz/1/3?ful=vers#v3">A vers: 1Móz 1:3 →', h)
        self.assertNotIn('class="lap-versre"', self.h('/r/szo/H0216'))

    def test_a_kliens_lap_logikaja(self):
        """A JS (statikus/olvaso.js): töredék-betöltés mindkét módra, előzménylánc legfeljebb 20, nincs vágólap (DT-F134m)."""
        with open(os.path.join(D, 'statikus', 'olvaso.js'), encoding='utf-8') as f:
            js = f.read()
        for resz in ("'/r/vers/'", "'/r/szo/'", 'MAX_ELOZMENY = 20', "getElementById('reszletek')", "'lap-nyitva'", "'lap-egesz'", 'Escape'):
            self.assertIn(resz, js)
        self.assertNotIn('clipboard', js)
        with open(os.path.join(D, 'statikus', 'olvaso.css'), encoding='utf-8') as f:
            css = f.read()
        self.assertIn('@media (max-width: 899.98px)', css)                # egyetlen töréspont: 900 px (DT293)

    def test_a_statikus_export_az_uj_elrendezessel(self):
        """DT-F134h (a): az export az új elrendezéssel, rétegek nélkül, ugyanabból a sablonból; a token-blokk is kiíródik."""
        import export
        gyar = self.app.extensions['pardes']['gyar']
        with tempfile.TemporaryDirectory() as tmp:
            n = export.kiir(gyar, tmp, 'Ruth', gyar.hozz.szint())
            with open(os.path.join(tmp, 'Ruth', '1.html'), encoding='utf-8') as f:
                h = f.read()
            self.assertTrue(os.path.exists(os.path.join(tmp, 'arculat.css')))
        self.assertEqual(n, 4)
        self.assertIn('class="olvaso-elrendezes"', h)
        self.assertIn('data-mod="ures"', h)
        self.assertIn('<body class="reteg-nincs">', h)


@unittest.skipUnless(VAN_DB and VAN_FLASK, 'nincs pardes.db vagy Flask')
class TestNavigacio(unittest.TestCase):
    """#134 M2: 900 px alatt fejléc és tartós sáv nélküli olvasó; a fejléc navigációs lap (kereső, könyvválasztó, ‹ ›, Aa, ⚙ a
    réteggel, a szinttel, a Tervezővel és a témával, kánon-sáv, jelölés, Legutóbb), Fejezet-kalauz gomb nélkül (DT-F134l); a
    fejezetcím és a tájoló pirula nyitja; a kereső javaslata kliensoldali, a lapban lévő könyvlistából (DT-F134k (b))."""

    @classmethod
    def setUpClass(cls):
        cls.app = app_keszit('belso')
        cls.c = cls.app.test_client()

    def h(self, u):
        r = self.c.get(u)
        self.assertEqual(r.status_code, 200, u)
        return r.get_data(as_text=True)

    def test_a_fejezet_lap_navigacios_lapja(self):
        h = self.h('/Ez/37')
        fej = h[h.index('<header class="fejlec navlap" id="navigacio">'):h.index('</header>')]
        for resz in ('class="lap-gomb navlap-zar"', 'class="konyvvalaszto"', '<form class="ugras"', 'id="javaslat"', 'class="lepteto"',
                     'id="aa"', 'id="beall"', 'class="retegvalto"', 'class="szintvalto"', 'class="tema"', 'class="kanon"',
                     'id="jeloles"', 'id="legutobb"'):
            self.assertIn(resz, fej, resz)
        self.assertNotIn('Fejezet-kalauz', h)
        # a fejezetcím és a sáv ⌕ gombja a navigációs lapra mutat (JS nélkül a :target nyitja); a tájoló pirula kikerült (DT-F134n)
        self.assertIn('<h1><a class="navlap-nyito" href="#navigacio"', h)
        self.assertIn('<a class="lap-gomb navlap-gomb" href="#navigacio" aria-controls="navigacio" aria-expanded="false"', fej)
        self.assertNotIn('tajolo', h)
        # az Aa (a mockup 4. változata): betűcsalád, sorszélesség, versenként új sor az alap (a szerver adja, JS nélkül is)
        for resz in ('data-aa-betu="" aria-pressed="true">Source Serif', 'data-aa-betu="noto"', 'data-aa-betu="sans"',
                     'data-aa-szel="keskeny"', 'data-aa-szel="kozepes"', 'data-aa-szel="szeles"',
                     'data-aa-szel="" aria-pressed="true">teljes', '<input type="checkbox" id="aa-versenkent" checked>'):
            self.assertIn(resz, fej, resz)
        # DT-F134o: a jelölés-chip („Strong számok”) a fő navigációs sorban, a ⚙ előtt, nem a ⌕ mögötti nav-extra részben;
        # az interlineáris réteg kapcsolója a ⚙ menüben marad
        self.assertLess(fej.index('id="jeloles"'), fej.index('id="beall"'))
        self.assertNotIn('id="jeloles"', fej[fej.index('class="nav-extra"'):])
        # a felhasználó döntése („A”): mindkét felirat a jelölésben, a CSS választ (900 px alatt „Strong”); a hosszú leírás az aria-label
        self.assertIn('<span class="jelolo-hosszu">Strong számok</span><span class="jelolo-rovid">Strong</span></label>', fej)
        self.assertIn('id="jeloles" checked aria-label="Strong számok: a Strong-számmal párosított szavak jelölése', fej)
        with open(os.path.join(D, 'statikus', 'olvaso.css'), encoding='utf-8') as f:
            css = f.read()
        self.assertIn('.jelolo-rovid { display: none; }', css)
        self.assertIn('.navlap .jelolo-hosszu { display: none; }', css)
        self.assertIn('.navlap .jelolo-rovid { display: inline; }', css)
        self.assertIn('.fejlec.navlap { column-gap: var(--space-gombsor); }', css)
        self.assertNotIn('Kapcsolt szavak', fej)
        self.assertLess(fej.index('id="beall"'), fej.index('class="retegvalto"'))
        self.assertIn('>Interlineáris sor</a>', fej)
        self.assertIn('<section class="szoveg-oszlop versenkent"', h)
        # a könyvválasztó: 66 könyv a műfaji csoportokban, a mostani könyv és fejezet jelölve, a fejezetrács a könyv fejezeteivel
        self.assertEqual(len(re.findall(r'<a class="konyvgomb', fej)), 66)
        self.assertEqual(re.findall(r'<div class="mufaj" data-mufaj="(\w+)">', fej), [m[0] for m in oldalak.MUFAJOK])
        self.assertIn('<a class="konyvgomb itt" href="/Ez" data-kk="Ez"', fej)
        self.assertEqual(len(re.findall(r'<a class="fejezetgomb', fej)), 48)
        self.assertIn('<a class="fejezetgomb itt" href="/Ez/37" aria-current="page">37</a>', fej)
        # a kánon-sáv: 66 téglalap, style attribútum nélkül (CSP); a mostani könyv kiemelve
        self.assertEqual(len(re.findall(r'<rect class="kanon-konyv', fej)), 66)
        self.assertEqual(len(re.findall(r'<rect class="kanon-konyv itt" data-mufaj="prof"', fej)), 1)
        self.assertNotRegex(h, r'\sstyle=')
        # a ⚙ menü sorrendje (a #98 őre is): réteg, szint, Tervező, téma
        self.assertLess(fej.index('class="retegvalto"'), fej.index('class="szintvalto"'))
        self.assertLess(fej.index('class="tervezo-kapcsolo"'), fej.index('class="tema"'))
        # az első és az utolsó fejezet: a lépegető csak a létező irányba
        self.assertNotIn('aria-label="Előző fejezet"', self.h('/1Moz/1'))
        self.assertIn('aria-label="Következő fejezet"', self.h('/1Moz/1'))

    def test_a_tobbi_lap_fejlece_valtozatlan(self):
        for u in ('/1Moz', '/kereses', '/szo/H0216'):      # F231 (#53): a főoldalon a fejezet-lap navigációja áll
            h = self.h(u)
            self.assertIn('<header class="fejlec" id="navigacio">', h, u)
            for resz in ('class="konyvvalaszto"', 'class="kanon"', 'class="tajolo"', 'class="hatter"', 'id="aa"'):
                self.assertNotIn(resz, h, u)
            self.assertIn('id="beall"', h, u)                              # a ⚙ menü mindenhol

    def test_interlinearis_retegben_nincs_jeloles(self):
        h = self.h('/Ez/37?reteg=il')
        self.assertNotIn('id="jeloles"', h)
        self.assertIn('class="kanon"', h)

    def test_a_kliens_navigacio_logikaja(self):
        """A JS: navigációs lap, húzás, javaslat a lap könyvlistájából, Aa CSSOM-mal és osztállyal, Legutóbb, a fülváltás az
        előzményláncban; a ragadós fejléc (DT-F134n) mért magassága. A tájoló pirula kikerült."""
        with open(os.path.join(D, 'statikus', 'olvaso.js'), encoding='utf-8') as f:
            js = f.read()
        for resz in ("'navlap-nyitva'", "'pointerdown'", "'pointerup'", "querySelectorAll('.konyvgomb[data-kk]')",
                     "'pardes_aa'", "'pardes_legutobb'", 'elozmenybeTesz(aktualis);\n        fulValt(uj);', "style.setProperty('font-size'",
                     "classList.toggle('betu-noto'", "classList.toggle('szel-szeles'", 'versenkent: true', "a.matches('.navlap-gomb')",
                     "setProperty('scroll-padding-top'"):
            self.assertIn(resz, js, resz)
        self.assertNotIn('tajolo', js)
        for tilos in ('fetch(\'/r/javaslat', 'innerHTML = j', "setAttribute('style'", '.cssText'):
            self.assertNotIn(tilos, js, tilos)
        with open(os.path.join(D, 'statikus', 'olvaso.css'), encoding='utf-8') as f:
            css = f.read()
        self.assertIn('html:not(.js-van) .fejlec.navlap:target', css)       # JS nélkül a cél-hivatkozás nyitja
        # a ragadós fejléc: 900 px alatt a fejezet-lapon (DT-F134n), 900 px-től minden lapon (a mockup header.top-ja)
        self.assertIn('.fejlec.navlap { position: sticky; top: 0;', css)
        self.assertIn('.fejlec { position: sticky; top: 0;', css)
        self.assertNotIn('position: fixed; left: 0; right: 0; top: auto; bottom: 0; z-index: 46', css)   # a régi alsó navigációs lap
        # az oldalblokk a mockup arányával nő (.fo rács), nem fix 440 px
        self.assertIn('minmax(460px, .9fr)', css)
        self.assertNotIn('minmax(320px, 440px)', css)
        # DT-F134o: a szöveg alapból kitölti a sávot (nincs 60ch-s alapkorlát), a rács nincs 1448 px-re korlátozva és középre igazítva
        self.assertNotRegex(css, r'\.szoveg-oszlop \{[^}]*max-width')
        self.assertNotIn('max-width: 1448px', css)
        self.assertIn('.szoveg-oszlop.szel-kozepes { max-width: 60ch; }', css)
        self.assertIn("classList.toggle('szel-kozepes'", js)


# =====================================================================================================================
# F104 (FELADATOK #104, DT178): a BDB-blokk vers szerinti jelölése, pontos hivatkozásszám, kattintható helyek, egy forrású pontosság
# =====================================================================================================================
def _clopper_pearson(k, n, alfa=0.05):
    """A binomiális arány kétoldali Clopper–Pearson intervalluma (stdlib): P(X >= k | p) = alfa/2 és P(X <= k | p) = alfa/2 gyöke."""
    from math import comb

    def cdf(x, p):
        return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, x + 1))
    also = 0.0 if k == 0 else _gyok(lambda p: (1 - cdf(k - 1, p)) - alfa / 2)
    felso = 1.0 if k == n else _gyok(lambda p: cdf(k, p) - alfa / 2)
    return also, felso


def _gyok(f):
    """f monoton a [0, 1]-en, előjelet vált: a gyöke felezéssel."""
    lo, hi = 0.0, 1.0
    flo = f(lo)
    for _ in range(100):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (flo > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def _wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


class TestF104Egysegek(unittest.TestCase):
    """Adatbázis nélkül: a pontosság egy forrásból, a hivatkozás-felismerés, a jelölő a saját fixture-ön (tippelés nélkül)."""

    def test_bdb_pontossag_egy_forrasbol(self):
        p = blokkok.BDB_PONTOSSAG
        self.assertEqual((p['talalt'], p['minta']), (188, 200))           # F185 (DT-F185e): a seed-103 nyers száma (F185 8.)
        self.assertIn('94,0%', blokkok.BDB_MERT_PONTOSSAG)
        self.assertIn('89,8–96,5%', blokkok.BDB_MERT_PONTOSSAG)
        # F185: a seed-103 eljárása (naplok/F185_jelentes.md 4.5) Wilson-féle 95%-os intervallumot rögzített (a seed-102 Clopper–Pearson volt)
        also, felso = _wilson(p['talalt'], p['minta'])
        self.assertEqual(round(also * 100, 1), p['ci_also'])
        self.assertEqual(round(felso * 100, 1), p['ci_felso'])
        self.assertTrue(p['proveniencia'].startswith('scope=') and '| forras=' in p['proveniencia'] and '| ts=' in p['proveniencia'])
        forras = open(os.path.join(D, 'blokkok.py'), encoding='utf-8').read()
        for szam in ('94,0', '89,8', '96,5', '188/200'):
            self.assertNotIn(szam, forras, 'a szám kézzel a kódban: %s' % szam)
        self.assertIn('title="proveniencia: scope=', str(blokkok._pontossag_html()))

    def test_ref_tokenek(self):
        s = 'Bír 8:7, 16; 1Móz 2:9, 17; 3:5 és Ézs 7:15-16, összesen 10-szer'
        self.assertEqual([k for _, _, k in blokkok._ref_tokenek(s)], [(8, 7), (8, 16), (2, 9), (2, 17), (3, 5), (7, 15)])
        a, b, _ = blokkok._ref_tokenek(s)[0]
        self.assertEqual(s[a:b], 'Bír 8:7')

    def _a(self):
        return {'fej': {'homonima': ''}, 'szakaszok': [], 'torzsek': [
            {'nev': 'Qal', 'db': '', 'jelentesek': [
                {'jel': '1', 'szoveg': 'egy 1Móz 1:1; 2:3', 'ref': 2, 'al': [{'jel': 'a', 'szoveg': 'alpont 5:6', 'ref': 1}]},
                {'jel': '2', 'szoveg': 'kettő 7:8', 'ref': 1, 'al': []}]},
            {'nev': "Pi'el", 'db': '', 'jelentesek': [{'jel': '', 'szoveg': 'piel 9:9', 'ref': 1, 'al': []}]}]}

    @staticmethod
    def _cx(vj):
        """A szókártya renderelő-környezete (F213) a jelölő próbájához: kézi címke, LXX, motívum nélkül."""
        return {'vj': vj, 'talalt': set(), 'cimkek': {}, 'lxx': {}, 'lem': {}, 'nyelvtani': set(), 'motiv': ({}, {}), 'en': {}, 'nezet': 'szo'}

    def _sor(self, sorszam, mt, karoli, utvonal, okkod='', szurt='0', vf='azonos'):
        return {'sorszam': str(sorszam), 'nyers': mt.split(' ', 1)[-1], 'konyv_feloldas': 'kiirt', 'mt_vers': mt, 'karoli_vers': karoli,
                'vers_feloldas': vf, 'szakasz': '', 'resz': '', 'utvonal': utvonal, 'okkod': okkod, 'szurt': szurt, 'csoport': ''}

    def test_jelolo_eros_gyenge_es_tippeles_nelkul(self):
        sorok = [self._sor(1, '1Móz 1:1', '1Móz 1:1', 'Qal/1'), self._sor(2, '1Móz 2:3', '1Móz 2:3', 'Qal/1'),
                 self._sor(3, '1Móz 5:6', '1Móz 5:6', 'Qal/1/a', okkod='forras_hiba'),
                 self._sor(4, '1Móz 7:8', '1Móz 7:8', 'Qal/3')]          # a bontásban nincs Qal/3: nem köthető, nem tippelünk
        vj = blokkok.VersJelolo(self._a(), sorok, '1Móz 1:1', {'1Móz': '1Moz'})
        self.assertEqual(vj.jel, {'bdb-0-1': 'eros'})
        self.assertEqual(vj.db('bdb-0-1'), 2)
        self.assertEqual(len(vj.nem_azonosithato), 1)
        vj = blokkok.VersJelolo(self._a(), sorok, '1Móz 5:6', {'1Móz': '1Moz'})
        self.assertEqual(vj.jel, {'bdb-0-1a': 'gyenge'})
        vj = blokkok.VersJelolo(self._a(), sorok, '1Móz 7:8', {'1Móz': '1Moz'})
        self.assertEqual(vj.jel, {})                                    # a sor létezik, de pontja nem azonosítható: jelölés nincs
        h = str(blokkok._szk_torzsek(self._cx(vj), self._a()['torzsek'], 'bdb', '')[0])
        self.assertNotIn('bdb-itt', h.replace('igehely bdb-itt', ''))
        # idézet nélküli vers: csak a törzs (a vers igetörzse szerint), jelentéspont nélkül
        vj = blokkok.VersJelolo(self._a(), sorok, '1Móz 9:9', {'1Móz': '1Moz'}, {'piel': 'piel'})
        self.assertEqual(vj.jel, {})
        self.assertEqual(vj.torzs_jel, {'bdb-t1'})
        h = str(blokkok._szk_torzsek(self._cx(vj), self._a()['torzsek'], 'bdb', '')[0])
        self.assertIn('<div class="torzs szk-torzs" id="bdb-t1">', h)      # DT914: a törzs nem kap „vonatkozhat” jelölést (a doboz szövegesen mondja)
        self.assertNotRegex(h, r'<li [^>]*class="szk-(?:jel|alpont) bdb-')
        # tábla nélkül (régi adatbázis): jelölés nincs, a gépi szám marad
        vj = blokkok.VersJelolo(self._a(), None, '1Móz 1:1', {'1Móz': '1Moz'}, {'qal': 'qal'})
        self.assertEqual((vj.jel, vj.torzs_jel, vj.van), ({}, set(), False))

    def test_linkeles_a_tabla_sorai_szerint(self):
        sorok = [self._sor(1, '1Móz 1:1', '1Móz 1:1', 'Qal/1'), self._sor(2, '1Móz 2:3', '1Móz 2:4', 'Qal/1', vf='atkulcsolt')]
        vj = blokkok.VersJelolo(self._a(), sorok, '1Móz 1:1', {'1Móz': '1Moz'})
        h = str(vj.szoveg('egy 1Móz 1:1; 2:3 és 4:4', None, 'bdb-0-1'))
        self.assertIn('<a class="igehely bdb-itt" href="/1Moz/1/1" title="feloldva: 1Móz 1:1">1Móz 1:1</a>', h)
        self.assertIn('href="/1Moz/2/4" title="feloldva: 1Móz 2:4 (a BDB a héber versszámozást követi: 1Móz 2:3)">2:3</a>', h)
        self.assertIn(' 4:4', h)                                         # a táblában nincs: nem link
        self.assertEqual(h.count('<a '), 2)


@unittest.skipUnless(VAN_DB and VAN_FLASK, 'nincs pardes.db vagy Flask')
class TestF104BdbJeloles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = app_keszit('belso')
        cls.c = cls.app.test_client()
        cls.con = sqlite3.connect(DB)

    def blokk(self, u, b='szo.bdb_apparatus'):
        t = self.c.get(u).get_data(as_text=True)
        i = t.index('data-blokk="%s"' % b)
        return t[i:t.index('</section>', i)]

    @staticmethod
    def jeloles_nelkul(b):
        """A blokk a jelölés elemei nélkül: a doboz, a felirat, a próba-bekezdés és a jelölő osztályok ki."""
        b = re.sub(r'<div class="bdb-ebben">.*?</div>', '', b, flags=re.S)
        b = re.sub(r'<span class="bdb-jelzes"[^>]*>[^<]*</span>', '', b)
        b = re.sub(r'<span class="szk-tag szk-tag-ez">[^<]*</span>', '', b)
        b = re.sub(r' bdb-(?:itt|vonatkozhat)(?=[" ])', '', b)
        # F213: a vers helye a „még N hely” mögött sem rejtett; az összevetés a rejtés burkolója és gombja nélkül
        b = re.sub(r'<span class="szk-rejt">(.*?)</span>', r'\1', b)
        return re.sub(r'<button type="button" class="szk-tobb"[^>]*>[^<]*</button>', '', b)

    def test_semmi_nem_rejtodik(self):
        """A jelölt lapon a teljes szócikk szövege és szerkezete megmarad: a jelölés elemei nélkül a blokk azonos a vers nélküli lapéval."""
        for st, ig in (('H1242', '1Moz/1/5'), ('H3615', '1Moz/6/16'), ('H7451', '1Moz/2/9'), ('H1802', '2Moz/2/6')):
            vers = self.blokk('/r/szo/%s?ig=%s' % (st, ig))
            nelkul = self.blokk('/r/szo/%s' % st)
            self.assertIn('class="bdb-ebben"', vers, st)
            self.assertEqual(self.jeloles_nelkul(vers), self.jeloles_nelkul(nelkul), st)
            # a szöveg nem változik (a jelölés elemei nélkül)
            self.assertEqual(re.sub(r'<[^>]+>', '', self.jeloles_nelkul(vers)), re.sub(r'<[^>]+>', '', self.jeloles_nelkul(nelkul)))

    def test_eros_jeloles(self):
        b = self.blokk('/r/szo/H1242?ig=1Moz/1/5')
        self.assertIn('A BDB besorolása: 1Móz 1:5', b)                     # DT914 (DT-F231c): a szótár besorolásaként
        self.assertIn('a BDB besorolása ennél a versnél', b)
        self.assertRegex(b, r'<li id="bdb-0-1e" data-jel="e\." class="szk-alpont bdb-itt">')
        self.assertEqual(len(re.findall(r'<a class="igehely bdb-itt" href="/1Moz/1/5"', b)), 2)       # az alaktanban és az 1. e.-ben
        self.assertIn('<a href="#bdb-0-1e">1. e. — ', b)

    def test_nem_idezi_nincs_kiemeles(self):
        b = self.blokk('/r/szo/H7451?ig=1Moz/19/19')
        self.assertIn('A BDB ezt a verset nem idézi;', b)
        self.assertNotIn('bdb-itt', b)
        self.assertNotIn('bdb-vonatkozhat', b)
        # idézet nélküli versnél jelentéspont nem kap jelölést; az igetörzs a dobozban szövegesen áll, jelölés nélkül (DT914)
        # H3615 1Móz 43:2: a BDB nem idézi (a korábbi minta, 1Móz 6:16, F241-KI23.26 óta idézett: a nyomtatott „16:16” javítva „6:16”-ra)
        b = self.blokk('/r/szo/H3615?ig=1Moz/43/2')
        self.assertIn('A BDB ezt a verset nem idézi;', b)
        self.assertNotRegex(b, r'<li [^>]*class="szk-(?:jel|alpont) bdb-')
        self.assertNotIn('igehely bdb-', b)
        self.assertIn('A szó igetörzse ebben a versben:', b)

    def test_gyenge_kulonbozik_az_erostol(self):
        """DT914 (DT-F231c): kétes besorolásnál nincs jelentéspont-jelölés (a „vonatkozhat” kivezetve), a doboz ezt kimondja."""
        # forras_hiba: a BDB nyomtatott igehelye hibás (a korábbi minta, H1802 2Móz 2:6, F241-KI23.26 óta javítva 2:16-ra)
        gy = self.blokk('/r/szo/H3051?ig=Dan/7/6')
        self.assertNotRegex(gy, r'<li id="[^"]+" data-jel="[^"]*" class="szk-(?:jel|alpont) bdb-')
        self.assertNotIn('>vonatkozhat</span>', gy)
        self.assertIn('a jelentéspont gépi besorolása kétes', gy)
        self.assertNotIn('A szótár ezt a helyet ebbe a jelentésbe sorolja', gy)

    def test_proba_es_pontossag_a_kiemeles_mellett(self):
        for u in ('/r/szo/H1242?ig=1Moz/1/5', '/r/szo/H3615?ig=1Moz/6/16', '/r/szo/H7451?ig=1Moz/19/19'):
            b = self.blokk(u)
            doboz = re.search(r'<div class="bdb-ebben">.*?</div>', b, re.S).group(0)
            self.assertIn('A BDB besorolása:', doboz, u)
            self.assertNotIn('Mért pontosság', doboz, u)          # DT-F185h, DT733

    def test_pontos_hivatkozasszam(self):
        """A szám a tábla feloldott, szűrt hivatkozásaié (szurt=0, maszoréta vers), csomópontonként és a címszónál."""
        b = self.blokk('/r/szo/H1242')
        sorok = self.con.execute("SELECT utvonal, szurt, mt_vers FROM bdb_vers_jelentes WHERE strong='H1242'").fetchall()
        db = lambda ut: sum(1 for u, s, m in sorok if u == ut and str(s) != '1' and m)                     # noqa: E731
        ossz = sum(1 for u, s, m in sorok if str(s) != '1' and m)
        self.assertIn('>%d hivatkozás a címszónál</span>' % ossz, b)
        li2 = b[b.index('<li id="bdb-0-2"'):]
        self.assertRegex(li2, r'^<li id="bdb-0-2" data-jel="2" class="szk-jel[^"]*"><details class="szk-jel-d" open><summary>'
                              r'<span class="szk-jelszam">2</span><span class="szk-glossza">[^<]*</span><span class="szk-meta">'
                              r'<span class="helyek" title="a BDB ennél a pontnál[^"]*">%d hivatkozás</span>' % db('-/2'))
        li1e = b[b.index('<li id="bdb-0-1e"'):]
        self.assertIn('>%d hivatkozás</span>' % db('-/1/e'), li1e[:li1e.index('</li>')])

    def test_kattinthato_helyek(self):
        b = self.blokk('/r/szo/H6975')
        linkek = re.findall(r'<a class="igehely" href="(/[^"]+)" title="feloldva: ([^"]+)">', b)
        self.assertGreaterEqual(len(linkek), 10)
        for href, hely in linkek:
            self.assertTrue(href.startswith('/'), href)
            self.assertNotIn(' 0', hely)
        self.assertIn('href="/Ez/28/24"', b)

    def test_hasznalati_sorok(self):
        """F231 (DT-F231a (b)): a jelentés szövege egyben, a lexikonlap 4.2 modelljével (a használati sorok és a „Szócikk egyben”
        nézet helyett)."""
        b = self.blokk('/r/szo/H0430')
        self.assertNotIn('<li class="szk-sor">', b)
        self.assertIn('<p class="szk-szoveg jsz">', b)

    def test_cimszo_es_nyers_blokk_belso_jel_nelkul(self):
        """HAMART-001 F10 (5): a STEP-átírás és a gyakoriság-számláló („_226”) nem renderel; a kiejtés a projekt jóváhagyott alakja."""
        app = self.blokk('/r/szo/H7451')
        self.assertIn('<span class="szk-kiejtes">ra</span><span class="szk-db">I. címszó</span>', app)
        self.assertNotIn("ra &#39;", app)
        h = hozzaferes.Hozzaferes(['nyilvanos', 'kutato'], 'nyilvanos', {'szo.bdb_apparatus': 'kutato'}, 'nyilvanos')       # F230: a nyers angol blokk kártya nélkül áll
        t_angol = app_keszit('belso', hozz=h).test_client().get('/r/szo/H7451').get_data(as_text=True)
        for b in ('szo.bdb_angol',):
            nyers = t_angol[t_angol.index('data-blokk="%s"' % b):]
            nyers = nyers[:nyers.index('</section>')]
            self.assertNotRegex(nyers, r'_\d')
            self.assertNotIn('H7451.', nyers)
            self.assertNotIn("ra &#39;", nyers)
            self.assertIn('<sub title="a szó előfordulásainak száma a BDB szerint">226</sub>', nyers)


def _wilson(k, n, z=1.959963984540054):
    """A binomiális arány Wilson-féle 95%-os intervalluma (a #186 módszere)."""
    from math import sqrt
    p = k / n
    kozep = (p + z * z / (2 * n)) / (1 + z * z / n)
    fel = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return kozep - fel, kozep + fel


class TestF187ThayerKartya(unittest.TestCase):
    """F187: a szó-lap Thayer-része két rétegű (olvasói jelentésfa a `thayer_szakaszok`-ból, a lap glossza-szabályával és a
    jóváhagyott címkével; „Ebben a versben”; mért pontosság; a teljes magyar szöveg csukva), a fordítás nélküli pont
    „(fordításra vár)” jelöléssel áll, és csak az érvényes sor látszik (N-F186g: `elavult` és `sz<n>~<m>` tagsor nem)."""

    def _con(self):
        con = sqlite3.connect(':memory:')
        con.execute('CREATE TABLE forditasok (szotar TEXT, strong TEXT, entry_id TEXT, jelentes_szam TEXT, mezo TEXT, '
                    'forras_hash TEXT, forditas_hu TEXT, allapot TEXT, modell TEXT, datum TEXT, terminologia_verzio TEXT, '
                    'megjegyzes TEXT)')
        for jsz, hu, allapot in (('sz1', 'átkozott, utálatos: Gal 3:13', 'sonnet'),
                                 ('sz2', '1. rosszabbra változtatni, megrontani: Jel 11:18', 'sonnet'),
                                 ('sz3', '2. elpusztítani (latin perdere): Jel 8:9', 'sonnet'),
                                 ('sz4', 'RÉGI elavult szöveg', 'elavult'),
                                 ('sz3~4', 'TAGSOR szöveg', 'elavult')):
            con.execute('INSERT INTO forditasok VALUES (?,?,?,?,?,?,?,?,?,?,?,?)',
                        ('Thayer', 'G1311', 'G1311', jsz, 'forditas_hu', 'h', hu, allapot, 'm', 'd', 'v', ''))
        con.execute('CREATE TABLE thayer_szakaszok (strong TEXT, sorszam TEXT, utvonal TEXT, jel TEXT, szoveg TEXT)')
        con.executemany('INSERT INTO thayer_szakaszok VALUES (?,?,?,?,?)',
                        [('G1311', '0', 'cim', '', ''), ('G1311', '1', 'fej', '', 'cursed: Gal 3:13'),
                         ('G1311', '2', '-/1/-', '1.', 'to change for the worse: Rev 11:18'),
                         ('G1311', '3', '-/2/-', '2.', 'to destroy: Rev 8:9'), ('G1311', '4', '-/2/a', 'a.', 'of the soul: 1Tim 6:5')])
        con.execute('CREATE TABLE szotar_szakasz_cimke (szotar TEXT, strong TEXT, bdb_id TEXT, szakasz TEXT, '
                    'lexikon_jelentes_szam TEXT, cimke_hu TEXT)')
        con.execute("INSERT INTO szotar_szakasz_cimke VALUES ('Thayer', 'G1311', '', '-/1/-', '1', 'megront, rosszabbá tesz')")
        con.execute('CREATE TABLE thayer_vers_jelentes (strong TEXT, sorszam TEXT, szakasz TEXT, fejezet TEXT, vers TEXT, karoli_vers TEXT, '
                    'utvonal TEXT)')
        con.execute("INSERT INTO thayer_vers_jelentes VALUES ('G1311', '1', '2', '11', '18', 'Jel 11:18', '-/1')")
        return con

    def _html(self, ig=None):
        con = self._con()

        class K:
            pass

        class Kozos:
            slug = {'Jel': 'Jel', 'Gal': 'Gal'}
        k = K()
        k.con, k.strong, k.ig, k.kozos = con, 'G1311', ig, Kozos()
        return str(blokkok._r_magyar_gorog(blokkok._f_magyar_gorog(k), k))

    @staticmethod
    def _szoveg(h):
        return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))

    def test_csak_ervenyes_sor(self):
        sorok = q.magyar_gorog(self._con(), 'G1311')
        self.assertEqual([r[1] for r in sorok], ['sz1', 'sz2', 'sz3'])
        h = self._html()
        self.assertNotIn('RÉGI', h)
        self.assertNotIn('TAGSOR', h)
        self.assertNotIn('sz3~4', h)

    def test_ket_reteg_a_lap_glossza_szabalyaval(self):
        """F231: a jelentések rendje a lap glossza-szabályával és a jóváhagyott címkével; alatta szakaszonként a szöveg egyben
        (magyarul, ahol van; a hivatkozás kattintható); a mért pontosság a lapon nem áll (DT733)."""
        h = self._html()
        rendje = self._szoveg(re.search(r'<nav class="szk-tj".*?</nav>', h, re.S).group(0))
        self.assertIn('A jelentések rendje a Thayer szerint', rendje)
        self.assertIn('1 megront, rosszabbá tesz', rendje)                # a jóváhagyott címke (szotar_szakasz_cimke)
        self.assertIn('2 elpusztítani', rendje)
        self.assertNotIn('sz1', h)                                         # munkaszó (sorszám) nincs a lapon
        self.assertIn('átkozott, utálatos', self._szoveg(h))
        self.assertIn('Gal 3:13', self._szoveg(h))
        self.assertNotIn(blokkok.THAYER_MERT_PONTOSSAG.split(':')[0], h)
        forras = open(os.path.join(D, 'blokkok.py'), encoding='utf-8').read()
        self.assertIn('szotari_glossza.thayer_glossza(', forras)
        self.assertNotIn('def _th_glossza', forras)

    def test_a_fej_jovahagyott_cimkeje_elsobb(self):
        """F241-KI23.4: a szócikk elejének jóváhagyott címkéje megelőzi a szövegből kinyert meghatározást, mint a lapon."""
        con = self._con()
        con.execute("INSERT INTO szotar_szakasz_cimke VALUES ('Thayer', 'G1311', '', 'fej', '', 'próbacímke')")
        self.assertNotIn('próbacímke', self._html())
        eredeti, self._con = self._con, lambda: con
        try:
            self.assertIn('próbacímke', self._szoveg(self._html('Gal 3:13')))
        finally:
            self._con = eredeti

    def test_forditas_nelkuli_pont_jelolve(self):
        """F231 (#22): fordítás nélküli pontnál az angol eredeti áll a kártyában (nem külön blokkban, nem „fordításra vár”)."""
        h = self._html()
        self.assertIn('of the soul', self._szoveg(h))
        self.assertIn('lang="en"', h)

    def test_ebben_a_versben(self):
        h = self._szoveg(self._html('Jel 11:18'))
        self.assertIn('A Thayer besorolása: Jel 11:18', h)
        self.assertIn('A szótár ezt a helyet ebbe a jelentésbe sorolja: 1 — megront, rosszabbá tesz', h)
        self.assertIn('A Thayer ezt a verset nem idézi', self._szoveg(self._html('Jel 1:1')))

    def test_thayer_pontossag_egy_forrasbol(self):
        p = blokkok.THAYER_PONTOSSAG
        self.assertEqual((p['talalt'], p['minta']), (196, 200))       # a #186 mérvadó, seed-204 mérése (F186_jelentes 10.3)
        self.assertIn('98,0%', blokkok.THAYER_MERT_PONTOSSAG)
        self.assertIn('95,0–99,2%', blokkok.THAYER_MERT_PONTOSSAG)
        self.assertIn('valóban vak', blokkok.THAYER_MERT_PONTOSSAG)
        self.assertIn('seed-204', p['proveniencia'])
        also, felso = _wilson(p['talalt'], p['minta'])
        self.assertEqual(round(also * 100, 1), p['ci_also'])
        self.assertEqual(round(felso * 100, 1), p['ci_felso'])
        self.assertTrue(p['proveniencia'].startswith('scope=') and '| forras=' in p['proveniencia'] and '| ts=' in p['proveniencia'])
        forras = open(os.path.join(D, 'blokkok.py'), encoding='utf-8').read()
        for szam in ('98,0', '95,0', '99,2', '196/200'):
            self.assertNotIn(szam, forras, 'a szám kézzel a kódban: %s' % szam)

    def test_karoli_pontossag_egy_forrasbol(self):
        # a modell-egyezés nem minősítés (2026-11-14): a szó-lapon a #172 mért pontossága áll, egyetlen forrásból
        p = blokkok.KAROLI_PONTOSSAG
        meres = os.path.join(D, '..', '..', 'f172', 'meres_eredmeny.tsv')
        with open(meres, encoding='utf-8') as f:
            sorok = [s.rstrip('\n').split('\t') for s in f if s.strip() and not s.startswith('#')]
        fej = sorok[0]
        osszes = [dict(zip(fej, s)) for s in sorok[1:] if s[1] == 'OSSZES (súlyozott)']
        self.assertEqual(len(osszes), 1)
        o = osszes[0]
        self.assertEqual((p['p'], p['ci_also'], p['ci_felso'], p['minta']),
                         (float(o['p']), float(o['also95']), float(o['felso95']), int(o['n'])))
        self.assertEqual(blokkok.KAROLI_MERT_PONTOSSAG, 'A párosítás mért pontossága 95%.')
        self.assertTrue(p['proveniencia'].startswith('scope=') and '| forras=' in p['proveniencia'] and '| ts=' in p['proveniencia'])
        forras = open(os.path.join(D, 'blokkok.py'), encoding='utf-8').read()
        self.assertNotIn('magas bizonyosságú', forras)
        for szam in ('95,06', '0.9506', '93,81', '96,32'):
            self.assertNotIn(szam, forras, 'a szám kézzel a kódban: %s' % szam)


if __name__ == '__main__':
    unittest.main(verbosity=2)
