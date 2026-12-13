"""lapgen.ujraalapoz — a B19 lapszintű regresszió újraalapozása (F241-K57; D25: a jóváhagyott lap az ismert állapot).

    python eszkozok/lapgen/ujraalapoz.py --id HAMART-001 [--uj <könyvtár>] [--forras <commit>] [--ts <dátum>] [--ir]

Mit csinál:
1. **Tiszta munkafa.** Piszkos munkafán (`git status --porcelain` nem üres) megáll: a hash-ek a commitolt állapotot
   rögzítik, a fejléc `forras=` mezője ezt a commitot nevezi meg.
2. **Újragenerálás olvasási naplóval.** `--uj` nélkül a lapot repón kívüli ideiglenes könyvtárba generálja
   (`general.py --cel lexikon2`, az új lapgenerátor, a gép sorában); `--uj`-val egy kész kimenetet olvas (`<ID>_olvasasi_naplo.tsv` a lap
   mellett).
3. **A referencia-tábla** (`naplok/F218_referencia.tsv`) újraírva: a `referencia` sorok a jóváhagyott lap
   (`lexikon/<ID>_{TUDOMANYOS,KIZARASOK}.md`) hash-ei — ez az ismert állapot; a `bemenet` sorok az olvasási naplóból,
   a hash a fájl sorvég-normalizált tartalmából (`regresszio._olvas` + sha256), és egyeznie kell a naplóéval (különben
   a bemenet a generálás óta változott: megáll). A naplóban nem álló régi bemenet kiesik, az új bekerül; a hash-őr
   kivétele (B51) és a nem fájl olvasás (`-`) nem kerül be. A fejléc: `scope=… | forras=<commit> | ts=<dátum>`.
4. **Az engedélyfájl** (`naplok/F218_elteres_engedely.tsv`) kiürül: csak a fejléc marad, az új (okhoz kötött) sémával.
   A jövőbeli engedély `ok_id`-ja FK az `adat/hibaokok.tsv`-re (`regresszio.engedelyek_betolt`).
`--ir` nélkül csak kiírja, mi változna (kiesett és új bemenetek); `--ir`-rel ír. Két futás azonos `--forras` és `--ts`
mellett bájtra azonos fájlt ad. Utána a regresszió (`regresszio.py --id <ID> --uj <könyvtár> --teljes`) az üres
engedélytáblával a jóváhagyott laphoz méri az új lapot: az eltéréslista az összevont C5 bemenete (D26).

Kilépési kód: 0 rendben, 2 a mérce nem alapozható újra (piszkos munkafa, hiányzó napló, változott bemenet).
"""
import argparse
import datetime
import hashlib
import os
import subprocess
import sys
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_ESZKOZOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _ESZKOZOK not in sys.path:
    sys.path.insert(0, _ESZKOZOK)

from lapgen import regresszio as R  # noqa: E402

GENERALO_CEL = 'lexikon'   # a generátor kimenete a `<kimenet>/lexikon/` alá kerül (konfig.CEL_NEV)
# `lexikon2`, nem `lexikon`: a `--cel lexikon` a nem átállt motívumra (ma mind, `ATALLT_MOTIVUMOK = ()`) a régi
# generátort futtatja, amely olvasási naplót nem ír; a `lexikon2` mindig az új lapgenerátor (general.py, F241.2)
GENERALO_PARANCS = 'lexikon2'


def tiszta_munkafa(gyoker):
    """MerceHiba, ha a munkafa piszkos vagy nem git-repó."""
    p = subprocess.run(['git', '-C', gyoker, 'status', '--porcelain'], capture_output=True)
    if p.returncode != 0:
        raise R.MerceHiba('a munkafa állapota nem kérdezhető le (git status): %s'
                          % p.stderr.decode('utf-8', 'replace').strip())
    if p.stdout.strip():
        raise R.MerceHiba('piszkos munkafa: az újraalapozás csak commitolt állapotra fut')


def aktualis_commit(gyoker):
    p = subprocess.run(['git', '-C', gyoker, 'rev-parse', '--short', 'HEAD'], capture_output=True)
    return p.stdout.decode('utf-8').strip() if p.returncode == 0 else 'manual'


def general(gyoker, motivum, cel):
    """A lap generálása repón kívüli könyvtárba olvasási naplóval; visszaadja a lap könyvtárát."""
    p = subprocess.run([sys.executable, os.path.join(gyoker, 'eszkozok', 'general.py'), '--cel', GENERALO_PARANCS,
                        '--id', motivum, '--kimenet', cel], cwd=gyoker)
    if p.returncode != 0:
        raise R.MerceHiba('a generálás nem sikerült (kilépési kód %d)' % p.returncode)
    return os.path.join(cel, GENERALO_CEL)


def _sha(gyoker, utvonal):
    tartalom = R._olvas(os.path.join(gyoker, *utvonal.split('/')))
    return hashlib.sha256(tartalom).hexdigest(), len(tartalom)


def referencia_sorok(motivum, uj_konyvtar, gyoker):
    """A referencia-tábla új sorai: [(tipus, b_id, utvonal, sha256, meret)], előbb a jóváhagyott lap nézetei, utána a
    naplóból a bemenetek (b_id, útvonal szerint rendezve, ismétlés nélkül)."""
    naplo_ut = os.path.join(uj_konyvtar, R.NAPLO_FAJLNEV % motivum)
    if not os.path.isfile(naplo_ut):
        raise R.MerceHiba('hiányzik az olvasási napló: %s' % naplo_ut)
    ki = []
    for nezet in R.NEZETEK:
        ut = '%s/%s_%s.md' % (R.REFERENCIA_KONYVTAR, motivum, nezet)
        if os.path.isfile(os.path.join(gyoker, *ut.split('/'))):
            sha, meret = _sha(gyoker, ut)
            ki.append(('referencia', R.NEM_FAJL, ut, sha, str(meret)))
    if not ki:
        raise R.MerceHiba('nincs jóváhagyott lap: %s/%s_*.md' % (R.REFERENCIA_KONYVTAR, motivum))
    bemenetek, elteres = {}, []
    for sor in R.tsv_sorok(naplo_ut, R.NAPLO_OSZLOPOK):
        if sor['utvonal'] == R.NEM_FAJL or sor['b_id'] in R.HASH_OR_KIVETEL:
            continue
        if not os.path.isfile(os.path.join(gyoker, *sor['utvonal'].split('/'))):
            elteres.append('%s %s (hiányzik)' % (sor['b_id'], sor['utvonal']))
            continue
        sha, meret = _sha(gyoker, sor['utvonal'])
        if sha != sor['sha256']:
            elteres.append('%s %s (a generálás óta változott)' % (sor['b_id'], sor['utvonal']))
            continue
        bemenetek[(sor['b_id'], sor['utvonal'])] = ('bemenet', sor['b_id'], sor['utvonal'], sha, str(meret))
    if elteres:
        raise R.MerceHiba('az olvasási napló bemenete nem egyezik a munkafával: ' + '; '.join(elteres))
    return ki + [bemenetek[k] for k in sorted(bemenetek)]


def referencia_szoveg(motivum, sorok, forras, ts):
    fej = ('# F241-K57: a B19 újraalapozása (eszkozok/lapgen/ujraalapoz.py; D25, D26): a jóváhagyott lap '
           '(lexikon/%s_*.md) az ismert állapot; a bemenetek az új generátor olvasási naplójából. A sha256 és a meret '
           'sorvég-normalizált tartalomból számolt (minden CRLF → LF a bájtokban). scope=olvasási napló, %s | '
           'forras=%s | ts=%s' % (motivum, motivum, forras, ts))
    return '\n'.join([fej, '\t'.join(R.REFERENCIA_OSZLOPOK)] + ['\t'.join(s) for s in sorok]) + '\n'


def engedely_szoveg(forras, ts):
    fej = ('# F241-K57: a B19 regresszió engedélyfájlja az újraalapozás után (új séma: okhoz kötött engedély, `minta` | '
           '`ok` kötés, az ok_id FK az adat/hibaokok.tsv-re; a `sor` kötés megszűnt). Napló, nem adattábla. '
           'scope=újraalapozás | forras=%s | ts=%s' % (forras, ts))
    return '\n'.join([fej, '\t'.join(R.ENGEDELY_OSZLOPOK_UJ)]) + '\n'


def _regi_bemenetek(gyoker):
    ut = os.path.join(gyoker, *R.REFERENCIA_TSV.split('/'))
    if not os.path.isfile(ut):
        return set()
    try:
        return {(s['b_id'], s['utvonal']) for s in R.tsv_sorok(ut, R.REFERENCIA_OSZLOPOK) if s['tipus'] == 'bemenet'}
    except R.MerceHiba:
        return set()


def _ir(ut, szoveg):
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)


def ujraalapoz(motivum, uj_konyvtar, gyoker=R.GYOKER, forras=None, ts=None, ir=False, tisztasag=True):
    """Az újraalapozás (a modul leírása szerint). Visszaad: {'sorok', 'kiesett', 'uj', 'referencia', 'engedely'};
    `ir`-rel a két fájlt meg is írja. `tisztasag=False` csak tesztben (a fixture nem git-repó)."""
    if tisztasag:
        tiszta_munkafa(gyoker)
    forras = forras or aktualis_commit(gyoker)
    ts = ts or datetime.date.today().isoformat()
    sorok = referencia_sorok(motivum, uj_konyvtar, gyoker)
    regi = _regi_bemenetek(gyoker)
    most = {(s[1], s[2]) for s in sorok if s[0] == 'bemenet'}
    eredmeny = {
        'sorok': sorok,
        'kiesett': sorted(regi - most),
        'uj': sorted(most - regi),
        'referencia': referencia_szoveg(motivum, sorok, forras, ts),
        'engedely': engedely_szoveg(forras, ts),
    }
    if ir:
        _ir(os.path.join(gyoker, *R.REFERENCIA_TSV.split('/')), eredmeny['referencia'])
        _ir(os.path.join(gyoker, *R.ENGEDELY_TSV.split('/')), eredmeny['engedely'])
    return eredmeny


def main(argv=None):
    p = argparse.ArgumentParser(description='A B19 regresszió újraalapozása (F241-K57)')
    p.add_argument('--id', required=True)
    p.add_argument('--uj', help='kész generált kimenet (a lap és az olvasási napló könyvtára); nélküle újragenerál')
    p.add_argument('--forras', help='a fejléc forras= mezője (alap: a HEAD rövid hash-e)')
    p.add_argument('--ts', help='a fejléc ts= mezője (alap: a mai dátum)')
    p.add_argument('--ir', action='store_true', help='a két naplófájl megírása (nélküle csak kiírás)')
    a = p.parse_args(argv)
    try:
        tiszta_munkafa(R.GYOKER)
        if a.uj:
            uj = a.uj
        else:
            uj = general(R.GYOKER, a.id, tempfile.mkdtemp(prefix='ujraalapoz_'))
        e = ujraalapoz(a.id, uj, R.GYOKER, a.forras, a.ts, a.ir, tisztasag=False)
    except R.MerceHiba as hiba:
        print('AZ ÚJRAALAPOZÁS NEM FUTTATHATÓ: %s' % hiba)
        return 2
    print('referencia-sor: %d (ebből bemenet: %d)' % (len(e['sorok']), sum(1 for s in e['sorok'] if s[0] == 'bemenet')))
    for b, u in e['kiesett']:
        print('  kiesik (nem olvasott): %s %s' % (b, u))
    for b, u in e['uj']:
        print('  új bemenet: %s %s' % (b, u))
    print('%s: %s, %s (az engedélyfájl üres, új sémával)' % ('MEGÍRVA' if a.ir else 'SZÁRAZ FUTÁS (--ir nélkül)',
                                                            R.REFERENCIA_TSV, R.ENGEDELY_TSV))
    print('következő lépés: python eszkozok/lapgen/regresszio.py --id %s --uj %s --teljes --reszletes <fájl>' % (a.id, uj))
    return 0


if __name__ == '__main__':
    sys.exit(main())
