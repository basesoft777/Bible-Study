# F243 — a rendszer karcsúsítása: jelentés

**Mért lelet:** a `CLAUDE.md` 192 sor / 22 491 bájt → 96 sor / 11 991 bájt (−47%; ≈ 7 030 → 3 750 becsült token); a mindig betöltött `CLAUDE.md` + `IRANY.md` + `MEMORY.md` 42 959 → 32 459 bájt (a memória még változatlan, 10 867 bájt); 4 új kis kapu + méretkapu, 25 új teszt zöld.

*Végrehajtó: `claude-opus-5-5` (a kért modell: opus). Alap: `b016009f` (origin/main, 2026-11-30). Bemenet: a GPT-6 Sol tervezete (`karcs_diff_1`, adat), a Gemini 4 Hydrogen átnézése (`masodik_szem_2`, ellenőrzőlista), az integrátor három kötelező javítása.*

## 1. Mérés (a brief 2. szakasza)

| Mérés | Előtte | Utána |
|---|---|---|
| `CLAUDE.md` (LF, a git tárolta alak) | 192 sor · 22 491 bájt | 96 sor · 11 991 bájt (kapu: 12 600) |
| `IRANY.md` | 40 sor · 9 601 bájt | változatlan |
| `MEMORY.md` | 73 sor · 10 867 bájt | változatlan (⛔ az integrátornál, l. 6.) |
| mindig betöltött együtt | 42 959 bájt ≈ 13 420 token | 32 459 bájt ≈ 10 140 token |
| `MUNKAMENET.md` | 285 sor · 54 833 bájt | 63 935 bájt (+9,1 KB; a brief +4 KB-ot írt, l. 5.) |
| induló kontextus (becslés) | 91 647 token (mért, a brief szerint) | ≈ 88 400 token most; a memória rövidítése után ≈ 86 200 |

*A token bájt/3,2 becslés (`eszkozok/indulo_teher.py`), nem tokenizálóval mért. Az utána-értéket egy friss session első `usage` sora méri (a brief 2. szakasza); ez a merge után mérhető. Az integrátor a `teher_meres.py`-t nevezte meg: az a PR-ok könyvelési terhét méri, nem az induló kontextust, ezért a brief E pontjának `indulo_teher.py`-ja készült el.*

## 2. A régi szabálylista tételesen: hol áll most

M = marad · R = rövidül, a mag marad · H = hivatkozássá rövidül, a szöveg a célhelyen · K = kiesik (DT954) · T = törölve, kapuval.

| # | Régi szabály (régi szakasz) | Döntés | Hol áll most |
|---|---|---|---|
| 1 | a cél, „a kereszthivatkozás adat…” (bevezető) | M | `CLAUDE.md` bevezető |
| 2 | minden magyarul | M | bevezető + Munkamód 8. |
| 3 | a 96 KB-os archívum, a changelogok, az SzPA-join ne egyben | R | „Ezt olvasd, ezt ne” |
| 4 | feladat → megnyitandó fájl tábla | R | „Ezt olvasd” tábla (playbook, átalakítási terv is) |
| 5 | „hol áll egy szabály” térkép (F184) | H | `CSAPDAK.md` „Hol áll egy szabály” |
| 6 | rétegtábla, adat az irányadó, generált kézzel tilos | R | „Rétegek” |
| 7 | `# GENERÁLT:` fejlécű fájlt ne írd át | R | „Rétegek” |
| 8 | Átmenet (D34): a tábla a #11 lezárásáig | K | a feltétel teljesült (#11 `lezarva`); DONTESEK D34 |
| 9 | szóhasználat: tanulmány / motívumcikk (DT-F26a) | H | `MUNKAMENET.md` „Mire való, mire nem” |
| 10 | egyirányúság (DT28), migráció = szétválasztás | R | „Rétegek” |
| 11 | a feladatkövető a `lexikon/`-t nem tekinti motívumfájlnak | T | kapu: `feladatok.py` `MOTIVUM_IR_ELOTAGOK` (E18); szöveg: `BRIEF_SABLON.md` `munka`-szabály |
| 12 | értelmező próza egy kézben (K1), csomagmód | R | „Rétegek”; kapu: K4 (új) |
| 13 | a nyolc rés, 2b, tanitoi, alkalmazas | H | mag: „Rétegek”; részlet: `MUNKAMENET.md` C) „A rések mai állapota” |
| 14 | `generalt_proba/` nem törölhető, `--kimenet` a repón kívül | R | „Rétegek”; kapu: K3 (új) |
| 15–17 | a három szabály | M | „Három szabály”, szó szerint, 1–3. számozással |
| 18 | modell-ellenőrzés mag | R | „Modell-ellenőrzés” |
| 19 | modell-ellenőrzés szerepenként, `külső:<név>` | H | `MUNKAMENET.md` „Szereposztás”: „Modell-ellenőrzés szerepenként” |
| 20 | a hét lépés, determinisztikus, `gerinc_elem` | H | mag: „Kutatási menet”; részlet: `MUNKAMENET.md` B) „A kutatási menet sorrendje” |
| 21 | új ID: négy kérdés, fölérendelt fogalom, a kizárások rajzolják a határt | M | „Új motívum-ID kiosztása”; + a határ a szerkesztőé (DT938) |
| 22 | adat-tár: TAHOT, KJV/ASV, SDBH | H | mag: „Adat-tár”; részlet: `CSAPDAK.md` „Adatkorlátok” |
| 23 | nyers adat nem a fő szálba | M | „Adat-tár” |
| 24 | igehely-formátum, STEPBible-normalizálás | R | „Adat-tár”; a három dataset neve: `CSAPDAK.md` „Adatkorlátok” |
| 25 | shell: inline `bash -c` tilos | M | „Shell” |
| 26 | UTF-8 wrapper minden `eszkozok/*.py`-ban | M | „Shell”; kapu: K2 (új) |
| 27 | olvasó-szerver tesztjei csak `teszt_futtat.py`-val | M | „Shell” |
| 28 | TSV `split`/`join`, `csv` csak `QUOTE_NONE`+`quotechar=None`, sorösszevetés | M | „TSV-olvasás”; kapu: K1 (új) |
| 29 | munkaág `main` | R | „Git”: alapág `main`, munka `claude/<slug>` ágon, PR-rel (pontosítva) |
| 30 | commit: magyar, tétel-ID, `Co-Authored-By`, UTF-8 fájlból, tétel-szintű | M | „Git” |
| 31 | push csak kérésre | M | „Git” |
| 32 | fájlmozgatásnál a hivatkozás ugyanabban a commitban (E27) | M | „Git” |
| 33 | helyőrző, PR-onkénti döntés-/nyitott-fájl, számkiosztás | H | mag: „Git”; teljes: `BRIEF_SABLON.md` „Új döntés és nyitott tétel” |
| 34 | brief fejléce, a generált blokkot csak a main Action írja | M | „Git” |
| 35 | `/befogad`; jóváhagyás: IRANY-munka az integrátoré, új irány a felhasználóé (DT936) | H | mag: „Git”; teljes: `MUNKAMENET.md` „Futó és következő szálak” |
| 36 | `/kovetkezo`; egy session = egy feladat | M | „Git” |
| 37 | tartalmi döntésnél tétel a DONTESEK-be, majd megállás | H | `MUNKAMENET.md` „Futó és következő szálak”, „A4 és B5” |
| 38 | merge csak a felhasználótól vagy az integrátortól | M+ | „Git”, kiegészítve: rövid sávnál és C5-nél a szerkesztő nézése után |
| 39 | új brief neve `F<nn>_<NEV>_BRIEF.md` | M | „Git”; kapu: E18 |
| 40–49 | Munkamód 1–10 | R | „Munkamód” 1–10.; a 4. részlete: „Futó és következő szálak”, az 5.-é: „Talált hiba”, a 10.-é: „Lépéshatári átadás” (mind `MUNKAMENET.md`) |
| 50 | döntés az integrátoron át: felhatalmazás, a tartalmi kérdés köre, DT920, érvényesség, forrásnév, kivételek, DT938 | R | „Döntés az integrátoron át” (minden elem); a döntésfájl és az `alap:`: `MUNKAMENET.md` „Szereposztás” |
| 51 | szabályhiány: gépi kapu; mindig betöltött fájlba új szabály csak régi kivételével (DT944/DT952) | M | „Döntés az integrátoron át”, „Szabályhiány” |
| 52 | rövid design-menet (DT886) | H | mag: „Git”; teljes: `MUNKAMENET.md` „Rövid sávok” (a 8775–8779 port is) |
| 53 | gyors sáv az olvasóra (DT919) | H | mag: „Git”; teljes: `MUNKAMENET.md` „Rövid sávok” |
| 54 | felmérési szünet (#231) | K | a feltétel teljesült (#231 `lezarva`); a második mondata (új olvasóhiba gyors sávos javítás, nem N-tétel) megmaradt a „Rövid sávok”-ban |
| 55 | a nehéz kör helye, briefes kivétel | H | `MUNKAMENET.md` „Rövid sávok”; a szinttáblánál kivételként is |

Új a `CLAUDE.md`-ben (a szerkesztő által jóváhagyott (A) szövegből): „Javaslatot kérdésként tehetsz”; a feladatjelentés első sora a mért lelet (szűkítve a `naplok/F<nn>_jelentes.md`-re, a meglévő gépi alakkal összhangban); a szerkesztő mondata szó szerint jut el; „Szöveges szabályt csak ma működő, az egész szabályt védő kapu mellett lehet törölni.”

## 3. A nyolc vitatott kapu, a repóban ellenőrizve

| # | Kapu-jelölt | Lelet | Döntés |
|---|---|---|---|
| 1 | `lexikon/` ≠ motívumfájl | `feladatok.py:659` `MOTIVUM_IR_ELOTAGOK = ('motivumok/', 'tematikus_lezart/', 'genezis/')`, E18 a CI-ben | **igen** → törölve (a szöveg a `BRIEF_SABLON.md`-ben áll) |
| 2 | jelölt-út (`ellenoriz.py` `szabaly2_nincs_kozvetlen_ut`) | csak az ID–igehely `beépítve` jelöltet nézi; az eredetet, az indokot nem | részben → a 2. szabály szövege marad |
| 3 | `gerinc_elem` (`szabaly4_gerinc_elem`) | csak a kitöltést méri | részben → áthelyezve (`MUNKAMENET.md` B) |
| 4 | a `FELADATOK.md` generált blokkja (`pr_blokk_ellenorzes`, E18 `--pr-alap`) | a PR-beli írást méri | igen a PR-írásra; egy félmondat marad a „Git”-ben (olcsó, és megmondja, ki írja) |
| 5 | briefnév (`feladatok.py:627`) | az alakot és a számegyezést méri | igen az alakra; egy félmondat marad (a `/befogad` előtti írásnál kell) |
| 6 | rések (`szabaly11_res_forras_egyezes`) | a lap rését a táblához és a tanulmányhoz veti; a 2b/tanitoi állapotot nem | részben → áthelyezve (`MUNKAMENET.md` C) |
| 7 | E26 | „végleges DT/N szám az ágon”; a fájlnevet, a két PR közös fájlját nem | részben → mag a „Git”-ben, teljes a `BRIEF_SABLON.md`-ben |
| 8 | E27 | a PR által törölt/átnevezett fájl hivatkozása; az „ugyanabban a commitban” nem | részben → marad a „Git”-ben |

## 4. A Gemini 4 Hydrogen ellenőrzőlistája (21 pont)

Blokkoló:
1. **Döntésfájl, `alap:`, kontextusplafon mutatója** — javítva: „Döntés az integrátoron át” → `MUNKAMENET.md` „Szereposztás” (döntésfájl, `alap:`); Munkamód 10. → „Lépéshatári átadás”.
2. **DT944/DT952 fék** — javítva: „Szabályhiány” bekezdés, a régi szöveggel.
3. **`OLVASO-GYORS` ↔ szinttábla** — javítva: `MUNKAMENET.md` „Menet-ellenőrzés” 2.: „Kivétel: a rövid sávok”.
4. **Felhatalmazási rés** — javítva: indító integrátor nélkül a kérdés a szerkesztőé; az integrátori válasz érvényességi feltétele; az IRANY-irányváltás, a lapkiadás (C5), a határ, a negatív kritérium és az új ID a szerkesztőé.

Fontos:
5. **Adatkorlátok mutatója** — javítva: „Ezt olvasd” lexikai sora és az „Adat-tár” a `CSAPDAK.md` „Adatkorlátok”-ra mutat; a három legfontosabb korlát (TAHOT kulcs szerint, ASV nem, üres `domen`) a `CLAUDE.md`-ben is áll.
6. **Wrapper, tesztfuttató, sorösszevetés** — javítva: mindhárom szabály a `CLAUDE.md`-ben maradt (Shell, TSV-olvasás), a wrapper és a csv kapuval.
7. **E27 és a „Talált hiba” ágai** — javítva: a „Git” tartalmazza a fájlműveleti hivatkozásfrissítést; Munkamód 5. → `MUNKAMENET.md` „Talált hiba”.
8. **Briefes DT919-kivétel** — javítva: `MUNKAMENET.md` „Rövid sávok”, „A nehéz kör helye”.
9. **Rétegtábla, `# GENERÁLT:`, 2b/tanitoi** — javítva: „Rétegek” (könyvtárlistával és fejlécszabállyal); `MUNKAMENET.md` C) „A rések mai állapota”.
10. **Új ötlet, DT938, DONTESEK-forrásnév** — javítva: Munkamód 6.; „Döntés az integrátoron át” (DT938 a mérési kötelezettséggel, a forrásnév szó szerint).
11. **A `CSAPDAK.md` „Szabály: CLAUDE.md …” sorai** — elvetve: a hivatkozott címsorok („Shell”, „TSV-olvasás”, „Adat-tár”, „Git”) az új `CLAUDE.md`-ben megmaradtak, a hivatkozás érvényes; a nyitó bekezdés frissítve.
12. **`kovetkezo.md` 6./6b./10., `vegrehajto-*.md`** — a 9. („Gyors sáv az olvasóra” → `MUNKAMENET.md` „Rövid sávok”) és a 10. („CLAUDE.md menetzárás”) javítva; a 6./6b. és a `vegrehajto-*.md` „Modell-ellenőrzés” / „három szabály” hivatkozása érvényes (a címsor megmaradt) — ott elvetve.
13. **A `MUNKAMENET.md` régi `CLAUDE.md`-hivatkozásai** — javítva: „Mire való”, A4/B5, Szereposztás, C-w, C4, C5.
14. **„Munkaág `main`”** — javítva: „alapág `main`; a munka külön `claude/<slug>` ágon, PR-rel”.
15. **A jelentés első sora** — javítva: szűkítve a `naplok/F<nn>_jelentes.md`-re; a meglévő gépi alak (`**A szerkesztő szava:** „…” — a mért eredmény: …`) marad, így a `feladatok.py ellenoriz` és a régi jelentések nem ütköznek; `szerkeszto_szava` nélkül `**Mért lelet:**` (`BRIEF_SABLON.md` „Jelentés”). A `kovetkezo.md` 10. lépése a felhasználónak adott válasz első soráról szól, nem a jelentésfájlról: nem ütközik.
16. **A `MUNKAMENET.md` „Mire való” ellentmondása** — javítva: a kutatási sorrend most ott áll, a „nevesített tanító” kivezetettként jelölve.
17. **A merge-sor** — javítva: „rövid sávnál és lapkiadásnál (C5) csak a szerkesztő nézése, ill. jóváhagyása után”.

Apró:
18. **A független ellenőr mutatója** — javítva: `MUNKAMENET.md` „Modell-ellenőrzés szerepenként” (a saját `model` mező), erre mutat a `CLAUDE.md`.
19. **Playbook, átalakítási terv, a három dataset, a 8775–8779 port** — javítva: „Ezt olvasd” tábla; `CSAPDAK.md` „Adatkorlátok”; `MUNKAMENET.md` „Rövid sávok”.
20. **„Brief előtt írd ki…”** — javítva: „Minden brief futtatásának első lépése (a `/kovetkezo` 6. lépésének eleje)”.
21. **Szerkesztő / felhasználó** — részben javítva: a szabályszövegben „szerkesztő”; a „felhasználó” a szó szerinti idézetekben és a DONTESEK-forrásnévben marad (rögzített szöveg). A tartalmi kérdések köre felsorolva.

## 5. Eltérések, nyitott pontok

- **`MUNKAMENET.md` +9,1 KB** (a brief +4 KB-ot írt): a két átnézés a szabályok szó szerinti megtartását kérte (DT919/DT886 teljes szöveg, Talált hiba, Lépéshatári átadás, szálak). A `MUNKAMENET.md` nem töltődik be magától; az induló teherbe nem számít.
- **Nem ebben a PR-ban (F243 maradéka):** (C) a `NYITOTT_FELADATOK.md` „Lezárva” szakaszának archiválása; (F) a `KESZ_LAP_KOVETELMENY.md` 30 memória-hivatkozása; a `CSAPDAK.md` három új csapdája (zárfájl, WSL, `python.exe`-lista) — ezek a memória-lépéstől függenek (l. 6.).
- A független ellenőrzés (`fuggetlen-ellenor`) és a más gyártójú átnézés még hátravan; merge előtt a szerkesztő nézi a diffet.
- **Kapuk határa:** a K1/K2 csak a változott `eszkozok/**/*.py`-t nézi (ma 5 fájl sérti a csv-, 47 a wrapper-szabályt; ezek akkor kerülnek elő, ha egy PR hozzájuk nyúl; kivétel: `# kis_kapuk: csv-kivetel <indok>`); a K5 jelzés, nem bukik; a titokkeresés csak PR-on fut.

## 6. Memória (⛔ az integrátornál)

A brief F243.2 szerint a memória-archiválás listája és a tanulságfájl sorai az integrátor jóváhagyására várnak; jóváhagyás nélkül a memóriához nem nyúltam.
