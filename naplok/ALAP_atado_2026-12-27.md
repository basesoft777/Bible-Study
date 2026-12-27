# Átadó: takarítás és a #1541 javítóköre (2026-12-27)

Kérés: a `CLAUDE.md` 10. pontja (átadó a 300 ezres küszöbnél); a hook 307 ezernél jelzett. Az előd modellje: `claude-sonnet-5-6`.
Az utód kért modellje: `claude-sonnet-5-6`; első lépése a `CLAUDE.md` modell-ellenőrzése.

## Munkamód

Magyarul, a szerkesztőt tegezve. Végleges törlés csak a szerkesztő tételes igenjére. **A `takaritas_felmeres.py`-val senki nem töröl, amíg a javítás nincs meg és friss ellenőr nem zárta.** A main mai `/takaritas` parancsfájljában is benne van a kor-hiba (commit dátuma), ezért az sem futtatandó törlésre. A VPS-en 2026-12-27 éjjel nincs takarítás (főpróba fut; a kapitány kérése); név szerint védett: `~/.pardes/f241_*`, `~/.pardes/foproba_alap_futolap`, `~/wt-f241-*`, az ideiglenes könyvtár; helyben a D: alatti `f241-doku-2lepes`, `f241-zarolista-sormero`.

## Nyitott döntés (a szerkesztő dönt)

`/elteres` 3. lépése, kör 1/2 (brief nincs, K = 2): a javítás csak a „mehet” után indul. A kérdés: „Mehet a javítás ezzel a besorolással?” A válaszok: „Mehet” (mind a 11, a két szigorítással) · „Szigorítás nélkül” (E3, E6 szabálya változatlan) · „Vigye a kapitány”.

| Tétel | Besorolás | Javítás |
|---|---|---|
| E1 kor a commit dátumából | mechanikus | a HEAD-reflog ideje és a worktree használata, a frissebb |
| E2 nincs tételenkénti ellenőrzés | mechanikus | törlés előtt tételenként friss tény; friss session-lista tételenként; a jóváhagyás fejet is rögzít |
| E3 leválasztott fa reflog-commitja elvész | tartalmi (szigorítás) | javaslat: a reflog minden commitja legyen ős |
| E4 hiányos adatnál a védelem kinyit | mechanikus | hiányzó `pinned`/`group`/`cwd` → érintetlen vagy megállás; a hívó fája paraméterből |
| E5 részleges folyamatvédelem | mechanikus | út-illesztés szóköznél is; fd-nként try; olvashatatlan folyamat jelzése; Windowson átnevezés-próba |
| E6 ignorált tartalom eltűnik | tartalmi (szigorítás) | javaslat: mindenhol érintetlen, `__pycache__` és `.claude` kivételével |
| E7 elmaradt tételek elhallgatva | mechanikus | minden kihagyott tétel kiírva |
| E8 beágyazott fa nem védi a külsőt | mechanikus | külső érintetlen |
| E9 kapitány-címek | mechanikus | ékezet nélkül és „Fő kapitány” is |
| E10 tesztek nem védik a gyűjtést | mechanikus | tesztek a `gyujt`, `main`, VPS-törlés ágára |
| E11 időtúllépés elviszi a naplót | mechanikus | tételenkénti try, a napló folyamatosan |

Ellenőri jelentés: `C:/Users/bases/AppData/Local/Claude-Data/claude_pzs8sxrjxfjjc/side-session-notes/local_f37a4305-eb92-48c8-b58c-2b5fc8569a1a/ELLENOR_1541.md` (a fejlécében a próbaszkriptek helye).

A kiadás kapitányának elve (idézet): „hiányzó vagy bizonytalan session-, rögzítés-, csoport- vagy VPS-adatnál a szkript megáll, és nem töröl; törlés előtt tételenként újra ellenőriz; a kort a használatból méri, ne a commit dátumából. A PR-t tedd draftba. Ha kész, egy üzenet nekem, friss ellenőrt én indítok.” Figyelem: a valódi session-mentésben a `pinned` 133-ból 58-nál hiányzik, a `group` mindenütt `null`; teljes megállás helyett a tételt kell érintetlennek venni.

## Következő lépések

1. Modell-ellenőrzés.
2. A szerkesztő válasza a fenti kérdésre.
3. „Mehet” esetén javítás a `claude/takaritas-felmero` ágon (`D:/Claude/Bible-Study/takaritas-felmero`): `eszkozok/takaritas_felmeres.py`, `eszkozok/teszt_takaritas_felmeres.py`, `.claude/commands/takaritas.md`.
4. `python eszkozok/teszt_takaritas_felmeres.py`; próba eldobható próbarepón (valódi fát nem töröl).
5. Commit UTF-8 fájlból; push: `git -C D:/Claude/Bible-Study/takaritas-felmero push` (a `push_or.py` a `-C` mappa ágát nézi).
6. Egy üzenet a kiadás kapitányának (`local_b2b4b4a7-1703-407e-8a57-5de52fd92b14`); friss ellenőrt ő indít. A PR draftban marad addig.

## Élő számok

- PR: basesoft777/Bible-Study#1541, nyitott, draft, fej `7d4735686` (`gh pr view 1541 --json isDraft,headRefOid,state`, 2026-12-27 kb. 18:30).
- Ág: az átadó előtt tiszta (`git status --porcelain`: 0 sor).
- Szabad hely (`Get-PSDrive C,D`; `ssh biblialex-vps 'df -h /'`, kb. 18:05): C: 23,49 GiB (reggel 5,47); D: 1650 GiB; VPS 20 GiB (87%).
- Eddig törölve: 13 helyi gyorsítótár/telepítő, a Codex `visualizations/2026/12/16-18` (a szerkesztő futtatta), hibernálás kikapcsolva, 10 helyi worktree, 9 VPS `/tmp/azonossag_*`, 7 VPS `~/.pardes/f75-*` worktree (fejeik a main-en, ellenőrizve). 26 session archiválva (2 Mérő, 24 Kapitány), visszahozható.

## További nyitott

- Helyi teszt-ideiglenes fájlok (`Temp\claude` élő sessionökét is tartalmazhatja; `.pardes\tmp\azonossag_*` 1,7 GiB; `scoped_dir*` 1,1 GiB): a szerkesztő nem döntött, ne kérdezd újra magadtól. Mérés: `teszt_fajlok.md` a session scratchpadjében.
- A teszt-temp szivárgás javítása külön sessionben fut: `local_7c052e18-59ed-4316-add6-cbc2a762156e` (a kapitánynak jelent).

## Háttérfolyamat

Ennek a sessionnek nincs futó saját háttérfolyamata.
