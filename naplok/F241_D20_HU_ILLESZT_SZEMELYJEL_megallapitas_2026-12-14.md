# F241-D20 · HU-ILLESZT-SZEMELYJEL — megállapítás és javítás (2026-12-14)

**Mért lelet:** 21 sor, 14 Strong. Az `adat/bdb_szakasz_hu.tsv`-ben ennyi szakasz kezdődött a magyar alaklista nyelvtani személyjelével („1. egyes szám …”) a valódi jelentés helyett. A javítás után a számláló 0. A tábla 15 Strongjának 40 sora változik, mind szöveg-áthelyezés; a többi 36 581 sor bájtra azonos.

Alap: a szerkesztő 2026-12-14: „Amit lehet párhuzamosítsunk és inditsunk.”. Gazda: Opus 5.5; kódolás: Sonnet-alágens; indító: az orkesztrátor.

## Ok

A magyar–forrás szakaszillesztés (`eszkozok/bdb_jelolt/hu_illeszt.py`) a magyar alaklista személyjelét szakaszjelnek vette. A `NYELVTANI_HU` szűrő megvolt, de három hiba miatt nem védett:

1. A héber-tartománya (`֐-׿`) a prezentációs alakot (U+FB2A/FB2B, שׁ/שׂ) nem fogta: H7592, H7760, H7911, H7931, H8354.
2. Az előtte-környezetből hiányzott a „suffixummal”, „szám(ú)”, „Qr”, „Kt”: H2142, H5922, H5750.
3. A `strong_illeszt` kikapcsolta a szűrést, ha tőle több sor akadt el. A szűretlen illesztés viszont épp a hamis személyjel-kötéssel „illeszkedett”, ezért a feltétel a hibát jutalmazta: H1869, H4191, H5221, H7126.

A szűrés bekapcsolásakor két további csúszás jött elő:
- a mohó illesztés a hiányzó jelet a következő törzs (Hiph'il, Hoph'al) mögé kötötte;
- a horgony-lépés a vershivatkozás első előfordulását vette, és az az alaklistában áll (H5221 Hoph'al 1, H5927 Hoph'al 3, H7646 Hiph'il 1.a).

## Javítás (a `hu_illeszt.py` (7) kommentblokkja, a–e)

- a) prezentációs alak a szűrőben;
- b) bővített előtte-környezet;
- c) a kapcsoló a szűretlen illesztés személyjelre kötött sorát is rossznak számolja;
- d) szűrt módban egy jel nem kötődhet a következő törzsnév-sor törzsneve mögé;
- e) személyjeles Strongnál a horgony az a jelölt, amely előtt a sor saját jele áll (az „1.a.” alakban is), és a saját jel keresése kihagyja a személyjelet.

Az e) pont csak a személyjeles Strongokon él, ezért más Strongot nem érint.

## Mérés

| | Előtte | Utána |
|---|---|---|
| `hibaok_szamlalo.py --ok hu_illeszt_szemelyjel` | 21 (14 Strong) | 0 |
| változott sor a táblában | — | 40 (15 Strong) + a kód-hash fejlécsora |

A számláló definíciója: a sor `szoveg_hu`-ja személyjellel kezdődik, és vagy a forrássor nem nyelvtani szóval nyit, vagy az első héber szó váza eltér a forrásétól. A kétes öt (H0430, H1730, H4908, H6106, H7970) nem hiba, mert az EN-forrás is nyelvtani szóval nyit („plural in number”, „singular substance”, „before singular noun”). A H5927/50 a héber szó eltérése miatt hiba volt.

A szövegmegőrzés ellenőrzése: mind a 15 Strongnál a sorok `szoveg_hu`-inak összefűzése (szóköz nélkül) bájtra azonos a javítás előtt és után, tehát csak szöveg-áthelyezés történt, új fordítás nem kellett. A 22 új sorkezdetet egyenként összevetettem az EN-forrással: mind egyezik (pl. H1869 Qal 3 „3 présben … tapos” = „3 tread wine- (or oil-) press”).

**Mellékhatás:** a H5493 Qal 4 sor eddig a Qal 3 végét kapta („abszolút használatban a vétek Ézs 6:7”). Most a „4 = véget érni, Ámós 6:7”-tel kezdődik, ahogy az EN-ben.

**Visszaesés:** egy, javítva. A H7760 B78-javítósora (`adat/szotar_hu_javitas.tsv`: „5Móz 45:7” → „1Móz 45:7”) a 6. sorhoz volt kötve, a szöveg pedig a 4. sorba került. A független ellenőr ezt megtalálta, és a CI `teszt_folt_szamlalo` is jelezte. A kulcs 6 → 4 lett (a `javitosor_ok.tsv` megfelelő sorával együtt). Más BDB-javítósor illesztése nem változott (az ellenőr szkriptje mindet összevetette). A Strong-szintű horgonyos mérés: illeszkedik 409 → 405, horgonnyal 84 → 88; sorszinten 5 sor lett illeszkedik → horgonnyal (H1869/6, H4191/17, H5221/24, H5927/50, H7126/19). Ezek a hamis kötés helyett a valódi helyre kerültek.

## Pontcím-számláló (a #1224 után)

A #1224 előtt, a mai main kódjával mérve (`python eszkozok/hibaok_szamlalo.py --ok pontcim`): a main tábláján 693 jelölt, ebből 190 nyitott; a javított táblán 674 jelölt, 188 nyitott. A javított tábla tehát 19-cel kevesebb üres glosszájú pontcímet ad. A #1224 beolvadása és a rebase után a mérés megismétlődik, és ide kerül.

## A kiadott lapok

A változás a H1869, H2142, H4191, H5221, H5493, H5750, H5922, H5927, H7126, H7592, H7646, H7760, H7911, H7931 és H8354 BDB-kártyáját érinti. Hogy ezek közül melyik áll a három kiadott lapon, a C5-tétel méri (lapgen-futással). A `adat/pontcim_itelet.tsv` 28 sora a 40 változott (strong, sorszam) kulcson áll (a független újraellenőrzés mérése). Ebből 14 új sorkezdetű kulcson, és 9 sor `pontcim_alak`-ja már nem áll az adott sorban; ezek ítélete elavulhatott: a #1224 utáni újraméréskor újra kell nézni őket.

## Hozzá csatolt kör: a `heber_sorrend` a magyar szövegben

Külön felmérés: `naplok/F241_D20_HEBER_SORREND_magyar_felmeres_2026-12-14.md`. A H7655 sz4 nem hiba a megjelenítésben. Az új ok `HEBER-SORREND-MAGYAR-ATRENDEZ`: 49 hiba és 15 szándékos kihagyás, állapota nyitott.
