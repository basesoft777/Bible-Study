# F268 — jelentés: az olvasó újratervezése

**A szerkesztő szava:** „a biblia navigációt teljes mértékben újra kell irni” / „a teljes olvasó kis része a motivum olvasó” / „ha ez nem kell felülbirálni mentsük el ter menetként” / „Igen, kerüljön be” — a mért eredmény: az 1. lépés kész; a döntéstábla 70 sora közül 6 ellentmondó, 4 egészében elavult (és 6 részben), 16 idézet nélküli; a „Hiányzó forrás” lista 6 tételes (`naplok/F268_dontesi_lista.md` 1.). A navigáció újraírása (S11) és a motívumolvasó szerepe (S05) a táblában forrással áll; az S05 a 2026-11-11-i IRANY-sorral (S06) ütközik. A 2–6. lépés nem indult.

## 1. lépés — döntéstábla (2026-12-06)

*Modell: `claude-opus-5-5` (kért: Opus, medium; egyezik). Indítás: az integrátor (local_72c1fb02) üzenete, `alap: F268_OLVASOTERV_BRIEF.md 3. szakasz 1. lépése`; a szerkesztő 2026-12-06: „új sessionban nézzük meg az olvasó terv 1 pontját”. Proveniencia: scope=`DONTESEK.md` célzott keresése, `IRANY.md` és commitja (`d3484dfc`), a brief `olvas` listájának naplói, N259, a blokk-tervezőtábla artifact (`kartyak.json` és adatbázis) | forras=a repó a `claude/f268-dontestabla-15111f` ágon (alap `fc5d8459`), artifact-verzió `1795461118-131d` | ts=2026-12-06.*

**Mit mértem:**
- A `DONTESEK.md`-ből a „Feladat” és a „Kérdés” oszlopban olvasóra utaló kb. 110 sort szűrtem gépi kereséssel, ebből kb. 75-öt olvastam teljes szöveggel; 70 lett tábla-sor (néhány DT két sorban, néhány sor két DT-ből); a kívül hagyott DT-k listája okkal: 1.5.
- A blokk-tervezőtábla adatbázisa üres: a szerkesztő 0 kártyát érintett, az elrendezést és a mélységi fokozatokat nem erősítette meg. A 122 kártyából 12-n áll a szerkesztőre hivatkozó kiinduló jogosultság (2026-11-23), 3-on licenc-kizárás (DT124). Ez a 4. lépés kiindulópontját érinti: a brief „a tervezőtábla kitöltött döntései változatlanul átkerülnek” feltételéhez ma 12 kártya jogosultsága tartozik, semmi más.
- Az ellentmondások közül a legsúlyosabb a fizetős határ: a DT623 (2026-11-05: „fizetős a megjelenítés és a kényelem”, a kereső és az offline csomag is) szemben a 2026-11-23-i „a Strong–Károli-modul ingyenes”-sel, a DT990 keretével és a DT983 ingyenes offline letöltésével. A DT623 sora a `DONTESEK.md`-ben nincs felülírtként jelölve.

**Technikai döntések (DT920, a session döntötte):**
1. *A sor forrásmércéje:* ahol írott, keltezett forrás van (DT-sor, IRANY-sor, napló), de a szerkesztő szava szó szerint nincs, a sor marad, „(szó szerinti idézet nincs)” jelöléssel (16 sor); ahol írott forrás sincs, vagy a forrás nem a szerkesztőé, az a „Hiányzó forrás” listába került. Ha az integrátor szigorúbb mércét kér, a 16 sor átsorolható.
2. *Hatókör:* a régi olvasó-szerver tisztán technikai döntései (tesztkörnyezet, indítás, mérés), az egyszeri szövegjavítások és a lexikonlap kapui kimaradtak; a régi olvasó felületi döntései (DT292–DT296, DT458–DT469 stb.) bent vannak, mert az újratervezésnél örökölt követelmények lehetnek.
3. *Az elavult és az ellentmondó jelölés:* csak ott áll, ahol egy forrás szövege mondja ki a váltást vagy a két szöveg közvetlenül ütközik; a jelölés nem döntés, a szerkesztő erősíti meg.
4. *A brief fejléce:* `allapot: fut` az induláskor; a lépés végén `dontesre_var`, mert a 2. lépés (⛔ olvasói utak) a szerkesztő szavára indul.

**Független ellenőrzés:** az 1. lépésre nem futott; a brief `felmeres`, kódot és adatot nem ír, és a tervdokumentum a 6. lépés után egyben ellenőrizhető.

## Folytatási pont

A 2. lépés (négy-öt olvasói út) nem indult. Előtte érdemes a 6 ellentmondó sort a szerkesztő elé vinni (különösen az S28–S31 fizetős határt és az S05–S06 motívum-megjelenítést), mert az utak ezekre épülnek.
