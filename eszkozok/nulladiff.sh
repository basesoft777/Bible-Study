#!/usr/bin/env bash
# nulladiff.sh -- F05_SZOTAR_BRIEF.md D30: A/B nulla-diff proba.
#
# A "nulla-diff" a HEAD es egy masik commit generalt lexikon/ kimenetet
# hasonlitja ossze -- KULON git worktree-ben, KULON-KULON legeneralva,
# azonos PARDES_DATUM mellett -- SOHA nem a commitolt eles fajlokhoz
# viszonyit (git status --porcelain lexikon/). Ok: a general.py TS mezoje
# mindig a futtatas napja (PARDES_DATUM nelkul), ezert ket kulon napon
# futtatott, tartalmilag azonos generalas is elterne egy commitolt
# pillanatfelvetelhez kepest -- l. a D30 dontesnaplo-bejegyzest.
#
# Hasznalat:
#   eszkozok/nulladiff.sh <alap-commit> [PARDES_DATUM] [--csere 'regi=>uj' ...]
#
# PARDES_DATUM alapertelmezese: a mai nap (YYYY-MM-DD). Mindket oldal
# ugyanazt a PARDES_DATUM erteket kapja.
#
# --csere 'regi=>uj' (F05_SZOTAR_BRIEF.md D31, ismetelheto): elore megnevezett,
# BAJTPONTOS (literalis, nem regex) szoveg-csere, amit a szkript a diff
# ELOTT alkalmaz az ALAP oldal generalt lexikon/ fajljaira -- azert az ALAP
# oldalra, mert egy S1-szeru menet altalaban egy adattabla atnevezeset/
# megszunteteset vegzi (pl. adat/forditas_ubs.tsv -> adat/forditasok.tsv),
# es a FEJ oldal render-logikaja mar az UJ nevet irja ki forras-idezetkent
# -- ez var(t), nem hiba. A --csere EZT az elore jovahagyott, veges listat
# engedi at a nulla-diff kapun; minden MAS eltrees tovabbra is ÁLLJ (a diff
# kimenet nem ures marad). Minden --csere talalatszamat kiirja a stderr-re;
# ha egy megadott csere 0 talalatot ad (a --csere elavult -- a szoveg mar
# nem szerepel, vagy soha nem is szerepelt), a szkript VEGZETES hibaval
# leall (exit 2) -- egy hatastalan engedely nem maradhat csendben a
# listaban.
#
# A FEJ oldal NEM feltetlenul a HEAD commit -- ha a munkafan van commitolatlan
# modositas (a S1 menet tipikus hasznalata: szerkesztes, majd nulla-diff-
# proba MEG A COMMIT ELOTT), a szkript egy `git stash create`-tel keszit egy
# ideiglenes, a git tortenetbe soha be nem kerulo commit-objektumot a HEAD +
# a kovetkezett/munkafa-modositasokbol, es AZT hasznalja FEJ-kent -- a
# munkafat, az indexet es a HEAD-et nem erinti. (Korlat: uj, meg soha nem
# `git add`-elt fajlt a `git stash create` nem vesz fel -- meglevo, kovetett
# fajl modositasat igen.) Ha nincs commitolatlan modositas, a FEJ egyszeruen
# a HEAD.
#
# Kimenet: semmi stdout-ra, ha a ket generalt lexikon/ konyvtar (a
# *_TUDOMANYOS.md es *_TORZSCIKK.md fajlok egyutt) bajtra azonos;
# kulonben a `diff -r` kimenete.
#
# Ket generator (F241, N390): oldalankent a `general.py --cel lexikon_regi --ir`
# az at nem allt lapokat irja, az atallt motivum (general.ATALLT_MOTIVUMOK)
# lapjat pedig az ADOTT OLDAL sajat generalt_nezetek.lexikon_general()
# belepesi pontja (kiadott lapnal kiadas modban), mindket oldalon ugyanazzal a
# datummal: a FEJ commitolt lapjanak ts= datumaval. Ha a ket oldalon mas a
# motivum generatora (ide tartozik, ha egy oldal kodja meg nem ismeri az
# atallast) vagy a befagyasztottsaga, illetve az ALAP oldalon az uj generator
# elbukik, a lap NEM MERHETO: mindket oldalrol kimarad a diffbol, a szkript
# KIHAGYVA sorral nevezi meg, es a tobbi azonossaga mellett is 3-mal lep ki.
#
# A general.py --cel lexikon_regi/torzscikk a lexikon/ konyvtaron kivul semmit
# nem ir (a tematikus_lezart/naplok/ ala csak a --cel naplok ir, amit ez a
# szkript nem hasznal) -- a diff -r "$MUNKA/alap/lexikon" "$MUNKA/fej/lexikon"
# emiatt a teljes irt kimenetet lefedi, kulon tematikus_lezart-osszevetes
# nem kell.
#
# Befagyasztott lap (adat/lap_befagyasztas.tsv, mindket oldalon befagyasztva): egyik generator sem irja
# ujra, ezert a diff a ket commitolt lapot veti ossze, a generator valtozasat nem meri. A szkript
# laponkent "BEFAGYASZTVA, NEM MERVE: <ID>" sorral nevezi meg; a kilepesi kodot ez onmagaban nem
# valtoztatja, a RENDBEN sor kimondja a mert es a befagyasztott, nem mert lapok szamat. Ha egyetlen
# lap sem lett merve, nincs RENDBEN, a kod 3.
#
# Kilepesi kod: 0 = azonos (nulla-diff), 1 = elter, 2 = hasznalati/futasi hiba,
# 3 = a merheto resz azonos, de van KIHAGYVA lap, vagy egyetlen lap sem lett merve (nem teljes meres).
#
# Korlat, amit tudni kell -- ASZIMMETRIKUS tures: az ALAP oldal es a FEJ
# (HEAD) oldal generalasa nem egyenrangu.
#   - ALAP: ha a general.py --cel lexikon_regi --ir itt kivetellel megszakad
#     (pl. egy motivumnak nincs meg egyetlen sora sem az adat/res_forras.tsv-
#     ben -- l. D30/TEREMT-002), a szkript ezt NEM tekinti vegzetes hibanak --
#     a megszakadas elott mar kiirt fajlokat hasonlitja ossze, es a nem-nulla
#     kilepokodrol csak FIGYELMEZTETEST ir a stderr-re. Ezt a HEAD-en JAVITOTT
#     hiba korabbi, alap-commitbeli allapotanak elturesere szantuk.
#   - FEJ: ha ITT szakad meg a generalas (barmilyen okbol -- pl. a most
#     bevezetett javitas maga hibas, vagy egy uj regresszio), az VEGZETES:
#     a szkript AZONNAL exit 2-vel all le, diff-et nem szamol, es nem
#     hallgatja el a hibat -- egy hibas FEJ-oldali futas melletti "nulla-diff"
#     hamis biztonsagot adna.

# pipefail: csoben (pl. python | tr) a hibas tag kilepokodja nem veszhet el -- elnyelt hiba hamis RENDBEN-t adna
set -u
set -o pipefail

ALAP=""
PARDES_DATUM=""
CSEREK=()

while [ $# -gt 0 ]; do
    case "$1" in
        --csere)
            shift
            if [ $# -eq 0 ]; then
                echo "hasznalat: --csere 'regi=>uj'" >&2
                exit 2
            fi
            case "$1" in
                *"=>"*) ;;
                *)
                    echo "ervenytelen --csere ertek (kell egy '=>' elvalaszto): $1" >&2
                    exit 2
                    ;;
            esac
            CSEREK+=("$1")
            shift
            ;;
        --*)
            echo "ismeretlen kapcsolo: $1" >&2
            exit 2
            ;;
        *)
            if [ -z "$ALAP" ]; then
                ALAP="$1"
            elif [ -z "$PARDES_DATUM" ]; then
                PARDES_DATUM="$1"
            else
                echo "tul sok pozicionalis argumentum: $1" >&2
                exit 2
            fi
            shift
            ;;
    esac
done

if [ -z "$ALAP" ]; then
    echo "hasznalat: nulladiff.sh <alap-commit> [PARDES_DATUM] [--csere 'regi=>uj' ...]" >&2
    exit 2
fi
PARDES_DATUM="${PARDES_DATUM:-$(date +%Y-%m-%d)}"

REPO_GYOKER="$(git rev-parse --show-toplevel)" || exit 2
# elbukott stash create mellett a HEAD-re esnenk vissza, es a munkafa modositasa meretlen maradna
FEJ="$(git -C "$REPO_GYOKER" stash create)" || { echo "nulladiff: VEGZETES -- a git stash create elbukott" >&2; exit 2; }
if [ -z "$FEJ" ]; then
    FEJ="$(git -C "$REPO_GYOKER" rev-parse HEAD)" || exit 2
fi

MUNKA="$(mktemp -d)" || exit 2
cleanup() {
    git -C "$REPO_GYOKER" worktree remove --force "$MUNKA/alap" >/dev/null 2>&1
    git -C "$REPO_GYOKER" worktree remove --force "$MUNKA/fej" >/dev/null 2>&1
    rm -rf "$MUNKA"
}
trap cleanup EXIT

echo "nulladiff: alap=$ALAP fej=$FEJ datum=$PARDES_DATUM munka=$MUNKA" >&2

git -C "$REPO_GYOKER" worktree add --detach "$MUNKA/alap" "$ALAP" >&2 || exit 2
git -C "$REPO_GYOKER" worktree add --detach "$MUNKA/fej" "$FEJ" >&2 || exit 2

# --- A ket generator (F241, N390) -------------------------------------------

lap_allapot() {
    # $1 = oldal gyokere; soronkent: <ID> <uj|regi|uj-nem-merheto> <fagyott|szabad> <commitolt ts vagy ->
    PYTHONIOENCODING=utf-8 python - "$1" <<'PYEOF' | tr -d '\r'
import glob
import io
import os
import re
import sys

gyoker = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(gyoker, 'eszkozok'))
kimenet = sys.stdout
sys.stdout = io.StringIO()   # az oldal moduljainak sajat kiirasa nem keveredhet a sorokba
import general
atallt = tuple(getattr(general, 'ATALLT_MOTIVUMOK', ()))
merheto = False
# csak a modul HIANYA jelent nem merheto oldalt; a meglevo modul barmely hibaja (ImportError is) vegzetes
if os.path.exists(os.path.join(gyoker, 'eszkozok', 'generalt_nezetek.py')):
    import generalt_nezetek as gn
    merheto = hasattr(gn, 'lexikon_general') and hasattr(gn, 'lap_fajlok')
fagyott = set()
tabla = os.path.join(gyoker, 'adat', 'lap_befagyasztas.tsv')
if os.path.exists(tabla):
    with open(tabla, encoding='utf-8') as f:
        sorok = [s.rstrip('\r\n').split('\t') for s in f if s.strip() and not s.startswith('#')]
    fagyott = {s[0].strip() for s in sorok[1:]}
sys.stdout = kimenet
veg = '_TUDOMANYOS.md'
for ut in sorted(glob.glob(os.path.join(gyoker, 'lexikon', '*' + veg))):
    azon = os.path.basename(ut)[:-len(veg)]
    with open(ut, encoding='utf-8') as f:
        ts = re.search(r'\bts=(\d{4}-\d{2}-\d{2})', f.read())
    gen = 'regi' if azon not in atallt else ('uj' if merheto else 'uj-nem-merheto')
    print(azon, gen, 'fagyott' if azon in fagyott else 'szabad', ts.group(1) if ts else '-')
PYEOF
}

uj_general() {
    # $1 = oldal gyokere, $2 = ID, $3 = datum: az oldal sajat belepesi pontjan general, es a lap nezeteit
    # az oldal lexikon/ konyvtaraba teszi (a regi generator ide irt valtozatat elobb torli)
    PYTHONIOENCODING=utf-8 python - "$1" "$2" "$3" >&2 <<'PYEOF'
import os
import shutil
import sys
import tempfile

gyoker, azon, datum = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3]
sys.path.insert(0, os.path.join(gyoker, 'eszkozok'))
import generalt_nezetek as gn

tmp = tempfile.mkdtemp(prefix='nd_')
try:
    kod, uzenet = gn.lexikon_general(azon, tmp, datum, gyoker)
    fajlok = gn.lap_fajlok(azon, gyoker)
    if kod != 0 or not os.path.exists(os.path.join(tmp, *fajlok[0].split('/'))):
        print('nulladiff: %s: az uj generator elbukott (kod %d): %s' % (azon, kod, uzenet.strip()[-600:]))
        sys.exit(1)
    for relut in fajlok:
        forras = os.path.join(tmp, *relut.split('/'))
        cel = os.path.join(gyoker, *relut.split('/'))
        if os.path.exists(cel):
            os.remove(cel)
        if os.path.exists(forras):
            shutil.copyfile(forras, cel)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
PYEOF
}

allapot_teljes() {
    # $1 = oldal gyokere, $2 = lap_allapot-kimenet: minden lapnak teljes (negymezos) sora kell, kulonben a lap
    # merés es KIHAGYVA sor nelkul kiesne
    local LAPFAJL ID
    for LAPFAJL in "$1"/lexikon/*_TUDOMANYOS.md; do
        [ -e "$LAPFAJL" ] || continue
        ID="${LAPFAJL##*/}"
        ID="${ID%_TUDOMANYOS.md}"
        printf '%s\n' "$2" | awk -v id="$ID" '
            $1 == id && NF == 4 && $2 ~ /^(uj|regi|uj-nem-merheto)$/ && $3 ~ /^(fagyott|szabad)$/ &&
                $4 ~ /^(-|[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9])$/ { megvan = 1 }
            END { exit !megvan }' || { echo "nulladiff: hianyzo vagy csonka allapotsor: $ID" >&2; return 1; }
    done
}

mezo() {
    # $1 = lap_allapot-kimenet, $2 = ID, $3 = mezo sorszama; hianyzo lapnal ures
    printf '%s\n' "$1" | awk -v id="$2" -v n="$3" '$1 == id { print $n }'
}

KIHAGYOTT=()
UJ_IDK=()
MEROK=()
FAGYOTTAK=()
kihagy() {
    # $1 = ID, $2 = ok
    echo "nulladiff: KIHAGYVA $1 -- $2 (ez a lap NINCS merve)" >&2
    KIHAGYOTT+=("$1")
}

ALLAPOT_ALAP="$(lap_allapot "$MUNKA/alap")" && allapot_teljes "$MUNKA/alap" "$ALLAPOT_ALAP" \
    || { echo "nulladiff: VEGZETES -- az ALAP oldal lapallapota nem olvashato" >&2; exit 2; }
ALLAPOT_FEJ="$(lap_allapot "$MUNKA/fej")" && allapot_teljes "$MUNKA/fej" "$ALLAPOT_FEJ" \
    || { echo "nulladiff: VEGZETES -- a FEJ oldal lapallapota nem olvashato" >&2; exit 2; }

IDK="$(printf '%s\n%s\n' "$ALLAPOT_ALAP" "$ALLAPOT_FEJ" | awk 'NF { print $1 }' | sort -u)" \
    || { echo "nulladiff: VEGZETES -- a lapok listaja nem allt ossze" >&2; exit 2; }
for ID in $IDK; do
    GEN_A="$(mezo "$ALLAPOT_ALAP" "$ID" 2)"
    GEN_F="$(mezo "$ALLAPOT_FEJ" "$ID" 2)"
    # az egyik oldalon nem letezo lapot a diff maga mutatja
    [ -z "$GEN_A" ] && continue
    [ -z "$GEN_F" ] && continue
    FAGY_A="$(mezo "$ALLAPOT_ALAP" "$ID" 3)"
    FAGY_F="$(mezo "$ALLAPOT_FEJ" "$ID" 3)"
    if [ "$GEN_A" != "$GEN_F" ]; then
        kihagy "$ID" "mas a generator: alap=$GEN_A, fej=$GEN_F"
    elif [ "$FAGY_A" != "$FAGY_F" ]; then
        kihagy "$ID" "mas a befagyasztottsag: alap=$FAGY_A, fej=$FAGY_F"
    elif [ "$GEN_F" = "uj-nem-merheto" ]; then
        kihagy "$ID" "atallt, de az oldalak kodjaban nincs belepesi pont az uj generatorhoz"
    elif [ "$FAGY_F" = "fagyott" ]; then
        echo "nulladiff: BEFAGYASZTVA, NEM MERVE: $ID" >&2
        FAGYOTTAK+=("$ID")
    else
        MEROK+=("$ID")
        if [ "$GEN_F" = "uj" ]; then
            DATUM="$(mezo "$ALLAPOT_FEJ" "$ID" 4)"
            [ "$DATUM" = "-" ] && DATUM="$PARDES_DATUM"
            UJ_IDK+=("$ID:$DATUM")
        fi
    fi
done

for OLDAL in alap fej; do
    OLDAL_HIBA=0

    # A ket generalo-hivast KULON kilepokoddal figyeljuk -- ha egy compound
    # `(cmd1; cmd2)`-t egyben futtatnank, a $? csak az UTOLSO parancsra
    # vonatkozna, es egy elszallt --cel lexikon_regi utan egy sikeres --cel
    # torzscikk csendben 0-t adna vissza (elfedve a hibat).
    ( cd "$MUNKA/$OLDAL" && PARDES_DATUM="$PARDES_DATUM" PYTHONIOENCODING=utf-8 \
        python eszkozok/general.py --cel lexikon_regi --ir ) >&2
    [ $? -ne 0 ] && OLDAL_HIBA=1

    # az atallt lapok az uj generatorral (a torzscikk elott, mert az a lapbol renderel)
    for PAR in "${UJ_IDK[@]+"${UJ_IDK[@]}"}"; do
        ID="${PAR%%:*}"
        if ! uj_general "$MUNKA/$OLDAL" "$ID" "${PAR#*:}"; then
            if [ "$OLDAL" = "fej" ]; then
                echo "nulladiff: VEGZETES -- a FEJ oldalon az uj generator elbukott: $ID" >&2
                exit 2
            fi
            kihagy "$ID" "az ALAP oldalon az uj generator elbukott"
        fi
    done

    ( cd "$MUNKA/$OLDAL" && PARDES_DATUM="$PARDES_DATUM" PYTHONIOENCODING=utf-8 \
        python eszkozok/general.py --cel torzscikk --ir ) >&2
    [ $? -ne 0 ] && OLDAL_HIBA=1

    if [ "$OLDAL_HIBA" -ne 0 ]; then
        if [ "$OLDAL" = "fej" ]; then
            echo "nulladiff: VEGZETES -- a FEJ oldal generalasa (lexikon es/vagy torzscikk) nem-nulla kileptekoddal zarult, diff-et nem szamolok" >&2
            exit 2
        fi
        echo "nulladiff: figyelmeztetes -- az ALAP oldal generalasa (lexikon es/vagy torzscikk) nem-nulla kileptekoddal zarult (l. a fejlec Korlat-megjegyzeset)" >&2
    fi
done

csere_alkalmaz() {
    # $1 = konyvtar, $2 = "regi=>uj" -- literalis (nem regex) csere minden
    # .md fajlban a konyvtar alatt, rekurzivan; kiirja az osszes talalatot.
    python - "$1" "$2" <<'PYEOF'
import glob
import os
import sys

konyvtar, csere = sys.argv[1], sys.argv[2]
regi, uj = csere.split('=>', 1)
osszesen = 0
for path in glob.glob(os.path.join(konyvtar, '**', '*.md'), recursive=True):
    # newline='' mindket iranyban: a sorveg (LF/CRLF) erintetlen marad,
    # csak a `regi` reszstring cserelodik -- kulonben egy read()/write()
    # kor onmagaban CRLF->LF normalizalna a teljes fajlt, hamis diffet
    # okozva minden sorban.
    with open(path, encoding='utf-8', newline='') as fh:
        szoveg = fh.read()
    n = szoveg.count(regi)
    if n:
        with open(path, 'w', encoding='utf-8', newline='') as fh:
            fh.write(szoveg.replace(regi, uj))
        osszesen += n
print(osszesen)
PYEOF
}

for CSERE in "${CSEREK[@]+"${CSEREK[@]}"}"; do
    TALALAT="$(PYTHONIOENCODING=utf-8 csere_alkalmaz "$MUNKA/alap/lexikon" "$CSERE")" \
        || { echo "nulladiff: VEGZETES -- a '$CSERE' csere elbukott" >&2; exit 2; }
    TALALAT="${TALALAT//$'\r'/}"
    echo "nulladiff: csere '$CSERE': $TALALAT találat (ALAP oldal)" >&2
    if [ -z "$TALALAT" ] || [ "$TALALAT" -eq 0 ]; then
        echo "nulladiff: VEGZETES -- a '$CSERE' csere 0 találatot adott (elavult engedély a --csere listában)" >&2
        exit 2
    fi
done

for ID in "${KIHAGYOTT[@]+"${KIHAGYOTT[@]}"}"; do
    rm -f "$MUNKA/alap/lexikon/${ID}_"* "$MUNKA/fej/lexikon/${ID}_"*
done

DIFF_KIMENET="$(diff -r "$MUNKA/alap/lexikon" "$MUNKA/fej/lexikon")"
DIFF_KOD=$?
# a diff 2-es kodja (hianyzo vagy olvashatatlan konyvtar) ures kimenettel is jarhat
if [ "$DIFF_KOD" -gt 1 ]; then
    echo "nulladiff: VEGZETES -- a diff elbukott (kod $DIFF_KOD)" >&2
    exit 2
fi
if [ -z "$DIFF_KIMENET" ] && [ "${#KIHAGYOTT[@]}" -gt 0 ]; then
    echo "nulladiff: RESZLEGES -- a merheto lapok azonosak, de NINCS merve: ${KIHAGYOTT[*]}" >&2
    exit 3
fi
# az ALAP oldali generator-bukas utolag is kihagyhat lapot, ezert a mert lapok szama itt all ossze
MERT=0
for ID in "${MEROK[@]+"${MEROK[@]}"}"; do
    case " ${KIHAGYOTT[*]+"${KIHAGYOTT[*]}"} " in
        *" $ID "*) ;;
        *) MERT=$((MERT + 1)) ;;
    esac
done
if [ -z "$DIFF_KIMENET" ] && [ "$MERT" -eq 0 ]; then
    echo "nulladiff: RESZLEGES -- egyetlen lap sem lett merve (befagyasztott, nem mert: ${#FAGYOTTAK[@]})" >&2
    exit 3
fi
if [ -z "$DIFF_KIMENET" ]; then
    echo "nulladiff: RENDBEN -- a ket oldal generalt lexikon/ konyvtara azonos ($MERT lap merve, ${#FAGYOTTAK[@]} befagyasztott nincs merve)" >&2
    exit 0
fi
echo "$DIFF_KIMENET"
exit 1
