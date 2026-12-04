# F262 jelentés — A szó eredetének közös kiolvasója

**A szerkesztő szava:** „Minden együtt / két gépes” (2026-12-04, chat; DT1042; az indításra: „Igen, indítsd”) — a mért eredmény: a kiolvasó a mért számokat adja (saját vers H2416 449, H5315 683, H8415 35, G4151 351, G5590 96; OSHL-család tag / új vers H2416 6 / +254, H5315 2 / +3, H8415 1 / +0), a `scan` kimenete a négy ANTROP-szóra bájtra azonos, 20 teszt zöld, a részleges kapu 0 HIBA (VPS, 34 perc).

## Mérce
A gépi teszt azt védi, hogy a kiolvasó a táblák mai tartalmából a mért számokat adja és nem ítél; azt nem, hogy egy kutató a forrásonként külön sorokból jól olvassa ki, mi a szó valódi eredete (a Strong és az OSHL néha ellentmond, a címke csak „közös gyök”), és a görög lemma-kötés a homonim szavakat egybeteheti (a Strong homonima-indexes származtatását külön sorba teszi, a családba nem számítja).

## A menet
- Brief: F262 (a számfoglalás 261 helyett 262-t adott). Kód: `eszkozok/szo_eredet.py`, `eszkozok/lekerdez.py eredet <Strong>`, teszt: `eszkozok/teszt_szo_eredet.py`. A generátor, a szerepmátrix, a `jeloltek.tsv` nem változott; a gyökcsalád nem jelölt.
- Gép: a VPS; `push_elott.py --reszleges` a venv Pythonjával, 0 HIBA. Az első futás E26-on bukott (a brief a main-en még ki nem osztott helyőrzőkre hivatkozott); javítva, az újrafutás zöld.

## A független ellenőr leletei és a javítás (ELTÉRÉS: 8 tétel az első körben)
| lelet | javítás |
|---|---|
| H3: többgyökű héber szónál (62 Strong-szám) összefolyt család, hamis tagszám (H6030: „12 tag, +1025”) | gyökönként külön családsor, egyedi tagok; H6030: 3 család, n=10 |
| H2a: 145 szócikknél a „from” módosítóval („from the plural of H…”, „the root of”, „active participle of”) nem ismert fel | a „from” után módosító szavak megengedettek |
| H2b: a „from the same as” (301 szócikk) származtatásként állt | egyéb viszony lett, a brief szerint (a brief 2. pontja ezt kimondta; technikai javítás) |
| H4: a görög kötés eldobta a Strong homonima-indexét (`ειμι.1`) | az indexes hivatkozás külön „nem eldönthető” sorba kerül, a tagszámba és az új versekbe nem számít (G1510: G0549 ἄπειμι „menni” kint) |
| H5a/H5b: Thayer-fej 15/40 hamis negatív, 6 hamis pozitív; LSJ 13/40 zaj | a fej mélység-tudatos kinyerése, lezáratlan zárójel kezelve, eredet-jellegű szűrő (görög/héber szó vagy kulcsszó; „but”, „imperfect”, „Winer”, szám kizárva); heurisztika, a zárójel szó szerint áll |
| H7: tulajdonnév-jelölés | héberül csak ha az OSHL minden szófaja Np; görögül nagybetűs lemma is jelöl |
| B1: brief fejléc | `allapot: fut`; döntéshivatkozás DT1041/DT1042 (a main-en kiosztva) |
| H9: a `scan` bájt-azonosság | futtatva az eredeti `lekerdez.py`-val (git HEAD-ből) a négy ANTROP-szóra: azonos (451, 685, 353, 98 sor) |

Az ellenőr két „hamis pozitívja” (G0076 Ádám, G2424 Jézus) a Thayer-fejben valódi névmagyarázat (etimológia), ezért a teszt nem tekinti hibának.

## Újraellenőrzés (2. kör, ELTÉRÉS: 2 tétel) és javítás
- H2a túllőtt: a módosítós „from”-ból kb. 84 („from a root corresponding to”, „the same root/form as”, „akin to”) nem származtatás volt → kizárva, egyéb viszonyba kerül (teszt: H0147, H0303, H1901 mintái).
- H5b: az LSJ-fej zárójele csak görög szóval kezdődhet és nem tartalmazhat számot (forráshely-hivatkozás); a maradék zaj (pl. „ἔχοισθα cod.”, „ἔρχω as barbarism”) heurisztikai határ, lejjebb.
- A Thayer-oldalon a 40-es mintán 0 hamis negatív, 4–5 hamis pozitív maradt (alakváltozat-, szövegkritikai jegyzet); a kimenet a zárójelet szó szerint adja.

## Nyitva marad (egy-egy sor, állapottal)
- `MUNKAMENET.md` B4 parancslista: az `eredet` alparancs nem került bele — **integrátorra vár** (mindig betöltött fájl: új szabály csak régi kivételével; a brief külön lépésre tette).
- Az olvasó szókártyájának (`olvaso_szerver/lekerdezesek.py`) saját gyökcsalád-számítása — **integrátorra vár** (összevonás a kiolvasóra; külön tétel, a brief hatókörén kívül).
- Thayer-fej zárójel-kinyerés: ~4–5 hamis pozitív / 40 szó (alakváltozat-, szövegkritikai jegyzet) — **integrátorra vár** (heurisztika; a kimenet szó szerint adja a zárójelet; pontosítás a P6b-ben, ha a lap megjeleníti).
- LSJ-fej: a kiírt sorok ~egyharmada nem eredet (pl. „ἔχοισθα cod.”) — **integrátorra vár** (ugyanez; harmadik ellenőri kör az integrátor döntése szerint nem indul).
- Elöljárószó-családok (G1537 ἐκ: 104 tag) „közös gyök” címkével — **elvetve indokkal**: az adat szerint helyes; a lapon szűrés a P6b megjelenítés kérdése.
- A `scan` bájt-azonosságot az ellenőr nem tudta megismételni — **javítva**: én futtattam az eredeti `lekerdez.py`-val (git HEAD), a négy ANTROP-szóra azonos; a teszt a versszámot védi, a bájt-egyezést nem (**integrátorra vár**, ha kell kapu).
- Görög tulajdonnév-jelölés: a nagybetűs lemma is jelöl (mellékhatás: G0001 Ἀλφα) — **elvetve indokkal**: jelölés, nem szűrés; kis zaj.
