# Betűk — saját tárolás (F76 arculat)

Az olvasói szerver a #60 pilot betűit használja (`eszkozok/olvaso_pilot/sablon.html`), saját tárolásban: a szerver CSP-je (`style-src 'self'`, `default-src 'self'`) külső betűforrást nem enged, és a látogató böngészője így nem kér le semmit harmadik féltől. A `@font-face` szabályok a `../fonts.css`-ben állnak, a fejléc-sablon (`sablonok/alap.html`) tölti be.

| Család | Szerep (CSS-változó) | Fájlok | Licenc |
|---|---|---|---|
| Source Serif 4 | magyar szöveg (`--font-text`) | `SourceSerif4-*.woff2` | `OFL-SourceSerif4.txt` |
| Frank Ruhl Libre | héber (`--font-he`) | `FrankRuhlLibre-*.woff2` | `OFL-FrankRuhlLibre.txt` |
| Noto Serif | görög (`--font-gr`) | `NotoSerif-*.woff2` | `OFL-NotoSerif.txt` |
| IBM Plex Sans | felület (`--font-ui`) | `IBMPlexSans-*.woff2` | `OFL-IBMPlexSans.txt` |
| IBM Plex Mono | Strong-számok, kódok (`--font-mono`) | `IBMPlexMono-*.woff2` | `OFL-IBMPlexMono.txt` |

**Választható betűkészletek (F-BETU, 2026-11-16).** A fenti öt család a „Mostani” készlet. A Megjelenés menüben választható másik
három készlet (a token-fájl `betukeszlet` csoportja; szerepenként szöveg / felület / héber / görög / kód):

| Készlet | Szöveg | Felület | Héber | Görög | Kód |
|---|---|---|---|---|---|
| A | Literata | Inter | Noto Serif Hebrew | Literata | JetBrains Mono |
| B | Newsreader | Geist | Frank Ruhl Libre | Noto Serif | Geist Mono |
| C | Inter | Inter | Noto Sans Hebrew | Inter | JetBrains Mono |

| Család | Fájlok | Licenc |
|---|---|---|
| Literata | `Literata-*.woff2` (normal 400–600, italic 400; latin, latin-ext, greek, greek-ext) | `OFL-Literata.txt` |
| Inter | `Inter-*.woff2` (400–600; latin, latin-ext, greek, greek-ext) | `OFL-Inter.txt` |
| Newsreader | `Newsreader-*.woff2` (normal 400–600, italic 400; latin, latin-ext; görög jel nincs benne) | `OFL-Newsreader.txt` |
| Geist | `Geist-*.woff2` (400–600; latin, latin-ext; görög jel nincs benne) | `OFL-Geist.txt` |
| Geist Mono | `GeistMono-*.woff2` (400–500; latin, latin-ext) | `OFL-GeistMono.txt` |
| JetBrains Mono | `JetBrainsMono-*.woff2` (400–500; latin, latin-ext) | `OFL-JetBrainsMono.txt` |
| Noto Serif Hebrew | `NotoSerifHebrew-*.woff2` (400–700; hebrew) | `OFL-NotoSerifHebrew.txt` |
| Noto Sans Hebrew | `NotoSansHebrew-*.woff2` (400–700; hebrew) | `OFL-NotoSansHebrew.txt` |

- **Forrás:** Google Fonts (`fonts.googleapis.com/css2` → `fonts.gstatic.com`, woff2), letöltve 2026-11-16, a felhasználó jóváhagyásával; 24 fájl, 603 388 bájt. A licencszövegek a `github.com/google/fonts` tárából (`ofl/<család>/OFL.txt`, `main` ág, 2026-11-16), változtatás nélkül; mind a nyolc SIL OFL 1.1, egyikben sincs fenntartott betűnév (Reserved Font Name).
- **Csak az aktív készlet töltődik:** a `@font-face` szabály önmagában nem tölt le semmit; a böngésző csak a lapon ténylegesen használt család (és benne a használt írásrendszer részhalmaza) fájlját kéri le.

- **Forrás:** Google Fonts (`fonts.googleapis.com/css2`, woff2, változó súlytartomány, ahol van), letöltve 2026-10-14. Csak a használt írásrendszerek részhalmazai: `latin`, `latin-ext` (magyar ékezetek), `hebrew`, `greek`, `greek-ext` (politonikus görög). A fájlnév: `<család>-<stílus>-<súly>-<részhalmaz>.woff2`.
- **Licencszövegek:** a Google Fonts hivatalos tárából (`github.com/google/fonts`, `ofl/<család>/OFL.txt`, `main` ág, 2026-10-14), változtatás nélkül.
- **Licenc:** SIL Open Font License 1.1. A betűfájlok szabadon használhatók és továbbadhatók, kereskedelmi célra is, a licencszöveggel együtt; önállóan nem árusíthatók. A fájlok módosítatlanok (a Google Fonts saját részhalmazai). Az IBM Plex licence a „Plex” nevet fenntartott betűnévként (Reserved Font Name) jelöli: módosított változat nem viselheti ezt a nevet.
- A betűk szoftver-eszközök, nem adatkészletek, ezért nem szerepelnek az `adat/licencek.tsv`-ben (SEMA 2.19: adatkészletenként egy sor).
