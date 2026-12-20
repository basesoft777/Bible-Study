# F241 KI12 — az 5 igazoltan hamis állítás: régi és javasolt mondat

**Lelet:** 5 hamis állításból 5-öt a mai adaton saját lekérdezéssel újra igazoltam (TAHOT/TAGNT, `lekerdez.py`); 4 a kézi prózában (`motivumok/HAMART-001.md` 3, `motivumok/ISTENTISZT-001.md` 1), 1 (K106) nem a prózában, hanem az `adat/elofordulasok.tsv` kézi `kapcsolodas` mezőjében áll.

- **Készítette:** claude-opus-5-5 (KI12 gazdája), 2026-12-20; a két forrás teljes elolvasása után.
- **Alap:** a szerkesztő, 2026-12-20: „Indítsd most a KI12 első részét” (a kapitány továbbításában); a kiadási terv KI12 pontja (`naplok/F241_KIADASI_TERV_2026-12-19.md`).
- **Állapot:** eldöntve (szerkesztői döntés, 2026-12-20, a kapitány továbbításában). A K106, K68, K45 és K80 mondatpárja jóváhagyva („Igen, mehet”); a K23 ítélete elvetve, a régi mondat marad (5. pont). A beírás a KI12 második része, a KI8 merge-e után, a kapitány jelére.
- **Az ítéletek forrása:** `naplok/KULSO_CLAUDEAPI_allitas_harmadik_2026-12-16.md` (a tételszám a fájl saját számozása). A K-számok a 2026-12-16-i ítélet számai; a mai `naplok/ALLITAS_*.md` számozása eltér tőlük, ezért a régi mondatot a mai forrás sora azonosítja.
- **Hatókör:** csak az 5 hamis tétel. A 2 vitatott (K137, K136) és az 5 le nem futott tétel (K15, K24, K108, K97, K111) nem tárgya (a kapitány döntése, 2026-12-19).

## 1. HAMART-001 K106 — Zsolt 74:20

- **Régi mondat** (`adat/elofordulasok.tsv` 229. sor, HAMART-001 · Zsolt 74:20, `kapcsolodas` mező): „A zsoltáros Istent a szövetségre emlékezteti, „mert telve vannak e földnek rejtekhelyei zsaroló tanyákkal.” A héberben itt is az erőszak (chámász) és a megtelés igéje áll: a megtelt föld a panasz tárgya, és a zsoltáros a szövetségre hivatkozva kér változást.”
- **Új mondat:** „A zsoltáros Istent a szövetségre emlékezteti, „mert telve vannak e földnek rejtekhelyei zsaroló tanyákkal.” A héberben itt is az erőszak (chámász) és a megtelés igéje (málé) áll, de nem a föld telik meg, hanem a föld rejtekhelyei, és a föld szava itt az erec, nem a lánc szava; a zsoltáros a szövetségre hivatkozva kér változást.”
- **A beírt változat (szerkesztői döntés, 2026-12-20: „Igen, mehet”):** a fenti új mondat „és a föld szava itt az erec, nem a lánc szava” tagmondata helyett „és a föld itt az erec, amely nem tartozik a lánc szavai közé” (a lap 61. sorának fogalmazása). Ok: a jóváhagyott alakból a `proza_allitas.py` adámá-jelenlétet olvasott ki (gépi ELTÉR, álpozitív); a beírt alakkal ELTÉR 0. Jelentés: `naplok/F241_KI12_jelentes.md`.
- **Ok:** a megtelés igéjének alanya a rejtekhelyek (machsách, H4285), nem a föld, és a föld szava az erec (H0776), nem a lánc adámá-ja (H0127). Ítélet: a harmadik ítélet 1. tétele (Mit? n).
- **Proveniencia:** scope=Zsolt 74:20 | forras=TAHOT_kivonat.tsv (split('\t')) | strong=H4390+H4285+H0776+H2555 | n=1 vers | ts=2026-12-20 · scope=TAHOT-teljes+TAGNT-teljes | forras=TAGNT_kivonat.tsv+TAHOT_kivonat.tsv | strong=H2555+H4390 | n=8 | ts=2026-12-20T11:39Z

## 2. HAMART-001 K68 — a hat tematikus hely és a keresés

- **Régi mondat** (`motivumok/HAMART-001.md` 141. sor, Módszertan, „Hogyan készült a lista”, utolsó mondat): „Hat hely a lánc szavai nélkül, tematikusan áll a listán, ezeket a lexikai keresés értelemszerűen nem látja.”
- **Új mondat:** „Hat hely a lánc szavai nélkül, tematikusan áll a listán; közülük ötöt a szókeresés a három nem lánc-szó révén talál meg (1Móz 6:5, Ézs 24:5-6, Hós 4:1-3, Jer 12:4, Jer 23:10), a Jel 22:3-at pedig a Károli-keresés hozza az „elátkozott” szó révén.”
- **Ok:** a „nem látja” hamis: a gonoszság (H7451), a gyász (H0056) és az eskü-átok (H0423) szava, amelyet a szókeresés a bekezdés szerint maga is keresett, ötöt kiad a hatból, a Jel 22:3-at pedig a Károli-háló („elátkozott”) találja meg. Ítélet: a harmadik ítélet 6. tétele (Kvantor? n, Csoport? n, Másik hely? n).
- **Proveniencia:** scope=1Móz 6:5, Ézs 24:5-6, Hós 4:1-3, Jer 12:4, Jer 23:10, Jel 22:3 | forras=TAHOT_kivonat.tsv+TAGNT_kivonat.tsv (split('\t')) | strong=H7451+H0056+H0423+G2652 | n=6 hely, ebből 5 találat | ts=2026-12-20 · scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H7451 | n=621 | ts=2026-12-20T11:39Z · strong=H0056 | n=38 | ts=2026-12-20T11:39Z · strong=H0423 | n=32 | ts=2026-12-20T11:39Z · a Jel 22:3 a Károli-hálóban: scope=naplok/F123_teljesseg_HAMART-001.tsv (halo=karoli) | forras=split('\t') | n=1 („elátkozott”) | ts=2026-12-20

## 3. HAMART-001 K45 — „szó szerint visszatérnek”

- **Régi mondat** (`motivumok/HAMART-001.md` 95. sor, Remez — a lánc forgópontjai): „A kánon későbbi könyveiben a lánc szavai szó szerint visszatérnek: az átok és a föld a törvény átkai között (5Móz 28:18), a tövis és bogáncs (1Móz 3:18) Izrael oltárain (Hós 10:8), és a föld színéről való eltörlés Sofóniásnál (Sof 1:2-3).”
- **Új mondat:** „A kánon későbbi könyveiben a lánc szavai és a Genezis szókapcsolatai visszatérnek: az átok és a föld szava a törvény átkai között (5Móz 28:18), az 1Móz 3:18 tövise és bogáncsa Izrael oltárain (Hós 10:8), és Sofóniásnál a föld színéről való eltörlés fordulata, más igével, mint az özönvíz-elbeszélésben (Sof 1:2-3).”
- **Ok:** a tövis (H6975) és a bogáncs (H1863) nem a lánc hat szava közül való, és az eltörlés igéje (H4229) a földdel csak az 1Móz 6:7, 7:4 és 7:23-ban áll; a Sof 1:2-3 a föld szavát (H0127) hozza, az igét nem. Ítélet: a harmadik ítélet 8. tétele (Mit? n, Másik hely? n).
- **Proveniencia:** scope=TAHOT-teljes+TAGNT-teljes | forras=TAGNT_kivonat.tsv+TAHOT_kivonat.tsv | strong=H6975+H1863 | n=2 | ts=2026-12-20T11:39Z · strong=H4229+H0127 | n=3 | ts=2026-12-20T11:39Z · scope=5Móz 28:18, Hós 10:8, Sof 1:2-3 | forras=TAHOT_kivonat.tsv (split('\t')) | strong=H0779+H0127+H6975+H1863 | ts=2026-12-20

## 4. HAMART-001 K80 — a „vég” formulája

- **Régi mondat** (`motivumok/HAMART-001.md` 157. sor, Nyitott kérdések 3.): „Az 1Móz 6:13 „Minden testnek vége elérkezett” mondata Ezékielnél és Ámósnál is visszatér (Ez 7:2, 7:6, Ámós 8:2), ugyanazzal a „vég” szóval (kéc); ez a szó azonban nem tartozik a lánc hat szava közé, ezért a helyek a keresésen kívül esnek.”
- **Új mondat:** „Az 1Móz 6:13 „Minden testnek vége elérkezett” mondata Ezékielnél és Ámósnál is visszatér (Ez 7:2, 7:6, Ámós 8:2), ugyanazzal a „vég” szóval (kéc); ez a szó azonban nem tartozik a lánc hat szava közé, ezért az Ez 7:6 és az Ámós 8:2 a keresésen kívül esik, az Ez 7:2-t pedig a föld szava (adámá) hozza, nem a „vég” szava.”
- **Ok:** az Ez 7:2-ben ott a lánc adámá-ja (H0127), így a szókeresés kiadja; a „kívül esnek” csak a másik két helyre áll. A vers a listán nem szerepel (`adat/jeloltek.tsv`: elutasítva). Ítélet: a harmadik ítélet 11. tétele (Hány? n, Csoport? n, Másik hely? n).
- **Proveniencia:** scope=Ez 7:2, 7:6, Ámós 8:2, 1Móz 6:13 | forras=TAHOT_kivonat.tsv (split('\t')) | strong=H7093+H0127 | n=4 vers (H0127 csak az Ez 7:2-ben) | ts=2026-12-20 · scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H7093 | n=62 | ts=2026-12-20T11:39Z · scope=adat/jeloltek.tsv (HAMART-001; Ez 7:2, 7:6, Ámós 8:2: elutasítva) | forras=split('\t') | n=3 | ts=2026-12-20

## 5. ISTENTISZT-001 K23 — a Kármel-hegyi kivétel — ELVETVE

- **Döntés:** az állítás-ellenőr „hamis” ítélete elvetve, a régi mondat marad. A szerkesztő, 2026-12-20: „Ez pont egy ellenpélda , szándékkal maradt”. A lenti új mondat nem kerül a forrásba.

- **Régi mondat** (`motivumok/ISTENTISZT-001.md` 87. sor, Peshat — a formula szavai): „A motívumhoz az a hely tartozik, ahol a név után az Úr neve áll; kimondott kivételként, ellenpontként a Baál nevével álló 1Kir 18:25-26 is benne maradt.”
- **Új mondat:** „A motívumhoz az a hely tartozik, ahol a név után az Úr neve áll; kimondott kivételként, ellenpontként az 1Kir 18:25-26 is benne maradt, ahol a név után „a ti istenteknek” (18:25), illetve a Baál neve (18:26) áll.”
- **Ok:** a „Baál nevével álló” jelző a 18:26 tulajdonságát viszi át a 18:25-re; ott a név után az isten szava (H0430, „a ti istenteknek”) áll. Ítélet: a harmadik ítélet 4. tétele (Mit? n, Csoport? n).
- **Proveniencia:** scope=1Kir 18:24-26 | forras=TAHOT_kivonat.tsv (split('\t')) | strong=H7121+H8034+H0430+H1168+H3068 | n=3 vers | ts=2026-12-20 · scope=1Kir 18:25 | forras=Karoli_1908.tsv (lekerdez.py karoli) | „hívjátok segítségül a ti istenteknek nevét” | ts=2026-12-20

## A kapitány elé: a kész-mércén túli leletek

Ezeket nem javítom, csak jelzem; a hatókörről a kapitány dönt.

1. **A K106 nem a prózában áll.** A mondat az `adat/elofordulasok.tsv` kézi `kapcsolodas` mezőjében van (proveniencia: `manual`), nem a `motivumok/*.md`-ben. A terv a KI12 írási körét `motivumok/*.md` + generált `naplok/ALLITAS_*`-ként adja (ütközési csoport: „Független”), a javítás tehát adatfájlt is ír. **Döntés (2026-12-20):** a K106 a KI12-ben javul az adatsorban (229. sor, `kapcsolodas` mező); ez a KI12 hatókörének bővítése a szerkesztő szavára.
2. **Ugyanaz a hiba két további helyen (ISTENTISZT-001).** **Döntés (2026-12-20):** elesik, mert a K23 ítélete elvetve (5. pont); az 55. és a 87. sor változatlan.
   - 55. sor (H8034 „Jelentősége”): „a motívum pedig a Baál nevével álló 1Kir 18:25-26-ot ellenpontként, kimondott kivételként benne tartja” — ugyanaz a jelző, ugyanaz a hiba, mint a K23-ban.
   - 87. sor (ugyanabban a bekezdésben, a K23 előtt): „a Károli a Baál nevének hívását is „segítségül hív”-nak fordítja (1Kir 18:25-26)” — a 18:25 Károlija „a ti istenteknek nevét” hívja segítségül, nem a Baálét.
   Ha a kapitány a hatókörbe veszi őket, ugyanazzal a javítással mennek (az 55. sorban „az 1Kir 18:25-26-ot, ahol a név után „a ti istenteknek”, illetve a Baál neve áll”; a 87. sorban „a Baál és a „ti istenetek” nevének hívását”).
3. **A K80 másodlagos lelete.** Az ítélet szerint a „vég” formulája (kéc + bó) a Jer 51:13-ban és a JSir 4:18-ban is visszatér, és a BDB ugyanabba a csoportba sorolja. Ezt a hamis ítélet nem erre alapozta; az új mondat nem tartalmazza.
