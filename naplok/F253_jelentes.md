# F253 jelentés — gépi akadály-jelentés (`eszkozok/akadaly_szemle.py`)

**Mért lelet (a helyi gépen futtatva, 2026-12-03, `--nap 7`):** a gépsor-naplóban 6 jegy áll (1 vég nélkül): összesen 79,2 perc várakozás és 62,4 perc futás; a leghosszabb várakozás 30,4 perc (`--hatul` mód, F252 PR1 teljes kapu). A `gh` szerint 114 PR merge-elődött a 7 napban (a git merge-commitjai is 114-et adnak), a merge-ig medián 9,8 perc, 453 commit (3,97/PR); a CI-ből a lekért 500 futás közül 23 bukott (mind az `ellenorzes` workflow; ismétlődő jobok: `ellenorzes` ×21, `e2_e37` ×19, `feladatkovetes` ×2, `tesztek_2` ×2); az `atado` jegyzetekből 14 van a repó történetében, az ablakban 0. A session-cserék okát nem mérjük (átiratot nem olvasunk): a jelentés kiírja, hogy „nem mért”.

## Mi készült
- `eszkozok/akadaly_szemle.py` (csak olvas; `--nap`, `--naplo` többször, `--ki`, `--json`, `--repo`, `--nincs-gh`) és `eszkozok/teszt_akadaly_szemle.py` (8 teszt, hamis `gh`-val és kézi naplóval; a CI-ben K20, a `push_elott.py` listáján).
- A gépsor-szakasz a `gepsor.naplo_olvas`/`naplo_osszesit` függvényeket használja, nem duplikál.
- Minden szakasz végén proveniencia-sor (`scope=… | forras=… | ts=…`); ahol a forrás nem érhető el, „nem mért” és az ok.
- `MUNKAMENET.md` „Figyelés”: egy zárójeles hivatkozás az akadály-szemle mondatánál (új szabály nincs). Döntés: `dontesek/uj/f253-akadaly-szemle-d62145.md` (DT-F253, a szerkesztő „Igen, csak az” szavával).

## Ellenőrzések és javítókör
- `/code-review medium`: 2 fontos lelet (a CI-csonkolás jelzése a szűrt listán számolt; az ablak szélső napja kimaradt) → javítva; 2 nit (átadó-számláló a git-hozzáadásokat számolja; napi csonkolás) → az utóbbi a javítókörben megoldva (időfelezés), az előbbi a szakasz szövegében kimondva.
- Független ellenőr: ELTÉRÉS 6 tétel. Javítva egy körben: (1) a napi 40-es PR-korlát (93 helyett 114 PR) → csonkoláskor felezés, most 114; (2) a `gh run view` hibája már nem némul el (hibaszám és FIGYELEM-sor); (3) az ablak szélső napja; (4) a `ts` zónajelet kap; (5) ez a jelentés hiányzott.
- **Nyitva maradt, jelölve:** a `gh run list` 500-as korlátja miatt a CI-szakasz a mai adaton csak kb. 2,7 napot fed (legrégebbi lekért futás 2026-11-30T16:26Z); a jelentés CSONKOLT jelzéssel kiírja. Az átadó-ablak napfelbontású; a VPS-ről hozott napló zónaeltérése az ablak szélét ≤1 órával csúsztathatja. A `feladatok.py szint 253` nem ad szintet (a tétel brief nélkül fut).

## Modell
Session: Sonnet 5.5 (`claude-sonnet-5-5`), a kért modell egyezik.
