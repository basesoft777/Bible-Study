from k import *
VEG=str.maketrans('ךםןףץ','כמנפצ')
def mss(s):  # mássalhangzó + geres, szóköz/maqqéf ki; más jel -> |
    s=unicodedata.normalize('NFD',s)
    o=[]
    for c in s:
        if 'א'<=c<='ת': o.append(c.translate(VEG))
        elif c in '׳\'’' : o.append('׳') if c=='׳' else o.append('|')
        elif c in ' ־\u200e\u200f' or '\u0591'<=c<='\u05c7': continue
        else: o.append('|')
    return re.sub(r'\|+','|',''.join(o))
def runs(s): return [x for x in mss(s).split('|') if len(x.replace('׳',''))>=2]
if __name__=='__main__':
    d,rows=tahot()
    T_={v:''.join(mss(w[1]).replace('|','') for w in ws) for v,ws in d.items()}
    SE='|'.join(mss(x[1]) for x in sef())
    pickle.dump((T_,'|'.join(T_.values()),SE),open(S+'el9/idx.pkl','wb'))
    print(len(SE),sum(map(len,T_.values())))
