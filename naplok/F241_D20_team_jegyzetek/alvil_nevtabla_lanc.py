"""ALVIL-001 névtábla-lánc (DT-F241tm12 folytatása): a lapgen a gépsorban fut; ha a megállás egy ALVIL-001-es ok hiányzó
`ok_cella`/`ok_leiras_cella` sora, és a cella a már adatban álló B56-címke, ill. -megjegyzés cellaalakja (nyelv.py:152/:175),
a sort beírja, és újrafuttat. Minden más megállásnál leáll. Új mondatot nem ír.
Használat: python alvil_nevtabla_lanc.py <kimeneti könyvtár> <napló>"""
import os
import re
import subprocess
import sys
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ki, naplo = sys.argv[1], sys.argv[2]
OKOZO = {'szótári összevető hely, a szó nem áll benne': 'külön sor', 'a Septuaginta többlete, a héberben nincs seól': 'külön sor'}
ALKALMATLAN = {'más szó a Károli-fordításban'}   # a megjegyzés belső jelölés (blokk-sor, Károli-háló): itt megáll
RX = re.compile(r'BUKÁS \(ALVIL-001\): a névtáblában nincs `(ok_cella|ok_leiras_cella)` sor ehhez az elutasítási okhoz: (.+)$')


def b56():
    d = {}
    for l in open('adat/elutasitasi_okok.tsv', encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) > 4 and f[1] == 'ALVIL-001':
            d[re.sub(r'\s*\(összesítő sor\)\s*$', '', f[3])] = f[4]
    return d


def ir(tipus, cimke, szoveg):
    q = 'adat/olvasoi_nevtabla.tsv'
    b = open(q, 'rb').read()
    assert b.endswith(b'\n') and ('%s\t%s\t' % (tipus, cimke)).encode() not in b
    mi = 'címkéje' if tipus == 'ok_cella' else 'megjegyzése'
    eredet = ('az elutasítási ok %s (adat/elutasitasi_okok.tsv) cellakezdő alakban (DT-F241tm12 folytatása, az ALVIL-001 névtábla-lánca)' % mi)
    open(q, 'wb').write(b + ('\t'.join([tipus, cimke, szoveg, eredet]) + '\n').encode('utf-8'))


with open(naplo, 'a', encoding='utf-8') as n:
    for kor in range(1, 9):
        p = subprocess.run([sys.executable, 'eszkozok/gepsor.py', 'futtat', '--kizarolagos', '--leiras',
                            'forras: ALVIL-001 nevtabla-lanc %d (d20-team)' % kor, '--', sys.executable, 'eszkozok/general.py',
                            '--cel', 'lexikon2', '--id', 'ALVIL-001', '--kimenet', ki], capture_output=True, text=True, encoding='utf-8')
        buk = [l.strip() for l in (p.stdout + p.stderr).split('\n') if 'BUKÁS' in l]
        if p.returncode == 0 and not buk:
            n.write('kör %d: LEFUTOTT (kilépés 0)\n' % kor); break
        m = RX.search(buk[0]) if buk else None
        if not m:
            n.write('kör %d: MEGÁLL, más megállás: %s\n' % (kor, buk[0] if buk else 'kilépés %d' % p.returncode)); break
        tipus, cimke = m.group(1), m.group(2).strip()
        d = b56()
        if cimke not in d or cimke in ALKALMATLAN:
            n.write('kör %d: MEGÁLL, nem írható: %s / %s\n' % (kor, tipus, cimke)); break
        forras = cimke if tipus == 'ok_cella' else d[cimke]
        szoveg = forras[:1].upper() + forras[1:]
        ir(tipus, cimke, szoveg)
        n.write('kör %d: BEÍRVA %s | %s | %s | %s\n' % (kor, tipus, cimke, szoveg, OKOZO.get(cimke, 'régi hiány')))
        n.flush()
