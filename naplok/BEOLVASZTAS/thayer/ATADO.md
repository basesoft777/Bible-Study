# KI23.4 — átadó a beíró gazdának (2026-12-23, claude-opus-5-6)

**Állás:** az előkészítés kész, adattábla nem változott. Ág: `claude/f241-ki23-4-thayer-elokeszites` (alap: `bf3ead404`). Beírás csak a `JELENTES.md` 6. pontjának válaszai után, a kapitány jelzésére, a KI23.3 beolvadása után.

## Kapitányi döntések (local_98f69cea, 2026-12-23), a listába átvezetve
- **Pótlás:** 60 igazolt sor írható, 6 eldönthetetlen „[…]” jelet kap.
- **Glossza:** 43 idézőjelcsere név szerint kimarad; a csak jelalakban eltérő glossza nem változás.
- **Elnyelt hivatkozás** (`eszkozok/olvaso_szerver/blokkok.py:2478`, `_TH_FOLYT`): a beíráskor javul, külön commitban, saját teszttel. A fájl a task írható körében van (`eszkozok/olvaso_szerver/`). A kipróbált minta: `FOLYT_UJ` az `osz_szamozas.py`-ban (556-ból 555 visszajön).
- **G2007 és G2409** hamis versszáma név szerint nyitva marad.

A szerkesztőnél: a `JELENTES.md` 1–4. kérdése.

## Mi van kész
| Fájl | Mire való |
|---|---|
| `valtozaslista.tsv` | minden csere, állapottal (`irhato` / `dontesre` / `nyitott`) és okkal |
| `irhato_csereterv.tsv` | a ma írható 2309 sor a beolvasztó formájában, `cella_hash`-sel |
| `be_kezi.tsv` | kézi felülbírálatok; döntés után itt vagy a szkriptben változik az állapot, a listát nem szerkesztjük |
| `normalizalo_hamis.tsv` | a mai cikk 16 hamis helye, a helyes alakkal; a normalizáló kivezetésekor ezek nem kerülhetnek az adatba |
| `vak/` | feladat, kulcs, válasz, eredmény; `rontott*.tsv` a rossz cserék |
| `osz_szamozas*.tsv` | a versszámozás mérése; `_atvaltas` a kész átváltási lista |

Futtatás: `python naplok/BEOLVASZTAS/thayer/<szkript>.py [--ellenoriz]`. Idő: a változáslista kb. 2 perc, a tesztje kb. 5 perc (háttérben), a többi 1 percen belül.

## A beírás menete
1. A friss gyűjtőág behozása; `valtozaslista.py --ellenoriz`. Eltérésnél a lista újra készül, nem a hash íródik át. A beolvasztó közben változott (#1450), ezért a kaput újra kell próbálni.
2. A válaszok átvezetése az állapotokba, új `irhato_csereterv.tsv`. Ha az 1. kérdés válasza igen, a beolvasztónak új, zárt osztály kell az átemelt élő javításoknak (a KI23.9 `ATEMELT::` mintája).
3. A magyar és az angol pár (`par` mező) egyszerre megy be. Kulcsoszlopot egyik sor sem ír.
4. Ugyanabban a PR-ban kerül ki a lapgenből a normalizáló és a B78 Thayer-sorai: a beírt szövegre a sorok már nem illenek, a héber lépés pedig visszafordítana.
5. A 15 beszúrásnál szóköz a görög szó után; utána az `adat/thayer_forras_javitas.tsv` sorai kikerülnek.
6. A `thayer_szakaszok.tsv` és a `thayer_vers_jelentes.tsv` generált: az újragenerálás a beírt cserét felülírja. A 13 versszám és a G1487 a `vers_jelentes.tsv`-t is érinti; ezt a generátorban kell megoldani.
7. A G4151 6. szakasz `forras_hash`-e kézi ellenőrzést kér.
8. Utána: napló, négy szám, tesztek (`test_h` várt száma), minőségőr, egy független Opus-kör, gyors kapu, KÉSZ a kapitánynak.

## Csapdák
- A tanúkapu azt nézi, hogy a címszó áll-e a versben, azt nem, hogy a Thayer arról beszél-e (így ment át a G1487).
- A 1932 mellett 114 azonos szövegű szakasz hiányzik a cikkből (további fej-szakaszok): ez generátorkérdés, nem adat.
- A kapu 98% alatt az „egyforma” ítéletet is hibának veszi; a héber szórendnél ezért a teljes sokaság a mérce, nem a minta (96%).
