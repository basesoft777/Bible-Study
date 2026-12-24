"""vak_minta2.py — a G0–G3 (rövidítőjel) csoportok vak mintája csoportonként és nyelvenként 50 sorral, kontrollokkal (D62 4.).

  python vak_minta2.py --gyoker <próbamásolat>   # ~/.pardes/ki23_5/vak7/lap1.md…lap4.md + vak/kulcs_jel2.tsv
Kétválasztós: a rövidítőjel melyik szóhoz tartozik; a mai alak nincs megnevezve, a két lehetőség sorrendje véletlen (rögzített mag).
A másik lehetőség: a szomszédos héber szó (`megelozo` / `kovetkezo`); ha nincs szomszéd, a jel helye a szó előtt (`jel_helye`).
Kontroll: ahol a jel a forrásban már egy szó végén áll, és az a címszó rövidítése."""
import argparse
import collections
import hashlib
import os
import random
import re
import sys

from kozos import REPO, szotarak

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--gyoker', default=REPO)
a = p.parse_args()
sys.path[:0] = [os.path.join(a.gyoker, 'eszkozok', 'olvaso_szerver'), os.path.join(a.gyoker, 'eszkozok')]
import szokartya_szoveg as Z  # noqa: E402

ITT = os.path.dirname(os.path.abspath(__file__))
KI = os.path.expanduser('~/.pardes/ki23_5/vak7')
G, B, J, MQ = Z.GERES, Z.BETU, Z.JEL, Z.MAQQEF
SZO = '[%s][%s%s]*' % (B, B, J)
N_CSOP, N_KONTROLL = 50, 40
rnd = random.Random(2374)

EN = {(r['strong'], r['sorszam']): r['szoveg'] for r in szotarak(a.gyoker, 'adat/bdb_szakaszok.tsv')}
HU = {}
for r in szotarak(a.gyoker, 'adat/forditasok.tsv'):
    if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu':
        HU['szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu' % (r['strong'], r['entry_id'], r['jelentes_szam'])] = r['forditas_hu']
LEM = {}
for r in szotarak(a.gyoker, 'konkordancia/Strong_szotar.tsv'):
    v = list(r.values())
    LEM[v[0]] = v[1]
TAHOT = collections.defaultdict(list)
for r in szotarak(a.gyoker, 'konkordancia/TAHOT_kivonat.tsv'):
    TAHOT[r['Igehely']].append(r['Ragozott alak'].replace('/', '').replace('\\', ''))
VJ = collections.defaultdict(list)
for r in szotarak(a.gyoker, 'adat/bdb_vers_jelentes.tsv'):
    VJ[(r['strong'], r['szakasz_sorszam'])].append(r)


FEJ = ('# Vak olvasás — %s\n\nA szótár (Brown–Driver–Briggs, angol és magyar) digitalizált szövegében a rövidítőjel (׳) egyes helyeken '
       'elcsúszott. A „környezet” sorban a ⟦ ⟧ közti szakaszból egy rövidítőjel hiányzik. Döntsd el tételenként, melyik szóhoz '
       '(melyik helyre) tartozik: az 1. vagy a 2. alak a helyes. A ׳ a rövidített szó VÉGÉN áll; a rövidítés rendszerint a címszó '
       'vagy egy elöljárós alakjának eleje (י׳ = יהוה). Az idézett vers héber szövege segít. Tételenként egyenként olvasd, '
       'szkripttel ne ítélj; más fájlt ne nyiss meg.\n\nVálasz (TSV): `azon<TAB>1|2|egyik_sem|nem_dont<TAB>rövid indok`.\n\n')


def cella(tabla, kulcs):
    st = re.search(r'strong=(H[^|]*)', kulcs).group(1)
    if tabla.endswith('bdb_szakaszok.tsv'):
        sz = re.search(r'sorszam=(.+)$', kulcs).group(1)
        return st, sz, EN[(st, sz)]
    return st, None, HU[kulcs]


def vers(st, sz, s, k):
    """A hely előtti utolsó és utáni első idézett vers (legfeljebb kettő): [(hely, héber szöveg)]."""
    jel = []
    if sz is not None:
        for r in VJ[(st, sz)]:
            v = r['karoli_vers'] or r['mt_vers']
            if v in TAHOT:
                for m in re.finditer(r'(?<!\d)' + re.escape(r['nyers']) + r'(?!\d)', s):
                    jel.append((m.start(), v))
    else:
        for m in re.finditer(r'(?<!\w)([1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][A-Za-záéíóöőúüű]{1,6})\s(\d+:\d+)', s):
            v = '%s %s' % m.groups()
            v = v.replace('JSir ', 'Sir ')
            if v in TAHOT:
                jel.append((m.start(), v))
    if not jel:
        return [('—', '(a közelben nincs feloldható igehely)')]
    elotte = [x for x in jel if 0 <= k - x[0] <= 80]
    utana = [x for x in jel if 0 <= x[0] - k <= 200]
    ki = ([max(elotte)] if elotte else []) + ([min(utana)] if utana else [])
    ki = ki or [min(jel, key=lambda x: abs(x[0] - k))]
    return [(v, ' '.join(TAHOT[v])) for v in dict.fromkeys(x[1] for x in ki)]


def tetel(st, sz, s, k, v, uj, csoport):
    """(környezet, helyes_alak, másik_alak, típus): az `s[k:v]` helyébe az `uj` kerülne; a másik a szomszéd szóra teszi a jelet."""
    t = s[:k] + uj + s[v:]
    m = None
    for m in re.finditer('(%s)%s' % (SZO, G), t[:k + len(uj)]):
        pass
    if not m or m.end() < k:
        return None
    a0, a1 = m.start(1), m.end(1)          # a rövidített szó a t-ben
    t = t[:a1] + t[a1 + 1:]                # jel nélkül
    elotte = re.search('(%s)([ ,]+|%s)$' % (SZO, MQ), t[:a0])
    utana = re.match('([ ,]+|%s)(%s)' % (MQ, SZO), t[a1:])
    kovet_elso = csoport.startswith(('G2', 'G0'))
    if utana and (kovet_elso or not elotte):
        b0, b1, tip = a1 + utana.start(2), a1 + utana.end(2), 'kovetkezo'
    elif elotte:
        b0, b1, tip = elotte.start(1), elotte.end(1), 'megelozo'
    else:
        b0, b1, tip = a0, a1, 'jel_helye'
    lo, hi = min(a0, b0), max(a1, b1)
    helyes = t[lo:a1] + G + t[a1:hi]
    masik = G + t[lo:hi] if tip == 'jel_helye' else t[lo:b1] + G + t[b1:hi]
    korny = t[max(0, lo - 160):lo] + '⟦' + t[lo:hi] + '⟧' + t[hi:hi + 120]
    return korny, helyes, masik, tip


def jeloltek():
    csop = collections.defaultdict(list)
    fajl = os.path.join(ITT, 'jel_valtozasok.tsv')
    for r in szotarak(ITT, fajl):
        if r['csoport'][:2] in ('G0', 'G1', 'G2', 'G3'):
            nyelv = 'angol' if r['tabla'].endswith('bdb_szakaszok.tsv') else 'magyar'
            csop[(r['csoport'][:2], nyelv)].append(r)
    return csop


def kontrollok():
    ki = []
    for tabla, cellak in (('adat/bdb_szakaszok.tsv', EN), ('adat/forditasok.tsv', HU)):
        for key, s in cellak.items():
            kulcs = 'strong=%s|sorszam=%s' % key if isinstance(key, tuple) else key
            st = re.search(r'strong=(H[^|]*)', kulcs).group(1)
            cim = re.sub('[^א-ת]', '', LEM.get(st, ''))
            for m in re.finditer('(%s)%s(?![%s])' % (SZO, G, B), s):
                sz_ = re.sub('[^א-ת]', '', m.group(1))
                if len(cim) > 2 and sz_ and cim.startswith(sz_) and sz_ != cim:
                    ki.append((tabla, kulcs, m.end() - 1, m.group(1)))
    return ki


def fo():
    tetelek = []
    darab = collections.Counter()
    for (cs, ny), lista in sorted(jeloltek().items()):
        lista = lista[:]
        rnd.shuffle(lista)
        for r in lista:
            if darab[(cs, ny)] == N_CSOP:
                break
            st, sz, s = cella(r['tabla'], r['kulcs'])
            k = [m.start() for m in re.finditer(re.escape(r['regi']), s)][int(r['elofordulas']) - 1]
            x = tetel(st, sz, s, k, k + len(r['regi']), r['uj'], cs)
            if not x:
                continue
            darab[(cs, ny)] += 1
            tetelek.append((st, sz, s, k, x, {'csoport': cs, 'nyelv': ny, 'kontroll': 'nem', 'kulcs': r['kulcs'],
                                             'elofordulas': r['elofordulas'], 'regi': r['regi'], 'uj': r['uj']}))
    k_lista = kontrollok()
    rnd.shuffle(k_lista)
    n = collections.Counter()
    for tabla, kulcs, g, szo in k_lista:
        ny = 'angol' if tabla.endswith('bdb_szakaszok.tsv') else 'magyar'
        if n[ny] == N_KONTROLL // 2:
            continue
        st, sz, s = cella(tabla, kulcs)
        # a jelet kivesszük, és ugyanazt a tételképzést futtatjuk; csak a szomszéd szóval rendelkező hely jó kontrollnak
        s2 = s[:g] + s[g + 1:]
        x = tetel(st, sz, s2, g - len(szo), g, szo + G, 'G2' if rnd.random() < 0.5 else 'G1')
        if not x or x[3] == 'jel_helye':
            continue
        n[ny] += 1
        tetelek.append((st, sz, s, g, x, {'csoport': 'KONTROLL', 'nyelv': ny, 'kontroll': 'igen', 'kulcs': kulcs,
                                         'elofordulas': s[:g].count(G) + 1, 'regi': szo + G, 'uj': szo + G}))
    rnd.shuffle(tetelek)
    os.makedirs(KI, exist_ok=True)
    kulcsok, lapok = [], [[], [], [], []]
    for i, (st, sz, s, k, (korny, helyes, masik, tip), meta) in enumerate(tetelek):
        az = hashlib.sha1(('%s|%s|%s|%s' % (meta['kulcs'], meta['elofordulas'], meta['regi'], meta['kontroll'])).encode('utf-8')).hexdigest()[:10]
        par = [helyes, masik]
        rnd.shuffle(par)
        idezet = ''.join('- idézett vers (%s): %s\n' % x for x in vers(st, sz, s, k))
        sor = lambda x: re.sub(r'\s+', ' ', x)  # noqa: E731
        lapok[i % 4].append('### %s\n- szócikk: %s %s\n- környezet: %s\n%s- 1: %s\n- 2: %s\n' % (
            az, st, LEM.get(st, ''), sor(korny), idezet, sor(par[0]), sor(par[1])))
        kulcsok.append([az, meta['csoport'], meta['nyelv'], str(par.index(helyes) + 1), meta['kontroll'], tip, 'lap%d' % (i % 4 + 1), st,
                        meta['kulcs'], str(meta['elofordulas']), meta['regi'], meta['uj']])
    if len({x[0] for x in kulcsok}) != len(kulcsok):
        raise SystemExit('HIBA: ütköző azonosító')
    fej = FEJ
    for i, l in enumerate(lapok, 1):
        with open(os.path.join(KI, 'lap%d.md' % i), 'w', encoding='utf-8', newline='\n') as f:
            f.write(fej % ('%d. lap, %d tétel' % (i, len(l))) + '\n'.join(l))
    with open(os.path.join(ITT, 'vak', 'kulcs_jel2.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('azon\tcsoport\tnyelv\thelyes\tkontroll\talt_tipus\tlap\tstrong\tkulcs\telofordulas\tregi\tuj\n')
        for x in kulcsok:
            f.write('\t'.join(x) + '\n')
    db = collections.Counter((x[1], x[2]) for x in kulcsok)
    ossz = ['tételek: %d, lap: %s' % (len(kulcsok), [len(l) for l in lapok])]
    ossz += ['%s %s: %d' % (c, n_, db[(c, n_)]) for c, n_ in sorted(db)]
    ossz.append('másik alak típusa: %s' % dict(collections.Counter(x[5] for x in kulcsok)))
    with open(os.path.join(KI, 'KESZ'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(ossz) + '\n')
    print('\n'.join(ossz))


if __name__ == '__main__':
    fo()
