# F241-KU28.7: folytatási pont (2026-12-30 12:32)

**Állás: a lista elkészült (angol 5095, magyar 3732 sor), de BEÍRÁS MÉG NEM TÖRTÉNT: a próbamód és a teszt háttérben futott, amikor a végrehajtó alágens várakozási kerete (600 mp, `varakozas_or.py`) elfogyott.**

*proveniencia: scope=ez a munkafa (claude/f241-ku28-7-beiras) | forras=eszkozok/szotar_alap/beiras/lista.py, tilto_elo.py | ts=2026-12-30*

Scratch: `C:/Users/bases/.pardes/claude-tmp/claude/s/695466949547/scratchpad/ku287` (lent `$S`).

## Mit kell a végén megnézni

| futás | napló | vége jele | siker |
|---|---|---|---|
| angol próba (indult 12:27:50) | `$S/proba_angol.log` | `KILEPES <kód>` sor | `KILEPES 0`, elutasított sor nincs |
| teljes `teszt_beolvaszto.py` | `$S/teszt_beolv.log` | `KILEPES <kód>` sor | `KILEPES 0`, `HIBA`/`BUKIK` sor nincs |

Ha valamelyik naplóban nincs `KILEPES`, és a folyamat már nem él (az alágens lezárása megállíthatta), ugyanazzal a paranccsal háttérben újra kell indítani:

```
python -u eszkozok/beolvaszto/beolvaszt.py beolvaszt $S/ki/angol.tsv --lanc sef_opus_bdb --elutasitott $S/elut_angol.tsv
python eszkozok/beolvaszto/teszt_beolvaszto.py
```

Ha `$S` eltűnt: `python eszkozok/szotar_alap/beiras/lista.py . $S/ki naplok/SZOTAR_ALAP/beiras/kizar.tsv` újraépíti a listákat.

## Hátralévő lépések (sorrendben)

1. Angol próba kiértékelése. Elutasított sor: `id<TAB>angol<TAB>ok` a `kizar.tsv`-be, `lista.py` újra, `eredmeny.tsv` és `kihagyott.tsv` visszamásolása, próba újra. Ha egy fajtában 10%-nál több bukik, vagy az ok a módszert érinti: megállás, jelentés. A beolvasztó `HIBA`-nál (kilépés 2) az első okon áll meg.
2. Ugyanez a teljes (angol + magyar) listán: `beolvaszt $S/ki/ossz.tsv --lanc sef_opus_bdb --elutasitott $S/elut_ossz.tsv`.
3. Írás csak hibátlan próba és `KILEPES 0` teszt után: ugyanaz a parancs `--ir` kapcsolóval. A `--ir` előtt a munkafa legyen commitolva (ez lesz az `alap`).
4. `beolvaszt.py utomeres naplok/BEOLVASZTAS/sef_opus_bdb/naplo.tsv`; `python eszkozok/adatvedelem_tesztek.py`.
5. Származtatott fájl (README „A BDB-lánc teendői”): `python eszkozok/bdb_jelolt/hu_illeszt.py --ts 2026-12-30`, majd a kapuja (`eszkozok/ellenoriz.py`). Lapgen nem fut.
6. Független összevetés: `python eszkozok/szotar_alap/beiras/osszevet.py . <írás előtti commit> $S/ki/angol.tsv $S/ki/magyar.tsv` (még nem futott). A beolvasztó a listán felül a saját származtatott oszlopait írja (`eredet`, `forras_hash`, `belso_fejek`); a szkript ezeket külön számolja.
7. `naplok/SZOTAR_ALAP/beiras/JELENTES.md` (legfeljebb 60 sor), commit `F241-KU28.7: ` előtaggal. Push, PR, merge tilos.

## A lista eddigi számai (angol / magyar)

- egyeb 1742 / 861; szorend 1235 / 1225; betucsere 713 / 644; rovidites_jel 713 / 621; kotojel 620 / 348; kieses 72 / 33.
- Angol kihagyott (438 az 5533-ból): kodtoredek 85; maqqef_vesztes 93; ekezet_elter 36; g_jel 2; atfedes 49; szam_torol 13; ellenőr 18; osszetapad 11; mintaban_hibas 3; tiltólista 3; nincs_megnezheto_igehely 125 (első ok szerint).
- Magyar kihagyott: régi alak nem pontosan egyszer 423; nem csak héber/szám/könyvnév 134; tiltólista 8.

## Eltérés a várt kb. 5360-tól (5095), a jelentésbe

- `nincs_megnezheto_igehely` 125: héber szó változik, de a cellában nincs feloldható igehely, ezért a `regi_proba` nem tölthető ki (szorend 69, betucsere 38).
- `maqqef_vesztes` kb. 98 (az ellenőr 55): a rafévá sérült maqqéf törlése is ide számít (a brief „maqqéfot veszít”, az ellenőr T017/T102 besorolása).
- `ekezet_elter` kb. 50 (az ellenőr 18): minden megváltozott latin szóra szigorúan mérve. `atfedes` 49: a becslésben nem volt.

## Döntést kérő pont (jelentendő)

A mért tanú „teljes anyag” számpárja 361/378 (a hat beírt fajta mintaösszege); teljes-anyag mérés nincs. A `kodtoredek`-kel együtt 413/438 (94,3%), a 95%-os küszöb alatt. Részletek: `MERES.md`.

## Kiegészítés (2026-12-30, délután): a fenti darabszámok elavultak

*proveniencia: scope=a teljes lista írás nélküli alkalmazása és a rovidites_jel tanúőr (a többi kiírás előtti ellenőrzés kihagyva) | forras=beolvaszt_keszit, lista.py | ts=2026-12-30*

- Lista: angol 5091, magyar 3708. `kizar.tsv` új okai: `elo_sor_tanuja` (10), `mar_beirva` (11), `elutasitott_sorra_epul` (1).
- A tanúőr a teljes listán rendben, HIBA-t adó sor nincs.
- **Nyitva, megállási feltétel:** 1284 elutasított sor (1171 `regi_proba_nem_eldontheto`, 113 `mert_par`), 14,5%.
- Gyorsítótár: `atemelt._eltero_szoveg`, `alaki_szabalyok._blokkok`.
