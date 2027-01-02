#!/bin/bash
# ujrafuttat.sh — a KI23.7 teljes lánca a KI23.5-tel beírt állapotból egy paranccsal, próbamásolaton:
#   héber versszám-átváltás (az ELSŐ írás, külön commit és napló; D80, D114) → elavult B78-sorok, a H6307 visszavonása →
#   kivételek és H0423 → rövidítőjelek listája ÉS beírása (lánc: ki23_7j) → „[…]” lista (jelek.py → kieses.py →
#   kieses_csere.py, a KIESES_LISTA_SHA1 frissítésével) ÉS beírása (lánc: ki23_7k) → utómérés mindkét módban,
#   visszajátszás és tesztek párhuzamosan (legfeljebb 4 folyamat).
# Az átváltás commitjában a bdb_szakaszok, a bdb_szakasz_hu, a forditasok és a versmegfeleltetés hash-e változatlan: a 2. lépés
#   ezt a bemenethez méri, és eltérésnél megáll.
# Használat: bash ujrafuttat.sh <próbamásolat (git): KI23.5 beírva + KI23.18 kódág> <üres munkamappa a repón kívül>
#   ALAP_COMMIT=<commit>: a listák fejlécébe írt alap, ha a próbamásolat HEAD-je csak helyi commit.
#   MEGALL=<n>: az n. lépés után megáll (a sorrend próbája: MEGALL=4).
# Becsült idő: 60–90 perc. Szabad hely induláskor: legalább 10 GB (a 2. lépés 8 GB-ot kér);
#   ATV_HELY=<mappa másik köteten> mellett 6 GB elég.
# Nehéz futás: a gépsoron át (python3 eszkozok/gepsor.py futtat --leiras "…" -- bash …/ujrafuttat.sh …).
# A bemenetet nem írja. A listák ebbe a mappába (bdb_jel/) íródnak; az eredmény-állapot a <munkamappa>/fa (a bemenet
# objektumait megosztó klón: a bemenet addig ne törlődjön). A segédmásolatok menet közben törlődnek.
set -euo pipefail
BE=$(cd "$1" && pwd); mkdir -p "$2"; M=$(cd "$2" && pwd)
[ -z "$(ls -A "$M")" ] || { echo "HIBA: a munkamappa nem üres: $M"; exit 2; }
W=$(cd "$(dirname "$0")" && pwd)
export PARDES_TANU_BDB=${PARDES_TANU_BDB:-$HOME/tanu_archivum/pardes_tanu/bdb/api}
export PYTHONDONTWRITEBYTECODE=1
REL=naplok/BEOLVASZTAS/bdb_jel
BEOLV=eszkozok/beolvaszto/beolvaszt.py
ment() { git -C "$1" add -A && { git -C "$1" diff --cached --quiet || git -C "$1" commit -q -m "F241-KI23.7: helyi proba - $2"; }; }
lep() { echo "=== $* ($(date +%T), szabad: $(df -h --output=avail "$M" | tail -1 | tr -d ' '))"; }
megall() { [ "${MEGALL:-}" != "$1" ] || { lep "MEGALLT a(z) $1. lepes utan (MEGALL)"; exit 0; }; }
hely() { # legalább 4 GB + a kért GB szabad hely
  local szabad; szabad=$(df -BG --output=avail "$M" | tail -1 | tr -dc '0-9')
  [ "$szabad" -ge $((4 + $1)) ] || { echo "HIBA: kevés a szabad hely: ${szabad} GB (kell: 4 + $1)"; exit 3; }
}
folt() { # <fa> <név>: ha még nincs benne, alkalmazza
  if git -C "$1" apply -R --check "$W/folt/$2.patch" 2>/dev/null; then echo "folt $2: mar benne van"; return 0; fi
  git -C "$1" apply --whitespace=nowarn "$W/folt/$2.patch"; echo "folt $2: alkalmazva"
}
illeszt() { # a magyar szakasztábla és a vers–jelentés tábla az írás után
  (cd "$FA" && python eszkozok/bdb_jelolt/hu_illeszt.py --ts "$TS" > "$M/hu_illeszt_$1.log" \
    && python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts "$TS" > "$M/vj_$1.log")
}
beir() { # <csere-fájl> <lánc>: beírás; egyetlen elutasított sor is megállít (a másolat eldobható, külön próbakör nincs)
  local f=$1 l=$2
  (cd "$FA" && python $BEOLV beolvaszt "$f" --gyoker . --lanc "$l" --elutasitott "$M/elutasitott_$l.tsv" --ir > "$M/beolvaszt_$l.log") \
    || { tail -20 "$M/beolvaszt_$l.log"; exit 4; }
  tail -4 "$M/beolvaszt_$l.log"
  [ ! -s "$M/elutasitott_$l.tsv" ] || { echo "HIBA: $l: elutasitott sor: $M/elutasitott_$l.tsv"; exit 4; }
  NAPLOK+=("naplok/BEOLVASZTAS/$l/naplo.tsv")
}

# a csere-listak fejlecenek alap-commitja a repoban allo commit legyen (a masolat HEAD-je helyi commit, a szuro nem latna)
ALAP_COMMIT=${ALAP_COMMIT:-$(git -C "$BE" rev-parse HEAD)}; git -C "$BE" cat-file -e "$ALAP_COMMIT^{commit}"

lep 1. munkamasolat
hely 2
git clone -q -s "$BE" "$M/fa"; FA="$M/fa"
# a bemenet nem commitolt valtozasai is a kiindulashoz tartoznak
while IFS= read -r -d '' f; do
  if [ -e "$BE/$f" ]; then mkdir -p "$FA/$(dirname "$f")"; cp -p "$BE/$f" "$FA/$f"; else rm -f "${FA:?}/${f:?}"; fi
done < <(git -C "$BE" diff --name-only --no-renames -z HEAD; git -C "$BE" ls-files -o --exclude-standard -z)
ment "$FA" "a bemenet allapota"
# a bemenetben a KI23.7 lancai meg nem lehetnek beirva (a csere-listak kulonben uresen irodnanak felul)
for l in ki23_7 ki23_7h ki23_7j ki23_7k; do
  [ ! -f "$FA/naplok/BEOLVASZTAS/$l/naplo.tsv" ] || { echo "HIBA: a bemenetben mar be van irva a(z) $l lanc"; exit 2; }
done
TS=$(date +%F)
NAPLOK=(naplok/BEOLVASZTAS/bdb_pr/naplo.tsv naplok/BEOLVASZTAS/bdb_igehely/naplo.tsv)

lep 2. "atvaltas (az elso iras; D80)"
VALTOZATLAN=(adat/bdb_szakaszok.tsv adat/bdb_szakasz_hu.tsv adat/forditasok.tsv konkordancia/Karoli_versmegfeleltetes.tsv)
(cd "$FA" && sha256sum "${VALTOZATLAN[@]}") > "$M/atvaltas_elotte.sha256"
# az atvaltas ket teljes masolata (kb. 3,3 GB) az ATV_HELY mappaba is mehet (pl. /dev/shm alatti sajat mappa), ha a lemezen nincs hozza hely
ATV=${ATV_HELY:-$M}/atv
if [ -n "${ATV_HELY:-}" ]; then
  mkdir -p "$ATV_HELY"; [ ! -e "$ATV" ] || { echo "HIBA: mar letezik: $ATV"; exit 2; }
  [ "$(df -BM --output=avail "$ATV_HELY" | tail -1 | tr -dc '0-9')" -ge 3600 ] || { echo "HIBA: keves a hely itt: $ATV_HELY"; exit 3; }
  hely 0
else
  hely 4
fi
python "$W/atvaltas.py" --repo "$FA" --masolat "$ATV" > "$M/atvaltas.log"
grep -E 'táblasor:|MÉRCE|biztos hiba: [0-9]+ →|próbasértés' "$M/atvaltas.log" || true
rm -rf "${ATV:?}"
folt "$FA" atvaltas
(cd "$FA" && python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts "$TS" > "$M/vj_atvaltas.log")
# a naplo: a valtozo tablasorok es cikkszamok tetelesen, az atvaltas commitjaban
mkdir -p "$FA/$REL"
[ "$W" = "$FA/$REL" ] || cp "$W"/atvaltas_{tabla,cikk,nyitott}.tsv "$W/ketertelmu_maradek.tsv" "$FA/$REL/"
cp "$M/atvaltas.log" "$FA/$REL/atvaltas.log"
(cd "$FA" && sha256sum -c --quiet "$M/atvaltas_elotte.sha256") || { echo "HIBA: az atvaltas szoveget vagy verstablat irt"; exit 5; }
ment "$FA" "atvaltas (D80)"
git -C "$FA" show --stat --format='%h %s' HEAD | tee "$M/atvaltas_commit.log"
if git -C "$FA" diff --name-only HEAD~1 HEAD -- "${VALTOZATLAN[@]}" | grep .; then echo "HIBA: tiltott tabla az atvaltas commitjaban"; exit 5; fi
for p in cimke olvaso_elrejt; do folt "$FA" "$p"; done
(cd "$FA" && python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts "$TS" > "$M/vj_cimke.log")
ment "$FA" "cimke es olvaso_elrejt folt"
megall 2

lep 3. elavult B78-sorok, H6307 visszavonas
python "$W/elavult_b78.py" --gyoker "$FA" --ir; ment "$FA" "elavult B78-sorok"
# a H6307 visszavonasa a KI23.18 kodag hash-koveteset keri
grep -q HASH_VISSZA "$FA/$BEOLV" || { echo "HIBA: a masolatban nincs a KI23.18 kodag"; exit 2; }
H6307_UTOMERES_NELKUL=1 bash "$W/h6307.sh" "$FA" | tee "$M/h6307.log"; ment "$FA" "H6307 visszavonas"
# minden iras utan sajat commitban a szarmaztatott tablak: a kovetkezo lanc alap-commitja csak igy renderelheto (negy szam)
illeszt h6307; ment "$FA" "H6307: szarmaztatott tablak"
# a KI23.7 elotti allapot ket szovegtablaja (az X11 ezen is eldol)
mkdir -p "$M/eredeti/adat"
for t in bdb_szakaszok forditasok; do git -C "$FA" show "HEAD:adat/$t.tsv" > "$M/eredeti/adat/$t.tsv"; done
megall 3

lep 4. kivetelek es H0423
python "$W/h0423_csere.py" --gyoker "$FA" --mert-ir --alap "$ALAP_COMMIT"
python "$W/kivetel_csere.py" --gyoker "$FA" --alap "$ALAP_COMMIT"
for par in "ki23_7 ki23_7_kivetelek.tsv" "ki23_7h h0423_szorend.tsv"; do
  set -- $par
  [ "$(grep -vc '^#' "$W/csere/$2")" -gt 1 ] || { echo "$2: ures, kimarad"; continue; }
  beir "$W/csere/$2" "$1"
  ment "$FA" "$1"          # a kovetkezo lanc alapja csak commitolt naplo lehet
  illeszt "$1"; ment "$FA" "$1: szarmaztatott tablak"
done
megall 4

lep 5. "roviditojelek: meres, lista"
python "$W/vak_ertek2.py" | tail -12
[ -f "$W/vak/eredmeny_jel4.tsv" ] || python "$W/vak_meres.py" --ertekel
python "$W/jelek.py" --gyoker "$FA" --eredeti "$M/eredeti"
python "$W/belso_fejek.py" --gyoker "$FA" > "$M/belso_fejek.log"
python "$W/kivetelek.py" --gyoker "$FA" > "$M/kivetelek.log"
python "$W/vak_meres.py"
python "$W/jel_csere.py" --gyoker "$FA" --tablak --alap "$ALAP_COMMIT"
# a kapu a meresi naplot es (G0-nal) a kovetett fajlt a masolatban keresi
if [ "$W" != "$FA/$REL" ]; then mkdir -p "$FA/$REL"; cp -a "$W/." "$FA/$REL/"; fi
folt "$FA" alaki_tablak
# a „1. ׳שׁ” → „1. שׁ׳” csere utan is felismert 1. jelentes (H8206; teszt: test_javitasok_szama_a_teljes_tablan)
folt "$FA" egyes_jel
ment "$FA" "rovidites_jel mintak es iteletek"
python "$W/jel_csere.py" --gyoker "$FA" --alap "$ALAP_COMMIT" | tee "$M/jel_csere.log"
[ "$W" = "$FA/$REL" ] || cp "$W"/csere/rovidites_{jel,nyitva}.tsv "$FA/$REL/csere/"     # a lap_nevsor.py innen olvassa
lep 5b. roviditojelek: beiras
beir "$W/csere/rovidites_jel.tsv" ki23_7j
illeszt jelek
# a H0558/2 javitosoranak hibas es javitott alakja is hordozza az athelyezett jelet (kulonben a lapgen megall)
folt "$FA" h0558_javitosor
ment "$FA" "rovidites_jel beirva"

lep 6. kiesesjelek: lista a jelek utani allapoton
folt "$FA" kieses_kapu
# a masodik futas a masolat mappajaba ir, hogy a fenti (beiras elotti) listak megmaradjanak
python "$FA/$REL/jelek.py" --gyoker "$FA" --eredeti "$M/eredeti" > "$M/jelek2.log"
python "$FA/$REL/kieses.py" --gyoker "$FA" > "$M/kieses.log"; head -1 "$M/kieses.log"
python "$FA/$REL/kieses_csere.py" --gyoker "$FA" --alap "$ALAP_COMMIT" | tee "$M/kieses_csere.log"
SHA=$(sha1sum "$FA/$REL/csere/kieses_egytanu.tsv" | cut -c1-40)
sed -i -E "s/^(KIESES_LISTA_SHA1 = ')[0-9a-f]{40}'/\1$SHA'/" "$FA/$BEOLV"
grep -q "^KIESES_LISTA_SHA1 = '$SHA'" "$FA/$BEOLV" || { echo "HIBA: a KIESES_LISTA_SHA1 nem frissult"; exit 2; }
echo "KIESES_LISTA_SHA1 = $SHA"
if [ "$W" != "$FA/$REL" ]; then
  cp "$FA/$REL/kieses_igazolt.tsv" "$W/"; cp "$FA/$REL"/csere/kieses_{jel,egytanu,nyitva,tobbszavas,proba_meres}.tsv "$W/csere/"
fi
ment "$FA" "kieses lista"
lep 6b. kiesesjelek: beiras
beir "$FA/$REL/csere/kieses_jel.tsv" ki23_7k
illeszt kieses
ment "$FA" "kieses beirva"

lep 7. "utomeres, visszajatszas, tesztek (legfeljebb 4 parhuzamosan)"
python "$W/regi_hash.py" --gyoker "$FA"; ment "$FA" "REGI_OSZLOPOK_SHA256"
mkdir -p "$M/ell"
{
  echo "utomeres|python $BEOLV utomeres ${NAPLOK[*]} --gyoker ."
  echo "utomeres_archivum_nelkul|python $BEOLV utomeres ${NAPLOK[*]} --gyoker . --archivum-nelkul"
  echo "visszajatszas|python $BEOLV visszajatszas ${NAPLOK[*]} --gyoker ."
  echo "teszt_bdb_vers_jelentes|python -m unittest discover -s eszkozok/olvaso_szerver -p teszt_bdb_vers_jelentes.py"
  echo "teszt_szotari_gerinc|python -m unittest discover -s eszkozok -p teszt_szotari_gerinc.py"
  grep -oP '^def \Ktest_\w+(?=\()' "$FA/eszkozok/beolvaszto/teszt_beolvaszto.py" |
    while read -r t; do echo "beolvaszto.$t|python eszkozok/beolvaszto/teszt_beolvaszto.py $t"; done
} > "$M/ell/feladatok"
(cd "$FA" && M="$M" xargs -a "$M/ell/feladatok" -d '\n' -P4 -I{} bash -c '
  nev=${1%%|*}; parancs=${1#*|}; t=$SECONDS
  $parancs > "$M/ell/$nev.log" 2>&1; kod=$?
  printf "%s\t%s\t%s\n" "$nev" "$kod" "$((SECONDS - t))" >> "$M/ell/eredmeny.tsv"' _ {})
git -C "$FA" status --porcelain | head -5
rm -rf "${M:?}/eredeti"
awk -F'\t' '$1 !~ /^beolvaszto\./ {printf "  %s: kod %s (%s s)\n", $1, $2, $3}
  $1 ~ /^beolvaszto\./ {n++; if ($2) h++} END {printf "  beolvaszto tesztek: %d, bukott: %d\n", n, h}' "$M/ell/eredmeny.tsv"
for n in utomeres utomeres_archivum_nelkul visszajatszas; do echo "--- $n"; tail -4 "$M/ell/$n.log"; done
BUKOTT=$(awk -F'\t' '$2 {print $1}' "$M/ell/eredmeny.tsv")
lep KESZ
[ -z "$BUKOTT" ] || { echo "BUKOTT (naplok: $M/ell/):"; echo "$BUKOTT"; exit 1; }
