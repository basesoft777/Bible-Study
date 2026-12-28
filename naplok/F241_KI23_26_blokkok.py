# -*- coding: utf-8 -*-
"""F241-KI23.26, 2. folt: naplok/F241_KI23_26_blokkok.py FA [--szaraz] — a teljesség-mérés blokklistái és a `jeloltek.tsv` összesítő
sorai az új mérés szerint (HAMART-001, ISTENTISZT-001). Idempotens; `--szaraz`: nem ír, csak a változás számát adja."""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

SZARAZ = '--szaraz' in sys.argv
fa = os.path.abspath(sys.argv[1])
H, I = 'HAMART-001', 'ISTENTISZT-001'
# új tagok: (lap, halo, blokk, vers); az ISTENTISZT blokkfájlban a halo a mérés hálója
UJ_TAG = [(H, 'szotar', 'H7843/H0516', v) for v in ('Zsolt 57:1', 'Zsolt 58:1', 'Zsolt 59:1')] + [
    (H, 'szotar', 'G5356', 'Zsolt 103:4'), (H, 'f212', 'H0056', '1Sám 16:1')] + [
    (I, 'szotar', 'qara_nev_nelkul', v) for v in
    ('5Móz 3:13', 'Jer 4:5', 'Jób 12:4', 'Jón 1:2', 'Zsolt 3:5', 'Zsolt 4:4', 'Ézs 50:2')]
# a Károli-szólista bővítésének (DT-F241dmh 1., dmj) új tagjai a meglévő csoportokban (mind `halo=karoli`, HAMART-001)
BOVITES = {
    'átok|H7045/H7045': ('1Móz 27:12', '1Móz 27:13', '5Móz 11:26', '5Móz 11:28', '5Móz 11:29', '5Móz 23:5', '5Móz 28:45',
                         '5Móz 29:27', '5Móz 30:19', 'Józs 8:34', '2Sám 16:12', 'Zsolt 109:17', 'Zsolt 109:18', 'Jer 26:6'),
    'átok|osztálytalan/H2764': ('Ézs 34:5',),
    'átok|osztálytalan/bizonytalan': ('Zsolt 41:9', 'Zsolt 140:10'),
    'romlás|H7667': ('Ézs 15:5',),
    'romlás|osztálytalan/bizonytalan': (
        '3Móz 26:25', '5Móz 21:14', '2Sám 15:34', '2Kir 19:26', 'Jób 5:4', 'Jób 6:7', 'Jób 10:8', 'Jób 15:16', 'Jób 20:19',
        'Jób 24:21', 'Jób 30:12', 'Péld 25:28', 'Ézs 3:9', 'Ézs 53:5', 'Ez 18:30', 'Dán 7:26', 'Róm 2:23', '2Kor 10:8',
        'Jak 2:10')}
UJ_TAG += [(H, 'karoli', b, v) for b, versek in BOVITES.items() for v in versek]
# új összesítő sorok: (versek, blokk, karoli_szo, névelő, magyar szó, nyelv, Strong, dontes_ref); az első három egyenként
# kizárt vers, a többi a szólista bővítéséből való csoport
UJ_SOR = [(('1Pét 3:4',), 'romlás|G0862/romolhatatlanság', 'romlás', 'a', 'romolhatatlanság', 'görög', 'G0862', 'DT-F241dlq'),
          (('ApCsel 21:35',), 'erőszak|G0970', 'erőszak', 'az', 'erőszaktétel', 'görög', 'G0970', 'DT-F241dlq'),
          (('Zsolt 119:134',), 'erőszak|H6233/erőszakosság', 'erőszak', 'az', 'erőszakosság', 'héber', 'H6233', 'DT-F241dlq'),
          (('Péld 3:33', 'Péld 28:27'), 'átok|H3994', 'átok', 'az', 'átok', 'héber', 'H3994', 'DT-F241dmj'),
          (('Sir 3:65',), 'átok|H8381', 'átok', 'az', 'átok', 'héber', 'H8381', 'DT-F241dmj'),
          (('Péld 16:18', 'Péld 18:12'), 'romlás|H7667/megromlás', 'romlás', 'a', 'megromlás', 'héber', 'H7667', 'DT-F241dmj'),
          (('Bír 17:2',), 'átok|H0422', 'átok', 'az', 'átkozódik', 'héber', 'H0422', 'DT-F241dmn')]
# két egyenként elutasított vers (nem összesítő sor, nem blokktag; DT-F241dmj)
EGYEDI_SOR = [('Zsolt 14:3', 'romlás'), ('Zsolt 53:4', 'romlás')]
EGYEDI_INDOK = ('A héberben az אָלַח (álach) áll, nem a lánc romlás-igéje, a שָׁחַת (sáchat), és a vers a földről nem '
                'szól.')
EGYEDI_KERESES = ('scan H0444 | scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H0444 '
                  '| n=3 | ts=2026-12-28T12:01Z | csatorna=cli')
# a TAHOT zárójeles alakjának hangsúlyjele (U+05AB) a mondatban nem áll
VART = {(H, "szotar", "H7451"): 3, (H, 'szotar', 'H2555'): 1, (H, 'szotar', 'H2403'): 19, (H, 'szotar', 'H7843'): 2,
        (H, 'szotar', 'H7843/H0516'): 4, (H, 'strong', 'H7843/szovetseges'): 11, (H, 'f212', 'H0423'): 25,
        (H, 'szotar', 'G5356'): 2, (H, 'f212', 'H0056'): 27,
        (I, None, 'mas_lexema'): 41, (I, None, 'qara_nev_nelkul'): 253,
        (H, 'karoli', 'átok|H7045/H7045'): 22, (H, 'karoli', 'átok|osztálytalan/H2764'): 3,
        (H, 'karoli', 'átok|osztálytalan/bizonytalan'): 13, (H, 'karoli', 'romlás|H7667'): 16,
        (H, 'karoli', 'romlás|osztálytalan/bizonytalan'): 77, (H, 'karoli', 'átok|H3994'): 2,
        (H, 'karoli', 'átok|H8381'): 1, (H, 'karoli', 'romlás|H7667/megromlás'): 2,
        (H, 'karoli', 'átok|H0422'): 1}


def olvas(ut):
    with io.open(os.path.join(fa, ut), encoding='utf-8', newline='') as f:
        return f.read().split('\n')


def ir(ut, sorok):
    if not SZARAZ:
        with io.open(os.path.join(fa, ut), 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(sorok))


def meres(mid):
    ki = {}
    for s in olvas('naplok/F123_teljesseg_%s.tsv' % mid):
        m = s.rstrip('\r').split('\t')
        if len(m) == 6 and m[0] != 'halo':
            ki[(m[0], m[1])] = m
    return ki


valtozas = 0
JUT = 'adat/jeloltek.tsv'
jel = olvas(JUT)
fej = next(s for s in jel if s and not s.startswith('#')).rstrip('\r').split('\t')
ix = {n: i for i, n in enumerate(fej)}
jel_uj = list(jel)
blokkfajl = {}
irando = []

for mid in (H, I):
    mer = meres(mid)
    versek = {v for _h, v in mer}
    BUT = 'naplok/F123_teljesseg_%s_blokkok.tsv' % mid
    sorok = olvas(BUT)
    bfej = next(s for s in sorok if s and not s.startswith('#')).rstrip('\r').split('\t')
    oh, ob, ov = bfej.index('halo'), bfej.index('blokk'), bfej.index('igehely')
    # a mérés Strong-halmaza: a halmazon kívüli Strong blokkja (HAMART: szotar/H7043) nem e mérésé, marad
    mstrong = set(next(m[5] for (h, _v), m in mer.items() if h == 'strong').split('strong=')[1].split(' |')[0].split('+'))
    ki = []
    for s in sorok:
        m = s.rstrip('\r').split('\t')
        if not s.startswith('#') and len(m) == len(bfej) and m[oh] == 'szotar' and m[ov] not in versek \
                and not (re.fullmatch(r'[HG]\d+', m[ob]) and m[ob] not in mstrong):
            valtozas += 1
            print('kiesik  %s %s/%s %s' % (mid, m[oh], m[ob], m[ov]))
            continue
        ki.append(s)

    uj_tagok = [(h, b, v, h) for x, h, b, v in UJ_TAG if x == mid]
    if mid == H:
        uj_tagok += [('karoli', u[1], v, 'karoli') for u in UJ_SOR for v in u[0]]
    for halo, blokk, vers, mhalo in uj_tagok:
        mas = [s.rstrip('\r').split('\t') for s in ki if not s.startswith('#')]
        if any(len(m) == len(bfej) and m[ob] == blokk and m[ov] == vers and m[oh] == halo for m in mas):
            continue
        sor = mer.get((mhalo, vers)) or (mer.get(('strong', vers)) if halo == 'f212' else None)
        if sor is None:
            sys.exit('MEGÁLL: %s %s nincs a mérés %s hálójában' % (mid, vers, mhalo))
        negyedik = sor[3] if bfej[3] == 'gerinc_a_versben' else sor[4]
        uj = '\t'.join([halo, blokk, vers, negyedik] if (oh, ob, ov) == (0, 1, 2) else
                       [{oh: halo, ob: blokk, ov: vers}.get(i, negyedik) for i in range(len(bfej))])
        ugyanaz = [n for n, s in enumerate(ki) if not s.startswith('#') and s.count('\t') == len(bfej) - 1
                   and s.split('\t')[ob] == blokk]
        hova = ugyanaz[-1] + 1 if ugyanaz else max(n for n, s in enumerate(ki) if s) + 1
        ki.insert(hova, uj + ('\r' if sorok[-2].endswith('\r') else ''))
        valtozas += 1
        print('új tag  %s %s/%s %s' % (mid, halo, blokk, vers))
    irando.append((BUT, ki))
    blokkfajl[mid] = [dict(zip(bfej, s.rstrip('\r').split('\t'))) for s in ki
                      if s and not s.startswith('#') and s.count('\t') == len(bfej) - 1
                      and s.rstrip('\r').split('\t') != bfej]

# --- az új jelöltsorok ---
sys.path.insert(0, os.path.join(fa, 'eszkozok'))
import lexikon_general as LG  # noqa: E402
import nyilt_mag_export as NYM  # noqa: E402


def beszur(sor):
    """A sor a lap utolsó Károli-hálós jelöltsora után kerül."""
    utolso = max(n for n, s in enumerate(jel_uj) if s.startswith(H + '\t') and 'halo=karoli' in s)
    jel_uj.insert(utolso + 1, '\t'.join(sor[n] for n in fej) + ('\r' if jel_uj[utolso].endswith('\r') else ''))


def uj_sor_alap(vers, kszo, dref):
    sor = dict.fromkeys(fej, '')
    sor.update({'id': H, 'igehely': vers, 'dontes': 'elutasítva', 'karoli_szo': kszo, 'datum': '2026.12.28',
                'jelolt_tipus': 'elofordulas', 'dontes_ref': dref})
    return sor


for versek, blokk, kszo, nevelo, szo, nyelv, strong, dref in UJ_SOR:
    if any(s.startswith(H + '\t') and '(halo=karoli, blokk=%s)' % blokk in s for s in jel_uj):
        continue
    lk = LG.lemma_kiejtes(strong)
    if not lk or not lk[1]:
        sys.exit('MEGÁLL: nincs kiejtés: %s' % strong)
    hely = next((v for v in versek if not any(x.startswith(H + '\t' + v + '\t') for x in jel_uj)), None)
    if hely is None:
        sys.exit('MEGÁLL: nincs szabad igehely %s' % blokk)
    n_ = len(versek)
    sor = uj_sor_alap(hely, kszo, dref)
    sor.update({
        'forras_kereses': 'F241 teljesség-mérés, Károli-szó háló, blokk-sor (DT564 minta): %d vers, a sor igehelye a '
                          'blokk egy verse; a lista: naplok/F123_teljesseg_%s_blokkok.tsv (halo=karoli, blokk=%s), '
                          'naplok/F123_teljesseg_%s.md | scope=manual | forras=naplok/F241_KI23_26_blokkok.py | ts=2026-12-28'
                          % (n_, H, blokk, H),
        'indoklas': 'Összesítő sor %d versre (a sor igehelye a blokk egy verse áll): %s %s »%s« a %s %s (%s) fordítása.'
                    % (n_, 'Itt' if n_ == 1 else 'Ezekben a versekben', nevelo, szo, nyelv,
                       lk[0].replace('\u05ab', ''), lk[1])})
    beszur(sor)
    valtozas += 1
    print('új sor  %s %s: %s' % (H, hely, sor['indoklas'].split(': ', 1)[1]))

for vers, kszo in reversed(EGYEDI_SOR):   # mindegyik az utolsó Károli-sor után kerül: fordítva a lista sorrendje áll elő
    if any(s.startswith(H + '\t' + vers + '\t') and EGYEDI_KERESES in s for s in jel_uj):
        continue
    sor = uj_sor_alap(vers, kszo, 'DT-F241dmj')
    sor.update({'forras_kereses': EGYEDI_KERESES, 'indoklas': EGYEDI_INDOK})
    beszur(sor)
    valtozas += 1
    print('új sor  %s %s (egyedi)' % (H, vers))

# --- az összesítő sorok versszáma és igehelye ---
kulon = {tuple(s.split('\t')[:2]) for s in jel_uj if 'külön sor' in s
         and not NYM.CSOPORT_RX.match(s.split('\t')[ix['indoklas']])}
for n, s in enumerate(jel_uj):
    veg = '\r' if s.endswith('\r') else ''
    m = s[:len(s) - len(veg)].split('\t')
    if s.startswith('#') or len(m) != len(fej) or m[ix['id']] not in (H, I):
        continue
    mid, fk, ind = m[ix['id']], m[ix['forras_kereses']], m[ix['indoklas']]
    cs, mb = NYM.CSOPORT_RX.match(ind), NYM.BLOKK_RX.search(fk)
    if not cs or not mb or ('F123_teljesseg_%s_blokkok' % mid) not in fk:
        continue
    mh = re.search(r'halo=(\w+)', fk)
    oszlop, blokk = mb.groups()
    tagok = []
    for t in blokkfajl[mid]:
        v = NYM.igehely_normal(t['igehely'])
        if t.get(oszlop) == blokk and (not mh or t.get('halo', mh.group(1)) == mh.group(1)) and (mid, t['igehely']) not in kulon:
            tagok.append(t['igehely'])
    tagok = list(dict.fromkeys(tagok))
    regi, uj = int(cs.group(1)), len(tagok)
    if not tagok:
        sys.exit('MEGÁLL: üres csoport %s %s' % (mid, blokk))
    if regi != uj:
        # a forras_kereses versszáma: „… (DT564 minta): N vers,” vagy (F212 sor) „… blokk-sor: N vers,”
        mint = re.compile(r'(: )%d vers,' % regi)
        if len(mint.findall(fk)) != 1:
            sys.exit('MEGÁLL: a forras_kereses versszáma nem a várt alakú: %s %s' % (mid, blokk))
        fk = re.sub(r'\b%d versre\b' % regi, '%d versre' % uj, mint.sub(r'\g<1>%d vers,' % uj, fk))
        ind = ind.replace('Összesítő sor %d versre' % regi, 'Összesítő sor %d versre' % uj, 1)
        m[ix['forras_kereses']], m[ix['indoklas']] = fk, ind
        print('versszám %s %s: %d -> %d' % (mid, blokk, regi, uj))
    if m[ix['igehely']] not in tagok:
        hely = tagok[0]
        if any(x.startswith(mid + '\t' + hely + '\t') for x in jel_uj):
            hely = next((t for t in tagok if not any(x.startswith(mid + '\t' + t + '\t') for x in jel_uj)), None)
            if hely is None:
                sys.exit('MEGÁLL: nincs szabad igehely %s %s' % (mid, blokk))
        print('igehely  %s %s: %s -> %s' % (mid, blokk, m[ix['igehely']], hely))
        m[ix['igehely']] = hely
    uj_sor = '\t'.join(m) + veg
    if uj_sor != jel_uj[n]:
        jel_uj[n] = uj_sor
        valtozas += 1

for (mid, halo, blokk), vart in VART.items():
    db = len({t['igehely'] for t in blokkfajl[mid] if t['blokk'] == blokk and (halo is None or t['halo'] == halo)
              and (mid, t['igehely']) not in kulon})
    if db != vart:
        print('ELTÉR a várttól: %s %s/%s %d (várt %d): %s' % (mid, halo, blokk, db, vart, ', '.join(
            t['igehely'] for t in blokkfajl[mid] if t['blokk'] == blokk and (halo is None or t['halo'] == halo))))
for ut, tartalom in irando + [(JUT, jel_uj)]:
    ir(ut, tartalom)
print('változás: %d' % valtozas)
