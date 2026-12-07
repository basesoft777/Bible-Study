# F271 — jelentés: a KJV Strong-rétegének licence és tiszta forrása (felmérés)

**A szerkesztő szava:** „tisztázzuk a licenszet a kjv kell” / „Igen, most” — a mért eredmény: nyílt licencű, Strong-címkés KJV-t 0 darabot találtam igazolva. A mai réteg a CrossWire moduljából jön, a címkéje „GPL”, a szövege viszont „for any purpose”, és a kettő ellentmond egymásnak. Saját tiszta adatból egy egyszerű módszer a mintán a mai címkék 69,2%-át adja vissza; ahol mindkettő címkéz, 93,1%-os az egyezés. Az ajánlás a saját réteg, ≈ 12–14 session-óra. A jogi bizonyosság kérdése a szerkesztőé.

*Alap: `cc264edf` · modell: claude-opus-5-5 · szint: könnyített, 1 javítókör · kimenet: `naplok/KJV_STRONG_LICENC_FELMERES_2026-12-07.md`*

## 1. A menet

1. **Befogadás.** `/befogad`, egyeztetés az integrátorral. Az integrátori döntés (2026-12-07): „a #271 befogadása a javaslatod szerint mehet; a vakfolt-mondatot elfogadom”. A vakfolt kiegészült: „a jogi bizonyosság kérdése a szerkesztőé, a jelentés után”. A szám lefoglalva (`kovetkezo_szam --foglal`), a brief commitja: `9dc7fd48`.
2. **Meglévő anyag** (nem mértem újra): `KJV_SZOVEG_M0.md`, `FORRASKIVEZETES_M0.md` 6. pont, `ELLENOR_KJV_SZOVEG.md`, `F06_licenc.tsv`, a `licencek.tsv` két KJV-sora, DT-F42d, DT124, DT126, DT210, DT212.
3. **Elsődleges források, élő lekéréssel.**
   - A `kjv.conf` (sha256 a9d97ba9…, azonos a 2026-10-05-ivel).
   - A CrossWire KJV-wiki: új a repóban; két kulcsmondata a GPL-mező előzménye és az ÚSZ-címkék szerzői joga.
   - A GitLab-forrásrepó: nincs LICENSE.
   - Az eBible copr.htm és details.
   - A bf.org: nem olvasható.
   - *proveniencia: a kimeneti fájl 1. pontja, URL-enként; ts=2026-12-07T07:18–07:22Z*
4. **Nyílt jelöltek:** 8 jelölt + 4 repó, élő lekéréssel; egy háttér-ügynök (general-purpose) végezte, a szó szerinti mondatokkal. Igazoltan nyílt, Strong-címkés KJV: 0. *proveniencia: a kimeneti fájl 2. pontja | ts=2026-12-07 | manual*
5. **Mintamérés:** Jón 1–2 + Mk 1, 72 vers, 890 mércecímke. Egyezés 616, lefedés 69,2% (ÓSZ 75,2%, ÚSZ 66,8%); egyezés a mérce által címkézett szavakon 93,1%; hibafajták a kimenet 3.3 pontjában. A szkript a repón kívül fut (felmérés-brief: kód nem kerül a repóba), sha256 6663034…da51. *proveniencia: a kimeneti fájl 3.1 pontja | ts=2026-12-07*
6. **Ajánlás:** saját réteg, ≈ 12–14 session-óra (×1,7); a négy út bizonyossága és ára külön sorban; levél csak a mai réteg megtartásához kell, tervezet nincs.

Technikai döntések (DT920):
- A `CSAPDAK.md` kimaradt az `olvas` listából, mert csak egy szakaszát olvastam. Ezzel az integrátor egyetértett.
- A CrossWire teljes OSIS-fájlját nem töltöttem le, csak az első 20 000 bájtot (az eredet-összevetés 1Móz 1:1–4-en, 34 / 34).
- A mérce a mai GPL-jelölésű réteg, csak belső összevetésre; tanítóadatnak nem használtam.

## 2. Független ellenőrzés — 1. ellenőrzés

*(külön commitban kerül ide)*

## 3. Zárás

- **Elkészült:** a brief (`F271_KJV_STRONG_LICENC_BRIEF.md`) és a felmérés (`naplok/KJV_STRONG_LICENC_FELMERES_2026-12-07.md`).
- **Mérés:** 72 vers; 616 / 890 (69,2%) egyező, 93,1% egyezés a közösen címkézett szavakon; 0 igazoltan nyílt kész réteg.
- **Nem változott:** az `adat/`, a `konkordancia/`, a `licencek.tsv` és a generátor; lapgen-teszt nem futott.
- **Nyitott, a szerkesztőé:**
  - melyik utat választjuk;
  - kell-e levél a CrossWire-nek, esetleg a Bible Foundationnek;
  - kell-e jogász.
- **Nyitott, az integrátoré:** a licencsor `forras_hely`-kiegészítése (javaslat a kimenet 4. pontjában); a DT126 a döntés után zárható.
