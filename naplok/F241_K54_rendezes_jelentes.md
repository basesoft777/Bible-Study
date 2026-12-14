# F241-K54 rendezés: a bukó mód előtti kör (2026-12-14)

**Első lelet:** a 25 okból bukó módban ma 9-en lenne HIBA (az #1240-kor 11 volt a 24-ből), 1-en figyelmeztetés, 15-ön csak jelzés. A mérés: `python eszkozok/szamlalo_pontossag.py --allapot` | scope=a munkafa 25 oka | forras=adat/hibaokok.tsv × adat/szamlalo_meresek.tsv × naplok/K54_meres/*.tsv | ts=2026-12-14.

*Gazda: Opus 5.5; kód: Sonnet-alágens; mérés: `szamlalo-ellenor` (Sonnet 5.5). Ág `claude/f241-k54-rendezes`. Lapgen nem futott. A döntéseket az orkesztrátor hozta (2026-12-14): E1 marad (a kész ok élő ismert helye mintamérettől függetlenül HIBA); E2: a befagyasztott lapon mért sor nem számít; BDB-ZAROJEL → `kesz`; a négy név szerint nyitott ok `nyitott` marad `utana`=0-val, a számláló nem változik, a kapu a „nyitott: n” darabot olvassa.*

## Ami változott
1. **E2:** a mérő TSV `[BEFAGYASZTOTT]` előtagú sora egyik hányadosba sem számít; a `lap` mezőnek a `lap_befagyasztas.tsv`-ben álló lapot kell neveznie, különben HIBA. SECE-HOMONIM-ALSOR: az ANTROP-001 551. sora jelölve, a teljesség 0/0, vagyis „nem értelmezett”.
2. **Név szerint nyitott:** a `szamlalo_meresek.tsv` új `nyitott` oszlopot kapott. A találatszám = `utana` + `nyitott`. A „nyitott ok 0-s számlálóval” csak akkor HIBA, ha név szerinti nyitott sincs. Új `--futtat` mód veti össze a tárolt értékeket a számláló kimenetével; lassú, a CI-ben nem fut.
3. **Újramérés:**
   - THAYER-FORRAS-OCR: n=1 (G3474, nem eldönthető). A 10 ismert helyből 7 javított, 3 csak befagyasztott lapon áll.
   - BDB-ZAROJEL: 24 ismert hely, ÁLNEGATÍV 0 (22 kivétel DT1156, 1 javított, 1 kiegyensúlyozott).
   - sece_homonim: a 20 soros minta a mai kimenetre szűrve, 3/6 = 0,50 (n=11). Újraítélés nem történt.
4. **`hibaokok.tsv`:** csak a BDB-ZAROJEL sora változott: `nyitott` → `kesz`.

## Okvizsgálat (a pontosság 0,8 alatti okai)
- **THAYER-FORRAS-OCR:** a 2026-12-13-i 18 álpozitív mind arámi, targumi vagy talmudi alak, Thayer-plene, illetve nem bibliai név volt. Ma mind `nem_hiba` a `thayer_ocr_itelet.tsv`-ben (DT1203), a számláló kizárja őket.
- **sece_homonim:** a mért 8 álpozitívból 5-öt a mai számláló kizár:
  - szinonim érzék: G0161|H7628, G4851|H2896;
  - tulajdonnévi alsor: G1091|H7704;
  - token-műtermék: G0444|H2416, G2349|H2416.

  3 a 20 nyitott között maradt:
  - G0639|H6565 és G1228|H6862: a Károli-kontextus dönt;
  - G5421|H0953: szinonim érzék.

  Ezekről most nem döntünk (az orkesztrátor).

## Bukó módban ma HIBA lenne (9)
| ok | miért | kié |
|---|---|---|
| BDB-KONYVFELOLDAS | a mérés 8-at ítél, a találatszám ma 1 (0 + H5462) | újramérés |
| SECE-HEBER-BETUCSERE | a mérés 3-at ítél, a találatszám 226 (név szerint nyitott) | újramérés (mintával) |
| KAROLI-SZOTARI-ALAK | nyitott + 0, név szerinti nyitott nincs | Károli-gazda |
| pontcim | pontosság 0,67 (n=20) | pontcím-kör (#1224) után újramérés |
| sece_homonim | pontosság 0,50 (n=11) | a 3 nem_hiba-jelölt döntése |
| gondolatjel_nem_jelentes | kész, ÁLNEGATÍV 4/4 | a számláló vak (pontcím-gazda) |
| HELYSZAM-ESETSZAM-EGYEZES | a mérés 0-t ítél, ma 4 | HELYSZAM 4.10 után újramérés |
| VERSSZAM-ELIRAS-IDEZET | a mérés 3-at ítél, ma 1 | újramérés |
| MOTIVUM-HIV-AZONOSITO | új ok, nincs mérés-sora | a MOTIVUM-HIV-kör |

Figyelmeztetés: LAPON-BELUL-ELLENTMOND (kis minta).

## Független ellenőrzés (Opus 5.5): ELTÉRÉS 3 tétel, egy javítókör
1. A pontcim mért értéke (693 jelölt) már tartalmazza a 190 név szerint nyitottat. Javítva: a `nyitott` mező `-` értéke azt jelenti, hogy „a mért érték tartalmazza”; ekkor a találatszám az `utana`, és a `--futtat` csak azt veti össze.
2. A csoportválasztás visszaesett a mód összes sorára, ha egy ok saját csoportjának minden sora `[BEFAGYASZTOTT]` volt. Javítva.
3. Az E51 leírásából hiányzott a befagyasztott sorok kizárása. Javítva.

A javítás után az összesítő változatlan: 9 okon HIBA lenne, 1 figyelmeztetés, 15 jelzés.
