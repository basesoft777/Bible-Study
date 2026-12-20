# F241-KI12: a próza igazoltan hamis állításainak javítása (2026-12-20)

**Mért lelet:** 5 igazoltan hamis állításból 4 javítva (HAMART-001: K45, K68, K80 a forrásban, K106 az adatban), 1 elvetve (ISTENTISZT-001 K23, szerkesztői döntés); a `proza_allitas.py` újrafuttatva: ELTÉR 0 mindkét lapon (HAMART-001: 119 egyezik, 271 kézi sor; ISTENTISZT-001: 39 egyezik, 161 kézi sor); a négy régi mondat a generált naplóban 0-szor fordul elő.

*Gazda: claude-opus-5-5 (a modell-ellenőrzés egyezett); a próza egy kézben, a két forrás teljes elolvasása után. Ág: `claude/f241-ki12-proza`; az első rész (mondatpárok): PR #1302, beolvadt. Lapgen nem futott (a lépés nem generál lapot). | scope=HAMART-001, ISTENTISZT-001 | forras=eszkozok/proza_allitas.py | ts=2026-12-20*

**Alap:** a szerkesztő, 2026-12-19: „Igen, elfogadom” (D40, a kiadási terv); 2026-12-20: „Indítsd most a KI12 első részét”; a négy mondatpárra „Igen, mehet”; a K23-ra „Ez pont egy ellenpélda , szándékkal maradt”; a K106 szóváltozatára „Igen, mehet” (mind a kapitány továbbításában).

## Mi készült
- `motivumok/HAMART-001.md`: három mondat (K45: 95. sor, Remez; K68: 141. sor, Módszertan; K80: 157. sor, 3. nyitott kérdés) és egy NAPLO-sor a fejben.
- `adat/elofordulasok.tsv` 229. sor (HAMART-001 · Zsolt 74:20), `kapcsolodas` mező (K106); írás előtt sor-összevetés: 254 sor, pontosan egy sor egy mezője változott; a sor proveniencia-mezője `manual` maradt.
- `naplok/ALLITAS_HAMART-001.md`, `naplok/ALLITAS_ISTENTISZT-001.md`: újragenerálva (`proza_allitas.py`). Az ISTENTISZT-001 forrása nem változott; a naplója a main régi állapotához képest frissült.
- `naplok/F241_KI12_mondatparok.md`: a K106 beírt változata.

## A mondatváltozások listája (a KI19-nek)
A régi és az új mondat tételenként: `naplok/F241_KI12_mondatparok.md` (1–4. pont; az 5. pont elvetve). Összefoglalva:
| tétel | hely | változás |
|---|---|---|
| K106 | `adat/elofordulasok.tsv` 229 (Zsolt 74:20) | nem a föld telik meg, hanem a föld rejtekhelyei; a föld itt az erec |
| K68 | `motivumok/HAMART-001.md` 141 | a hat tematikus helyből ötöt a szókeresés megtalál, a Jel 22:3-at a Károli-keresés |
| K45 | `motivumok/HAMART-001.md` 95 | „szó szerint” helyett „a lánc szavai és a Genezis szókapcsolatai”; Sofóniásnál más igével |
| K80 | `motivumok/HAMART-001.md` 157 | csak az Ez 7:6 és az Ámós 8:2 esik a keresésen kívül; az Ez 7:2-t a föld szava hozza |

## Eltérés a tervtől
- A K106 nem a prózában, hanem az adatban állt; a javítása a KI12 hatókörének bővítése a szerkesztő szavára (a terv írási köre `motivumok/*.md`).
- A K23 nem javult: a szerkesztő elvetette az ítéletet; így a kész-mérce „5 hamis állítás javítva” 4 javítással és 1 elvetéssel teljesül.
- A `/kiadas` lektor-lépése (D40 3.) helyett egy független kör futott a diffre (a kapitány jele: „egy független kör (lektor vagy D44 szerinti), újraellenőrzés nélkül (D46 4.)”).

## Követő
- A `proza_allitas.py` álpozitívja: a „föld szava … nem a lánc szava” fordulatból a föld lánc-szavának (adámá, H0127) jelenlétét olvassa ki, és ELTÉR-t ad egy olyan versre, amelyben a mondat épp a hiányát mondja ki (Zsolt 74:20, a K106 jóváhagyott első alakja); javasolt új tétel a kiadás utáni listára (`naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md`, az an) után), a felvétele a kapitányé.

## Független ellenőrzés
(a független kör után kerül ide)
