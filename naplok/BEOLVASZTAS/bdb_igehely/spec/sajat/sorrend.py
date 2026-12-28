import sys,os,re
sys.path.insert(0,os.path.expanduser('~/wt-f241-ki23-5-szal/naplok/BEOLVASZTAS/bdb_igehely'))
from kozos import *
import glob
n=0;p=set()
for f in glob.glob(ut('konkordancia/Macula_heber_*.tsv')):
    e=None
    for d in tsv(f):
        m=re.match(r'(\S+ \d+:\d+)!(\d+)',d['ref'])
        if not m: continue
        k=(m[1],int(m[2]))
        if e and e[0]==k[0] and k[1]<e[1]: p.add(k[0])
        e=k
print('versek, ahol a szósorszám visszalép:',len(p),sorted(p)[:8])
