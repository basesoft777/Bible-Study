RENDBEN

**Tartomány:** `20aa806d0..309a58bed` (1 commit, 2 naplófájl) · **szint:** újraellenőrzés, csak a különbségre · **modell:** claude-opus-5-6

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| Hatókör | OK | – | `git diff --stat`: a `naplok/BSB_VERSEK_HELYE_2026-12-29.md` egy sora és az új `naplok/ELLENOR_BSB_VERSEK_HELYE_2.md` (22 sor). A módosított sorban csak a „Hét” → „Hat” és a Zsolt 13:6 törlése változott. |
| Hat vers: egy BSB-vers a 2026-12-13-i adatbázisban | OK | `naplok/BSB_VERSEK_HELYE_2026-12-29.md:36` | `bsb` tábla, `step_nyers` igehelyenként: 4Móz 29:39 ← `Num.29.39`; Hós 1:11 ← `Hos.1.11`; Jób 16:22 ← `Job.16.22`; Préd 2:26 ← `Ecc.2.26`; Péld 11:31 ← `Pro.11.31`; Ézs 9:20 ← `Isa.9.20`. A javított adatbázisban ugyanezek. |
| Hat vers: a Károli-vers két verset von össze | OK | `…:36` | A `vers.karoli_szoveg` a másik rész szövegét is tartalmazza; a `kjv` tábla mind a hatnál két KJV-verset rendel hozzá. |
| Hat vers: a másik rész hiányzik | OK | `…:36` | `Num.30.1`, `Hos.2.1`, `Job.17.1`, `Ecc.2.25`, `Pro.12.1`, `Isa.9.19`: egyik sincs egyik adatbázis `bsb` táblájában sem; a `BSB_Strongs.tsv` szövegük szerint ezek a hiányzó részek. |
| A lista teljes | OK | `…:36` | A `kjv` táblában egynél több KJV-verset kapó Károli-versek a 36 BSB-könyvben, amelyek mellett a 2026-12-13-i adatbázisban BSB-vers állt: pontosan hét, a hat és a Zsolt 13:6. A többi mellett akkor nem állt BSB-vers (Jób 36:33, Ézs 64:1, Hós 11:11, zsoltárfeliratos 1. versek). |
| A Zsolt 13:6 kivétele | OK | `…:36` | A `Psa.13.6` a teljes Károli-verset adja („But I have trusted … for He has been good to me”); a `Psa.13.5` a Zsolt 13:5 mellett áll. Nincs hiányzó rész. |
| A jelentés másolata | OK | `naplok/ELLENOR_BSB_VERSEK_HELYE_2.md` | `git diff --no-index --ignore-space-at-eol` az `ELLENOR_bsb_2.md`-vel: nincs eltérés. |

**A teljesség korlátja:** a lista a `kjv` tábla vershozzárendelésére épül; ha ott egy összevonás nincs jelölve, ez a lekérdezés nem látja. A 45 legnagyobb Károli/BSB szöveghossz-arányú vers között ilyen jel nem volt.

**Nem futott** (a kérés szerint): teszt, lapgen, code-review. A CI-t ebben a körben nem néztem.

*proveniencia: scope=`vers`, `bsb`, `kjv` tábla (pardes.db 2026-12-13 és a munkafa pardes.db-je, mode=ro), BSB_Strongs.tsv | forras=saját csak olvasó lekérdezés | ts=2026-12-29*
