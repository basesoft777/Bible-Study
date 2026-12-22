# 241 KI22.2: azonosságpróba és a négy szám, jelentés (2026-12-22)

**Mért lelet:** a cikk és az olvasó magyar szótári szövege ma 13 586 szakaszon tér el (Thayer 2046, BDB 11 540). A 17 rögzített próbahelyen 0 az eltérés.

Modell: a terv, az ellenőrzés és az utójavítás `claude-opus-5-6`; az első kódváltozat `claude-sonnet-5-6` (alágens). Állapot, ha más nincs írva: `c666ad894`.

## Próbák

| Próba | Minta | Eredmény |
|---|---|---|
| Rögzített próbahelyek | 17 | mind egyezik |
| Ismert rossz helyek: `adat/szotar_hu_javitas.tsv`, minden igehely → igehely sor | 595 | 594 a várt mintát adja (angol R, magyar R, cikk J, olvasó R); 1 nem (H3372, l. a korlátoknál) |
| Jó helyek, véletlen minta a `bdb_vers_jelentes` és a `thayer_vers_jelentes` táblából (mag: 241) | 500 | 496 mind a négy rétegben J |
| Ugyanaz, másik maggal (31337) | 500 | 493 mind a négy rétegben J |

A két `?` a próbahely-listán: a 3. sor (H8034) cikkben R, a 8. sor (SECE G2671) cikkben J.

A jó helyek 11 eltérése (`H`, tehát jelzett, nem elfogadott hely):
- **7 helyen csak a cikk hiányos.** A megnézett okok: a javítótábla átírta a hivatkozást (H1097, H6680), illetve a lapgenerátor elhagyja a Thayer-fej 2. és későbbi szakaszát (G2274). A többi négyet (G0966, H6340, G4906, G5342) nem néztem végig.
- **2 helyen az angol szakasztáblában nem áll a hely** (H4196, H5997); a magyarban, a cikkben és az olvasóban igen.
- **G3578 (Filem 1:22):** a szövegben „Phi 1:22” áll, ami Filippinek olvasható: ez az ismert Filemon-hiba, a jelzés helyes.
- **H6205 (2Móz 20:21): a mérő korlátja.** A szöveg „Exod 20:18 (Gi; van d. H. 20:21)”; a „H.” kiadásjel megszakítja a könyv öröklését, ezért a hely kétes.

## Leletek más taskoknak

1. **KI23.4:** a terv 1932 eltérő Thayer-szakaszt vár, a mért érték 2046. Az eltérés 1916 helyen más szöveg, 130 helyen pedig a cikkben nincs meg a szakasz: a `thayer_fa` a fejnek csak az első sorát viszi tovább.
2. **KI23.6:** a BDB eltéréseiben benne van a lap Károli-számozása is („18:33 (héber számozás: 19:1)”), tehát a 0 csak akkor érhető el, ha az olvasó is így mutatja, vagy a közös modul ezt leválasztja.
3. **KI23.5:** a `szotar_hu_javitas` H1097-sora („4Móz 14:16” → „Ez 14:16”) valószínűleg téves. A BDB mondata „(in Num 14:16 מִבִּלְתִּי)”, tehát épp egy másik szóalakot idéz. Nem javítottam.

## Korlátok

- **A lánc-mód (`--negy-szam`) valódi naplón nincs kipróbálva**, mert a KI23.1 naplója még nem létezik. Egységtesztek fedik, a KI23.1 közölt formája szerint.
- **A minőségőr (KI22.14) nincs bekötve:** a hívás megvan (`minosegor`), a hiánya buktat, ezért a lánc-mód ma mindig 1-gyel lép ki.
- Azokra a láncokra, amelyek nem a BDB, Thayer, SECE vagy LSJ szövegét írják (`versszam`, `karoli_alak`, `homonim`, `tobbi` egy része), nincs mérő: a napló ilyen sora bukás.
- Ha a hibás hivatkozás a szócikkben máshol jogosan is áll (H3372), a `--hely` a javítás után is R.
- Ha a megjelenítés átírja a csere környezetét, a lánc-mód H-t ad, nem hamis J-t.
- A kiadott lapot a mérő nem méri.
- A tanú (TAHOT, TAGNT) csak jelzés: a szótár olyan verset is idéz, amelyben a szó maga nem áll (az első 250-es BDB-mintában 27).
- A rögzített állapot kivonata a gép ideiglenes mappájában marad (`azonossag_<sha>`, kb. 440 MB).
