# F241 kiadás-gazda — átadó (2026-12-20)

**Miért:** a kontextus a 300 ezres határ fölött van (D45: a gazda lépéshatáron cserél). A lépés (KI13) lezárult: a PR kész, a KÉSZ elment. Az utódot a kapitány indítja.
**Szerep:** kiadás-gazda (D43), Opus 5.5; a lépéseket a kapitány üzenettel adja ki. A tervlépések állapota az `adat/terv_lepesek.tsv`-ben áll; ez az átadó csak az ott nem álló élő ügyeket tartalmazza.

## Lezárt lépések e sessionben
- **KI10** — #1267 BENT. A vonzat-jegyzet a glossza helyén: 10 egység × 3 nézet, 30 javulás, 0 romlás. A /szo/H3615 olvasói mérce frissítve (a szerkesztő, 2026-12-20: „Igen, mehet a H3615 mérce frissítése”).
- **KI11** — #1269 BENT. BDB-GLOSSZA-ELSO-ALANY: 91 egység × 3 nézet, 90 javulás, 1 semleges, 0 romlás; a számláló 122 → 31.
- **KI13** — #1322, KÉSZ elküldve (fej 6fe4d1dbd, CI zöld). A független kört (D44: kód → Opus) és a merge-et a kapitány viszi. Mérce: „E51 (bukik): 0 okon HIBA”; a `kapu_modok.tsv` `szamlalo_pontossag` sora `bukik`. A döntés: `dontesek/uj/f241-ki13.md` (DT-F241kielf).

## Élő ügyek (a tervtáblában nem állnak)
1. **A #1322 független köre.** Ha ELTÉRÉS jön, a javítás a `claude/f241-ki13` ágon megy (munkafa: `D:\Claude\Bible-Study\f241-ki13`). Újraellenőrzés nincs (D46 4.); a javítást teszt vagy számláló igazolja: `python eszkozok/teszt_szamlalo_pontossag.py` (119 teszt) és `python eszkozok/szamlalo_pontossag.py --allapot`. A gazda technikai döntése: a diff-kapu (B) a base régi, 7 oszlopos táblájában az `elfogadva_teljesseg` első megjelenését sémaváltásnak veszi, ami nem tesz hatályossá.
2. **A KI14 feladatai a kapitány döntései szerint** (D41 3. pont, D51):
   - **Számláló-valódiak a két lapon.** A friss lapon okonként meg kell számolni, hány valódi találat esik a HAMART-001-re és az ISTENTISZT-001-re, nullát is jelentve; ami ott van, név szerint a KI16-gazdához megy. Az okok: BDB-GLOSSZA-ELSO-ALANY (12 valódi a 31-ből), SECE-HEBER-BETUCSERE (3 valódi a 20-as mintában), BDB-HIVATKOZAS-STRONG-NINCS (3 valódi a 20-as mintában; adatréteg, a kiadandó lapon adat-javításként megy). A mérő TSV-k: `naplok/K54_meres/*__2026-12-20.tsv`.
   - **A Károli-álnegatívok.** A 16 álnegatívot a friss lapon újra kell nézni. A mai lapokon 0 a látható hibahely: a „lánczot” csak az Ez 7:23 Károli-idézetében áll, a hibás szótári alak sehol.
   - **A friss lap elsőbbsége.** A KI14 friss lapja elsőbbséget kap a VPS-gépsoron.
3. **A KI15** (D51): a leleteket lap szerint kell jelölni. Ami a két lapon van, a KI16-é; ami nem, okkal a KU6-ra megy.
4. **A pontcim elfogadott pontossága** (DT1215) lejárat nélküli; az E51 erre FIGYELMEZTETÉST ad. A teendő a kiadás utáni lista ap) tételében áll (KU6).
5. **Követő tétel:** az olvasó-szerver pótcíme csonkot ad („2 +?”, ISTENTISZT-001 H7121 6/g). A kapitány a KI19 C5-listájára vette.

## Csapdák (a VPS-en mért)
- **A `pontcim_mero.py --valtozasok`** a közös `naplok/F241_pontcim_lapi_valtozasok.tsv`-t a saját mérésének soraira írja át, és a többi ok ítéleteit törli. Mindig a tábla másolatán futtasd (`--valtozasok <másolat> --kapu`), utána vesd össze, hogy a mért sorok betűre szerepelnek-e a fájlban.
- **A VPS leválasztott munkafájában nincs `pardes.db`.** A `bekotesi_leltar` bukik; megoldás: `export PARDES_DB=~/pardes/pardes.db`.
- **Az ssh-ból indított hosszú futás** a kapcsolat bontásakor elhal. Indítás: `ssh -f biblialex-vps 'nohup bash <szkript> > <log> 2>&1 < /dev/null &'`, a véget a logban jelző sor (`VEGE`) mutatja.
- **A main előrelépése:** a teljes kapu PR-onként egyszer fut, a végső fejen. Ha a main előrelép, előbb a beolvasztás jön, utána a kapu.

## Munkafák
- **Helyben:**
  - `D:\Claude\Bible-Study\f241-ki13` (a #1322 javítókörig);
  - `D:\Claude\Bible-Study\f241-kiadasgazda-atado` (ez a PR);
  - `D:\Claude\Bible-Study\f241-vonzat` és `D:\Claude\Bible-Study\f241-rol-fo`: a korábbi gazdától maradtak, a #1267 és a #1269 beolvadt, takaríthatók.
- **A scratch-mappa:** `D:\Claude\scratch-ki13` (találatlisták, minták, segédszkriptek; nem követett).
- **A VPS-en:** a saját munkafáim eltávolítva.
