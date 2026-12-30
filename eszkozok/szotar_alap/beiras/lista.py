"""F241-KU28.7: a szűrt javításlista csere-TSV-kké: lista.py <W> <ki_mappa> [kizar.tsv]

Kimenet a <ki_mappa>-ba: angol.tsv, magyar.tsv (csere-listák a közös beolvasztóhoz), eredmeny.tsv (a mért tanú
eredménytáblája: csak a listában álló sorok), kihagyott.tsv. A `kizar.tsv` (id<TAB>oldal<TAB>ok) a próbában
elutasított sorokat veszi ki; oldal: angol | magyar. TSV: split/join."""
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
sys.path.insert(0, os.path.join(ITT, '..', '..', 'beolvaszto'))
sys.path.insert(0, os.path.join(ITT, '..', '..'))
import bdb_konyv_javit as K  # noqa: E402
import beolvaszt as B  # noqa: E402
import szures  # noqa: E402

# A vak minta ellenőri (szigorúbb) számai: fajta -> (helyes, összes); lásd naplok/SZOTAR_ALAP/beiras/MERES.md
MERES = {'egyeb': (57, 60), 'szorend': (57, 60), 'betucsere': (58, 60), 'rovidites_jel': (58, 60),
         'kotojel': (56, 60), 'kieses': (75, 78)}
OSZLOPOK = ('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia',
            'regi_proba', 'cella_hash')
EREDMENY = ('kulcs', 'id', 'oldal', 'fajta', 'sefaria_rid', 'regi', 'uj', 'sefaria_idezet')
BDB = 'adat/bdb_szakaszok.tsv'
FORD = 'adat/forditasok.tsv'
PROV = 'scope=naplok/SZOTAR_ALAP/olvaso/leletek.tsv %s | forras=claude-opus-5-6 Batch + Sefaria-BDB (helyhez_kot.py) | ts=2026-12-30'
ABLAK = 120


def tanu_nev(fajta, hu=False):
    return 'SEFARIA_BDB_OPUS_%s%s' % (fajta.upper(), '_HU' if hu else '')


def tanu(fajta, kulcs, idezet, hu=False):
    h, o = MERES[fajta]
    return '%s@%d.%d::%s::igazol::%s' % ((tanu_nev(fajta, hu),) + divmod(h * 1000 // o, 10) + (kulcs, idezet))


def idezet_alak(s):
    """A tanútétel elválasztói (` ;; `, `::`) nem állhatnak az idézetben: a leghosszabb tiszta darab."""
    darabok = re.split(r';;|::', s)
    return max(darabok, key=len).strip()


def mt_terkep(W):
    ki = {}
    for r in szures.t(W + '/konkordancia/Karoli_versmegfeleltetes.tsv'):
        if r['igehely_mt']:
            ki[r['igehely_karoli'].rsplit(' ', 1)[0], r['igehely_mt']] = r['igehely_karoli']
    return ki


def _kulcs(alak):
    return re.sub(r'^([1-5]) ', r'\1', alak)


# A könyvnevet a repó feloldója adja (bdb_konyv_javit.LEK: a normalizal.py alakjai); a beolvasztó jegyzéke a ráadás.
# A célnév a TAHOT alakja. A többértelmű, a nem bibliai és az apokrif alak megszakítja az öröklést (nincs a KONYV-ben).
TAHOT_NEV = {'JSir': 'Sir', 'Ám': 'Ámós'}
NEM_FELOLD = {_kulcs(k) for k in (*K.TOBBERTELMU, *K.LANCTORO, *K.N.APOKRIF_ALIAS)}
KONYV = {_kulcs(k): TAHOT_NEV.get(v, v) for k, v in (*B.PAR_KONYV.items(), *K.LEK.items()) if _kulcs(k) not in NEM_FELOLD}
KONYV['ψ'] = 'Zsolt'
HIV = re.compile(r'(?<![A-ZÀ-ÖØ-Þ])(?:(%s)\.?\s?)?(?<![\d:])(\d{1,3}):(\d{1,3})' % '|'.join(
    re.sub(r'^([1-5])', r'\1 ?', re.escape(k)) for k in sorted(set(KONYV) | NEM_FELOLD, key=len, reverse=True)))


def hivatkozasok(cella, mt, letezik):
    """(kezdet, vég, Károli-igehely) a cella minden feloldható hivatkozására; a könyv öröklődik."""
    konyv, ki = None, []
    for m in HIV.finditer(cella):
        if m.group(1):
            konyv = KONYV.get(_kulcs(m.group(1)))
        if not konyv:
            continue
        v = '%d:%d' % (int(m.group(2)), int(m.group(3)))
        h = mt.get((konyv, v), '%s %s' % (konyv, v))
        if h in letezik:
            ki.append((m.start(), m.end(), h))
    return ki


def helyek(cella, s, e, mt, letezik):
    h = hivatkozasok(cella, mt, letezik)
    kozel = [x for a, b, x in h if a <= e + ABLAK and b >= s - ABLAK]
    return list(dict.fromkeys(kozel or [x for _a, _b, x in h]))


def proba(szoveg, p, regi, uj, hely, hivat):
    """a `regi_proba` mező: héber szó változásánál a megnézett versek (géppel keresve), különben a forráshely"""
    szavak, szosor = B.valtozo_heber(szoveg, p, regi, uj)
    if szavak or szosor:
        return 'hibas::%s::gepi' % '; '.join(hely) if hely else None
    return 'hibas::%s::nem_keresheto: nem héber szó változik' % hivat


def magyar_resz(regi, uj):
    """a (régi, új) eltérő része szóhatárig: csak héber, szám, írásjel és könyvnév lehet benne; a könyvnév magyarul"""
    a, b = regi.split(' '), uj.split(' ')
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]:
        j += 1
    x, y = ' '.join(a[i:len(a) - j]), ' '.join(b[i:len(b) - j])
    if not x or not y:
        return None

    def fordit(s):
        s = B._PAR_JEL_RX.sub(lambda m: B.PAR_KONYV[m.group(1).replace(' ', '')] if m.group(1) else m.group(0), s)
        maradek = B._PAR_JEL_RX.sub(' ', s)
        return None if re.search(r'[^\W\d_]', re.sub('[\u0591-\u05f4\ufb1d-\ufb4f]', '', maradek)) else s
    # a könyvnév lecserélése előtt: az angol oldalon se maradjon más latin szó
    x, y = fordit(x), fordit(y)
    return None if x is None or y is None or x == y else (x, y)


def hataron(szoveg, a, resz):
    """a `resz` az `a` helyen nem egy héber szó vagy szám belsejében áll"""
    b = a + len(resz)
    for belul, kivul in ((resz[0], szoveg[a - 1:a]), (resz[-1], szoveg[b:b + 1])):
        if kivul and (B._HEBER_JEL_RX.match(kivul) and B._HEBER_JEL_RX.match(belul) or kivul.isalnum() and belul.isalnum()):
            return False
    return True


def egyszer_hataron(szoveg, resz):
    """a `resz` pontosan egyszer áll a cellában, és nem egy héber szó vagy szám belsejében"""
    p = B.elofordulasok(szoveg, resz)
    return p[0] if len(p) == 1 and hataron(szoveg, p[0], resz) else None


def main(W, KI, kizar_ut=None):
    os.makedirs(KI, exist_ok=True)
    kizar = {}
    if kizar_ut and os.path.exists(kizar_ut):
        for x in open(kizar_ut, encoding='utf-8').read().split('\n'):
            if x:
                i, oldal, ok = x.split('\t')
                kizar[i, oldal] = ok
    jel, cel = szures.valogat(W)
    mt = mt_terkep(W)
    letezik = {x.split('\t', 1)[0] for x in open(W + '/konkordancia/TAHOT_kivonat.tsv', encoding='utf-8').read().split('\n')}
    kihagyott, eredmeny, angol, magyar = [], [], [], []
    bent = collections.defaultdict(list)
    for i, x in jel.items():
        ok = list(x['okok'])
        if (i, 'angol') in kizar:
            ok.append('proba:' + kizar[i, 'angol'])
        if ok:
            kihagyott.append((i, 'angol', x['fajta'], x['strong'], x['sorszam'], ok[0], '; '.join(ok), x['regi'], x['uj']))
        else:
            bent[x['strong'], x['sorszam']].append(i)

    utvonal = {(r['strong'], r['sorszam']): r['utvonal'] for r in szures.t(W + '/' + BDB)}
    ford = collections.defaultdict(list)
    for r in szures.t(W + '/' + FORD):
        if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu':
            ford[r['strong']].append(r)
    allapot_hu = {}                                   # kulcs -> (mai szöveg, kiinduló hash)

    for (strong, sorszam), ids in sorted(bent.items()):
        kiindulo = szoveg = cel[strong, sorszam]
        kulcs = 'strong=%s|sorszam=%s' % (strong, sorszam)
        eltolas = 0
        for i in sorted(ids, key=lambda i: jel[i]['s']):
            x = jel[i]
            p = x['s'] + eltolas
            regi, uj, fajta = x['regi'], x['uj'], x['fajta']
            assert szoveg[p:p + len(regi)] == regi, (i, regi)
            idezet = idezet_alak(x['idezet'])
            hely = helyek(kiindulo, x['s'], x['e'], mt, letezik)
            pr = proba(szoveg, p, regi, uj, hely, 'BDB %s (Sefaria %s)' % (strong, x['rid'].replace(';', ',')))
            ok = None
            if pr is None:
                ok = 'nincs_megnezheto_igehely'
            elif '\t' in uj or '\n' in uj or not uj:
                ok = 'hibas_uj_alak'
            elif len(idezet) < 2:
                ok = 'ures_idezet'
            if ok:
                kihagyott.append((i, 'angol', fajta, strong, sorszam, ok, ok, regi, uj))
                continue
            pozik = B.elofordulasok(szoveg, regi)
            elof = '%d/%d' % (pozik.index(p) + 1, len(pozik))
            angol.append(dict(tabla=BDB, kulcs=kulcs, mezo='szoveg', elofordulas=elof, regi=regi, uj=uj, ok=fajta,
                              tanuk=tanu(fajta, kulcs, idezet), proveniencia=PROV % i, regi_proba=pr,
                              indok='F241-KU28.7 %s: Opus-olvasás, a Sefaria-BDB helyben igazolja' % i,
                              cella_hash=B.cella_hash(kiindulo), _id=i))
            eredmeny.append((kulcs, i, 'angol', fajta, x['rid'], regi, uj, idezet))
            el, meg, _horgony, _n = B.par_valtozas(szoveg, p, regi, uj)
            szoveg = szoveg[:p] + uj + szoveg[p + len(regi):]
            eltolas += len(uj) - len(regi)

            # magyar pár: csak héber szó, szám, könyvnév változása
            if not (el or meg):
                continue
            resz = magyar_resz(regi, uj)
            cellak = [r for r in ford.get(strong, ())
                      if B.par_szakasz_illik(r['jelentes_szam'], sorszam, utvonal[strong, sorszam])]
            talalt, miert = False, 'nincs_magyar_cella' if not cellak else None
            if cellak and resz is None:
                miert = 'hu_nem_csak_heber_szam_konyvnev'
            for r in cellak if resz else ():
                hr, hu = resz
                hk = 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu' % (
                    strong, r['entry_id'], r['jelentes_szam'])
                szov, eredeti = allapot_hu.get(hk, (r['forditas_hu'], r['forditas_hu']))
                q = egyszer_hataron(szov, hr)
                if q is None:
                    miert = 'hu_regi_nem_pontosan_egyszer'
                    continue
                if (i, 'magyar') in kizar:
                    miert = 'proba:' + kizar[i, 'magyar']
                    continue
                hpr = proba(szov, q, hr, hu, hely, 'BDB %s (Sefaria %s)' % (strong, x['rid'].replace(';', ',')))
                if hpr is None:
                    miert = 'nincs_megnezheto_igehely'
                    continue
                magyar.append(dict(tabla=FORD, kulcs=hk, mezo='forditas_hu', elofordulas='1/1', regi=hr, uj=hu, ok=fajta,
                                   tanuk=tanu(fajta, hk, idezet, hu=True), proveniencia=PROV % i, regi_proba=hpr,
                                   indok='F241-KU28.7 %s: az angol javítás magyar párja; par=%s#%s#%s' % (
                                       i, kulcs, elof, B.par_hash(regi, uj)),
                                   cella_hash=B.cella_hash(eredeti), _id=i))
                eredmeny.append((hk, i, 'magyar', fajta, x['rid'], hr, hu, idezet))
                allapot_hu[hk] = (szov[:q] + hu + szov[q + len(hr):], eredeti)
                talalt = True
            if not talalt:
                kihagyott.append((i, 'magyar', fajta, strong, sorszam, miert, miert, resz[0] if resz else regi,
                                  resz[1] if resz else uj))

    def ir(nev, fej, sorok):
        with open(os.path.join(KI, nev), 'w', encoding='utf-8', newline='') as g:
            g.write(''.join(x + '\n' for x in fej) + ''.join('\t'.join(s) + '\n' for s in sorok))

    ir('angol.tsv', ['\t'.join(OSZLOPOK)], [[r[o] for o in OSZLOPOK] for r in angol])
    ir('magyar.tsv', ['\t'.join(OSZLOPOK)], [[r[o] for o in OSZLOPOK] for r in magyar])
    ir('ossz.tsv', ['\t'.join(OSZLOPOK)], [[r[o] for o in OSZLOPOK] for r in angol + magyar])
    ir('eredmeny.tsv', ['# proveniencia: scope=a beírásra benyújtott javítások soronkénti eredménye; a be nem írt (elutasított) sorokat az '
                        'elutasitott.tsv sorolja, a beírtakat a naplok/BEOLVASZTAS/sef_opus_bdb/naplo.tsv | forras=eszkozok/szotar_alap/beiras/lista.py; '
                        'Sefaria-BDB helyi archívum (helyhez_kot.py) | ts=2026-12-30', '\t'.join(EREDMENY)], eredmeny)
    ir('kihagyott.tsv', ['# proveniencia: scope=helyhez_kotott.tsv igazolt, hely=egyszer, nem igehely | forras=eszkozok/szotar_alap/beiras/lista.py '
                         '| ts=2026-12-30', 'id\toldal\tfajta\tstrong\tsorszam\tok\tminden_ok\tregi\tuj'], kihagyott)
    print('angol', len(angol), dict(collections.Counter(r['ok'] for r in angol)))
    print('magyar', len(magyar), dict(collections.Counter(r['ok'] for r in magyar)))
    for o in ('angol', 'magyar'):
        print('kihagyott', o, dict(collections.Counter(k[5] for k in kihagyott if k[1] == o)))


if __name__ == '__main__':
    main(*sys.argv[1:4])
