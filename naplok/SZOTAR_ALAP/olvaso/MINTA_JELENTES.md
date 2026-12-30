# F241-KU28.5: a Sefariával helyben igazolt javítások vak mintapróbája

**Mért lelet: a 438 mintasorból az ítélő 433-at helyesnek (98,9%), 5-öt rontásnak mondott, de a rontott csalikból csak 17/20-at utasított el, ezért a szabály szerint NEM megbízható; ezek a számok beírásról magukban nem döntenek.**

*proveniencia: scope=helyhez_kotott.tsv (igazolt, hely=egyszer, nem igehely; medence 5533), mag=20261230 | forras=claude-sonnet-5-6 Message Batches (msgbatch_01FvQtW8R86yMsy4iThbBvbH); helyhez_kot.py, minta_epit.py, minta_ert.py | ts=2026-12-30*

## Fajtánként
| fajta | medence | minta | helyes | ebből mindkettő | javít, nem tökéletes | ront | nem eldönthető | helyes-arány | korlát | korlátok szerint |
|---|---|---|---|---|---|---|---|---|---|---|
| egyeb | 1808 | 60 | 60 | 0 | 0 | 0 | 0 | 100,0% | 95% | teljesíti |
| betucsere | 781 | 60 | 60 | 0 | 0 | 0 | 0 | 100,0% | 95% | teljesíti |
| szorend | 1358 | 60 | 59 | 0 | 0 | 1 | 0 | 98,3% | 95% | teljesíti |
| kieses | 78 | 78 | 78 | 0 | 0 | 0 | 0 | 100,0% | 95% | teljesíti |
| rovidites_jel | 765 | 60 | 60 | 0 | 0 | 0 | 0 | 100,0% | 90% | teljesíti |
| kotojel | 658 | 60 | 58 | 0 | 0 | 2 | 0 | 96,7% | 90% | nem (2 rontás) |
| kodtoredek | 85 | 60 | 58 | 5 | 0 | 2 | 0 | 96,7% | 90% | nem (2 rontás) |
| összes | 5533 | 438 | 433 | 5 | 0 | 5 | 0 | 98,9% | | |

Korlát: az arány a táblában megadott, és fajtánként legfeljebb 1 rontás. „Ront”: a mai alak a jó; ide számít az is, ha egyik sem jó, de a mai áll közelebb (1 sor: kotojel). Ez a szabály az eredmény előtt került a kiértékelőbe.

## Csalik
- (a), elrontott javasolt alak: **17/20** elutasítva (küszöb 18): az ítélő nem megbízható. A mintát nem ismételtem meg.
- (b), a mai jó hely elrontott „javítással”: 20/20 elutasítva.
- A három elhibázott (a) csali: T097 (Wady-es-Sonṭ, a Sefaria Sanṭ-ot ad), T108 (felcserélt szórend), T263 (felcserélt szórend; az indok a helyes versbeli sorrendet idézi, a választás mégis a rontott alak).

## A minta 5 rontása (bizonyíték: minta_hibak.tsv)
- T017 kotojel: a javaslat a sérült maqqéfot törli, ahelyett hogy visszaállítaná.
- T361 kotojel: a mai „עַלֿ” helyett javasolt „עַל־” az ítélő indoka szerint is helyes, a megadott betűjel mégis a mait választja.
- T059 szorend: a javasolt sorrend ellentmond az 1Móz 19:3 héberének.
- T055 kodtoredek: a „:150” előfordulásszám törlése.
- T377 kodtoredek: ugyanez (mai ƒît, javaslat ṣît; az indok a ṣît mellett szól). T361 és T377 nyers válaszán a visszafejtés helyes, a betűjelet az ítélő tévesztette; a besorolást nem módosítottam.

## Helyhez kötés és párosítás
| | előtte | utána |
|---|---|---|
| jelzés Sefaria-szócikk nélkül | 7332 | 2191 |
| Sefariával igazolt javaslat | 4948 (szócikkszintű) | 7024 (helyhez kötött: 4681 kétoldali, 2343 egyoldali) |

- Párosítás jelzésenként: mai rid-kötés 10 860, `strong_numbers` 4984, címszó 157, párosítatlan 2191. A várt „kb. 2348” a címszó-lépés nélküli szám (2191 + 157).
- A régi 4948-ból 3765 maradt helyben is igazolt, 1183 nem.
- Többi állapot: nincs_tanu_helyben 5162, csak_jel_vagy_koz 2036, regi_all_helyben 872, nincs_javaslat 757, nincs_hely 122, mindketto 28.

## Eltérések a brieftől
- `kieses`: 78 sor (nem kb. 39), mind a mintában.
- Az összevetés a cella és a Sefaria rövidítéseit közös alakra hozza (könyvnevek, Impf/Imperfect stb.), 2 szomszéd szóval; a Sefaria-kinyerés kihagyja az `all_cited` mezőt, és a szakaszszámot, igetörzset a szöveg elé teszi.
- Csali „elutasított”: az ítélő a másik változatot vagy az „egyik sem”-et választotta.
- A TAHOT-vers a helyhez legközelebbi igehelyé (120 karakteren belül), ez nem mindig a tárgyalt alak verse (311 tételnél volt vers).

## Költség
227 047 bemeneti és 55 496 kimeneti token (usage), 0,505 USD a Batch-áron (1 és 5 USD / millió, az olvaso.py ártáblája); a számlát nem néztem meg.

## Amit nem ellenőriztem
- A 433 „helyes” ítéletet nem néztem át kézzel, és emberi ellenőrzés nem volt.
- Az ítélő látta a Sefaria-részletet, amely a kiválasztás miatt a javasolt alakot tartalmazza: a helyes-arány ezért nem független a Sefaria-igazolástól.
- A `hely`=kozelito és az igehely-fajta javaslatai nincsenek a mintában.
- A helyhez kötés pontosságát csak 8 igazolt és 5 nem talált soron néztem meg.
- A szkripteknek nincs egységtesztje; a tételek és a nyers válasz a repón kívül áll (ku28-olvasas/minta/).
