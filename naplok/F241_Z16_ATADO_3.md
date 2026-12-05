# F241 Z16 — átadó a 3. gazdától (2026-12-05, kontextus-csere a 250 ezres jelzésnél, a 300 ezres plafon előtt)

**Állapot: a 3. köteg kódja és adata kész, de GENERÁLÁSSAL NEM IGAZOLT** (a TEREMT-001 próbafutása a gépsorban egy másik session kizárólagos futása mögött várt; leállítottam, hogy a cserével ne ragadjon a sorban). Az első teendő: a TEREMT-001 generálása (ATADO_1 „Munkamód”), és a lent felsorolt helyek megnézése a lapon. A G5 első része (O49, Új 1, O57) egy korábbi próbafutáson **igazolt** (a 3. szakasz a várt alakban jött), a többi nem.

Ág: `claude/f241-z16-teremt001-javitokor`. Modell: claude-opus-5-5. Gép: VPS. Az irányadó továbbra is az ATADO_1 (munkamód) és az ATADO_2; ez csak a változást írja le. Kapu, teljes tesztsor, PR még nincs.

## A 3. köteg (kódhely, döntés; technikai döntések, DT920 — a jelentésbe)
- **O49 (igazolt):** a sok sor végén álló azonos záró mondat egyszer, a mérce sora alatt: `bemenet/vizsgalt.kozos_zaro` (≥`konfig.KIZART_KOZOS_INDOK_SOR`=3 sor, ≥`KIZART_KOZOS_INDOK_SZO`=8 szó; a sor új `lapra` mezője a lapra kerülő szöveg), `szamitas/kizart.KizartSzakasz.kozos_indok`, sablon `k3.kozos_indok` („*{mondat} Ez az alábbi táblák minden sorára érvényes.*”; az utolsó alak a próbafutás után változott, nem látott).
- **Új 1 (igazolt):** a `k3.indok.osszesito` előtag elmarad, ha a „Miért” cella csoportos (`md/kizart.miert_csoportos`).
- **O57:** `bemenet/vizsgalt.cimke_tartalom_ismetles` (a címke első tagmondatának ≥5 betűs szavai mind az indokban → a címke nem rakódik rá); csak a 3. szakaszé, a 6. szakasz `kh.cimke_ismetles`-e változatlan. Nézd: Jel 21:1 cella.
- **O51/O21:** `bemenet/kereszthiv.nevelo_felold` (a „a(z)” a következő szó, héber/görög szónál a zárójeles kiejtés szerint; a `_indok` elején, a 3. és a 6. szakaszra is). Adat: `naplok/F241_Z16_b76.py --ir` (lefutott): 8 új és 3 módosított B76-sor („csoportjának szava” → „szócsaládjába tartozó szó”, „ἄβυσσος-t ír” → „az ἄβυσσος szót használja”); a névtábla két `ok_leiras_cella` sora (cserek.txt). Döntés: `dontesek/uj/f241-z16-teremt001-javitokor.md` DT-F241z16a.
- **O32:** `s6.olvasoi`, `s6.olvasoi.nincs`, `s8.olvasoi` („{lelet} {kov}.”), `s8.kov.*` teljes mondatként — a „Következtetés:” címke el.
- **O70:** `md/szocikkek._teologiai`: csak TWOT-számnál egy mondat (`s4.p3.twot.csak`).
- **O71:** `s4.p6.rovid` az arányt (a/b) nem mondja, az 5. szakaszra utal; a hívó (`md/lxx.rovid_mondat`) a két paramétert nem adja. „A Septuaginta hídja” (Miért fontos) kézi rés: **kézi próza, jelezve**.
- **O89:** `md/lxx.osszesites`: a nullás esetfajta nem kerül az összegsorba (`s5.osszesites` most `{mondatok| }`, új `s5.osszesites.esetek`, `.eset.*`, `.fuggoben`, `.szamozas`).
- **O52:** kánoni sorrend: `szamitas/vizsgalat.peldak` (1.3 példái) és `szamitas/kizart.szamit` (a 3. szakasz tábláinak sorai és az okok példái; a számítás a döntésnapló sorrendjében marad). **A HAMART-001 és az ISTENTISZT-001 3. szakaszának sorrendje is változhat: a jelentésbe.**
- **O74:** `szamitas/szotari_sece.tabla`: a motívum saját szava a 4.5 táblában a motívum írásképével (`self.f.szo(...).alak`). A „rahab” (indok, adat) ↔ „rachav” (kiejtéstábla): jelzés a jelentésbe.
- **O78:** új `FeloldasFajta.SZAKSZO`; `bemenet/kartya.szakszavak` (a `kartya_lap` láncában a `rovidites` után): status absolutus/constructus, „||”, J, P forrásjel, ZAW, KAT³ → `<abbr>` a névtábla `bdb_szakszo` sorával; `szamitas/kartya.KartyaJel.szakszo`; `md/kartya` → `s4.p2.jel.abbr.szakszo`. A `burkol` jelölésbe nyúló helyet kihagyja (JeloltHiba). **Nem futott: ez a legkockázatosabb rész** (a `Jeloles` harmadik paramétere, a kártya-kapuk); ha bukik, a teszt_kartya mintáját nézd.
- **O10, O44: kézi próza, jelezve** (a 10. szakasz „Mit jelent ez a négy szint?” és a 2.1 próza a forrásé; a sablonmondat `res.olvasoi.ertelmezes` egy sor).
- A `naplok/F241_Z16_csere.py` új névtábla-sort is felvesz (a `hol` mezővel). A `TERKEP.md` újragenerálva.

## Jób 41 (DT-F241z16b) — a lánc lelete, a javítás még NEM készült el
- **A hiba oka:** `naplok/KAROLI_KK1b_fejezetosztaly_general.py` 108–113. sor: ha a Károli és a KJV fejezet-versszáma egyezik (`k == j`), a fejezet `KJV` osztályú, az MT-t nem nézi; a Jób 41-nél az `mt_max` ráadásul üres, mert a `TAHOT_kivonat.tsv` a STEPBible kettős hivatkozása miatt e tartományt KJV-számozással hozza (Jób 41: 148 sor, 34 vers). A `KAROLI_KK1b_kulcstabla_general.py` KJV-ágában az `igehely_mt` mindig üres (a tábla szabálya: KJV = Károli = KJV = MT). Ugyanígy osztályozott, MT-ben eltérő fejezetek (`k == j != t`): 4Móz 30 (MT 17), Ézs 8 (MT 23), Hós 12 (MT 15) — ezek a javítótáblában már kezeltek-e, nézd meg (a `Karoli_versmegfeleltetes_javitas.tsv`); ha nem, a jelentésbe „talált hiba, az integrátorra vár”.
- **Teendő:** 34 sor a `konkordancia/Karoli_versmegfeleltetes_javitas.tsv`-be a Jóel-sorok mintájára (oszlopok: igehely_karoli, igehely_kjv, igehely_mt, osztaly=KEZI, forras, megjegyzes `elozo: 41:n||KJV|szamlalas| · …`, proveniencia `scope=gepi:Jób 41 … | forras=TAHOT_kivonat.tsv (40:25 és 41:1 kezdő szava) | dontes=DT-F241z16b | ts=…`); Károli 41:1–8 → MT 40:25–32, 41:9–34 → MT 41:1–26. Utána `naplok/KAROLI_KK4_tabla_veglegesit.py` (a javítást az `eszkozok/versmegf_javitas.py` alkalmazza), majd a fogyasztók (`grep -rln Karoli_versmegfeleltetes eszkozok`: generátor, `sqlite_epit.py`, olvasó-tesztek), a `PARDES_DB` újraépítése, ha a séma/adat kell neki (CSAPDAK „Két gép”), és a visszaesés-kapu. Az O66 (a BDB „Jób 41:24” kiemelése) ezzel a gyökérrel javulhat: a lapon ellenőrizd.
- A Jób 40 üres héber sorai: egy jelentés-sor, „talált hiba, a szerkesztőre vár”.

## Hátra
1. A TEREMT-001 generálása, a 3. köteg ellenőrzése a lapon (fent minden tétel helye), hiba esetén javítás.
2. O82 (πόντος, `szamitas/lxx.py`, N249), O66 (a Jób 41 után).
3. A Jób 41 javítása (fent).
4. Zárás az ATADO_2 4. pontja szerint (kapuk, `mondatok.md` a `mondatok.tsv`-ből, tesztek, visszaesés-kapu a három lapra az alaplapokhoz — a main 4592d666-ról, teljes lapgen-tesztsor `--kizarolagos`, `push_elott.py` venv-vel, PR, `/code-review high`, független ellenőr, jelentés).
