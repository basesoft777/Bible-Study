"""futtat.py — a KI23.5 minden listája egy paranccsal, írás nélkül (F241). Kb. 5 perc, 2–3 GB; egyszerre egy példány.

  python naplok/BEOLVASZTAS/bdb_igehely/futtat.py
Környezet (elhagyható): KI235_GYOKER (a mért repó), PARDES_TANU_BDB, KI235_TS (nap), KI235_SCRATCH, KI235_ELSZAMOLAS.
A kézi és vak ítéletek (itelet_kezi.tsv, nevsor_kezi.tsv, vak/) megmaradnak; ami már nem illik, a nyitott.tsv „ELÁRVULT” sora.
A `vak_minta.py huz` / `huz2` NEM fut: új mintát húzna. A számok változását a listák git-diffje mutatja."""
import os
import subprocess
import sys

ITT = os.path.dirname(os.path.abspath(__file__))
for x in (['szorend.py'], ['igehely.py'], ['betu.py'], ['vak_minta.py', 'ertekel'], ['sorrend_diff.py'], ['valtozas.py'], ['nevsor.py']):
    print('==', *x, flush=True)
    if subprocess.run([sys.executable, '-B', os.path.join(ITT, x[0])] + x[1:], cwd=ITT).returncode:
        raise SystemExit('MEGÁLLT: ' + x[0])
print('KÉSZ')
