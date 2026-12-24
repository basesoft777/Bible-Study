#!/bin/bash
# ujrafuttat.sh — a KI23.7 minden listája egy paranccsal, a beadás sorrendjében:
#   KI23.5 (a bemenetben) → kivételek és H0423 → átváltás → jelek → visszajátszás-ellenőrzés.
# Használat: bash ujrafuttat.sh <próbamásolat (git): KI23.5 beírva + KI23.18 kódág> <üres munkamappa a repón kívül>
# A jeleket NEM írja be (a kódág javítás alatt): a listát, a mérést és a visszajátszást állítja elő.
# A bemenetet nem írja. A listák ebbe a mappába (bdb_jel/) íródnak. Kb. 60-70 perc, a munkamappa kb. 7 GB.
set -euo pipefail
BE=$(cd "$1" && pwd); mkdir -p "$2"; M=$(cd "$2" && pwd)
[ -z "$(ls -A "$M")" ] || { echo "HIBA: a munkamappa nem üres: $M"; exit 2; }
W=$(cd "$(dirname "$0")" && pwd)
export PARDES_TANU_BDB=${PARDES_TANU_BDB:-$HOME/tanu_archivum/pardes_tanu/bdb/api}
export PYTHONDONTWRITEBYTECODE=1
ment() { git -C "$1" add -A && { git -C "$1" diff --cached --quiet || git -C "$1" commit -q -m "F241-KI23.7: helyi proba - $2"; }; }
lep() { echo "=== $* ($(date +%T))"; }

lep 1. munkamasolat
cp -a "$BE" "$M/fa"; FA="$M/fa"; ment "$FA" "a bemenet allapota"
# a bemenetben a kivetelek meg nem lehetnek beirva (a csere-listak kulonben uresen irodnanak felul)
[ ! -f "$FA/naplok/BEOLVASZTAS/ki23_7/naplo.tsv" ] || { echo "HIBA: a bemenetben mar be vannak irva a KI23.7 kivetelei"; exit 2; }
lep 2. elavult B78-sorok, kodfolt, H6307 visszavonas
python "$W/elavult_b78.py" --gyoker "$FA" --ir; ment "$FA" "elavult B78-sorok"
# a H6307 visszavonasa a KI23.18 kodag hash-koveteset keri
grep -q HASH_VISSZA "$FA/eszkozok/beolvaszto/beolvaszt.py" || { echo "HIBA: a masolatban nincs a KI23.18 kodag"; exit 2; }
bash "$W/h6307.sh" "$FA" | tee "$M/h6307.log"; ment "$FA" "H6307 visszavonas"
git clone -q "$FA" "$M/visszajatszas"
git clone -q "$FA" "$M/eredeti"      # a KI23.7 elotti allapot (az X11 ezen is eldol)

lep 3. kivetelek es H0423
python "$W/h0423_csere.py" --gyoker "$FA" --mert-ir
python "$W/kivetel_csere.py" --gyoker "$FA"
NAPLOK=()
for par in "ki23_7 ki23_7_kivetelek.tsv" "ki23_7h h0423_szorend.tsv"; do
  set -- $par
  [ "$(wc -l < "$W/csere/$2")" -gt 1 ] || { echo "$2: ures, kimarad"; continue; }
  (cd "$FA" && python eszkozok/beolvaszto/beolvaszt.py beolvaszt "$W/csere/$2" --gyoker . --lanc "$1" --ir)
  NAPLOK+=("naplok/BEOLVASZTAS/$1/naplo.tsv")
done
TS=$(date +%F)
(cd "$FA" && python eszkozok/bdb_jelolt/hu_illeszt.py --ts "$TS" > "$M/hu_illeszt.log" \
  && python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts "$TS" > "$M/vj.log")
ment "$FA" "kivetelek"

lep 4. atvaltas
python "$W/atvaltas.py" --repo "$FA" --masolat "$M/atv" | tee "$M/atvaltas.log" | grep -E 'táblasor:|MÉRCE|biztos hiba: [0-9]+ →|próbasértés'
for p in atvaltas cimke teszt_gerinc olvaso_elrejt; do
  if git -C "$FA" apply -R --check "$W/folt/$p.patch" 2>/dev/null; then echo "folt $p: mar benne van"; continue; fi
  git -C "$FA" apply --whitespace=nowarn "$W/folt/$p.patch"; echo "folt $p: alkalmazva"
done
(cd "$FA" && python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts "$TS" > "$M/vj2.log")
ment "$FA" "atvaltas es foltok"

lep 5. jelek es vak meres
cd "$W"
python vak_ertek2.py | tail -12
[ -f vak/eredmeny_jel4.tsv ] || python vak_meres.py --ertekel
python jelek.py --gyoker "$FA" --eredeti "$M/eredeti"
python belso_fejek.py --gyoker "$FA"
python kivetelek.py --gyoker "$FA" > "$M/kivetelek.log"
python kieses.py --gyoker "$FA"
python vak_meres.py

lep 6. visszajatszas a sorrendben
python visszajatszas.py --allapot "$M/visszajatszas"

lep 7. utomeres
N=(naplok/BEOLVASZTAS/bdb_pr/naplo.tsv naplok/BEOLVASZTAS/bdb_igehely/naplo.tsv "${NAPLOK[@]}")
(cd "$FA" && python eszkozok/beolvaszto/beolvaszt.py utomeres "${N[@]}" --gyoker . | tail -4)
(cd "$FA" && python eszkozok/beolvaszto/beolvaszt.py utomeres "${N[@]}" --gyoker . --archivum-nelkul | tail -4)
(cd "$FA" && python eszkozok/beolvaszto/beolvaszt.py visszajatszas "${N[@]}" --gyoker . | tail -3)
lep KESZ
