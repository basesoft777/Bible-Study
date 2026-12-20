# F241-KI12: a próza igazoltan hamis állításainak javítása (2026-12-20)

**Mért lelet:** 5 igazoltan hamis állításból 4 javítva (HAMART-001: K45, K68, K80 a forrásban, K106 az adatban, a sor `funkcio` mezőjével együtt), 1 elvetve (ISTENTISZT-001 K23, szerkesztői döntés); a `proza_allitas.py` újrafuttatva: ELTÉR 0 mindkét lapon (HAMART-001: 119 egyezik, 271 kézi sor; ISTENTISZT-001: 39 egyezik, 161 kézi sor); a négy régi mondat a generált naplóban 0-szor fordul elő. A független ellenőr első köre ELTÉRÉS: 4 tétel volt (köztük a piros CI: 51 HIBA); a javítókör után l. lent.

*Gazda: claude-opus-5-5 (a modell-ellenőrzés egyezett); a próza egy kézben, a két forrás teljes elolvasása után; a generátor-javítás Sonnet-alágensben (claude-sonnet-5-5). Ág: `claude/f241-ki12-proza`, PR #1304; az első rész (mondatpárok): PR #1302, beolvadt. Lapgen nem futott (a lépés nem generál lapot); a helyi `push_elott.py` a lapgen-tesztsor miatt megállt (két gép), azt a CI futtatja. | scope=HAMART-001, ISTENTISZT-001 | forras=eszkozok/proza_allitas.py | ts=2026-12-20*

**Alap:** a szerkesztő, 2026-12-19: „Igen, elfogadom” (D40, a kiadási terv); 2026-12-20: „Indítsd most a KI12 első részét”; a négy mondatpárra „Igen, mehet”; a K23-ra „Ez pont egy ellenpélda , szándékkal maradt”; a K106 szóváltozatára „Igen, mehet”; a Zsolt 74:20 `funkcio` mezőjére „Igen, mehet” (mind a kapitány továbbításában).

## Mi készült
- `motivumok/HAMART-001.md`: három mondat (a head sorszámával K45: 97. sor, Remez; K68: 143. sor, Módszertan; K80: 159. sor, 3. nyitott kérdés), a K45 új lexikai állításának proveniencia-tétele a Remez proveniencia-sorában (H4229+H0127, n=3), és egy NAPLO-sor a fejben.
- `adat/elofordulasok.tsv` 229. sor (HAMART-001 · Zsolt 74:20): a `kapcsolodas` mező (K106), a `funkcio` mező („a megtelt föld” → „a föld erőszakkal telt rejtekhelyei”) és a `proveniencia` mező kiegészítése a javítás forrásával (az F241-D23 „javítva: …” mintája; a `scope=manual` marad). Mindhárom írás előtt sor-összevetés: a tábla egyetlen sora, és abban csak a kijelölt mező változott.
- `eszkozok/proza_allitas.py` + `eszkozok/teszt_proza_allitas.py` (`F224_15.test_funkcio_proveniencia_zarojel`; 77 teszt OK): l. „Kód a próza-PR-ban”.
- `naplok/ALLITAS_HAMART-001.md`, `naplok/ALLITAS_ISTENTISZT-001.md`: újragenerálva. Az ISTENTISZT-001 forrása nem változott; a naplója a main régi állapotához képest frissült (a K-címsorok átszámozódtak: a commit-üzenet TÖRLÉS-SZÁNDÉKOS sora, E5).
- `naplok/F241_KI12_mondatparok.md`: a K106 beírt változata.

## Kód a próza-PR-ban (a generátor E2-javítása)
A generált állítás-napló minden K-tételébe beírja a hely `funkcio` mezőjét; ha a nagyító-jelölést tartalmazza, a CI E2-szabálya (a nagyító-jelölés csak proveniencia-sorral) HIBÁ-t ad, mert a K-szakaszban nincs proveniencia-sor. Az első körben ez 5 E2-HIBA volt a HAMART-001 naplójában. A hiba oka a generátorban van, nem az adatban, ezért ott javult: a Funkció-mező sora saját, determinisztikus proveniencia-zárójelet kap (scope=az adatsor, ts=az adatsor saját `ts=` értéke). A javítás nélkül a KI12 kész-mércéje (újragenerált napló, zöld CI) nem teljesülhetett, ezért a próza-PR-ban van, nem külön PR-ban.

## A mondatváltozások listája (a KI19-nek)
A régi és az új mondat tételenként: `naplok/F241_KI12_mondatparok.md` (1–4. pont; az 5. pont elvetve). Összefoglalva:
| tétel | hely | változás |
|---|---|---|
| K106 | `adat/elofordulasok.tsv` 229 (Zsolt 74:20), `kapcsolodas` | nem a föld telik meg, hanem a föld rejtekhelyei; a föld itt az erec, amely nem tartozik a lánc szavai közé |
| K106 | ugyanott, `funkcio` (a lapon „Funkció:”) | „a megtelt föld” → „a föld erőszakkal telt rejtekhelyei” |
| K68 | `motivumok/HAMART-001.md` 143 | a hat tematikus helyből ötöt a szókeresés megtalál, a Jel 22:3-at a Károli-keresés |
| K45 | `motivumok/HAMART-001.md` 97 | „szó szerint” helyett „a lánc szavai és a Genezis szókapcsolatai”; Sofóniásnál más igével |
| K80 | `motivumok/HAMART-001.md` 159 | csak az Ez 7:6 és az Ámós 8:2 esik a keresésen kívül; az Ez 7:2-t a föld szava hozza |

## Eltérés a tervtől
- A K106 nem a prózában, hanem az adatban állt; a javítása (a `funkcio` mezővel együtt) a KI12 hatókörének bővítése a szerkesztő szavára (a terv írási köre `motivumok/*.md`).
- A K23 nem javult: a szerkesztő elvetette az ítéletet; így a kész-mérce „5 hamis állítás javítva” 4 javítással és 1 elvetéssel teljesül.
- A `/kiadas` lektor-lépése (D40 3.) helyett egy független kör futott a diffre (a kapitány jele: „egy független kör (lektor vagy D44 szerinti), újraellenőrzés nélkül (D46 4.)”).
- A generátor egy sora változott (l. fent); a terv a KI12-re kódot nem írt elő.

## Követő
- A `proza_allitas.py` álpozitívja: a „föld szava … nem a lánc szava” fordulatból a föld lánc-szavának (adámá, H0127) jelenlétét olvassa ki, és ELTÉR-t ad egy olyan versre, amelyben a mondat épp a hiányát mondja ki (Zsolt 74:20, a K106 jóváhagyott első alakja); javasolt új tétel a kiadás utáni listára (`naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md`, az an) után), a felvétele a kapitányé.

## Független ellenőrzés
- **1. kör** (fuggetlen-ellenor, claude-opus-5-5, a `18b0bcefd..257356a71` diffre): ELTÉRÉS: 4 tétel. (1) piros CI: 46 E5 (a K-címsorok átszámozása, a commit-üzenetből hiányzó TÖRLÉS-SZÁNDÉKOS sor) és 5 E2 (nagyító-jelölés proveniencia nélkül a generált naplóban); (2) a Zsolt 74:20 `funkcio` mezője ugyanazt a hamis állítást hordozta; (3) a K45 új lexikai állítása és a K106 adatsor proveniencia nélkül; (4) a jelentés sorszámai, a 254-es sorszám és a CI állapota. A négy új mondat minden tényállítását saját lekérdezéssel igazolta.
- **Javítókör:** (1) TÖRLÉS-SZÁNDÉKOS sor a commit-üzenetben (`elojavit.py --e5-jelol`), a generátor E2-javítása; (2) a `funkcio` mező javítva a szerkesztő szavára; (3) proveniencia a Remez-sorban és az adatsor proveniencia-mezőjében; (4) ez a jelentés. Újraellenőrzés a kapitány jele szerint nincs (D46 4.); a mérce a zöld CI.
