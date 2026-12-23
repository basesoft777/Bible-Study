# F75, 11. menet (TM2.6): `genezis/1Moz_2v4-7_bovitett.md` — modell: `claude-opus-5-6`

**Lelet:** az audit 1 RÉSZBEN-lelete (a Sodban) javítva; 1 tanítói rész egészében kivéve; megdőlt érv vagy Sod-állítás: 0; új döntés: 0. A hatókörön kívül 1 hamis lexikai állítás látszik (Jób 10:8-9), a kapitány döntésére vár.

*2026-12-23 · ág: `claude/f75-tm2-6` · brief: `naplok/F75_MENET_BRIEF.md`, `naplok/F75_IRANYITAS.md`*

## Leletek

| # | Lelet | Forrás | Állapot |
|---|---|---|---|
| 1 | Sod: a LXX *pszükhén zószan* → 1Kor 15:45 kontraszt a P/R/D-ben nincs meg, csak a 2. pont megjegyzésében | `naplok/TANULMANY_AUDIT_ugynok.md`, 4. pont | **javítva**: az első Ádám fele a Peshatra („maga vált élőlénnyé”) és a 2. pont megjegyzésére van visszavezetve; az utolsó Ádámra mutató olvasat feltételes („Ha az 1Móz 2:7-et Pál idézete felől olvassuk …”), és a szöveg kimondja, hogy a szembeállítás Pálé |
| 2 | Az „Alkalmazás és tanítványság” rész és a nevesített tanítók kivétele | `naplok/F75_IRANYITAS.md`, a szerkesztő, 2026-12-23 | **javítva** |

ELTÉRÉS-lelet nincs; a tanulmánynak nincs kereszthivatkozás-naplója a `genezis/naplok/` alatt.

## Az 1. lelet párjai a fájlban

- 3. pont, Sod: a régi zárómondat („nem önkényes ráépítés”) kikerült, mert a feltétel nélküli következtetést védte.
- 4. pont, 1Kor 15:45: a jelölés „(beteljesedés, feltételes: lásd a Sod feltételét)”. A „magából a teremtéstörténet szóhasználatából bomlik ki” állítás helyett: a kontraszt első fele a teremtéstörténeté, a második Pálé. A „szó szerint idézi” a kifejezésre szűkült, mert Pál szövege a „πρῶτος” (*prótosz*) és az „Ἀδάμ” (*Adam*) szóval bővebb a LXX-nél.
- Meghagyva: a 2. pont megjegyzése (Pál hivatkozását írja le, a kifejezésre igaz), a 4. pont Összegzése (Pál saját érveléséről szól), a 7. pont LXX-híd bekezdése (a Sod ma is idézi mindkét görög szót).

## Törölt helyek

- 6. pont, „Alkalmazás és tanítványság”: a cím és a három kérdés-válasz.
- 6. pont, „Nevesített tanítói szemszög”: a cím, a „Kiemelt motívumok” sora, a három tanítói bekezdés (Derek Prince, Kenneth Hagin, Charles Capps) a forrásaikkal és a keresési hiány-jelzésekkel. A három kiemelt motívum a 2–4. pontban tovább áll.
- Máshol a fájlban tanító nem szerepelt; a címben és az önellenőrző sorban nincs rá utalás, kivett részre mutató „lásd …” nem maradt.

## Lekérdezések

- `lxx-hid "1Móz 2:7"`: scope=range:1Móz 2:7 | forras=LXX_OS/genesis.tsv+TAGNT_kivonat.tsv | n=25 | ts=2026-12-23T17:10Z (itt az n görög szó-előfordulás; a vers vége εἰς ψυχὴν ζῶσαν, *eisz pszükhén zószan*)
- `kollokacio G5590 G2198`: scope=TAHOT-teljes+TAGNT-teljes | forras=TAGNT_kivonat.tsv+TAHOT_kivonat.tsv | strong=G5590+G2198 | n=4 | ts=2026-12-23T17:10Z (igehely: 1Kor 15:45, Jel 20:4, Zsid 4:12, Zsid 10:38)
- `scan G4151`: scope=range:1Kor 15:42-49 | forras=TAGNT_kivonat.tsv | strong=G4151 | n=1 | ts=2026-12-23T17:10Z (1Kor 15:45)
- `scan G2227`: scope=range:1Kor 15:42-49 | forras=TAGNT_kivonat.tsv | strong=G2227 | n=1 | ts=2026-12-23T17:10Z (1Kor 15:45)
- `karoli "1Kor 15:45"`: scope=range:1Kor 15:45 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=1 | ts=2026-12-23T17:10Z (az idézet egyezik)
- A levezetés és a feltételes alak megítélése: `manual`.

## Ellenőrzés

- A tanítói lista neveire, az „Alkalmazás és tanítványság”-ra és a „képviselő nem azonosítva”-ra futtatott keresés a verziósorokon kívül 0 találat.
- Új döntés nem született, ezért döntésfájl sincs: a javítás alakját a brief adja (B. 6. pont).

## Észrevett, nem javított (a hatókörön kívül)

- **4. pont, Jób 10:8-9: hamis lexikai állítás.** A tanulmány szerint „Jób szó szerint ugyanazt a gyökeret (*jacar*) használja”, és a kulcsszó is „héberül *jacar*”; a pont eleji zárójeles bevezető is „lexikailag is közvetlen” kapcsolódásról beszél. A Jób 10:8-9 igéje עָצַב (*acav*, H6087) és עָשָׂה (*ászá*, H6213); a *jacar* (H3335) Jób könyvében sehol sem áll. A „por” (עָפָר, *afar*, H6083) valódi közös szó (10:9). scope=range:Jób 1:1-42:17 | forras=TAHOT_kivonat.tsv | strong=H3335 | n=0 | ts=2026-12-23T17:11Z; scope=range:Jób 10:8-9 | forras=TAHOT_kivonat.tsv | strong=H6083 | n=1 | ts=2026-12-23T17:11Z. Javaslat: a kapcsolat maradjon, a közös szó az *afar* legyen, a formálás képe tematikus párhuzam.
- 6. pont, Hermeneutika: a „toldot” „összesen tízszer” fordul elő; a szó 13 igehelyen áll a Genezisben. A tíz a formula hagyományos szakaszszáma lehet, a mondat ezt nem mondja ki. scope=range:1Móz 1:1-50:26 | forras=TAHOT_kivonat.tsv | strong=H8435 | n=13 | ts=2026-12-23T17:11Z.
- E13, meg nem érintett soron: נֶפֶשׁ חַיָּה (*nefes chajjá*) kiejtés nélkül a 2. pont megjegyzésében.
