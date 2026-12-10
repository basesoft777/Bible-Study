# A 241-es generátor tervező gazda 9 állapota (VPS, 2026-12-10)

*A tervező gazda 9 (claude-opus-5-5, high, VPS) jegyzete. Indult 2026-12-10 07:32-kor az integrátor (local_4ac5f7b6) briefjével: a D19 zárása új javítás nélkül, egy teljes kapuval és egy PR-ral. Önálló jegyzet.*

## Zárás (2026-12-10; ezt olvasd elsőként)

**Bent van:** a #1173 a main-en (merge d8e63dd0). Tartalma:
- a D19 okcsoportjai (F286: 162 → 78 élő hely, valójában 67; helyszám T/H/I 16/45/12 → 15/26/6);
- a GK-31 futásidő-javítás;
- az F251 tesztjei az új viselkedéshez;
- a HAMART-001 befagyasztása a javító kiadásig (`adat/lap_befagyasztas.tsv`);
- az E49: a 334 javítósor 10 okhoz kötve, számlálóval (`eszkozok/folt_szamlalo.py`, `adat/hibaokok.tsv`; 9 ok nyitott, 1 kész).

A K37 visszavonva: az 5Móz 28:18 a HAMART-001-ben marad.

**Megállás:** a heti keret elfogyott; a szerkesztő: „új kör ne induljon”. A D20 nem kezdődött el.

**A D20 kezdőpontja:**
- a MiniMax okszámlálója (`eszkozok/hibaok_szamlalo.py`) a helyi gépen, a `claude/f241-d20-okszamlalo` ágon áll: átnézetlen, nincs pusholva;
- az okok és az előtte-értékek: `adat/hibaokok.tsv`;
- nyitott kérdés: a B18 ugyanaz-e, mint az L7, ill. a #998 maradéka (`naplok/BDB_KIADVANY_ALLAPOT.md`, `eszkozok/nyersjel_meres.py`).

**Futó háttérfolyamat, gépsor-jegy:** nincs.

## Állapot (2026-12-10 este; ezt olvasd elsőként)

**A K37 visszavonva** (9bb31930; a szerkesztő: „akkor mégis kell, nem adtad ezt a magyarázatot a kérdésnél”). Az 5Móz 28:18 a HAMART-001-ben marad; a K37 döntés-helyőrzője törölve, a 15 teszt a K37 előtti számokra visszaállítva (a 11 érintett modul: 231/0/0). Gyors próba (`~/.pardes/g9/p2`): F286 162 → 78 (valójában 67), helyszám T/H/I 15/26/6, BUKÁS 3/6/7. A PR-törzsből a K37-rész kikerült. Futó háttérfolyamat és gépsor-jegy nincs. Következő: az integrátor merge-e a zöld CI után.

## Állapot (2026-12-10 délután; ezt olvasd elsőként)

**PR #1173** (https://github.com/basesoft777/Bible-Study/pull/1173), ág `claude/f241-okonkent`. Kiadott lapot nem változtat: a HAMART-001 a javító kiadásig be van fagyasztva (`adat/lap_befagyasztas.tsv`).

**Kész:**
- a D19 okcsoportjai, a K37 és a 15 teszt a K37 számaihoz (később visszavonva);
- a main behúzása (ab3fcf97: `bdb_szakasz_hu.tsv` újragenerálva, a B19 fejléc-hash);
- E49 (ea8980de, 6eabca0e): a 334 új javítósor 10 okhoz kötve, számlálóval (`eszkozok/folt_szamlalo.py`). A 334 mind a D19 saját sora, a main-en egy sem állt. A `folt_kapu.py` és a `--futtat` is RENDBEN.

**Kapu:** a második teljes kapu (013d6d74) és a részleges kapu (93f97bbc) után minden lépés zöld, az F232 környezeti bukásán kívül (`teszt_tetelmerce` #22, a main-en is bukik). A #1173 törzse frissítve (E49-szakasz). Napló: `~/.pardes/g9/kapu4.log`, `kapu5.log`.

**Következő lépés:** az integrátor nézése és a merge (DT1127). A D20 számlálóváza a MiniMaxé; a gazda 9 a jelére folytat.

**Futó háttérfolyamat, gépsor-jegy:** nincs.

**A B18 és a #998 viszonya:** még nem vizsgáltam; a D20-ban, a `naplok/BDB_KIADVANY_ALLAPOT.md` és a #998 mérői alapján.

## Az irány (2026-12-10 délelőtt, az integrátor local_4ac5f7b6, majd local_9b379ab5)

A D20 és a K37 szerint dolgozom tovább ezen az ágon:
- a K37 kész (b970617a és a778bd92: az 5Móz 28:18 kikerült; később visszavonva, 9bb31930);
- ezután okonként gépi számláló a teljes adaton és minden generált lapon, javítás az okon, és a teljes kapu meg a PR csak a végén.

### Becslés a PR-ig (az integrátor kérdésére): 9–12 session-óra

(1) A D20-as számláló még nem futott. Az okonkénti számlálók váza (`eszkozok/hibaok_szamlalo.py`, okonként egy függvény, teljes tábla + minden generált lap) kb. 1,5 session-óra múlva lesz kész az első darabszámokkal.

(2) A 0-ig, okonként:
- SECE homonim alsor (H:1200): 1–1,5 óra;
- nyers BDB-/Thayer-rövidítések (B18, a DT445 nélkül): 2–3 óra;
- jelentés nélküli pontcím (B17): 1 óra;
- az éjszakai foltok okká bővítése (7 Thayer B78-sor, κατάρα SECE, 3 kézi B78): 1,5–2 óra;
- a sablonmondatok S2–S4 okonként: 1,5–2 óra;
- próza és indoklás S2–S4: ez nem gépi ok, csak egy kézből, kb. 1 óra;
- a teljes kapu és a PR: 1,5 óra.

(3) Bizonytalan:
- hány előfordulást talál a rövidítés-számláló a teljes BDB-/Thayer-szövegen (lehet több ezer; akkor kivétellista vagy a konverzió javítása kell);
- a gép sora (lapgen-futás egyszerre csak egy);
- a kontextusom: kb. 230 ezer token, a 600 ezres határig egy átadással számolok.

Külső modellre (Batch/OpenRouter) csak az okba sorolásnál lenne értelme; ha kell, száraz futást készítek.

## Ami elkészült (az ágon, pusholva)

- **7e20e064, az F251 négy bukása:** a tesztek a szándékosan megváltoztatott viselkedéshez igazodnak („F241 D19: …”): f270_c C1 (24 → 22, HF95), f270_c C3 (I:1050), f270_f (K10 `szo_soron`), f278_d (I:1427), f280_g1 ×3 (I:1423).
- **7e20e064, valódi visszaesés javítva:** a GK-31 (egy lap ≤ 60 s) az ágon bukott. A HAMART generálása 114 s volt, a main-en a két lap együtt 94 s. Az ok: a K10-es `_Forrasok.szo_soron` minden hívásra újraépítette a B07-et (1159 × 0,19 s). Most a B07 egyszer épül, és a kimenet nem változik.
- **b52dcda6, elírás az 5. okcsoportban:** „A„megtelt erőszakkal”” → „A „megtelt erőszakkal”” (`adat/kapcsolatok.tsv`, 2 sor). A kiadott lap őre mutatta meg.
- **A kapu maradéka:**
  - E1, E38, E39: mindhárom hibája a ki nem írt kiadott HAMART-lapból jön. A frissen generált lappal eldobható munkafában mindhárom zöld: E1 SÉRTÉS 0, E38 145/145, E39 0. Ezek a C5-ös javító kiadással oldódnak meg, a szerkesztő nézésével.
  - Bekötés-összevetés: `PARDES_DB=~/pardes/pardes.db`-vel 0 HIBA.
  - F232: a venv Pythonnal fut. Egy bukás maradt (`teszt_tetelmerce` #22), ez a main-en is ugyanígy bukik a 12-03-i adatbázissal: környezeti ok.
- **Mérés** (gyors próba `~/.pardes/g9/p1`, b52dcda6-állapot):
  - F286 idézetmérő: 162 → **78 élő** (T/H/I 15/46/17).
  - Valódi élő: **67**. A mérő 13 javított helyet élőnek lát, és 2 helyet eltűntnek, holott élnek: #107 H:3172, ahol csak a dátum lépett; #137 I:555, ahol a héber minta ma is szétesett.
  - `lapgen_helyszam`: T/H/I 16/45/12 → 15/26/6. A tábla az `adat/lapgen_helyszam.tsv`-ben frissítve.
  - BUKÁS T/H/I: 3/6/7, változatlan.
- **Eltűnt helyek okcsoportonként (84):** K36 1, (1) 7, (2) 18, (3) 6, (4) 10, (5) 23, (6) 2 (#95, #201), (8) 9, (9) 6, besorolás nélkül 2 (a fenti látszólagos #107 és #137).
- **A kiadott lap változó sorai:** `naplok/F241_D19_kiadott_lap_valtozasai.md`. Csak a HAMART-001 változik: TUD 54 sor (ebből 19 csak dátum), KIZ 3 sor. Az ISTENTISZT-001 be van fagyasztva.

## Hátra (bármelyik út)

- Teljes kapu (`push_elott.py --teljes`, venv Python, `PARDES_DB=~/pardes/pardes.db`).
- A main 8 új commitjának behúzása.
- A PR-törzs kitöltése a `naplok/F241_D19_PR_torzs_vazlat.md`-ből.
