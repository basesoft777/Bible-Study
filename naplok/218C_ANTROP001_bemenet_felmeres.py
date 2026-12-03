"""Csak olvasó felmérés (F241.P4, gazda 16): az ANTROP-001 minden bemenet-olvasója és szakasz-számítása külön-külön,
minden hiba összegyűjtve. A generátor az első BemenetHibánál megáll; ez a próba hívásonként elkapja. Nem renderel,
nem ír a repóba, a kódhoz nem nyúl.

Hívás (a gép sorában): ~/py311/bin/python naplok/218C_ANTROP001_bemenet_felmeres.py <repó-gyökér> [motívum]
Kimenet (stdout, TSV): reteg  hivas  hibaosztaly  szoveg
"""
import inspect
import os
import sys
import traceback

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GYOKER = sys.argv[1]
MOTIVUM = sys.argv[2] if len(sys.argv) > 2 else 'ANTROP-001'
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))

import importlib  # noqa: E402
import pkgutil  # noqa: E402

from lapgen import bemenet, fo  # noqa: E402
from lapgen.bemenet.jegyzek import BemenetHiba  # noqa: E402
from lapgen.szoveg import MotivumId  # noqa: E402
import lapgen.bemenet as bemenet_csomag  # noqa: E402

m = MotivumId(MOTIVUM)
b = bemenet.Bemenet(GYOKER)
sorok = []


def rogzit(reteg, hivas, e):
    osztaly = type(e).__name__
    szoveg = ' '.join(str(e).split())
    hely = ''
    if not isinstance(e, BemenetHiba):
        tb = traceback.extract_tb(e.__traceback__)[-1]
        hely = ' [%s:%d]' % (os.path.relpath(tb.filename, GYOKER), tb.lineno)
    sorok.append((reteg, hivas, osztaly, szoveg[:400] + hely))


# 1. a bemenet-réteg b-függvényei, egyenként (a vers szerinti olvasók a számítási rétegben futnak)
bfuggvenyek = {}
for info in pkgutil.iter_modules(bemenet_csomag.__path__):
    modul = importlib.import_module('lapgen.bemenet.' + info.name)
    for nev, f in inspect.getmembers(modul, inspect.isfunction):
        if f.__module__ == modul.__name__ and nev[:1] == 'b' and nev[1:3].isdigit() and '_' in nev:
            bfuggvenyek[nev] = f
kihagyott = []
for nev in sorted(bfuggvenyek):
    f = bfuggvenyek[nev]
    parameterek = list(inspect.signature(f).parameters)
    try:
        if parameterek == ['b']:
            f(b)
        elif parameterek == ['b', 'motivum']:
            f(b, m)
        else:
            kihagyott.append('%s(%s)' % (nev, ', '.join(parameterek)))
    except Exception as e:  # noqa: BLE001
        rogzit('bemenet', nev, e)

# 2. a szakaszok számítása és kapuja, egyenként (a gyűjtő szakasz a sikeresek olvasásaival)
rend = fo.szakaszrend()
korny = fo.Kornyezet(b, m, fo.Mod.MUNKA)
tartalmi = {}
for leiro in rend.mind():
    if leiro.szamit is None:
        continue
    try:
        with b.figyel() as forrasok:
            modell = leiro.szamit(korny, dict(tartalmi)) if leiro.gyujto else leiro.szamit(korny)
    except Exception as e:  # noqa: BLE001
        rogzit('szamitas', leiro.azonosito, e)
        continue
    if leiro.kapu is not None:
        try:
            leiro.kapu(modell)
        except Exception as e:  # noqa: BLE001
            rogzit('szakaszkapu', leiro.azonosito, e)
    if leiro.nezet == fo.konfig.NEZET_TUDOMANYOS and (leiro.szamozott or leiro.alresz) and not leiro.gyujto:
        tartalmi[leiro.azonosito] = frozenset(forrasok)

# 3. a vers szerinti és a szakaszon belül elakadó olvasók soronként
from lapgen.bemenet import dontes as dontes_be  # noqa: E402
from lapgen.bemenet import motivum as M  # noqa: E402
from lapgen.bemenet import vizsgalt as V  # noqa: E402
from lapgen.bemenet.konyvek import b63_konyvek  # noqa: E402
from lapgen.bemenet import olvasoi_indok as olvasoi_be  # noqa: E402
from lapgen.ertekek import Dontes  # noqa: E402

try:
    mai = frozenset(s.kod for sor in bemenet.b03_elofordulasok(b, m) for s in sor.strongok)
    dontes_be.b05_teljesseg(b, m, mai)
except Exception as e:  # noqa: BLE001
    rogzit('bemenet', 'b05_teljesseg', e)

# B04 soronként (a jelölés-leképezés és az indoklásbontás; a `vizsgalt.vizsgalt_sorok` ciklusa hibagyűjtéssel)
konyvek = b63_konyvek(b)
olvasoi = olvasoi_be.b76_olvasoi_indoklasok(b, m)
tabla = dontes_be.jeloltnaplo_tabla(b, tovabbi=('dontes_ref',))
idx = {o: tabla.oszlop(o) for o in dontes_be._JELOLT_OSZLOPOK + ('dontes_ref',)}
for n, sor in enumerate(tabla.sorok, 3):   # a fájl 1. sora megjegyzés, a 2. a fejléc
    if sor[idx['id']] != m.kod or sor[idx['jelolt_tipus']] != V._ELOFORDULAS_JELOLT:
        continue
    if Dontes(sor[idx['dontes']]) not in (Dontes.ELUTASITVA, Dontes.NYITVA):
        continue
    ih = sor[idx['igehely']].strip()
    forras = sor[idx['forras_kereses']]
    fo_ = V._NAPLO_RX.split(forras.split(V._MEZO_ELVALASZTO)[0].strip())[0].strip()
    for nev, f in (('jeloles', lambda: V._jeloles(b, fo_, forras, konyvek, ih)),
                   ('indoklas', lambda: V._indoklas(b, olvasoi, sor[idx['indoklas']].partition(V._MEZO_ELVALASZTO)[0], ih))):
        try:
            f()
        except Exception as e:  # noqa: BLE001
            rogzit('B04 sor', 'jeloltek.tsv:%d %s (%s)' % (n, ih, nev), e)

# B47 soronként: a kézi rések proveniencia-sorai (a `motivum.kezi_res` ciklusa hibagyűjtéssel)
utvonalak = M._jegyzek_utvonalak(b)
for res, torzs in M.b47_resek(b, m).items():
    for n, r in enumerate(torzs.split('\n'), 1):
        p = M._PROV_SOR_RX.match(r)
        if not p:
            continue
        try:
            M._forrassor_bemenetei(b, p.group(1), utvonalak)
        except Exception as e:  # noqa: BLE001
            rogzit('B47 sor', 'rés %s, %d. sor' % (res, n), e)
    try:
        M.kezi_res(b, m, res)
    except Exception as e:  # noqa: BLE001
        rogzit('B47 rés', res, e)

print('reteg\thivas\thibaosztaly\tszoveg')
for s in sorok:
    print('\t'.join(s))
print('# b-függvény: %d, ebből kihagyva (vers szerinti paraméter): %s' % (len(bfuggvenyek), ', '.join(kihagyott)))
print('# szakasz: %d; hiba összesen: %d' % (sum(1 for x in rend.mind() if x.szamit is not None), len(sorok)))
