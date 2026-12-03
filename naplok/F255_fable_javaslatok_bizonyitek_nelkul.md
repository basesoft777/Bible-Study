# F255 — a hat Fable-válasz javaslatai: a bizonyíték nélküli és a bizonytalan sorok

*2026-12-03, F255 (claude/javaslat-or-fc549a). Állapotuk a Fable-válaszok javaslattáblájában `N-F255a (<azonosító>)`; a döntés soronként a szerkesztőé vagy az integrátoré, a fiókműveletek (K11–K13, I7, K8) a szerkesztőéi. Három csak olvasó Explore-alágens gyűjtötte; a bizonyítékot az origin/main 65f4080f-en nézték (DONTESEK, IRANY, FELADATOK, briefek, NYITOTT, otlettar, git log). A bizonyítékos sorokat még nem szúrtam ki egyenként.*

**Számok:** 94 különálló javaslat (az első számolás 93-at adott; a GENERATOR_KAPUK táblája 18 sort tartalmaz, nem 17-et). 48 kapott bizonyítékos állapotot (feladat, DT/D, N, lezárva commit-tal, elvetve). **27 sornak nincs bizonyítéka** (ebből egy részben fedett; a 26. pont két sor), **19 bizonytalan.** A 27 a megállási küszöb (20) fölött van.

Jelölés: S = STATIKUS_OLVASO, G = GENERATOR_KAPUK, L = LASSITOK, I = INTEGRATOR_VALTOZASOK, O = OLVASO_UJRAVIZSGALAT, K = KET_GEP.

## Nincs bizonyíték (27)
1. S4 (hiányok): a „bájtra azonos” kapu azonos kiadáson, lábléc nélkül hasonlítson; különben a statikus lap sosem egyezik az élővel.
2. S5: egy hivatkozás-ellenőrző kapu megfogná a kimenet törött belső linkjeit.
3. S6: az nginx tegye rá a biztonsági fejléceket, és adjon előre kiírt 404-lapot; különben a CSP csendben eltűnik.
4. S8: tartalomhash a statikus fájlnevekben, telepítéskor Cloudflare-ürítés; véd az elavult gyorsítótár ellen.
5. S9: legyen leírt telepítési út (hol épül, előtömörítés, helyigény).
6. S13: Cloudflare + nginx csak a VPS-re kerüléskor, átmenetnek most ne.
7. S15: az építés nyilvános szinten fusson, és egy kapu keresse a fizetős blokkok azonosítóit; ez állítaná meg a fizetős tartalom kiszivárgását.
8. S16: a jogosultság határa essen blokkhatárra (a tervezőtábla dönti el).
9. S17 (nginx-rész; az előolvasás és az indexek része N-F76n, N230–N232): előmelegített nginx-gyorsítótár átmenetként.
10. G9: a szakasz-diff (D19) nyugdíjazása a HAMART kiadása után, a visszaesés-kapuval való átfedés miatt.
11. G10: mérni a teljes push előtti kapu idejét és a független ellenőr gépen túli találatait.
12. G13: eldöntendő, hogy a teljes push előtti kapu is a kapcsolótáblába tartozik-e.
13. G14: a `/kiadas` bukjon, ha bármely kapu nem szigorú módban áll; így a „218c lezárásáig” lejáratot gép őrizné.
14. **G15: ANTROP-001 előmérés munka módban (csak a bukáslista)**: a ma kiesett tétel; az ismeretlen hibafajták a gazda idején derülnének ki.
15. G16: egy összevont jóváhagyási kör a PR3 P1–P5-re és a HAMART/ISTENTISZT visszaeséseire.
16. L4: a sorban álló helyi kapu háttérben induljon, a session ne fordulókkal várjon.
17. I7: a Zenodo-1.1 DOI a feltöltésig helyőrző a kéziratban.
18. I8: CI-kapu zárja az `adat/karoli_strong/` és `f172/keret.tsv` útvonalat a JOHD-beküldésig.
19. I14: az eredmény nélküli kapufutás nem számít zöldnek (a #951 esete).
20. I17: a push-hook előtt mérni az F244 hatását az E26-pirosakra.
21. O7: a munkatáblák nélküli, külön olvasói adatbázis mérése (0,5–1 óra).
22. O8: a Flask írja fájlba a lapot építéskulcsos könyvtárba, az nginx `try_files`-szal adja (`proxy_cache` helyett).
23. O12: további gépi kapuk: füstteszt Cloudflare-en át, atomi manifestcsere, 2×50 összevetés.
24. O15: a Cloudflare-ürítés elhagyható rövid HTML-lejárattal és ETag-gel.
25. K11: a VPS függő újraindítását két session közé kell időzíteni.
26. K12–K13 (két sor): a webkonzol mint visszaút, egyszer kipróbálva; a gh token egy repóra szűkítve, lejárattal, `chmod 600`-zal (fiókművelet: a szerkesztőé).

## Részben kész, a maradék nyitott
- K14: a Python-eltérés bájtos összevetése a helyi géppel, és hogy a generált lap egy kijelölt gépről jöjjön; csak a két VPS-Python-verzió van összevetve (3a21e101, PR #992).

## Bizonytalan (19)
- S3: a szóra koppintás statikus töredéke vagy élő útja; a DT1007 a panelt a kliensbe teszi, a töredék sorsa nyitott.
- S7: teljes újraépítés új könyvtárba, atomi cserével; a DT1007 „építéskulcs”-a csak részben fedi.
- S10: a szó-lapok száma (13 525 vagy 14 347): nincs feloldva.
- S12: az interlineáris réteg külön fájlban, `localStorage`-ban; a DT1007 csak a sütimentességet fedi.
- G5: a 4. kapu (olvasói szöveg a kódban tilos): kimaradt a D48-ból, de kifejezett elvetés nincs.
- G7: a 2. gyökér kapuja: a javítás kész (#983), a kapunak nincs nyoma.
- G12: az E44 fordított iránya: a „minden többmódú kapunak sora” fele nincs meg.
- G18: a 112 sor gyökér × (megszűnt/maradt/nem mérhető) táblája; a Z12 mechanizmus szerint bont, 29 tétel nem mért.
- L1: az F251 PR-ok a Z13 mögé: a sorrend egyezik, döntés nincs.
- L5: a 250 ezres hook-üzenet ne hívjon cserére: a DT1020 elfogadta, az F252 nem hozta át, a DT1023 név szerint nem halasztja (csak a #980-ban van meg).
- I5: melyik ágon készül az 1.1-es kézirat.
- I6: a kézirat két „1.1”-e egy definícióra (a konvenció-döntés helyőrzője csak a johd-validacio ágon áll).
- I13: PreToolUse-hook a `git push`-ra (csak a DT1004 általános szüneteltetése vonatkozhat rá).
- I15: az N258 gazdája és helye a sorrendben (az N258 él, de gazda nélkül).
- O3: közös építéskulcs a lapban, a manifestben és a service workerben (csak a felülvizsgálat vette át).
- O4: a teljes címlista bejárása mint kiadási kapu (csak a felülvizsgálat vette át).
- O11: ha app kell, vékony héj a webes olvasón (az IRANY csak a „saját app most nem”-et mondja).
- K8: állandó felhatalmazás a VPS lépéshatári pusholásához („Push csak kérésre” mellett).
- K9: melyik útvonalat figyeli a döntésfájl-hook a VPS-en (a hook a próbalap utánra halasztva).
