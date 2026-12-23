---
feladat: 277
cim: VPS-üzenetőr: a VPS-ről a helyi sessionöknek küldött, el nem kézbesített üzenetek helyi háttérőre
kod: VPS_UZENETOR
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
alap: 9983eed8
merce_vakfolt: az őr csak a VPS-napló „unconfirmed/undelivered” eredményét látja; ha az app a hibát más alakban írja a naplóba, vagy a VPS-ről a helyire küldött üzenet eredménye „delivered”, de mégsem ér célba, az őr nem szól
szerkeszto_szava: „Igen, építsük meg” (2026-12-07, chat az integrátoron át; a mért hiba: a VPS-sessionök SendMessage-üzenete a helyi integrátorhoz nem ér át)
ad: a helyi integrátor háttérben futó őre kiolvassa a VPS-naplókból az el nem kézbesített üzeneteket, és új találatnál kilépve felébreszti
kovetkezo: "lezárva"
olvas: [CSAPDAK.md]
ir: [eszkozok/vps_uzenet_or.py, eszkozok/teszt_vps_uzenet_or.py, CSAPDAK.md, naplok/F277_jelentes.md]
fugg: []
nem_fugg: [243, 245, 251, 264, 265, 294]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): nem lesz rá szükség: Belső üzenetkezelés."
---

# F277_VPS_UZENETOR_BRIEF.md — VPS-üzenetőr

*FELADATOK #277 · Modell: sonnet · könnyített szint · gép: helyi*

## 1. Cél
A VPS-en (`ssh biblialex-vps`) futó sessionök SendMessage-üzenete a helyi integrátorhoz nem ér át (az integrátor mérése, 2026-12-07: 33 „delivery: unconfirmed”, 17 „undelivered” eredmény a VPS-naplókban). Az asztali app hibája, nálunk nem javítható; a megkerülés egy helyi háttérőr.

## 2. Hatókör
- `eszkozok/vps_uzenet_or.py`: ssh-n át, a VPS-en futó kis Python-darabbal (`python3 -`) kiveszi a `~/.claude/projects/*/*.jsonl` fájlokból a `SendMessage` tool_use-okat és a tool_result-jukat; találat: „unconfirmed”/„undelivered”, vagy `local_` címzett és nem „delivered”. Kivonat jön át: időbélyeg, napló útja, `to`, `summary`, az üzenet első 1500 karaktere, tool_use_id.
- Állapotfájl (alap: `%LOCALAPPDATA%\Biblialex\vps_uzenet_or_latott.txt`, repón kívül). Módok: `--egyszer`, `--var [--perc N]`, `--kezdo`, `--cimzett`. Kilépési kód: 0 nincs új, 3 új találat, 2 három egymás utáni ssh-hiba.
- Kör vége (az integrátor kiegészítése, 2026-12-07): `--kor-vege` (a `--var` és a `--kezdo` alapból; `--nincs-kor-vege` kikapcsolja): a VPS-session minden befejezett köre (a fő szál `stop_reason: end_turn` szöveges asszisztens-sora) egy találat: idő, worktree, az első 600 karakter; csak az utolsó 24 órában módosult naplókból; ugyanaz az állapotfájl, `kor:<uuid>` kulccsal. Oka: ami eddig a VPS-ről átért, az az app automatikus körvégi jegyzete volt (12-01–12-06 napi 12–25 db), és ez megszűnik, ha a session leválik az indítójáról.
- `eszkozok/teszt_vps_uzenet_or.py`: egységteszt ssh nélkül (a kör végére is).
- `CSAPDAK.md` „Két gép” szakasz végére egy bekezdés.
Nincs benne: az app javítása, `--kezdo` élesben (az állapotfájlt az integrátor inicializálja), `MUNKAMENET.md`-módosítás.

## 3. Elfogadási feltétel
Élő `--egyszer` a VPS-en: a mai régi találatokból legalább az F273 13:44-es üzenete előjön; az egységteszt zöld; `push_elott.py` zöld.

## 4. Döntésnapló
- 2026-12-07 (szerkesztő): „Igen, építsük meg”.
