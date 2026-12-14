"""A tokenenkénti alsor-szavazás (DT-F241h7451) várható hatása a lapok héber glosszáira, lapgenerálás nélkül.

    python eszkozok/token_alsor_meres.py                 # a küszöböt elérő lapok (adat/lap_kuszob.tsv)
    python eszkozok/token_alsor_meres.py HAMART-001 ...  # a megnevezett motívumok

Motívumonként és héber Strongonként: a régi (B15 fősor) és az új (tokenalsor szerinti) magyar glossza, a szavazatok,
és az egyértelműtlen esetek (döntetlen, nincs fejegyezés, a fősor mint tartalék). Csak olvas.
"""
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))

from lapgen import bemenet  # noqa: E402
from lapgen.bemenet import motivum as motivum_be  # noqa: E402
from lapgen.bemenet.token_alsor import FO, NINCS_FEJ, token_alsor  # noqa: E402
from lapgen.szoveg import MotivumId  # noqa: E402


def kuszobos_lapok():
    """A küszöböt elérő motívumok az `adat/lap_kuszob.tsv`-ből (split('\\t'), a csv modul nem használható)."""
    ki = []
    with open(os.path.join(GYOKER, 'adat', 'lap_kuszob.tsv'), encoding='utf-8') as f:
        for sor in f.read().split('\n'):
            m = sor.split('\t')
            if len(m) > 2 and not sor.startswith('#') and m[2] == 'igen':
                ki.append(m[0])
    return ki


def szoveg(rovid):
    return rovid.magyar.ertek if rovid.magyar is not None else ('[angol] ' + rovid.angol.ertek if rovid.angol is not None else '-')


def meres(motivum_kod):
    b = bemenet.Bemenet(GYOKER)
    motivum = MotivumId(motivum_kod)
    sorok = bemenet.b03_elofordulasok(b, motivum)
    karoli = bemenet.b07_karoli(b)
    versek = [v.kod for s in sorok for v in karoli.versek(s.igehely)]
    strongok = []
    for s in sorok:
        for st in s.strongok:
            if st.heber and st not in strongok:
                strongok.append(st)
    regi = motivum_be.rovid_jelentes(b)
    uj = motivum_be.rovid_jelentes_motivumra(b, motivum)
    ta = token_alsor(b)
    valtozas, egyertelmutlen, valtozatlan = [], [], 0
    for st in sorted(strongok, key=lambda x: x.kod):
        sz = ta.szavaz(st.kod, versek)
        r, u = szoveg(regi.jelentes(st)), szoveg(uj.jelentes(st))
        szav = ', '.join('%s=%d' % kv for kv in sz.szavazatok.most_common()) or '-'
        if r != u:
            valtozas.append((st.kod, r, u, szav, sz.fo, sz.nyertes))
        else:
            valtozatlan += 1
        gyanus = sz.kimenetek.get(NINCS_FEJ, 0)
        dontetlen = bool(sz.szavazatok) and sz.nyertes is None
        if gyanus or dontetlen or sz.kimenetek.get(FO, 0):
            egyertelmutlen.append((st.kod, dict(sz.kimenetek), szav, 'döntetlen' if dontetlen else ''))
    print('## %s (versek: %d, héber Strong: %d, változatlan: %d, változik: %d)'
          % (motivum_kod, len(set(versek)), len(strongok), valtozatlan, len(valtozas)))
    for kod, r, u, szav, fo, nyertes in valtozas:
        print('  VÁLTOZIK %s: %s -> %s | szavazat: %s | fősor: %s, nyertes: %s' % (kod, r, u, szav, fo, nyertes))
    for kod, kim, szav, dt in egyertelmutlen:
        print('  EGYÉRTELMŰTLEN %s: kimenetek %s | szavazat: %s %s' % (kod, kim, szav, dt))
    return len(valtozas)


def main(argv):
    lapok = argv or kuszobos_lapok()
    for kod in lapok:
        meres(kod)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
