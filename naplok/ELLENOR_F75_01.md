TISZTA (0 eltérés)

*Kivágás a több tanulmány-PR közös ellenőri jelentéséből (2026-12-23, 1. ellenőrzés); a közös pontok és a tanulmány blokkja szó szerint. Az ellenőr: `fuggetlen-ellenor`, `claude-opus-5-6`.*

## Közös pontok

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | mindkét menetnapló 1. sora | A naplók `claude-opus-5-6`-ot, a commitok `Claude Opus 5.6` társszerzőt írnak (`git log <bázis>..<fej>`). Adattábla-sor nem készült. |
| Bázis | OK | – | `git merge-base origin/main <fej>` mindkettőnél `bca25fbc6`. A PR-ok `headRefOid` értéke egyezik a kért fejjel; mindkettő `MERGEABLE` (`gh pr view`). |
| CI | OK | – | #1477: `ellenorzes` 51373310584, headSha `838eb5ad5`, success, minden job zöld. #1479: 51377736483, headSha `76f1a4e42`, success, minden job zöld. A `futtat.py`-t ezért nem futtattam újra. |
| code-review | nem fut | – | A diffben csak `.md` fájl van. |
| A1 | OK | mindkét napló | A lekérdezett és a `manual` rész külön jelölve; a Stander-cikk, illetve a két kommentár újra meg nem nyitása kimondva. |
| A2 | OK | mindkét napló, „Észrevett, nem javított” | A felsorolt tételek a fejen valóban állnak. |
| A3 | OK | – | A diff új párhuzamot nem hoz, meglévő címkét nem módosít. |
| A5 | OK | – | Nevesített tanító nem maradt (a blokkok 3. pontja). |
| A6 (E12–E15) | OK | – | A CI `e2_e37` jobja zöld mindkét fejen. |
| 1. törölt sorok | OK | – | Lásd a blokkok 3. pontját. Mindkét törlő commitban van `TÖRLÉS-SZÁNDÉKOS` sor. |
| 2. kulcstartomány | OK | – | H7198: 74 igehely, 76 szó. H1254: 47 igehely, 55 szó. H0853 az 1Móz 1:1-ben: 1 igehely, 2 szó. |
| 3. nulla-diff | OK | – | A diff mindkét PR-ban három fájl: tanulmány, menetnapló, döntésfájl. Lap, adat, motívumnapló nem változott. |
| 4. adattáblák | OK | – | `git diff --numstat … -- '*.tsv'`: üres mindkettőnél; Δ = 0 minden táblán. |
| 5. írható utak, ⛔ | OK | – | Csak az írható utak változtak; `jeloltek.tsv`, `general.py`, `ellenoriz.py` érintetlen. |
| Tanulmány-ellenőrző szkript | NEM ELLENŐRIZHETŐ | – | `tanulmany_ellenorzes.py` a D: meghajtón álló munkafára `ValueError: path is on mount 'D:'` hibával leáll. A Strong- és igehely-részt `lekerdez.py`-jal és közvetlen sorolvasással néztem. |
| Tanulmány 7. | kihagyva: #22 | – | – |

## A. PR #1477, TM4.1: `1Moz_9v1-17_bovitett`

**Ítélet: TISZTA (0 eltérés)**

Tartomány: `bca25fbc669bb9cf1107eefb9aa3991a92aa1132..838eb5ad518c2dddaa6968a806d5a6d3e31dae5a`

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. leletek | OK | napló, „Elszámolás” | Az audit három lelete (Remez és Sod jelzés nélkül; a Sod feltételessége; a képviselő RÉSZBEN), a T0 öt párja (47., 186., 215., 218., 232. régi sor) és az irányítás két kivétele mind elszámolva. Javítatlan párt a teljes fájl olvasása nem adott. |
| 2. T0 átvezetése | OK | 51., 116., 124., 128., 190., 214., 217., 231. | A „Mindenképp” és a B) szövege szó szerint áll. Két indokolt különbség: a `ts` a menet saját futásáé, és a *zácharti* kiejtés (E13; TAHOT 1Móz 9:15: `za.khar.Ti`). A T0 191. sorra adott szövege azért nincs, mert az egész Alkalmazás rész kikerült. |
| 2. feltételesség a teljes fájlban | OK | 116., 124., 128., 190., 217., 231. | A `hadi`, `fegyver`, `félretett`, `felfüggeszt` keresés minden találata feltételes, vitaként leírt, vagy „⚠️ vitatott” jelölésű. Kereszthivatkozás, összegzés, hermeneutika nem épít a hadi íjra. |
| 3. kivétel | OK | – | A tanítói lista neveire, az „Alkalmazás és tanítványság”-ra és a „képviselő nem azonosítva”-ra egy találat van: az új verziósor (5.). Törölve: az Alkalmazás cím és három válasza; a záró „Nyitott kérdés” sor az elválasztójával. Más nem törlődött, név nélkül maradt tanítói gondolat nincs. |
| 3. üres utalás a kivétel miatt | OK | 184., 190. | A „Lásd a Remez pontban” és a „⚠️ pontjában fent” élő helyre mutat. |
| 4. Wenham, Westermann | OK | 128., 190. | Mindkettő az ellenző oldalon áll, a forráslap 1b. pontjával egyezően (Stander 1448–1449., 1455–1456. o.). A cikket nem nyitottam meg: a mérce a T0 és a forráslap. |
| 4. másodlagos forrás | OK | 128. | „a többi szerzőre másodlagos”, Wenhamnál külön: „Stander összefoglalása szerint”. |
| 4. Sod önállóan | OK | 124. | Az első mondat a 9:15-16-ból áll: `lekerdez.py karoli "1Móz 9:15"` „megemlékezem az én szövetségemről”, `"1Móz 9:16"` „hogy lássam azt és megemlékezzem”. A TAHOT mindkét versben H2142, a 9:16-ban H7200 is, Isten az alany. Az egyoldalúságot a Peshat 9:9-11 összefoglalása hordozza. A hadi íj csak a külön „Ha …” mondatban áll; elhagyva a Sod megmarad. Új Sod-tartalom nincs. |
| 5. számok | OK | 128. | `lekerdez.py scan H7198`: 74 igehely, 76 szó; `scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H7198 \| n=74 \| ts=2026-12-23T16:10Z`. A négy szivárvány-hely (1Móz 9:13, 9:14, 9:16; Ez 1:28) a listában van. Károli: 1Móz 48:22 „kézívemmel”, Zsolt 7:13 „kézívét”, Hab 3:9 „kézíved”. |
| 6. leleten kívüli mondat | OK | – | A diff minden módosított sora lelethez vagy a kivételhez tartozik. A v2 verziósor változatlan, a v3 pontos. |
| Döntésfájl | OK | `dontesek/uj/f75-tm4-1.md` | `DT-F75gg`: a kétszerezett betűt az irányítás engedi. |
| ⛔ (⭐-küszöb, vita) | nincs | – | Új ⭐-átlépés nincs; a vitára épülő mondat feltételes. |

**Tájékoztatás (hatókörön kívül, nem eltérés):**

1. A 204. sor lexikai táblája a *kesét*-re 75-öt ír, az új proveniencia-sor 74 igehelyet (76 szó). Régi hiba, a napló jelzi; most ugyanabban a fájlban két eltérő szám áll.
2. A 130. sor „a korábban idézett Whitcomb & Morris” utalása ebben a tanulmányban üres. Nem a kivétel okozta; a napló jelzi.
3. A 170. sor körüli Ágoston-hely („16.mint. előszavak”) sérült; az irányítás szerint csak naplózandó, és naplózva van.
4. A 116. sorban egymás mellett áll a *zácharti* és a *zácsár*. A második a tanulmány régi, hibás átírása; a napló jelzi.
