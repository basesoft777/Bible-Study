# F241-K54: a héber szórend maradéka (8 → 0) és a B78-zárójel rejtett hibái (2026-12-20)

**Mért lelet:** a `HEBER-SORREND-MAGYAR-ATRENDEZ` számláló 8 → 0 (beágyazott 15 → 15). A lapgen módján (B78, majd sorrendcsere) **37 magyar BDB-szakasz** javul. Ebből 31 olyan hely, ahol a lapon fordított héber sorrend állt, de a régi számláló nem látta: a B78 (F0.81) a `ׅ`-t `)`-re javította, ezért a `ׅ`-s javítópár nem illeszkedett. Kiadott lapon változó futam: 0. Kézi B78-sor: 3 (DT445; a H1980/17 szerkesztői döntés).

*Gazda: Opus 5.5. Ág: `claude/f241-heber-sorrend-maradek`. Alap: a szerkesztő, 2026-12-19: „Javítás PR-ban”; a H1980/17-re: „Az (A) alak”. Lapgen nem futott a gazdánál; a lapgen-tesztsor a teljes kapuban, a VPS-en fut.*

## A menet

- **A DeepSeek-kód (C1-tűrés, fixpontos lánc) szűkítve került be** az `eszkozok/bdb_rovidites.py`-ba (`_sorrend_keres`, `_sorrend_menet`, `_sorrend_csere`). A puszta fixpont két hibát okozott, mindkettőt teszt fogta meg:
  - egy rövidebb pár egy hosszabb pár célalakján belül újra lefutott (`teszt_heber_sorrend_lefedes.py`, átfedési teszt);
  - ugyanaz a pár a saját célalakjába átnyúlva újra lefutott: a H3588/15 helyes „גַּם כִּי” sorrendje (Zsolt 23:4) „גַּם גַּם כִּי”-re fordult volna.

  A szabály most: a későbbi menetben a pár célalakja végleges, és ugyanaz a pár a saját célalakjával sem fedhet át; másik pár a határán átnyúlva igen (lánc, H5769/14). A C1-vezérlő csak oda kerül a célalakba, ahol a szövegben is állt.
- **A B78-zárójel.** A lapgen a B78-at a csere előtt alkalmazza (`gerinc._bdb_hu_javitott`). Ezt a számlálóba is bevittem: a régi számláló a nyers szöveget mérte. Ennek az eredménye 8 helyett 44 találat lett, mind olyan hely, ahol a lapon ma fordított sorrend áll. Ezért a `_sorrend_keres` a pár `ׅ`-jét a szövegben `)`-nek is megfelelteti, és a célalakba `)` kerül. Ezzel 44 → 4, a lefedés-vizsgálat hosszmegtartó normalizálásával 4 → 0 (a négy a lapon már helyes volt).
- **Kézi B78-sorok** (`adat/szotar_hu_javitas.tsv`, `tetel` = az ok, kötés: `adat/javitosor_ok.tsv`):
  - H1984/24 „בְּשֵׁם קָדְשׁוֺ követi” (TAHOT Zsolt 105:3, 1Krón 16:10);
  - H4828/2 „(יָסֻר) מֵרָעָה-t”;
  - H1980/17 „az Úr ládájáról (אֲרוֺן י׳) 1Sám 6:8” (rekonstrukció, a nyomtatott BDB-vel nem összevetve; DT-F241h1980).

  A számláló csak azt a javítósort menti fel, amelynek minden héber szava a kézi sor hibás alakjában áll; a H1980/17 másik, C1-es futamát (Zsolt 105:41) a generátor rendezi.
- **A változás köre** (a régi `67ddc1990` és az új `bdb_rovidites` a lapgen módján, 71 979 szakaszon):
  - 37 magyar szakasz változik; a nyers (B78 nélküli) összevetésben 6 szakasz, köztük a H5769/14 angol párja is.
  - Szúrópróba, mind helyes: H2048/4 „הֵתֶל (בִּי)” (1Móz 31:7), H3027/4 „יַד שְׂמאֹל(וֺ)” (Bír 3:21), H6086/9 „עֵץ חֲנִית(וֺ)” (1Sám 17:7), H7307/21 „וַתִּמָּעֶם רוּח(ו)”.
  - A H7307 (ANTROP-001) és a H8034 (ISTENTISZT-001) Strongja áll kiadott lapon, de a változó futam egyiken sem.

  | scope=adat/bdb_szakasz_hu.tsv + bdb_szakaszok.tsv, B78-cal és nélküle | forras=a két `_sorrend_csere` összevetése | ts=2026-12-20
- **Mérés:** `naplok/K54_meres/HEBER-SORREND-MAGYAR-ATRENDEZ__2026-12-20.tsv`. A 2026-12-19-i mérés 8 VALÓDI helye ma javított (NEM IGAZOLT, bizonyítékkal: 4 generátor, 4 kézi sor). A gazda gépi összevetése, nem független mérés. A hibaok-sor `utana` 0, `kesz`; a mérési sor `-`/`-`, E51: JELZÉS (0/0).
- **Tesztek:** `teszt_bdb_rovidites.py` 48/48 (6 új: C1, lánc, a lánc nyoma, a B78-zárójel, a saját célalak, a hosszabb pár célja); `teszt_heber_sorrend_lefedes.py` 15/15; `teszt_hibaok_szamlalo.py` 51/51. E49 rendben.

## A 2. PR (#1292) lezárása

A független ellenőr (D44, Opus 5.5) a `7debc3242..67ddc1990` diffre: RENDBEN, Q1–Q8 mind igen (PR-komment). A teljes kapu első futása új lapgen-bukást hozott (`teszt_kartya.py` GK-A12). Ez a main-en is bukott, mert a #1283 a Jer 12:18-at Jer 12:13-ra javította. A tesztet a #1292-ben a javított állapothoz igazítottam (DT935); a VPS-en zöld.

## Zárás

A héber szórend számlálója 49 → 8 (2. PR) → 0 (3. PR), az ok kész. A lapon 37 BDB-szakasz kap helyes héber sorrendet; kiadott lapon változás nincs. Nyitott: a lapok újragenerálása a lapgazdáé (a kiadás C5 a szerkesztőé). A független ellenőrzés és a teljes kapu eredménye a PR-on.
