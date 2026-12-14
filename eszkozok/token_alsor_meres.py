"""A lapi szótári alak szerinti alsor (DT-F241h7451, `konfig.HEBER_SZOTO_ALSOR`) várható hatása a lapok héber glosszáira,
lapgenerálás nélkül.

    python eszkozok/token_alsor_meres.py                 # a küszöböt elérő lapok (adat/lap_kuszob.tsv)
    python eszkozok/token_alsor_meres.py HAMART-001 ...  # a megnevezett motívumok

Motívumonként és héber Strongonként: a régi (B15 fősor) és az új magyar glossza; a leképezett Strongoknál a lapi lemma. Csak olvas.
"""
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))

from lapgen import bemenet, konfig  # noqa: E402
from lapgen.bemenet import motivum as motivum_be  # noqa: E402
from lapgen.bemenet import szavak  # noqa: E402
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
    if rovid.magyar is not None:
        return rovid.magyar.ertek
    return '[angol] ' + rovid.angol.ertek if rovid.angol is not None else '-'


def meres(motivum_kod):
    b = bemenet.Bemenet(GYOKER)
    motivum = MotivumId(motivum_kod)
    sorok = bemenet.b03_elofordulasok(b, motivum)
    karoli = bemenet.b07_karoli(b)
    vers_objektumok = tuple(dict.fromkeys(v for s in sorok for v in karoli.versek(s.igehely)))
    versek = [v.kod for v in vers_objektumok]
    strongok = []
    for s in sorok:
        for st in s.strongok:
            if st.heber and st not in strongok:
                strongok.append(st)
    regi = motivum_be.rovid_jelentes(b)
    uj = motivum_be.rovid_jelentes_motivumra(b, motivum)
    leképezett = {kod for kod, _szoto in konfig.HEBER_SZOTO_ALSOR}
    valtozott = 0
    print('## %s (versek: %d, héber Strong: %d)' % (motivum_kod, len(set(versek)), len(strongok)))
    for st in sorted(strongok, key=lambda x: x.kod):
        r, u = szoveg(regi.jelentes(st)), szoveg(uj.jelentes(st))
        valtozott += r != u
        szavazat = ''
        if st.kod in leképezett:
            szotari = szavak.kiejtes(b).szotari(st, vers_objektumok)
            szavazat = ' | lapi lemma: %s' % (szotari.alak.ertek if szotari is not None else '-')
        print('  %s %s: %s -> %s%s' % ('VÁLTOZIK' if r != u else 'változatlan', st.kod, r, u, szavazat))
    return valtozott


def main(argv):
    for kod in argv or kuszobos_lapok():
        meres(kod)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
