"""Csak olvasó próba: az ANTROP-001 B04-sorai közül melyik bukna a jelölés-leképezésen és az indoklásbontáson.
A generátor első bukásnál megáll; ez a próba soronként elkapja a BemenetHibát (kódot nem módosít)."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GYOKER = sys.argv[1]  # hívás: ~/py311/bin/python naplok/218C_ANTROP001_B04_proba.py <repó-gyökér>
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))

from lapgen import bemenet  # noqa: E402
from lapgen.bemenet import dontes as dontes_be  # noqa: E402
from lapgen.bemenet import olvasoi_indok as olvasoi_be  # noqa: E402
from lapgen.bemenet import vizsgalt as V  # noqa: E402
from lapgen.bemenet.jegyzek import BemenetHiba  # noqa: E402
from lapgen.bemenet.konyvek import b63_konyvek  # noqa: E402
from lapgen.ertekek import Dontes  # noqa: E402
from lapgen.szoveg import MotivumId  # noqa: E402

b = bemenet.Bemenet(GYOKER)
m = MotivumId('ANTROP-001')
konyvek = b63_konyvek(b)
olvasoi = olvasoi_be.b76_olvasoi_indoklasok(b, m)
tabla = dontes_be.jeloltnaplo_tabla(b, tovabbi=('dontes_ref',))
idx = {o: tabla.oszlop(o) for o in dontes_be._JELOLT_OSZLOPOK + ('dontes_ref',)}
n = hibas = 0
for sor in tabla.sorok:
    if sor[idx['id']] != m.kod or sor[idx['jelolt_tipus']] != V._ELOFORDULAS_JELOLT:
        continue
    if Dontes(sor[idx['dontes']]) not in (Dontes.ELUTASITVA, Dontes.NYITVA):
        continue
    n += 1
    ih = sor[idx['igehely']].strip()
    forras = sor[idx['forras_kereses']]
    fo = V._NAPLO_RX.split(forras.split(V._MEZO_ELVALASZTO)[0].strip())[0].strip()
    for lepes, f in (('jeloles', lambda: V._jeloles(b, fo, forras, konyvek, ih)),
                     ('indoklas', lambda: V._indoklas(b, olvasoi, sor[idx['indoklas']].partition(V._MEZO_ELVALASZTO)[0], ih))):
        try:
            f()
        except BemenetHiba as e:
            hibas += 1
            print('%s\t%s\t%s' % (ih, lepes, str(e)[:200]))
        except Exception as e:  # noqa: BLE001
            print('%s\t%s\tMÁS HIBA %s: %s' % (ih, lepes, type(e).__name__, str(e)[:160]))
print('vizsgált sor: %d, B04-hiba: %d' % (n, hibas))
try:
    print('a teljes vizsgalt_sorok:', len(V.vizsgalt_sorok(b, m)))
except BemenetHiba as e:
    print('a teljes vizsgalt_sorok BUKÁS:', str(e)[:200])
