ELTÉRÉS: 1 tétel

*Kivágás a közös ellenőri jelentésből (2026-12-23, 1. ellenőrzés); a közös pontok és a tanulmány blokkja szó szerint. Az ellenőr: `fuggetlen-ellenor`, `claude-opus-5-6`.*

## Közös rész

- **Modell (0. pont):** tényleges `claude-opus-5-6`; kért `opus` (`.claude/agents/fuggetlen-ellenor.md:5`). Egyezik. A három menetnapló és a commitok `Co-Authored-By` sora is Opus 5.6-ot mond; adattábla `modell` mezője egyik diffben sincs.
- **Összkép:** mindkét ELTÉRÉS a menetnaplóban áll (egy-egy hibás összegző állítás a régi számokról), nem a tanulmányok szövegében. A hat tanulmány változott mondataiban eltérést nem találtam.
- **CI:** mindhárom fejen zöld, bukott job nincs (`gh pr checks`, `gh run list --commit <fej>`). Az `ellenorzes` futások: #1485 `51392953413`, #1486 `51392971113`, #1487 `51392973531`. Az E1–E56 eredményét innen veszem. A `futtat.py`-t is elindítottam a három tartományra, amíg a CI futott (E28 szűkítve: `PARDES_E28_CSAK=ISTENTISZT-001`), de a kimenetnek csak a végét (E36–E56) néztem: ott csak az E51 három tartományban azonos FIGYELMEZTETÉS-e áll, az `adat/szamlalo_meresek.tsv`-re, amelyet egyik diff sem érint.
- **`/code-review`:** nem futott, egyik diffben sincs kód.
- **Adattáblák sorszáma:** Δ = 0 mindenhol (`git diff --numstat <tartomány> -- adat konkordancia`: üres mindháromra).
- **Amit nem ellenőriztem:** a kommentárokat (biblehub, biblegateway, Whiston) nem nyitottam meg; a neveket és nézeteket a forráslaphoz mértem. A `tanulmany_ellenorzes.py` a munkafa (main) fájlját olvasná, ezért a fejekre nem futtattam; a Strong-állításokat `scan`-nel néztem.

## C. TM5.2, csak törlés, négy tanulmány — PR #1487

**Ítélet: ELTÉRÉS: 1 tétel**

1. **A menetnapló öt elavult számot mond, hat van** (enyhe; a tanulmányokat nem érinti).
   - Hely: `naplok/TANULMANY_JAVITAS_TM5-2.md`, „A teljes fájl átnézése a törlés után” („**öt szám** viszont eggyel kisebb a mai lekérdezésnél”), a záró tábla és az alatta álló „a másik négy szám új”.
   - Bizonyíték: a H8064 (*sámajim*) a `genezis/1Moz_7v1-24_bovitett.md` 245. sorában 420, ma 421. `scan H8064` → „395 igehely, 421 szó-előfordulás”, `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H8064 | n=395 | ts=2026-12-23T17:29Z`.
   - A napló öt száma helyes (H7307 378, H8415 36, H5462 91, H2142 232, H7235 227), és a két tábla többi száma is egyezik (H2889 94, H0699 9, H5397 24, H2416 498, H7604 133, H0389 161, H5929 18, H2132 38, H6509 29, H4196 401, H7381 58, H5207 43, H3336 9).
   - Javítás: „hat szám”, a H8064 sora a táblába a fenti proveniencia-sorral, és „a másik öt szám új”.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. törlendő helyek | OK | – | Mind a hét hely törölve: 4 Alkalmazás-rész, 2 „Nyitott kérdés” (7v1-24, 8v1-22), 1 önellenőrző tag (Rom_8v10, 133. sor). Az auditban a négy tanulmány 1., 4. és 5. pontja OK (28., 29., 38., 39. sor) |
| 2. kivétel | OK | Rom_8v10:4, :135 | A tanítói lista neveire, „Alkalmazás”-ra és „nem azonosítva”-ra a keresés csak verziósort talál (a 135. sor a régi v2 záró verziósora, változatlan). A „lásd fent”, „lásd 4 lent”, „lásd 5” utalások célja megvan |
| 3–4. nevek, számok | OK a tanulmányokban | – | Új név és új szám nincs |
| 4. napló | **ELTÉRÉS** | napló, „átnézés” és záró tábla | l. az 1. tételt |
| 5. Sod | OK | – | Nem változott; a törölt részre egyik Sod sem hivatkozott |
| 6. hatókör | OK | – | `git diff c539d2e42..73b4e801a`: tanulmányonként egy új verziósor, a többi törlés (9, 9, 5 és 11 sor). Az egyetlen módosított sor a Rom_8v10 önellenőrzése, csak a Prince-tag esett ki. A régi verziósorok változatlanok. `TÖRLÉS-SZÁNDÉKOS` a `09a79759f`-ben, mind a négy fájllal. Írási jog betartva; döntésfájl nincs, mert döntés sem született |
| 7. magyar szöveg | OK | a verziósorok | Értelmes, angol szó nincs |

**A kapitány döntésére vár (nem ELTÉRÉS):** `ujszovetseg/1Thessz_5v23_bovitett.md:67`, Watchman Nee a trichotomista oldal egyetlen neve a vitás pontban. Nincs a tanítói listán, de nem is tudós vagy szövegmagyarázó. A menet helyesen állt meg, mert csak törlésre volt joga. A napló állítása igazolt: az 5. szakasz (115. és 117. sor) Órigenészt, Nüsszai Gergelyt, Baszileioszt és Luthert a hármas felosztás mellé állítja, tehát a zárójeles rész törlése után sem marad az oldal hang nélkül. Az 5. szakasz állításainak forrását nem ellenőriztem.
