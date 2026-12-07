# F270 — átadó az új gazdának (241 Z20, 2. kör; a ⛔ részmérés-pontnál)

*Átadó: a tervező gazda (claude-opus-5-5, VPS), 2026-12-06. Ok: a szerkesztő döntése (az integrátoron át, local_f2ada1df): „Igen, ott cserélj” — a részmérés-pontnál teljes átadó, és új gazda indul tömörítés nélkül. Ág: `claude/f270-hibafajta2`, pusholva. A brief fejléce: `allapot: megallt`.*

**A szerkesztő szava:** „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” / „Mehet a Z20 a gazdának” (2026-12-06, chat az integrátoron át).

## Hol tart

- **Kész:** az 1. szakasz (7 fajta, 13 S1-hely, mind eltűnt), a K4-mérés (javítás nélkül, sorolva), a K5 (c4d86b13), a K6 (a „JSir” a lapon, táblából). A mérés, a Z21 és a technikai döntések: `naplok/F270_jelentes.md`.
- **Vár:** `naplok/F270_kerdes.md` — F241-K7 (a 2. szakasz útja: mondatfajtánként vagy tábla) és F241-K8 (a javított lapszöveg jóváhagyása, benne egy nullaelemes mondat szövegére vonatkozó döntés). A válasz a main-en, `naplok/F241_IRANYITAS.md` „Nyitott kérdések”. **Amíg nincs válasz, nem lépsz tovább** (brief 7–9.).
- **Nem futott még (a zárás lépései, brief 10.):** a visszaesés-kapu a javított lapon; a teljes lapgen-tesztsor (a gép sorában, kizárólagosan, csak a PR előtt egyszer); `push_elott.py` (teljes, a PR előtt); PR. A köztes pushok előtt a `push_elott.py --gyors` elég.

## Indulás (új gazda)

1. Modell-ellenőrzés (`CLAUDE.md`): a brief `modell: opus`.
2. `git fetch origin && git show origin/main:naplok/F241_IRANYITAS.md` — a K7/K8 állapota; utána a brief (`F270_HIBAFAJTA2_BRIEF.md`), ez az átadó és a jelentés.
3. `git checkout claude/f270-hibafajta2 && git pull` (a VPS-en ez a munkakönyvtár: `/home/biblialex/Bible-Study`).
4. A K8 válasza szerint: ha a nullaelemes mondatra új sablonsor kell (`s4.p14.kov.rejtettel.nulla`), az a `adat/lapgen_sablonok.tsv`-be és a `megjelenites/md/szotari_karoli.py`-ba kerül, a meglévő `s4.p14.kov*` választó mellé, teszttel (egy-, több-, nullaelemes).
5. A K7 válasza szerint a 2. szakasz (a brief „Benne van — 2. szakasz”), ugyanazzal a menettel (brief 5–6., 8.).

## Ami a kódban történt (F270.3–F270.11)

| commit | mit |
|---|---|
| F270.3 | HF07: `szocikkek._Forrasok.szo_versei(strong)` — több verses sornál csak a szó TAHOT szerinti versei (adathiánynál a sor minden verse); a `_kartyak` ezt használja |
| F270.4 | HF13/14/32/33: `lxx._szavankent(f)` külön `_Szamito`-n, `vers_itelet(sajat=True)`; `Osszevetes.szo_versek`; az új `_kapu_szavankent` és a GK-04 (`egyezes_kapu(mondatok, szamlalo, szo_versek, motivum)`) |
| F270.5 | B80 a `adat/lapgen_bemenetek.tsv`-ben (a brief határán túl, jelölve) |
| F270.6 | K6: `konyvek.b80_karoli_konyvalak`, `Konyvek.lap_igehely`/`adat_kod`, `kanoni_kulcs`, `forrasalak_igehely`; `elofordulas.Karoli._kod`; fordítás a `kizart._lathato_hely`-ben és a `vizsgalat` `d13` listáiban |
| F270.7 | HF11: `szotari_karoli.hamis` — saját szövetség (`_szovetseg_egyezik`), „másik szó” = a motívum minden szava a kiváltó kombinációk tagjai nélkül; a hamis lista igehelye `lap_igehely` |
| F270.8 | HF12: `kartya.bdb_pontok(kut_versek=…)` — a `TOBB_TOKEN` szabály a kártyán; a `kartya_lap.bdb_kartya` és a `szocikkek._kartyak` adja |
| F270.9 | `hibafajta.py` 12–15. fajta: `NEM_ALLO_SZO`, `SZO_VERSSZAM`, `HAMIS_MASIK`, `PONT_HOZZARENDELES`; a `talalatok(..., szo_all=, versek=)`; `lapgen_gyors_proba.szo_be()`; `tesztek/teszt_f270.py` |
| F270.10 | a teljes lapgen-tesztsor öt bukásának javítása (GK-01, GK-07, GK-08a, szópár-teszt, HAMART hamis 2310 → 2066) |
| F270.11 | a gazda két javítása: HF32 (`tarsak`: a csak szócsaládon át illeszkedő görög szó nem a szóé, ha másik sorszó közvetlen megfelelője) és a `sajat` név felülírása a `vers_itelet`-ben |

## Csapdák, amelyekbe ebben a körben belefutottam

- **A gyors próba** `--osszevet` a `lexikon/` szülőkönyvtárát kéri (`~/.pardes/f270/alap`, nem `…/alap/lexikon`). Egy futás kb. 110 mp, csak a gép sorában: `python eszkozok/gepsor.py futtat --kizarolagos --leiras "…" -- python eszkozok/lapgen_gyors_proba.py --kimenet DIR --tsv FILE [--osszevet ALAPDIR]`; a `--csak-kapu` meglévő lapon kb. 3 mp.
- **A nyom hívás-azonosítói** (`h1234`) nézetenként újraindulnak: a nyomfájlt a `nezet` oszloppal szűrd.
- **Az alágens commit-üzenete** egyszer egy korábbi kör üzenetét másolta (F269.1); push előtt `git log` és `git show --stat` minden alágens-commitra.
- **A `vers_itelet` régi kódja** a paraméternévvel ütköző helyi nevet használt; új paraméternél nézd meg, nincs-e ugyanilyen nevű helyi változó a függvényben.
- **A szócsaládos egyezés:** a „SECE-megfelelő vagy szócsaládja” túl tág (a sém → καλέω → ἐπικαλέω), a „csak közvetlen” túl szűk (az árar ἐπικατάρατος-a családon át illeszkedik). A végleges szabály a `tarsak`-os; a HF38 (`s4.p7.csalad`, sém → καλέω) ugyanerre a SECE-adatra megy vissza.
- **A visszaesés-kapu** HAMART VISSZHANG BUKÁS (0 → 1) a main lapján is áll; nem a te köröd okozta (K7 4. pont).
- **Push előtti kapu:** a `--reszleges` ismeretlen útvonalnál (az 1. körben a `naplok/` jelentés és a brief fejléce) teljes kaput indít (kb. 27 perc); a brief szerint ezt nem futtatod le, hanem megnevezed az útvonalat.
- **A SendMessage a VPS-ről nem jut át:** a kérdés az ágra kerül (pusholva) és a záró üzenet első mondatába.

## A maradék 12 S1-fajta (a 2. szakasz bemenete)

A Z19 helyei (`naplok/F267_hibafajtak.tsv`; T = TEREMT, H = HAMART, I = ISTENTISZT) és a gyökér-sejtés (nem mért):

| fajta | kulcs | hely | sejtés |
|---|---|---|---|
| HF26 | `s4.p13.lelet` | I:1031 | a 4.10 magyar szavai közé nem a motívumszó fordításai is beszámítanak (ott, ti, ő, Ábrám, Baál …) |
| HF28 | `s4.p14.rejtett.sor` | I:1059 | a szópár kulcsszavai közül a „név” is áll a versben; a rejtett-szabály a kombináció kulcsszavait nem egyben nézi |
| HF29 | `s4.p2.helyein` | H:1459 | az 5. szakasz `_kulcsszo_tokenek`-helyettesítése (B gyökér) az árar-hoz rendeli az 1Móz 3:17-et és 5:29-et; a kártya (helyesen) nem |
| HF30 | `s4.p2.jel.mark` | I:827 | a BDB sajtóhibás helye (26:35) kapja a motívumhely-jelölést a 26:25 helyett |
| HF31 | `s4.p2.olv.sor.csak_alak.ures` | I:535 | a Thayer 2. jelentése valódi jelentés, a „csak alakot közöl” ág tévesen fut |
| HF35–HF37 | `s4.p6.tars.elem` | T:827, H:1891, H:1903 | tulajdonnévi homográf a társlistán (πόντος → Pontus, καρπός → Karposz, στάχυς → Sztakhüsz); a `lxx_be.koznev_tulajdonnevre` mintája a társlistára nem fut |
| HF38 | `s4.p7.csalad` | I:894 | a sém SECE-megfelelője a καλέω (HF32 gyökere) |
| HF39 | `s4.p7.zaro.tobbi` | H:1193 | a „többi görög szó” állítás nem látja a 4.5 kapcsolatait |
| HF40 | `s4.p8.eredet.bdb_gyok.nincs` | I:987 | a „nincs adat” ág fut, holott a BDB „a √ ismeretlen”-t mond |
| HF41 | `s4.p8.rokon.megj.iras` | I:979 | a rokon nyelvi írás-megjegyzés ellentmond a 4.2 arab alakjának |

Plusz a K4 (HF-K4) és a HF-F270b, ha a K7 válasza beveszi őket.
