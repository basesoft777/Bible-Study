# F277 jelentés — VPS-üzenetőr

**A szerkesztő szava:** „Igen, építsük meg” (2026-12-07) — a mért eredmény: az élő `--egyszer` a VPS-en 20 el nem kézbesített üzenetet és (`--kor-vege`) 103 befejezett kört talált; részletek: a 20 üzenet `local_` címzettnek küldött (2026-12-02 – 2026-12-07); köztük az F273 13:44-es („F273: push előtti kapu, három kérdés”, címzett `local_98e56ad9…`) és a 13:51-es (az integrátornak, „2 lapgen-teszt marad, döntés kell”). Kilépési kód 3. (A 50-es szám a naplók nyers találatszáma volt: a mostani a `local_` címzettre és tool_result-tal párosított hívásokra szűkít.)

## Mi készült
- `eszkozok/vps_uzenet_or.py`: `--egyszer`, `--var [--perc N]`, `--kezdo`, `--cimzett`, `--host`, `--allapot`. A feldolgozó a VPS-en fut (`python3 -`, stdin), csak a kivonat jön át. Az állapotfájl alapja `%LOCALAPPDATA%\Biblialex\vps_uzenet_or_latott.txt`.
- `eszkozok/teszt_vps_uzenet_or.py`: delivered / unconfirmed / undelivered / tool_result nélkül / több soros / hosszú üzenet / szűrő / időbélyeg-tartalék / állapotfájl.
- `CSAPDAK.md` „Két gép” szakasz vége: egy bekezdés.

- Kör vége (`--kor-vege`, az integrátor kiegészítése): élő `--egyszer --kor-vege` a VPS-en 103 körvéget talált az utolsó 24 óra naplóiból. A jel: fő szálú (nem sidechain) asszisztens-sor `stop_reason: end_turn` és nem üres szöveg (a gondolat- és szövegblokk külön sorba kerül, ezért a szöveges sor számít); azonosító `kor:<uuid>`.

## Technikai döntések (sonnet)
- A találat: „undelivered” vagy „unconfirmed” bármely `local_` címzettnél, vagy `local_` címzett és az eredményben nincs „delivery: delivered”. A nem `local_` címzett (VPS→VPS) kimarad.
- Az időbélyeg a tool_use soráról jön; ha az hiányzik, a tool_result soráról.
- `--kezdo` élesben nem futott; az állapotfájlt az integrátor inicializálja. Az élő próba ideiglenes állapotfájlt használt.
- A brief `nem_fugg`-gal jelzi, hogy a közös `CSAPDAK.md` miatti függést nem vállalja (különben függési kör a #243–#276 láncon).

## Független ellenőr (egy kör) és a javítás
- Javítva: az ssh-kimenet csak LF-nél bomlik (az U+2028/U+0085 a szövegben nem tör), az érvénytelen sor a stderr-re megy; `timestamp: null` nem buktatja az átnézést; az ismeretlen idő a lista végére kerül és „ismeretlen”-ként jelenik meg; a CSAPDAK-bekezdés előtt üres sor; tesztek hozzá (bontás, ssh-hiba).
- A találati feltétel szándékosan csak `local_` címzettre szól (a brief „alap: minden `local_`”): a 50-ből a 20 a `local_` címzettű, a többi VPS→VPS (az működik). Ha a helyi integrátor nem `local_` alakban lenne címezve, az őr néma; az `--cimzett` szűrő a kör-vég találatokra nem hat.
- Nyitva (az integrátornak): a teszt nincs bekötve a CI-ba és a `push_elott.py` `STATIKUS_TESZTEK` listájába (a `.github/workflows/ellenorzes.yml` és a lista a brief `ir` mezőjén kívül van); a brief `allapot` mezőjét a lezáráskor az integrátor állítja. A könnyített szintet a `feladatok.py szint 277` „teljes”-nek mondja (az `eszkozok/vps_uzenet_or.py` nincs a könnyített listán); egy kör futott.
- `push_elott.py`: egyetlen bukás volt (`teszt_gepsor`, párhuzamos gépsor-futás miatt), magában és `--lepes`-szel zöld; a többi lépés zöld; a CI zöld.
