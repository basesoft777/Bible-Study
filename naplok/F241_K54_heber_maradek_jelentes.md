# F241-K54: a héber szórend maradéka (8 → 0) és a B78-zárójel rejtett hibái (2026-12-20)

**Mért lelet:** a `HEBER-SORREND-MAGYAR-ATRENDEZ` számláló 8 → 0 (beágyazott 15 → 15). A lapgen módján (B78, majd sorrendcsere) **36 magyar BDB-szakasz** javul a cserével, és 4 a kézi sorral. A 36-ból 31 olyan hely, ahol a lapon fordított héber sorrend állt, de a régi számláló nem látta: a B78 (F0.81) a `ׅ`-t `)`-re javította, ezért a `ׅ`-s javítópár nem illeszkedett. Kiadott lapon változó futam: 0. Kézi B78-sor: 4 (DT445; a H1980/17 szerkesztői döntés).

*Gazda: Opus 5.5. Ág: `claude/f241-heber-sorrend-maradek`. Alap: a szerkesztő, 2026-12-19: „Javítás PR-ban”; a H1980/17-re: „Az (A) alak”. Lapgen nem futott a gazdánál; a lapgen-tesztsor a teljes kapuban, a VPS-en fut.*

## A menet

- **A DeepSeek-kódból a C1-tűrés került be** az `eszkozok/bdb_rovidites.py`-ba (`_sorrend_keres`, `_sorrend_menet`): a pár C1-vezérlője a szövegben szóköznek vagy semminek felel meg, és a célalakba csak ott kerül, ahol a szövegben is állt. **A fixpontos lánc nem került be.** A puszta fixpont két hibát okozott, mindkettőt teszt fogta meg: egy rövidebb pár egy hosszabb pár célalakján belül újra lefutott, a H3588/15 „גַּם כִּי”-je pedig átfordult volna. A szűkített változat a független ellenőr szerint is hibás volt: az adat egyetlen láncát, a H5769/14-et „עד חק ע׳”-re írta a helyes „חק עד ע׳” (TAHOT 2Móz 12:24) helyett, és a futamot a javítótábla DT445 szerint gépi javításból kizárta (`jelolt_marad`). Ezért egy menet fut, a H5769/14 kézi sort kap.
- **A B78-zárójel.** A lapgen a B78-at a csere előtt alkalmazza (`gerinc._bdb_hu_javitott`). Ezt a számlálóba is bevittem: a régi számláló a nyers szöveget mérte. Ennek az eredménye 8 helyett 44 találat lett, mind olyan hely, ahol a lapon ma fordított sorrend áll. Ezért a `_sorrend_keres` a pár `ׅ`-jét a szövegben `)`-nek is megfelelteti, és a célalakba `)` kerül. Ezzel 44 → 4, a lefedés-vizsgálat hosszmegtartó normalizálásával 4 → 0 (a négy a lapon már helyes volt).
- **Kézi B78-sorok** (`adat/szotar_hu_javitas.tsv`, `tetel` = az ok, kötés: `adat/javitosor_ok.tsv`):
  - H1984/24 „בְּשֵׁם קָדְשׁוֺ követi” (TAHOT Zsolt 105:3, 1Krón 16:10);
  - H4828/2 „(יָסֻר) מֵרָעָה-t”;
  - H5769/14 „חק עד ע׳ 2Móz 12:24” (TAHOT 2Móz 12:24; a javítótábla szabályjavaslata; a független ellenőr lelete);
  - H1980/17 „az Úr ládájáról (אֲרוֺן י׳) 1Sám 6:8” (rekonstrukció, a nyomtatott BDB-vel nem összevetve; DT-F241hlada).

  A számláló csak azt a javítósort menti fel, amelynek minden héber szava a kézi sor hibás alakjában áll; a H1980/17 másik, C1-es futamát (Zsolt 105:41) a generátor rendezi.
- **A változás köre** (a régi `67ddc1990` és az új `bdb_rovidites` a lapgen módján, 71 979 szakaszon):
  - 36 magyar szakasz változik a cserétől (a 4 kézi sor ezen felül); a nyers (B78 nélküli) összevetésben 4 magyar szakasz (H0637/8, H1980/17, H8034/5, H9000/5), angol 0.
  - Szúrópróba, mind helyes: H2048/4 „הֵתֶל (בִּי)” (1Móz 31:7), H3027/4 „יַד שְׂמאֹל(וֺ)” (Bír 3:21), H6086/9 „עֵץ חֲנִית(וֺ)” (1Sám 17:7), H7307/21 „וַתִּמָּעֶם רוּח(ו)”.
  - A H7307 (ANTROP-001) és a H8034 (ISTENTISZT-001) Strongja áll kiadott lapon, de a változó futam egyiken sem.

  | scope=adat/bdb_szakasz_hu.tsv + bdb_szakaszok.tsv, B78-cal és nélküle | forras=a két `_sorrend_csere` összevetése | ts=2026-12-20
- **Mérés:** `naplok/K54_meres/HEBER-SORREND-MAGYAR-ATRENDEZ__2026-12-20.tsv`. A 2026-12-19-i mérés 8 VALÓDI helye ma javított (NEM IGAZOLT, bizonyítékkal: 4 generátor, 4 kézi sor). A gazda gépi összevetése, nem független mérés. A hibaok-sor `utana` 0, `kesz`; a mérési sor `-`/`-`, E51: JELZÉS (0/0).
- **Tesztek:** `teszt_bdb_rovidites.py` 47/47 (5 új: C1, a lánc nem fut tovább, a B78-zárójel, a H3588-minta, a hosszabb pár célja); `teszt_heber_sorrend_lefedes.py` 15/15; `teszt_hibaok_szamlalo.py` 51/51. E49 rendben.

## A 2. PR (#1292) lezárása

A független ellenőr (D44, Opus 5.5) a `7debc3242..67ddc1990` diffre: RENDBEN, Q1–Q8 mind igen (PR-komment). A teljes kapu első futása új lapgen-bukást hozott (`teszt_kartya.py` GK-A12). Ez a main-en is bukott, mert a #1283 a Jer 12:18-at Jer 12:13-ra javította. A tesztet a #1292-ben a javított állapothoz igazítottam (DT935); a VPS-en zöld.

## Zárás

A héber szórend számlálója 49 → 8 (2. PR) → 0 (3. PR), az ok kész. A lapon 40 BDB-szakasz kap helyes héber sorrendet (36 a cserével, 4 kézi sorral); kiadott lapon változás nincs. Nyitott: a lapok újragenerálása a lapgazdáé (a kiadás C5 a szerkesztőé). A független ellenőrzés és a teljes kapu eredménye a PR-on.

## Független ellenőrzés — 1. ellenőrzés (#1299, Opus 5.5, D44)

Első sor: `ELTÉRÉS: 2 tétel`. (1) A fixpontos lánc a H5769/14-et „עד חק ע׳”-re írta a helyes „חק עד ע׳” helyett (TAHOT 2Móz 12:24; a javítótábla `jelolt_marad`, DT445), a számláló `j in a` ága hamisan felmentette. **Javítva:** a fixpont kikerült, a futam kézi B78-sort kap, a teszt és a mérő TSV ehhez igazodik. (2) A H1980-döntés első helyőrzője érvénytelen volt (E26: betű után szám), a CI piros. **Javítva:** `DT-F241hlada`. A többi kérdés (Q1, Q3–Q6, Q8) igen: 37 → most 36 csereszakasz a lapgen módján, 13 TAHOT-tal ítélt változás helyes, kiadott lapon 0 változó futam; a kézi sorok egyszeriek és sémahelyesek; E49 rendben.

**A brief határán túl (DT935; a kapitány technikai döntése, 2026-12-20):** a teljes kapu két, a main-en is bukó lapgen-tesztje (`teszt_idezes.py` SzakirodalomNelkul, `teszt_resek.py` test_istentiszt_nincs_szakirodalom) elavult elvárást hordozott: a KI9 (ccdaae4e5) az ISTENTISZT-001 két vitatott pontjának szakirodalmi sort adott; a tesztek most a két sort várják, a B40 tábla rendjében.
