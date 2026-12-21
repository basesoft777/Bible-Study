# F241-KI16 #1317 — a Thayer-fejglossza javítóköre (MiniMax + egy Sonnet-kör): jelentés

**Mért lelet:** a teljes Thayer-táblán (5412 fej-sor) 26 fej-glossza változott, és mind engedett helyen (változás-kapu, `naplok/F241_KI16_1317_fej_elotte.tsv`): 8 javulás, 18 rossz címke helyett csak az alak (None). A glosszás fej-sorok száma 2233 → 2219. Az ISTENTISZT-001 és a HAMART-001 lapra ebből a diffből 0 változás jut. Tesztek: `teszt_thayer_normalizalo` 22 OK, `teszt_alaklista_glossza` 65 OK; a `teszt_futtat.py --gyors` zöld (3 ismert helyi bukás, mint a mainen).

Alap: a szerkesztő, 2026-12-21: „Minjen a minimax-os munka is”. Szerepek:
- gazda: claude-opus-5-5 (a mérce, az ellenőriztetés);
- kód: MiniMax-M4, egy Sonnet-körrel;
- ellenőr: Opus 5.5, független.

## Döntések (szó szerint)
- **A szerkesztő az előzményben (2026-12-20):** „most a minimax gazda elvégzi a feledatokat semmi nem marad a minimaxnak”. Ebből következik, hogy a gazda csak előkészít.
- **A kapitány D7-szabálya, 2026-12-20:**
  - (a) az „átvitt értelemben”, „képletesen”, „metonímiával”, „különösen”, „innen” darab nem fejglossza;
  - (b) a „tulajdonképpen” darab marad, kivéve a gondolatjeles etimológiai magyarázatot (G3056);
  - (c) csonk nem lehet (G3113, G2326, G1577).
- **Kapitányi döntés, 2026-12-21 (a D7 pontosítása):**
  - G1577: a várt érték „gyűlés”; a csonkuló „tulajdonképpen” darab után a következő érvényes darab jön; „a többi csonkos glossza a változás-összevetésben 0 marad”.
  - G3122: a várt érték „különösen, főként, leginkább, mindenekfelett”; a D7(a) jelölője csak a „különösen + szó” alak.
- **Kapitányi döntés, 2026-12-21 (K1/K2):**
  - K1 → (A): „Csak érvényes következő darabnál lépünk tovább. A kapu név szerint engedi a G1577-et, a G0662-t és a G0303-at (legfeljebb 5); mindhárom új értéke a jelentésbe kerül, és mindegyik javulás kell legyen, különben (B).”
  - K2: G1894-nél az E1 az előtag levétele után is fut, G2596-nál a teljes darab a negatív készletbe kerül, G4771/G1909/G1280-nál a mérce lazul, a végleges glossza a B0-9-ben.
- **Kapitányi döntés, 2026-12-21 (az Opus-ellenőr ELTÉRÉS: 4 tétele után):**
  - (1) „A D7(a) általános szabály szűkítve marad, ez döntés: a 45 Strong a B0-9 mintájába megy, a G5593 negatív sora elfogadva.”
  - (2) „Egy Sonnet-kódoló kör a te mércéddel: G5228, G1909, G1280 → None a B0-9-ig. A Sonnet-kör a jelentésben külön sorként áll: a MiniMax javítókörei elfogytak, ezért ez nem a MiniMax munkájának visszavétele.”

## A változások (a teljes tábla, 13a0b80cc → 3ee388ae2)
- **Javulás (8):**
  - G1577 „gyűlés” (előtte csonk);
  - G3113 „messziről, távol” (előtte „a későbbi görögben”);
  - G3611 „valamiben lakni” (előtte nincs);
  - G1894 „mikor már, minthogy már”;
  - G3122 „különösen, főként, leginkább, mindenekfelett”;
  - G2259 „amikor”;
  - G3767 „tehát, ennélfogva, …”;
  - G2870 „a mellverdesésével járó jajgatás a gyász jeleként”.
- **A rossz címke helyett csak az alak (18):** G0040, G1942, G2326, G2596, G3056, G3754, G3930, G4066, G4133, G4614, G5085, G5593, továbbá a Sonnet-körből a G1280, a G1909 és a G5228.
- **A K1 név szerinti engedélye:**
  - G0662 és G0303: nem változott; a csonk marad, mert nincs érvényes következő darab.
  - G1577: javult.
- **Változatlan, a B0-9-re vár:**
  - G4771 (laza mérce: „olykor az ellentétes tagot elhagyják…”);
  - a 45 D7(a)-Strong, ahol a fejglossza ma is jelölővel nyitó darabból jön. Köztük a G2692 („a Krisztus iránti odaszánás szellemének kialvásáról”). A friss HAMART-001 lapon a G2692 csak Strong-számként áll, egy kizárássorban (`lexikon/HAMART-001_TUDOMANYOS.md:889`); a glossza a lapon nem látszik, csak a lap nélküli nézetekben (olvasó, kártya).

## Menet és mérés
| lépés | ki | eredmény |
|---|---|---|
| mérce (E1–E6, D7; 19 várt/tiltott érték, kapubővítés) | gazda, 7a94ae272 | a kiinduláson 20 piros |
| MiniMax 1. írófutás | MiniMax-M4, 14,9 perc | a célteszt zöld, de a teljes táblán 91 tiltott változás → a mérce hiánya |
| a mérce pótlása: változás-kapu (T3) | gazda, 8305d9d34 | a kiinduláson zöld, a MiniMax-kódon piros |
| 1. javítókör | MiniMax, 11,1 perc | RÉSZLEGES (6 bukás, két szabálykérdés → K1/K2) |
| a mérce igazítása (K1/K2) | gazda, 172036e4c | 4 bukás |
| 2. (utolsó) javítókör | MiniMax, 16,6 perc | KÉSZ, 87 OK; e9fc4fba5 |
| Opus-ellenőr | Opus 5.5 | ELTÉRÉS: 4 (E-1…E-4) → kapitányi döntés |
| mérce E-3/E-4 | gazda, 333fac99d | 3 piros |
| **Sonnet-kör** (a MiniMax javítókörei elfogytak; nem a MiniMax munkájának visszavétele) | Sonnet 5.5 kódoló, 3ee388ae2 | 87 OK, pontosan 3 változás |
| újraellenőrzés a különbségre | Opus 5.5 | l. lent |

- **MiniMax:** 3 futás (1 író + 2 javítókör), összesen kb. 42,6 perc falidő; cél-prompt (`/goal`) nem, ez kódfeladat (`mcode exec`).
- **Claude-oldal:** a gazda kb. 2 session-óra (a mérce és a mérések); két Opus-ellenőr; egy Sonnet-kódoló.

## Tanulság (mérve)
A MiniMax a célteszteket változás-kapu nélkül úgy teljesítette, hogy közben a teljes táblán 91 jó glosszát rontott el. Glossza-szabálynál a T3-kaput a futás ELŐTT kell megírni. A MiniMax szabálykérdései (RÉSZLEGES) jogosak voltak: a D7(a) és a „többi 0” kapu ütközött; a feloldás a kapitányé volt.

## Nyitott
- A B0-9 (címszó-átugrás és a 40 Strongos minta): a 45 D7(a)-Strong és a G4771, G1909, G1280, G5228 végleges glosszája. A G2692 várt értéke „megdöntés, pusztulás”.

## Újraellenőrzés (Opus 5.5, e9fc4fba5..3ee388ae2): RENDBEN
- A diff két fájlt érint: a kódot és a mércét. A kódban nincs Strong-szám, a három új feltétel általános. 87 teszt OK.
- A „pontosan 3 változás” állítást az ellenőr szkript nélkül nem igazolhatta (NEM ELLENŐRIZHETŐ). A gazda saját mérése: a két teljes táblás pillanatkép (e9fc4fba5, ill. 3ee388ae2 kódja) között pontosan a G1280, G1909, G5228 → None különbség áll. Közvetett fedés: a zöld változás-kapu.
- **A `break` kockázata:** a fej-sorok közül csak a G1909 éri el ezt az ágat.
- **Ismert gyengeségek, nem eltérések:**
  - a `^\S+\s+jelentése$` számot is elfogad (egyetlen ilyen Thayer-sor van, a G0021 sz4, és az nem fej);
  - a zárójel-mérleg az egész fejre számol.
