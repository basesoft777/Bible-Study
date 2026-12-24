#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV (F241-KI23.9): a Sefaria BDB mint tanú a közös napló cseréin. Mérés; szöveget nem változtat.

Cserénként a szócikk SAJÁT Sefaria-cikkében (BDB / BDB Aramaic Dictionary, `strong_numbers`; ennek híján címszó)
keresi az új és a régi alakot egész szavakként: héber futam pontosan (NFC) és mássalhangzósan, igehely a cikk
`data-ref` hivatkozásai között (a bdb_jp_sefaria.tsv nem tanú: az `mt_vers` oszlopa a saját adatunkból való), egyéb változásnál a szó szerinti darab. Ha bármelyik alak pontosan megvan, a pontos
egyezés dönt, különben a mássalhangzós. A `tanuk` mezőbe csak pontos, egyoldalú (új igen, régi nem) egyezés kerül:
`SEFARIA_BDB::fájl.json::igazol::idézet`, a tanúkapu idézetkeresőjével ellenőrizve. A kimenet: a naplo.tsv `tanuk`
mezője, ellentmondas.tsv és a naplo_osszegzes.md táblázata. Archívum: PARDES_TANU_BDB. `[--ir]`; TSV: split / join.
"""
import collections
import glob
import html
import json
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(ITT))
sys.path[:0] = [os.path.join(GY, 'eszkozok', 'beolvaszto'), ITT]
os.environ.setdefault('PARDES_TANU_BDB', os.path.expanduser('~/tanu_archivum/pardes_tanu/bdb/api'))
import beolvaszt as B  # noqa: E402
import beolvaszt_maqqef_javit as M  # noqa: E402
import vers_proba as V  # noqa: E402

MAPPA = 'naplok/BEOLVASZTAS/bdb_pr/'
NAPLO, ELL, OSSZ = MAPPA + 'naplo.tsv', MAPPA + 'ellentmondas.tsv', MAPPA + 'naplo_osszegzes.md'
LEX = ('BDB Dictionary', 'BDB Aramaic Dictionary')
nfc = lambda t: unicodedata.normalize('NFC', t)
HEB = re.compile('[\u0591-\u05c7\u05d0-\u05f4\ufb1d-\ufb4f]')
BETU = re.compile('[\u05d0-\u05ea\ufb1d-\ufb4f]')
FUTAM = re.compile('[\u0591-\u05c7\u05d0-\u05f4\ufb1d-\ufb4f]+(?: [\u0591-\u05c7\u05d0-\u05f4\ufb1d-\ufb4f]+)*')
PONT = re.compile('[\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7]')
ANGOL = ('Genesis=1Móz Exodus=2Móz Leviticus=3Móz Numbers=4Móz Deuteronomy=5Móz Joshua=Józs Judges=Bír Ruth=Ruth '
         'I_Samuel=1Sám II_Samuel=2Sám I_Kings=1Kir II_Kings=2Kir I_Chronicles=1Krón II_Chronicles=2Krón Ezra=Ezsd '
         'Nehemiah=Neh Esther=Eszt Job=Jób Psalms=Zsolt Proverbs=Péld Ecclesiastes=Préd Song_of_Songs=Én Isaiah=Ézs '
         'Jeremiah=Jer Lamentations=JSir Ezekiel=Ez Daniel=Dán Hosea=Hós Joel=Jóel Amos=Ám Obadiah=Abd Jonah=Jón '
         'Micah=Mik Nahum=Náh Habakkuk=Hab Zephaniah=Zof Haggai=Hag Zechariah=Zak Malachi=Mal')


def futamok(t):
    return [nfc(f) for f in FUTAM.findall(t) if BETU.search(f)]


def msh(t):
    """Mássalhangzós alak: pontozás nélkül; a maqqéf, a geres és a végbetű marad."""
    return ' '.join(PONT.sub('', unicodedata.normalize('NFD', t)).split())


def egesz(hay, minta):
    """Az első egész szavas előfordulás helye, különben -1."""
    heber = bool(HEB.search(minta))
    i = hay.find(minta)
    while i >= 0:
        e, u = hay[i - 1:i] if i else '', hay[i + len(minta):i + len(minta) + 1]
        rossz = (lambda c: bool(HEB.match(c)) and c not in '\u05be\u05c0\u05c3\u05c6') if heber else str.isalnum
        if not (e and rossz(e)) and not (u and rossz(u)):
            return i
        i = hay.find(minta, i + 1)
    return -1


class Cikkek:
    def __init__(self, mappa):
        konyv = M.konyvtabla()
        konyv.update({a.replace('_', ''): h for a, h in (x.split('=') for x in ANGOL.split())})
        konyv.update({h: h for h in list(konyv.values())})
        self.konyv = konyv
        strong, cimszo, fej = (collections.defaultdict(dict), collections.defaultdict(dict),
                               collections.defaultdict(set))
        for f in sorted(glob.glob(os.path.join(mappa, '*.json'))):
            with open(f, encoding='utf-8') as g:
                try:
                    v = json.load(g)
                except ValueError:
                    continue
            for e in v if isinstance(v, list) else []:
                if not isinstance(e, dict):
                    continue
                lex = e.get('parent_lexicon')
                if lex == 'BDB Augmented Strong' and e.get('strong_number'):
                    fej[str(e['strong_number'])].add(M.vaz(e.get('headword', '')))
                if lex not in LEX:
                    continue
                c = (os.path.basename(f), e)
                cimszo[M.vaz(e.get('headword', ''))][e.get('rid')] = c
                for n in e.get('strong_numbers') or []:
                    strong[str(n)][e.get('rid')] = c
        self.strong, self.cimszo, self.fej, self.memo = strong, cimszo, fej, {}

    def __call__(self, st):
        """[(fájl, pontos szöveg, mássalhangzós szöveg)], {(könyv, fejezet, vers): (fájl, látható idézet)}."""
        if st not in self.memo:
            n = str(int(re.match(r'H0*(\d+)', st)[1]))
            c = self.strong.get(n)
            if not c:
                c = {}
                for h in sorted(self.fej.get(n, ())):
                    c.update(self.cimszo.get(h, {}))
            szovegek, hivek = [], {}
            for _rid, (fajl, e) in sorted(c.items(), key=lambda x: str(x[0])):
                for s in B._szovegertekek(e, {'headword', 'definition'}):
                    for ref, lathato in re.findall(r'<a [^>]*?data-ref="([^"]+)"[^>]*>(.*?)</a>', s):
                        m = re.match(r'(.+?) (\d+)[:.](\d+)', ref)
                        k = m and self.konyv.get(m[1].replace(' ', ''))
                        lathato = B._CIMKE_RX.sub('', lathato)
                        if k:
                            hivek.setdefault((k, int(m[2]), int(m[3])), (fajl, lathato))
                    t = nfc(B._CIMKE_RX.sub('', s))
                    szovegek.append((fajl, ' '.join(t.split()), msh(t)))
            self.memo[st] = (szovegek, hivek)
        return self.memo[st]

    HIV = re.compile(r'(?<![\w:])(?:((?:[1-5] ?)?[A-ZÁÉÍÓÖŐÚÜ][A-Za-záéíóöőúüű]+)\.? ?)?(\d{1,3})[:·](\d{1,3})')

    def hivek(self, elozo, darab, utana=''):
        """A `darab`-ot érintő igehelyek (a könyv a megelőző szövegből is öröklődik; a könyvnév-csere fejezet:verse az
        utána álló szövegből jön)."""
        t, konyv, ki = elozo + darab + utana, None, set()
        for m in self.HIV.finditer(t):
            if m[1]:
                konyv = self.konyv.get(m[1].replace(' ', ''), konyv if m[1] in ('Qr', 'Kt') else None)
            if m.end() > len(elozo) and m.start() < len(elozo) + len(darab) and konyv:
                ki.add((konyv, int(m[2]), int(m[3])))
        return ki


def keres_heber(szovegek, f, pontos):
    for fajl, p, c in szovegek:
        hay, minta = (p, f) if pontos else (c, msh(f))
        if minta and egesz(hay, minta) >= 0:
            return fajl, f
    return None


def itel(ck, st, elozo, regi, uj, utana):
    """(kategória-alap, tanútétel vagy '', régi-idézet, fajta): alap = 'uj' | 'regi' | 'mindketto' | 'egyik_sem' |
    'nincs_cikk'."""
    szovegek, refek = ck(st)
    if not szovegek:
        return 'nincs_cikk', '', None, '', ''
    fr, fu = futamok(regi), futamok(uj)
    hr = [x for x in fr if x not in fu]
    hu = [x for x in fu if x not in fr]
    rr, ru = ck.hivek(elozo, regi, utana), ck.hivek(elozo, uj, utana)
    rr, ru = rr - ru, ru - rr
    idezet = None
    if hu or hr or ru or rr:
        fajta = 'héber' if hu or hr else 'igehely'
        pontos = {'u': bool(hu or ru) and all(keres_heber(szovegek, x, True) for x in hu) and all(x in refek for x in ru),
                  'r': bool(hr or rr) and all(keres_heber(szovegek, x, True) for x in hr) and all(x in refek for x in rr)}
        if pontos['u'] or pontos['r']:
            van, szint = pontos, 'pontos'
        else:
            van = {'u': bool(hu or ru) and all(keres_heber(szovegek, x, False) for x in hu)
                   and all(x in refek for x in ru),
                   'r': bool(hr or rr) and all(keres_heber(szovegek, x, False) for x in hr)
                   and all(x in refek for x in rr)}
            szint = 'mássalhangzós'
        if van['u']:
            jelolt = sorted((x for x in hu if len(x) >= 2), key=len, reverse=True)
            if jelolt:
                t = keres_heber(szovegek, jelolt[0], szint == 'pontos')
                idezet = t if szint == 'pontos' else None
            elif ru:
                idezet = next((refek[x] for x in sorted(ru) if len(refek[x][1].strip()) >= 2), None)
        # a régi alak az újban benne áll (puszta beszúrás): a régi megléte nem szól az új ellen
        if hr and not van['u'] and all(any(x in y for y in hu) for x in hr):
            van['r'] = False
        ridez = None
        if van['r']:
            if hr:
                t = keres_heber(szovegek, max(hr, key=len), szint == 'pontos')
                ridez = t
            else:
                ridez = refek[sorted(rr)[0]]
    else:
        fajta, szint = 'egyéb', 'pontos'
        a, b = nfc(' '.join(regi.split())), nfc(' '.join(uj.split()))
        keres = lambda m: next(((f, m) for f, p, _ in szovegek if len(m) >= 3 and egesz(p, m) >= 0), None)
        ua, ra = keres(b), keres(a)
        # a rövidebb alak a hosszabbon belül is illeszkedne: a beágyazott találat nem bizonyít
        if a != b and a in b:                # puszta beszúrás: a régi megléte nem szól az új ellen
            ra = None
        elif ua and ra and b in a:
            ua = None
        van, idezet, ridez = {'u': bool(ua), 'r': bool(ra)}, ua, ra
    alap = ('mindketto' if van['u'] and van['r'] else 'uj' if van['u'] else 'regi' if van['r'] else 'egyik_sem')
    tetel = ''
    if alap == 'uj' and szint == 'pontos' and idezet and idezet[0]:
        fajl, q = idezet
        q = q.strip()
        if len(''.join(q.split())) >= 2 and '::' not in q and ';;' not in q:
            tetel = 'SEFARIA_BDB::%s::igazol::%s' % (fajl, q)
    return alap, tetel, ridez, szint, fajta


KAT = ('1 két tanú', '2 csak Sefaria', '3 csak TAHOT', '4 ELLENTMOND', '5 mindkettő áll', '6 egyik sem',
       '7 nincs cikk')


def main():
    ir = '--ir' in sys.argv
    with open(os.path.join(GY, NAPLO), encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    ix = {c: i for i, c in enumerate(sorok[1].split('\t'))}
    ck = Cikkek(os.environ['PARDES_TANU_BDB'])
    jegyzek = B.Jegyzek.betolt(GY)
    ma = B.Tablak(GY)
    tabla_i = {}
    tabla, ell, kategoriak = collections.defaultdict(collections.Counter), [], []
    versek = V.Versek()
    vn = V.Naplo(versek)
    stat = collections.Counter()
    for n in range(2, len(sorok)):
        m = sorok[n].split('\t')
        if len(m) != len(ix) or m[ix['fajta']] != 'csere':
            continue
        r = {c: m[i] for c, i in ix.items()}
        kulcs = B.kulcs_bont(r['kulcs'])
        ck_i = (r['tabla'], r['kulcs'])
        if ck_i not in tabla_i:
            tabla_i[ck_i] = ma.tabla(r['tabla']).keres(r['kulcs'])
        cella = ma.tabla(r['tabla']).cella(tabla_i[ck_i], r['mezo'])
        p = int(r['pozicio'])
        ny = 'angol' if r['tabla'].endswith('bdb_szakaszok.tsv') else 'magyar'
        tanuk = [x for x in r['tanuk'].split(' ;; ') if x and not x.startswith('SEFARIA_BDB::')]
        tahot = any(x.startswith('TAHOT::') for x in tanuk)
        alap, tetel, ridez, szint, fajta = itel(ck, kulcs['strong'], cella[max(p - 200, 0):p], r['regi'], r['uj'],
                                                cella[p + len(r['uj']):p + len(r['uj']) + 12])
        res = 'res_dalet' in r['ok'].split('+')
        proba = vn.proba(r) if alap == 'regi' or (res and not tetel) else None
        # verstanú: a res_dalet és az ellentmondó cseréknél, ha az idézett vers az újat igazolja, a régit nem
        if proba and proba['eredmeny'] == 'uj':
            h, q = proba['uj'][0]
            item = 'TAHOT::%s::igazol::%s' % (h, q.strip())
            if jegyzek.idezet_megvan('TAHOT', h, q.strip()):
                stat['verstanú ' + ny] += 1
                if item not in tanuk and not tahot:
                    tanuk.insert(0, item)
                    tahot = True
        if tetel:
            _nev, fajl, _i, q = tetel.split('::', 3)
            if jegyzek.idezet_megvan('SEFARIA_BDB', fajl, q):
                tanuk.append(tetel)
                stat['Sefaria-tétel beírva ' + ny] += 1
            else:
                stat['a tanúkapu nem találja ' + ny] += 1
        if alap == 'regi':
            kat = '4 ELLENTMOND'
        elif alap == 'mindketto':
            kat = '5 mindkettő áll'
        elif alap == 'uj':
            kat = '1 két tanú' if tahot else '2 csak Sefaria'
        elif tahot:
            kat = '3 csak TAHOT'
        else:
            kat = '7 nincs cikk' if alap == 'nincs_cikk' else '6 egyik sem'
        ok = r['ok']
        osztalyok = ['azonositatlan'] if ok.startswith('azonositatlan') else ok.split('+')
        if fajta != 'igehely':
            osztalyok = ['hivatkozas (nem igehely: pótjel, idegen írás)' if o == 'hivatkozas' else o
                         for o in osztalyok]
        kategoriak.append([r['azon'], ny, kulcs['strong'], kulcs.get('sorszam') or kulcs.get('jelentes_szam', ''),
                           ok, kat, szint if alap in ('uj', 'regi', 'mindketto') else '', fajta])
        for o in osztalyok:
            tabla[(o, ny)][kat] += 1
        tabla[('ÖSSZES CSERE', ny)][kat] += 1
        if szint and alap in ('uj', 'regi', 'mindketto'):
            stat['egyezés szintje %s %s %s' % (kat, ny, szint)] += 1
        if fajta:
            stat['fajta %s %s %s' % (fajta, ny, kat)] += 1
        if kat == '4 ELLENTMOND':
            fajl, q = ridez
            ell.append([r['azon'], ny, kulcs['strong'], kulcs.get('sorszam') or kulcs.get('jelentes_szam', ''), ok,
                        r['regi'], r['uj'], szint, fajl, q, 'TAHOT' if tahot else '', ', '.join(proba['versek']),
                        ' | '.join('%s: %s' % (h, versek.szoveg(h)) for h in proba['versek'] if h in versek.vers),
                        proba['eredmeny']])
            stat['ellentmondó, vers: %s %s' % (proba['eredmeny'], ny)] += 1
        m[ix['tanuk']] = ' ;; '.join(tanuk)
        sorok[n] = '\t'.join(m)
    for k, v in sorted(stat.items()):
        print(k, v)
    md = ['', '## Sefaria BDB mint második tanú', '',
          'scope=a napló cserei, a szócikk saját BDB-cikke | forras=archivum/bdb_egyreteg/sefaria_tanu_meres.py, '
          'Sefaria-archívum (BDB / BDB Aramaic Dictionary) | ts=2026-12-23', '',
          'A 4. csoport név szerint: `ellentmondas.tsv`. A 4., 5. csoport pontos, ennek híján mássalhangzós egyezés; a '
          '`tanuk` mezőbe csak pontos, egyoldalú egyezés került (angol %d, magyar %d tétel), ezért az 1–2. oszlop '
          'tartalmazza a csak mássalhangzós igazolást is.' % (stat['Sefaria-tétel beírva angol'],
                                                          stat['Sefaria-tétel beírva magyar']), '',
          '| osztály | nyelv | %s | csere |' % ' | '.join(KAT), '|---|---|%s---|' % ('---|' * len(KAT))]
    for (o, ny), c in sorted(tabla.items(), key=lambda x: (x[0][0] != 'ÖSSZES CSERE', x[0])):
        md.append('| %s | %s | %s | %d |' % (o, ny, ' | '.join(str(c[k]) for k in KAT), sum(c.values())))
    md += ['', 'Ebből tanútétel is áll mindkét oldalon (TAHOT és SEFARIA_BDB): %d csere.'
           % sum(1 for s in sorok if 'TAHOT::' in s and 'SEFARIA_BDB::' in s),
           '', 'A több osztályú csere minden osztályában számít. Korlát: a keresés a cikk egészében néz, nem a csere '
           'helyén; egyszavas alaknál az egyezés gyenge bizonyíték, a hiány nem cáfolat.', '']
    print('\n'.join(md))
    print('ellentmondás:', len(ell))
    if ir:
        with open(os.path.join(GY, NAPLO), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(sorok))
        with open(os.path.join(GY, ELL), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(['# A Sefaria BDB-cikk a RÉGI alakot írja, az újat nem (F241-KI23.9). Mérés, nem javítás.',
                               'azon\tnyelv\tstrong\tszakasz\tok\tregi\tuj\tegyezes\tsefaria_fajl\tsefaria_idezet\t'
                               'masik_tanu\tidezett_vers\tvers_szavai\tvers_igazolja'] + ['\t'.join(x) for x in ell])
                    + '\n')
        V.tsv_ir('kategoriak.tsv', 'A cserék Sefaria-kategóriája (F241-KI23.9). Fogyasztó nem olvassa.',
                 ['azon', 'nyelv', 'strong', 'szakasz', 'ok', 'kategoria', 'egyezes', 'fajta'], kategoriak)
        with open(os.path.join(GY, OSSZ), encoding='utf-8') as f:
            regi = f.read().split('\n## Sefaria BDB mint második tanú')[0]
        regi = regi.replace('Két független tanúval: **0** (angol 0, magyar 0).',
                            'Az első két táblázat a TAHOT-tanút számolja; a Sefaria-tanú az utolsó szakaszban.')
        with open(os.path.join(GY, OSSZ), 'w', encoding='utf-8', newline='\n') as f:
            f.write(regi.rstrip('\n') + '\n' + '\n'.join(md))
        print('írva', os.path.getsize(os.path.join(GY, NAPLO)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
