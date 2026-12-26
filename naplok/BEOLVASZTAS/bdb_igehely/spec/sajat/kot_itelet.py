"""A KOT csoport egyenkénti ítélete (gazda, 2026-12-24) a vak/itelet_kotes.tsv-be."""
import os, sys
M = os.path.expanduser('~/wt-f241-ki23-5-szal') + '/naplok/BEOLVASZTAS/bdb_igehely'
sys.path.insert(0, M); os.environ.setdefault('KI235_TS', '2026-12-24')
from kozos import itt, ir
NY = {'H1878': 'a szóhatár jó, de a mai pontozás elcsúszott (יְדַשְּׁנֶהֶ): a csere torz alakot írna',
      'H3014': 'a rafe a Sefariában is a מ-en áll: a mai alak jó', 'H4210': 'a kihagyásjel (֗֗֗) rossz helyen áll, a teljes helyes alak nem igazolt'}
ki = [['KOT', d['strong'], d['sorszam'], d['mai'], d['uj'], 'nyitva' if d['strong'] in NY else 'igazolt',
       NY.get(d['strong'], 'egyenként megnézve: a Sefaria és a vers szóhatára azonos, a betűsor változatlan'), d['nyelv']]
      for d in itt('kotes_osszes.tsv') if d['csoport'] == 'KOT']
ir('vak/itelet_kotes.tsv', 'a két tanús kötéshelyek egyenkénti ítélete (nem vak, a gazda)', ['adat/bdb_szakaszok.tsv'],
   ['csoport', 'strong', 'sorszam', 'regi', 'uj', 'itelet', 'indok', 'azon'], ki)
import collections; print(collections.Counter(x[5] for x in ki))
