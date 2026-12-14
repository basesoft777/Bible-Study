# F241 H7451-GLOSSZA-TOKEN — állapot (leállítva, 2026-12-14)

**Mért lelet: a HAMART-001 versein a רַע (H7451) 6 tokenje szótő szerint 3 רַע (1Móz 6:5, 8:21, Jer 23:10) és 3 רָעָה (1Móz 6:5, Jer 6:7, 12:4); a többi öt küszöbös lapon (ALVIL-001, ANTROP-001, ISTENTISZT-001, TEREMT-001, TEREMT-002) H7451 nem áll.** *(forrás: `python eszkozok/token_alsor_meres.py`, `scope=adat/lap_kuszob.tsv hat küszöbös lapja, konkordancia/TAHOT_kivonat.tsv (B08) „Szótő” | forras=helyi-futtatas, ág 2c2cc2dfc | ts=2026-12-14`)*

## Leállítás

A szerkesztő, 2026-12-14 (az orkesztrátoron át): „nem láttuk hibásnak”. A `naplok/F241_IRANYITAS.md` D31 szerint a tokenenkénti alsor-választás haszna a H7451, H2416, H0127 szavaknál van, és nem hiba; a D31 „H7451 … blokkol” sora a SECE G–H párra szólt, az már bent van. A HAMART-001 „nyomorúság: kár” glosszája tehát nem blokkoló hiba (az orkesztrátor besorolása téves volt). **Kiadás utáni ötlet: D31; a kiadás utáni lista f) pontja.** PR nincs, VPS-futás nem volt, `adat/hibaokok.tsv`-sor nem készült.

## A döntések menete (DT-F241h7451, `dontesek/uj/f241-h7451-tokenglossza.md`)

1. Az M általános szabály (Macula-szófaj + nem → TBESH-szófaj szerinti alsor, többség): az orkesztrátor jóváhagyta, majd a szerkesztő szűkítette („Igen, szűkítsd”).
2. Szűk többségi szabály a B08 „Szótő” oszlopából (רַע → H7451H, רָעָה → fősor): a HAMART-001-en 3:3 döntetlen, nem javít.
3. D: a glossza a lapon álló szótári alakot (GK-13, `szavak.Kiejtes.szotari`) követi; a fej ma רַע, ezért „rossz: gonosz”. Jóváhagyva, utána leállítva.

## A félkész kód helye (`claude/f241-h7451-tokenglossza`)

- `eszkozok/lapgen/konfig.py`: `HEBER_SZOTO_ALSOR = {('H7451', 'רַע'): 'H7451H'}`.
- `eszkozok/lapgen/bemenet/motivum.py`: `RovidJelentes.motivumra`, `_szoto_alsor` (a 2c2cc2dfc-ben a D-változat), `rovid_jelentes_motivumra`; `bemenet/szavak.py`: `szoto_kulcs`.
- Hívók: `szamitas/szocikkek.py`, `dontesi_ut.py`, `kizart.py`, `kereszthiv.py` (a `rovid_jelentes_motivumra`-n át; az `lxx.py` `_glossza_f` a munkamenet `rovid`-ját használja).
- Tesztek: `eszkozok/lapgen/tesztek/teszt_token_alsor.py`; mérőeszköz: `eszkozok/token_alsor_meres.py`.
- Félkész, nem ellenőrzött (WIP): `eszkozok/hibaok_szamlalo.py` `h7451_lapi_alak` ok és tesztje (`eszkozok/teszt_hibaok_szamlalo.py`).
- A Macula-alapú általános változat az ea0ead9c5–2b553dff8 commitokban (a 814fa42a6 visszavonta); az f) pont általános szabályához kiindulás.

**Nem ellenőrzött:** a D-változat mérése a hat lapon, a lapgen-tesztsor (VPS), a független ellenőrzés. Az ág nem merge-elhető állapotban van.
