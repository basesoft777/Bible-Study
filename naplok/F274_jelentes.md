# F274 — a B38 négy elavult rokon nyelvi sora a BDB írott alakjával (F241-K12): jelentés

**A szerkesztő szava:** „Igen, indítsd” — a mért eredmény: a B38 öt elavult sora (ISTENTISZT H7121 arab és arámi; HAMART H2554 arab, H6087 etióp és arab) helyett hat írott alakos sor áll (a H7121 arab két BDB-tétele két sorban), két kézzel (kinyerő claude-opus-5-5, ellenőr claude-sonnet-5-5, mind „jo”), a B38 többi 279 sora bájtra azonos; a lapon a 4.8 rokon nyelvi tábla öt sora írott alakkal és kiejtéssel áll, a H7121 arámi „romlott” megjegyzése megszűnt; a visszaesés-kapu mindhárom lapon RENDBEN. Nyitott: a független ellenőr 1. eltérése (E28: a kiadott HAMART-lap változna új kiadási sor nélkül) — az integrátor döntése; a #22 VPS-illesztése (N-F274a, az F245 fájlja).

*FELADATOK #274 · brief: `F274_B38IRAS_BRIEF.md` · ág: `claude/f274-b38-iras` · gép: VPS · modell: a gazda claude-opus-5-5 (a brief `modell: opus`: egyezik); az átnéző és a végrehajtók claude-sonnet-5-5; a független ellenőr claude-fable-5-2 · a befogadás és a végrehajtás ugyanebben a sessionben: egyszeri kivétel a `/befogad` „külön session” szabálya alól (az integrátor, local_98e56ad9, 2026-12-07) · munkaidő: kb. 12:10–13:25 (a befogadástól a jelentésig, a commit-időbélyegek és a futások szerint) · proveniencia: `scope=B38 (adat/visszhang_megfelelok.tsv), ISTENTISZT-001, HAMART-001 | forras=BDB_teljes_unabridged.tsv, BDB_rokon_irasok.tsv (B24), lapgen_gyors_proba.py --osszevet ~/.pardes/f270/uj5 | ts=2026-12-07`*

## A mérés

| sor | régi | új (alak · kiejtés) | forrás |
|---|---|---|---|
| ISTENTISZT H7121 arab | alak nélkül, „írás nélkül adja” | قَرَأَ · kara'a (hangosan olvas, recitál) — és külön sor: القُرْآنُ · al-kurán (a Korán) | BDB_teljes és B24 (BDB08931); az القُرْآنُ csak a B24-ben (a BDB_teljes-ben romlott átírás) |
| ISTENTISZT H7121 arámi | alak nélkül, „romlott” | קְרָא · kerá | B24 (Sefaria); a BDB_teljes szócikkében ma is „קְלרא” |
| HAMART H2554 arab | alak nélkül | حَمِسَ · hamisza | BDB_teljes és B24 (BDB03196) |
| HAMART H6087 etióp | alak nélkül | ዐጸበ · aszaba | BDB_teljes és B24 (BDB07514, I. szócikk) |
| HAMART H6087 arab | alak nélkül | غَضِبَ · gadiba („dubious”) | BDB_teljes és B24 (BDB07514); a BDB07521 عَضَبَ-ja nem ide tartozik |

- **Összevetés:** `megfelelo_kinyer.py beolvas`: 284 → 285 sor; a régi öt sor törlése szkripttel, soronként összevetve (csak a célsorok), a diff 6+/5−; `ellenoriz`: 0 hiba.
- **A lapon** (`~/.pardes/f274/uj2`): ISTENTISZT `| קָרָא (kárá) — … | arámi קְרָא (kerá) | hív, stb. | — |`, `| … | arab القُرْآنُ (al-kurán) · قَرَأَ (kara'a) | a Korán; hangosan olvas, recitál (a Korán) | — |`; HAMART `arab حَمِسَ (hamisza)`, `etióp ዐጸበ (aszaba)`, `arab غَضِبَ (gadiba) … BDB szerint bizonytalan vagy ritka`. Az `IRAS_NELKUL` kapu 0. Visszaesés-kapu: TEREMT RENDBEN · HAMART RENDBEN (az elfogadott növekedésen túl: 1) · ISTENTISZT RENDBEN.
- **A H7121 arab sor kettébontása:** az első gyors próbán a lap „arab قَرَأَ (kara'a) · القُرْآنُ (kara'a)” alakot írt: a generátor a nem héber írású alakokhoz a kiejtésmező első tagját adja (N-F274b). A BDB két tételt mond, ezért két sor (F274.4).

## Utómunkák

- `adat/lapgen_sablonok.tsv` `s4.p7.csalad.gorog`: a `dontes` mező „szerkesztői döntés (az integrátor, 2026-12-07; F241-K9 2.)” (F274.1).
- `adat/ismert_helyi_bukasok.tsv`: új `teszt_sebesseg.py` sor, VPS-feltétellel, `megmert` 2026-12-07 main@bbb78f91; a minta a két mért útvonalra szűkítve; a `minosit` a valódi kimeneten: `ismert` (F274.3, F274.5).
- **Nem teljesült:** a tételmérce #22 a VPS-en nem minősül ismert helyi bukásnak. Nem a minta vagy a feltétel hibája: a `*` sort a `minosit` csak azonosítatlan bukásnál nézi, a nevesített sor a `setattr`-os teszt miatt nem írható; a javítás az `eszkozok/ismert_helyi_kapu.py`-ban van, amelyet a futó F245 ír. Nyitott tétel: N-F274a.

## A független ellenőrzés (DT919; claude-fable-5-2): `ELTÉRÉS: 4 tétel`

| # | eltérés | besorolás | állapot |
|---|---|---|---|
| 1 | E28: a kiadott `lexikon/HAMART-001_TUDOMANYOS.md` tartalma változna új `adat/kiadasok.tsv`- vagy `adat/lap_javitasok.tsv`-sor nélkül (a 4.8 három sora) | az integrátor döntése (lapkiadás / lap-javítás) | **vár** |
| 2 | a #22 a VPS-en nem minősül ismertnek | a jelentés kimondja, nyitott tétel az F245 felé | N-F274a |
| 3 | a sebesség-sor mintája túl tág (az SQL-szám bukását is elfedné) | javítva: a minta a két útvonalra, a vakfolt az `ok` mezőben | F274.5 |
| 4 | a H7121 arámi megjegyzése jelöletlen értelmezés („ugyanennek az arámi szónak a szír írása”) | javítva: „a BDB az arámi alatt szír betűs alakot is ad (ܩܪܳܐ)” | F274.5 |

Az ellenőr megjegyzései (nem tétel): a H7121 arab jelentése a régi sorból öröklött; a lap az összevont arab sorban a főnevet teszi az ige elé (a tábla sorrendje az alak szerinti).

## Kérdés az integrátornak (F241-K13)

A független ellenőr 1. eltérése: a PR-on az E28 a kiadott HAMART-001 lapot védi, és a 4.8 három sora (H2554 arab, H6087 etióp és arab) a B38-javítás miatt változna. Mi legyen: `/lap-javit HAMART-001` sor a három helyre (az `adat/lap_javitasok.tsv`-be), új kiadás, vagy a lap a következő kiadásig változatlan marad (és az E28 hogyan megy át)? Az ISTENTISZT-001 befagyasztott, ott az E28 nem mér.

## Talált hibák

- N-F274a, N-F274b (fent).
- A korábbi F270-sorok (HF40 maradéka, H8034 Strong-fenntartás, `egyezik()` igekötő) változatlanul a következő generátoros kör bemenete.

## F241-K13 válasza és a lapjavítás állapota (2026-12-07)

- **A válasz** (az integrátor, local_98e56ad9; a szerkesztő: „Igen, lapjavításként”): a HAMART-001 4.8 három sora lapjavításként, ebben a PR-ban; három sor az `adat/lap_javitasok.tsv`-be (F274.7, kész); a kiadott lap a VPS Python 3.11-es futásából újragenerálódik; ha a három soron kívül más is változik, megállás és jelzés sorszámmal. · `valaszolt`
- **Az újragenerálás** (`python3.11 eszkozok/generalt_nezetek.py --ir --id HAMART-001`, a bfaef1dc fején; nem commitolva, visszaállítva): a három sor a várt alakban változik (2108–2120. sor; a H6087 két sora helyet cserél: arab, utána etióp). **Ezen kívül változik (látható):**
  - 3192. sor, Kolofon: `| Generálva | 2026-11-30 |` → `| Generálva | 2026-12-07 |`;
  - 3195. sor, Kolofon: `Szerkesztői átnézés és javítás | … (2026.11.11–30)` → `… (2026.11.11–2026.12.07)` (az új `lap_javitasok.tsv`-sorok dátumából);
  - `lexikon/HAMART-001_KIZARASOK.md`: `generálva: 2026-11-30` → `2026-12-07`.
  - **Láthatatlan:** 18 sorban csak a `<!-- … -->` proveniencia-hash (27, 53, 110, 221, 659, 993, 2207, 2241, 2317, 2353, 2418, 2721, 2725, 2956, 2960, 2972, 3097, 3165).
- **⛔ Megállás:** a K13 válasza szerint. Kérdés (F241-K14): a Kolofon két dátumsora és a KIZARASOK generálási dátuma ezzel a lapjavítással változhat-e, és a lap így commitolható-e?

## A push előtti kapu a lapjavítás után: F218 mérce hash-őr HIBA (2026-12-07)

- `push_elott.py --gyors` a 75391dab-n: egyetlen HIBA, `F218 mérce hash-őr (kiadas mód): a mérce bemenete megváltozott: B17 …, B18 …, B19 …, B56 …, B14 …, B04 adat/jeloltek.tsv; B48 adat/lap_javitasok.tsv; B01 …; B46 …; B16 …; B52 …; B55 …; B57 …; B21 …; B38 …; B39 …; B24 …; B22 …; B34 …; motivumlog/PaRDeS_motivumok.md; lexikon/HAMART-001_KIZARASOK.md; lexikon/HAMART-001_TUDOMANYOS.md; B65 …; B66 adat/lapgen_sablonok.tsv; B68 …; B76 …` (26 bemenet).
- **Ok:** az `adat/lap_javitasok.tsv` a hash-őr „kiadási jele” (`eszkozok/lapgen/hash_or_kapu.py` `KIADAS_JELEK`), ezért a kapu kiadási módban fut, és a `naplok/F218_referencia.tsv` minden sorát a mai fájlokkal veti össze. A referencia a main-en régóta elavult (a 26 bemenet zöme nem ennek az ágnak a változása); munka módban ez csak figyelmeztetés, ezért eddig nem állt meg semmi.
- **A javítás útja** (a modul docstringje szerint): a regresszió futtatása (`eszkozok/lapgen/regresszio.py`), és ha a lap bájtra egyezik, a hash-sorok frissítése külön commitban, okkal. Ez a K12 hatókörén túl van (a mérce egészét érinti).
- **A push nem ment** (a szabály: „A push ne menjen, amíg nincs 0 HIBA”); az ág helyben áll (75391dab + ez a commit).
- **Kérdés (F241-K14, kiegészítve):** (a) a Kolofon két dátumsora és a KIZARASOK generálási dátuma változhat-e a lapjavítással; (b) az F218-mérce referenciájának frissítése ebben a PR-ban menjen-e (regresszió + hash-sorok), vagy a lapjavítás kerüljön külön PR-ba a mérce frissítése után? · `valaszolt` (lent)

## F241-K14 válasza és a zárás (2026-12-07)

- **A válasz** (az integrátor, local_cbb18497): (1) a Kolofon „Generálva” dátuma, a „Szerkesztői átnézés és javítás … (2026.11.11–2026.12.07)” záró dátuma, a KIZARASOK generálási dátuma és a 18 hash-megjegyzés az újragenerálás velejárója, nem tartalmi változás; (2) az F218-mérce referenciája most nem frissül (az IRANY.md szerint a 218c végén egyszer), a rés a kapuban van: a `hash_or_kapu.py` a lapjavításnál a kapcsoló módját követi, az új kiadás feltétlen kiadási mód marad. · `valaszolt`
- **A kapu javítása** (F274.10, e787ee27; a kódot claude-sonnet-5-5 írta, a gazda nézte): `KIADAS_JELEK = ('adat/kiadasok.tsv',)`; az `adat/lap_javitasok.tsv` az őrt futtatja, a módot a `hash_or` kapcsoló adja. Teszt (`teszt_regresszio.py`): lapjavítás + `figyelmeztet` → 0; lapjavítás + `bukik` → HIBA; kiadás + `figyelmeztet` → HIBA; a `Regresszio` 32/32, a `HashOrKapu` 4/4. A valódi repón: `RENDBEN  F218 mérce hash-őr (munka mód): 187 sor egyezik, 24 eltér (figyelmeztetés)`.
- **A lap** (F274.11, 7cdf4493): `python3.11 eszkozok/generalt_nezetek.py --ir --id HAMART-001`; a diff a 4.8 három sora, a két Kolofon-dátum, a KIZARASOK dátuma és 18 hash-sor; más látható sor nem változott.

## A kapu kiegészítése, a tesztek, a teljes kapu (2026-12-07)

- **F274.13** (6605b72f; a kódot claude-sonnet-5-5 írta, a gazda nézte), az integrátor F241-K14-kiegészítése szerint: az `adat/kiadasok.tsv` csak új kiadás-kulccsal (id + kiadas, az alaphoz mérve, `--alap`, alapértelmezés `origin/main`) feltétlen kiadási jel; egy meglévő sor szövegének javítása vagy törlése a kapcsoló módját követi; olvashatatlan alapnál konzervatívan kiadási mód. A `push_elott.py` a saját alap-refjét adja át (egy sor; a futó F245 is írja ezt a fájlt: összefésüléskor ütközhet). `teszt_regresszio` 49/49 (a `HashOrKapu` 8/8).
- **F274.14** (3b33dcf2): a teljes kapu négy új lapgen-bukása (a HF41 három tesztje a `teszt_f270_d`-ben és a `teszt_szocikkek` `test_istentiszt_szopar_ut`-ja) a régi, alak nélküli B38-sorokra épült; a tesztek a szándékukkal az új adathoz igazodtak (a szabályt alak nélkülire állított másolat méri, mert az F274 óta a valódi B38-ban nincs ilyen sor). 42/42.
- **A teljes `push_elott.py`** egyszer, a végső fejen (3b33dcf2, 15:57–16:44): `RENDBEN  F251 lapgen-tesztsor: nincs új bukás (lapgen_teszt_kapu.py --futtat) [2001 mp]` · `0 HIBA: a push mehet.` Két korábbi teljes futásomat leállítottam, mert elavultak (a K13-, ill. a K14-kiegészítés commitjai előtt; D9).
