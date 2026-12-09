"""K25 (csak olvasó mérés): az ANTROP-001 3. szakaszának kapuja (1730 ≠ 1729). A forráscsoportok versszáma soronként
(`kizart._suly`: nem csoportos sornál len(s.versek), a tartomány kibontva) és a vizsgálat modellje (`vizsgalat.szamit`:
a versek egyszer, a motívum versei nélkül). Kiírja azokat a nem csoportos sorokat, amelyeknek verse a motívum verse,
vagy más sorban is áll (kétszer számít).
Hívás: ~/py311/bin/python k25_meres.py <repó-gyökér> [motívum]"""
import collections
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
GYOKER = sys.argv[1]
MOTIVUM = sys.argv[2] if len(sys.argv) > 2 else 'ANTROP-001'
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))

from lapgen import bemenet  # noqa: E402
from lapgen.fo import Kornyezet, Mod  # noqa: E402
from lapgen.szoveg import MotivumId  # noqa: E402
from lapgen.bemenet import vizsgalt as vizsgalt_be  # noqa: E402
from lapgen.szamitas import vizsgalat, kizart  # noqa: E402

m = MotivumId(MOTIVUM)
b = bemenet.Bemenet(GYOKER)
korny = Kornyezet(b, m, Mod.MUNKA)
v = vizsgalat.szamit(korny)
egyedi = dict(v.csoport_egyedi)
sorok = vizsgalt_be.vizsgalt_sorok(b, m)
bent = set(v.bent_versek) if hasattr(v, 'bent_versek') else set()
print('# vizsgalat: bent=%d csoport=%d egyen=%d nyitva=%d (kizárt+nyitott=%d)'
      % (v.bent, v.csoport, v.egyen, v.nyitva, v.csoport + v.egyen + v.nyitva))
csoportonkent = collections.Counter()
vers_sorai = collections.defaultdict(list)
for s in sorok:
    n = kizart._suly(s, egyedi)
    csoportonkent[s.csoport] += n
    if s.jeloles.csoport_versszam is None:
        for vers in s.versek:
            vers_sorai[vers].append(s.igehely.kod)
print('# forráscsoportok: %s; összesen %d' % (dict((str(k), n) for k, n in csoportonkent.items()),
                                               sum(csoportonkent.values())))
print('# a bent_versek típusa: %s, elemszám %d' % (type(getattr(v, 'bent_versek', None)).__name__, len(bent)))
print('vers\tsorok\tbent-e')
for vers, kodok in sorted(vers_sorai.items(), key=lambda x: str(x[0])):
    if len(kodok) > 1 or vers in bent:
        print('%s\t%s\t%s' % (vers, ', '.join(kodok), 'igen' if vers in bent else 'nem'))

# a SZERKESZTOI (és minden nem KERESES) csoport sorai részletesen, és hogy versük áll-e más sorban / csoport tagjai közt
print('# nem KERESES csoportú sorok:')
for s in sorok:
    if str(s.csoport) != 'VizsgaltCsoport.KERESES':
        print('%s\tcsoport=%s\tdontes=%s\tversek=%s\tcsoport_versszam=%s\tsuly=%d\tindok=%s' % (
            s.igehely.kod, s.csoport, getattr(s, 'dontes', None), [str(x) for x in s.versek],
            s.jeloles.csoport_versszam, kizart._suly(s, egyedi), str(getattr(s, 'indok', ''))[:120]))
        for vers in s.versek:
            masik = [t.igehely.kod for t in sorok if t is not s and vers in t.versek]
            print('\t%s: más sorban: %s; bent: %s' % (vers, masik, vers in bent))

print('# minden nem csoportos sor: igehely, csoport, döntés, ok-címke, versek')
n = 0
for s in sorok:
    if s.jeloles.csoport_versszam is None:
        n += len(s.versek)
        print('%s\t%s\t%s\t%s\t%s' % (s.igehely.kod, str(s.csoport).split('.')[-1], getattr(s, 'dontes', None),
                                      s.ok.cimke.ertek if getattr(s, 'ok', None) is not None else None,
                                      [str(x) for x in s.versek]))
print('# nem csoportos versek összesen: %d; v.egyen=%d, v.nyitva=%d; egyen_okok=%s' % (
    n, v.egyen, v.nyitva, [(o.ok, o.versszam) for o in v.egyen_okok]))
print('# csoportos sorok egyedi összege: %d; v.csoport=%d' % (sum(egyedi.values()), v.csoport))
