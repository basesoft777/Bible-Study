# Kérdés a tanácsadónak (Fable): a 2026-12-01 délutáni integrátori változások véleményezése

*Kelt: 2026-12-01. Címzett: Fable (külső tanácsadó). A szerkesztő kérése: „küld ezeket a változásokat a fable tanácsadónak, hogy véleményezze”. Kért válasz: kb. 40–60 sor, pontonként. **Kritikus második véleményt kérünk**, nem megerősítést: mi a kockázat, mi hiányzik, mi a jobb út. A kivonat csak tényeket ad forrással; hol nincs adat, kiírom. Repó: a main friss (`f292e0e9`); „SN” = `C:\Users\bases\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_535ed8af-3af2-4b58-a998-60b3647f28e2`.*

## 1. JOHD-cikk: melyik adatverziót írja le (döntés, #951, DT997)

- A szerkesztő 2026-12-01, kérdésdobozban: „Az 1.1-et (594 199 pár)”. Előzmény: „De a cikk az 1.1 verzión alapszik, vizsgáld ki a bővülés mit akoz”.
- Tények (SN `JOHD_VERZIO_A3_FELMERES.md`): három különböző „1.1” él. (a) Mért, Zenodón lévő **1.0**: 598 715 pár, a main `adat/karoli_strong/`; (b) a kézirat „1.1”-e: kiegészítő anyag hordozója, feltöltése nem igazolt; (c) az **adat-1.1**: az 1.0-ból a névelő- és ʾet-párok törlésével, 594 199 pár (−4 516), `adat/karoli_strong_11/`, **csak a #762 ágon** (a mainen 0 fájl, ellenőrizve).
- A kézirat (#763 ág, `kozlemeny/data_paper/karoli_strong_kezirat_en.md`, GENERÁLT) mai számai az 1.0-ra mértek: 598 715 pár, 794 függő magyar szó (45 vers), 95,06% pontosság a #172 keretén.
- A validációs minta (#762, `kozlemeny/data_paper/validacio/LEKOTES.md`): 568 tétel; „413 valódi pár mind megvan az 1.0 exportjában”; a minta a repón kívüli letétben, az 1.1-beli megléte **nem igazolt**.
- Rögzített következmény (`DONTESEK.md`, `IRANY.md` „Rád vár”): a kézirat számai az 1.1-re igazítandók; a 413 pár 1.1-beli megléte igazolandó; mindkettő a validátor megkeresése előtt (568 tétel, ~5–6 óra, bruttó 60–100 ezer Ft); munka csak a szerkesztő szavára. **Nem igazolt:** a Zenodo-1.1 rekord állapota.

## 2. Az F0.81 A3 (3 újszövetségi vers Batch-újrapárosítása) — integrátori döntés

- Ján 2:8, Ján 4:30, Gal 3:23: az 1.0-ban és az 1.1-ben is `fuggoben` (31 magyar szó); mindhárom már kétszer bukott (`f22/api_termeles/high/`), ez harmadik próba lenne.
- Ha az A3 a main `adat/karoli_strong/`-ba írna: változnak a kézirat számai (598 715, 794, 45), a csomag tartalmi hash-e, és az exportáló leáll (`eszkozok/karoli_strong_export.py:365–367`, a #172 keretének párszám-őre).
- Döntés: az A3 csak az 1.2-be mehet; a main `adat/karoli_strong/` a beküldésig érintetlen; a session tétlen, harmadik próbáról később.

## 3. API-kulcs neve: a kód átírása

- A szerkesztő a kulcsot `PARDES_API` néven tette a környezetbe; a kód `PARDES_API_KEY`-t olvas. Kérdés: átnevezés vagy kódátírás. A szerkesztő: „Írjátok át a kódot”.
- Érintett: `KULCS_VALTOZO` két helyen (`eszkozok/karoli_strong/api_koteg.py:55`, `eszkozok/karoli_modern/token_minta.py:49`); docstring/megjegyzés: `bdb_api_koteg.py`, `glossza_api_koteg.py`, `thayer_api_koteg.py`, `nyersjel_zarojel.py`. A régi briefek (F07, F136, F158, F159, F161, F27) `PARDES_API_KEY`-t írnak; nem írjuk át (történeti).
- Kiadva az A3 sessionnek, kis PR-ban; a régi név tartalékként olvasása a session technikai döntése. Állapot: folyamatban, PR még nincs.

## 4. Új gépi kapu: push előtti git-hook (a szerkesztő: „Igen, vezessük be”)

- Eset: a #951 CI-je az E26-on bukott (a döntéssor egy másik nyitott PR, a #762 helyőrzőire hivatkozott). Ma ez a negyedik E26-piros (#945, #948, #820, #951).
- Tény: a helyi `eszkozok/push_elott.py` minden módban futtatja az E2–E39-et (benne az E26-ot) a változott fájlokra (docstring 27. sor, „Az E2-E39 (futtat.py) minden változott fájlra fut”). A #951-nél a `--reszleges` futás a gép sorában várt (`eszkozok/gepsor.py`; „[sor] vár: 4.”, egy másik session teljes kapuja futott), 600 s után eredményjelzés nélkül zárult, és **a push ennek ellenére megtörtént** (az integrátor döntése volt).
- A javaslat: `pre-push` git-hook, amely a pusholt fejre zöld `push_elott_zold.json`-jegyzést kér; ha nincs, legalább a `futtat.py`-t (E2–E39) futtatja a változott fájlokra.
- Korlátok és függés: a `push_elott.py`-t most két futó munka is írja (F244: kiosztott helyőrző automatikus átírása; „ismert helyi bukások listája”), a hook csak utánuk jön. A gép sora egyszerre egy nehéz futást enged (MUNKAMENET „Menet-ellenőrzés” 5.). Nem tudom: a git-hook telepítése worktree-nként kell-e (`core.hooksPath`), és van-e ma bármilyen hook a repóban (nem néztem meg).

## 5. Ma beolvasztott PR-ok (az integrátor döntései)

- **#949** (F0.81 B5; adatot ír: a BDB H2518 és H6981 hamis igehelye TAHOT-tanúval javítva): egy független ellenőrzés (Fable 5.2, a 7ac8c04b fejen) 4 eltéréssel, egy javítókör, második ellenőrzés nélkül (a szabály: „egy független ellenőrzés és egy javítókör a cél”). Az egyik eltérés: a H6981 hamis „2Chr 31:4.” az olvasó angol kártyáján **marad**, nyitott tételként (N258).
- **#950** (F246 ütközés-kapu befogadása): a brief fejlécében `fugg: []` a kért `fugg: [244]` helyett, mert az függési kört adott; a sorrendet a KIZAR 244–246 és a brief ⛔ lépése adja.
- Sorrend: a #949 és a #950 a nagy, ütköző #820 (TEREMT-001) előtt ment be; fájlátfedés a #820-szal: 0 (ellenőrizve `gh pr diff --name-only`).

## Kérdések

1. Az 1–2. pontban: jó-e a sorrend (kézirat-igazítás és 413-pár-igazolás a validátor előtt)? Hiányzik-e lépés (pl. a Zenodo-1.1 tartalma, a kézirat „1.1” szövegének egységesítése, a GENERÁLT kézirat újragenerálása)?
2. A 3. pontban: kell-e tartalék kulcsnév, és mi a kockázata a két névnek (pl. CI, más gép, titokkereső)?
3. A 4. pontban: a git-hook a jó kapu? Mi a gyenge pontja (megkerülhető `--no-verify`-jal, a gép sora miatt percekig blokkol, worktree-nként telepítendő)? Van-e olcsóbb vagy erősebb alternatíva (pl. a gép sorát kikerülő, csak E26-ot futtató gyors előszűrő; CI-oldali megoldás)?
4. Az 5. pontban: elfogadható-e, hogy hamis olvasói tartalom nyitott tételként marad egy beolvasztott adat-PR után? Kockázatos-e a merge-sorrend?
5. Bármi, amit a fentiekből nem kérdeztünk, de hibának látsz.
