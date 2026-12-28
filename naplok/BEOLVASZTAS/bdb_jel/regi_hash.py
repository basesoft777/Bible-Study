"""regi_hash.py — a `teszt_bdb_vers_jelentes.py` `REGI_OSZLOPOK_SHA256` állandójának újraszámolása a próbamásolat mai tábláján.

  python regi_hash.py --gyoker <próbamásolat>     # CSAK eldobható másolaton: a tesztfájlt átírja
A számítás a `test_regi_oszlopok_bajtra_azonosak` tesztévé: a tábla oszlopai a három újabb (`csoport`, `csoport_jel`,
`bizonyossag`) nélkül."""
import argparse
import hashlib
import os
import re
import sys

sys.dont_write_bytecode = True
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--gyoker', required=True)
a = p.parse_args()
MAPPA = os.path.join(os.path.abspath(a.gyoker), 'eszkozok', 'olvaso_szerver')
sys.path[:0] = [MAPPA, os.path.dirname(MAPPA)]
import bdb_vers_jelentes as V  # noqa: E402

with open(V.KI, encoding='utf-8', newline='') as f:
    sorok = [s for s in f.read().split('\n') if s and not s.startswith('#')]
fej = sorok[0].split('\t')
idx = [fej.index(k) for k in V.FEJ if k not in ('csoport', 'csoport_jel', 'bizonyossag')]
h = hashlib.sha256()
for s in sorok[1:]:
    m = s.split('\t')
    h.update(('\t'.join(m[j] for j in idx) + '\n').encode('utf-8'))
ut = os.path.join(MAPPA, 'teszt_bdb_vers_jelentes.py')
with open(ut, encoding='utf-8', newline='') as f:
    teszt = f.read()
uj, n = re.subn(r"(REGI_OSZLOPOK_SHA256 = ')[0-9a-f]{64}(')", lambda m: m.group(1) + h.hexdigest() + m.group(2), teszt)
if n != 1:
    sys.exit('HIBA: a REGI_OSZLOPOK_SHA256 %d helyen áll' % n)
with open(ut, 'w', encoding='utf-8', newline='') as f:
    f.write(uj)
print('REGI_OSZLOPOK_SHA256 = %s%s' % (h.hexdigest(), '' if uj != teszt else ' (nem változott)'))
