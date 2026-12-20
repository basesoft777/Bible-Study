# F241-K54: a héber szórend-számláló javításának bevitele (2026-12-19)

**Mért lelet:** a `HEBER-SORREND-MAGYAR-ATRENDEZ` számláló 49 → 8. A 8 mind VALÓDI (pontosság 8/8 = 1,00, a teljes populáció). A kiesett 41-ből 12 véletlen elem mind helyes kiesés (0 ÁLNEGATÍV); az ismert helyek teljessége 8/8 = 1,00. Kis minta (n, k < 10). A K54 Károli-része nem került be: az 1. PR (#1280) `tovalto_par`-ja mellett a többlete a mai táblán 0. A Károli E51-teljessége ezért 0,24 marad, elfogadás nélkül (DT-F241kteljes, N-F241kteljes).

*Gazda: Opus 5.5; mérés: `szamlalo-ellenor` (Sonnet 5.5). Lapgen nem futott. Ág: `claude/f241-k54-szamlalojavitas`, a main `fe255d1cb`-ről. Alap: a szerkesztő, 2026-12-19: „Javítás PR-ban” (a K54-ről).*

## A menet

- **A kód eredete.** A Codex kéretlenül, a fő munkafán, commit nélkül írta (`naplok/KULSO_CODEX_k54_szamlalojavitas_2026-12-18.md`; gpt-6.1-sol, vak ellenőr gpt-5.6-luna). Az orkesztrátor mentéséből (`D:\Claude\kulso_mentes_2026-12-19\fo_munkafa_eszkozok.diff`) csak a négy kért fájl részét vettem; a `gepsor`-részt nem. A három bevitt fájl SHA256-ja egyezik a Codex-leírás értékével (`48271ee4…`, `6bdda373…`, `54672765…`).
- **A Károli-rész kimaradt.** A K54 vétek/titok/barom vizsgálata (`_karoli_hangkieso_par`) ütközött az 1. PR számlálójával. Mértem, mit adna hozzá. A K54 mind a 14 tesztszavát (vétkei … barmokéi) a `tovalto_par` is a helyes lemmára viszi. A `karoli_szotari_alak.tsv` minden nem k_tabla/nev/kivetel során a hangkieső-vizsgálat 0, a `tovalto_par` 0 hibát talál, a többlet 0. A Codex „18 → 133” értéke a régi táblán és a régi számlálón készült, ma nem reprodukálható. | scope=a #1280 utáni tábla és számláló | forras=a K54 `_karoli_hangkieso_par` és a `szoto.hibrid.tovalto_par` a teljes táblán | ts=2026-12-19
- **A héber számláló, újramérve.** `python eszkozok/hibaok_szamlalo.py --ok heber_sorrend_magyar_atrendez`: előtte (a main kódjával) 49, utána 8; beágyazott 15 → 15. A 8 mind a régi 49-ből való, új találat nincs. | scope=teljes adat | forras=a számláló a két kódállapoton | ts=2026-12-19
- **A megjelenítő kimenete nem változik.** A `_sorrend_csere` új, opcionális `nyom` paramétere csak nyomot ír. A régi (main) és az új függvény 71 979 BDB-szakaszon (HU és angol; ebből 15 798-at érint a csere) nyommal és nyom nélkül is bájtra azonos kimenetet ad, 0 eltéréssel. Lap ezért nem változik. | scope=adat/bdb_szakasz_hu.tsv + adat/bdb_szakaszok.tsv | forras=a régi és az új `_sorrend_csere` összevetése | ts=2026-12-19
- **Független mérés** (`szamlalo-ellenor`, Sonnet 5.5): `naplok/K54_meres/HEBER-SORREND-MAGYAR-ATRENDEZ__2026-12-19.tsv`. A 8 VALÓDI, független tanúval (TAHOT: Péld 11:31, Zsolt 105:41, 1Krón 16:10, Jób 30:8, 2Móz 32:27, 2Móz 29:28, Józs 4:5). Két ok:
  - négy javítópár `forras_alak`-jában C1-vezérlő áll (H0637/8, H1980/17 Zsolt 105:41, H8034/5, H9000/5);
  - négynél a fordítás magyar szót ékelt a futamba, vagy lánc maradt (H1980/17 Józs 4:5, H1984/24, H4828/2, H5769/14).

  A Codex mérése a H4828/2-t és a H1980/17-et NEM ELDÖNTHETŐ-nek vette; a mostani mérés mindkettőt VALÓDI-nak ítéli, tanúval. A maradék 8 a 3. PR tárgya (DeepSeek C1- és lánckód, kézi javítósorok, a H1980/17 kérdése). `szamlalo_pontossag.py --meres … --sor`: `1.00 1.00`.
- **Adat:**
  - `adat/hibaokok.tsv`: a HEBER `utana` 49 → 8, proveniencia-szegmenssel; a KAROLI-sor a teljességi döntéssel bővült.
  - `adat/szamlalo_meresek.tsv`: új HEBER-sor (n=8; 1.00 / 1.00; `elfogadva` = -). Az E51 a „nincs számláló-mérés” HIBA helyett kis mintás JELZÉST ad.
- **Döntés** (az orkesztrátor, technikai, 2026-12-19: „a (b) út. A kapu nem változik.”): a Károli-teljesség 0,24, a 16 álnegatív család egyik számláló hatókörében sincs, az E51 nem bővül. `dontesek/uj/f241-k54-szamlalojavitas.md` (DT-F241kteljes), `nyitott/uj/f241-k54-szamlalojavitas.md` (N-F241kteljes, a 16 hely családonként).
- **Tesztek:** `teszt_heber_sorrend_lefedes.py` 15/15, `teszt_hibaok_szamlalo.py` 51/51, `teszt_bdb_rovidites.py` 42/42. E49 (`folt_kapu.py`) rendben; E51 figyelmeztető módban, a Károli-teljesség (0,24) a várt FIGYELMEZTETÉS.

## Zárás

Készült: a héber számláló javítása (2 kódfájl, 1 új tesztfájl), a mérő TSV, két adatsor, egy döntés és egy nyitott tétel. A számláló 49 → 8, pontosság és teljesség 1,00 (kis minta). A K54 Károli-része kimaradt, mert a többlete 0. Nyitott: a maradék 8 héber sor (3. PR) és a Károli-teljesség 16 családja (N-F241kteljes, a kiadás után). A független ellenőrzés és a teljes kapu eredménye lent.
