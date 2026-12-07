---
feladat: 271
cim: A KJV szavankénti Strong-rétegének licence és tiszta forrása (felmérés)
kod: KJV_STRONG_LICENC
tipus: felmeres
allapot: lezarva
fazis: folyamat
munka: folyamat
modell: opus
sav: CONTENT
alap: cc264edf
merce_vakfolt: a felmérés a nyilvános licencmondatokat és egy kis mintát olvas; azt nem fogja meg, hogy egy bíróság vagy a jogtulajdonos hogyan értené a mondatokat, és a minta két-három fejezetéből számolt arány a teljes Bibliára csak becslés; a jogi bizonyosság kérdése a szerkesztőé, a jelentés után
szerkeszto_szava: „tisztázzuk a licenszet a kjv kell” / „Igen, most” (2026-12-07, chat az integrátoron át)
ad: egy jelentés, amely szó szerinti forrásidézettel megmondja, honnan jön és milyen licencű a mai KJV Strong-réteg, van-e nyílt licencű helyettesítője, és saját tiszta adatból mennyi építhető újra (mért arány egy mintán, ×1,7 becslés); a végén egy út ajánlása árral és haszonnal, és hogy kell-e levél a CrossWire-nek
kovetkezo: "Te: az integrátor a jelentés ajánlásáról dönt, a levélről, a jogászról és a licencsorról a szerkesztő"
olvas: [naplok/KJV_SZOVEG_M0.md, naplok/FORRASKIVEZETES_M0.md, naplok/ELLENOR_KJV_SZOVEG.md, naplok/F06_licenc.tsv, naplok/F06_kjv_asv.tsv, F228_KJV_TANU_BRIEF.md, DONTESEK.md, adat/licencek.tsv, konkordancia/KJV_Strongs_teljes.tsv, konkordancia/KJV_teljes_szoveg.tsv, konkordancia/Karoli_versmegfeleltetes.tsv, adat/datasetek.tsv]
ir: [naplok/KJV_STRONG_LICENC_FELMERES_2026-12-07.md, naplok/F271_jelentes.md, naplok/F271_dontesek.md]
fugg: []
---

# A KJV szavankénti Strong-rétegének licence és tiszta forrása (felmérés)

*FELADATOK #271 · Modell: opus · v1 · 2026.12.07 · alap: a szerkesztő, 2026-12-07, az integrátoron át: „tisztázzuk a licenszet a kjv kell”, majd „Igen, most” (a kérdés: „Induljon most egy rövid felmérés a KJV Strong-rétegének tiszta forrásáról?”); befogadás: integrátori döntés, 2026-12-07 · becslés: 1–2 session-óra*

## 1. Háttér

A KJV szövege közkincs és tisztázott (DT210; `adat/licencek.tsv` `KJV_teljes_szoveg` sor). Tisztázatlan a szavankénti Strong-címke-réteg (`konkordancia/KJV_Strongs_teljes.tsv`; eBible `\w strong=` attribútumok; a CrossWire `kjv.conf` GPL-t jelez; DT124, DT126 nyitott, DT-F42d, DT212). Az olvasóban két elem használja: a `vers.kjv` (angol szó szavanként, Strong-számmal) és a `biblia.kjv`. A cél fizetős kiadás is; a kód nem nyílt. Az olvasóterv (F268) a KJV-t eddig „licenc tisztázatlan” indokkal kihagyta.

Mérés előtt a meglévő anyag (nem mérjük újra): `naplok/KJV_SZOVEG_M0.md`, `naplok/FORRASKIVEZETES_M0.md` 6. pont, `naplok/ELLENOR_KJV_SZOVEG.md`, `naplok/F06_licenc.tsv`, `naplok/F06_kjv_asv.tsv`, `F228_KJV_TANU_BRIEF.md`, a `DONTESEK.md` fenti sorai, a `licencek.tsv` két KJV-sora, a `CSAPDAK.md` „Adatkorlátok” szakasza (az ASV nem használható).

## 2. Három kérdés

1. **A mai réteg eredete és licence.** Szó szerinti idézet az elsődleges forrásokból: `kjv.conf`, eBible copr.htm, CrossWire-oldal. Tisztázandó: a GPL a címkékre vagy a modulra vonatkozik.
2. **Nyílt licencű (PD, CC0, CC BY) Strong-címkés KJV.** Élő lekéréssel, elsődleges forrással, a licencmondat szó szerinti idézetével (jelöltek pl. STEPBible, OpenScriptures, Berean, Bible Foundation). Ami nem igazolható, az „nem igazolt”, nem töltjük ki.
3. **Saját tiszta adatból.** KJV-szöveg (közkincs), BSB (CC0, szavankénti Strong), TAHOT, Macula, `konkordancia/Karoli_versmegfeleltetes.tsv`. Mintán (Jónás 1–2 + egy ÚSZ-fejezet) mérve: a KJV szavainak hány százaléka kap gépileg megbízható Strong-számot, milyen hibafajták maradnak; a becslés ×1,7.

## 3. Kimenet

`naplok/KJV_STRONG_LICENC_FELMERES_2026-12-07.md`: az első tartalmi sor a mért lelet számmal; minden lekérdezett állítás mellett proveniencia-sor; a végén egy út ajánlása árral (session-óra) és haszonnal, és külön soronként, melyik út mennyi bizonyosságot ad és mennyibe kerül (saját réteg tiszta forrásból; nyílt licencű kész réteg; levél a CrossWire-nek; jogász). Megmondja, kell-e levél a CrossWire-nek; a levél külső közlés, a szerkesztőé, tervezet nem készül. Értelmezés, nem jogi vélemény. A `naplok/F271_jelentes.md` a feladatjelentés (`BRIEF_SABLON.md` „Jelentés”).

## 4. Tilos

Adattáblát vagy `adat/licencek.tsv`-t írni (a változás csak javaslat a jelentésben); a generátor fájljaihoz nyúlni; lapgen-tesztet futtatni. A mintamérés szkriptje a repón kívül fut.

**Kész, ha:** a három kérdésre válasz van idézettel és provenienciával, a minta mért aránya és hibafajtái a jelentésben, az ajánlás és a négy út sora kész; `adat/` és `konkordancia/` alatt nincs változás.
