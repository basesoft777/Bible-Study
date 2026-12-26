"""tilto_folt.py — a `folt/tilto_lekerult.patch`: a két tanúval igazolt jelöltek tiltósorainak levétele (F241 KI23.5; írás nélkül).

  python naplok/BEOLVASZTAS/bdb_igehely/tilto_folt.py        (előtte: csere_ir.py)

A `csere/tilto_kerdes.tsv` `dontes` = `lekerül…` sorai alapján (DT-F241kibdbd 1. pontja): a sorok lekerülnek a tiltólistáról
(`bdb_pr/elutasitott_cserek.tsv`), a `listak/tilto_lekerult.tsv`-be kerülnek a két tanúval (SEFARIA_BDB, TAHOT) és a ma álló
alakkal, az `atemelt_naplok.tsv` pedig a tiltólista új lenyomatát kapja. A közös fájlokat nem írja: csak a foltot, amely
a csere-lista (`csere/ki23_5.tsv`) ELÉ alkalmazandó (a gazda 1. döntése, 2026-12-24). Az alap a `KI235_ALAP` gyökér (a mi águnk +
a KI23.18 kódága)."""
import difflib
import hashlib
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from kozos import ITT, REPO, itt
sys.path.insert(1, os.path.join(REPO, 'eszkozok', 'beolvaszto'))
import beolvaszt as BO  # noqa: E402

A = BO.ATEMELT
LEKERULT = 'naplok/BEOLVASZTAS/bdb_pr/listak/tilto_lekerult.tsv'


ALAP_GYOKER = os.environ.get('KI235_ALAP') or os.path.join(os.path.expanduser('~/.pardes/ki23_5'), 'proba9', 'alap')


def olvas(rel):
    with open(os.path.join(ALAP_GYOKER, *rel.split('/')), 'rb') as f:
        return f.read().replace(b'\r\n', b'\n').decode('utf-8')


def diff(rel, regi, uj):
    ki = []
    for s in difflib.unified_diff(regi.splitlines(True), uj.splitlines(True), 'a/' + rel, 'b/' + rel):
        ki.append(s if s.endswith('\n') else s + '\n\\ No newline at end of file\n')
    return ''.join(ki)


def futtat():
    tilto, hiba = BO.tiltolista(REPO)
    if hiba:
        raise SystemExit('HIBA: tiltólista: ' + hiba)
    lista = {str(t['_sor']): t for t in tilto}
    le = {}
    for x in itt('csere/tilto_kerdes.tsv'):
        if x['dontes'].startswith('lekerül'):
            for n in x['tilto_sorok'].split(' | '):
                le.setdefault(n, x)
    T0, L0, J0 = olvas(A.TILTO), olvas(LEKERULT), olvas(A.JEGYZEK_UT)
    sorok = T0.split('\n')
    ki_sorok, uj_le = set(), []
    for n, x in sorted(le.items(), key=lambda y: int(y[0])):
        t = lista[n]
        s = '\t'.join(t[o] for o in A.TILTO_OSZLOPOK)
        if sorok.count(s) != 1:
            raise SystemExit('HIBA: a tiltósor nem egyértelmű: %s' % n)
        ki_sorok.add(s)
        strong = dict(y.partition('=')[::2] for y in t['kulcs'].split('|'))['strong']
        ok = 'két tanúval igazolva (F241 KI23.5); korábbi ok: %s; ma: %s; tanuk: %s ;; %s' % (
            t['ok'], t['regi'], x['tanu_1'], x['tahot_tanu'])
        uj_le.append('\t'.join([strong, 'magyar' if t['tabla'].endswith('forditasok.tsv') else 'angol', t['regi'], t['uj'], ok,
                                '-', t['tabla'], t['kulcs'], t['mezo']]))
    T1 = '\n'.join(s for s in sorok if s not in ki_sorok)
    L1 = L0 + ''.join(s + '\n' for s in uj_le)
    b = T1.encode('utf-8')
    j = [s.split('\t') for s in J0.split('\n')]
    fej = next(i for i, s in enumerate(j) if s[0] == 'lanc')
    for o, v in (('tilto_bajt', str(len(b))), ('tilto_sha1', hashlib.sha1(b).hexdigest())):
        j[fej + 1][j[fej].index(o)] = v
    J1 = '\n'.join('\t'.join(s) for s in j)
    with open(os.path.join(ITT, 'folt', 'tilto_lekerult.patch'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(diff(A.TILTO, T0, T1) + diff(LEKERULT, L0, L1) + diff(A.JEGYZEK_UT, J0, J1))
    print('  -> folt/tilto_lekerult.patch: %d tiltósor kerül le (%d jelölt)' % (
        len(uj_le), sum(x['dontes'].startswith('lekerül') for x in itt('csere/tilto_kerdes.tsv'))))


if __name__ == '__main__':
    futtat()
