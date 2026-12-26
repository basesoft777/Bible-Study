# 241 A szál — KI23.3: LSJ, LXX, versmegfeleltetés, Károli-kereszthivatkozás (felhő)
Címzett: a kapitány. A felhőből üzenet nem ér át: a KÉRDÉS, ÁLLAPOT vagy KÉSZ a draft PR leírásának első sorában és a záró üzenet elején álljon.
Munkafa: `git fetch origin`; új ág `claude/f241-ki23-3-szal` a `origin/claude/f241-ki23-3-kod` ágról (benne a #1452 is), majd sima merge: `origin/claude/f241-ki23-9-bdb` (#1508; ha beolvadt, a `origin/claude/f241-egyadat-gyujto`). Ha a környezet csak a saját ágadra enged feltölteni, azt indítsd ugyaninnen. Draft PR a `claude/f241-egyadat-gyujto` ágra.

1. Első olvasmány: `naplok/BEOLVASZTAS/tobbi/ATADO.md` és a kódelőkészítés jelentései ugyanott.
2. Próbamásolaton a teljes beírás: LSJ 255 csere és 652 kiürítés, LXX 89 csere és a híd, a versmegfeleltetés javítótáblájának kiürítése, a Károli-kereszthivatkozás. A kereszthivatkozás és a híd sorhash-eit a friss alapon mérd újra.
3. Döntések:
   - Az LSJ 292 szócikke egyetlen tanúval (Perseus) írható, ha a mért pontosság legalább 98%, és módszerenként legalább 50 soros vak minta igazolja; ha más tanú ellene szól, a sor nyitva marad (a szerkesztő, 2026-12-23).
   - A 255 LSJ-javítósor a javítótáblában marad, új `modul_hash`-sel, a cellákkal egy lépésben.
   - A KH beírása előtt mérendő a `karoli_kh_epseg.py` és a `karoli_kh_osis_konverzio.py`; a `szo_eredet.py` 32 eltérő LSJ-szava név szerint a jelentésbe.
   - A KK4 generátor a régi versszámokat hozná vissza (`naplok/F241_KI23_13_jelentes.md`): foltot adj rá.
4. A Perseus-XML nincs a repóban: a `szaraz_proba.py lsj --perseus <mappa> --ellenoriz` lépést a helyi gép futtatja az átvételkor; ne töltsd le, a pontos parancsot írd le.
5. A main Károli–Strong adata a JOHD-beküldésig nem változik: ha érintenéd, állj meg.

## A lista szerződése (mindhárom szálnál azonos)
- Forma: a beolvasztó csere-TSV-je `cella_hash`, tanúidézet, `regi_proba` és proveniencia mezővel, a fejlécben az alap-commit. A régi alakot is meg kell próbálni: hibás volt-e egyáltalán.
- Az `adat/*.tsv` és a `konkordancia/*.tsv` táblákat az ágon NEM írod. A beírás és a mérés próbamásolaton (eldobható klón) fut; a valódi beírást később egyetlen közös író végzi.
- A közös fájlok (SEMA, hibaokok, licencek, elszamolas, lapgen, olvaso_szerver, sqlite_epit) sorait szövegként vagy `folt/*.patch` fájlban adod, a próbamásolaton kipróbálva.
- Kész, ha a próbamásolaton: 0 elutasított sor; utómérés RENDBEN, Sefaria-archívum nélkül is (`utomeres --archivum-nelkul`); a szál tesztjei zöldek; az olvasói szöveg összevetése 0 romlott hely (`naplok/BEOLVASZTAS/bdb_pr/megjelenites/osszevet.py`, a saját táblákra igazítva); megvan a négy szám; a HAMART-001, ISTENTISZT-001, TEREMT-001 és ANTROP-001 szavaira eső nyitott helyek név szerint állnak (D98); nincs nyitott kérdés; egy független Opus-kör (`fuggetlen-ellenor`, model: opus) lezárta a listát, a javításait teszt igazolja (D46 4.).
- Tartalmi cseréhez két független tanú kell (D56, D62), kivétel csak a névvel megadott. A bizonyítatlan sor név szerint nyitva marad.
- A repó nyilvános: titok nem, Sefaria-szöveg csak rövid bizonyító idézetként, csak a BDB-hez (D92).

## Menet
- A kódolás alágensben, `model: sonnet`. Lépésenként commit és push a saját ágra; force push tilos, a frissítés sima merge. A kérdéseket egyszerre, egy listában kérd.
- Lapgenerálás nincs; lapgen-teszt csak a VPS-en a gépsoron át, a felhőben fájlonként. Gépenként a gépsor szabálya áll.
- Merge nem a tiéd. 300 ezer token után a folyamatban lévő lépés végén átadót írsz a repóba, és jelzed.
- Megállás: hatókörbővítés, új tartalmi döntés, bizonyítatlan sor beírása.
