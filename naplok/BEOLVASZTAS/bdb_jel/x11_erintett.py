"""x11_erintett.py — az X11 vak mintájának azon tételei, amelyeknek a cellája a KI23.5 végleges listája után más (KI23.7 záró brief).

  python x11_erintett.py --gyoker <a végleges KI23.5-tel beírt próbamásolat>
Kimenet: x11_erintett.tsv. `kornyezet`: az ítélt tétel lapon látott környezete a mai cellában szó szerint áll-e (`azonos`), vagy
megváltozott (`uj_itelet_kell`). A populáció változott cellájú, nem ítélt helyei csak számként."""
import argparse
import collections
import re
import sys

from kozos import ITT, cella_hash, ir, szotarak

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--gyoker', required=True)
a = p.parse_args()
EN, FO = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
mai = {(EN, 'strong=%s|sorszam=%s' % (r['strong'], r['sorszam'])): r['szoveg'] for r in szotarak(a.gyoker, EN)}
for r in szotarak(a.gyoker, FO):
    if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu':
        mai[(FO, 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu' % (r['strong'], r['entry_id'], r['jelentes_szam']))] = r['forditas_hu']
pop = szotarak(ITT, 'x11_populacio.tsv')
hash_ = {(r['tabla'], r['kulcs']): r['cella_hash'] for r in pop}
valt = {k for k, h in hash_.items() if cella_hash(mai.get(k, '')) != h}
erintett = [r for r in pop if (r['tabla'], r['kulcs']) in valt]
kivul = [r for r in erintett if r['kornyezet'] not in re.sub(r'\s+', ' ', mai.get((r['tabla'], r['kulcs']), '')) and
         r['kornyezet'] not in mai.get((r['tabla'], r['kulcs']), '')]
print('populáció: %d hely; változott cellában: %d (%d cella); ebből megváltozott közvetlen környezetű: %d' % (
    len(pop), len(erintett), len(valt), len(kivul)))
for r in kivul:
    print('  környezet változott:', r['kulcs'], r['elofordulas'], r['regi'], '|', r['kornyezet'])
sorok, db = [], collections.Counter()
for r in szotarak(ITT, 'vak/kulcs_x11.tsv'):
    k = (EN if r['nyelv'] == 'angol' else FO, r['kulcs'])
    db['minta'] += 1
    if k not in valt:
        if k not in hash_:
            db['a populáción kívüli cella (kontroll)'] += 1
        continue
    t = mai.get(k, '')
    e, _, u = re.sub(r'\s+', ' ', r['lap_kornyezet']).partition('⟦')
    u = u.partition('⟧')[2]
    t1 = re.sub(r'\s+', ' ', t)
    i = t1.find(e.strip())
    j = t1.find(u.strip(), i + len(e.strip())) if i >= 0 else -1
    ok = i >= 0 and j >= 0 and j - i - len(e.strip()) <= 60
    db['változott cella, azonos környezet' if ok else 'változott cella, ÚJ ÍTÉLET KELL'] += 1
    sorok.append([r['azon'], r['nyelv'], r['minta'], r['strong'], r['kulcs'], r['elofordulas'], r['regi'], r['uj'],
                  'azonos' if ok else 'uj_itelet_kell', r['lap_kornyezet']])
ir('x11_erintett.tsv', 'az X11 vak mintájának a végleges KI23.5 után más cellájú tételei',
   ['azon', 'nyelv', 'minta', 'strong', 'kulcs', 'elofordulas', 'regi', 'uj', 'kornyezet_valtozasa', 'lap_kornyezet'], sorok,
   'x11_erintett.py + vak/kulcs_x11.tsv + x11_populacio.tsv')
print(dict(db))
for s in sorok:
    print('  ', s[:9])
