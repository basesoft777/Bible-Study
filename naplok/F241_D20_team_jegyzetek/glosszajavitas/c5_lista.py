"""C5-lista: a kiadott lapok régi (lexikon/) és új (lapgen-futás) változatának szakasz-glossza-különbsége. Használat: c5_lista.py <uj_konyvtar>"""
import sys, os, re, difflib
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
uj = sys.argv[1]
db = 0
for lap in ('TEREMT-001', 'TEREMT-002', 'HAMART-001', 'ISTENTISZT-001'):
    reg = os.path.join(R, 'lexikon', lap + '_TUDOMANYOS.md')
    ujf = [os.path.join(dp, f) for dp, _d, fs in os.walk(uj) for f in fs if f == lap + '_TUDOMANYOS.md']
    if not os.path.isfile(reg) or not ujf:
        print(lap, 'HIÁNYZIK (régi: %s, új: %s)' % (os.path.isfile(reg), bool(ujf))); continue
    a = open(reg, encoding='utf-8').read().split('\n'); b = open(ujf[0], encoding='utf-8').read().split('\n')
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal': continue
        for x, y in zip(a[i1:i2] + [''] * (j2 - i2 - (i2 - i1)), b[j1:j2] + [''] * (i2 - i1 - (j2 - j1))):
            db += 1
            print('%s\tRÉGI: %s\n%s\tÚJ:   %s' % (lap, x[:300], lap, y[:300]))
print('változott sor összesen:', db)
