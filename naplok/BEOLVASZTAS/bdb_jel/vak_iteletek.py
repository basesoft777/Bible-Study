"""vak_iteletek.py — a kiértékelt vak lapok (`vak/eredmeny_jel*.tsv`, `vak/eredmeny_x11.tsv`) ítéletei egy helyen. A kulcs (kulcs, elofordulas, régi, új),
és az ítélet csak azonos környezetű helyre érvényes (a cella azóta változhatott). A kontroll nem számít."""
import glob
import os
import subprocess

from kozos import ITT, REPO, szotarak

REGI_COMMIT = 'ad8756879'        # az 1–3. és 5. lap listái (a környezet onnan); a 6–7. lap eredménye maga hordozza


def iteletek():
    """{(kulcs, elofordulas, regi, uj): (helyes?, környezet)}."""
    r = subprocess.run(['git', 'show', '%s:naplok/BEOLVASZTAS/bdb_jel/jel_valtozasok.tsv' % REGI_COMMIT], cwd=REPO,
                       capture_output=True, check=True).stdout.decode('utf-8').split('\n')
    sorok = [x.split('\t') for x in r if x and not x.startswith('#')]
    regi = {}
    for x in sorok[1:]:
        d = dict(zip(sorok[0], x))
        regi[(d['kulcs'], d['elofordulas'], d['regi'], d['uj'])] = d['kornyezet']
    ki = {}
    for f in sorted(glob.glob(os.path.join(ITT, 'vak', 'eredmeny_jel*.tsv')) + glob.glob(os.path.join(ITT, 'vak', 'eredmeny_x11.tsv'))):
        for x in szotarak(ITT, f):
            if x['kontroll'] == 'igen':
                continue
            k = (x['kulcs'], x['elofordulas'], x['regi'], x['uj'])
            korny = x.get('kornyezet') or regi.get(k)
            if korny is not None:
                ki[k] = (x['egyezik'] == 'igen' and ki.get(k, (True,))[0], korny)
    return ki
