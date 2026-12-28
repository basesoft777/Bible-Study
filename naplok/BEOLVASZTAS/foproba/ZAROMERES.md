# Zárómérés (F241-KI23.26, 4. lépés; D115, D116)

Minden mérés **egyszer** fut, a főpróba-ág végső fején, miután mind a nyolc beírás lezárult. A `VEG` rögzítése után csak mérési fájl változhat: az 5. pont lapjai után minden más fájl a `foproba.py olvaso` módot megállítja. Itt csak a parancs és az összevetés áll; ebből semmi nem futott le. Ami bukik, arra egy javítás jut; a második megállásnál a szerkesztő dönt.

```
FA=~/wt-f241-foproba                       # a főpróba munkafája a VPS-en, tiszta, a végső fejen
KI=~/.pardes/f241_foproba_zaro; mkdir -p $KI
PY=~/Bible-Study/.venv/bin/python; SOR="$PY eszkozok/gepsor.py futtat"
export PARDES_TANU_BDB=~/tanu_archivum/pardes_tanu/bdb/api
VEG=$(git -C $FA rev-parse HEAD)
git -C $FA worktree add --detach $KI/indulo 99f624faf      # az induló állapot fája (1,5 GB)
```

## 1. Mi futhat egymás mellett

A gépsor három helyet ad; két **kizárólagos** futás egymás után megy, akkor is, ha egyszerre indul.

| # | Mérés | Gépsor | Mellette futhat | Mért idő (honnan) |
|---|---|---|---|---|
| 2 | olvasó-adatbázis újraépítése | rendes; a 3–5. előtt kész legyen | – | nincs mérve |
| 3 | teljes kapu, benne a lapgen-tesztsor | **kizárólagos** | 6–8 | 3858 mp, ebből lapgen-tesztsor 2127 (gyűjtőág, 12-26) |
| 4 | bukónévsor, induló és végállapot | **kizárólagos**, kettő | 6–8 | 128 fájlra 5615 és 6042 mp (jel-szál, 12-26); a teljes, 271 fájlos kör nincs mérve |
| 5 | lapgenerálás, induló és végállapot | **kizárólagos**, kettő | 6–8 | két lap 106 mp; a mind a kilenc motívum nincs mérve |
| 6 | eltéréslisták | sor nélkül | bármi | másodpercek (próbalap) |
| 7 | E51-számlálók, E56-hibaszám, PROZA-TENY kézzel | rendes; az 5. után | 3, 4 | nincs mérve |
| 8 | visszavonási próba | rendes | 3–5 | a két visszavonás 25 mp (az A után); minden napló utómérése l. a futólap `jeloles` sorát |
| 9 | a vak minták összesítése | sor nélkül | bármi | – |

**Rend (a szerkesztő, 2026-12-27: „Mehet mind”):** 2 → 5b (a végleges lapok) → a 7. pontból az E56 mérése és kapuja → a mérési commit után `foproba.py olvaso` (10. pont 3.), és **az olvasás azonnal indul**. Az olvasás közben fut a 3. (teljes kapu), a 4b (névsor, végállapot), az E51-számlálók, a 8. és a 9. Az induló állapot névsorát (4a) az éjjeli lánc méri ugyanebbe a mappába (`~/.pardes/f241_foproba_zaro`); nem ismétlődik. Végül a 7. mérési commitja után csak a gyors E2–E39 (10. pont), nem újabb teljes kapu.

## 2. Olvasó-adatbázis
A mai `~/pardes/pardes.db` 12-14-i, a séma azóta változott; nélküle az olvasó tesztjei régi adaton futnak. A főpróbáé külön fájl, a közöset nem írja felül:

```
cd $FA && $SOR --leiras "F241 zaromeres: adatbazis es sema" -- $PY naplok/BEOLVASZTAS/foproba/foproba.py sema --munka <MUNKA> --db $KI/pardes_veg.db
export PARDES_DB=$KI/pardes_veg.db
$PY eszkozok/db_friss_or.py; echo kod=$?
```
A `sema` mód a két generált sémafájlt is commitolja; a `VEG` ezért utána rögzítendő. Az induló állapot adatbázisa ugyanígy, `$KI/indulo` fájából, `$KI/pardes_indulo.db` névvel.

## 3. Teljes kapu
```
cd $FA && $SOR --kizarolagos --leiras "F241 zaromeres: teljes kapu" -- $PY eszkozok/push_elott.py --teljes --alap origin/claude/f241-egyadat-gyujto > $KI/kapu.log 2>&1; echo kod=$? >> $KI/kapu.log
grep -E '^(HIBA|RENDBEN)' $KI/kapu.log | sort > $KI/kapu_veg.txt
grep -E '^(HIBA|RENDBEN)' ~/kapu_gyujto_main.log | sort > $KI/kapu_indulo.txt      # az induló kapu megvan, nem ismétlődik
```
**Kész, ha** nincs olyan HIBA-lépés, amely az induló naplóban RENDBEN volt. Az induló négy bukás: E2–E39; `adatvedelem_tesztek.py` (a tanúval újrafuttatva 8 lépés, 0 bukott); E18; F251 (1298 tesztből 1 új bukás). A lapgen-tesztsor bukását a `lapgen_teszt_kapu.py` névvel adja.

## 4. A bukó tesztek névsora: egyszer, két állapoton (D115 6. pont; **előbb nem futtatható**)
```
cd $FA
PARDES_DB=$KI/pardes_indulo.db $SOR --kizarolagos --leiras "F241 zaromeres: nevsor, indulo"    -- $PY naplok/BEOLVASZTAS/foproba/nevsor.py mer --gyoker $KI/indulo --ki $KI/nevsor_indulo.tsv
PARDES_DB=$KI/pardes_veg.db    $SOR --kizarolagos --leiras "F241 zaromeres: nevsor, vegallapot" -- $PY naplok/BEOLVASZTAS/foproba/nevsor.py mer --gyoker $FA        --ki $KI/nevsor_veg.tsv
$PY naplok/BEOLVASZTAS/foproba/nevsor.py osszevet $KI/nevsor_indulo.tsv $KI/nevsor_veg.tsv --ki $KI/nevsor_kulonbseg.tsv; echo kod=$?
```
- Az induló fa maga a `99f624faf`; a mérőszkript a végállapot fájából fut, de minden tesztet a mért fa saját kódjával hív. Megszakadt futás ugyanazzal a paranccsal folytatódik; a kész tesztfájl nem fut újra.
- **Kész, ha** `uj_bukas: 0`, `eltunt_fajl` csak a `teszt_thayer_normalizalo.py` (a B 01. foltja archiválja), és `nem_azonosithato: 0`. Ha az utóbbi nem 0, az adott fájl kimenetét kézzel kell összevetni; darabszám nem elég.
- **Várt, nem új bukás:** a 12 elavult várt érték (jel-szál 6. pontja) csak akkor, ha a tesztfoltja nincs a foltsor-ágon; `teszt_bdb_zaras.py` sor–kapu bukásai (214 + 52, a kapu a javított magyart a javítatlan nyers forráshoz méri) `mas_hibasor`-ként; `teszt_elszamolas.py` a besorolatlan új listafájlok miatt. Mindet név szerint kell a különbségből kiolvasni.

## 5. Lapok
```
cd $KI/indulo && $SOR --kizarolagos --leiras "F241 zaromeres: lapok, indulo" -- $PY eszkozok/lap_hibaszam.py --generalj --elonezet-gyoker $KI/lap_indulo
cd $FA        && $SOR --kizarolagos --leiras "F241 zaromeres: lapok, veg"    -- $PY eszkozok/lap_hibaszam.py --generalj --elonezet-gyoker $KI/lap_veg
cat $KI/lap_veg/FEJ; cat $KI/lap_veg/NEM_GENERALHATO.tsv
```
Egy generálás adja a négy lapot (HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001) és az E56 bemenetét is; ugyanezt a lapot olvassák az olvasók. **Kész, ha** a `FEJ` a `VEG`, és a négy lap nem áll a `NEM_GENERALHATO.tsv`-ben. Az induló lapok azért kellenek, mert a mainen álló laphoz mért eltérés ezres nagyságú (próbalapon 2334 és 1398 hely), a beírások hatása ebből nem látszik.

## 6. Eltéréslisták
Az összevető a VPS-en áll (`~/probalap/osszevet.py`), a repóban nincs.
```
mkdir -p $KI/elteres $KI/lap_main
for L in HAMART-001 ISTENTISZT-001 TEREMT-001 ANTROP-001; do
  git -C $FA show origin/main:lexikon/${L}_TUDOMANYOS.md > $KI/lap_main/$L.md
  $PY ~/probalap/osszevet.py $KI/lap_indulo/lexikon/${L}_TUDOMANYOS.md $KI/lap_veg/lexikon/${L}_TUDOMANYOS.md $KI/elteres/${L}_elteres_indulo.md indulo
  $PY ~/probalap/osszevet.py $KI/lap_main/$L.md $KI/lap_veg/lexikon/${L}_TUDOMANYOS.md $KI/elteres/${L}_elteres_main.md main
done
```
A TEREMT-001 és az ANTROP-001 `_elteres_indulo.md` listáját egy friss Opus végignézi: a romlásból csak a hamis vagy félrevezető szöveg megy a szerkesztő elé, a többi a saját cikktervükbe (D113, D115). Név szerint: H7307, H2416 (Préd 5:17, 5:19).

## 7. Számlálók
**E56, a lapszintű hibaszám** (a 14 ok a két kiadandó lapon; legutóbb 35 és 25, 12-22-én):
```
cd $FA && $PY eszkozok/lap_hibaszam.py --meres --elonezet-gyoker $KI/lap_veg --fej HEAD
$PY eszkozok/lap_hibaszam.py --alap-ujramer --alap <az akkori origin/main feje> --alap-elonezet-gyoker <a main lapjainak mappája>
$PY eszkozok/lap_hibaszam.py --kapu --alap <ugyanaz a main-fej> --elonezet-gyoker $KI/lap_veg; echo kod=$?
```
Az F3 alapja a main, nem a gyűjtőág, mert a `kitol` kapuja is a mainhez mér (kapitányi döntés, 2026-12-28). A mérő a mainhez képest változott, ezért az `--alap-ujramer` kötelező, a main feje lapjaival: csak akkor fut, ha e lapok sha256-ja az alap tábláéval egyezik; ha nem, a két állapot számát kézzel, ugyanazzal a mérővel kell egymás mellé tenni (`--meres` az induló fán, a tábla commitja nélkül). Ami a két lapon marad, névvel a kivételjavaslatba megy (D115 4.); az F6 („egy diffben a mérő és a lapbemenet”) a mainhez mérve értendő; a végpróba diffjén nem jelzett, az alap-újramérés commitja után újra nézendő.

**E51, a számlálók:**
```
cd $FA && $SOR --leiras "F241 zaromeres: szamlalok" -- $PY eszkozok/szamlalo_pontossag.py --futtat > $KI/szamlalok.log 2>&1
$PY eszkozok/szamlalo_pontossag.py --allapot
```
- Újra kell mérni, mert a beírás változtatja (B-szál 8/b, D114): `THAYER-FORRAS-OCR`, `THAYER-NEVALAK-ANGOL`, `THAYER-SZORA`, `THAYER-IDEZOJEL-ANGOL`, `THAYER-TSV-SZOVEGVESZTES`; továbbá minden ok, amelynél a `--futtat` a tárolttól eltérő számot ad. Okonként a `szamlalo-ellenor` ír mérőtáblát, utána `--meres … --sor <OK>`.
- Új ok: `LSJ-PERSEUS-ATIRAS` (276 → 255, `nyitott`): a `hibaokok.tsv`-sorát a `b` lépés írja, mérőtáblája még nincs. A `szamlalo-ellenor` mintát mér a `lsj_atiras/utana.tsv` előítéletétől függetlenül (ott 181 valódi, 74 álpozitív), utána `--sor`.
- Új sor: `BDB-HAMIS-SZAKASZ`. A jelölés `hibaokok_sor.tsv`-je régi számot hordoz (708 / 582); a beírandó érték a mért: jel 710, név szerint nyitott 807 (a jelölés lépésének kimenete adja). Az `adat/SEMA.md` „a beírásig az oszlop hiányzik” mondata nem itt javul, hanem a `jeloles` lépésben (`utofolt/jeloles_sema_folytatas.patch`): a lapgenerálás után írva az `olvaso` mód a lapokat elavultnak venné.

**A PROZA-TENY 0-ja nem bizonyíték.** A számláló mintája „`<N>, illetve <M> vers`” alakot keres; az elfogadott mondat „571, illetve 71 **olyan** vers”, erre vak (3. ellenőr, K2). Két út:

| Út | Mit kér | Ítélet |
|---|---|---|
| kézi sorkeresés a kész lapon | az alábbi két sor | **ezt javaslom** |
| a minta bővítése („olyan” elhagyható, két helyen, két tesztesettel) | a mérő kódja változik: E51-hez friss mérőtábla, E56-hoz az alap újramérése, és F6-ot ad, mert a mérő és a lapbemenet egy PR-ba kerül | a kiadás utánra |

```
grep -c '571, illetve 71 olyan vers szerepel, amelyben csak ezek állnak' $KI/lap_veg/lexikon/HAMART-001_TUDOMANYOS.md      # várt: 1
grep -nE '(^|[^0-9.,])573([^0-9]|$)' $KI/lap_veg/lexikon/HAMART-001_TUDOMANYOS.md                                        # várt: 0 olyan sor, amely versszámot mond
grep -c 'Úr nevét hívó 1Kir 18:24' $KI/lap_veg/lexikon/ISTENTISZT-001_TUDOMANYOS.md                                      # várt: 0
```
A második keresés más 573-at is hozhat (pl. találatszámot); minden sorát el kell olvasni. A 571 és a 71 igazolása: `naplok/KI16_8_ELOKESZITES/meres.py`.

## 8. Visszavonási próba (eldobható klónon)
Azt méri, hogy egy A-sor a rá következő hét beírás után is visszavonható, és semmi más nem mozdul.
```
git clone -q --shared $FA $KI/vissza && cd $KI/vissza && git remote set-url --push origin TILTVA
for AZON in lxx-00001 lsj-00001; do L=${AZON%%-*}
  $PY eszkozok/beolvaszto/beolvaszt.py visszavon naplok/BEOLVASZTAS/$L/naplo.tsv $AZON --indok "F241: visszavonasi proba"          # próba
  $PY eszkozok/beolvaszto/beolvaszt.py visszavon naplok/BEOLVASZTAS/$L/naplo.tsv $AZON --indok "F241: visszavonasi proba" --ir
done
git diff --stat                                                    # pontosan 2 napló és 2 tábla
ls -d naplok/BEOLVASZTAS/*/naplo.tsv | xargs -P 4 -I{} sh -c "$PY eszkozok/beolvaszto/beolvaszt.py utomeres {} > $KI/vissza_\$(echo {} | tr / _).log 2>&1; echo \$? {}"
rm -rf $KI/vissza
```
**Kész, ha** mindkét visszavonás elutasítás nélkül fut, a `git diff` csak a két naplót és a két táblát (`konkordancia/Macula_heber_Birak.tsv`, `konkordancia/LSJ_teljes.tsv`) érinti, és minden napló utómérése RENDBEN. Az LSJ-sornál a `adat/lsj_forras_javitas.tsv` `modul_hash`-ét is vissza kellene állítani (A-szál, `A_SZAL_PROBA.md`): a `lsj_forras_javit.py --ellenoriz` ezért itt a G0111-re hibát ad; ez a próbában várt.

**Kipróbálva** az A lépés után, eldobható klónon (2026-12-26): mindkét visszavonás 0 elutasított, 17 és 8 mp; pontosan a fenti négy fájl változott; a két napló utómérése RENDBEN. A többi hét beírás utáni állapoton ez még nem futott.

## 9. Vak minta láncanként
A minták a beírás lépéseiben készülnek és kapnak ítéletet, mert a minőségőr ítélet nélkül nem rögzít új alapot (`MINOSEGOR.md` 3. pont). Itt csak az összesítés fut:
```
cd $FA && for f in naplok/MINOSEG_meres/vak_*.tsv; do awk -F'\t' -v f=$(basename $f) 'NR==1{for(i=1;i<=NF;i++)h[$i]=i;next}{n++;c[$h["itelet"]]++;t[$h["itelo"]]=1}END{printf "%s: %d sor, jo %d, hiba %d, itelo:",f,n,c["jo"],c["hiba"];for(x in t)printf " %s",x;print ""}' $f; done
```
**Kész, ha** a főpróba láncainál (a `lancok.tsv` `minta` oszlopa) minden sor megítélt, a `hiba` 0, és az ítélő nem az író. A `sece` és a `versszam` mintája a korábbi láncoké.

## 10. Lezárás
1. A mérési fájlok (`adat/lap_hibaszam.tsv`, `adat/szamlalo_meresek.tsv`, `adat/hibaokok.tsv`, a mérőtáblák, `naplok/KI16_meres/lapmeres/`) egy commitban.
2. `$PY eszkozok/push_elott.py --lepes E2-E39 --alap origin/claude/f241-egyadat-gyujto`: csak ez fut újra; a teljes kapu nem.
3. `foproba.py olvaso --munka <MUNKA> --lapok $KI/lap_veg`: ha 0-s kódú, az olvasás indítható (`OLVASAS.md`).
4. `foproba.py kitol --munka <MUNKA> --pr-cim "<a PR címe>"`: a lánc egyetlen pushja, a mainhez mért teljes kapu után; piros kapunál nem tol ki.
5. `git -C $FA worktree remove --force $KI/indulo`; a `$KI/lap_*` a leletlista lezárásáig marad.

**Becsült gépidő, csak mért alapból:** a teljes kapu 64 perc; a névsorból a 128 fájlos rész két állapoton 194 perc (a teljes kör ennél hosszabb, nincs mérve); a két kiadandó lap 2 × 106 mp. A többi tételre nincs mért alap, ezért összeget nem adok.

*Proveniencia: scope=a zárómérés parancsai | forras=az eszközök kapcsolói a 99f624faf-on; ~/.pardes/gepsor_naplo.tsv; ~/kapu_gyujto_main.log; a szálak jelentései | ts=2026-12-26*
