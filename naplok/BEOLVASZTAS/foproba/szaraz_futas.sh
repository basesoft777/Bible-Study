#!/bin/bash
# szaraz_futas.sh <klón> <munkamappa> <lépés>: a főpróba lépéssora egy ELDOBHATÓ klónon (F241-KI23.26, száraz előkészítés).
#
# A lépések sorrendje: a  b  c  jel1  jel2  jel3  jel4  okok  jeloles. Lépésenként: a kódcommit(ok) átvétele (`cherry-pick`, a
# KODSOR.tsv szerint), a lista beírása, az adatfolt, a származtatott táblák, helyi commit. Elutasított sor, nem illő folt vagy
# nem nulla kilépési kód megállít; a klón a hiba helyén marad.
# Az adatrészeket (adat/*.tsv, naplótáblák, jegyzék) az eredeti foltokból a felrak.py illeszti az aktuális fára; kész adatfolt nincs
# eltéve, mert a B jegyzéksora az alap-commit hash-ét hordozza. Az illesztett különbség olvasásra: <munkamappa>/adatfolt/.
# A klón `origin` push-címe legyen tiltva. Nehéz futás: a gépsoron át (eszkozok/gepsor.py futtat).
set -euo pipefail
FA=$(cd "$1" && pwd); mkdir -p "$2"; M=$(cd "$2" && pwd); LEPES=$3
ITT=$(cd "$(dirname "$0")" && pwd)
export PARDES_TANU_BDB=${PARDES_TANU_BDB:-$HOME/tanu_archivum/pardes_tanu/bdb/api} PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8
TS=${TS:-2026-12-26}
[ "$(git -C "$FA" remote get-url --push origin)" = TILTVA ] || { echo "HIBA: a klón push-címe nincs tiltva"; exit 2; }
cd "$FA"
B=naplok/BEOLVASZTAS; BEOLV=eszkozok/beolvaszto/beolvaszt.py
mkdir -p "$M/naplo" "$M/adatfolt"
lep() { echo "=== $* $(date +%T)"; }
ment() { git add -A && { git diff --cached --quiet || git commit -q -m "F241-KI23.26: helyi proba - $1"; }; }
kod() { # <szakasz>: a KODSOR.tsv e szakaszának commitjai, sorban
  local s c
  while IFS=$'\t' read -r s c _; do
    [ "$s" = "$1" ] || continue
    git cherry-pick --allow-empty "$c" > "$M/naplo/pick_$c.log" 2>&1 || { tail -5 "$M/naplo/pick_$c.log"; echo "HIBA: a $c nem megy fel"; exit 4; }
    echo "kod $1: $c"
  done < "$ITT/KODSOR.tsv"
}
adat() { # <név> <folt>...: az eredeti foltok adatrésze
  local nev=$1; shift
  git add -A; [ -z "$(git diff --cached --name-only)" ] || git commit -q -m "F241-KI23.26: helyi proba - az adatfolt elott: $nev"
  python "$ITT/felrak.py" . adat "$M/adatfolt.tsv" "$@" || { echo "HIBA: adatfolt: $nev"; exit 4; }
  git add -A; git diff --cached --binary > "$M/adatfolt/$nev.patch"
  echo "adatfolt $nev"
}
beir() { # <csere-fájl> <lánc> [kapcsolók]
  local f=$1 l=$2; shift 2
  python $BEOLV beolvaszt "$f" --gyoker . --lanc "$l" --elutasitott "$M/elutasitott_$l.tsv" "$@" --ir > "$M/naplo/beolvaszt_$l.log" 2>&1 \
    || { tail -20 "$M/naplo/beolvaszt_$l.log"; exit 4; }
  grep -E 'csere: ' "$M/naplo/beolvaszt_$l.log" | tail -1
  [ ! -s "$M/elutasitott_$l.tsv" ] || { echo "HIBA: $l: elutasitott sor"; exit 4; }
}
hu() { python eszkozok/bdb_jelolt/hu_illeszt.py --ts "$TS" > "$M/naplo/hu_$1.log" 2>&1 || { tail -5 "$M/naplo/hu_$1.log"; exit 4; }; }
vj() { python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts "$TS" > "$M/naplo/vj_$1.log" 2>&1 || { tail -5 "$M/naplo/vj_$1.log"; exit 4; }; }

lep "$LEPES"
case $LEPES in
a)
  kod a
  python $B/tobbi/proba_beiras.py --gyoker . --foltok-fent --ir > "$M/naplo/a.log" 2>&1 || { tail -20 "$M/naplo/a.log"; exit 4; }
  tail -1 "$M/naplo/a.log"; ment "A lista";;
b)
  kod b_elott
  A=$(git rev-parse HEAD); echo "$A" > "$M/b_alap"
  python $B/thayer/jegyzeksor.py --alap "$A" --ir > "$M/naplo/b_jegyzek.log"
  beir $B/thayer/irhato_csereterv.tsv thayer --alap "$A"; ment "B lista"
  kod b_utan
  adat b $B/thayer/folt/[01]*.patch
  python eszkozok/lapgen_terkep.py --ir > /dev/null; hu b; ment "B adatfolt";;
c)
  kod c
  adat c1_tilto $B/bdb_igehely/folt/tilto_lekerult.patch; ment "C tiltolista"
  beir $B/bdb_igehely/csere/ki23_5.tsv bdb_igehely; hu c; ment "C lista"
  adat c2_javitosor $B/bdb_igehely/folt/szotar_hu_javitas.patch $B/bdb_igehely/folt/tesztek_varthato.patch
  vj c; ment "C adatfolt";;
jel1)
  kod jel1
  T=(adat/bdb_szakaszok.tsv adat/bdb_szakasz_hu.tsv adat/forditasok.tsv konkordancia/Karoli_versmegfeleltetes.tsv)
  sha256sum "${T[@]}" > "$M/jel1.sha256"; vj jel1; sha256sum -c --quiet "$M/jel1.sha256"; ment "atvaltas (D80)"
  kod jel2
  adat jel2_cimke $B/bdb_jel/folt/cimke.patch; vj jel2; ment "cimke, olvaso_elrejt";;
jel2)
  python $B/bdb_jel/elavult_b78.py --gyoker . --ir | tail -2; ment "elavult B78"
  H6307_UTOMERES_NELKUL=1 bash $B/bdb_jel/h6307.sh "$FA" > "$M/naplo/h6307.log" 2>&1 || { tail -5 "$M/naplo/h6307.log"; exit 4; }
  ment "H6307"; hu h6307; vj h6307; ment "H6307 tablak"
  tail -n +2 $B/bdb_jel/csere/h0423_mert_szorend_sorok.tsv >> $B/bdb_igehely/mert_szorend.tsv
  beir $B/bdb_jel/csere/ki23_7_kivetelek.tsv ki23_7; ment "ki23_7"
  beir $B/bdb_jel/csere/h0423_szorend.tsv ki23_7h; ment "ki23_7h"; hu ki23_7h; vj ki23_7h; ment "ki23_7h tablak"
  git rev-parse HEAD > "$M/jellista_elott";;
jel3)
  beir $B/bdb_jel/csere/rovidites_jel.tsv ki23_7j; hu jelek
  # a jel_kivetelek.tsv (ellenoriz.py 50.) a megváltozott szövegrészt követi: előbb is, később is sértést adna
  adat jel3_foltok $B/bdb_jel/folt/h0558_javitosor.patch "$ITT/folt/jel_kivetelek.patch"
  vj jelek; ment "rovidites_jel"
  # a jellista után elavult várt értékek: a rafe-lista (adat) és a tesztfolt (kód)
  python "$ITT/vart_levezet.py" --elott "$(cat "$M/jellista_elott")" --rafe-ir > "$M/naplo/vart.log"; ment "nyitott_rafe"
  kod vart;;
jel4)
  beir $B/bdb_jel/csere/kieses_jel.tsv ki23_7k; hu kieses; vj kieses; ment "kieses_jel";;
okok)
  kod okok
  python naplok/KI16_7_ELOKESZITES/csere_keszit.py --gyoker . | tail -3
  git diff --exit-code --stat naplok/KI16_7_ELOKESZITES/csere/
  beir naplok/KI16_7_ELOKESZITES/csere/ki16_7.tsv ki16_7; ment "ki16_7"
  # a Károli-háló négy listája; a beíró a futólap ágáról jön. Előtte a listák ellenőrzése (beírás után szükségszerűen hibát ad) és
  # a pontos darabszám: a beíró a csonka listát magától nem veszi észre
  python naplok/KI16_7_ELOKESZITES/ellenoriz.py | tail -1
  [ -f $B/foproba/beir_karoli_halo.py ] || { echo "HIBA: nincs beir_karoli_halo.py (claude/f241-foproba-futolap)"; exit 4; }
  python $B/foproba/beir_karoli_halo.py | tee "$M/naplo/karoli_proba.log"
  grep -qx 'jeloltek: csere 89, új 54, törölt 5; okok: 2; árva: 74; blokk: csere 504, törölt 23; hiba: 0' "$M/naplo/karoli_proba.log" \
    || { echo "HIBA: Károli-háló: nem a várt darabszám"; exit 4; }
  python $B/foproba/beir_karoli_halo.py --ir | tail -1; ment "Karoli-halo"
  python naplok/KI16_7_ELOKESZITES/beir_1355.py --ir > "$M/naplo/beir_1355.log" || { tail -20 "$M/naplo/beir_1355.log"; exit 4; }
  grep -x 'csere: 28, új sor: 3, hiba: 0' "$M/naplo/beir_1355.log" || { echo "HIBA: beir_1355: nem a várt darabszám"; exit 4; }
  ment "beir_1355"
  kod kodsor
  kod vart_okok
  hu okok; vj okok; ment "adat-okok";;
jeloles)
  kod jeloles
  python "$ITT/olvasott_frissit.py" --gyoker . --alap "${OLVASAS_ALAP:-99f624faf}" --ir
  ment "olvasott lista"
  python eszkozok/bdb_jelolt/folytatas_jelolt.py ujraszamol --ts "$TS" --ir > "$M/naplo/ujraszamol.log" 2>&1 || { tail -20 "$M/naplo/ujraszamol.log"; exit 4; }
  tail -3 "$M/naplo/ujraszamol.log"
  # a határ helyretétele a H7235 egy javítósorának szövegét a 23. szakaszból a 21.-be viszi: a kulcsa követi (különben a lapgen megáll)
  adat jeloles_h7235 "$ITT/folt/h7235_javitosor.patch"
  python $B/bdb_jel/regi_hash.py --gyoker .
  python eszkozok/lapgen_terkep.py --ir > /dev/null; ment "jeloles"
  kod proza
  # az E56 két feltétele a main felé: az adat-mérő a main változata (F6), a nulla-mérce két lapra szól (D112)
  kod kapuk;;
*) echo "HIBA: ismeretlen lépés: $LEPES"; exit 2;;
esac
git log --oneline -1; lep "$LEPES KESZ"
