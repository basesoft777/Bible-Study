# F241-D20 — a „forras” tag jelentése (2026-12-12)

**SECE-HEBER-BETUCSERE 338 → 0 hiba: 56 igazolt javítás, 48 nem_hiba, 227 nem eldönthető (231 nyitott, az ismétlődő elemekkel). KAROLI-SZOTARI-ALAK 0 → 0 (a teljes lexikonon a számláló logikája 2896 → 2847). sece_homonim 131 → 82 hiba és 13 nyitott (B81 +30). B55: 1116 sor változott. Az (a) mérés: a TEREMT-002 a B76-on áll meg, az ALVIL-001 a B06-ot a jelölésünk okozta, és javítva; a lánc végén egy tőlünk független ok-cellánál áll.**

A session modellje: claude-opus-5-5 (a kért modell az opus volt).

## Feladatok

- **(a) Lapmérés a gépsorban**
  - TEREMT-002: a lap megáll a B76-on (1Sám 12:21, olvasói indoklás, F283); javítás nélkül.
  - ALVIL-001: a B06-megállást a `külön sor` jelölés okozta. Javítottam adatként (`adat/jeloltek.tsv`):
    - 731. sor: Ez 26:20, 18 → 15;
    - 732. sor: 1Kir 13:31, 68 → 67.
  - Ezután két okhoz kellett névtábla-sor, mindkettő a jelölés következménye:
    - „szótári összevető hely”: a B56-megjegyzés a szerkesztő szövegére változott (DT-F241tm12 (B));
    - „Septuaginta többlete…seól”: két cella, a meglévő címke és megjegyzés cellaalakja.
  - Mai megállás: `ok_cella` az „a Károli-szó itt más szót fordít” okhoz (`jeloltek.tsv` 720–722). Ezt nem a jelölésünk okozza; megálltam.
- **(b) SECE**
  - Besorolás: `sece_besorolas/` (`sece_jellemzo.tsv`, `dontesek.tsv`, `epit.py`).
  - Hiba = a Macula-alakot legalább 2 token köti a görög szóhoz, és a SECE-alak tokenjei nem adják a görög jelentést. A három lexikai jelölt (G0999, G2664, G4907) tokennel igazolt, ezért javítás lett.
  - A nyers alak bájtra ellenőrizve. A javítósorok a `javitosor_ok.tsv`-hez kötve. Mérés: 338 → 0, nyitott 231.
  - A betűpáros bontás és a szabályjavaslat: `sece_besorolas/ne_bontas.md`.
- **(c) Szótövező** (`eszkozok/szoto/hibrid.py`)
  - Két gyökérjavítás: a hasonult `-val/-vel` alak és a névi birtokos jel aránymércéje.
  - A 7 mért téves tő kizárva (`_HASONULT_TEVES`).
  - Teszt: `eszkozok/szoto/teszt_hibrid_szotari_alak.py` (11 teszt OK; a javítás nélkül 2 bukik).
  - A B55 újragenerálva, megálló kapuval: 1116 sor. Mérés és lapdiff: `b55_meres.md`.
- **(d) CI**
  - `ellenorzes.yml` tesztek_2: K22 (szótövező) és K23 (gerincteszt, a vezető engedélyével).
  - `push_elott.py`: a két sor, valamint a merok `teszt_hibaok_szamlalo.py` sora. A `--ci-egyezes` RENDBEN.
- **(e) B81**
  - A független ellenőr (1 alágens, opus az ítélet miatt, 129 124 token) 53-ból 30 sort igazolt. A 30 sor beírva, a `SECE-HOMONIM-ALSOR` okhoz kötve.
  - A 15 H2896-os sor nyitott: a tokenek melléknevek, vagyis H2896A, ami a fő alsor.
  - Ítélet: `b81_fuggetlen_itelet.tsv`. A `sece_homonim_itelet.tsv` 18 sora: 5 nem_hiba, 13 nem eldönthető. A G1228 gyenge tanúja miatt nem eldönthető.

## Kapuk

- Folt-kapu a munkafán: RENDBEN.
- `kis_kapuk` (csv, wrapper) a változott Python-fájlokon: 0 hiba. A `--alap` futás a HEAD-en: 0 HIBA.
- Szótövező-teszt: OK.
- Lapgen-tesztek (f270_c, resek, kartya): 72 OK.
- `teszt_sqlite_epit`: 79/80. Az 1 ERROR nyitott lelet, nem a B55 okozza: a `res_forras.tsv` mind a 9 motívuma befagyasztott, ezért a `test_11` nem talál mutálható sort.

## Nyitott leletek

- B55, csonka tövek (8): munkatársaim, prédikálásom, szarvait, gonoszságuk, trombiták, Arábiabeliek, drágaságok, esedezések. A javítás iránya: a hasonult tőre is fusson a `_csupasz` menet.
- B55, három ismert minta (régi → végleges): ismeret*→ismer 1 → 1, erőd*→erőd 3 → 4, fiaik*→fiaik 6 → 7.
- SECE: 227 nem eldönthető tétel. Az א/ע-pár egytokenes csoportja (47) mintavétellel szabályosítható lehet.
- B81: a 15 H2896-os sor és 8 vegyes tanú. A „vagy”-vakfolt: a jelölt tanúja nélkül a „vagy” alak marad (DT-F241tm5).
- Nem eldönthető, B81-sor nélkül (DT-F241tm5): G2374, G1386.
- A `teszt_bont.py` `test_forras_javit_ellenoriz` bukása nem a mi területünk (a Thayer–BDB-sessioné).
