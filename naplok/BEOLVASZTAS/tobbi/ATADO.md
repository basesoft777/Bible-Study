# KI23.3 — átadó a beírási lépéshez (2026-12-23, claude-opus-5-6)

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
   A 255 beírt sor javítósorának sorsát (törlés vagy új hash) ugyanígy, száraz próbával kell eldönteni; ezt még nem mértem.
4. Az `eszkozok/azonossag/naplo.py` ma a kiürített cellát hibának méri (angol 0/652): kis ág kell bele (1. döntés).
5. A KH beírása előtt a `eszkozok/karoli_kh_mek.py` bemenete a nyers HunKar-másolat legyen (2. döntés); a rövidített táblán a tesztjéből 4 bukik.
6. Napló, négy szám, tesztek, minőségőr, egy független Opus-kör, gyors kapu; utána KÉSZ a kapitánynak.

## Kapitányi döntések (local_46bec7a6, 2026-12-23), mindhárom a javaslat szerint

1. **`eszkozok/azonossag/naplo.py` írható**, csak a kiürített cella ágára, saját teszttel: a teszt bukjon, ha egy nem kiürítésre szánt cella üres.
2. **`eszkozok/karoli_kh_mek.py`:** a bemenete a HunKar-tábla nyers másolata legyen; előtte-utána mért sorszámmal, ítélet nem veszhet el.
3. **A tanú nélküli 145 LXX-szó és 104 LSJ-sor javítósora marad**, név szerint nyitottként; igazoltnak sehol ne számítson.

A két fájlt a kapitány veszi fel a KI23.3 írható körébe a tervtáblában. A beírást friss utód viszi, a KI23.9 és a #1450 beolvadása után; a kapitány indítja.

Marad az utódra: a `sornaplo.py` igazítása a `sajat_sornaplo` közös formájához, ha a #1450-ben megjelent (a `82cb975c0` fejben még nem volt).

## Név szerint nyitott

`lsj_zaras.tsv` (`allapot=nyitott`: 104), `lxx_kiserolap.tsv` az `lxx_irhato.tsv` sorai nélkül (145). A #1450 három bukó tesztje: `MERES.md` 8.
