*A 241 generátor-gazda 4 (claude-opus-5-5) írta a vegrehajto-sonnet alágensnek; az utód gazda ezzel indítja az F284-et (a `<MUNKAFA>` helyére az új munkafa útja).*

# F284: az enyhe kör A csomagja (G4 + G5 + G7 + G8): a kód

- **Munkafa:** (az új munkafa útja)
- **Ág:** `claude/f284-a-csomag` (a main-ről, a G2 (#1136) és az F282 merge-e után). Ágat ne válts, ne pusholj, PR-t ne nyiss.
- **Brief:** `F284_A_CSOMAG_BRIEF.md`.
- **A jóváhagyott mondatok:** `naplok/F280_MINTAIV.md`, a 3., 4., 5. és 6. szakasz (DT1120, a szerkesztő: „jóváhagyom”). Ezeket olvasd el teljesen.
- **Szerepek:** te írod a kódot, a tervező (Opus) ellenőriz. Minden fájl, commit és válasz magyarul.

Első lépés: írd ki a tényleges modellnevedet. A kért modell Sonnet; ha nem Sonnet vagy, állj meg.

## Szabályok

- Héber, görög vagy magyar szöveget tartalmazó kódot ne futtass inline (`bash -c`, heredoc); írd fájlba a saját scratchpadedbe.
- TSV: olvasás `split('\t')`, írás `'\t'.join()`; a `csv` modul tilos. Python: `/home/biblialex/Bible-Study/.venv/bin/python`.
- Commit: `git -c i18n.commitEncoding=UTF-8 commit -F <utf8-fájl>`. Az üzenet `F284.<n>: …` alakú, a végén a saját tényleges modelled Co-Authored-By sora.
- A `nyilt_mag/`-ot állítsd vissza (`git checkout -- nyilt_mag/`), ne commitold.
- **Ne nyúlj:** `eszkozok/lapgen/bemenet/olvasoi_indok.py`, `adat/olvasoi_indoklasok.tsv` (F283 viszi), `lexikon/`, `.github/workflows/`.
- A `push_elott.py` teljes futását ne indítsd, a teljes lapgen-tesztsort se: a teljes kaput a tervező futtatja egyszer, a végén.
- **A mondat betűre a mintaívé.** Kivétel az 5.1 bevezető sora, amelyet a szerkesztő pontosított: „**A licencek előírt forrásmegjelölései** (a licencadó szövegével, eredeti nyelven):”.
- Ha a megvalósításhoz a mintaívben nem szereplő mondat vagy változat kellene, ⛔ állj meg, és írd meg a mondatmintával együtt (a brief 3. ⛔ pontja).
- A sablontábla új vagy szövegében változó sorának `dontes` mezője a G1/G2 sorainak mintája: `szerkesztői döntés (a szerkesztő, 2026-12-08: „jóváhagyom”; F241-K23 (1), DT1120, az integrátoron át)`.

## Menet: okcsoportonként egy commit

Mindegyik okcsoportnál ez a sorrend:
1. kód;
2. a saját kapuja (F275 osztálykapu: `sablon_osztalykapu.py --kapu --alap origin/main`; az elavult ismert sort az `--ismert-ir` törli);
3. célzott lapgen-tesztek (közvetlenül, fájlonként);
4. egy gyors próba a gép sorában:
   ```
   python3 eszkozok/gepsor.py futtat --kizarolagos --leiras "F284 gyors próba <okcsoport>" -- /home/biblialex/Bible-Study/.venv/bin/python eszkozok/lapgen_gyors_proba.py --kimenet ~/.pardes/f284/<okcsoport>
   ```
5. az F282 helyszáma erre a kimenetre: `eszkozok/lapgen_helyszam.py --lapok ~/.pardes/f284/<okcsoport>`;
6. commit.

Az alap a csomag elején egy gyors próba a kiinduló fejen (`~/.pardes/f284/alap`), a helyszámmal.

| okcsoport | mintaív | tételek és teendők | kapu | commit |
|---|---|---|---|---|
| G4 | 3. | **3.1** `k3.jegyzet.kereses`: a szó a lap szóírásával, mint a 4. szakaszban. **3.2** `s4.p7.nincs_lista.gorog/.heber`: a `s4.p6.tars.nincs` alakját követi; „SECE szólista” a Kolofon forrástáblájának neve. A HF83-at mérd újra (a mintaív szerint a mai lapon nem áll). | `KOD_NYERS` | F284.1 |
| G5 | 4. | **4.1–4.7**. **4.3**: új `s5.magyarazat.tobb_sor` sor; a versenként egy soros eset az alap. **4.5**: a bizonyosság szavai az `adat/olvasoi_nevtabla.tsv` `megbizhatosag` soraiból; ha hiányzik egy, a meglévők mintájára add hozzá, és jelezd. **4.7**: a forráslista a modellből, a tábla „Forrás” oszlopában ténylegesen álló forrásokból, paraméterként; a „forrása” és „forrásai” egyes és többes számú alak, a verslánc-mondat csak verslánc esetén. A táblafej-nevek (pl. „Értelmezési szint”, „PaRDeS-szint”, „Az Egyesült Bibliatársaságok szótára szerinti jelentés”, „Minősítés”) a táblafej-állandóból jöjjenek, ne kézzel beírt szövegből; nézd meg, hol definiálja őket a megjelenítő. | `HIVATKOZAS`, és a táblafej-állandó | F284.2 |
| G7 | 5.1 | Új `kolofon.megjeloles.bevezeto` sor, a pontosított szöveggel. A megjelölések adatkészletenként, a forrás nevével, összevonva. A hozzárendelés az `adat/licencek.tsv` soraiból jön. A licenc szövege szó szerint marad. | lap-diff | F284.3 |
| G8 | 6.1 | 6.1: a szavazatszám zárójelben; egy utalás, több utalás ugyanonnan, célhellyel. | lap-diff, régi kapuk | F284.4 |
| G8 | 6.2 | ELŐBB MÉRD: van-e TSK+Károli utalás, amelynek a kiinduló helye az adatban nincs (`s6.miert.tsk_karoli.hely_nelkul`). Ha van, a kitöltés a javítás; ha az adat sem rögzíti, a mintaív feltételes mondata jön. A mérés eredményét írd meg. | | F284.4 |

## A végén

- **Helyszám:** egy összesítő gyors próba a végső fejen (`~/.pardes/f284/vege`). A helyszám laponként: alap → vége.
  - Melyik G4, G5, G7, G8 fajta helye maradt élő, és miért.
  - A `naplok/F282_meres.tsv` formátumában is írd ki ezt a két mérést a `naplok/F284_meres.tsv`-be.
- **Osztálykapu:** új 0, elavult 0, jóváhagyás nélküli új sor 0.
- **A kiadott HAMART-lap** (`lexikon/`) nem változhat. Ha a változás a régi generátort is érintené, ⛔ állj meg.
- **`TERKEP.md`:** ha a `lapgen_terkep.py` eltérést jelez, `--ir`.

## A válaszod

Okcsoportonként:
- a commit hash;
- mi változott (fájl és sor);
- a kapu és a teszt kimenete;
- a helyszám a commit után.

A végén:
- az alap → vége helyszám laponként, osztályonként;
- a 6.2 mérése;
- a talált, a briefen kívüli hibák;
- a ⛔-pontok, ha voltak.

## Plusz tétel: a K25 javítása (F241-K25, az integrátor: „te javítod a generátor-vonalon”), külön commit: `F284.0`

**A mért ok** (a tervező mérése, `naplok/F280_jelentes.md` és a #1136 leírása):
- Az ANTROP-001 3. szakaszának kapuja (`eszkozok/lapgen/szamitas/kizart.py` `kapu`, kb. 351. sor) azért bukik, mert a jelölési források versszám-összege 1730, a vizsgált verseké 1729.
- A `kizart._suly` (203–211. sor) a nem csoportos sornál `len(s.versek)`-et ad, vagyis a kibontott tartomány minden versét számolja, a motívum versét is.
- A `vizsgalat.szamit` (`szamitas/vizsgalat.py` kb. 174–176) viszont kihagyja a motívum verseit (`bent_halmaz`), és egy verset csak egyszer számol.
- Az eset: a `Júd 1:19-20` elutasított tartomány-sor („a hely egy másik sorban áll”). A Júd 1:19 a motívum verse, ezért a vizsgálat 1-et ad, a `_suly` 2-t.

**A javítás:** a `_suly` a nem csoportos sornál ugyanúgy számoljon, mint a vizsgálat: a motívum versei (és a vizsgálatban már számolt versek) nélkül.
- Ehhez a `vizsgalat` eredményéből vedd a motívum verseinek halmazát (nézd meg, mit ad a `Vizsgalat`: `bent_versek` stb.).
- Ne duplikáld a logikát; ha lehet, közös függvény legyen.
- A cella (a forrás-mező) a sor saját versszámát mondja, ezt ne változtasd. A változás csak a forráscsoport összegét érinti.

**Teszt:** egy esetteszt a meglévő `kizart`-tesztek mintájára (`eszkozok/lapgen/tesztek/teszt_kizart.py`). Elvárt:
- az a tartomány-sor, amelynek egyik verse a motívumé, a forrásösszegbe csak a nem motívum-versével számít;
- a kapu átmegy.

**Mérés:** futtasd a bemenet-felmérést az ANTROP-001-re:
```
python3 eszkozok/gepsor.py futtat --kizarolagos --leiras "F284 K25 mérés" -- bash -c "~/py311/bin/python naplok/218C_ANTROP001_bemenet_felmeres.py <munkafa> > <ki.tsv>"
```
- Elvárt: `hiba összesen: 0`; ha más hiba jön elő, írd meg.
- A három próbalap 3. szakasza nem változhat. Ezt a gyors próba lap-diffje mutatja (a KIZARASOK és a TUDOMANYOS 3. szakasza).
- **Ne nyúlj** az `eszkozok/lapgen/alakosztaly.py`-hoz (az F283, #1135 írja; ha mégis kellene, állj meg és írd meg).
