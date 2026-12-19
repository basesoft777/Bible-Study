# Feladat a DeepSeek Prónak — generátoroldali ellenőrzőlista az ANTROP-001 két olvasói naplójából (2026-12-15)

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („Adjunk ki feladatot a deepseek pro nak.”, 2026-12-15). Alap: `naplok/F241_IRANYITAS.md` D35, „Kivétel: generátoroldali ellenőrzőlista” (a szerkesztő: „rendben”). A válaszod adat, nem döntés: a besorolást az orkesztrátor ellenőrzi és veszi át.*

## Munkamód — kötelező

- Minden, amit írsz, **magyarul**.
- **Csak olvasol**, és pontosan **egy új fájlt** írsz: `naplok/KULSO_DEEPSEEK_ANTROP-001_ellenorzolista_2026-12-15.md`. Más fájlt nem hozol létre, nem módosítasz, nem törölsz.
- **Nem commitolsz, nem pusholsz, ágat nem váltasz.** A fájl a munkafában marad; a repóba az orkesztrátor hozza be.
- **Okkeresés nincs:** a generátor kódját (`eszkozok/`), az adattáblákat (`adat/`, `konkordancia/`) nem olvasod, javítást nem javasolsz. A naplók szövegéből dolgozol.
- Amit a naplók nem mondanak, azt nem pótolod sejtéssel. A bizonytalan tétel „nem eldönthető”, és ezt kimondod. Üres eredmény is elfogadható.
- Minden állítás mellé hivatkozás: `fájl:sor` vagy a napló saját tételszáma (A12, B47).

## Bemenet (csak ez a három fájl)

1. `naplok/KIADAS_ANTROP-001_atolvasas.md` — az Opus-olvasó, 90 tétel („A” sorszámok).
2. `naplok/KULSO_CODEX_ANTROP-001_atolvasas_2026-12-14.md` — a Codex-olvasó, 200 tétel („B” sorszámok).
3. `naplok/KIADAS_ANTROP-001_atolvasas_osszevetes.md` — a kettő párosítása (közös 61, csak A 29, csak B 97).

## A cél

Az ANTROP-001 mostani lapja „keverék lap”. A hibáit **nem javítjuk**, de a **generátoroldali** hibacsaládjai más lapon is előjöhetnek. Ezekből kell egy rövid **ellenőrzőlista**, amelyet a HAMART-001 és az ISTENTISZT-001 átolvasásánál, majd a nulláról írt ANTROP-001 kiadása előtt végigjárunk. A lista tehát **általános** legyen: egy családot úgy írj le, hogy egy másik lapon is felismerhető legyen.

## Lépések

1. **Minden tételt sorolj be** (A1–A90, B1–B200; a közös párokat egyszer) egy osztályba:
   - **G — generátor:** a lapot előállító program hibája. Ilyen a megjelenítés, egy sablonmondat, a könyvnév- vagy versszám-feloldás, a táblázatcella, egy üres szakasz bevezetője, a lap két helyének gépi ellentmondása.
   - **A — adat:** hibás érték egy adattáblában vagy a nyers forrásban, és a lap ezt hűen mutatja. Példa: a BDB „Zsolt 13:8” helye, amely a nyers forrás hibája.
   - **P — próza:** a kézzel írt értelmező szöveg állítása vagy fogalmazása.
   - **N — nem eldönthető** a napló szövegéből.
2. A **G** tételeket rendezd **hibacsaládokba**. Ismert induló példák a D35-ből (ellenőrizd, ne vedd készre):
   - könyvnév-feloldás („Fil”/„Filem”, „Préd”/„Péld”);
   - versszámozás-átváltás (Ézs 64:7);
   - a 2. tábla hamis „—” cellái;
   - üres szakasz bevezetővel, tartalom nélkül (9. Hatástörténet);
   - a kizárási indok és a döntés ellentmondása.
3. Családonként adj meg:
   - **név**;
   - **ismertetőjegy:** mit lát az olvasó a lapon, általánosan, egy-két mondatban;
   - **egy példahely:** a tétel sorszáma és a napló által megadott lapsor;
   - **tételszám:** hány A- és hány B-tétel tartozik ide;
   - **legnagyobb súly** a naplók besorolása szerint (tévedés / zavaró / kisebb);
   - **melyik olvasó látta:** csak A, csak B vagy mindkettő.
4. Legfeljebb kb. 25 család legyen. A ritka, egyedi G-tétel az „egyéb G” csoportba kerül, egy-egy sorban.

## A kimeneti fájl szerkezete

```
KÜLSŐ VÉLEMÉNY (DeepSeek Pro, csak olvasó) | modell=<a tényleges modellazonosítód> | fajlok=<a három bemenet> | ts=<ÉÉÉÉ-HH-NNTÓÓ:PP>

## 1. Összesítés
<osztályonként: G / A / P / N tételszám, A és B szerint bontva>

## 2. Generátoroldali ellenőrzőlista
<családonként a 3. lépés hat mezője; táblázat vagy felsorolás>

## 3. Egyéb G
## 4. Adat (A) — csak felsorolás: tétel, egy sor
## 5. Nem eldönthető (N) — tétel, egy sor indok
## 6. Amit a besorolásban bizonytalannak tartasz
```

A P-tételeket nem kell felsorolni, csak a számukat (1. szakasz).
