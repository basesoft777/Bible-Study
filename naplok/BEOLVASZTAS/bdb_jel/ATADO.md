# F241 KI23.7 — átadó (2026-12-25, claude-opus-5-6)

**A brief 1–4. pontja kész; az 5–6. pontra a jel megjött (2026-12-25), de a KI23.5 listája közben újra megnyílt: a láncot csak az új listával beírt klónon szabad indítani.** Minden lenti szám a régi, 10 094-es lista próbaállapotára szól.
**Teendők sorrendben:**
1. A KI23.5 zárása előbb (`../bdb_igehely/ATADO.md` a `claude/f241-ki23-5-szal` ágon). Az itteni ág a 85135503d-t már behozta; az új fejet sima merge hozza.
2. A teljes lánc az új próbaklónon (`~/.pardes/ki23_5/utod/j5/proba9/klon`): `ATV_HELY=/dev/shm/ki23_7_atv python3 eszkozok/gepsor.py futtat --leiras "KI23.7 végső" -- bash naplok/BEOLVASZTAS/bdb_jel/ujrafuttat.sh <klón> <üres mappa a repón kívül>`. Az `ATV_HELY` még nem próbált; 6 GB szabad lemez és 3,6 GB szabad memóriakötet kell hozzá. A klónt a lánc a futás elején másolja, addig más nem írhatja.
3. Ellenőrizendő: a H6808 magyar sora a listán (293 sor várható), a H8034 két sora átmegy; H2398, H5930, H6045, H8539 átváltása rendben, a H3701 „v.12:17” nem.
4. A `KIESES_LISTA_SHA1` a `folt/kieses_kapu.patch`-ben az új értékre; `lap_nevsor.py` a lánc végén; négy szám, minőségőr, zárólista; `JELENTES.md` „Nyitott kérdés: nincs” sorral; „KÉSZ (241 KI23.7)”.
- Ág: `claude/f241-ki23-7-szal`, munkafa `~/wt-f241-ki23-7`. Brief: `~/.pardes/briefek/KI23_7_gazda_brief.md`; döntések: `KI23_7_dontesek.md`. Előzmény: `../bdb_igehely/ATADO.md`.
- **A munkafában nem minden fájl áll a lemezen:** a nagy mappák (`konkordancia/`, `forditas/`, `adat/karoli_*` és mások) `skip-worktree` jelöléssel hiányoznak, a helyhiány miatt. A merge előtt: `git ls-files -v | grep '^S'` a lista; feloldás `git update-index --no-skip-worktree`, majd `git checkout -- <mappa>` (kb. 1,1 GB).

## Mi kész
1. **X11, 543 kérdéses hely** (`MERES_x11.md`, `vak_x11.py`): angol 50/50, magyar 49/50 (98%), a valódi kétválasztós tételeken ugyanennyi; kontroll 18/18. Írható, a H8034 magyar cellájának 17. „׳י” helye névvel nyitva. Az 543-ból 1 volt maga is két elcsúszott jeles hely. Ha a végleges KI23.5 ezeket a cellákat változtatja: `vak_x11.py populacio`, és a megváltozott környezetű tételek újra.
2. **A lánc lépései** (`kis_proba.py`): a 2. (H6307 visszavonás), a 3. (kivételek, H0423) és a 4. (átváltás, 55 szócikken) lefutott. Javítva: a H0423 magyar sorából hiányzott a `par=` jel, a beolvasztó elutasította, a teljes lánc megállt volna; alap-commit a listák fejlécében (`--alap`); az üreslista-próba.
3. **Nyitott helyek:** a négy hely bizonyítéka `NYITOTT_HELYEK.md`; a négy lap névsora `LAP_NEVSOR.md`, `lap_nevsor.tsv` (1025 hely, a gerincszavakon 131, ebből 76 rövidítőjel).
4. **`regi_proba`:** a „[…]” lista 292 sora mért (`csere/kieses_proba_meres.tsv`), a kapun 0 elutasított; 16 magyar hely nem mérhető, névvel nyitva (`csere/kieses_nyitva.tsv`). A rövidítőjel-sorok (`ALAKI::`) mezője `-` marad: a beolvasztó (`proba_bont`) és a közös szűrő (`zarolista.py`) is kiveszi őket, mert a gép a cella szövegéből újraszámolja.
- **H8034 sz2** (ISTENTISZT-001): a kapufolttal és az új lenyomattal mindkét sora átmegy; folt nélkül mindkettő `egytanus`. A H7121 sz15, H8034 sz7, H7451 sz9, H2403 sz15 egyik kieséslistán sincs.

- **A négy nyitott hely döntése** (2026-12-25; `NYITOTT_HELYEK.md` vége): a H6808 magyar sora a lánc következő futásában kerül a listára (293. sor, a kapun kipróbálva); a H6307, a H8130 és a H5265 névvel nyitva. A H6808-at a KI23.5 utáni táblán meg kell ismételni. Kérdés és jelentés csak ennek a kapitánynak: `local_28fae41c-5fad-4b58-8b45-c69e8c334072`.

## Mi nem futott
- A `lap_nevsor.py` a megnevezett helyek átírása óta teljes (`--futtat`) menetben; a `LAP_NEVSOR.md` az előző állapoté.
- Az `ujrafuttat.sh` 5–7. lépése és a lánc egyben; a `jel_csere.py --alap` csak fordítva; a `kis_proba.py` utolsó javítása csak szintaktikailag; a közös szűrő teljes futása a listákon.
- A `csere/ki23_7_kivetelek.tsv` és a `csere/h0423_szorend.tsv` a mappában még a régi (fejléc és `par=` nélkül); a lánc következő futása írja újra. Kézzel beadni nem szabad.
- A lánc induláskor legalább 10 GB szabad helyet kér.

## Utána
A versszám-átváltásnál a H4671 „Hós 13:8” és a H8382 „Én 5:2” téves száma ma is látszik a cikkben (a KI23.5-ben a szótár száma nincs javítva).
