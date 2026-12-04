# Fable-kiegészítés: a gyökcsaládból felvett szó indoka (B3) (2026-12-04)

*Modell: Fable 5.2 (`claude-fable-5-2`) · 2026-12-04 · 3 új olvasás/lekérdezés (a repóba nem írtam). Kiegészítés a `naplok/FABLE_VALASZ_NYELVI_HATTER_2026-12-04.md` véleményhez; tanácsadói vélemény, nem döntés. A kérdés: a szerkesztő „mi alapján vehet innen fel a kutató?” kérdésére adott integrátori javaslat (a B3-napló indoklása nevezze meg a hordozott negatív kritériumot; a csak gyökre hivatkozó felvételre gépi jelzés); a szerkesztő: „erre kérd a fable javaslatát”. Alügynök-token (a folytatott körrel együtt): 133 826. Az 50%-os Fable-plafon fölött (get_usage: 52%), a szerkesztő kifejezett kérésére. Mentette: az integrátor (local_84458fe9), szó szerint.*

**A javaslatom:** a szabály iránya jó, de más alakban: lexikai motívumnál a gyökrokon szó felvétele határmódosítás, tehát a te döntésed, nem a kutató mező-hipotéziséé; a gép a gyökrokonság tényét jelezze, ne az indoklás szövegét próbálja megítélni.

Jelölés: **[I]** igazolt (repóhely), **[K]** következtetés, **[NM]** nem mért.

## 1. Jó-e a szabály, és elég-e a hígulás ellen?

**Az iránya jó, a megfogalmazása pontatlan, és egyedül nem elég.**

- **[K] „A rokon szó hordozza a negatív kritériumot” nem értelmezhető szó szerint.** A negatív kritérium versre szól, nem szóra: azt mondja meg, mi nélkül nem tartozik ide egy igehely (`adat/SEMA.md` 174. sor). Egy szó legfeljebb olyan versben állhat, amely a kritériumot teljesíti.
- **[I] A három megnézett motívumnál a rokon szó eleve nem teljesítheti a kritériumot.** Mindhárom `lexikai`, és a kritérium magát a szót nevezi meg (`adat/motivumok.tsv`, `negativ_kriterium`):
  - ALVIL-001: a versben a שְׁאוֹל, illetve a ᾍδης áll;
  - ANTROP-001: a πνεῦμα és a ψυχή (vagy melléknévi alakjuk) együtt áll;
  - TEREMT-001: a tehóm, illetve az ἄβυσσος.
- **[K] Ezeknél a rokon szó felvétele a határ átírása.** A kutató ezt a mező-hipotézisben nem teheti meg; a határ a tiéd (DT938). Az integrátor szabálya ezt az esetet nem választja külön, pedig ma ez a jellemző.
- **[K] A hígulást nem a felvétel indoklása fogja meg, hanem két meglévő pont.**
  - A versenkénti döntés a negatív kritériummal (B5). Egy rosszul felvett szó itt munkateher (nyitott jelöltsorok), nem hamis tag.
  - A gerinc-elem. Ha a rokon szó gerinc-elem lesz, minden előfordulása „lóghat” rajta, és innen már jön hamis tag. Ezt az integrátor szabálya nem említi.
- **[I] Mellékes lelet, a te döntésed:** a TEREMT-001 kritériuma „a תְּהוֹם (tehóm) gyököt” ír, a fölérendelt fogalom pedig „lexémán kívül”-t. A mai kétféle gyökcsalád mellett (Strong: 14 tag, felső korlát) a „gyök” szó félreolvasható; a szándék szerint „szó”.

## 2. Hol áll ma a napló és a kritérium, és ellenőrizhető-e gépileg?

**A kritérium adatmező, a mező-hipotézis naplójának nincs gépi helye.**

- **[I] Negatív kritérium:** `adat/motivumok.tsv`, `negativ_kriterium` oszlop, szabad szöveg. Az üres mezőt az `eszkozok/ellenoriz.py` jelzi (361–363. sor); a tartalmát semmi nem olvassa gépileg.
- **[I] Mező-hipotézis:** a hipotézis kézi, adatsort nem kap (`adat/SEMA.md` 633. sor). Az `adat/auditok.tsv` `B3` sora csak a támasztó lekérdezésé; ma 3 ilyen sor van, mind a TEREMT-002-é.
- **[I] A hipotézis szövege egy motívumnál található meg:** a `motivumok/TEREMT-002.md` „P2” bekezdésében, lábjegyzete a `naplok/T1_TEREMT002_scan.md`-re mutat. A `motivumok/` többi fájljában a „mező-hipotézis” szóra nincs találat.
- **[NM]** Nem néztem meg, hogy a többi motívum más néven rögzítette-e a mezőt.
- **[K] A „csak gyökre hivatkozik” eset gépileg nem dönthető el.** Szabad szövegű indoklásról kellene megítélni, hogy van-e benne jelentésbeli érv. Kulcsszavas jelzés kijátszható és zajos, és nincs mező, amelyre akasztani lehetne.
- **[K] Ami gépileg ellenőrizhető, az a tény, nem az indok:**
  - gyökrokona-e egy gerinc-elem vagy egy lekérdezett Strong-szám a motívum másik szavának (a közös kiolvasóból);
  - van-e a felvételhez megnevezett példavers, és áll-e benne a szó (`konkordancia/TAHOT_kivonat.tsv`, `TAGNT_kivonat.tsv`).
- **[K] Ez jelzés legyen, ne kapu,** a DT1030 szerint: a kutatás szabad, a jelzés a te döntésed elé kerül.

## 3. Van-e jobb alak?

**Igen, három elemből.**

1. **Az azonosság típusa dönt.**
   - Ha a motívum `lexikai`, és a kritérium a szót nevezi meg: rokon szó csak a te döntéseddel lesz gerinc-elem. A kutató lekérdezheti ellenpróbának vagy a nyelvi háttérhez, de előfordulást nem építhet rá.
   - Más típusnál: a kutató felveheti, a 2. pont szerinti alakban.
2. **A felvétel alakja: szó + példavers + egy mondat.** A kutató megnevez legalább egy verset, amelyben a rokon szó áll, és amely a negatív kritériumot teljesíti. A közös gyök egyedül nem indok. A vers meglétét a gép ellenőrzi, az indokot az ember.
3. **A gép a gyökrokon gerinc-elemet jelzi.** Ha egy motívum gerinc-elemei közt egy másik gerinc-elem gyökrokona jelenik meg, az a B5 előtt és a határ-ellenőrnél külön sorban látszik.

- **[K] A szabály helye:** a `sablonok/4_PaRDeS_tematikus_sablon.md` P2 pontja (140. sor), ahol a mező-hipotézis ma is le van írva. A `MUNKAMENET.md` mindig betöltött fájl; oda új szabály csak egy régi kivételével kerülhet (DT944/DT952), ezért ott legfeljebb hivatkozás álljon.

## 4. Ár

A becslések nem mértek; a ×1,7 szorzó nincs bennük.

- **Szöveges szabály** (az 1. és a 2. elem a sablonba, hivatkozás a menetleírásból): 0,2–0,3 session-óra. Ez megegyezik az integrátor becslésével, de a kulcsszavas jelzés nélkül.
- **Gépi jelzés** (gyökrokon gerinc-elem, példavers-ellenőrzés): 0,5–0,8 session-óra, és csak a közös kiolvasó után készülhet el (az előző vélemény 1. javaslata).
- **A TEREMT-001 kritériumának szava:** 0,1 session-óra, a te szavadra.
- **[K] A halasztással nem drágul érdemben:** ma egyetlen motívumnak sincs gyökcsaládból felvett szava, és a három megnézett lexikai motívumnál a kritérium ezt ki is zárja.

<!-- JAVASLAT-MUTATO -->
| # | javaslat | mit szolgál | ár session-órában | állapot |
|---|---|---|---|---|
| 1 | Lexikai motívumnál, ahol a negatív kritérium a szót nevezi meg, gyökrokon szó csak a te döntéseddel lesz gerinc-elem; a kutató ellenpróbának lekérdezheti | a határ nem mozdul el a mező-hipotézisben | 0,1 (a 2. része) | elvetve: a kutatási módszer és a motívum határa nem változik (DT-F241z) |
| 2 | Más típusnál a felvétel alakja: szó + példavers, amely a negatív kritériumot teljesíti + egy mondat; a közös gyök egyedül nem indok; a szabály a tematikus sablon P2 pontjába kerül | az indok versre épül, és utólag ellenőrizhető | 0,2–0,3 | elvetve: a kutatási módszer és a motívum határa nem változik (DT-F241z) |
| 3 | Gépi jelzés (nem kapu): gyökrokon gerinc-elem külön sorban a B5 előtt és a határ-ellenőrnél; a példavers meglétének ellenőrzése | a gép a tényt jelzi; az indoklás szövegét nem lehet megbízhatóan megítélni | 0,5–0,8, a közös kiolvasó után | elvetve: a kutatási módszer és a motívum határa nem változik (DT-F241z) |
| 4 | Az integrátor kulcsszavas jelzése („csak gyökre hivatkozik”) ne készüljön el | kijátszható, zajos, és nincs mező, amelyre épülhetne | 0 | elvetve: a kutatási módszer és a motívum határa nem változik (DT-F241z) |
| 5 | A TEREMT-001 negatív kritériumában a „gyököt” szó helyett „szót” | a kétféle gyökcsalád mellett ne legyen félreolvasható | 0,1 | elvetve: a kutatási módszer és a motívum határa nem változik (DT-F241z) |
<!-- /JAVASLAT-MUTATO -->

*Állapot (az integrátor, 2026-12-04, DT-F241z): mind az 5 javaslat elvetve — a szerkesztő: „csak erről döntöttünk , a motívum határa a kutatási módszer nem változik”.*
