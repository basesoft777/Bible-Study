# Feladat a MiniMaxnak — döntéshivatkozás a lapgenerátor szabályfüggvényei mellé (egymásra épülő csomag), 2026-12-29

*Kiadta: az F241 gazdája a szerkesztő szavára („ez is mehetne minimaxnak”, 2026-12-29). Alap: KU6.1 (`adat/terv_taskok.tsv`), D64. Csak ezt a feladatfájlt hajtsd végre.*
**Modell:** `MiniMax-M4`, effort `high`.

## A cél
A lapgenerátorban 719 függvény dönt arról, mi kerül a lapra és hogyan. Ebből 555 mellett ma nem áll, melyik döntés vagy tétel írta elő a szabályt. Minden ilyen függvény `def` sorának végére kerüljön oda a bizonyítható hivatkozás, vagy a `NINCS`, ha a repóban nincs feljegyzett döntés.

**Kész:** `python eszkozok/teszt_ok_hivatkozas.py --minden` zöld. Egy hamis hivatkozás rosszabb, mint a `NINCS`: a mintát egy másik modell a döntés szövegével veti össze.

## Mit írhatsz
- Csak ezt: `eszkozok/lapgen/**/*.py`, a `tesztek/` mappa **nélkül**.
- Csak a listán levő függvény `def`-kezdősorának **végére**, két szóközzel, pontosan ebben az alakban:

```python
def lapit(x, y):  # ok: DT1028
def nevelos(szo):  # ok: KI23.26, D55
def kulcs(sor):  # ok: NINCS
def tobbsoros(elso,  # ok: DT933
              masodik):
```

- Magyarázat, magyar mondat, új sor, átnevezés, formázás **tilos**. A kód, a sorok száma és a sorvégek nem változnak (más táblák sorszámra hivatkoznak). Ha egy hibát látsz a kódban, nem javítod: a végén egy sorban jelented.
- A mércét, a teszteket, a döntésfájlokat és minden mást csak olvasol. Segédszkriptet a repón kívüli ideiglenes mappába írj.

## Mi a jó hivatkozás
| Azonosító | Hol áll a szövege |
|---|---|
| `DT933`, `DT-F241dnm` | `DONTESEK.md` (egy sor egy döntés), `dontesek/uj/`; átszámozás: `adat/szamkiosztas_naplo.tsv` |
| `D55` | `naplok/F241_IRANYITAS.md`, `### D…` szakasz |
| `KI23.26`, `KU6.1` | `adat/terv_taskok.tsv`, `adat/terv_lepesek.tsv` |
| `N243`, `N-F218r` | `NYITOTT_FELADATOK.md`, `nyitott/uj/` |
| `GK-27` | `F218_GENERATOR_UJ_A_BRIEF.md`, `naplok/F218_GENERATOR_TERKEP_SPEC_2026-11-13.md` |
| `#1317` | beolvadt PR, amely ezt a fájlt módosította |

1. **A sorrend:** ha van szabályt kimondó döntés (`DT`, `D`), azt írd. Ha nincs, a tétel (`KI`, `KU`, `N`, `GK`). PR-szám csak akkor, ha a PR leírása vagy commitja magát a szabályt mondja ki, és döntés vagy tétel nem áll mögötte.
2. **A próba:** a hivatkozott szöveg arról a szabályról szól, amelyet a függvény végrehajt (mit szűr ki, mit enged át, mikor áll meg). Nem elég, hogy ugyanarról a szakaszról vagy fájlról szól, vagy hogy ugyanabban a commitban szerepel.
3. **Nem jó:** puszta `F241`-féle feladatszám, `B07`-féle bemenetjel, `S3`-féle lépésjel; érvénytelen (⛔) döntés: ott a felülíró azonosítója kell.
4. A `D55` a kódban vagy a naplókban más sorozatot is jelölhet: csak akkor írd, ha az `F241_IRANYITAS.md` szakasza szól a szabályról.
5. Több azonosító csak akkor, ha mindegyik önmagában is megállja a próbát; legfeljebb három.
6. **`NINCS`:** ha a lenti keresés után sincs ilyen szöveg. Ez elfogadott eredmény. Ne tölts ki hiányt valószínű, de nem bizonyított azonosítóval.

## Meglévő eszközök — ezeket használd
- `python eszkozok/teszt_ok_hivatkozas.py --lista hianyzo` — a tennivalók (fájl, függvény, sor).
- `python eszkozok/teszt_ok_hivatkozas.py --elso40` — a célteszt az első 40 függvényre; `--lista elso40` a listája.
- `python eszkozok/teszt_ok_hivatkozas.py --valtozas` — csak azt írtad-e, amit szabad.
- `python eszkozok/teszt_ok_hivatkozas.py --gyanus` — a gépi nyom nélküli hivatkozásaid, és a `NINCS`-ek, amelyeknél mégis van nyom. Mindet nézd meg újra.
- `eszkozok/lapgen/TERKEP.md` — a generátor kész modultérképe. Ne térképezd újra.
- `git log -L <kezdősor>,<végsor>:<fájl> -s --format="%h %s"` — mely commitok írták a függvényt; `git show -s <hash>` az üzenet, `git grep -n "<kulcsszó>" -- DONTESEK.md naplok/F241_IRANYITAS.md` a döntés.

Tilos: lapot generálni, a teljes tesztsort futtatni, `git push`, `merge`, `rebase`, `stash`, ágat váltani, a `ku6-1-alap` taget mozgatni.

## Amit a repóról tudnod kell
- Magyar szöveget tartalmazó kódot fájlból futtass, ne a parancssorból (`CSAPDAK.md` „Shell”). A TSV-t `split('\t')`-vel olvasd, a `csv` modul hibásan olvassa (`CSAPDAK.md` „TSV-olvasás”).
- A `DONTESEK.md` nagy: `git grep`-pel keress benne, és csak a talált sort olvasd el, azt viszont végig.
- Commit: UTF-8 fájlból, `git -c i18n.commitEncoding=UTF-8 commit -F <fájl>`, az üzenet `F241-KU6.1: …` kezdetű, az utolsó sora `Co-Authored-By: MiniMax-M4 <noreply@minimax.io>`. Csak a saját ágadra (`claude/f241-minimax-dontes-hivatkozas`), push nélkül.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott
### 1. Az első 40 függvény
Függvényenként: olvasd el a függvényt és a modul fejszövegét; nézd meg a commitjait; keresd meg a döntést; olvasd el a döntés szövegét; vesd össze a szabállyal; írd be.
**Kész:** `--elso40` és `--valtozas` zöld, a `--gyanus` tételeit újranézted, és commitoltad.
### 2. Megállás
Írd ki: `ELSŐ 40 KÉSZ`, a hivatkozások és a `NINCS`-ek számát, és **állj meg**. A többi függvényhez még ne nyúlj. A mintát egy másik modell ellenőrzi; a folytatás új célként érkezik.
### 3. A maradék (csak a folytatás-cél után)
Ugyanígy, fájlonként haladva; fájlonként vagy legfeljebb 40 függvényenként egy commit, minden commit előtt zöld `--valtozas`. Ha visszakaptál hibás tételeket, azokkal kezdd.
**Kész:** `--minden` zöld.

## Megállás kérdéssel
- Ha a szabály két úton olvasható, vagy a feladat ellentmond a mércének: `RÉSZLEGES: <kérdés>`, és a többi függvényen dolgozz tovább.
- Ha a `--valtozas` nem engedett fájlt jelez, és nem te módosítottad: állj meg.
- Ha két egymás utáni körben nem csökken a hiányzók száma: állj meg.

## Összesítő (a végén a képernyőre, nem fájlba)
Hány hivatkozás és hány `NINCS`; fajtánként hány; hány függvény maradt nyitva és miért; „Amit nem tudtam eldönteni”; a mérce utolsó kimenete szó szerint.
