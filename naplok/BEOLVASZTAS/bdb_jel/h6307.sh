#!/bin/bash
# h6307.sh <munkamásolat> — a H6307 sz3 hamis „[…]” jelének visszavonása a bdb_pr naplóban (KI23_5_dontesek.md): próba, beírás,
# utómérés a bdb_pr és a bdb_igehely naplóra. Ha a visszavonás már benne van, csak az utómérés fut.
set -euo pipefail
cd "$1"
export PARDES_TANU_BDB=${PARDES_TANU_BDB:-$HOME/tanu_archivum/pardes_tanu/bdb/api}
N=naplok/BEOLVASZTAS/bdb_pr/naplo.tsv; AZON=bdb_pr-28193
INDOK="H6307 sz3: hamis „[…]” jel, kiesés nem igazolt (kapitányi döntés, 2026-12-24, KI23_5_dontesek.md); a fordítássor hash-e követi a szakaszt"
if awk -F'\t' -v a=$AZON '$3=="visszavonas" && $NF==a{f=1} END{exit !f}' "$N"; then
  echo "a visszavonas mar benne van (az utomeres a vegen fut)"; exit 0
else
  echo "--- proba"; python eszkozok/beolvaszto/beolvaszt.py visszavon "$N" $AZON --indok "$INDOK" --gyoker .
  echo "--- beiras"; python eszkozok/beolvaszto/beolvaszt.py visszavon "$N" $AZON --indok "$INDOK" --gyoker . --ir
fi
# az ujrafuttat.sh a vegen minden naplot egyutt mer
[ -z "${H6307_UTOMERES_NELKUL:-}" ] || exit 0
L=("$N"); [ -f naplok/BEOLVASZTAS/bdb_igehely/naplo.tsv ] && L+=(naplok/BEOLVASZTAS/bdb_igehely/naplo.tsv)
echo "--- utomeres"; python eszkozok/beolvaszto/beolvaszt.py utomeres "${L[@]}" --gyoker . | tail -5
echo "--- utomeres --archivum-nelkul"; python eszkozok/beolvaszto/beolvaszt.py utomeres "${L[@]}" --gyoker . --archivum-nelkul | tail -5
