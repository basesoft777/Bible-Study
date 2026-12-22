# 241 KI22.2: azonosságpróba és a négy szám, jelentés (2026-12-22)

**Mért lelet:** a cikk és az olvasó magyar szótári szövege ma 13 586 szakaszon tér el (Thayer 2046, BDB 11 540). A 17 rögzített próbahelyen 0 az eltérés; a 107 SECE-javítás teljes főpróbája átment.

Modell: a terv, az ellenőrzés és az utójavítás `claude-opus-5-6`; a kód nagy része `claude-sonnet-5-6` (alágens). Állapot, ha más nincs írva: `c666ad894`.

**Ellenőrzés:** egy független ellenőri kör futott (`KI22_2_ellenor.md`, szó szerint), 8 eltéréssel. Mind a 8 javítva, az ellenpéldák egységtesztként állnak. Második kör nem futott, a kapitány döntése szerint (D46 4.); a javítást a tesztek és a főpróbák igazolják.

## Próbák

| Próba | Parancs | Eredmény |
|---|---|---|
| Rögzített próbahelyek | `teszt_azonossag.py --probahelyek naplok/F241_EGYADAT_probahelyek.tsv` | 17-ből 17 egyezik, kód 0 |
| Ismert rossz helyek a javítótáblából | `minta.py --rossz` | 595-ből 538 angol R, magyar R, cikk J, olvasó R; 42 helyen a cikk H; 15 helyen a cikk is R (lent) |
| Jó helyek, véletlen minta | `minta.py --jo 31337` | 500-ból 480 mind a négy rétegben J; a többi H, téves R nincs |
| SECE-lánc, mind a 107 javítás beírva, a minőségőrrel | `foproba.py sece` | adat, cikk, olvasó 107/107; MINŐSÉGŐR: OK; kód 0 |
| Ugyanez vak minta nélkül | `foproba.py sece --minta-nelkul` | a négy szám jó, a minőségőr buktat, kód 1 |
| SECE-lánc a KI23.1 beolvasztójával és naplójával | `foproba.py sece --beolvaszto` | a két tanúval igazolható 94 csere: 94/94; MINŐSÉGŐR: OK; kód 0 |
| SECE-lánc, egy sor kihagyva | `foproba.py sece --kihagy 40` | 106/107 mindhárom rétegben, a hely megnevezve, kód 1 |
| Thayer-lánc, 708 javítósor | `foproba.py thayer` | magyar 708/708; cikk 692/704 (4 nem jelenik meg); olvasó 686/708; kód 1 (lent) |

A próbahely-lista két `?` értéke: a 3. sor (H8034) cikkben R, a 8. sor (SECE G2671) cikkben J.

- **A 42 H a cikkben:** a héber szám Károli-párja nem ismert: a versmegfeleltető tábla cellája üres vagy vitatott, és a vers szövege sem dönt (rövid vers, vagy ismétlődő szomszédos versek). A táblát a KI23.13 tölti ki; utána ezek mérhetők.
- **A 15 hely, ahol a cikk is R:** 14 helyen a cikk a javított hivatkozást jelöletlen héber számmal írja, és a Károliban az más vers (H0056 Ézs 3:26, H0926 Préd 5:1, H1272 1Sám 21:11, H1300 Ez 21:15, H5197 Ez 21:2, H6340 Jóel 3:3, H6440 4Móz 17:3 és 17:5, H7131 4Móz 17:14, H7200 1Móz 32:31, H7307 Préd 2:17, H8539 Préd 5:7, H2086 Mal 3:19, H3318 4Móz 17:23). A 15. a H3372: a hibás hivatkozás a szócikkben máshol jogosan is áll, a `--hely` ezt nem különbözteti meg.
- **A 20 nem J jó hely:** 13 az ismeretlen Károli-pár miatt; a többi megnézett oka: a javítótábla átírta a hivatkozást (H6340), az angol szakasztáblában nincs ott a hely (H4196, H5997), „Phi 1:22” a Filemon helyett (G3578, ismert hiba), a „^” megszakítja az olvasást (H7549: a mérő korlátja). A G4906 és a G5342 okát nem néztem végig.

## Vak próba (a kapitányé)

- **1. kör:** 5 helyből 1 hamis J a cikk oszlopában. Ok: a mérő a Károli-számot csak a tábla kitöltött mezőiből ismerte, üres mezőnél hallgatott. Mellékes: téves riasztás a kétszer álló SECE-elemnél (G3474), javítva.
- **2. kör:** 7 helyből 2 hamis J, ugyanott. Ok: az üres mezőnél a szócikk szavának jelenléte igazolta a számot, de eltolt fejezetben a szó mindkét versben állhat.
- **A mai szabály:** kitöltött mező (ha a vers szövege mást mond, H) → a KI23.13 `ures_igazolt.tsv` listája → a héber vers egész szókészlete a TAHOT-ban → különben H. A Macula `karoli` oszlopa nem forrás.
- **Az olvasó „Versszámozás: … = Károli …” megjegyzése** hamis J-t adhatott volna, ha a hivatkozás a szövegből kiesik. Kizárva, teszttel.
- **3. kör:** 52 helyen hamis J nincs. Mellékes: téves R a „van d. H.” (van der Hooght kiadása) melletti számoknál (H6778), mert a mérő ezeket is héber számnak vette. Javítva: ez a szám Károli-számként mérendő, a mellette álló fő hivatkozás párja szerint. A szabály a kiadásnév előtti és utáni, a vesszős és pontosvesszős, a több kiadásnevet felsoroló alakra, valamint Baer és Ginsburg saját számaira is áll. A „van d. H.”-t említő szócikkekben 99 ilyen szám van: 90 rendben, 9 nem dönthető el, R nincs; a teljes adaton 120. Az előző fejhez képest az 595-ös mintán csak a H6778, az 500-ason csak a H6205 változott, mindkettő jóra.
- **Záró futás (`fee226bd7`):** 52 vak helyen hamis J nincs, a két pontosvesszős hely J. A mérő kódja azóta nem változott.

## Károli-számozás a cikkben (a kapitány kérte)

`minta.py --szamozas`: hány BDB-hivatkozás áll a cikk szövegében jelölés nélküli héber számmal, ahol a `Karoli_versmegfeleltetes.tsv` más Károli-számot ad.

| Kör | Biztosan héber szám | Károli-számként is létező vers | Nem mérhető (a pár nem ismert) |
|---|---|---|---|
| Minden BDB-szócikk (8090) | 39 | 224 | 9897 |
| HAMART-001 kártyái (10 szó) | 0 | 6 | 98 |
| ISTENTISZT-001 kártyái (2 szó) | 0 | 0 | 26 |

A második oszlopban a jelöletlen szám a Károliban is létező vers, ezért az olvasó rossz versre jut, de gépileg nem zárható ki, hogy a lap már átszámolta. A „nem mérhető” oszlop miatt az első kettő alsó becslés; a KI23.13 után újramérendő. **Javítás nem történt; a cikk számozása külön tétel.**

## Leletek más taskoknak

1. **KI23.2:** a főpróba szerint a lánc zárható, ha a javítótábla sorai az adattal együtt kikerülnek, és a kivett sorok a lánc kiegészítő naplójában állnak (különben a minőségőr M2 mércéje bukik). A 107 sorból 94-hez talált a gépi keresés két tanút (Macula és TAHOT ugyanazon versében); a maradék 13-hoz a gazdának kell tanút hoznia.
2. **Minden BDB- és Thayer-lánc:** ha a javított helyhez még él a `szotar_hu_javitas` sora, a lapgenerátor „elavult javítósor” hibával megáll, és a cikk `H`.
3. **KI23.4:** a terv 1932 eltérő Thayer-szakaszt vár, a mért érték 2046. A két szám összefér: 1916 helyen más a szöveg; a cikk 130 szakaszt hagy el, ebből 16-nak a szövege is más (1916 + 16 = 1932), 114 azonos szövegű, de a cikkben nem látszik. A főpróba 22 olyan elírást jelzett, amely az angolban is áll (pl. „Verfiuchung”, G2671), ezért a magyar javítása önmagában nem elég.
4. **KI23.4, lap:** a G4098 kártyáján a javítás és a takarítás után is „Mt 13:5,;” marad.
5. **KI23.5:** a `szotar_hu_javitas` H1097-sora („4Móz 14:16” → „Ez 14:16”) valószínűleg téves: a BDB mondata „(in Num 14:16 מִבִּלְתִּי)”, tehát egy másik szóalakot idéz. Nem javítottam.
6. **KI23.5, H7725:** a cikk a Jób 40:4-et jelöletlen héber számmal írja; a vers szövege szerint a Károliban ez a 39:37. A jelzés az utolsó javítással került a listára, okát nem néztem végig.
7. **KI23.6:** a BDB 11 540 eltérésében benne van a lap Károli-számozása is; a 0 eltéréshez ezt a közös modulnak kezelnie kell.

## Korlátok

- **A főpróbák vak mintájában az ítélet gépi „jo”:** a bekötést igazolják, a javítások tartalmát nem.
- **Mi futott valódi renderelővel:** a SECE, a Thayer és két BDB-eset (H0423, H0349); LSJ, törlő és visszavont csere csak egységteszttel.
- **Helyes javítás is kaphat `H`-t:** a teljes Thayer-főpróbán 11 ilyen cikkhely maradt (pl. G0321, G2853, G5037, G0240), mert a lap a környezetet is átírja, vagy ugyanott több javítás fut. Ezeket a lánc gazdája kézzel nézi meg.
- Ahol a napló nem a BDB, Thayer, SECE vagy LSJ szövegét írja (`versszam`, `karoli_alak`, `homonim`, a `tobbi` egy része), nincs mérő: az ilyen sor bukás.
- A kiadott lapot a mérő nem méri. A tanú (TAHOT, TAGNT) csak jelzés.
- A rögzített állapot kivonata a gép ideiglenes mappájában marad (`azonossag_<sha>`, kb. 440 MB).
