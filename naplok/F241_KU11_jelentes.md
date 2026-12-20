# F241-KU11 — jelentés (#1319)

A MiniMax-M4 négy futásból (A, B, két javítókör; keret: 6 futás) megírta a task-táblát kezelő kódot. A 19 elfogadási teszt (T1–T9), a meglévő 55 + 25 futtatóteszt és az `E45Teszt` zöld, a task nélküli `allapot`/`szabad` kimenet bájtra azonos (T7b). Az Opus-ellenőr három körben 2 + 2 + 1 eltérést talált, mind javítva. Az utolsó egysoros javítást Claude írta, nem a MiniMax.

Alap: a szerkesztő, 2026-12-20: „menjen most” (a KU11-re, a próbaterv négy javaslatával), majd: „Indítsd a gazdát”. Próbaterv: `naplok/F241_KU11_probaterv_2026-12-20.md`. Szerepek:
- gazda: `claude-opus-5-5`;
- kódoló: `minimax/MiniMax-M4`, `--effort high`, eldobható klónban (`D:\Claude\Bible-Study\mm-ku11`);
- ellenőr: `fuggetlen-ellenor` (Opus; a szerkesztő jóváhagyta, a D48-tól eltérve).

## A MiniMax-futások

| futás | szakasz | eredmény | megjegyzés |
|---|---|---|---|
| 1 | A (`szabalyok.py` E45T) | RÉSZLEGES → elfogadva | 5/6 `E45TTeszt`; a bukó `t2e` a `terv_futtat.py` kimenetét méri, ezért a B mércéjébe került. Ez a gazda technikai döntése volt, javítókör nélkül. |
| 2 | B (`terv_futtat.py`) | KÉSZ | 15/15 + 55 + 25 OK; T7b azonos |
| 3 | javítókör 1 (mindkét fájl) | KÉSZ | 4 új teszt (T9a–T9d, Claude írta) pirosból zöldre |
| 4 | javítókör 2 (`terv_futtat.py`) | KÉSZ | megszakításnál is leáll a folyamatfa; a docstring igaz |

A klón engedélyen kívüli fájljai nem változtak (`git status`: csak ` D CLAUDE.md`, az engedett fájlok és `?? _ki/`); a `szabalyok.py` hunkjai mind az E45-szakaszban. A teljes `test_szabalyok.py` a klónban 417/419: a két bukás (E25, E16) a klónból a D48 szerint törölt `CLAUDE.md` hatása; az A fején, `CLAUDE.md`-vel, a 48 érintett teszt zöld. A MiniMax-pontszámot a szerkesztő követi a monitoron.

## Független ellenőrzés — 1. ellenőrzés

Tartomány: origin/main..55d25f16b · eredmény: `ELTÉRÉS: 2 tétel`
1. (hiba) `ellenorzo_futtat`: Windowson a `subprocess.run(timeout=)` csak a közvetlen gyereket lövi le; az örökölt csövű unokafolyamat miatt a `kesz` megakad. — javítva (javítókör 1: `Popen`, `taskkill /F /T`, ill. `killpg`; T9b).
2. (kisebb) `e45_taskok`: a lépésszintű öröklés nem volt tranzitív, ezért task nélküli köztes lépésnél hamis átfedés jött. — javítva (T9a).

A megjegyzések közül kettő javítva: (b) a kapu `shlex`-szel bont, mint a futtató, T9c; (e) a csak `elvetve` taskú lépés task nélküliként jelenik meg, T9d.

Három megjegyzést elvetettünk, ezek a korlát-listába kerültek:
- (c) `-z` nélkül a git az idézőjeles vagy `\`-es utat idézve adja vissza; a tábla útjai ilyet nem tartalmazhatnak.
- (d) a `..`-tilalom az `a..b.md` nevet is tiltja; ilyen név a repóban nincs.
- (d) a `./x` alakú út átmegy a kapun, de soha nem illeszkedik.

A (a) megjegyzés (`--keszenlet` alatt nincs task-blokk) a próbaterv 1.3 szerint megfelelő.

## Független ellenőrzés — 2. ellenőrzés

Tartomány: 55d25f16b..137813a98 · eredmény: `ELTÉRÉS: 2 tétel` (kisebb)
1. Windowson az árva leszármazott (amelynek a szülője már kilépett) nem érhető el a `taskkill /T`-vel; a docstring ennek ellenére teljes folyamatfát állított. — A korlát marad, a docstring igazodik hozzá (javítókör 2). Egy Job Object-alapú teljes megoldás aránytalan volna, és a CI (Linux) nem mérné.
2. Megszakításnál (KeyboardInterrupt) a gyerek nem állt le. — javítva (javítókör 2).

## Független ellenőrzés — 3. ellenőrzés

Tartomány: 137813a98..1c53544b7 · eredmény: `ELTÉRÉS: 1 tétel` (docstring)
1. A `communicate` alatti `OSError`/`SubprocessError` ága nem lőtte le a gyereket, pedig a docstring szerint minden más kivételnél leáll a fa. — Javítva egy sorral (1fec39957, Claude írta). A körkorlát (`/elteres` K: két javítókör) ezzel kimerült; ezt az apró javítást nem ellenőrizte újra külön ellenőr, csak a tesztek (19 + 55 + 25 OK).

Hiány, nem hiba: a megszakítás ágára nincs regressziós teszt.

## Integráció

- SEMA 2.104 (új tábla).
- `SZABALY_LEIRAS['E45']` bővítve, a kapulista (E37) újraírva.
- `.claude/commands/terv-futtat.md`: új sor a task-szerződésről és a `kesz` parancsról.
- CI (`ellenorzes.yml`) és `push_elott.py`: bekötve a `teszt_terv_futtat.py`, a `teszt_inditas_fugges_or.py` és a `teszt_terv_taskok.py`. Az első kettő eddig nem futott; ez a próbaterv lelete volt. A `push_elott --ci-egyezes` RENDBEN.
- A helyi `push_elott --reszleges` a javítás előtti fejen indult, ezért leállítottam. A mérvadó kapu a CI teljes futása.
