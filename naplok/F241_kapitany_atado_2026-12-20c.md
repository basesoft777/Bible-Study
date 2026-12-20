# F241 — kapitányi átadó, 2026-12-20 19:00 (élő ügyek)

*A szerkesztő a cserét kérte (2026-12-20: „Írd meg az átadót, cserélünk”), 333 ezer tokennél, a 300 ezres küszöb fölött; a küszöbjelzés elmaradt („nem szóltál a 300k ról”). Az előd: `claude-opus-5-5`, effort medium. Ami azóta változott, azt az élő állapot dönti el.*

## Munkamód (önállóan)

- Szerep: orkesztrátor, a terv kapitánya (`naplok/F241_IRANYITAS.md` D41). Kért modell `claude-opus-5-5`, effort medium (D42); mérlegelő tervezés Opus xhigh alágensben, de csak valódi tervezési döntésnél (D50 tanulsága lent).
- A fő munkafán (`C:\Users\bases\Desktop\Bible-Study`, `main`) nem szerkesztesz; saját PR D: alatti worktree-ben. Merge: `python eszkozok/merge_kesz.py <n>`, utána `git merge --ff-only origin/main` a fő munkafán.
- A szerkesztő: rövid válaszok, csak a kritikus út; minden szálról gyakori, rövid állapot. Új rendszermunka a kiadás előtt csak az ő szavára.
- **Kontextus:** mérd magad (a session átiratának utolsó `usage`-a: input + cache-olvasás + cache-írás); 300 ezernél szólj a szerkesztőnek, csere csak a szavára. A hook ennél a kapitánynál nem jelzett.
- **Gazda vagy alágens:** többlépéses, órás, saját PR-os, saját döntéseket kívánó munka → gazda (top level session, `gazda-indit` váz); egy menetben kész kis PR → Sonnet-alágens. A gazdaindító kapu (`eszkozok/inditas_fugges_or.py`) a tervtábla `fugg` oszlopát nézi: ha a szerkesztő a függés előtt indíttat, előbb a táblát kell igazítani (minta: #1315, #1316). Gazdát csak a szerkesztő saját üzenetére indított körben lehet közvetlenül indítani; más körben kártya (`own_initiative`).

## A kritikus út most

| ki | session | mit csinál | mire vársz |
|---|---|---|---|
| kiadás-gazda | `local_f9b9e42e-9e10-44cb-b41c-fe54fa071991` (Opus medium) | KI11 #1269, fej `a282e4378`: main beolvasztva, a közös `naplok/F241_pontcim_lapi_valtozasok.tsv` unió (1209 sor), újramérés 90 javulás / 1 semleges / 0 romlás, kapu 0, számláló 31, a `hibaokok.tsv` proveniencia-sora javítva. CI 10/10 zöld; a VPS részleges kapu 19:00-kor 42 perce fut (`ssh biblialex-vps "ps -eo etime,args \| grep push_elott"`). | KÉSZ az új fejjel → **merge #1269** (újraellenőrzés nincs, D46). Utána nála: KI13, KI14. |
| KU11-gazda | `local_b42c0ddf-64e2-443e-a461-608120853de0` | KU11 a próbaterv szerint (`naplok/F241_KU11_probaterv_2026-12-20.md`); A szakasz kész (klón `D:\Claude\Bible-Study\mm-ku11`, helyi commit `9167f5ffc`, E45TTeszt 5/6, a `t2e` a B mércéje); a MiniMax B szakasz fut (40 perc), 2 futás a 6-ból. Ág `claude/f241-ku11-taskok`. | ÁLLAPOT/KÉSZ; draft PR; merge csak a KI21 után, a kapitánytól. |
| KI16-gazda | `local_64abcd5a-e51d-419e-b959-9f143165470c` | KI16: két B0-PR átvétele (lent), B0-6 előkészítve (`…\side-session-notes\local_f0d3ff1f-77d7-4196-a7c7-bc457732ba7c\KI16_gazda_B0-6_elokeszites.md`), a #1269 utánra. | Neki kell továbbítani a két Sonnet-alágens jelentését (lent). |
| próza-gazda | `local_4ced770b-7d76-4f1a-80e8-5e2901ed1380` | nincs teendő; a KI15 után a családlista prózaleletei. | — |

**Két Sonnet-alágens, az előd indította, a jelentésük az elődhöz megy (a csere után elvesz):** (a) B0-3/4/5 Thayer-címkék, ág `claude/f241-ki16-thayer-cimkek` (worktree `D:\Claude\Bible-Study\f241-ki16-thayer-cimkek`; 19:00-kor commit még nem volt); (b) B0-7/8 olvasó-csonkok, ág `claude/f241-ki16-olvaso-csonk` (worktree `D:\Claude\Bible-Study\f241-ki16-olvaso-csonk`, commit `02bfc92a5`; a helyi gépsoron 18:54 óta fut a push előtti kapuja, pid 6724). **Teendő:** nézd meg az ágakat és a nyitott PR-okat (`gh pr list --search "f241-ki16"`), és küldd a KI16-gazdának a PR-számokat; ha egy ág félbe maradt, a KI16-gazda viszi tovább.

## Ma bent (2026-12-20, a csere óta)

#1309 (előd átadója, D48, D49) · #1310 KI16-B0-1 doménsor-rend (OLVASO-GYORS, a szerkesztő nézte) · #1311 D50 · #1312 KI13-előmérés és ALVIL-kivonat naplói · #1267 KI10 · #1313 KI16-B0-2 Thayer-jelölőszó (Opus-ellenőr KÉSZ) · #1314 tervtábla KI6/KI11 javítás, hat új B0-lelet, KU11-terv · #1315 KU11 függés feloldva · #1316 KI16 függés feloldva. origin/main `3c6eae159` (19:00).

## Döntések ma (szó szerint)

- D50 (`naplok/F241_IRANYITAS.md`): „Igen, így legyen: előbb Sonnet, MiniMax csak ha kell”. A D49 kiegészítése: párhuzamos MiniMax-futás saját fülön („ez kiüti az egyszere több adatelőkészitést”); a kvótát a szerkesztő követi („nem mérjük majd én követem”).
- A CodeRabbit két `push_elott.py`-lelete: „Nem kell” (nem kerül a kiadás utáni listára).
- KU11: „menjen most” — a próbaterv javaslatai állnak (9 pontos MiniMax-keret, Opus-ellenőr, üres fejléces tábla, merge a KI21 után).
- „Indítsd a gazdát” (KU11), „Indítsd a KI16-gazdát”.
- Tanulság (nem döntés): a determinisztikus adatelőkészítés próbaterve maga a megoldás — a KI13- és az ALVIL-tervező lefuttatta a lekérdezéseket (165 ezer, ill. 221 ezer Opus xhigh token). A briefben ne kérj „ismert megoldást” futtatással, ha a feladat determinisztikus: azt Sonnet futtatja le.

## Mérések (élő, forrással)

- KI13 előmérés: `naplok/F241_KI13_elomeres_2026-12-20.md` (main `b464271f5`): E51 bukó módban 4 ok bukna (SECE-HEBER 0,36 n=20, KAROLI, HU-ILLESZT-SZEMELYJEL, BDB-HIVATKOZAS-STRONG-NINCS), a #1269-cel ötödik BDB-GLOSSZA-ELSO-ALANY; Károli pontosság 1,00, teljesség 0,24. A kiadás-gazda megkapta.
- #1313: 54 Strong jelölőszó-fejglossza → 0 (a szerző mérése; az ellenőr nem igazolta a számot, a tesztet igen). A HAMART-001 lapot nem érinti (a G0264 glosszája ott UBS).
- KI11: 91 egység × 3 nézet, 90 javulás, 1 semleges (H3581), 0 romlás; számláló 122 → 31 (a kiadás-gazda, 2026-12-20T17:17Z, main `b674af559`).

## Nyitott, a szerkesztőnél

- **A MiniMax terhelése** (a szerkesztő, 2026-12-20, a csere közben: „azt gondoltam a minimaxnak nagyobb munkát adunk”): ma a MiniMax csak a KU11 két szakaszát kapta. Az utód első javaslata a szerkesztőnek: a nagyobb, mechanikus vagy jól tesztelhető kódmunkák listája MiniMaxra (pl. a KI16 tiszta kódcsaládjai tesztekkel elöl, a `pardes.db` újraépítése (N300), a KU4 TEREMT-összevetés, a két nem futó tesztfájl bekötése), gazdánként a D50 menetével: a gazda megírja a teszteket, a MiniMax a kódot.

- ALVIL: az ÚSZ-ág 11 sorának bevétele (`naplok/ALVIL_visszhang_kivonat_2026-12-20.md`); a KU3-ig ráér. A Sonnet-kivonat a KU3-ig vár.
- A KU11-terv lelete: a `eszkozok/teszt_terv_futtat.py` és a `teszt_inditas_fugges_or.py` sem a CI-ben, sem a `push_elott.py` listájában nem fut → javaslat: kiadás utáni lista (még nincs felvéve; a KU6-ban rendezendő).

## Következő lépések

1. Modell-ellenőrzés (`CLAUDE.md`).
2. `python eszkozok/terv_futtat.py allapot 241`; `gh pr list --state open --search f241`.
3. A két KI16-alágens ágainak állapota → PR-számok a KI16-gazdának (fent).
4. Üzenet az új címről: kiadás-gazda, KU11-gazda, KI16-gazda, próza-gazda (a session-azonosítók fent).
5. A #1269 KÉSZ-e után: `python eszkozok/merge_kesz.py 1269`, ff a fő munkafán; értesítsd a KI16-gazdát (B0-6 indulhat) és a kiadás-gazdát (KI13, KI14; a KI14 friss lapja elsőbbséget kap a VPS-gépsoron).
6. A KU11-gazda draft PR-ját a KI21-ig nyitva hagyod.

## Munkafa és háttér

- Fő munkafa: `main` a `3c6eae159`-en, `git status --porcelain` 13 sor (a csere előtti követetlen K54-mérések, DeepSeek-naplók, `pardes.db.bak-20261213`; nem a kapitányé).
- Ez az átadó: ág `claude/f241-csere-kapitany3`, worktree `D:\Claude\Bible-Study\f241-csere-kapitany3`; merge az utódé, utána a worktree és a helyi ág takarítása.
- Gépsor (`python eszkozok/gepsor.py allapot`, 19:00): 1 hely, fut: pid 6724, az olvasó-csonk ág push előtti kapuja (18:54 óta). A kapitánytól háttérfolyamat nincs.
- Terminálfülek a kapitány sessionjében: `c1` MCode-monitor (`python C:\Users\bases\.minimax-code\mcode_monitor.py`, htop-szerű; asztali parancsikon „MCode-monitor”), `c3` a lezárult MiniMax A szakasz (zárható).
- Takarítandó a szerkesztő igenjére: `D:\Claude\Bible-Study\mm-kal-d044`, `mm-kal-1286` (klónok), `cr-1286` (worktree); a KU11 klónja (`mm-ku11`) a KU11 végéig marad.

## K56-mérés (ennek a kapitánynak a beérkezésekor)

Első érdemi lépés (a két gazdaüzenet és a #1309 merge-e) kb. 30 ezer tokennél (becslés); 0 kérdés az elődhöz; pótolt tények: (1) a gazdáknak az indító session azonosítóját adtam meg saját címként — a saját cím `mcp__ccd_session_mgmt__get_session self`-ből jön; (2) a #1309 CI-je még futott; (3) a KU11 indításához a tervtábla függését kellett feloldani (kapu).
