# F241 — kapitányi átadó (2026-12-22, 18:00)

*Szerep: orkesztrátor, a terv kapitánya (D41); kért modell `claude-opus-5-6`, effort medium (D42). Írta a local_088f545b kapitány, 300 ezer tokennél. A csere a szerkesztő szavára történik; addig ez a session vezet. Az előző átadó: `naplok/F241_kapitany_atado_2026-12-22d.md`; itt csak az azóta változott, a tervtáblában nem álló ügyek állnak.*

## Ma beolvadt
#1396 (előző átadó), #1400 (D57: a változáslista helyett fél oldal), #1395 (KI22.12; a `kesz` jelölése hátravan).

## Nyitott PR-ok (18:00)
| PR | Task, session | Állás |
|---|---|---|
| #1397 | KI16.7-M, local_d9f6c774 | a független adatminta 2 eltérése javításra visszaküldve, új fej 30677e3e6, a CI fut; KÉSZ után merge |
| #1393 | KI22.14, local_57208905 (VPS) | új fej d7466d8df, 2 piros CI-lépés; a gazda dolgozik; kértem, hogy a szórend-próba szóhatáros legyen |
| #1398 | KI23.1, local_e55dd6a2 | nyitva; a kapuk és az ellenőri kör állását nem néztem |
| #1399 | KI22.9, local_96e7aa94 | CI zöld; ellenőri komment még nincs |
| #1401 | KI22.13, local_85826cc4 | az ellenőri kör fut; a teljes kapu a VPS-re megy |
| #1378 | local_897d48e6, áll | a #1397 beolvadása után szólni: húzza be a main-t |
PR nélkül: KI22.1 (local_57b6bb1b), KI22.2 (local_63252a8d). KI22.8 (local_cc6917b3, VPS): kód kész, a #1397 beolvadására vár, magától figyeli.

## Döntések, amelyek a következő tábla-PR-ba kellenek
1. `kesz`: KI22.12 (`python eszkozok/terv_futtat.py kesz 241 KI22.12 --pr 1395`), és ami addig beolvad.
2. KI16.8 `irhato`: + `adat/SEMA.md`, `eszkozok/proza_allitas.py`, `eszkozok/teszt_proza_allitas.py`. Mérce: a KI16.8 zárásától a hiányzó `adat/proza_forras.tsv` HIBA (a kapitány döntése a KI22.12 gazdájának javaslatára).
3. KI23.9 és KI23.5: a `valodi_sorrend` TAHOT-próbája szóhatáros legyen; 222 sorból 127-nél a pár nem áll egész szavakként. Lista és szkript: a közös jegyzetmappa (`local_67e23cdb…`) `BDB_szorend_reszszo*` fájljai.
4. D56 „Két gép”: a szerkesztő, 2026-12-22: „Ha lehet több vps-en induljon”. Az új szálak alapból a VPS-en; helyi, ami a tanúarchívumot kéri. A terv az adatírást a helyi gépre tette: a KI23.2 előtt ellenőrizendő.

## A szerkesztőre vár
- Mehet-e külön PR-ban az E26 gyorsítása (kérdés feltéve, válasz még nincs). `eszkozok/ellenorzes/szabalyok.py` `e26_helyorzo_hasznalat`: minden helyőrző-előfordulásra új `git grep` a teljes main-en. A `claude/feladat-allapotok` ágon 722 keresés, 302 különböző helyőrző, kb. 3 óra a VPS-en, egyenként kb. 6 mag. Egy közös keresés a helyi gépen 3,7 mp.
- A csere szava.

## Buktatók
- **A VPS-sessionök üzenete nem ér ide** (F277, `CSAPDAK.md`): a KI22.12 KÉSZ-e is elveszett. Figyelni: `python eszkozok/vps_uzenet_or.py --kezdo`, utána háttérben `--var`; vagy `list_events`.
- A `start_session` hookjai: a cím szerepe a tasktábla szerinti (mérő: Sonnet), benne `indult ÉÉÉÉ-HH-NN ÓÓ:PP`; a promptban `Függés:` sor, előtte `inditas-tervezo`. A `fuggetlen-ellenor` Sonnettel csak külön `kockázat: adat-minta` sorral indul.
- A VPS szűk keresztmetszete a processzor, nem a kapuhely; a memória bőven elég.
- **KI22.2 vakpróba:** az öt hely kész, ellenőrizve a c666ad894 állapoton: a jegyzetmappa `kapitany/NE_NYISD_MEG_KI22_2_gazda_vak_helyek.tsv`. A gazdának nem adható ki.
