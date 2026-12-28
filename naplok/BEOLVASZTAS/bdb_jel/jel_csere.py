"""jel_csere.py — a rövidítőjelek beadható listája a beolvasztó saját kapujával (F241 KI23.7; DT-F241kibdcc).

  python jel_csere.py --gyoker <állapot> --tablak     # folt/alaki_tablak.patch (alaki_mintak.tsv + alaki_iteletek.tsv)
  python jel_csere.py --gyoker <állapot> [--ki <m>]   # csere/rovidites_jel.tsv, csere/rovidites_nyitva.tsv
Sorrend: jelek.py → vak_meres.py → jel_csere.py --tablak → a folt alkalmazása és MERES.md + commit az állapotban → jel_csere.py.
A szabályt nem másolja: a jelölt a `jelek.py` félretett listája, a döntés a beolvasztó `cserek_alkalmazasa` kapujáé
(`alaki_szabalyok.rovidites_helyek`), a memóriában; az állapotot nem írja. A csoportkód (`ok`) a kapué."""
import argparse
import ast
import collections
import datetime
import difflib
import hashlib
import os
import re
import sys

sys.dont_write_bytecode = True
from kozos import ITT, szotarak  # noqa: E402

LANC = 'ki23_7j'
MERES = 'naplok/BEOLVASZTAS/bdb_jel/MERES.md'
EN, FO = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
NYELV = {EN: 'angol', FO: 'magyar'}
TABLA = {v: k for k, v in NYELV.items()}
INDOK = 'rövidítőjel a szó végére (DT-F241kibdcc; KI23_7 4. pont)'
FEJ = ['tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia', 'regi_proba', 'cella_hash']
NFEJ = ['lapok', 'okkod', 'tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'kornyezet', 'ok']
GERESES = re.compile(r'^(X1|X2|X11|X12|X13|X14|X15|N\d|I1|J1)\b')


def lap_szavak(gyoker):
    """A `bdb_igehely/lap_nyitott.py` `szavak()` függvénye, a modul futtatása nélkül (az importkor listát írna)."""
    ut = os.path.join(os.path.dirname(ITT), 'bdb_igehely', 'lap_nyitott.py')
    with open(ut, encoding='utf-8') as f:
        fa = ast.parse(f.read(), ut)
    kell = [n for n in fa.body if isinstance(n, ast.FunctionDef) and n.name == 'szavak'
            or isinstance(n, ast.Assign) and [getattr(t, 'id', '') for t in n.targets] == ['LAPOK']]
    if len(kell) != 2:
        raise SystemExit('HIBA: a lap_nyitott.py-ban nincs `LAPOK` és `szavak()`')
    ns = {'collections': collections, 're': re, 'os': os, 'REPO': gyoker, 'tsv': lambda rel: szotarak(gyoker, rel)}
    exec(compile(ast.Module(body=kell, type_ignores=[]), ut, 'exec'), ns)
    return ns['szavak']()


def modulok(gyoker):
    sys.path.insert(0, os.path.join(gyoker, 'eszkozok', 'beolvaszto'))
    import alaki_szabalyok
    import beolvaszt
    return beolvaszt, alaki_szabalyok


def tabla_sorok(BO):
    """(mintasorok, ítéletsorok) a mérésből: a számok a `vak_meres.py` `potlas_kell.tsv`-jéből (a vak válaszokból újraszámolva)."""
    with open(os.path.join(ITT, 'MERES.md'), encoding='utf-8') as f:
        meres = set(f.read().split('\n'))
    mintak = []
    for r in szotarak(ITT, 'potlas_kell.tsv'):
        if r['csoport'] == 'G0':
            continue
        h, o = int(r['helyes']), int(r['itelt'])
        sor = '\t'.join(('minta:', 'rovidites_jel', r['nyelv'], r['csoport'], '%d/%d' % (h, o)))
        if sor not in meres:
            raise SystemExit('HIBA: a MERES.md-ben nincs ilyen mintasor (futtasd a vak_meres.py-t): %r' % sor)
        if o < BO.MERT_VAK_MIN or h * 100 < BO.MERT_KUSZOB * o:       # a bukó sor az egész futást megállítaná
            print('NEM kerül be (a kapu mércéje alatt): %s %s %d/%d' % (r['csoport'], r['nyelv'], h, o))
            continue
        mintak.append(['rovidites_jel', TABLA[r['nyelv']], r['csoport'], str(h), str(o), MERES])
    itelt = []
    for r in szotarak(ITT, 'alaki_iteletek.tsv'):
        if r['itelet'] != 'igazolt':
            continue
        sor = [r[o] for o in BO.ALAKI_ITELET_OSZLOPOK]
        if '\t'.join(sor[:7]) not in meres:
            raise SystemExit('HIBA: a G0 ítélet nem áll a MERES.md-ben: %r' % (sor,))
        itelt.append(sor)
    return mintak, itelt


def folt_iras(gyoker, BO):
    mintak, itelt = tabla_sorok(BO)
    ki = []
    for rel, sorok in ((BO.ALAKI_MINTAK_UT, mintak), (BO.ALAKI_ITELET_UT, itelt)):
        with open(os.path.join(gyoker, rel), encoding='utf-8', newline='') as f:
            regi = f.read()
        van = set(regi.split('\n'))
        uj = regi + ('' if regi.endswith('\n') else '\n') + ''.join(
            '\t'.join(s) + '\n' for s in sorok if '\t'.join(s) not in van)
        if uj != regi:
            ki += ['diff --git a/%s b/%s\n' % (rel, rel)]
            ki += list(difflib.unified_diff(regi.splitlines(True), uj.splitlines(True), 'a/' + rel, 'b/' + rel))
    ut = os.path.join(ITT, 'folt', 'alaki_tablak.patch')
    if not ki:
        print('a két tábla már tartalmazza a sorokat; a folt nem változott')
        return
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(''.join(ki))
    print('alaki_tablak.patch: %d mintasor, %d G0 ítéletsor' % (len(mintak), len(itelt)))
    for m in mintak:
        print('  ', *m[1:5])


def ir(ut, megj, fej, sorok):
    for s in sorok:
        if len(s) != len(fej) or any('\t' in x or '\n' in x for x in s):
            raise SystemExit('HIBA: hibás sor: %r' % (s,))
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(''.join('# %s\n' % m for m in megj) + '\t'.join(fej) + '\n' + ''.join('\t'.join(s) + '\n' for s in sorok))


def fo():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--gyoker', required=True)
    p.add_argument('--tablak', action='store_true')
    p.add_argument('--ki', default=os.path.join(ITT, 'csere'))
    p.add_argument('--alap', help='a fejléc alap-commitja (alapesetben a --gyoker HEAD-je)')
    a = p.parse_args()
    gyoker = os.path.abspath(a.gyoker)
    BO, AL = modulok(gyoker)
    if a.tablak:
        folt_iras(gyoker, BO)
        return
    mintak, itelt = tabla_sorok(BO)
    for rel, sorok in ((BO.ALAKI_MINTAK_UT, mintak), (BO.ALAKI_ITELET_UT, itelt)):
        with open(os.path.join(gyoker, rel), encoding='utf-8') as f:
            van = set(f.read().split('\n'))
        if any('\t'.join(s) not in van for s in sorok):
            raise SystemExit('HIBA: az állapot %s táblájában nincsenek benne a mért sorok (--tablak, majd git apply)' % rel)
    ts = datetime.date.today().isoformat()
    with open(AL.__file__, 'rb') as f:
        szabaly_sha = hashlib.sha1(f.read()).hexdigest()[:12]
    commit = BO.commit_sha(gyoker, a.alap or 'HEAD')
    tablak = BO.Tablak(gyoker)
    jegyzek = BO.Jegyzek.betolt(gyoker)
    elso = BO.Allapot(tablak)
    mintatar, itelettar = elso._alaki_mintak(), elso._alaki_iteletek()

    cellak = collections.OrderedDict()
    egyeb_sorok = []
    for r in szotarak(ITT, 'jel_felretett.tsv'):
        kod = r['csoport']
        if kod in ('G0', 'G1', 'G2', 'G3', 'JAHVE'):
            cellak.setdefault((r['tabla'], r['kulcs'], r['mezo']), []).append(r)
        else:
            egyeb_sorok.append(r)

    cserek, nyit = [], []

    def nyitva(r, okkod, ok, elof=None):
        nyit.append([okkod, r['tabla'], r['kulcs'], r['mezo'], elof or r['elofordulas'], r['regi'], r['uj'], r['kornyezet'], ok])

    n = 0
    for (tabla, kulcs, mezo), sorok in cellak.items():
        allapot = BO.Allapot(tablak)
        allapot._mintak, allapot._iteletek = mintatar, itelettar
        ck = allapot.cellakulcs({'tabla': tabla, 'kulcs': kulcs, 'mezo': mezo})
        eredeti = allapot.cellaertek(ck)
        h = BO.cella_hash(eredeti)
        strong = BO.kulcs_bont(kulcs)['strong']
        for r in sorok:
            if r['cella_hash'] != h:
                raise SystemExit('HIBA: elavult jel_felretett.tsv (%s): futtasd a jelek.py-t ezen az állapoton' % kulcs)
            regi, uj = r['regi'], r['uj']
            jo = [p for p in BO.elofordulasok(eredeti, regi) if eredeti[max(0, p - 40):p + len(regi) + 30] == r['kornyezet']]
            k = int(r['kn'].split('/')[0])
            mind = BO.elofordulasok(eredeti, regi)
            if len(jo) > 1:
                jo = [x for x in jo if mind.index(x) == k - 1] or jo[:1]
            szoveg = allapot.cellaertek(ck)
            pozik = BO.elofordulasok(szoveg, regi)
            if not jo or jo[0] not in pozik:
                nyitva(r, 'atfedes', 'a hely a cella korábbi jelcseréi után nem azonosítható')
                continue
            elof = '%d/%d' % (pozik.index(jo[0]) + 1, len(pozik))
            sor = {'tabla': tabla, 'kulcs': kulcs, 'mezo': mezo, 'elofordulas': elof, 'regi': regi, 'uj': uj, 'ok': r['csoport'],
                   'tanuk': 'ALAKI::rovidites_jel', 'indok': INDOK, 'proveniencia': 'manual', 'cella_hash': h, '_sor': n + 1}
            korny = allapot.alaki_kornyezet('rovidites_jel', sor, ck)
            helyzet = None
            if korny:
                helyzet = next((x for x in AL.rovidites_helyek(szoveg, korny['cimszo'], korny.get('alap'))
                                if x[1] == jo[0] and x[3] == uj), None)
            uj_sorok, elut = BO.cserek_alkalmazasa(allapot, [sor], LANC, n + 1, jegyzek, kapu=True, nev='rovidites_jel',
                                                   elavulas=False)
            if elut:
                if helyzet is None:
                    ok = 'a kapu ezen a helyen nem ad ilyen szerkesztést'
                    kod = 'kapu_mas_hely'
                elif helyzet[0] in AL.TILTOTT_CSOPORTOK:
                    ok, kod = 'a kapu szerint tiltott helyzet', 'kapu_' + helyzet[0]
                elif not helyzet[4]:
                    ok, kod = 'a kapu szerint nincs tanú (%s)' % helyzet[0], 'kapu_nincs_tanu'
                elif helyzet[0] == 'G0':
                    ok, kod = 'G0: nincs saját igazolt vak ítélete', 'kapu_G0_itelet'
                else:
                    ok, kod = 'a %s csoportnak nincs elfogadott mintája ezen a nyelven' % helyzet[0], 'kapu_minta'
                nyitva(r, kod, '%s; %s' % (elut[0][1].split(':')[0], ok), elof)
                continue
            if helyzet is None:
                raise SystemExit('HIBA: a kapu elfogadta, de a csoportja nem olvasható: %s %s' % (kulcs, regi))
            n += len(uj_sorok)
            csoport, tanu = helyzet[0], helyzet[4]
            sor['ok'] = csoport
            sor['indok'] = '%s; csoport: %s; tanú: %s%s' % (
                INDOK, csoport, tanu, '' if csoport == r['csoport'] else '; a jelek.py csoportja: %s' % r['csoport'])
            sor['proveniencia'] = 'scope=%s %s | forras=jel_csere.py + jelek.py + alaki_szabalyok.py@%s | ts=%s' % (
                strong, NYELV[tabla], szabaly_sha, ts)
            sor['regi_proba'] = '-'
            cserek.append(sor)

    for r in egyeb_sorok:
        kod = r['csoport'].split(':')[0]
        nyitva(r, kod, 'a kapu ma nem fogadja: nincs hozzá alaki szabály (%s)' % r['csoport'])
    for r in szotarak(ITT, 'jel_nyitott.tsv'):
        m = GERESES.match(r['csoport'])
        if m:
            nyitva(r, m.group(1), r['csoport'])

    SZ = lap_szavak(gyoker)

    def lapok(kulcs):
        st = BO.kulcs_bont(kulcs).get('strong', '')
        return ';'.join('%s:%s' % x for x in sorted(SZ.get(st, {}).items())) or '—'

    nyit = sorted(([lapok(x[2])] + x for x in nyit), key=lambda x: (x[1], x[2], x[3], x[5], x[6]))
    os.makedirs(a.ki, exist_ok=True)
    ir(os.path.join(a.ki, 'rovidites_jel.tsv'),
       ['F241-KI23.7 rövidítőjel-cserék; alap-commit: %s; lánc: %s' % (commit, LANC),
        'proveniencia: scope=a teljes BDB, angol és magyar | forras=jel_csere.py (a beolvasztó kapuja) | ts=%s' % ts],
       FEJ, [[c[o] for o in FEJ] for c in cserek])
    ir(os.path.join(a.ki, 'rovidites_nyitva.tsv'),
       ['proveniencia: scope=a rövidítőjel (geres) nem írt helyei, I1 és J1; lapok: lap_nyitott.py szavak() | forras=jel_csere.py '
        '+ jel_nyitott.tsv + jel_felretett.tsv | alap=%s | ts=%s' % (commit, ts)], NFEJ, nyit)

    print('írható: %d sor, nyitva: %d sor' % (len(cserek), len(nyit)))
    for x, v in sorted(collections.Counter((c['ok'], NYELV[c['tabla']]) for c in cserek).items()):
        print('  ír   ', *x, v)
    for x, v in sorted(collections.Counter((s[1], NYELV[s[2]]) for s in nyit).items()):
        print('  nyit ', *x, v)
    print('a négy lap szavára eső nyitott sor: %d' % sum(s[0] != '—' for s in nyit))
    # tájékoztató (4. szabály): a korábbi láncok gerest mozdító tartalmi cseréi a jel-sorok celláiban
    mozd = set()
    for u in BO.szabvanyos_naplok(gyoker):
        nap = BO.Naplo.olvas(u)
        if nap.lanc == LANC or nap.fejmezok().get('fajta') == BO.SAJAT_SORNAPLO:
            continue
        mozd |= {(s['tabla'], tuple(sorted(BO.kulcs_bont(s['kulcs']).items())), s['mezo'], nap.lanc)
                 for s in BO._elo_sorok(nap.sorok)
                 if AL.szabaly_neve(s['tanuk']) is None and AL.geres_mozdult(s['regi'], s['uj'])}
    cel = collections.defaultdict(set)
    for t, k, m, lanc in mozd:
        cel[t, k, m].add(lanc)
    erint = collections.Counter(l for c in cserek for l in cel.get(
        (c['tabla'], tuple(sorted(BO.kulcs_bont(c['kulcs']).items())), c['mezo']), ()))
    print('írható sor olyan cellában, ahol korábbi lánc tartalmi cseréje gerest mozdított (lánconként): %s'
          % (dict(erint) or 'nincs'))


if __name__ == '__main__':
    fo()
