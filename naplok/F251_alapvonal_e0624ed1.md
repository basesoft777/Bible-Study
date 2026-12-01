# F251 — a lapgen-tesztsor mért alapvonala a main e0624ed1-en (kivonat)

`scope=eszkozok/lapgen/tesztek/futtat.py (teljes sor, minden teszt_*.py) | forras=main@e0624ed1, külön worktree, a gép sorában | ts=2026-12-01`

A nyers kimenet (1,3 MB) a repón kívül maradt; ez a kivonata: az összegző sor, a bukások tesztfájlonként, és bukásonként a fejsor, a traceback utolsó forrássora és a hibaüzenet első sora (legfeljebb 300 karakter). Az `adat/lapgen_ismert_bukasok.tsv` 29 sora ebből készült; a kapu (`lapgen_teszt_kapu.py --futtat --kimenet <nyers kimenet>`) a javítókör után is mind a 29-et ismertnek veszi (új 0).

## Összegző

- `Ran 501 tests in 1065.321s`
- `FAILED (failures=28, errors=1, skipped=5)`
- futott 501, bukott 29 (a kapu értelmezésében); a futás 1065 mp (kb. 18 perc)

## Bontás tesztfájlonként (a tábla +29 sora)

| tesztfájl | bukás |
|---|---|
| `teszt_kartya.py` | 6 |
| `teszt_kolofon.py` | 4 |
| `teszt_s9_hatastortenet.py` | 4 |
| `teszt_eleje.py` | 2 |
| `teszt_kapcsolatok.py` | 2 |
| `teszt_szotari_nave.py` | 2 |
| `teszt_dontes.py` | 1 |
| `teszt_dontesi_ut.py` | 1 |
| `teszt_elofordulas.py` | 1 |
| `teszt_kapuk.py` | 1 |
| `teszt_kizart.py` | 1 |
| `teszt_lxx.py` | 1 |
| `teszt_regresszio.py` | 1 |
| `teszt_resek.py` | 1 |
| `teszt_szotari_karoli.py` | 1 |
| **összesen** | **29** |

## Bukásonként

- **teszt_szotari_nave.py** `ALapon.test_gk21_a_nave_blokk_nem_ures` — `ERROR: test_gk21_a_nave_blokk_nem_ures`
  - forrássor: `szam = int(sor.split(' — ')[1].split(' ')[0])`
  - üzenet: `ValueError: invalid literal for int() with base 10: 'a'`
- **teszt_dontes.py** `Megjelenites.test_a_melleklet_szerkezete` — `FAIL: test_a_melleklet_szerkezete`
  - forrássor: `self.assertIn('**Összeadás:** 1 542 (csoportosan kizárva) + 242 (egyenként elutasítva) = 1 784 vers.',`
  - üzenet: `AssertionError: '**Összeadás:** 1\xa0542 (csoportosan kizárva) + 242 (egyenként elutasítva) = 1\xa0784 vers.' not found in '\n\n# 📎 HAMART-001 — Kizárt és vizsgált versek (melléklet)\n\nA [HAMART-001 lap](HAMART-001_TUDOMANYOS.md#1-döntési-út) Döntési útjának melléklete: a motívum 56 versén túl megv`
- **teszt_dontesi_ut.py** `Lap.test_a_kereses_targya_hivatkozik_es_szamol` — `FAIL: test_a_kereses_targya_hivatkozik_es_szamol`
  - forrássor: `self.assertIn('([Mi tartozik ide, és mi nem](#%s))' % KRITERIUM_HORGONY.kod, mondat)`
  - üzenet: `AssertionError: '([Mi tartozik ide, és mi nem](#mi-tartozik-ide))' not found in 'A keresés tárgyát [Mi tartozik ide, és mi nem](#mi-tartozik-ide) határozza meg. A keresés 8 héber szóra, 5 görög szóra és 3 szópárra terjedt ki. A szavakat az 1.2., a kizárás okait az 1.3., a megmaradt helyeket az 1.4. `
- **teszt_eleje.py** `Szakaszrend.test_gk10_szakaszszam_es_horgony_a_modellbol` — `FAIL: test_gk10_szakaszszam_es_horgony_a_modellbol`
  - forrássor: `self.assertIn(elem, uj)`
  - üzenet: `AssertionError: '- [6. LXX-fordítói döntések](#6-lxx-fordítói-döntések)' not found in ['<!-- GENERÁLT: general.py --cel lexikon | rések: motivumok/HAMART-001.md -->', '', '# 📖 A bűn következményeinek gyűrűzése — átok, föld és romlás', '', '**A motívum.** A bűn következménye az 1Mózes 3–9. fejezetébe`
- **teszt_eleje.py** `Szakaszrend.test_jelmagyarazat_szakaszszamai_a_szakaszrendbol` — `FAIL: test_jelmagyarazat_szakaszszamai_a_szakaszrendbol`
  - forrássor: `self.assertIn('**A szótári pontok** (%d. Szótári háttér)' % s4, szoveg)`
  - üzenet: `AssertionError: '**A szótári pontok** (4. Szótári háttér)' not found in "## Jelmagyarázat és rövidítések\n\n<!-- GENERÁLT-KEZDET: general.py --cel lexikon#HAMART-001#jelmagyarazat | forrás:  | licenc: minden jog fenntartva | ts=2026-11-13 -->\n\nA szócikkben használt rövidítések, jelek és forrásneve`
- **teszt_elofordulas.py** `Szerkezet.test_hn16_a_tematikus_hely_sajat_szava_adatbol_jon` — `FAIL: test_hn16_a_tematikus_hely_sajat_szava_adatbol_jon`
  - forrássor: `self.assertEqual(cellak[2], 'tematikus hely: a lánc szava nélkül')`
  - üzenet: `AssertionError: 'Tematikus kapcsolat: a motívum jellegzetes szava nélkül.' != 'tematikus hely: a lánc szava nélkül'`
- **teszt_kapcsolatok.py** `Megjelenites.test_a_kovetkeztetes_agai` — `FAIL: test_a_kovetkeztetes_agai`
  - forrássor: `self.assertIn(vart, szoveg(MD.olvasoi(n, dataclasses.replace(m, **valtozas))), valtozas)`
  - üzenet: `AssertionError: 'beteljesedésbe tartó láncot' not found in '56 kapcsolat 42 helyet köt össze: 43 párhuzam, 7 kontraszt, 6 variáns; 26 magas, 30 közepes bizonyosságú. **Következtetés:** a motívum helyei az ószövetségi ígérettől az újszövetségi beteljesedésig vezetnek, és a kapcsolatok többsége közepe`
- **teszt_kapcsolatok.py** `Megjelenites.test_ures_ag_sablonjai` — `FAIL: test_ures_ag_sablonjai`
  - forrássor: `self.assertIn('még nincs ilyen', szoveg(MD.olvasoi(n, dataclasses.replace(modell('HAMART-001'), n=0))))`
  - üzenet: `AssertionError: 'még nincs ilyen' not found in 'A motívum igehelyei közötti kapcsolatot ez a szócikk nem mutat be.'`
- **teszt_kapuk.py** `Leltar.test_gk_a11_a14_a15_b5_b8` — `FAIL: test_gk_a11_a14_a15_b5_b8`
  - forrássor: `self.assertRegex(szoveg, r'Sablon-megfelelőség \| v\d+ \|', 'A15 %s' % azonosito)`
  - üzenet: `AssertionError: Regex didn't match: 'Sablon-megfelelőség \\| v\\d+ \\|' not found in '\n\n# 📖 A bűn következményeinek gyűrűzése — átok, föld és romlás\n\n**A motívum.** A bűn következménye az 1Mózes 3–9. fejezetében nem marad az elkövetőnél: a kígyótól és az első emberpártól Kainon és Lámeken át az `
- **teszt_kartya.py** `Arnyekmondat.test_a_jelolesek_belso_alakja` — `FAIL: test_a_jelolesek_belso_alakja`
  - forrássor: `self.assertEqual(K.FEJ_KERET, s('s4.p2.app.fej.eleje'))`
  - üzenet: `AssertionError: '**A szócikk feje (nyelvi háttér).** ' != '**A szócikk nyelvi bevezetője.** '`
- **teszt_kartya.py** `Arnyekmondat.test_az_apparatus_keretei` — `FAIL: test_az_apparatus_keretei`
  - forrássor: `self.assertEqual(k[0].kesz, s('s4.p2.app.fejcim%s.eleje' % ar, szam=7))`
  - üzenet: `AssertionError: '**BDB 7. szócikk · ' != '**A BDB-szótár 7. szócikke · '`
- **teszt_kartya.py** `AtvettTetelek.test_gk_a10_nincs_csupasz_zarojeles_strong_szam` — `FAIL: test_gk_a10_nincs_csupasz_zarojeles_strong_szam`
  - forrássor: `self.assertEqual(re.findall(r'\(\s*[HG]\d{4}[a-z]?\s*\)', szoveg), [], azonosito)`
  - üzenet: `AssertionError: Lists differ: ['(H0127)', '(H0779)', '(H2403)', '(H2555)[41 chars]43)'] != []`
- **teszt_kartya.py** `AtvettTetelek.test_gk_a12_nem_letezo_karoli_vers_jellel_link_nelkul` — `FAIL: test_gk_a12_nem_letezo_karoli_vers_jellel_link_nelkul`
  - forrássor: `self.assertTrue(szoveg[h:h + len(jel) + 1].lstrip().startswith(jel), vers)`
  - üzenet: `AssertionError: False is not true : 1Sám 3:26`
- **teszt_kartya.py** `ElavultThayer.test_a_jel_a_lapmodellben_es_a_lapon` — `FAIL: test_a_jel_a_lapmodellben_es_a_lapon`
  - forrássor: `self.assertEqual(sor.szoveg, 'régi szöveg *(a fordítás felülvizsgálat alatt)*')`
  - üzenet: `AssertionError: 'régi szöveg *(a magyar fordítás ellenőrzésre szorul)*' != 'régi szöveg *(a fordítás felülvizsgálat alatt)*'`
- **teszt_kartya.py** `ElavultThayer.test_a_thayer_fa_az_elavult_sor_regi_szoveget_adja_jelolve` — `FAIL: test_a_thayer_fa_az_elavult_sor_regi_szoveget_adja_jelolve`
  - forrássor: `self.assertIn('sz9', sz['elavult'])`
  - üzenet: `AssertionError: 'sz9' not found in frozenset()`
- **teszt_kizart.py** `Lap.test_a_kereszthivatkozasos_tabla_egyszer_all` — `FAIL: test_a_kereszthivatkozasos_tabla_egyszer_all`
  - forrássor: `self.assertEqual(len(hivatkozo), 1, azonosito)`
  - üzenet: `AssertionError: 0 != 1 : HAMART-001`
- **teszt_kolofon.py** `Istentiszt.test_a_lap_elkeszul` — `FAIL: test_a_lap_elkeszul`
  - forrássor: `self.assertIn('| Negatív kritérium | A lap elején áll', self.lap)`
  - üzenet: `AssertionError: '| Negatív kritérium | A lap elején áll' not found in '## Kolofon\n\n<!-- GENERÁLT-KEZDET: general.py --cel lexikon#ISTENTISZT-001#kolofon | forrás:  | licenc: minden jog fenntartva | ts=2026-11-13 -->\n\nA motívum azonosítója, kiadási állapota és felhasznált forrásai.<!-- olvasói --`
- **teszt_kolofon.py** `Jovahagyas.test_gk27_munka_modban_a_korabbi_valtozat` — `FAIL: test_gk27_munka_modban_a_korabbi_valtozat`
  - forrássor: `self.assertIn('; a szerző a lap korábbi változatát hagyta jóvá (%s). A többi szakasz' % datum, self.lap)`
  - üzenet: `AssertionError: '; a szerző a lap korábbi változatát hagyta jóvá (2026.11.12). A többi szakasz' not found in '## Kolofon\n\n<!-- GENERÁLT-KEZDET: general.py --cel lexikon#HAMART-001#kolofon | forrás:  | licenc: minden jog fenntartva | ts=2026-11-13 -->\n\nA motívum azonosítója, kiadási állapota és f`
- **teszt_kolofon.py** `Jovahagyas.test_kiadasi_adatok` — `FAIL: test_kiadasi_adatok`
  - forrássor: `self.assertIn('vetette el (%s) |' % vart, self.lap)`
  - üzenet: `AssertionError: 'vetette el (2026.11.11–30) |' not found in '## Kolofon\n\n<!-- GENERÁLT-KEZDET: general.py --cel lexikon#HAMART-001#kolofon | forrás:  | licenc: minden jog fenntartva | ts=2026-11-13 -->\n\nA motívum azonosítója, kiadási állapota és felhasznált forrásai.<!-- olvasói -->\n\n*Ez a rés`
- **teszt_kolofon.py** `Kriterium.test_ism_a_kolofon_nem_ismetli_a_kriteriumot` — `FAIL: test_ism_a_kolofon_nem_ismetli_a_kriteriumot`
  - forrássor: `self.assertIn('| Negatív kritérium | A lap elején áll ([Mi tartozik ide, és mi nem](#mi-tartozik-ide)). |',`
  - üzenet: `AssertionError: '| Negatív kritérium | A lap elején áll ([Mi tartozik ide, és mi nem](#mi-tartozik-ide)). |' not found in '## Kolofon\n\n<!-- GENERÁLT-KEZDET: general.py --cel lexikon#HAMART-001#kolofon | forrás:  | licenc: minden jog fenntartva | ts=2026-11-13 -->\n\nA motívum azonosítója, kiadási `
- **teszt_lxx.py** `ALapon.test_az_istentisztelet_lap_otodik_szakasza` — `FAIL: test_az_istentisztelet_lap_otodik_szakasza`
  - forrássor: `self.assertIn('| Zsolt 116:17 | Zsolt(LXX) 115:8 | אֶקְרָֽא (ekrá) | nincs megfelelő a görögben (LXX-minusz) '`
  - üzenet: `AssertionError: '| Zsolt 116:17 | Zsolt(LXX) 115:8 | אֶקְרָֽא (ekrá) | nincs megfelelő a görögben (LXX-minusz) | LXX-minusz |' not found in ['<!-- GENERÁLT: general.py --cel lexikon | rések: motivumok/ISTENTISZT-001.md;motivumlog/lexikon_pilot/ISTENTISZT-001_TUDOMANYOS.md -->', '', '# 📖 Segítségül h`
- **teszt_regresszio.py** `Szamlalok.test_mindket_lapon_egyeznek` — `FAIL: test_mindket_lapon_egyeznek`
  - forrássor: `self.assertIn(nev, meglevo, azonosito)`
  - üzenet: `AssertionError: 'megvizsgált versek (1.)' not found in {'előfordulás-sorok (2. szakasz)', 'az igehelyek halmaza egyezik (2. szakasz)', 'ószövetségi versek (5.)'} : HAMART-001`
- **teszt_resek.py** `Szakirodalom.test_a_vitatott_pont_bekezdese_utan` — `FAIL: test_a_vitatott_pont_bekezdese_utan`
  - forrássor: `self.assertTrue(any(s.endswith('(Keresve: OpenAlex, Crossref, 2026-11-11.)') for s in sorok))`
  - üzenet: `AssertionError: False is not true`
- **teszt_s9_hatastortenet.py** `Mondatok.test_egyesites_agai` — `FAIL: test_egyesites_agai`
  - forrássor: `self.assertEqual(szoveg(MD._mondat(n, m)), mondat)`
  - üzenet: `AssertionError: 'A Ta[66 chars]adja vissza; az összevetett verseken kívül ez itt nem mérhető.' != 'A Ta[66 chars]adja vissza; a láncon kívül nem mérhető.'`
- **teszt_s9_hatastortenet.py** `Mondatok.test_lxx_mondat_agai` — `FAIL: test_lxx_mondat_agai`
  - forrássor: `self.assertEqual(szoveg(MD._mondat(n, m)), 'LXX: 2 versben más szó; egy versben nincs megfelelő szó; 3 '`
  - üzenet: `AssertionError: 'Septuaginta: 2 versben más szó; egy versb[57 chars]dat.' != 'LXX: 2 versben más szó; egy versben nincs[45 chars]dat.'`
- **teszt_s9_hatastortenet.py** `Regresszio.test_a_hamart_kilencedik_szakasza_bajtra_a_mai_lap` — `FAIL: test_a_hamart_kilencedik_szakasza_bajtra_a_mai_lap`
  - forrássor: `self.assertEqual(uj, [uj_hn03 if s == regi_hn03 else s for s in ref[eleje:vege]])`
  - üzenet: `AssertionError: Lists differ: ['## [53 chars], 'A legkorábbi fordítók és értelmezők szóvála[11310 chars], ''] != ['## [53 chars], 'A szakasz azt mutatja, hogyan olvasták a mo[11406 chars], '']`
- **teszt_s9_hatastortenet.py** `Szopar.test_a_szakasz_szovege` — `FAIL: test_a_szakasz_szovege`
  - forrássor: `self.assertTrue(tabla.endswith('| LXX: egy versben nincs megfelelő szó. |'))`
  - üzenet: `AssertionError: False is not true`
- **teszt_szotari_karoli.py** `ALapon.test_a_szamok_osszeadodnak` — `FAIL: test_a_szamok_osszeadodnak`
  - forrássor: `self.assertIn('— %d vers, könyvenként' % osszeg, '\n'.join(sorok14), azonosito)`
  - üzenet: `AssertionError: '— 2310 vers, könyvenként' not found in '#### 4.14. Rejtett / hamis párhuzam\n\nA rejtett és a hamis párhuzam a Károli állandó magyar kulcsszavával mérhető: azzal a magyar szóval, amely a szó motívumhelyeinek legalább felében ugyanabban a szótári alakban áll (legalább 3 helyen álló s`
- **teszt_szotari_nave.py** `ALapon.test_az_angol_nev_csak_ramutatasra_latszik` — `FAIL: test_az_angol_nev_csak_ramutatasra_latszik`
  - forrássor: `self.assertIn('- **<span title="CURSE">átok</span>** — 7 motívumvers / 51 témavers (13,7%): ', sorok[6])`
  - üzenet: `AssertionError: '- **<span title="CURSE">átok</span>** — 7 motívumvers / 51 témavers (13,7%): ' not found in '- **<span title="CURSE">átok</span>** — a motívum 7 verse a téma 51 verse közül (13,7%): 1Móz 3:14, 1Móz 3:16, 1Móz 3:17, 1Móz 3:18, 1Móz 3:19, 1Móz 4:12, 1Móz 4:14'`
