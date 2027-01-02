#!/bin/bash
# F241-KU28.7 zárás: bash zaras.sh tart|kivesz   (tart: a 46 teszt-minta elleni javítás bent marad; kivesz: kikerül)
P=C:/Users/bases/.pardes/claude-tmp/claude/s/695466949547/scratchpad; S=$P/ku287; L=$S/zaras_logs; B=naplok/SZOTAR_ALAP/beiras
cd D:/Claude/Bible-Study/f241-ku28-7-beiras || exit 9
export PYTHONIOENCODING=utf-8
mkdir -p $L; EREDM=$L/eredmeny.txt; : > $EREDM
ki(){ echo "$(date +%H:%M) $*" | tee -a $EREDM; }
allj(){ ki "MEGÁLLT: $*"; exit 1; }
szam(){ echo $(($(wc -l < $1)-1)); }
case "$1" in
  tart)   KIZ=$B/kizar.tsv; VA=5082; VM=3705; VC=7503 ;;
  kivesz) KIZ=$S/kizar_kivesz.tsv; VA=5036; VM=3657; VC=7409 ;;
  *) echo "használat: bash zaras.sh tart|kivesz"; exit 2 ;;
esac
[ -z "$(git status --short)" ] || allj "a munkafa nem tiszta: $(git status --short | head -5)"

python eszkozok/szotar_alap/beiras/lista.py . $S/ki $KIZ > $L/lista.log 2>&1 || allj "lista.py hiba ($L/lista.log)"
[ "$(szam $S/ki/angol.tsv)/$(szam $S/ki/magyar.tsv)" = "$VA/$VM" ] || allj "lista: $(szam $S/ki/angol.tsv)/$(szam $S/ki/magyar.tsv), várt $VA/$VM"
cp $S/ki/eredmeny.tsv $S/ki/kihagyott.tsv $B/; [ "$KIZ" = "$B/kizar.tsv" ] || cp $KIZ $B/kizar.tsv
if [ -n "$(git status --short)" ]; then
  printf 'F241-KU28.7: a teszt-mintákkal ütköző javítások kivéve a listából\n\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\n' > $P/uz3.txt
  git add $B && git -c i18n.commitEncoding=UTF-8 commit -q -F $P/uz3.txt || allj "lista commit"
fi
ALAP=$(git rev-parse --short HEAD); ki "lista: angol $VA, magyar $VM; írás előtti commit $ALAP"

BEO="python -u eszkozok/beolvaszto/beolvaszt.py"
$BEO beolvaszt $S/ki/ossz.tsv --lanc sef_opus_bdb --elutasitott $B/elutasitott.tsv > $L/proba.log 2>&1
grep -q "^csere: $VC,.*elutasított: 1284" $L/proba.log || allj "próba eltér a várttól ($VC / 1284): $(head -1 $L/proba.log | cut -c1-200)"
ki "próba: csere $VC, elutasított 1284"
$BEO beolvaszt $S/ki/ossz.tsv --lanc sef_opus_bdb --elutasitott $B/elutasitott.tsv --ir > $L/iras.log 2>&1; k=$?
[ $k = 1 ] && grep -q "^csere: $VC,.*elutasított: 1284" $L/iras.log || allj "írás: kilépés $k ($L/iras.log)"
ki "írás: kész (kilépés 1 = elutasított sorok vannak)"

$BEO utomeres naplok/BEOLVASZTAS/sef_opus_bdb/naplo.tsv > $L/utomeres.log 2>&1 || allj "utómérés: $(grep HIBA $L/utomeres.log | head -2 | cut -c1-200)"
ki "utómérés: RENDBEN"
python eszkozok/bdb_jelolt/hu_illeszt.py --ts 2026-12-30 > $L/hu_illeszt.log 2>&1 || allj "hu_illeszt ($L/hu_illeszt.log)"
python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts 2026-12-30 > $L/vers_jelentes.log 2>&1 || allj "bdb_vers_jelentes"
python eszkozok/vers_szabaly_pont.py --ts 2026-12-30 > $L/vers_szabaly.log 2>&1 || allj "vers_szabaly_pont"
ki "származtatott: bdb_szakasz_hu, bdb_vers_jelentes, vers_szabaly_pont kész"
python eszkozok/ellenoriz.py > $L/ellenoriz.log 2>&1
grep -q '^RENDBEN: .*SÉRTÉS: 0 ' $L/ellenoriz.log || allj "ellenoriz.py: $(grep '^RENDBEN:' $L/ellenoriz.log) ($L/ellenoriz.log)"
ki "ellenoriz.py: $(grep '^RENDBEN:' $L/ellenoriz.log)"
python eszkozok/adatvedelem_tesztek.py > $L/adatvedelem.log 2>&1 || allj "adatvédelem: $(tail -1 $L/adatvedelem.log | cut -c1-200) ($L/adatvedelem.log)"
ki "adatvédelem: $(tail -1 $L/adatvedelem.log | cut -c1-150)"
python eszkozok/beolvaszto/teszt_beolvaszto.py > $L/teszt_beolvaszto.log 2>&1 || allj "teszt_beolvaszto ($L/teszt_beolvaszto.log)"
ki "teszt_beolvaszto: $(tail -1 $L/teszt_beolvaszto.log | cut -c1-150)"
python eszkozok/szotar_alap/beiras/osszevet.py . $ALAP $S/ki/angol.tsv $S/ki/magyar.tsv $B/elutasitott.tsv > $L/osszevet.log 2>&1 || allj "összevetés: $(grep HIBA $L/osszevet.log) ($L/osszevet.log)"
ki "független összevetés: $(grep -E '^(RENDBEN|HIBA)' $L/osszevet.log)"
# tájékoztató: ezek bukása nem állítja meg a zárást, döntést kér (JELENTES.md)
for t in eszkozok/bdb_jelolt/teszt_bont.py eszkozok/olvaso_szerver/teszt_bdb_vers_jelentes.py eszkozok/bdb_jelolt/teszt_hu_illeszt.py eszkozok/teszt_szotar_kisero.py; do
  n=$(basename $t .py); python $t > $L/$n.log 2>&1
  ki "$n: $(grep -E '^(OK|FAILED)' $L/$n.log | tail -1) $(grep -E '^(FAIL|ERROR):' $L/$n.log | awk '{print $2}' | tr '\n' ' ')"
done
python $S/kitolt.py . $EREDM > $L/kitolt.log 2>&1 || allj "jelentés kitöltése ($L/kitolt.log)"
ki "beírva: $(cat $L/kitolt.log); jelentés kitöltve, a beírt adat NINCS commitolva"
