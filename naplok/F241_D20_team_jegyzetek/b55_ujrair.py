"""A B55 újraírása megálló kapuval (DT-F241tmc (2)): az új tábla (a szotari_alak_epit.py kimenete) csak akkor kerül a helyére, ha
a sorok kulcshalmaza azonos, a változott sorok száma pontosan VART, és a változott kulcsok az előzetesen mért 1123-as halmaz
részei, a 7 kizárt alak nélkül. Használat: python b55_ujrair.py <új tábla> <az 1123-as mérés táblája>"""
import shutil
import sys
sys.stdout.reconfigure(encoding='utf-8')
VART = 1116
KIZART = {'félszemmel', 'figyelemmel', 'ismeretekkel', 'sártökkel', 'karommal', 'öveddel', 'étkemmel'}
CEL = 'adat/szoto/karoli_szotari_alak.tsv'


def beolvas(p):
    d = {}
    for l in open(p, encoding='utf-8').read().split('\n'):
        if not l or l.startswith('#') or l.startswith('alak\t'):
            continue
        f = l.split('\t')
        d[f[0]] = f[1:]
    return d


regi, uj, meres = beolvas(CEL), beolvas(sys.argv[1]), beolvas(sys.argv[2])
if set(regi) != set(uj):
    sys.exit('MEGÁLL: a kulcshalmaz eltér (%d / %d)' % (len(regi), len(uj)))
valt = {k for k in regi if regi[k] != uj[k]}
vart = {k for k in regi if regi[k] != meres[k]} - KIZART
if len(valt) != VART or valt != vart:
    sys.exit('MEGÁLL: %d sor változott (várt: %d); eltérés a várt halmaztól: %d' % (len(valt), VART, len(valt ^ vart)))
shutil.copyfile(sys.argv[1], CEL)
print('RENDBEN: %s újraírva, %d változott sor' % (CEL, len(valt)))
