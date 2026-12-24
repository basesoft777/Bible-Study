# F241-KI23.21 — a hamis BDB-szakaszok jelölése

**Mért lelet:** a 0. lépésen megállt. A mai beolvasztó a `folytatas` oszlopot elutasítja: visszajátszás és visszavonás 0 / 2 sikeres; az import mind a 3 próbán átengedi, de ha a jelölt sor forrásszövege változik, a jel csendben elvész.

*Alap: `f9636c22d` (a gyűjtőág és a lezárt `claude/f241-ki23-21-szakaszolo`). Proveniencia: `scope=a beolvasztó tesztkeretének kis repója; adat/bdb_szakaszok.tsv másolata, 36 621 sor | forras=naplok/F241_KI23_21_JELOLES/kis_proba.py | ts=2026-12-24`. Modell: Claude Opus 5.6. Független ellenőrzés nem volt.*

## 1. Miért bukik

- `beolvaszt.py` `sema_nezet`: az összevetésből csak az az új oszlop marad ki, amelyet a `bdb_pr` napló fejléce kér, és amely az `atemelt.py` `UJ_OSZLOPOK` listáján áll. Mindkét helyen csak az `eredet` van.
- A fejléc a napló rögzített (SHA-1-gyel őrzött) elejében áll, ezért nem bővíthető a lenyomat újrarögzítése nélkül.
- Következmény: az oszlop beírása után a `bdb_pr` lánc visszajátszása és visszavonása „a munkafa nem egyezik” hibával megáll. A `beolvaszt` ugyanezt az összevetést használja, külön nem próbáltam.

## 2. Döntést kér

| | Megoldás | Mit jelent |
|---|---|---|
| A (javaslat) | Kódban rögzített, naplón kívüli oszlop: `sema_nezet` a `folytatas`-t is kihagyja, csak a `bdb_szakaszok.tsv`-ben | Egysoros kódváltozás és teszt. A kis repón próbálva: a visszajátszás és a kiírt visszavonás átmegy, a jel megmarad, a rongált szöveg továbbra is bukik. Az őr gyengül: a `folytatas` tartalmát a beolvasztó nem méri, azt a K1 kapu mérné |
| B | A `bdb_pr` napló fejlécének bővítése és a lenyomat újrarögzítése | A rögzített napló változik; nem próbáltam |
| C | A terv tartaléka: a jel a `jelolo` oszlopba | Három kódhely egyidejű átírása; nem próbáltam |

Mindegyikhez: az import (`bont.egyesit`) vegye fel a `folytatas`-t a kézi mezők közé, hogy a jel elvesztése ütközés legyen.

## 3. Az oszloptól független mérések

`forras=naplok/F241_KI23_21_JELOLES/meres2.py | ts=2026-12-24`

- **KI23.5 és a 102 cella:** 23 közös cella; 32 angol csere 18 cellán, 38 magyar csere 23 cellán (a régi vagy az új tartományt érinti). A határlistát ezért a KI23.5 beírása után újra kell számolni.
- **Páratlan zárójelű magyar cella:** 1572, a tervező halmazával ebből 751 hamis sor vagy a megelőzője (381 + 370); a KI23.21 halmazával 808 (399 + 409).
- **BDB-ZAROJEL:** a tervező feltevése nem igazolódott. A számláló Strongonként összefűzi a szakaszokat, ezért a szakaszhatár a találatait nem befolyásolja. 513 találat, kivételen kívül 2; ezek szavában nincs hamis szakasz.
- **Jelöltek:** a tervező 1102 és a KI23.21 1161 hamis sora közül 990 közös; az eltérés soronként nincs feloldva.

## Zárás

**Nem futott le:** a visszajátszás a valódi naplón és táblán (a gép sora foglalt volt, a saját jegyemet levettem); az `utomeres`; a kapuk.

**Nincs elkezdve:** a jelöltlista a második tanúval, a négy lap érintett sorai, a vak minta, a kód, a K1–K4 kapu, a próbamásolatos bizonyítás. Éles tábla nem változott.

**Folytatási pont:** a 2. pont döntése után a kódváltozás tesztje, majd a visszajátszás a valódi naplón, és csak utána az 1. lépés.
