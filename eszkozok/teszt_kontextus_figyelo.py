#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_kontextus_figyelo.py -- a kontextus-kapu (eszkozok/kontextus_figyelo.py) küszöbei.

Minden sessionben, a kapitányban is: 250 ezernél nincs jelzés, 300 ezer az egyetlen küszöb (egy figyelmeztetés; a szerkesztő,
2026-12-20, D45: „Igen, 300 ezer lépéshatáron”). Egy küszöbnél egyszer szól.
A küszöb a PARDES_CSERE_KUSZOB környezeti változóval felülírható; hibás vagy nem pozitív értéknél az alap marad.
A jelzés mindkét szerepnek szól (D42, D45, F241-D53): az 1 milliós ablakú gazda a tervlépés végén átadót ír (halasztás 850 ezerig,
ha nincs készenléti utód és a kapitány sem tud indítani), a 400 ezres ablakú gazda azonnal; a kapitány/orkesztrátor („Kapitány …”
cím is) átadót ír és a szerkesztő szavára cserél, 850-es jelzést nem kap. Kisebb tömörítési ablak (DT-F296k; a szerkesztő, 2026-12-13: „Kezelnünk kell az eltérő kontextus ablakot is. A gazdák handoffja
jól működött egy auto compactal nem kellene tudást vesziteni”): 1 milliós és 400 ezres ablakon is 290/310 ezer a
KONTEXTUS-300 határa (a 400 ezres ablak 80%-a 320 ezer, tömörítés 368 ezernél); 200 ezres ablakon 160 ezer = 80%; ismeretlen modell → a tábla
alapértéke; 1 milliós ablakon 850 ezernél kemény jelzés (KONTEXTUS-850); azonos hook-bemenetre csak az első hívás ír
(kettős futás); PreCompact (auto) → tömörítési utasítás, kézi → semmi; SessionStart (compact) → handoff-emlékeztető.

Futtatás: python eszkozok/teszt_kontextus_figyelo.py
"""
import json
import os
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kontextus_figyelo as kf  # noqa: E402


def atirat(mappa, tokenek, modell=None, cim=None):
    p = os.path.join(mappa, 'atirat.jsonl')
    if cim is not None:
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps({'type': 'custom-title', 'customTitle': 'régi cím', 'sessionId': 'x'}) + '\n')
            f.write(json.dumps({'type': 'custom-title', 'customTitle': cim, 'sessionId': 'x'}, ensure_ascii=False) + '\n')
        with open(p, 'a', encoding='utf-8') as f:
            f.write(json.dumps({'type': 'assistant', 'message': {'role': 'assistant', 'model': modell, 'usage': {
                'input_tokens': 1000, 'cache_read_input_tokens': tokenek - 1000, 'cache_creation_input_tokens': 0}}}) + '\n')
        return p
    sor = {'type': 'assistant', 'message': {'role': 'assistant', 'model': modell, 'usage': {
        'input_tokens': 1000, 'cache_read_input_tokens': tokenek - 1000, 'cache_creation_input_tokens': 0}}}
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(sor) + '\n')
    return p


class KuszobTeszt(unittest.TestCase):
    def setUp(self):
        # a gép környezetében beállított érték ne befolyásolja az alapértékre szóló próbákat
        self._regi = os.environ.pop(kf.KUSZOB_VALTOZO, None)
        self._regi_ablak = os.environ.pop(kf.ABLAK_VALTOZO, None)
        # a gép felhasználói settings-fájlja se: a régi próbák 1 milliós ablakon futnak (env), az újak maguk adják
        self._regi_beall = kf.FELHASZNALOI_BEALLITAS
        kf.FELHASZNALOI_BEALLITAS = os.path.join(tempfile.gettempdir(), 'nincs_ilyen_%d' % os.getpid(), 'settings.json')
        os.environ[kf.ABLAK_VALTOZO] = '1M'
        # a régi próbák a tartós szabályt mérik: az ideiglenes kényszer kapcsolósora nélkül (F241, 2026-12-23)
        self._regi_modok = kf.KAPU_MODOK
        kf.KAPU_MODOK = os.path.join(tempfile.gettempdir(), 'nincs_ilyen_%d.tsv' % os.getpid())
        # saját állapotmappa: a jelzőfájlok (kettős futás elleni őr) a futások között ne maradjanak meg
        self._mappa = tempfile.TemporaryDirectory()
        self._regi_mappa = kf.ALLAPOT_MAPPA
        kf.ALLAPOT_MAPPA = self._mappa.name
        self._esemeny = 0

    def tearDown(self):
        kf.ALLAPOT_MAPPA = self._regi_mappa
        kf.KAPU_MODOK = self._regi_modok
        self._mappa.cleanup()
        os.environ.pop(kf.KUSZOB_VALTOZO, None)
        if self._regi is not None:
            os.environ[kf.KUSZOB_VALTOZO] = self._regi
        os.environ.pop(kf.ABLAK_VALTOZO, None)
        if self._regi_ablak is not None:
            os.environ[kf.ABLAK_VALTOZO] = self._regi_ablak
        kf.FELHASZNALOI_BEALLITAS = self._regi_beall

    def _sorozat(self, d, sid, modell, lepesek):
        """(tokenek, várt részszöveg vagy None) lépések a hookon át, egy sessionben."""
        try:
            for tokenek, vart in lepesek:
                self._esemeny += 1
                ki = kf.futtat({'transcript_path': atirat(d, tokenek, modell), 'session_id': sid, 'cwd': d,
                                'tool_use_id': 'toolu_%d' % self._esemeny})
                if vart is None:
                    self.assertIsNone(ki, tokenek)
                else:
                    self.assertIn(vart, json.loads(ki)['hookSpecificOutput']['additionalContext'], tokenek)
        finally:
            try:
                os.remove(kf.allapot_fajl(sid))
            except OSError:
                pass

    def test_egymillios_ablak_290_310(self):
        """1 milliós ablak (settings modelSettings): 290 ezernél semmi, 310-nél KONTEXTUS-300, mindkét szerepnek."""
        os.environ.pop(kf.ABLAK_VALTOZO, None)
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, '.claude'))
            with open(os.path.join(d, '.claude', 'settings.json'), 'w', encoding='utf-8') as f:
                json.dump({'modelSettings': {'claude-opus-5-5': {'autoCompactWindow': 1000000}}}, f)
            self.assertEqual(kf.ablak_meret('claude-opus-5-5', d), (1000000, 'settings'))
            self.assertEqual(kf.ablak_kuszob(1000000, 'claude-opus-5-5'), (300000, 970000))
            self._sorozat(d, 'teszt-1m-%d' % os.getpid(), 'claude-opus-5-5',
                          ((290000, None), (310000, 'KONTEXTUS-300: 310 ezer / 1000 ezer. Gazda:'), (650000, None)))

    def test_negyszazezres_ablak_310_330(self):
        """400 ezres ablak (Sonnet, tábla): 290 ezernél semmi, 310-nél KONTEXTUS-300, átadót kér; egyszer szól."""
        os.environ.pop(kf.ABLAK_VALTOZO, None)
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(kf.ablak_meret('claude-sonnet-5', d), (400000, 'tabla'))
            self.assertEqual(kf.ablak_kuszob(400000, 'claude-sonnet-5'), (300000, 368000))
            self.assertEqual(kf.ablak_kuszob(400000), (300000, 368000))
            self.assertEqual(kf.ablak_kuszob(200000, 'claude-sonnet-5'), (160000, 184000))  # D45: kis ablaknál a 80% köt
            self.assertEqual(kf.ablak_kuszob(400000, 'claude-opus-5-5'), (300000, 368000))  # F296: a 0,97 csak az 1 milliós ablakra  # ismeretlen modell: 0,92
            vart = ('KONTEXTUS-300: 310 ezer / 400 ezer. ' + kf.GAZDA_AZONNAL % 368 + ' ' + kf.ORK_RESZ)
            self._sorozat(d, 'teszt-400-%d' % os.getpid(), 'claude-sonnet-5',
                          ((290000, None), (310000, vart), (360000, None)))
            self.assertNotIn('KONTEXTUS-320', kf.uzenet(310000, 300000, 400000))

    def test_ismeretlen_modell_alapertek(self):
        os.environ.pop(kf.ABLAK_VALTOZO, None)
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(kf.ablak_meret('valami-uj-modell', d), (400000, 'alap'))
            self.assertEqual(kf.ablak_meret(None, d), (400000, 'alap'))
            self._sorozat(d, 'teszt-ism-%d' % os.getpid(), None, ((290000, None), (310000, 'KONTEXTUS-300: 310 ezer / 400 ezer')))

    def test_ablak_forrasok_sorrendje(self):
        """env > settings (helyi > projekt > felhasználói; modellre > általános) > tábla (leghosszabb előtag)."""
        os.environ.pop(kf.ABLAK_VALTOZO, None)
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(kf.ablak_meret('claude-sonnet-4-6', d), (200000, 'tabla'))
            os.makedirs(os.path.join(d, '.claude'))
            with open(os.path.join(d, '.claude', 'settings.json'), 'w', encoding='utf-8') as f:
                json.dump({'autoCompactWindow': '500k', 'modelSettings': {'sonnet': {'autoCompactWindow': 700000}}}, f)
            self.assertEqual(kf.ablak_meret('claude-sonnet-5', d), (700000, 'settings'))
            self.assertEqual(kf.ablak_meret('claude-opus-5-5', d), (500000, 'settings'))
            with open(os.path.join(d, '.claude', 'settings.local.json'), 'w', encoding='utf-8') as f:
                json.dump({'autoCompactWindow': 300000}, f)
            self.assertEqual(kf.ablak_meret('claude-opus-5-5', d), (300000, 'settings'))
            os.environ[kf.ABLAK_VALTOZO] = '1M'
            self.assertEqual(kf.ablak_meret('claude-opus-5-5', d), (1000000, 'env'))
        for nyers, vart in (('400k', 400000), ('1M', 1000000), (367000, 367000), ('abc', None), ('0', None), (True, None)):
            self.assertEqual(kf.token_szam(nyers), vart, nyers)

    def test_modell_az_atiratbol(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'a.jsonl')
            with open(p, 'w', encoding='utf-8') as f:
                f.write(json.dumps({'message': {'role': 'assistant', 'model': 'claude-sonnet-5',
                                                'usage': {'input_tokens': 5}}}) + '\n')
                f.write(json.dumps({'message': {'role': 'assistant', 'model': '<synthetic>',
                                                'usage': {'input_tokens': 7}}}) + '\n')
            self.assertEqual(kf.utolso_adatok(p), (7, 'claude-sonnet-5'))

    def test_szerep_a_cimbol(self):
        """A cím adja a szerepet (a szerkesztő, 2026-12-13: „az orkesztrátor nevében benne van”): orkesztrátor, gazda, cím nélkül
        a kétszerepes üzenet."""
        with tempfile.TemporaryDirectory() as d:
            for cim, van, nincs in (
                    ('Orkesztrátor · indult 2026-12-13 10:42 · teszt', kf.ORK_RESZ, kf.GAZDA_RESZ),
                    ('Kapitány (F241) · indult 2026-12-21 20:10 (b7ad8861 után)', kf.ORK_RESZ, kf.GAZDA_RESZ),
                    ('F296 · indult 2026-12-13 11:00 · gazda', kf.GAZDA_RESZ, kf.ORK_RESZ),
                    (None, kf.ORK_RESZ, None)):
                sid = 'teszt-szerep-%d-%s' % (os.getpid(), 'n' if cim is None else cim[:3].encode('utf-8').hex())
                try:
                    ki = kf.futtat({'transcript_path': atirat(d, 310000, 'claude-opus-5-5', cim), 'session_id': sid,
                                    'cwd': d})
                    ctx = json.loads(ki)['hookSpecificOutput']['additionalContext']
                    self.assertTrue(ctx.startswith('KONTEXTUS-300: 310 ezer / 1000 ezer. '), ctx)
                    self.assertIn(van, ctx)
                    if cim is None:
                        self.assertIn(kf.GAZDA_RESZ, ctx)
                    if nincs:
                        self.assertNotIn(nincs, ctx)
                finally:
                    try:
                        os.remove(kf.allapot_fajl(sid))
                    except OSError:
                        pass
            self.assertEqual(kf.cim_szerep('orkesztrátor: régi alak'), 'orkesztrator')
            self.assertEqual(kf.cim_szerep('Kapitány (F241) · indult 2026-12-21 20:10 (b7ad8861 után)'), 'orkesztrator')
            self.assertEqual(kf.cim_szerep('kapitany · ékezet nélkül'), 'orkesztrator')
            self.assertEqual(kf.cim_szerep('F241-D53 gazda · a kapitány kérésére'), 'gazda')
            self.assertEqual(kf.cim_szerep('Integrátor · F241-D20 beolvasztások'), 'orkesztrator')  # a session_cim_or előtti cím
            self.assertEqual(kf.cim_szerep('F296 gazda, integrátor-kérdés'), 'gazda')
            self.assertIsNone(kf.cim_szerep(''))
            self.assertIsNone(kf.session_cim(os.path.join(d, 'nincs.jsonl')))

    def test_opus_settings_nelkul(self):
        """Opus settings nélkül (pl. VPS): a tábla biztonságos 400 ezre, 310 ezernél jelez; settings-szel (1M) is 300 ezernél."""
        os.environ.pop(kf.ABLAK_VALTOZO, None)
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(kf.ablak_meret('claude-opus-5-5', d), (400000, 'tabla'))
            self._sorozat(d, 'teszt-opus-%d' % os.getpid(), 'claude-opus-5-5',
                          ((290000, None), (310000, 'KONTEXTUS-300: 310 ezer / 400 ezer')))
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, '.claude'))
            with open(os.path.join(d, '.claude', 'settings.json'), 'w', encoding='utf-8') as f:
                json.dump({'modelSettings': {'claude-opus-5-5': {'autoCompactWindow': 1000000}}}, f)
            self.assertEqual(kf.ablak_meret('claude-opus-5-5', d), (1000000, 'settings'))
            self._sorozat(d, 'teszt-opus2-%d' % os.getpid(), 'claude-opus-5-5',
                          ((290000, None), (310000, 'KONTEXTUS-300: 310 ezer / 1000 ezer')))

    def test_ismeretlen_modell_1m_arany(self):
        """F241: 1 milliós ablakon ismeretlen/hiányzó modellnévvel is a mért 0,97 (970 ezer), nem a 0,92 (920 ezer); 400 ezren 0,92."""
        for m in (None, 'opus', 'ismeretlen-modell'):
            self.assertEqual(kf.ablak_kuszob(1000000, m)[1], 970000, m)
        self.assertEqual(kf.ablak_kuszob(400000, None)[1], 368000)

    def test_1m_arany_minden_modellre(self):
        """F241 javítókör: 1M-en minden modellcsaládra 0,97 (a Sonnet/Haiku/Fable sor 0,92-je nem írja felül); 400k-n 0,92."""
        for m in ('claude-opus-5-5', 'claude-sonnet-5-5', 'claude-haiku-4-5', 'claude-fable-1'):
            self.assertEqual(kf.ablak_kuszob(1000000, m)[1], 970000, m)
            self.assertEqual(kf.ablak_kuszob(400000, m)[1], 368000, m)

    def test_kemeny_csere_kapcsolo(self):
        """`bukik`: a 300-as üzenet az utódról szól, 850-es ág nincs; `figyelmeztet` és hiányzó sor: a tartós szabály."""
        fej = 'kapcsolo\tmod\tmeddig\tszerkeszto_szava\tdatum\n'
        kf.KAPU_MODOK = os.path.join(self._mappa.name, 'kapu_modok.tsv')
        for tartalom, el in ((fej + 'kemeny_csere\tbukik\tx\ty\tz\n', True), (fej + 'kemeny_csere\tfigyelmeztet\tx\ty\tz\n', False),
                             (fej + 'hash_or\tbukik\tx\ty\tz\n', False)):
            with open(kf.KAPU_MODOK, 'w', encoding='utf-8') as f:
                f.write(tartalom)
            self.assertEqual(kf.kemeny_csere_el(), el)
            self.assertEqual(kf.kuszob_szint(860000, 1000000, 'claude-opus-5-6'), 300000 if el else 850000)
            gazda = kf.uzenet(310000, 300000, 1000000, 'gazda', 'claude-opus-5-6')
            ork = kf.uzenet(310000, 300000, 1000000, 'orkesztrator', 'claude-opus-5-6')
            self.assertEqual('UTÓD KELL' in gazda, el)
            self.assertEqual('850' in gazda, not el)
            self.assertEqual('EGY utódot, aki jel nélkül' in ork, el)
            self.assertEqual('kemény határ nincs' in ork, not el)
            self.assertIn('azonnal', kf.uzenet(310000, 300000, 400000, 'gazda', 'claude-sonnet-5'))

    def test_kemeny_850(self):
        """1 milliós ablakon (env) a gazda első üzenete 850 ezerig enged, 850-nél kemény jelzés; 400 ezres ablakon nincs 850-es ág."""
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(kf.kemeny_ervenyes(1000000, 'claude-opus-5-5'))
            self.assertFalse(kf.kemeny_ervenyes(400000, 'claude-sonnet-5'))
            self.assertEqual(kf.kuszob_szint(849999, 1000000, 'claude-opus-5-5'), 300000)
            self.assertEqual(kf.kuszob_szint(850000, 1000000, 'claude-opus-5-5'), 850000)
            self.assertEqual(kf.kuszob_szint(900000, 400000, 'claude-sonnet-5'), 300000)
            elso = kf.uzenet(310000, 300000, 1000000, 'gazda', 'claude-opus-5-5')
            self.assertIn('Ha nincs készenléti utód, és a kapitány sem tud indítani', elso)
            self.assertIn('legfeljebb 850 ezerig', elso)
            self.assertNotIn('nincs jelen', elso)
            kicsi = kf.uzenet(310000, 300000, 400000, 'gazda', 'claude-sonnet-5')
            self.assertNotIn('850', kicsi)
            self.assertIn('azonnal', kicsi)
            self.assertIn('új lépést nem kezdesz', kicsi)
            kemeny = kf.uzenet(860000, 850000, 1000000, 'gazda', 'claude-opus-5-5')
            self.assertEqual(kemeny, 'KONTEXTUS-850: 860 ezer / 1000 ezer. Gazda: állj meg a lépés végén; a handoff legyen '
                                     'kész, szólj a kapitánynak.')
            # a kapitánynak nincs 850-es jelzés, és a 300-as üzenete sem említ 850-et (F241-D53)
            self.assertIsNone(kf.uzenet(860000, 850000, 1000000, 'orkesztrator', 'claude-opus-5-5'))
            kap = kf.uzenet(310000, 300000, 1000000, 'orkesztrator', 'claude-opus-5-5')
            self.assertNotIn('850', kap)
            self.assertIn('a csere oka a költség', kap)
            self._sorozat(d, 'teszt-850-%d' % os.getpid(), 'claude-opus-5-5',
                          ((310000, 'legfeljebb 850 ezerig'), (700000, None), (849000, None),
                           (851000, 'KONTEXTUS-850: 851 ezer'), (900000, None)))

    def test_kapitany_850_folott_eloszor(self):
        """F241-D53: ha a kapitány első mért értéke 850 ezer fölött van (hook-kiesés, ugrás), a 300-as átadó-üzenetet kapja,
        850-es jelzést soha."""
        os.environ[kf.ABLAK_VALTOZO] = '1M'
        try:
            with tempfile.TemporaryDirectory() as d:
                sid = 'teszt-kap850-%d' % os.getpid()
                cim = 'Kapitány (F241) · indult 2026-12-21 20:10 (b7ad8861 után)'
                try:
                    for tokenek, vart in ((900000, 'KONTEXTUS-300: 900 ezer'), (950000, None)):
                        self._esemeny += 1
                        ki = kf.futtat({'transcript_path': atirat(d, tokenek, 'claude-opus-5-5', cim), 'session_id': sid,
                                        'cwd': d, 'tool_use_id': 'toolu_%d' % self._esemeny})
                        if vart is None:
                            self.assertIsNone(ki, tokenek)
                        else:
                            ctx = json.loads(ki)['hookSpecificOutput']['additionalContext']
                            self.assertIn(vart, ctx)
                            self.assertIn(kf.ORK_RESZ, ctx)
                            self.assertNotIn('850', ctx)
                finally:
                    try:
                        os.remove(kf.allapot_fajl(sid))
                    except OSError:
                        pass
        finally:
            os.environ.pop(kf.ABLAK_VALTOZO, None)

    def test_kettos_futas_idempotens(self):
        """Ugyanarra a hook-bemenetre (projekt- és felhasználói hook) csak az első hívás ír; más esemény újra jelezhet."""
        with tempfile.TemporaryDirectory() as d:
            sid = 'teszt-ketto-%d' % os.getpid()
            bemenet = {'transcript_path': atirat(d, 100000), 'session_id': sid, 'cwd': d, 'tool_use_id': 'toolu_x',
                       'tool_response': 'a' * 50000}
            self.assertIsNotNone(kf.futtat(dict(bemenet)))
            self.assertIsNone(kf.futtat(dict(bemenet)))  # a második, azonos bemenet csendben kilép
            self.assertIsNotNone(kf.futtat(dict(bemenet, tool_use_id='toolu_y')))
            # párhuzamos verseny: két szálból pontosan egy nyer
            import threading
            eredmeny = []
            b2 = dict(bemenet, tool_use_id='toolu_z')
            szalak = [threading.Thread(target=lambda: eredmeny.append(kf.elso_hivas(dict(b2)))) for _ in range(8)]
            for t in szalak:
                t.start()
            for t in szalak:
                t.join()
            self.assertEqual(sorted(eredmeny), [False] * 7 + [True])
            # az ismétlődő, azonos bemenet (PreCompact/SessionStart) az ablak után újra jelezhet; a régi jelzők takarítva
            import glob as _g
            ss = {'hook_event_name': 'SessionStart', 'source': 'compact', 'session_id': sid}
            self.assertIsNotNone(kf.futtat(dict(ss)))
            self.assertIsNone(kf.futtat(dict(ss)))
            import time as _t
            regi_time = kf.time

            class Kesobb:  # 5 perccel később
                @staticmethod
                def time():
                    return _t.time() + 300
            kf.time = Kesobb
            try:
                self.assertIsNotNone(kf.futtat(dict(ss)))
            finally:
                kf.time = regi_time
            self.assertEqual(len(_g.glob(os.path.join(kf.ALLAPOT_MAPPA, '*esemeny_*'))), 1)
            # az állapotírás atomikus: nem marad ideiglenes fájl
            kf.allapot_ir(kf.allapot_fajl(sid), 300000)
            self.assertEqual(kf.mar_szolt(kf.allapot_fajl(sid)), 300000)
            self.assertEqual(_g.glob(os.path.join(kf.ALLAPOT_MAPPA, '*.tmp')), [])

    def test_sessionstart_compact(self):
        """A tömörítés után (SessionStart, source=compact) additionalContext a handoff-utasítással; más source-nál semmi."""
        ki = json.loads(kf.futtat({'hook_event_name': 'SessionStart', 'source': 'compact'}))
        self.assertEqual(ki['hookSpecificOutput']['hookEventName'], 'SessionStart')
        self.assertIn('handoff:handoff', ki['hookSpecificOutput']['additionalContext'])
        for forras in ('startup', 'resume', 'clear'):
            self.assertIsNone(kf.futtat({'hook_event_name': 'SessionStart', 'source': forras}))

    def test_precompact_ag(self):
        """PreCompact: auto → tömörítési utasítás a stdout-ra (nem JSON, nem blokkol); kézi → semmi."""
        ki = kf.futtat({'hook_event_name': 'PreCompact', 'trigger': 'auto', 'tool_response': 'a' * 50000})
        self.assertTrue(ki.startswith('TÖMÖRÍTÉSI UTASÍTÁS'))
        self.assertIn('handoff:handoff', ki)
        self.assertIn('orkesztrátornak', ki)
        self.assertLess(len(ki), 10000)
        self.assertIsNone(kf.futtat({'hook_event_name': 'PreCompact', 'trigger': 'manual'}))

    def test_egy_szint_figyelmeztetes(self):
        """Ablak nélkül 300 ezer az egyetlen küszöb; az üzenet mindkét szerepnek szól (gazda: a tervlépés végén átadó; orkesztrátor: átadó, csere a szerkesztő szavára)."""
        u = kf.uzenet(310000, 300000)
        self.assertEqual(u, 'KONTEXTUS-300: 310 ezer. Gazda: fejezd be a folyamatban lévő tervlépést (PR kész, KÉSZ elküldve), '
                            'utána írd meg az átadót a repóba (`/csere`), és szólj a kapitánynak; lépés közepén nem cserélsz. '
                            'Kapitány/orkesztrátor: írj átadót a repóba (csak a tervtáblában nem álló élő ügyek); a cserét a '
                            'szerkesztő szavára hajtod végre; a csere oka a költség (minden forduló a teljes kontextust olvassa), '
                            'kemény határ nincs.')
        self.assertTrue(kf.uzenet(310000, 300000, 1000000).startswith('KONTEXTUS-300: 310 ezer / 1000 ezer. Gazda:'))
        self.assertEqual(kf.kuszob_szint(299999), 0)
        self.assertEqual(kf.kuszob_szint(300000), 300000)
        self.assertEqual(kf.kuszob_szint(650000), 300000)  # nincs további szint
        self.assertEqual(kf.kuszob_szint(900000), 300000)

    def test_hook_egyszer_szol_nincs_masodik_szint(self):
        with tempfile.TemporaryDirectory() as d:
            sid = 'teszt-egy-%d' % os.getpid()
            try:
                for tokenek, vart in ((100000, None), (200000, None), (299000, None),
                                      (310000, 'Kapitány/orkesztrátor: írj átadót'), (360000, None),
                                      (900000, 'KONTEXTUS-850'), (950000, None)):
                    self._esemeny += 1
                    ki = kf.futtat({'transcript_path': atirat(d, tokenek), 'session_id': sid, 'cwd': d,
                                    'tool_use_id': 'toolu_%d' % self._esemeny})
                    if vart is None:
                        self.assertIsNone(ki, tokenek)
                    else:
                        self.assertIn(vart, json.loads(ki)['hookSpecificOutput']['additionalContext'])
            finally:
                try:
                    os.remove(kf.allapot_fajl(sid))
                except OSError:
                    pass

    def test_kornyezeti_kuszob(self):
        self.assertEqual(kf.csere_kuszob(), 300000)
        os.environ[kf.KUSZOB_VALTOZO] = '150000'
        self.assertEqual(kf.csere_kuszob(), 150000)
        self.assertEqual(kf.kuszob_szint(149999), 0)
        self.assertEqual(kf.kuszob_szint(150000), 150000)
        self.assertEqual(kf.kuszob_szint(210000), 150000)
        self.assertIn('KONTEXTUS-150: 160 ezer.', kf.uzenet(160000, 150000))
        for hibas in ('', 'abc', '0', '-5', '1.5e5'):
            os.environ[kf.KUSZOB_VALTOZO] = hibas
            self.assertEqual(kf.csere_kuszob(), 300000, hibas)

    def test_nagy_eszkozvalasz(self):
        """DT-F241ia/ib: 40000 karakter fölötti tool_response jelzést ad, a számmal; alatta nincs; az env felülírja."""
        os.environ.pop(kf.VALASZ_VALTOZO, None)
        try:
            self.assertEqual(kf.valasz_kuszob(), 40000)
            self.assertIsNone(kf.futtat({'tool_response': 'a' * 40000}))
            ki = kf.futtat({'tool_response': 'a' * 40001, 'hook_event_name': 'PostToolUse'})
            self.assertIn('Nagy eszközválasz (40001 karakter)', json.loads(ki)['hookSpecificOutput']['additionalContext'])
            # nem szöveges válasz: JSON-szerializálva mérjük
            ki = kf.futtat({'tool_response': {'k': 'b' * 50000}})
            self.assertIn('Nagy eszközválasz (', json.loads(ki)['hookSpecificOutput']['additionalContext'])
            # nincs állapot: másodszor is jelez
            self.assertIsNotNone(kf.futtat({'tool_response': 'a' * 50000}))
            os.environ[kf.VALASZ_VALTOZO] = '100'
            self.assertEqual(kf.valasz_kuszob(), 100)
            self.assertIsNone(kf.futtat({'tool_response': 'a' * 100}))
            self.assertIn('(101 karakter)', json.loads(kf.futtat({'tool_response': 'a' * 101}))
                          ['hookSpecificOutput']['additionalContext'])
            for hibas in ('', 'abc', '0', '-5'):
                os.environ[kf.VALASZ_VALTOZO] = hibas
                self.assertEqual(kf.valasz_kuszob(), 40000, hibas)
        finally:
            os.environ.pop(kf.VALASZ_VALTOZO, None)

    def test_alagens_valasz(self):
        """F241 D54 (KU12.7): Agent/Task válasz 4000 karakter fölött jelez, alatta nem; más eszköz nem; az env felülírja."""
        os.environ.pop(kf.ALAGENS_VALTOZO, None)
        os.environ.pop(kf.VALASZ_VALTOZO, None)

        def ctx(eszkoz, hossz):
            ki = kf.futtat({'tool_name': eszkoz, 'tool_response': 'a' * hossz, 'hook_event_name': 'PostToolUse'})
            return json.loads(ki)['hookSpecificOutput']['additionalContext'] if ki else None
        try:
            self.assertEqual(kf.alagens_kuszob(), 4000)
            self.assertIsNone(ctx('Agent', 4000))
            self.assertIn('Nagy alügynök-válasz (4001 karakter)', ctx('Agent', 4001))
            self.assertIn('Nagy alügynök-válasz (5000 karakter)', ctx('Task', 5000))
            # nem szöveges válasz JSON-szerializálva
            ki = kf.futtat({'tool_name': 'Agent', 'tool_response': {'k': 'b' * 5000}})
            self.assertIn('Nagy alügynök-válasz', json.loads(ki)['hookSpecificOutput']['additionalContext'])
            # nem alügynök eszköz: 4000 fölött, 40000 alatt nincs jelzés
            self.assertIsNone(ctx('Bash', 5000))
            self.assertIsNone(ctx('Read', 39000))
            self.assertIsNone(kf.futtat({'tool_response': 'a' * 5000}))  # tool_name nélkül sem
            # 40000 fölött az általános jelzés változatlan, alügynöknél mindkettő egy üzenetben
            self.assertIn('Nagy eszközválasz (40001', ctx('Bash', 40001))
            kettos = ctx('Agent', 40001)
            self.assertIn('Nagy alügynök-válasz', kettos)
            self.assertIn('Nagy eszközválasz', kettos)
            # az env felülírja
            os.environ[kf.ALAGENS_VALTOZO] = '100'
            self.assertEqual(kf.alagens_kuszob(), 100)
            self.assertIsNone(ctx('Agent', 100))
            self.assertIn('(101 karakter)', ctx('Agent', 101))
            os.environ[kf.ALAGENS_VALTOZO] = '10000'
            self.assertIsNone(ctx('Agent', 9999))
            # hibás vagy nem pozitív érték: alap
            for hibas in ('', 'abc', '0', '-5', '1.5e3'):
                os.environ[kf.ALAGENS_VALTOZO] = hibas
                self.assertEqual(kf.alagens_kuszob(), 4000, hibas)
        finally:
            os.environ.pop(kf.ALAGENS_VALTOZO, None)

    def test_valasz_es_kontextus_egy_uzenetben(self):
        with tempfile.TemporaryDirectory() as d:
            sid = 'teszt-vk-%d' % os.getpid()
            try:
                ki = kf.futtat({'transcript_path': atirat(d, 310000), 'session_id': sid, 'cwd': d,
                                'tool_response': 'a' * 50000})
                ctx = json.loads(ki)['hookSpecificOutput']['additionalContext']
                self.assertIn('KONTEXTUS-300: 310 ezer', ctx)
                self.assertTrue(ctx.index('KONTEXTUS-300') < ctx.index('Nagy eszközválasz'))
            finally:
                try:
                    os.remove(kf.allapot_fajl(sid))
                except OSError:
                    pass


if __name__ == '__main__':
    unittest.main()
