# F241-D20 `pontcim` — az olvasói mérce eltérése (a #1251 teljes kapujának figyelmeztetése, 2026-12-14)

**Mért lelet: a mérce-eltérés 8/18 oldalon áll, és bájtra ugyanígy a main kódján is (230/230 azonos `MÉRCE-ELTÉRÉS` sor); a #1251 egyetlen eltérést sem okoz.** A mérce (`eszkozok/olvaso_szerver/merce/`) utolsó frissítése 28f4066be (2026-11-23, F231.23); az eltérések az azóta beolvadt PR-ok változásai (BDB-tagolás, arab írás, apparátus, Károli-versszámozás, Thayer-fordítás, szemantikus domén, LXX). A mérce frissítése (`teszt_olvasoi_merce.py --merce-frissit`) a szerkesztő jóváhagyásához kötött; nem futott.

*scope=az olvasói mérce 18 oldala | forras=`PARDES_DB=C:/Users/bases/Desktop/Bible-Study/pardes.db python eszkozok/olvaso_szerver/teszt_olvasoi_merce.py` (csak olvasó DB-kapcsolat) az origin/main (ideiglenes munkafa, 26a3… utáni main) és a claude/f241-pontcim-javit (bfaf5c9a7) kódján, ugyanazon a DB-n; a két kimenet `MÉRCE`-sorainak `diff`-je üres | ts=2026-12-14*

A pontcím-változástáblában (`naplok/F241_pontcim_lapi_valtozasok.tsv`) a 8 oldal Strongjai közül csak a H0251 -/3/- egység áll („átvitt értelemben a hasonlóságról” → üres, javulás); ez a sor a mérce kivágatában nem jelenik meg.

| Oldal | Régi (mérce) → új (mai lap) | Besorolás |
|---|---|---|
| /szo/H3615 (127 sor) | A Qal törzs tagolatlan („a gépi tagolás ennél a törzsnél nem ad jelentéspontokat”) → tagolt jelentések rendje (Qal 1 a–d, 2 a–c; Pi'el, Pu'al), hivatkozásszámmal, angol eredetivel, szakaszonkénti apparátussal | javulás |
| /szo/H0251 (4 sor) | „arab (status constructus …)”, „etióp asszír” → „arab […] (…)”, „etióp […] asszír”: a kiesett arab/etióp írás helye jelölve | javulás (a hiány kifejezett jelölése) |
| /szo/H7837 (4 sor) | a két sor a kivágatban azonos szövegű; láthatatlan jel (irányjel/LRM) változott | semleges |
| /szo/H2398 (13 sor) | az arab szó visszakerült („arab خَطِىَٔ helytelenül cselekszik”); új apparátus-sorok (Károli-versszámozás: Préd 9:2 = Károli 9:4, 3Móz 6:19 = 6:26, Jób 41:17 = 41:25; „húzd ki Co”); szemantikus domén magyar neve („Move” → „Mozgás Move”) | javulás |
| /szo/G0264 (26 sor) | Thayer: „Magyar fordítás nincs · az angol eredeti áll” → gépi magyar fordítás; a jelentéscímkék: „absolutely” → „önállóan”, „ἁμαρτάνειν ἁμαρτίαν to commit a sin” → „a szótár csak párhuzamot közöl”, „future ἁμαρτήσω” → „tulajdonképpen” | vegyes: a fordítás javulás; a „tulajdonképpen” címke a „jövő idő ἁμαρτήσω” alakjegyzék helyén nem jelentés (romlás-gyanú, a Thayer-címke oka, nem a pontcímé) |
| /szo/G3056 (30 sor) | „Alapjelentés word” → „szó”; Strong-sor „word” → „szó word”; „I 2.b of the sayings of God” → „Isten mondásairól”; „I 2.c what is declared …” → „amit kijelentenek, gondolat, kijelentés, aforizma”; a TBESG, translationWords sorok magyar glosszával | javulás |
| /szo/G2671 (2 sor) | „3. átkozott; elátkozott” → „3. átkozott dolog; ami átok alatt áll … az, amit megátkoztak” (szemantikus domén leírása) | semleges |
| /1Moz/1/5 (2 sor) | a H0259 két szemantikus domén-sorának (Quantity, Frequency) sorrendje felcserélődött | semleges |

**Javaslat a szerkesztőnek:** a mérce frissítése a main-en, külön, nem a #1251-ben (az eltérés nem a #1251-é). A G0264 „tulajdonképpen” címkéje külön lelet (Thayer-címke, egy alakjegyzék-szakasz glosszája), a Thayer-glossza okához.
