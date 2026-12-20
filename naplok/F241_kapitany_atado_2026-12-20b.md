# F241 — kapitányi átadó, 2026-12-20 16:55 (csak a tervtáblában nem álló élő ügyek)

*A szerkesztő a cserét kérte („nem szóltál cserénél”, 2026-12-20, a 300 ezres küszöb fölött; a D48-döntés után). Az előd: `claude-opus-5-5`, effort medium. Ami azóta változott, azt az élő állapot dönti el.*

## Hol kezdj

1. Modell-ellenőrzés (`CLAUDE.md`). Kért: `claude-opus-5-5`, effort medium (D42).
2. `python eszkozok/terv_futtat.py allapot 241` (16:55: KI0–KI9, KI12 kész; KI10, KI11 fut; KI17 elvetve).
3. `naplok/F241_IRANYITAS.md`: D41 (a kapitány célja), D46 (KI14–KI19, egy független kör csomagonként, újraellenőrzés nélkül), D48 (független ellenőr: szétosztás, lent).
4. Ez a fájl.

## A kritikus út most

| ki | session | mit csinál | mire vársz |
|---|---|---|---|
| kiadás-gazda | `local_f9b9e42e-9e10-44cb-b41c-fe54fa071991` (Opus medium) | KI10 (#1267, fej `16a82a659`, benne a H3615 mérce-frissítése: a szerkesztő, 2026-12-20: „Igen, mehet a H3615 mérce frissítése”); KI11 (#1269, fej `bd7220f07`) mérése és teljes kapuja a VPS-en (a KI10 teljes kapuja zöld, a gazda 14:37-es jelentése szerint) | KÉSZ ítélet nélkül, mindkét PR alap..fej hash-ével |
| próza-gazda | `local_4ced770b-7d76-4f1a-80e8-5e2901ed1380` (Opus high) | nincs teendő; következő: a KI16 prózaleletei a KI15 után | — |

**A KI10–KI11 független köre: Opus** (D48 szétosztás: tartalmi változás). A gazdának az előd korábban azt írta, hogy MiniMaxszal futtatja: **írd meg neki, hogy Opus-kör lesz, és a KÉSZ hozzád jön.** A két PR ugyanazt a `naplok/F241_pontcim_lapi_valtozasok.tsv`-t írja: a második merge előtt a pontcím-mérő újramérése a friss main-en gépi kapu (a gazda tudja).

**Két mérce-eltérés a main-en** (nem a KI10-é), a KI16-ba felvéve (`naplok/F241_KIADAS_HIBACSALADOK_2026-12-19.md` B0; a szerkesztő: „Igen, vedd fel a KI16-ba”): /1Moz/1/5 nem determinisztikus doménsor-rend (`eszkozok/olvaso_szerver/lekerdezesek.py:605-606`); /szo/G0264 „tulajdonképpen” Thayer-címke.

## Független ellenőr — D48 (a mai nap fő döntése)

- **Szétosztás:** kódváltozás → MiniMax v2; tartalmi (lap szövege, glossza, `adat/`, próza) és vegyes → Opus. A besorolás a kapitányé a `pr-kor`-ban, egy sor indokkal.
- **A MiniMax v2 futtatása** (a szerkesztő terminálján is látható): eldobható klón a vizsgált fejen, távoli cím, ágak, reflog és `CLAUDE.md` nélkül (minta: `git clone --no-hardlinks --local . D:\Claude\Bible-Study\mm-<pr>`, `git checkout --detach <fej>`, `git remote remove origin`, a helyi ágak törlése, `git reflog expire --expire=now --all`, `git gc --prune=now`, `rm CLAUDE.md`), majd
  `& C:\Users\bases\.minimax-code\mcode.cmd exec --cwd <klón> --model minimax/MiniMax-M4 --effort high --permission smart --max-steps 40 --timeout 25m --file naplok\F241_MINIMAX_ellenor_v2_eloszo_2026-12-20.md --file <kérdésfájl: BASE = <sha> + K1..Kn> -o <válasz.md> "Hajtsd vegre: ..."`.
  A `.ps1` indítót a végrehajtási házirend tiltja: a `mcode.cmd` kell. Élő nézet: `python <jegyzetmappa>\mcode_figyelo.py` egy terminálfülön.
- **Mért** (a futás előtt rögzített megoldáson; `scope=F241 D48 kalibráció | forras=mcode exec, MiniMax-M4 high | ts=2026-12-20T16:52`): #1286 (kód) 3,5/4 okkal, 0 hamis; #1267 `d044b76f3` (tartalom) 0/2, 0 hamis, 1 egyéb valódi (szerver pótcím, `blokkok.py:1929`). Kvóta (`/status`, a szerkesztő másolata): heti 76% → 72% négy futásra (16:19–16:52, félárú sáv), az 5 órás 100% maradt.
- **A sablon 12. pontja** (#1308): külső modell csak jóváhagyott próbatervvel (mit mér, ismert megoldás, eldönthető bemenet, hívás alakja, ráfordítás + megállás). A szerkesztő: „ez megint nagy pocsékolás volt”, „Ez kerüljük el a jövőben”.
- Jegyzetmappa (a repóba nem kerül): `C:\Users\bases\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_28c09830-9f80-4141-a0bd-81a696a659a7\minimax_ellenor\` (`mcode_kal\` a kalibráció: megoldás, kérdések, válaszok, status; a csomagos futtató elvetve).

## D49 — adatelőkészítés MiniMaxon (a csere után, 2026-12-20)

A szerkesztő: „Ebből következik : minden adatelőkészitésre meget a minimax. és 16 utánb féláron”. A mechanikus adatelőkészítés `mcode exec`-kel, 16:00–02:00 között; tartalmi ítélet nem (D49, a hatókör a kapitány olvasata). A gazdáknak ezt az új címmel együtt add tovább.

## Nyitott, a szerkesztőnél

- **CodeRabbit két lelete** a már bent lévő kapu-gyorsításban (#1286, `eszkozok/push_elott.py`), ellenőrizetlen: (1) zöld ellenőrzőpont mellett a `--lepes E18` nem futtatja a lépést, mégis sikert jelent (`:1375`); (2) más `--alap`-ra készült ellenőrzőpontot újrahasznál (`:1506-1507`). Javaslat: a kiadás utáni listára, előbb gyors ellenőrzéssel. Kérdés a szerkesztőnek nyitva („Felvegyem …?”). A CodeRabbit-próba: `…\coderabbit_proba\` (1 Opus-lelet nem igazolt jelöléssel, a fő hibát nem; angolul írt; ingyenes CLI-keret).
- **MiniMax `mcode` félárú sáv** (16:00–02:00) — feljegyzés, nincs teendő.
- **MiniMax-próza próba** (DeepSeek magyar próba): a szóalak-lépés 188/188 egyezik a DeepSeekkel; az állítás-lépés nem mért semmit (a bemenetből nem volt eldönthető). Nem futtatjuk újra, csak kérésre.

## Takarítandó (a szerkesztő igenjére, `/takaritas`)

- `D:\Claude\Bible-Study\mm-kal-d044`, `D:\Claude\Bible-Study\mm-kal-1286` (önálló klónok, nem worktree-k: egyszerű mappatörlés), `D:\Claude\Bible-Study\cr-1286` (worktree), a távoli `claude/f241-csere-levalaszt` ág (#1305 bent; a push-kapu a kapitánynak nem engedi a törlést).
- Az előd átadójában felsorolt régi munkafák (Károli-gazda, VPS) változatlanul.

## Állapot a cserekor (élő, 2026-12-20 16:55)

- origin/main `0150a0412` (#1308). Fő munkafa: `main` (a `97b1cbec1`-en; ff a main-re lehetséges), `git status --porcelain` 13 sor (a csere előtti követetlen naplók és a `pardes.db.bak-20261213`; nem a kapitányé).
- Nyitott, ma érintett PR: #1267 (`16a82a659`), #1269 (`bd7220f07`); ennek az átadónak a PR-ja.
- Gépsor (`python eszkozok/gepsor.py allapot`): üres. Háttérfolyamat a kapitánytól: nincs (a terminálfülek csak figyelők).

## A K56-mérés (ennek a kapitánynak a beérkezésekor)

Első érdemi lépés (a #1305 merge-e) kb. 35–40 ezer tokennél (becslés); 0 kérdés az elődhöz; pótolt tények: (1) a MiniMax-kulcs neve a sessionben `MIMIMAX_API` volt, a `grep -i minimax` nem találta (a szerkesztő azóta `MINIMAX_API`-ra javította); (2) a távoli ág törlését a push-kapu tiltja; (3) a két `ALLITAS_*.md` helyi módosítás a fő munkafán a main-re lépést is akadályozta (eldobva a szerkesztő szavára); (4) a KI7 a táblában `nyitott` volt beolvadt #1283 mellett (a `test_szabalyok` fogta meg).
