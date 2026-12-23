ELTÉRÉS: 1 tétel

*Kivágás a közös ellenőri jelentésből (2026-12-23, 1. ellenőrzés); a közös pontok és a tanulmány blokkja szó szerint. Az ellenőr: `fuggetlen-ellenor`, `claude-opus-5-6`.*

## Közös rész

- **Modell (0. pont):** tényleges `claude-opus-5-6`; kért `opus` (`.claude/agents/fuggetlen-ellenor.md:5`). Egyezik. A három menetnapló és a commitok `Co-Authored-By` sora is Opus 5.6-ot mond; adattábla `modell` mezője egyik diffben sincs.
- **Összkép:** mindkét ELTÉRÉS a menetnaplóban áll (egy-egy hibás összegző állítás a régi számokról), nem a tanulmányok szövegében. A hat tanulmány változott mondataiban eltérést nem találtam.
- **CI:** mindhárom fejen zöld, bukott job nincs (`gh pr checks`, `gh run list --commit <fej>`). Az `ellenorzes` futások: #1485 `51392953413`, #1486 `51392971113`, #1487 `51392973531`. Az E1–E56 eredményét innen veszem. A `futtat.py`-t is elindítottam a három tartományra, amíg a CI futott (E28 szűkítve: `PARDES_E28_CSAK=ISTENTISZT-001`), de a kimenetnek csak a végét (E36–E56) néztem: ott csak az E51 három tartományban azonos FIGYELMEZTETÉS-e áll, az `adat/szamlalo_meresek.tsv`-re, amelyet egyik diff sem érint.
- **`/code-review`:** nem futott, egyik diffben sincs kód.
- **Adattáblák sorszáma:** Δ = 0 mindenhol (`git diff --numstat <tartomány> -- adat konkordancia`: üres mindháromra).
- **Amit nem ellenőriztem:** a kommentárokat (biblehub, biblegateway, Whiston) nem nyitottam meg; a neveket és nézeteket a forráslaphoz mértem. A `tanulmany_ellenorzes.py` a munkafa (main) fájlját olvasná, ezért a fejekre nem futtattam; a Strong-állításokat `scan`-nel néztem.

## A. TM2.3, 9. menet, `genezis/1Moz_13v1-18_bovitett.md` — PR #1485

**Ítélet: ELTÉRÉS: 1 tétel**

1. **A menetnapló hibásan állítja, hogy a többi szám rendben van** (enyhe; a tanulmány szövegét nem érinti).
   - Hely: `naplok/TANULMANY_JAVITAS_09_1Moz_13v1-18.md`, „Észrevett, nem javított”, 1. pont: „7. szakasz, **két** elavult szám: … A többi tíz szám a sorok számával egyezik.” A PR leírása is két elavult számot mond.
   - Bizonyíték: a H5869 a tanulmány 166. sorában 886, ma 887. `scan H5869` → „827 igehely, 887 szó-előfordulás”, `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H5869 | n=827 | ts=2026-12-23T17:29Z`. A sorok száma is 887 (`grep -c`), tehát a napló saját mértékével sem egyezik.
   - A többi kilenc szám valóban egyezik: H7121 733, H3068 6528, H5375 656, H4945 19, H7451 662, H2400 19, H0776 2504, H1129 376, H4196 401.
   - Javítás: „három elavult szám”, a H5869 felvétele (886, ma 887) a proveniencia-sorával, és „A többi kilenc szám…”. A TZ1 listájára is három szám megy.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. leletek | OK | tanulmány 2., 115. sor | Az audit egyetlen lelete (61. sor, ELTÉRÉS), az irányítófájl két TM2.3-lelete, az Alkalmazás rész és az alcím elszámolva. A vitás pontnak nincs párja: a 4. szakasz, az Összegzés és a Sod nem hivatkozik a hatókörre; az önellenőrzés 182. sora („nevesített vitáknál … ígéret hatóköre”) most már igaz |
| 2. kivétel | OK | – | `git show a6aeaa643:… \| grep` a tanítói lista neveire, „Alkalmaz”, „tanítván”, „nem azonosítva”: a verziósoron kívül egy álpozitív (125. sor, „a motívum egészére alkalmazva”). A „lásd a 2. pont táblázatát” és a „lásd fent, 3. pont” létező helyre mutat |
| 3. nevek, nézetek | OK | 115. sor | Tételesen a forráslap 5a és 5b pontja: Henry (1Kir 4:20 alapján), Benson, JFB (Salamon ideje mint mérték), Keil–Delitzsch (hitben elfogadó lelki mag), Barnes (túlnő a testi leszármazottakon), Gill (mindkettő, a lelki magra „óvatosan”). Mind elsődleges forrás, másodlagos jelölés nem kell. A forráshely a pont végén áll |
| 4. számok, igehelyek | OK (a tanulmányban) | 115. sor | `karoli "1Kir 4:20"`: „Júda és Izráel megsokasodott”, a KH-ban 1Móz 13,16. `karoli "Róm 4:16"`: „az ígéret az egész magnak”. `karoli "Róm 4:17"`: KH → 1Móz 17,4-5; a 17:5 szövege: „népek sokaságának atyjává”. Az új mondat tehát helyes. A 2Krón 1:9 csak a verziósorban maradt |
| 4. napló | **ELTÉRÉS** | napló, „Észrevett” 1. pont | l. az 1. tételt |
| 5. Sod | OK | 109. sor | Nem változott; új Sod-tartalom nincs; a Peshat 89. sora („megszámlálhatatlan”) nem foglal állást a hatókörben |
| 6. hatókör | OK | – | 17 törölt sor: 1 alcím, 1 vitás pont, 15 az Alkalmazás-blokk. A kivett „nem homályos »egyesek szerint« álláspont” mondat a lelet része. Audit által rendben lévőnek ítélt olvasat nem került ki. A v2 és a v3 sor változatlan. `TÖRLÉS-SZÁNDÉKOS` a `b0c57e2cd`-ben. Írt fájlok: tanulmány, menetnapló, döntésfájl; a `f75-tm2-3.md` név a MENET_BRIEF A.3 szerinti |
| 7. magyar szöveg | OK | 115. sor | Értelmes, angol szó nincs |

**Látott, a hatókörön kívüli:** a H7200 (1299, ma 1300) és a H6083 (109, ma 110) a naplóban is áll, a H5869 nem (1. tétel). A `H776` nullázatlan (66. és 170. sor); naplózva.
