"""Mérés: az új (`vizsgalt._jeloles`) és a régi (`szerep_kizart.jeloles_oka`) besoroló minden elutasított/nyitott
előfordulás-jelöltsoron. Kimenet: TSV (fájlsor, id, igehely, új eredmény, régi eredmény)."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
GYOKER = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))

from lapgen import bemenet  # noqa: E402
from lapgen.bemenet import vizsgalt as V  # noqa: E402
from lapgen.bemenet.jegyzek import BemenetHiba  # noqa: E402
from lapgen.bemenet.konyvek import b63_konyvek  # noqa: E402
import szerep_kizart as SZK  # noqa: E402


def _r(x):
    if x is None:
        return '-'
    if hasattr(x, '__slots__'):
        return '%s(%s)' % (type(x).__name__, ','.join('%s=%s' % (s, _r(getattr(x, s, None))) for s in x.__slots__))
    if isinstance(x, tuple):
        return '(' + ','.join(_r(e) for e in x) + ')'
    if hasattr(x, 'value'):
        return str(x.value)
    if hasattr(x, 'ertek'):
        return str(x.ertek)
    return str(x)


b = bemenet.Bemenet(GYOKER)
konyvek = b63_konyvek(b)
with open(os.path.join(GYOKER, 'adat', 'jeloltek.tsv'), encoding='utf-8') as f:
    sorok = f.read().split('\n')
h = next(i for i, s in enumerate(sorok) if not s.startswith('#'))
fej = sorok[h].split('\t')
ix = {n: i for i, n in enumerate(fej)}
for n, sor in enumerate(sorok[h + 1:], start=h + 2):
    if not sor.strip() or sor.startswith('#'):
        continue
    m = sor.split('\t')
    if m[ix['jelolt_tipus']] != 'elofordulas' or m[ix['dontes']] not in ('elutasítva', 'nyitva'):
        continue
    forras = m[ix['forras_kereses']]
    fo = V._NAPLO_RX.split(forras.split(V._MEZO_ELVALASZTO)[0].strip())[0].strip()
    try:
        cs, j, g = V._jeloles(b, fo, forras, konyvek, m[ix['igehely']].strip())
        uj = '%s|%s|%s' % (_r(cs), _r(j), _r(g))
    except BemenetHiba as e:
        uj = 'HIBA: ' + str(e)[:110]
    try:
        regi = ' / '.join(SZK.jeloles_oka(forras))
    except SZK.BeNemSorolhato as e:
        regi = 'HIBA'
    print('\t'.join((str(n), m[ix['id']], m[ix['igehely']], uj, regi)))
