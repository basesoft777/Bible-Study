# Kérdés a tanácsadónak (Fable): statikus, dinamikus vagy saját app az olvasónak

*Kelt: 2026-12-01. Címzett: Fable (külső tanácsadó). A szerkesztő kérése: „Vizsgáljuk ezt újra felül. Kapja meg ez eredményeket a tanácsadó is.” Kért válasz: kb. 40–70 sor, pontonként. **Kritikus második véleményt kérünk**, nem megerősítést: hol téved a felülvizsgálat, mi hiányzik belőle, mi a jobb út. Ha a statikus út (DT990) mégis a jobb, mondd ki; ha az app, azt is. A kivonat csak tényeket ad forrással; ahol nincs adat, kiírom. Repó: a felülvizsgálat ága (`claude/olvaso-statikus-ujravizsgalat-aca396`, alap: `origin/main` 730ee21a). A teljes felülvizsgálat: `naplok/OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md`.*

## A szerkesztő kérdése szó szerint

„összevetve az előző felmérés eredményével : érdemes ezzel küszködni statikusan? Ha jól gondolom kis változtatásnál is újra kell generálni a lapokat? Dinamikus felülettel ez kisebb gond? Saját appal ez még kevésbe gond? Vizsgáljuk ezt újra felül.”

Kiegészítések (az integrátoron át, szó szerint): „Én azt látom - ez sok-sok hibalehetőség”; „https://github.com/eliranwong/UniqueBible/wiki - app újrahasznositás? hogy nem nulláról induljon”.

## 1. Rögzített keret (DONTESEK.md)

- **DT990:** statikus mag + vékony API, a blokk-jegyzék adatként, letisztult alapnézet; munkát nem indít, a lapgenerátor (218c) után jön. Alapja: `naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md`, három külső modell egybehangzó, forrás nélküli javaslata („a ritkán változó tartalmat előre kell generálni”).
- **DT974:** a VPS marad (KVM S: 1 vCPU, 2 GB RAM, 20 GB NVMe; DT129), elé ingyenes Cloudflare; a sor szövege: „A statikus előgenerálás megmarad (a VPS szolgálja ki, a Cloudflare gyorsít; az offline-hoz is kell)”.
- **DT983–DT988:** offline három fokozatban (automatikus; ingyenes letöltés ≈ 6,3 MB; előfizetői, ill. megvett modul ≈ 25 MB adatként); aláírt, lejáratos jegy, 7 nap türelmi idő; titkosítás nélkül, vízjellel; 3 eszköz; szinkron az első változatban nincs. A szerkesztő: az offline „a legfontosabb”. DT963/DT964: 30 napos mindenelőfizetés, a BDB, a Thayer és a cikkek külön is megvehetők.
- Az offline terv technikai javaslatai (nem szerkesztői döntés): D2: a kártya blokktöredékenként előrenderelt HTML (a szókártyák együtt ≈ 80 MB gzip, adatként ≈ 23 MB); D9: darabhash-es manifest, csak a változott darab töltődik le.

## 2. Tények a felülvizsgálatból (forrással)

- **Mért (M1, `pardes.db`, `token_strong`):** egy héber Strong-szám a fejezetek mediánjában 2-ben áll (p90 29, p99 322, max 926 a 929-ből); görögnél medián 2 (p90 18, max 260 a 260-ból). Véletlen 100 javított héber szó a 929 ószövetségi fejezetből mediánban 757-et érint; 10 szó 96,5-öt. Ez csak akkor számít, ha a fejezetlap beágyazza a szó adatát. A mai fejezetlap a BDB-fordításokat `IN (…)`-val lekérdezi (`naplok/OLVASO_LASSUSAG_MERES_2026-11-30.md` M4), de hogy pontosan mit ágyaz be, azt **nem néztem meg** a sablonban.
- **Mért (M2):** a teljes `pardes.db` 1,18 GB, gzip -1-gyel 361,5 MB.
- **Mért (M3):** 2026 novemberében a mainre 179 first-parent commit írt `adat/`-ba vagy `konkordancia/`-ba (30 napból 21-en; felső korlát, nem mind jut az olvasóig); az olvasó sablonjait, statikus fájljait és arculatát 16 commit írta.
- **Repó, korábbi mérés:** melegen a fejezet 25–91 ms (a leghosszabb 273), a szó-lap 92–275 ms; hidegen 0,7–14 s, de WSL-vendégben, vhdx-en, nem valódi SSD-n (`OLVASO_LASSUSAG_MERES`). Az adatbázis építése 82–84 s volt 895 MB-nál (`naplok/PARDES_DB_UJRAEPIT_zaras.md`).
- **Becslés (nem mérés):** a teljes statikus építés egy folyamatban 32–50 perc, ×1,7-del 55–85 perc; a teljes készlet ≈ 1,2 GB nyers, ≈ 0,1 GB gzip. Az 5 000 lapos próbaépítés (a te 11-30-i javaslatod) **nem futott**.
- **Web (2026-12-01):** Cloudflare Free: teljes ürítés percenként 5 kéréssel, URL szerint 800 URL/s; Apple fejlesztői program 99 USD/év, 15% jutalék (Small Business, ill. minősülő előfizetés); Google Play 25 USD egyszer, előfizetésre 15%, 2026-06-30-tól új EGT-, brit és USA-beli díjszerkezettel, amelynek rátáját nem tudtam kiolvasni; Apple „reader app” kivétel csak magazin, újság, könyv, hang, zene vagy videó elsődleges funkcióval, alkalmazáson belüli vásárlás nélkül. Az URL-ek a felülvizsgálat „Források” részében.
- **Ellenpélda:** a kjvstudy.org (Python, Jinja2, SQLite) előbb bevezette, majd törölte a statikus réteget, mert a meleg app amúgy is gyors volt (`naplok/OLVASO_STATIKUS_GENERATOR_FELMERES_2_2026-11-30.md`).

- **UniqueBible (M4, elsődleges forrás, 2026-12-01):** a LICENSE GPL 3; asztali Python/Qt (Windows, macOS, Linux, ChromeOS); Androidon csak Termuxban parancssorból vagy helyi http-szerverként; iOS-en iSH-ban, a wiki szerint „highly experimental”, „runs very slow, even on an iPhone 12”; áruházi mobilapp nincs; fizetési vagy modulvásárlási mechanizmus nincs. A modul SQLite: a lexikon `Lexicon(Topic, Definition)`, Strong-kulccsal, HTML-értékkel. Az utolsó PyPI-kiadás 0.2.28 (2025-12-25); 2026 júniusa óta 4 commit, a két novemberi csak a README. A README az utódhoz küld (BibleMate Desktop Go-ban, BibleMate Web). A repó iránya: „a kód nem nyílt, csak az adat” (`naplok/F175K_KJV_STRONG_jelentes.md` 86. sor).
- **Hibalehetőség (saját összeszámolás, nem mérés; a felülvizsgálat 4.1):** mozgó részek A 8, B 6, D 5, C 10+; egy adatjavítás lépései A 8, B 7, D 5. A néma hibák (elavult lap, offline–online eltérés, félbemaradt feltöltés, gyorsítótár-eltérés, appverzió-eltérés, két renderelő eltérése) és a kapuk a 4.1 táblájában.

## 3. A felülvizsgálat ajánlása (amit bírálni kérünk)

**A DT990 módosuljon: „egy renderelő, élő web igény szerinti lemez-gyorsítótárral (nginx `proxy_cache` + Cloudflare, ürítés kiadáskor), előre csak az offline csomag”.** A laptervbe kerüljön szabálynak, hogy a fejezetlap a szó adatát nem ágyazza be, csak hivatkozik rá. A teljes előgyártás csak akkor jöjjön vissza, ha a VPS-en mért hideg idő a lemez-gyorsítótár mellett is rossz. A gyorsítótár-kulcs a kiadás-azonosító legyen, mert így az elavult lap hibaosztálya kiesik. UniqueBible-fork ne legyen: GPL, mobilon csak kísérleti, és legfeljebb 4–8 órát spórol; a szabad réteg UBA-modulként exportálható (3–6 óra). Saját app most ne; ha az első iOS-offline próba (főképernyős webalkalmazás, a 7 napos törlés) megbukik, akkor vékony app-héj ugyanazzal a renderelővel. Munka (×1,7, becslés): statikus 21–34, dinamikus 21–34, vegyes 22–36, app + web 55–100 session-óra; ebből a közös offline csomag 17–27 (saját becslés, a repóban nincs rá szám).

## Hiányok (nem tudom)

- A hideg olvasás a VPS NVMe-jén, 2 GB RAM mellett: nem mért. Ezen áll vagy bukik a dinamikus út.
- A `pardes.db` rsync-deltája újraépítés után: nem mért.
- A mai fejezetlap pontosan mit ágyaz be a szókártyából: nem néztem meg.
- Hogy egy bibliai lexikon „könyv”-e az Apple reader-app értelmében: nem tudom.

## Kérdések

1. Igaz-e a szerkesztő feltevése („kis változtatásnál is újra kell generálni”), és jól mérte-e a felülvizsgálat? Hiányzik-e kiváltó (pl. a navigáció, a mutatólapok, a keresőindex, a `Cache-Tag` szerinti ürítés)?
2. A dinamikus út a 2 GB RAM-os, 1 vCPU-s VPS-en: reális-e, vagy épp ez a gép teszi szükségessé a statikus előgyártást? Mit mérnél meg előbb, és mekkora hideg időnél fordulna az ajánlás?
3. Az „igény szerinti lemez-gyorsítótár” valóban felváltja-e a teljes előgyártást (ritka lapok, keresőrobot-bejárás, a Flask kiesése, a fizetős lapok kizárása a gyorsítótárból)? Mi a gyenge pontja?
4. Az offline csomag: blokktöredékként előrenderelve (egy renderelő, ≈ 80 MB szókártya) vagy nyers adatként kliensoldali renderelővel (≈ 25 MB, két renderelő)? Változtat-e ezen a dinamikus irány?
5. Az app: jó-e a „most ne, csak ha az iOS-próba megbukik” sorrend? Alábecsüli-e a felülvizsgálat az app offline-előnyét vagy a költségét (34–68 óra, áruházi fizetés, platformonkénti kiadás)?
6. **Hibalehetőség.** A szerkesztő mondata szó szerint: „Én azt látom - ez sok-sok hibalehetőség”. Útonként: hány mozgó rész van, hány helyen kell egy változásnak átfutnia, mi romolhat el némán (elavult lap, eltérő offline és online találat, félbemaradt feltöltés, gyorsítótár-eltérés, appverzió-eltérés), és melyiket fogja meg gépi kapu. Jó-e a 4.1 táblája, mi hiányzik belőle, és melyik útnál a legkevesebb a néma hiba?
7. **UniqueBible.** „https://github.com/eliranwong/UniqueBible/wiki - app újrahasznositás? hogy nem nulláról induljon”. Helyes-e a felülvizsgálat 3.1 pontja: (a) a GPL és a fizetős, előfizetéses, modulos terjesztés, illetve a „kód nem nyílt” irány ütközése; (b) a modulformátum és a mi adatunk betölthetősége; (c) a platformok, az offline és a karbantartottság; (d) a megspórolható óra és az új hibalehetőség? Érdemes-e a modul-export a szabad rétegre?
8. Bármi, amit nem kérdeztünk, de hibának látsz: rossz szám, rossz következtetés, kimaradt út (pl. Cloudflare Workers + R2, sqlite-wasm, statikus a forró halmazra, élő a hosszú farokra).
