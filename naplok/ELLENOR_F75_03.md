RENDBEN

*Kivágás a közös ellenőri jelentésből (2026-12-23, 1. ellenőrzés); a közös pontok és a tanulmány blokkja szó szerint. Az ellenőr: `fuggetlen-ellenor`, `claude-opus-5-6`.*

## Közös rész

- **Modell (0. pont):** tényleges `claude-opus-5-6`; kért `opus` (`.claude/agents/fuggetlen-ellenor.md:5`). Egyezik. A három menetnapló és a commitok `Co-Authored-By` sora is Opus 5.6-ot mond; adattábla `modell` mezője egyik diffben sincs.
- **Összkép:** mindkét ELTÉRÉS a menetnaplóban áll (egy-egy hibás összegző állítás a régi számokról), nem a tanulmányok szövegében. A hat tanulmány változott mondataiban eltérést nem találtam.
- **CI:** mindhárom fejen zöld, bukott job nincs (`gh pr checks`, `gh run list --commit <fej>`). Az `ellenorzes` futások: #1485 `51392953413`, #1486 `51392971113`, #1487 `51392973531`. Az E1–E56 eredményét innen veszem. A `futtat.py`-t is elindítottam a három tartományra, amíg a CI futott (E28 szűkítve: `PARDES_E28_CSAK=ISTENTISZT-001`), de a kimenetnek csak a végét (E36–E56) néztem: ott csak az E51 három tartományban azonos FIGYELMEZTETÉS-e áll, az `adat/szamlalo_meresek.tsv`-re, amelyet egyik diff sem érint.
- **`/code-review`:** nem futott, egyik diffben sincs kód.
- **Adattáblák sorszáma:** Δ = 0 mindenhol (`git diff --numstat <tartomány> -- adat konkordancia`: üres mindháromra).
- **Amit nem ellenőriztem:** a kommentárokat (biblehub, biblegateway, Whiston) nem nyitottam meg; a neveket és nézeteket a forráslaphoz mértem. A `tanulmany_ellenorzes.py` a munkafa (main) fájlját olvasná, ezért a fejekre nem futtattam; a Strong-állításokat `scan`-nel néztem.

## B. TM2.1, 3. menet, `genezis/1Moz_4v1-24_bovitett.md` — PR #1486

**Ítélet: RENDBEN**

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. leletek | OK | 64., 111., 117. sor | Az audit három lelete (H1892, Nód, *later*) és a kivétel elszámolva. A 4:2 párja a 7. szakasz 198. sora („Hevel/Ábel ← hiábavalóvá lenni”): igaz maradt, mert `eredet H1893` → „the same as H1892”; naplózva |
| 2. kivétel | OK | – | Ugyanaz a keresés: a verziósoron kívül két álpozitív (99. sor „alkalmazva”, 146. sor „direkt alkalmazása”) és a 207. sor „nem alkalmazandó” szava. A „lásd a fenti ⚠️ szakaszt a 3. pontban” (186. sor) jó helyre mutat |
| 3. nevek, nézetek | OK | 117. sor | Josephus I.2.2: forráslap 3a. Keil–Delitzsch és a *Cambridge Bible* („bujdosás”, meghatározhatatlan vidék): forráslap 3b. Westermann Nód-olvasata kikerült, ahogy az irányítófájl kéri |
| 4. számok | OK | 64., 76. sor | `scan H1893 --szakasz "1Móz 4:2"` → 1 igehely, 2 szó, n=1; `scan H1892 --szakasz "1Móz 4"` → n=0; `scan H1892 --szakasz "Préd 1:2"` → 1 igehely, 5 szó. A tanulmányba írt proveniencia-sor az időbélyeg kivételével azonos a mai kimenettel |
| 5. Sod | OK | 111. sor | Egyetlen szó változott (*later* → „később”); új tartalom nincs |
| 6. hatókör | OK, egy megnevezendő kivétellel | 118. sor | 23 törölt sor: 1 kulcsszósor, 1 Sod-sor, 2 vitás pont, 19 az Alkalmazás-blokk. A v2 sor változatlan. `TÖRLÉS-SZÁNDÉKOS` az `e3d5a1743`-ban. Írási jog betartva. A Lámek-olvasatot l. lent |
| 7. magyar szöveg | OK | 64., 117–118. sor | Értelmes, angol szó nincs |

**Az audit által rendben lévőnek ítélt, mégis kivett olvasat:** Lámek dala, „vagy a próza szerves részeként keletkezett” (118. sor).
- *Volt-e képviselője:* nem. A régi mondat csak a másik oldalhoz írt nevet (Westermann, Cassuto). A DT1244 (3) szerint kimarad; ugyanilyen eset a DT1248 (2).
- *Épült-e rá más mondat:* nem. A Hermeneutika (178. sor, „rövid, költői betét … ékelődik”) a megmaradt olvasattal egyezik.
- *Kerek-e nélküle:* mondatként igen. A „Vitatott pontok” alatt viszont most egyetlen álláspont áll, vita nélkül. A menet a naplóban és a PR-ban a kapitány elé tette.

**Tájékoztatás:**
- Josephus Flavius történetíró: nem egyházatya és nem rabbinikus hang. A forráslap 3a megnevezi, ezért nem ELTÉRÉS; ha a DT1244 (3) szűken értendő, a kapitány dönt.
- Hatókörön kívül, a naplóban már rögzítve: a *tesuká* harmadik helye a 139. sorban Én 7:11, a repóban Én 7:10 (`scan H8669`, n=3); a 161. sor nem létező motívumnapló-kivonatra mutat; a 184. sor „minden kommentár szerint” állítása forrás nélküli.
