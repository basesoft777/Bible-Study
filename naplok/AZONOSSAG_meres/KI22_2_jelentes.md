# 241 KI22.2: azonosságpróba és a négy szám, jelentés (2026-12-22)

**Mért lelet:** a cikk és az olvasó magyar szótári szövege ma 13 586 szakaszon tér el (Thayer 2046, BDB 11 540). A 17 rögzített próbahelyen 0 az eltérés; a 107 SECE-javítás teljes főpróbája átment.

Modell: a terv, az ellenőrzés és az utójavítás `claude-opus-5-6`; a kód nagy része `claude-sonnet-5-6` (alágens). Állapot, ha más nincs írva: `c666ad894`.

**Ellenőrzés:** egy független ellenőri kör futott (`KI22_2_ellenor.md`, szó szerint), 8 eltéréssel. Mind a 8 javítva, az ellenpéldák egységtesztként állnak. Második kör nem futott, a kapitány döntése szerint (D46 4.); a javítást a tesztek és a főpróbák igazolják.

## Próbák

| Próba | Parancs | Eredmény |
|---|---|---|
| Rögzített próbahelyek | `teszt_azonossag.py --probahelyek naplok/F241_EGYADAT_probahelyek.tsv` | 17-ből 17 egyezik, kód 0 |
| Ismert rossz helyek a javítótáblából | `minta.py --rossz` | 595-ből 592 angol R, magyar R, cikk J, olvasó R; 3 helyen a cikk is R (lent) |
| Jó helyek, véletlen minta | `minta.py --jo 241` | 500-ból 496 mind a négy rétegben J |
| Jó helyek, másik mag | `minta.py --jo 31337` | 500-ból 492 mind a négy rétegben J (a `fa522863d` előtt mérve; az a módosítás ezt az utat nem érinti) |
| SECE-lánc, mind a 107 javítás beírva, a minőségőrrel | `foproba.py sece` | adat, cikk, olvasó 107/107; MINŐSÉGŐR: OK; kód 0 |
| Ugyanez vak minta nélkül | `foproba.py sece --minta-nelkul` | a négy szám jó, a minőségőr buktat, kód 1 |
| SECE-lánc a KI23.1 beolvasztójával és naplójával | `foproba.py sece --beolvaszto` | a két tanúval igazolható 94 csere: 94/94; MINŐSÉGŐR: OK; kód 0 |
| SECE-lánc, egy sor kihagyva | `foproba.py sece --kihagy 40` | 106/107 mindhárom rétegben, a hely megnevezve, kód 1 |
| Thayer-lánc, 708 javítósor | `foproba.py thayer` | magyar 708/708; cikk 692/704 (4 nem jelenik meg); olvasó 686/708; kód 1 (lent) |

A próbahely-lista két `?` értéke: a 3. sor (H8034) cikkben R, a 8. sor (SECE G2671) cikkben J.

A 3 rossz hely, ahol a cikk is R: H3372 (a hibás hivatkozás a szócikkben máshol jogosan is áll, a `--hely` ezt nem különbözteti meg); H0056 és H6340 (jelöletlen héber szám, a következő pont).

A jó helyek eltérései mind `H`: a mérő jelezte, nem fogadta el őket. A megnézett okok: a javítótábla átírta a hivatkozást (H1097, H6680, H6340); a lapgenerátor elhagyja a Thayer-fej 2. és későbbi szakaszát (G2274); az angol szakasztáblában nincs ott a hely (H4196, H5997); „Phi 1:22” a Filemon helyett (G3578, ismert hiba); a „H.” kiadásjel, illetve a „^” megszakítja az olvasást (H6205, H7549: a mérő korlátja). Háromnak az okát nem néztem végig: G0966, G4906, G5342.

## Károli-számozás a cikkben (a kapitány kérte)

`minta.py --szamozas`: hány BDB-hivatkozás áll a cikk szövegében jelölés nélküli héber számmal, ahol a `Karoli_versmegfeleltetes.tsv` más Károli-számot ad.

| Kör | Biztosan héber szám | Károli-számként is olvasható |
|---|---|---|
| Minden BDB-szócikk (8090) | 3 | 6 |
| HAMART-001 kártyái (10 szó) | 0 | 1 (H0056, Ézs 3:26) |
| ISTENTISZT-001 kártyái (2 szó) | 0 | 0 |

A második oszlopban a szám a Károliban is létező vers, ezért gépileg nem dönthető el, hogy melyik számozás. Két további, ismeretlen könyvű hely nincs beszámolva. **Javítás nem történt; külön tétel.**

## Leletek más taskoknak

1. **KI23.2:** a főpróba szerint a lánc zárható, ha a javítótábla sorai az adattal együtt kikerülnek, és a kivett sorok a lánc kiegészítő naplójában állnak (különben a minőségőr M2 mércéje bukik). A 107 sorból 94-hez talált a gépi keresés két tanút (Macula és TAHOT ugyanazon versében); a maradék 13-hoz a gazdának kell tanút hoznia.
2. **Minden BDB- és Thayer-lánc:** ha a javított helyhez még él a `szotar_hu_javitas` sora, a lapgenerátor „elavult javítósor” hibával megáll, és a cikk `H`.
3. **KI23.4:** a terv 1932 eltérő Thayer-szakaszt vár, a mért érték 2046. A két szám összefér: 1916 helyen más a szöveg; a cikk 130 szakaszt hagy el, ebből 16-nak a szövege is más (1916 + 16 = 1932), 114 azonos szövegű, de a cikkben nem látszik. A főpróba 22 olyan elírást jelzett, amely az angolban is áll (pl. „Verfiuchung”, G2671), ezért a magyar javítása önmagában nem elég.
4. **KI23.4, lap:** a G4098 kártyáján a javítás és a takarítás után is „Mt 13:5,;” marad.
5. **KI23.5:** a `szotar_hu_javitas` H1097-sora („4Móz 14:16” → „Ez 14:16”) valószínűleg téves: a BDB mondata „(in Num 14:16 מִבִּלְתִּי)”, tehát egy másik szóalakot idéz. Nem javítottam.
6. **KI23.6:** a BDB 11 540 eltérésében benne van a lap Károli-számozása is; a 0 eltéréshez ezt a közös modulnak kezelnie kell.

## Korlátok

- **A főpróbák vak mintájában az ítélet gépi „jo”:** a bekötést igazolják, a javítások tartalmát nem.
- **Mi futott valódi renderelővel:** a SECE, a Thayer és két BDB-eset (H0423, H0349); LSJ, törlő és visszavont csere csak egységteszttel.
- **Helyes javítás is kaphat `H`-t:** a teljes Thayer-főpróbán 11 ilyen cikkhely maradt (pl. G0321, G2853, G5037, G0240), mert a lap a környezetet is átírja, vagy ugyanott több javítás fut. Ezeket a lánc gazdája kézzel nézi meg.
- Ahol a napló nem a BDB, Thayer, SECE vagy LSJ szövegét írja (`versszam`, `karoli_alak`, `homonim`, a `tobbi` egy része), nincs mérő: az ilyen sor bukás.
- A kiadott lapot a mérő nem méri. A tanú (TAHOT, TAGNT) csak jelzés.
- A rögzített állapot kivonata a gép ideiglenes mappájában marad (`azonossag_<sha>`, kb. 440 MB).
