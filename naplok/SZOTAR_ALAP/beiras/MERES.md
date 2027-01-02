# F241-KU28.7: a Sefariával helyben igazolt javítások mérése (a mért tanú alapja)

# proveniencia: scope=helyhez_kotott.tsv igazolt, hely=egyszer, nem igehely (5533 sor), vak minta mag=20261230 | forras=a vak minta ellenőri (claude-opus-5-6) újrabesorolása: MINTA_ELLENORZES.md (a repón kívüli ellenőri jelentés, ide csak a számai kerültek) | ts=2026-12-30

A minta a Sefariával egyezők közül lett húzva, és az ítélő a Sefaria-részletet is látta: **a Sefaria saját hibáit ez a mérés nem méri**, a helyes-arány nem független a Sefaria-igazolástól. A számok az ellenőr szigorúbb számai („helyes” = hibátlan; a „jobb, de nem tökéletes” nem számít helyesnek), nem a Sonnet-ítélőé (433/438; az ítélő a rontott csalikból csak 17/20-at utasított el, ezért nem megbízható). Emberi ellenőrzés és nyomtatott BDB nem volt.

## A számpárok jelentése

| jegyzéksor mező | mit jelent itt |
|---|---|
| `helyes/osszes` („teljes anyag”) | a hat BEÍRT fajta mintájának összege: 361/378 (95,5%). Külön, a teljes anyagon (5533 soron) végzett mérés NINCS. |
| `fajta_helyes/fajta_osszes` | a fajta saját vak mintájának eredménye |
| `vak_helyes/vak_osszes` | ugyanaz a fajtaminta (a mérés maga vak minta) |

A hetedik fajtával (`kodtoredek`, 52/60, nem írjuk be) együtt az összeg 413/438 (94,3%), ami a 95%-os küszöb alatt volna; a fajtánkénti medencemérettel súlyozva a hat beírt fajta aránya kb. 95,3%, mind a héttel kb. 95,2%.

## Fajtánként

| fajta | helyes/minta | küszöb | rontás az ellenőr szerint |
|---|---|---|---|
| egyeb | 57/60 | 95% | 0 |
| szorend | 57/60 | 95% | 0 |
| betucsere | 58/60 | 95% | 0 |
| rovidites_jel | 58/60 | 90% | 0 |
| kotojel | 56/60 | 90% | 0 |
| kieses | 75/78 | 95% | 0 |

`szorend` és `egyeb` pontosan a határon áll (57/60 = 95,0%). A `kieses` 75/78: az ellenőr a T079 sort nem tudta eldönteni (ha hibás, 74/78 = 94,9%, a küszöb alatt); a T079 sor nincs beírva.
A Sonnet-ítélő a `szorend` és a `kotojel` mintában rontást jelölt (T059, T017, T361); az ellenőr ezeket nem tartja rontásnak (T017: jobb, de nem tökéletes). A valódi rontás két sora (T055, T426) `kodtoredek`, amit nem írunk be.

## Rontássorok (gépi)

rontas:	SEFARIA_BDB_OPUS_EGYEB	57/60	0
rontas:	SEFARIA_BDB_OPUS_SZOREND	57/60	0
rontas:	SEFARIA_BDB_OPUS_BETUCSERE	58/60	0
rontas:	SEFARIA_BDB_OPUS_ROVIDITES_JEL	58/60	0
rontas:	SEFARIA_BDB_OPUS_KOTOJEL	56/60	0
rontas:	SEFARIA_BDB_OPUS_KIESES	75/78	0
