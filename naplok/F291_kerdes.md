# F291 — a gazda 7 kérdései (⛔)

*A 241 tervező gazda 7 (claude-opus-5-5, VPS; local_b334e914), `claude/f291-c-csomag`. A mért alap a jelentésben: `naplok/F291_jelentes.md`.*

## F241-K36 (2026-12-09, `var`) — a kiadott HAMART-lapot is változtató adatjavítások és két új mondat

**A kérdés.** Három adatlánc-javítás a kiadott HAMART-lapot is változtatná (a régi generátor ugyanazt a táblát olvassa), ezért a brief 3. pontja szerint az ágon nincsenek benne. Bekerülhetnek-e a kiadott HAMART-lap mostani lapjavításába (a „(2nd éd.)” mellé, a kolofon változásjegyzékével), vagy maradjanak a következő kiadásra?

| hely | ok (mérve) | a javítás | a kiadott HAMART-lapon |
|---|---|---|---|
| H:1788 (HF76) | a magyar BDB-illesztés (`eszkozok/bdb_jelolt/hu_illeszt.py`) a ragozási személyjelet („1. egyes szám וְהִשְׁ…”, „2. hímnemű többes szám תַּשְׁ…”) jelentéspontnak olvasta; a hiba a `bdb_szakasz_hu.tsv`-ben, nem a `bdb_szakaszok.tsv`-ben van | kész, a `claude/f291-hf76-tartalek` ágon (56587eaf): a (6) szűrő, a tábla részleges újragenerálása; 87 Strong, 249 sor tartalma változik, mind `illeszkedik` marad, a 14 elemű véletlen mintában 13 helyes volt, a 14. (H5337) a „+” felvételével javult | 2 idézet-sor: a H7843 Hiph'il és Hiph'il 2 idézete (most a Hiph'il 2 alatt a ragozási sor és a Hiph'il 1 szövege áll) |
| H:2190, H:2199 (HF95) | az `adat/szoto/karoli_szotari_alak.tsv` „elveszessek” → önmaga (`lexikon`), „ragadománynyal” → „ragadománnyal” (`szabaly`) | két kivételsor a `hibrid.py` `KIVETEL`-jében („elveszt”, „ragadomány”) és a tábla újragenerálása | a 4.10 két sora: „**elveszessek**” → „**elveszt**”, „**ragadománnyal**” → „**ragadomány**” |
| H:1147 (HF56) | a G5356 Thayer-szócikk 2. pontja („2. az Újszövetségben erkölcsi értelemben romlottság…”) az 1. pont szakaszába olvadt: a `Thayer.lexicon` bekezdéshatára nem választja el | határsor az `adat/thayer_forras_javitas.tsv`-ben, a `thayer_szakaszok.tsv` újragenerálása, és a `forditasok.tsv` sz3 sorának kettévágása (új sz4, a meglévő magyar szöveg két része) | a G5356 apparátusa: a 2. pont külön sorba kerül |

Két hely új lapmondatot kér (D7), ezért az ágon nincs javítva:

- **I:808** (F286 S1) — „A szótár idézi, de a jelentéspont nem azonosítható: 1Móz 4:26, 1Kir 18:24.” Mérve: a két versben a שֵׁם kétszer áll, a kutatói jelentésszám üres (a 2. tábla „H8034: —”), ezért az F270 HF12-szabálya pont nélkül hagyja őket; a BDB az 1Móz 4:26-ot csak a 3., az 1Kir 18:24-et csak a 4. pontban idézi (`adat/bdb_vers_jelentes.tsv` 116., 208. sorszám). Az 1Kir 18:24 4. pontja a másik előfordulásé (a hamis istenek neve), ezért a vers gépileg valóban nem köthető. Javaslat, új sorváltozatként: „A versben a szó kétszer áll, és a szótár idézete nem köthető biztosan a motívum szavához: {versek}.” Más út: a H8034 kutatói jelentésszáma a két versre (adat, a kutatóé).
- **I:1423** (F286 S1) — „…a Vulgata egyiknél sem használja mindkét szövetségben ugyanazt a latin szócsaládot.” Mérve: a szópáros bevezető a csak teljes egyezést (`UszMit.EGYEZO`) számolja; az *invoc-* az ÚSZ 4/4 és az ÓSZ 12/13 versében áll (`RESZBEN`). A szópáros ágnak nincs „nem mindenütt” változata (a nem szópárosnak van: `s9.usz.bevezeto.egy.elter`). Javaslat: „… A vizsgált görög szócsaládok száma {n}; a Vulgata egyiknél sem használja mindkét szövetségben mindenütt ugyanazt a latin szócsaládot.”

Egy hely a generátor nagyobb változását kéri (a brief szerint ⛔):

- **H:263** (HF63) — a saját szavú tematikus sor (Jel 22:3, κατάθεμα) „Jelentés (a szó)” cellája. Mérve: a jelentés-tokent a `szamitas/elofordulas._sor` csak a `sor.strongok`-ra építi, a saját szó ebben nincs; a token építése a görög saját szónál kutatói entry nélkül üres szótárral futna (`szotari_gerinc.token_jelentes`), azaz „—” lenne a tematikus mondat helyén. A javításhoz a Thayer-ág kell a kutatói entry nélküli görög tokenre; mehet-e a következő körbe?

A „(2nd éd.)” lapjavítása (HF133) kiadásszám nélkül ment: a `/lap-javit` útja a kiadási sort (`adat/kiadasok.tsv`) csak kifejezett kiadás-kérésre írja, a szerkesztő ezt az utat hagyta jóvá („Igen, javítsuk”), a kolofonban a lapjavítás a „Szerkesztői átnézés és javítás” sor dátumtartományában jelenik meg (2026.11.11–2026.12.09). A brief 4. lépése „kiadásszámot” is említ (a független ellenőr ELTÉRÉS-e). Ha új kiadásszám kell, az a `/kiadas HAMART-001` útja (C5), ebben az ágban nincs benne.
