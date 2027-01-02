#!/bin/bash
# szaraz_menet.sh <munkamappa>: a főpróba teljes száraz menete egyetlen hívással, eldobható klónon (F241-KI23.26).
#
#     nohup bash naplok/BEOLVASZTAS/foproba/szaraz_menet.sh ~/.pardes/f241_szaraz > /dev/null 2>&1 &
#
# A futólap-ág munkafájából indul (tiszta fa). A klón: <munkamappa>/klon, push-címe tiltva; napló: <munkamappa>/menet.log; állapot, mérési
# naplók, mentés: <munkamappa>/munka. Lépésenként egy hely a gép sorában. Az ítéletek helyén kimondott próbaérték áll (--probaitelet): a
# minták, a mért minőségőr-párok (munka/parok_uj.tsv) és az újraolvasott állítások egyike sem ítélet, és nem jóváhagyás; az éles ágra semmi
# nem megy át. Hibánál a menet megáll. A lezárt lépéseket ugyanaz a hívás átlépi; fázis közben megállt lépésnél előbb a klónon
# `foproba.py vissza --munka <munkamappa>/munka --proba`.
set -euo pipefail
[ $# = 1 ] || { echo "használat: szaraz_menet.sh <munkamappa>"; exit 2; }
GY=$(cd "$(dirname "$0")/../../.." && pwd); mkdir -p "$1"; M=$(cd "$1" && pwd); F=naplok/BEOLVASZTAS/foproba
export PATH="$HOME/Bible-Study/.venv/bin:$PATH" PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1
exec >> "$M/menet.log" 2>&1
if [ ! -d "$M/klon" ]; then
  [ -z "$(git -C "$GY" status --porcelain)" ] || { echo "HIBA: a munkafa nem tiszta"; exit 2; }
  # klón 1,5 GB, a lépés előtti fa 1,5 GB, és a `jel` lépés indulásakor 7 GB szabad hely kell
  [ "$(df --output=avail -BG "$M" | tail -1 | tr -dc 0-9)" -ge 9 ] || { echo "HIBA: 9 GB szabad hely kell"; df -h "$M"; exit 2; }
  python "$GY/$F/foproba.py" fejek --munka "$M/munka"
  git clone -q --shared --no-checkout "$(cd "$GY" && cd "$(git rev-parse --git-common-dir)" && pwd)" "$M/klon"
  git -C "$M/klon" remote set-url --push origin TILTVA
  git -C "$M/klon" config user.name "F241 szaraz menet"; git -C "$M/klon" config user.email szaraz@example.invalid
  git -C "$M/klon" checkout -q -b claude/f241-foproba-szaraz "$(git -C "$GY" rev-parse HEAD)"
fi
cd "$M/klon"
for l in elo a b c jel adatok ismert jeloles proza; do
  if [ -f "$M/munka/allapot.tsv" ] && awk -F'\t' -v l=$l '$1==l && $2=="zaras"{v=1} END{exit !v}' "$M/munka/allapot.tsv"; then continue; fi
  echo "##### $l $(date '+%F %T')"
  k=0; python eszkozok/gepsor.py futtat --nem-valt --fej-kotes-nelkul --leiras "F241 száraz menet: $l" -- \
    python $F/foproba.py lepes $l --munka "$M/munka" --proba --probaitelet || k=$?
  echo "##### $l VÉGE kód=$k $(date '+%F %T')"
  [ $k = 0 ] || exit $k
done
echo "##### A SZÁRAZ MENET KÉSZ; mért párok: $M/munka/parok_uj.tsv; mérések: $M/klon/$F/eredmeny"
