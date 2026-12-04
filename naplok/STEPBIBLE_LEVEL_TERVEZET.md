# Levéltervezet David Instone-Brewernek (STEPBible) — Károli 1908 ↔ KJV versbeosztás, két kérdés

*Tervezet, nem elküldve; a szerkesztő küldi. Készült: 2026-12-03. Mellékletek: `STEPBIBLE_KJV_ELTERES.tsv` (gépi lista, OSIS-kulcsokkal), `STEPBIBLE_KJV_ELTERES_EN.md` (angol, olvasható változat) és a két ismertető angol része a `STEPBIBLE_ISMERTETO_TERVEZET.md`-ből (1. és 2. szakasz; 2026-12-03, a szerkesztő: „David lássa hogy halad”).*

---

## 1. English draft

**Subject:** Károli 1908 – Strong alignment: list of verse-numbering differences from the KJV, and two questions

Dear David,

Thank you for the Berean OSIS sample and for your willingness to take our Károli 1908 – Strong data into STEPBible. The sample (`<verse sID/eID>`, `<w lemma='strong:H2232 strong:H2233'>`, untagged words as plain text) is exactly what we need to build the module.

**1. Verse-numbering differences from the KJV (attached).**
You asked for the list of places where the Károli 1908 versification differs from the KJV. It is attached as a TSV (OSIS keys such as `Gen.1.1`, with the book codes of the KJV file) and as a readable English version. In short: of the 31,158 Károli verses, 29,642 have the same chapter:verse as the KJV, and 1,516 are involved in a difference. The differences are:

- 67 Károli verses that are Psalm titles (63 Psalms count the title as verse 1 or 1–2, so the whole Psalm is shifted by −1 or −2; the KJV has the title as verse 0);
- 1,400 verses shifted within the same chapter, and 28 verses that sit in a different chapter than in the KJV (for example Ecclesiastes 9:21–23 = KJV 10:1–3; Job 39:34–38 = KJV 40:1–5; Daniel 3:31–33 = KJV 4:1–3);
- 15 KJV verses that are merged into the preceding Károli verse (10 in the Old Testament, 5 in the New: Acts 19:41, Romans 3:31, Romans 8:39, 1 Corinthians 3:23, 2 Corinthians 13:13), and 4 KJV verses that are split over two Károli verses (1 Samuel 20:42, 1 Kings 22:43, 3 John 14, Revelation 13:1).

Apart from the 53 Psalm titles noted below, every Károli verse has a KJV counterpart and vice versa; the numbers add up (31,102 KJV verses − 15 merged + 4 split-off + 67 numbered Psalm-title verses = 31,158). One point is uncertain: for 53 further Psalms the KJV has a title (verse 0) but our Károli data has no numbered title verse, and we do not know whether the printed edition shows these titles unnumbered. We assigned no text to them and marked them in the list. For the Old Testament the list rests on our verse-correspondence table, which was corrected earlier by a verse-by-verse text comparison; for the New Testament, which has no such table, we compared the two verse sets and checked the cases by hand. Every pair was also checked independently by comparing the Strong numbers of the two verses (details at the end of the English version); this shows consistency, not proof.

**2. The module.**
We will prepare the module in OSIS following the Berean sample, from our next data version, once its independent human validation is complete. So that you can already see where things stand, I attach drafts of the two information texts you asked for (licence first: CC BY 4.0); the version number will be filled in when the module is ready. The data set itself is open: https://doi.org/10.5281/zenodo.24141883. All word links are machine proposals; the measured accuracy is documented in the data package (`data/meres.tsv`).

**3. Two questions about the tagging.**
You suggested that Hebrew prepositional prefixes without a separate Hungarian word go onto the main word as an additional tag, after the main tag, and that the definite article be ignored. Two details are open:

(a) **The object marker אֵת (H0853).** If the prefixes follow the main tag, should H0853 likewise be a second tag on the Hungarian word of the object, or should we leave it out? In the published data set it is linked to a Hungarian word in only 169 places, mostly together with a pronominal suffix (e.g. Genesis 5:24 *magához*, H0853+H9033; Genesis 7:16 *őnéki*), while 10,773 occurrences have no Hungarian counterpart at all; in our next version we drop these links unless you advise otherwise.

(b) **The article as a relative pronoun.** We drop the article, as you suggested, except where the Hungarian word is itself a relative (or demonstrative or personal) pronoun, such as *a mely* / *a ki* for a Hebrew article in a relative function (e.g. Genesis 2:11 *ez az, a mely megkerüli*, for הַסֹּבֵב, “the one that encircles”). Should we keep the article (H9009; Greek G3588) as a tag in these cases, or drop it there too?

A short answer is enough; we will follow whatever suits the STEPBible tooling best.

With thanks and kind regards,

Tamás Demeter
Biblialex
ORCID: 0009-0005-9254-9731

---

## 2. Magyar fordítás (a szerkesztőnek)

**Tárgy:** Károli 1908 – Strong szóillesztés: a KJV-től eltérő versszámozások listája és két kérdés

Kedves David!

Köszönöm a Berean OSIS-mintát és azt, hogy hajlandó befogadni a Károli 1908 – Strong adatainkat a STEPBible-be. A minta (`<verse sID/eID>`, `<w lemma='strong:H2232 strong:H2233'>`, a címke nélküli szavak sima szövegként) pontosan az, ami a modul elkészítéséhez kell.

**1. A KJV-től eltérő versszámozások (mellékelve).**
A kért lista azokról a helyekről, ahol a Károli 1908 versbeosztása eltér a KJV-étől, mellékelve van TSV-ben (OSIS-kulcsok, pl. `Gen.1.1`, a KJV-fájl könyvkódjaival) és olvasható angol változatban. Röviden: a Károli 31 158 verséből 29 642-nek ugyanaz a fejezet:vers száma, mint a KJV-ben, 1 516 érintett valamilyen eltérésben. Az eltérések:

- 67 Károli-vers zsoltárfelirat (63 zsoltár a feliratot az 1., ill. 1–2. versnek számolja, ezért a teljes zsoltár −1-gyel vagy −2-vel eltolt; a KJV-ben a felirat a 0. vers);
- 1 400 vers eltolva ugyanabban a fejezetben, és 28 vers más fejezetben áll, mint a KJV-ben (pl. Préd 9:21–23 = KJV 10:1–3; Jób 39:34–38 = KJV 40:1–5; Dán 3:31–33 = KJV 4:1–3);
- 15 KJV-vers összevonva az előző Károli-versbe (10 az Ószövetségben, 5 az Újban: ApCsel 19:41, Róm 3:31, Róm 8:39, 1Kor 3:23, 2Kor 13:13), és 4 KJV-vers két Károli-versre szétválasztva (1Sám 20:42, 1Kir 22:43, 3Ján 14, Jel 13:1).

Az alább jelzett 53 zsoltárfelirat kivételével minden Károli-versnek van KJV-párja és fordítva; a számok kijönnek (31 102 KJV-vers − 15 összevont + 4 szétválasztásból többlet + 67 versként számozott zsoltárfelirat = 31 158). Egy pont bizonytalan: további 53 zsoltárnál a KJV-ben van felirat (0. vers), a Károli-adatunkban viszont nincs számozott feliratvers, és nem tudjuk, hogy a nyomtatott kiadás számozatlanul közli-e. Ezekhez nem rendeltünk szöveget, a listában jelöltük. Az Ószövetségnél a lista a verspárosító táblánkra épül, amelyet korábban versenkénti szövegösszevetéssel javítottunk; az Újszövetségnél, ahol nincs ilyen tábla, a két verskészletet vetettük össze, és az eseteket kézzel ellenőriztük. Minden párt külön, a két vers Strong-számainak összevetésével is ellenőriztünk (a részletek az angol változat végén); ez következetességet mutat, nem bizonyítékot.

**2. A modul.**
A modult OSIS-ben, a Berean-minta szerint, a következő adatverziónkból készítjük el, amint annak független emberi validációja lezárult. Hogy már most lássa, hol tartunk, mellékelem a két kért ismertető szöveg tervezetét (elöl a licenc: CC BY 4.0); a verziószám a modul elkészültekor kerül bele. Maga az adatkészlet nyílt: https://doi.org/10.5281/zenodo.24141883. Minden szópár gépi javaslat; a mért pontosság az adatcsomagban (`data/meres.tsv`) szerepel.

**3. Két kérdés a címkézésről.**
Azt javasolta, hogy a héber elöljáró-előtagok, ha nincs külön magyar szavuk, kiegészítő címkeként a fő szóra kerüljenek, a fő címke után, a határozott névelőt pedig hagyjuk figyelmen kívül. Két részlet nyitott:

(a) **A tárgyjelölő אֵת (H0853).** Ha az előtagok a fő címke után jönnek, a H0853 is hasonlóan a tárgy magyar szavának második címkéje legyen-e, vagy hagyjuk el? A közzétett adatkészletben mindössze 169 helyen kapcsolódik magyar szóhoz, többnyire személyragos alakkal együtt (pl. 1Móz 5:24 *magához*, H0853+H9033; 1Móz 7:16 *őnéki*), 10 773 előfordulásának pedig egyáltalán nincs magyar megfelelője; a következő verziónkban ezeket a kapcsolatokat töröljük, hacsak mást nem tanácsol.

(b) **A névelő vonatkozó névmásként.** A névelőt, ahogy javasolta, elhagyjuk, kivéve ott, ahol a magyar szó maga vonatkozó (vagy mutató, ill. személyes) névmás, például az *a mely* / *a ki* a héber névelő vonatkozó szerepében (pl. 1Móz 2:11 *ez az, a mely megkerüli*, a הַסֹּבֵב-hez: „az, ami körbefogja”). Ezeken a helyeken megtartsuk-e a névelőt (H9009; görögben G3588) címkeként, vagy ott is hagyjuk el?

Elég egy rövid válasz; azt követjük, ami a STEPBible eszközeinek leginkább megfelel.

Köszönettel és üdvözlettel:

Demeter Tamás
Biblialex
ORCID: 0009-0005-9254-9731

---

## 3. Szerkesztői jegyzet (nem a levél része)

- Minden szám a `naplok/STEPBIBLE_KJV_ELTERES_meres.py` futásából való (proveniencia: a TSV és az angol változat első sora). A „nine cases” szám nem szerepel: összevonás 15 (ÓSZ 10, ÚSZ 5), szétválasztás 4 KJV-vers (8 sor).
- A 169 / 10 773 szám a közzétett kiadásból (`nyilt_karoli_strong/data/szavak/`, H0853: `parositva` 169, `forditatlan` 10 773, `fuggoben` 4) mért; az 1.1 törléseinek számait (H9009 2 547, G3588 1 932) a repó nem tartalmazza, ezért a levélbe nem kerültek.
- A levél a nyílt kiadásra (DOI 10.5281/zenodo.24141883) hivatkozik; a modernizált kiadásra nem.
- Az első bekezdés „kért lista” mondata David 2026-11-24 körüli leveléből ered; a tartalmat a szerkesztő hagyja jóvá küldés előtt.
