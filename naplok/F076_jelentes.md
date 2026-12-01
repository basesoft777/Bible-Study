# F0.76 jelentés — a hash-őr két módban (PR #932)

**Mért lelet:** a független ellenőrzés két körében összesen 11 eltérés (1. kör, `b66e81af`: 5; 2. kör, a kapcsolótáblás `4ea616b4`: 6), mind javítva; a javítás után a `teszt_regresszio` + `teszt_szerkezet` 52 tesztjéből 51 zöld, az 1 bukó (`Szamlalok.test_mindket_lapon_egyeznek`, HAMART-001 „megvizsgált versek (1.)”) az `origin/main`-en is bukik, nem ennek a tételnek a hibája, nem akadály.

## Mit csinál
- A hash-őr módját a központi kapcsolótábla adja: `adat/kapu_modok.tsv`, `hash_or` sor (`figyelmeztet` = munka mód, `bukik` = kiadási mód); hiányzó tábla/sor = kiadási mód. A fájlonkénti szünettábla megszűnt (`archivum/F218_hash_szunet.tsv`).
- Munka módban a megváltozott bemenet FIGYELMEZTETÉS (kilépési kód 0), kiadási módban BUKÁS. A kiadás (`--mod kiadas`, vagy ha a diff `adat/kiadasok.tsv`-t / `adat/lap_javitasok.tsv`-t ír) mindig kiadási mód, a kifejezett `--mod munka` sem puhítja.
- A visszaesés-kapu (`meres`, a régi laphoz mért kategóriák) és a `naplo_or` változatlan; teszt: munka módban is bukik.
- E44 CI-szabály: az `IRANY.md` `kapcsoló: <név> (<mód>)` jelölője és a tábla egyezik, mindkét irányban (SEMA 2.78, 3.11).
- Visszaállítás a 218c lezárásakor: a tábla sora `bukik`-re vált az `IRANY.md` jelölőjével együtt, a hash-sorok egyszer frissülnek.

## 1. kör (b66e81af, 5 eltérés)
1. A kiadási mód nincs gépileg bekötve → javítva: a kiadás jele a diffben gépileg kiadási mód.
2. A tesztek a „mindkét módban hiba” állítást csak munka módban mérték → kiadási módú tesztek.
3. Elavult modul-docstring (szünettábla) → átírva.
4. Halott kivétel a `teszt_szerkezet.py`-ban → törölve.
5. Az `IRANY.md` mondata idézet nélkül → szó szerinti idézet.

## 2. kör (4ea616b4, 6 eltérés; kapcsolótáblás rész)
1. A kifejezett `--mod munka` felülírta a gépi kiadási módot → a kiadás jele mindig kiadási mód; teszt.
2. A kiadást csak a `kiadasok.tsv` jelezte → a `lap_javitasok.tsv` is jel (`KIADAS_JELEK`); a `push_elott --gyors` szűkített diffje elvesztheti a jelet, ezért a teljes kapu és a CI (merge-base-től mér) a mérvadó.
3. Teszthiány (kétszer álló kapcsoló, fejléc nélküli tábla, E44 hiányzó tábla/kétszer áll) → tesztek.
4. Docstring ↔ kód (a `meres` hash-lépése a táblát követi) → docstring pontosítva.
5. Csak megjegyzéssoros tábla IndexError → `MerceHiba('nincs fejlécsor')`.
6. E44: a `datum` formátuma nem volt vizsgálva → ÉÉÉÉ-HH-NN ellenőrzés (a regex tágsága marad: ma egy találat van az `IRANY.md`-ben).

## Nem része
A nyersjel- és a motívum-azonosító kapu munka/kiadás módja futási paraméter (`general.py --mod`), nem kapcsoló; nem került a táblába (SEMA 2.78).
A 2. kör ellenőre a lapgen-teszteket a gép sora miatt nem tudta futtatni; azokat a végrehajtó futtatta (fent).
