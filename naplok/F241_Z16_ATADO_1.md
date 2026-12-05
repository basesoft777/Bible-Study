# F241 Z16 — átadó az 1. gazdától (2026-12-05, kontextus-csere 257 ezernél)

**Állapot: a 48 + 5 tételből 18 javítva az első kötegben (0ee222d8, pusholva), 2 besorolva (Új 3, Új 5), a többi nyitott. Kapu még nem futott, PR még nincs.**

Ág: `claude/f241-z16-teremt001-javitokor` (a main 4592d666-ján). Modell: claude-opus-5-5. Gép: VPS.

## Amit olvass
1. `naplok/F241_Z16_terv.md`: a gyökér-terv, a tételek gyökerenként. A kész tételeket a következő gazda jelölje `[x]`-re (az első köteg: O2, O4, O13, O14, O18, O29, O34, O37, O42, O83, O85, O86, O90, O99, O101, O103, Új 2; Új 3 és Új 5 `[–]`).
2. `naplok/F241_Z16_cserek.txt`: minden sablon- és névtábla-csere egy helyen; az eszköz `python naplok/F241_Z16_csere.py --ir` alkalmazza (idempotens), és megírja a `naplok/F241_Z16_mondatok.tsv`-t (tétel · régi a main-ről · új · hol). A végső `naplok/F241_Z16_mondatok.md` ebből készül.
3. A brief: az integrátor indító üzenete (DT-F241z15c (a)); a döntésfájl `~/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md` (2026-12-05-i sor még nincs).

## Munkamód, amit kitapasztaltam
- **Generálás:** `python3 eszkozok/gepsor.py futtat -- <gen.sh> <kimenet>`, a gen.sh: `PARDES_DB=/home/biblialex/pardes/pardes.db ~/py311/bin/python eszkozok/general.py --cel lexikon2 --id <ID> --kimenet <mappa>`; egy lap kb. 40 mp, a három 2 perc 20 mp. A Z15 sorszámai a mai (1329 soros) TEREMT-001 lapra illenek.
- **Az alap (javítás előtti) három lap** a main 4592d666-ról generálandó újra a scratchpadbe (az enyém nem marad meg); a visszaesés-kapu a `lexikon/`-hoz mér.
- **Kontextus:** a lapot NE diffeld egészben (a 2. tábla sorai 1–2 ezer karakteresek; én ezzel égettem el 100 ezer tokent). `grep -n` a kulcsszóra, `cut -c1-300`.
- **Sablon-paraméter szigorú:** a leírt paraméter mind szerepeljen a mondatban, és a hívó pontosan ezeket adja (`szoveg.sablon`, SablonHiba). Paraméter elhagyásakor a hívót is javítani kell (így tettem: `e2.hatokor`/`e2.ubs_magyarazat` `elofordulas.py`, `s4.p12.hatokor` `szotari_nave.py`, `s9.tanu.forras.*` `hatastortenet.py`).
- A lapgen-tesztek a régi szövegeket várhatják: a teljes tesztsor még nem futott; a régi mondatot váró teszt igazítandó (a szándékolt változás), nem a mondat.

## A nyitott tételek: a döntéseim és a helyük (technikai döntés, DT920)
**G1 (2. szakasz, `megjelenites/md/elofordulas.py`, sablon `e2.jelentes.nincs_cimke`, `e2.dbh.*`, `e2.ubs.*`):**
- O39/O77: a címke nélküli BDB-pontnál (H8415 2. pont) a cella ne a nyers „2:”-t adja: a pont saját magyar szövegének első glosszája (`adat/bdb_szakasz_hu.tsv`; a teljes szócikkben „(mély) tenger, amely elborítja Tírust…”) vagy, ha nincs, „a szótár 2. jelentése (rövid megnevezés nélkül)”. Ugyanez a 4.2 listán („2. *(külön meghatározás nélkül)*”, `bemenet/kartya_lap` / `gerinc`). A 4.7 „3 helyen nincs hozzárendelés” (`s4.p9.nincs`) → „3 helyhez a szótár nem rendel jelentést”.
- O38 + Új 6: az UBS-cella (`e2.dbh.egyik_sem.okkal` + `e2.dbh.ok.*` + az „ószövetségi hely;” előtag) egy olvasói mondat legyen, pl. „— *(a héber szótár (DBH) ezt a verset nem idézi)*”; a „..)” a `{okok|; }.` + az ok saját pontjából jön, a nagy „Ehhez” a pontosvessző utáni sablonkezdésből. Előbb nézd meg, miért `szamozas_elteres` a Jób 38:16 (Károli és MT számozása ott azonos).
**G2:** kész.
**G3 maradék:** O113 (12./Kolofon forrástábla: „Funkciókapcsolók táblája”, „Szótári pontok rendje”, „Tiltott fordulatok listája”, „Tematikus index döntései” — belső munkatáblák; javaslat: a Kolofon forrástábla csak külső forrást és nyílt adatot soroljon, a belső táblákat egy sor foglalja össze); O114 (`kolofon.mezo.sablon_verzio` „v14” sor el; a kiadatlan lapon a Státusz/Kiadás/modell három azonos értéke egy sorba); O117 (az LSJ-sor „`lexica` repó” el; az angol licencmondatok a licenc kötelező szövegei — a szerkesztőre/integrátorra: maradnak-e, egy magyar bevezető sorral); O119 (a hivatkozás szövege ne fájlnév; nézd meg, hol áll látható szövegként `TEREMT-001_KIZARASOK.md`, `ALVIL-001_TUDOMANYOS.md`).
**G4:**
- O3: `fej.hatar` és a tágabb kör sora: `{kriterium}` mondatkezdő nagybetűvel (`szoveg.mondatkezdo`) és záró ponttal, ha nincs.
- O24: `d13.egyen.torzs` „…A kizárt helyek mellékletében is.” → „A versek a kizárt helyek mellékletében is szerepelnek.”
- O43: az új `e2.ubs_magyarazat` már nem ismétli a nevet (kész, ellenőrizd a lapon).
- O46: `k3.forras` „**A jelölés forrása:** A szavak keresése: 98 · …” → mondat: „A vizsgált versek közül 98 a szavak keresésével, 2 szerkesztői felvetésből került a vizsgálatba.” (az elemek összerakása `md/kizart.py`).
- O51/O21: a döntésnapló indokaiban (`adat/jeloltek.tsv`, motívumadat) „a(z) X”: a generátor a megjelenítéskor oldja fel a névelőt a következő szó kiejtése szerint (a „(mecólá…” → „a”), általánosan; a „csoportjának szava” és az „ἄβυσσος-t” adatszöveg — az `adat/olvasoi_indoklasok.tsv` (B76) javítótáblája való rá; ez motívumadat: kérdés az integrátornak, vagy egy sor indokkal.
- O88 + az 5. szakasz görög cellája: ha az alak = a lemma, „ἄβυσσος (abüsszosz)”; különben egységesen „ἀβύσσου (abüsszú), szótári alakja ἄβυσσος (abüsszosz)” (`s5.gorog.szoveg`, `.potlas`).
- O108: a Glossa Ordinaria sor: ha a `mu` a tanú nevével kezdődik, ne ismételje; kor: a Glossa forrásnál „12. sz.” (konfig), és a cím „Ókori és középkori értelmezők”, ha van középkori sor (`md/hatastortenet.py`).
- Új 4: az 5. szakasz „Septuaginta-igehely” oszlopa „Zsolt 35:7” alakban (az oszlopfej mondja, hogy Septuaginta-számozás); `md/lxx.py`.
**G5 (+ kapu):**
- O49 + Új 1: a 3. szakasz táblájában a minden sor végén álló azonos mondat („A motívumba csak az a hely tartozik…”) a generátorban egyszer, a tábla alatt („Minden esetre érvényes: …”); a „Miért került a vizsgálatba” és az „Az indok N versre vonatkozik; közülük az első szerepel itt” kétszer mondja ugyanazt: a `k3.indok.osszesito` előtag elhagyható. **Kapu:** ugyanazon oszlop ≥3 cellájában azonos, ≥8 szavas mondat = bukás (a `ismetles.py` mintájára, a lapgen-kapuk közé).
- O57: a Jel 21:1 cella „címke: indok” egymásra rakása; a `bemenet/kereszthiv.cimke_ismetles()` mintájára a címke-előtag elmarad, ha az indok a címke szavait tartalmazza.
- O32: `s6.olvasoi` és `s8.olvasoi`: a „**Következtetés:**” újramondás helyett egy mondat („16 helyhez, a helyek 37%-ához…”).
- O70: 4.3 csak hiány + TWOT-szám: „A Theological Wordbook of the Old Testament a szót a 2495a. szócikkben tárgyalja.”, a „nem szerepel” mondat el.
- O71: a 30/35 arány: a 4.5 LXX-híd bevezetője és „A Septuaginta hídja” (nézd meg: rés vagy generált) utaljon az 5. szakaszra, ne ismételje.
- O10, O44: előbb nézd meg, generált-e a 10. szakasz „Mit jelent ez a négy szint?” része és a 2.1 prózája; ha kézi próza, besorolás „kézi próza, jelezve”.
**G6:** O52 (a példák kanonikus sorrendben: `szamitas/kizarasok.py` és az 1.3/3. okok példái, `bemenet/konyvek`); O66 (a BDB-idézet kiemelése a számozás-átváltott helyen, `bemenet/kartya.kiemel`); O74 (a 4.5 tábla a motívum saját szavát a motívum írásképével adja; a „rahab” ↔ „rachav” az adat indoklásáé: jelzés); O78 (BDB-rövidítések feloldása: `bemenet/kartya.rovidites`); O82 (πόντος: kisbetűs LXX-szó tulajdonnévi Strong-számhoz ne kapcsolódjon, `szamitas/lxx.py`; N249); O105 („[Sefaria] ” előtag el, a csupa nagybetűs cím mondatkezdő alakra; az angol cím magyarítása adat: jelzés).
**G7:** O33 (a lábjegyzetjel ne „2.1” legyen; `lj_fej`/`lj` a `md/iro`-ban, pl. „[1]”), O110 (`irod.hogyan` kiadatlan lapon: „A szócikk még nincs kiadva, ezért még nem idézhető; az idézési forma a kiadással kerül a Kolofonba.”).

## Talált hiba (a futó munkában javítva)
- 9. szakasz, Újszövetség bevezető: „Az összevetett Az 1 görög szócsalád közül” — az új `s9.usz.bevezeto` javítja.
- „Ugyanez a szó Genezis könyvének…” (névelő nélkül) — az új `s9.usz.fejlec.lxx` javítja.

## Hátra (a kész-feltétel)
A fenti tételek; gépi kapu a belső munkaszóra (a `szokincs.py` mellé: tiltott szólista a látható sablonszövegen — lánc, szónézet, lelet, ajánlás, nincs hozzárendelés, „szerkesztői döntés, 20”, `.md` a látható szövegben, „grammatikai szavak”) és a sablonmondat-ismétlésre; `naplok/F241_Z16_mondatok.md`; `naplok/F241_Z16_jelentes.md` (első sor a mért lelet számmal; a másik két lap minden változása felsorolva); visszaesés-kapu a három lapra; a teljes lapgen-tesztsor a gépsorban (`--kizarolagos`); `push_elott.py` a venv Pythonjával; PR `F241.Z16: …`; `/code-review high`, független ellenőr, legfeljebb egy `/elteres`.
