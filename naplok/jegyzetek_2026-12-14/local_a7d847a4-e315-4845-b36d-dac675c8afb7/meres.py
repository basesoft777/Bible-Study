"""F283 mérés: a lapon (TUDOMANYOS) az indoklás-szakaszok HF49/HF89/HF52 jelei, a nyomfájl alapján."""
import sys, re, collections
sys.stdout.reconfigure(encoding='utf-8')
d = sys.argv[1]
reszlet = '--reszlet' in sys.argv
STR = re.compile(r'(?<![\w])[HG]\d{3,4}[a-z]?(?!\w)')
TOBB = re.compile(r'ezekben a versekben|a versekben|bennük|e versekben', re.I)
HF52 = re.compile(r'lexémalist', re.I)
def jegyzet(lap, sor, betu):
    i = sor
    while i < len(lap) and (lap[i].startswith('|') or not lap[i].strip()):
        i += 1
    while i < len(lap) and (lap[i].startswith('(') or not lap[i].strip()):
        if lap[i].startswith('(%s) ' % betu):
            return lap[i]
        i += 1
    return ''
KULCS = {'proza:indoklas_kh', 'proza:olvasoi_indoklas'}
for azon in ('TEREMT-001', 'HAMART-001', 'ISTENTISZT-001'):
    lap = open('%s/%s_TUDOMANYOS.md' % (d, azon), encoding='utf-8').read().split('\n')
    spans = collections.defaultdict(list)
    for s in open('%s/%s_nyom.tsv' % (d, azon), encoding='utf-8').read().split('\n')[1:]:
        c = s.split('\t')
        if len(c) < 14 or c[0] != 'hely' or c[1] != 'TUDOMANYOS' or c[8] not in KULCS:
            continue
        spans[int(c[2])].append((c[8], c[13]))
    db = collections.Counter(); peld = collections.defaultdict(list)
    for sor, sp in sorted(spans.items()):
        sz = ' '.join(t for _k, t in sp)
        sz = re.sub(r'<sup class="strong"[^>]*>[^<]*</sup>', '', sz)
        sz = re.sub(r'\]\(/szo/[^)]*\)', ']', sz)
        line = lap[sor - 1]
        cellak = [x.strip() for x in line.split('|')] if line.startswith('|') else []
        csoport = len(cellak) > 2 and ('versből' in cellak[2] or any(
            'versből' in jegyzet(lap, sor, b) for b in re.findall(r'\(([a-z]+)\)', cellak[2])))
        jel = []
        if STR.search(sz): jel.append('HF49')
        if TOBB.search(sz) and cellak and not csoport: jel.append('HF89')
        if HF52.search(sz): jel.append('HF52')
        for j in jel:
            db[j] += 1; peld[j].append(sor)
    print(azon, 'indoklás-sor:', len(spans), dict(db))
    if reszlet:
        for j, v in peld.items():
            print('  ', j, v)
