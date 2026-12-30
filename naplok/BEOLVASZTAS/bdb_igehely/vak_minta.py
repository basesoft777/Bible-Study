"""vak_minta.py — vak minta és kiértékelés a KI23.5 csoportjaihoz (F241; írás nélkül).

  python vak_minta.py huz         a kérdőívek a KI235_SCRATCH/vak mappába (repón kívül), a kulcs a vak/kulcs.tsv-be
  python vak_minta.py huz2       2. kör: csak a szórend csoportjai, új mag, a szabály szigorítása után (vak/kulcs2.tsv)
  python vak_minta.py ertekel     a KI235_SCRATCH/vak/valasz_*.tsv és a kulcs alapján vak/itelet_vak.tsv és vak/eredmeny.tsv

A `huz` új mintát húz és felülírja a kulcsot: csak új olvasóval futtasd. Az olvasó csak a kérdőívet látja: két alak (1/2) véletlen
sorrendben, azonos írásmóddal (a rövidítésjel mindkettőben a szó végén), a tanúk ítélete és a mai alak megnevezése nélkül. Köztük
kontrollsorok állnak, ahol a mai alak a jó. Az ítélet kulcsa tartalmi (csoport, Strong, szakasz, régi, új)."""
import collections
import glob
import os
import random
import re
import sys

from kozos import (G, ITT, SCRATCH, helyek, ir, itt, macula, pv, st, szakaszok, tsv, vaz)
from szorend import IRASJEL, LATIN, ZAROJEL, atomok, lap, mai_alak, vizsgal
import igehely as IG

VAK = os.path.join(SCRATCH, 'vak')
MAG = 20261223
LEMMA = {}
for _d in tsv('konkordancia/Strong_szotar.tsv'):
    LEMMA[_d.get('strong') or next(iter(_d.values()))] = ' | '.join(list(_d.values())[1:4])[:110]


def vers(v):
    if not v:
        return '-'
    w = macula().get(v)
    return '%s: %s' % (st(v), ' '.join(''.join(m[2] for m in x) for x in w)[:420]) if w else '%s: (ilyen vers nincs)' % st(v)


def rendben(uj, F):
    """A mai sorrend az új alak szavaival: a két lehetőség csak a rendben különbözik."""
    sz = collections.defaultdict(list)
    for v, a, b in atomok(uj):
        sz[v].append(uj[a:b])
    ki = []
    for v, a, b in atomok(F):
        ki.append(sz[v].pop(0))
    return ' '.join(ki)


def kornyezet(strong, sorszam, alak, k, elott=150, utan=110):
    t = szakaszok()[strong][sorszam]['szoveg']
    p = helyek(t, alak)[k - 1]
    return (t[max(0, p - elott):p] + ' ⟦ ? ⟧ ' + t[p + len(alak):p + len(alak) + utan]).replace('\n', ' ')


def huz(kor=1):
    r = random.Random(MAG + kor - 1)
    volt = {(d['strong'], d['sorszam'], d['regi']) for d in itt('vak/kulcs.tsv')} if kor == 2 else set()
    os.makedirs(VAK, exist_ok=True)
    os.makedirs(os.path.join(ITT, 'vak'), exist_ok=True)
    for f in glob.glob(VAK + '/*') if kor == 1 else []:
        os.remove(f)
    irh = {(m.group(1), m.group(2), d['regi'], d['uj']) for d in itt('valtozas.tsv') if 'szakaszok' in d['tabla']
           for m in [re.match(r'strong=(\w+)\|sorszam=(\d+)', d['kulcs'])]}
    SZ = [d for d in itt('szorend_osszes.tsv') if d['csoport'] in ('SZ2', 'SZS', 'SZSH', 'SZV', 'SZ87')]
    jo = [d for d in SZ if (d['csoport'] == 'SZSH' or (d['strong'], d['sorszam'], d['mai'], d['uj']) in irh) and (d['strong'], d['sorszam'], d['mai']) not in volt]
    val = []

    def vesz(nev, L, n):
        L = [d for d in L if not any(d is x[1] for x in val)]
        val.extend((nev, d) for d in (L if n is None else r.sample(L, min(n, len(L)))))
    vesz('SZ-uj251', [d for d in jo if d['ki229'] == 'uj_251' and d['csoport'] != 'SZ87'], 30)
    vesz('SZ2', [d for d in jo if d['csoport'] == 'SZ2'], 50)
    vesz('SZS-javasolt', [d for d in jo if d['csoport'] == 'SZS' and d['rend'] == 'javasolt'], 50)
    vesz('SZS-harmadik', [d for d in jo if d['csoport'] == 'SZSH'], 50)
    vesz('SZV', [d for d in jo if d['csoport'] == 'SZV'], 50)
    vesz('SZ87', [d for d in SZ if d['csoport'] == 'SZ87' and (d['strong'], d['sorszam'], d['mai']) not in volt], None)
    # kontroll: ismert jó sor, a mai rend a helyes
    kont = []
    J = [h for h in tsv('archivum/bdb_egyreteg/bdb_forras_javitas.tsv') if h['hiba'] == 'heber_sorrend' and h['allapot'] == 'javitva']
    r.shuffle(J)
    for h in J:
        if len(kont) == 30:
            break
        if h['sorszam'] not in szakaszok().get(h['strong'], {}):
            continue
        F, k, mod = mai_alak(szakaszok()[h['strong']][h['sorszam']]['szoveg'], h['javitott_alak'], int(h['elofordulas'] or 1))
        if not F or IRASJEL.search(F) or ZAROJEL.search(F) or LATIN.search(F) or len(atomok(F)) < 2:
            continue
        q = vizsgal(h['strong'], h['sorszam'], F, ' '.join(reversed(F.split())), k)
        if q['S'] == 'mai' and q['V'].startswith('mai'):
            kont.append(('KONTROLL-SZ', dict(strong=h['strong'], sorszam=h['sorszam'], mai=F, hanyadik=k, uj=F,
                                             idezett_vers=q['idezett'], vers_hely=q['Vhely'], kontroll=1)))
    kulcs, lapok = [], collections.defaultdict(list)

    def tetel(lapnev, csoport, d, regi, uj, a, b, tobbi, helyes='uj'):
        az = '%s%03d' % (('S' if kor == 1 else 'T') + lapnev[-1] if lapnev[0] == 's' else lapnev[0].upper() + lapnev[-1], len(lapok[lapnev]) + 1)
        cs = r.random() < 0.5
        x, y = (b, a) if cs else (a, b)               # a = mai, b = új
        jo_ = ('1' if cs else '2') if helyes == 'uj' else ('2' if cs else '1')
        lapok[lapnev].append('### %s\nSzócikk: %s — %s\nHely: …%s…\n1) %s\n2) %s\n%s\n' % (
            az, d['strong'], LEMMA.get(d['strong'], ''), tobbi[0], x, y, tobbi[1]))
        kulcs.append([az, csoport, d['strong'], d['sorszam'], regi, uj, jo_, helyes])
    osszes = val + kont
    r.shuffle(osszes)
    for n, (cs, d) in enumerate(osszes):
        k = int(d['hanyadik'])
        v = [pv(x) for x in dict.fromkeys([d['idezett_vers'], d['vers_hely']]) if x and x != '-']
        t = (kornyezet(d['strong'], d['sorszam'], d['mai'], k), 'Idézett vers: ' + (' || '.join(vers(x) for x in v) or '-'))
        if d.get('kontroll'):
            a = ' '.join(w.replace(G, '') + (G if G in w else '') for w in d['mai'].replace('\u05be', ' ').split())
            tetel('szorend%d' % (n % 3 + 1), cs, d, d['mai'], '(kontroll)', a, ' '.join(reversed(a.split())), t, 'mai')
        else:
            b = ' '.join(d['uj'].replace('\u05be', ' ').split())
            tetel('szorend%d' % (n % 3 + 1), cs, d, d['mai'], d['uj'], rendben(d['uj'], d['mai']), b, t)
    if kor == 2:
        for n, L in lapok.items():
            with open(os.path.join(VAK, 'kor2_' + n + '.md'), 'w', encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(L))
            print('  ', n, len(L))
        ir('vak/kulcs2.tsv', 'a 2. vak kör kulcsa, mag %d; olvasónak nem adható' % (MAG + 1), ['adat/bdb_szakaszok.tsv'],
           ['azon', 'csoport', 'strong', 'sorszam', 'regi', 'uj', 'jo_valasz', 'helyes'], kulcs)
        print(collections.Counter(x[1] for x in kulcs))
        return
    # igehely
    IGO = [d for d in itt('igehely_osszes.tsv') if d['csoport'].startswith('IG') and d['uj']]
    joi = [d for d in IGO if (d['strong'], d['sorszam'], d['regi'], d['uj']) in irh]
    val = []
    vesz('IG2', [d for d in joi if d['csoport'] == 'IG2'], 60)
    vesz('IG2SZ', [d for d in joi if d['csoport'] == 'IG2SZ'], 50)
    for g in ('IG2H', 'IG2K', 'IG44', 'IG44U'):
        vesz(g, [d for d in IGO if d['csoport'] == g], None)
    kont = []
    strongl = [s for s in szakaszok() if len(IG.hivatkozasok(s)) > 3]
    while len(kont) < 25:
        s = r.choice(strongl)
        i = r.randrange(len(IG.hivatkozasok(s)))
        x = IG.hivatkozasok(s)[i]
        q = IG.illeszt(s).get(i)
        if x['vers'] not in macula() or not IG.VS[x['vers']] & IG.strongok(s) or not q or q[0] != x['vers'] or x['mod'] == 'folytatas':
            continue
        roszak = [z for z in sorted(IG.szamcsere(x['vers'])) if not IG.VS[z] & IG.strongok(s)]
        kk = IG.hely_a_szakaszban(s, i)[0]
        if roszak and kk:
            kont.append(('KONTROLL-IG', dict(strong=s, sorszam=x['sorszam'], regi=x['nyers'], uj='(kontroll)', hanyadik=kk,
                                             regi_vers=st(x['vers']), uj_vers=st(r.choice(roszak)), kontroll=1)))
    osszes = val + kont
    r.shuffle(osszes)
    for n, (cs, d) in enumerate(osszes):
        t = (kornyezet(d['strong'], d['sorszam'], d['regi'], int(d['hanyadik']), 220, 90), '')
        tetel('igehely%d' % (n % 2 + 1), cs, d, d['regi'], d['uj'], vers(pv(d['regi_vers'])), vers(pv(d['uj_vers'])), t,
              'mai' if d.get('kontroll') else 'uj')
    # betű: mind
    BT = [('BT-' + d['csoport'], d) for d in itt('betu_osszes.tsv') if d['csoport'] != 'nyitott']
    r.shuffle(BT)
    for cs, d in BT:
        t = (kornyezet(d['strong'], d['sorszam'], d['mai'], int(d['hanyadik'])), 'Idézett vers: ' + vers(pv(d['vers_hely'])))
        tetel('betu1', cs, d, d['mai'], d['uj'], d['mai'], d['uj'], t)
    for n, L in lapok.items():
        with open(os.path.join(VAK, n + '.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(L))
        print('  ', n, len(L))
    ir('vak/kulcs.tsv', 'a vak minta kulcsa, mag %d; olvasónak nem adható' % MAG, ['adat/bdb_szakaszok.tsv'],
       ['azon', 'csoport', 'strong', 'sorszam', 'regi', 'uj', 'jo_valasz', 'helyes'], kulcs)
    print(collections.Counter(x[1] for x in kulcs))


def ertekel():
    K = {d['azon']: d for d in itt('vak/kulcs.tsv')}
    for d in itt('vak/kulcs2.tsv'):
        K[d['azon']] = dict(d, csoport='2. kör: ' + d['csoport'])
    V = {}
    for f in sorted(glob.glob(VAK + '/valasz_*.tsv')) or sorted(glob.glob(ITT + '/vak/valasz_*.tsv')):
        for d in tsv(f):
            V[d['azon']] = d
    if VAK in (f or '') and V:
        for f in glob.glob(VAK + '/valasz_*.tsv'):
            with open(f, encoding='utf-8') as g, open(os.path.join(ITT, 'vak', os.path.basename(f)), 'w', encoding='utf-8', newline='\n') as h:
                h.write(g.read().replace('\r\n', '\n'))
    c, ki = collections.Counter(), []
    felul = {d['azon']: d for d in itt('vak/felulvizsgalat.tsv')}
    for a, k in K.items():
        v = V.get(a)
        if not v:
            c[k['csoport'], 'hiányzik'] += 1
            continue
        x = v['valasz'].strip()
        e = 'jó' if x == k['jo_valasz'] else 'ellene' if x in '12' else 'egyik sem' if x.startswith('egyik') else 'nem dönt'
        c[k['csoport'], e] += 1
        if e == 'jó' and v.get('masik_is_jo', '').startswith('igen'):
            c[k['csoport'], 'a másik is elfogadható'] += 1
        if k['helyes'] == 'mai':
            continue
        k = dict(k, csoport=k['csoport'].replace('2. kör: ', ''))
        cs = {'SZ-uj251': None, 'SZS-javasolt': 'SZS', 'SZS-harmadik': 'SZSH'}.get(k['csoport'], k['csoport'].replace('BT-', ''))
        cs = cs or 'SZ2|SZS|SZSH|SZV'
        it, ind = ('igazolt' if e == 'jó' else 'nyitva'), 'vak olvasó: %s%s' % (e, '; ' + v['indok'][:180] if e != 'jó' else '')
        if e == 'jó' and v.get('masik_is_jo', '').startswith('igen'):
            it, ind = 'nyitva', 'vak olvasó: a régi sorrend is elfogadható volna: ' + v['indok'][:160]
        if a in felul:
            it, ind = felul[a]['itelet'], 'vak olvasó: %s; felülvizsgálat: %s' % (e, felul[a]['indok'])
        for g in cs.split('|'):
            if cs.count('|') and not any(d['csoport'] == g and (d['strong'], d['sorszam'], d['mai'], d['uj']) ==
                                         (k['strong'], k['sorszam'], k['regi'], k['uj']) for d in itt('szorend_osszes.tsv')):
                continue
            ki.append([g, k['strong'], k['sorszam'], k['regi'], k['uj'], it, ind, a])
    ir('vak/itelet_vak.tsv', 'a vak olvasók ítélete a kulccsal összevetve', ['adat/bdb_szakaszok.tsv'],
       ['csoport', 'strong', 'sorszam', 'regi', 'uj', 'itelet', 'indok', 'azon'], ki)
    o = ['jó', 'ellene', 'egyik sem', 'nem dönt', 'a másik is elfogadható', 'hiányzik']
    ir('vak/eredmeny.tsv', 'csoportonkénti vak eredmény (nyers, felülvizsgálat nélkül)', ['adat/bdb_szakaszok.tsv'],
       ['csoport', 'minta'] + o, [[g, sum(c[g, x] for x in o if not x.startswith('a másik'))] + [c[g, x] for x in o]
                                  for g in sorted({k[0] for k in c})])
    for g in sorted({k[0] for k in c}):
        print('  ', g, {x: c[g, x] for x in o if c[g, x]})
    for a, k in K.items():
        v = V.get(a)
        if v and v['valasz'].strip() != k['jo_valasz']:
            print(a, k['csoport'], k['strong'], k['sorszam'], k['regi'], '=>', k['uj'], '|', v['valasz'], v.get('biztos', ''), '|', v['indok'][:300])


if __name__ == '__main__':
    {'huz': huz, 'huz2': lambda: huz(2), 'ertekel': ertekel}[sys.argv[1]]()
