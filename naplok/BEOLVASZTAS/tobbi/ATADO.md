# KI23.3 — átadó a beírási lépéshez (2026-12-23, claude-opus-5-6)

**A mai számok (2026-12-25, harmadik kör):** LSJ-csere 252, kiürítés 646; a lenti 255 és 652 korábbi állapot. A beíró 1. lépése a foltok feltétele: a `folt/a_tanuk.patch` nélkül mind a 341 csere `tanu_ismeretlen`.

**Állás:** az előkészítés kész, adattábla nem változott. Ág: `claude/f241-ki23-3-tobbi-lanc` (alap: `bf3ead404`), draft PR a gyűjtőágra: #1452. Beírás csak a kapitány
jelzésére, a KI23.9 és a #1450 beolvasztása után. Számok: `MERES.md`, `SORNAPLO.md`, `URES_CELLA.md`; döntések: D56, D59, D62, D71, és a szerkesztő 2026-12-23-i „Igen, elég” és
„Igen, törölhető” szava.

## Beadandó

| rész | lista | sor | mivel |
|---|---|---|---|
| LSJ csere | `lsj_csere_irhato.tsv` | 255 | közös beolvasztó, #1450 után |
| LSJ kiürítés | `lsj_potszoveg_csere.tsv` | 652 | sornapló (a `tanuk` mező `-`, a közös kapun nem megy át) |
| LXX | `lxx_csere_irhato.tsv` | 89 | közös beolvasztó, ha az LXX_OS (család: `lxx`) a `tanuk.tsv`-ben van |
| LXX-híd | `hid_sorlista.tsv` | 2 | `sornaplo.py`, a 89 LXX-cserével **egy lépésben** |
| kereszthivatkozás | `kh_sorlista.tsv` | 11 080 ki, 2652 be | `sornaplo.py` |
| versmegfeleltetés | – | 0 | a javítótábla kiüríthető, az őr zárfájlra áll |

## A beírás menete

1. A friss gyűjtőág beolvasztása az ágba; `szaraz_proba.py <lsj|lxx|versmegf|kh> --ellenoriz` (az `lsj` a Perseus-XML-t kéri: PerseusDL/lexica@1c34cdf, `--perseus`),
   `sornaplo.py ujramer` a két sorlistára. Eltérésnél a lista újra készül, nem a hash íródik át.
2. `mert_tanuk_sor.tsv` utolsó sora az `eszkozok/beolvaszto/mert_tanuk.tsv` végére, **csak ha a #1450 már bent van** (nélküle a beolvasztó nem töltődik be).
3. Az LSJ-cellákkal együtt az `adat/lsj_forras_javitas.tsv` is változik, különben az `lsj` tábla nem épül fel (`modul_hash`): a 652 sor marad, `modul_hash` = `e3b0c44298fc1c14`.
   **A 255 beírt sor javítósora is marad, új hash-sel** (megmérve 2026-12-24, ajánlás a kapitánynak: `LSJ_JAVITOSOR_PROBA.md`): `modul_hash` = `lsj_forras_javit.modul_hash(uj)`, a teljes új cellára. Törléssel a
   tábla szintén felépül, de a lapgen 18 szülő-jelzést veszít, és 8 teszt bukik. Csere egyik úton sem megy rá kétszer. Az új hash-ű tábla bájtra a `--keszit` kimenete. A Perseus-XML megvan: `D:/Claude/scratch/perseus_lexica_1c34cdf/CTS_XML_TEI/perseus/pdllex/grc/lsj`; az 1. pont `lsj --ellenoriz` lépése vele 0 eltérés (2026-12-24, a friss gyűjtőágon újra futtatandó).
4. Az `eszkozok/azonossag/naplo.py` ma a kiürített cellát hibának méri (angol 0/652): kis ág kell bele (1. döntés).
5. **Kész (2026-12-24):** az `eszkozok/karoli_kh_mek.py` bemenete a nyers HunKar-tábla (2. döntés): a mai fájl, amíg változatlan, utána a git-objektum (`c6eba1322`, 32 407 sor, SHA-256-tal ellenőrizve; új adatfájl nincs).
   A sorlistával rövidített táblán (ideiglenes másolat) az `osszevet` előtte 24 168 sort adott (11 076 kulcs elveszett), utána 35 200-at, bájtra a tárolt `Karoli_KH_javitott.tsv`-t; a teszt 65/65. Teljes git-történet kell hozzá
   (sekély klónon hibával megáll). A kimenet proveniencia-sora továbbra is a tábla nevét írja, nem a git-objektumot. A `karoli_kh_epseg.py` és a `karoli_kh_osis_konverzio.py --osszevet` a rövidített táblát olvasná: nem mértem.
6. Napló, négy szám, tesztek, minőségőr, egy független Opus-kör, gyors kapu; utána KÉSZ a kapitánynak.

## Kapitányi döntések (local_46bec7a6, 2026-12-23), mindhárom a javaslat szerint

1. **`eszkozok/azonossag/naplo.py` írható**, csak a kiürített cella ágára, saját teszttel: a teszt bukjon, ha egy nem kiürítésre szánt cella üres.
2. **`eszkozok/karoli_kh_mek.py`:** a bemenete a HunKar-tábla nyers másolata legyen; előtte-utána mért sorszámmal, ítélet nem veszhet el.
3. **A tanú nélküli 145 LXX-szó és 104 LSJ-sor javítósora marad**, név szerint nyitottként; igazoltnak sehol ne számítson.

A két fájlt a kapitány veszi fel a KI23.3 írható körébe a tervtáblában. A beírást friss utód viszi, a KI23.9 és a #1450 beolvadása után; a kapitány indítja.

Marad az utódra: a `sornaplo.py` igazítása a `sajat_sornaplo` közös formájához, ha a #1450-ben megjelent (a `82cb975c0` fejben még nem volt).

## Név szerint nyitott

`lsj_zaras.tsv` (`allapot=nyitott`: 104), `lxx_kiserolap.tsv` az `lxx_irhato.tsv` sorai nélkül (145). A #1450 három bukó tesztje: `MERES.md` 8.
