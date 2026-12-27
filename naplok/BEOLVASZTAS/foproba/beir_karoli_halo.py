#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""beir_karoli_halo.py — a Károli-háló elutasítási sorainak beírása a KI16.7 listáiból (F241-KI23.26).

    python …/foproba/beir_karoli_halo.py          próba, nem ír
    python …/foproba/beir_karoli_halo.py --ir     beírás; bármely eltérésnél semmi nem íródik
    python …/foproba/beir_karoli_halo.py --regi 99f624faf     a teljes régi sorok lenyomata (karoli_halo_regi.tsv); a lista új sorainál

Bemenet: naplok/KI16_7_ELOKESZITES/{csere,okok_csere,arva_olvasoi_indoklasok,blokk_csere}.tsv; szabály: ugyanott ATADO.md, „Amit a
beírónak egy commitban kell megtennie”. A régi sort nem a sorszám, hanem a tartalom azonosítja: a kulcs (id, igehely, jelölttípus, cél,
és az indoklás, a keresés sha1-e), és a teljes régi sornak is a lista készítésekori sornak kell lennie (`karoli_halo_regi.tsv`: a
`dontes`, a `karoli_szo` és minden más mező), a többi listánál a teljes régi sor sha1-e; mindnek pontosan egyszer kell állnia. Üres vagy csonka lista
(listak.tsv, `sorok`) megállít; beírás után a táblákat visszaolvassa, és a listákkal veti össze. Az új kulcsú sor a régi sor
helye után áll, a lista sorrendjében. A `dontes_ref` végére a D77, a D102 és a sorra vonatkozó DT-F241 jel kerül."""
import argparse
import collections
import hashlib
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
GY = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lista_meret as LM  # noqa: E402

K = 'naplok/KI16_7_ELOKESZITES/'
REGI = 'naplok/BEOLVASZTAS/foproba/karoli_halo_regi.tsv'
KULCS = ('id', 'igehely', 'jelolt_tipus', 'cel_id', 'indoklas_sha1', 'forras_kereses_sha1')
LISTAK = ('csere.tsv', 'okok_csere.tsv', 'arva_olvasoi_indoklasok.tsv', 'blokk_csere.tsv')
JEL, OKOK, OLV = 'adat/jeloltek.tsv', 'adat/elutasitasi_okok.tsv', 'adat/olvasoi_indoklasok.tsv'
# a döntéssorok hatóköre (dontesek/uj/f241-ki16-7-elokeszites.md); minden más sor: D77, D102
DONTES = {'DT-F241keloa': {('HAMART-001', 'Mt 7:16')},
          'DT-F241kelob': {('TEREMT-001', 'Jób 41:31'), ('TEREMT-001', 'Ézs 44:27')},
          'DT-F241keloc': {('HAMART-001', v) for v in ('Ján 7:49', 'Ján 19:5', 'Mk 15:17')} | {('TEREMT-001', 'Ez 26:20')}
          | {('ALVIL-001', v) for v in ('Ez 26:20', 'Ez 31:14', 'Ez 32:23', 'Ez 32:24', 'Ján 11:31', 'Bír 21:2', '2Kir 20:3', 'Mk 7:26')}}


def sha1(s):
    return hashlib.sha1(s.encode('utf-8')).hexdigest()


def olvas(rel):
    with open(os.path.join(GY, *rel.split('/')), encoding='utf-8', newline='') as f:
        return f.read().split('\n')


def lista(nev):
    s = [x.split('\t') for x in olvas(K + nev) if x and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]]


def sorindex(t):
    """{a régi sor kulcsa: [sorindex]} a jeloltek.tsv soraira."""
    fi = next(i for i, x in enumerate(t) if x and not x.startswith('#'))
    fej, index = t[fi].split('\t'), collections.defaultdict(list)
    for i, x in enumerate(t[fi + 1:], fi + 1):
        if x:
            m = dict(zip(fej, x.split('\t')))
            index[m['id'], m['igehely'], m['jelolt_tipus'], m['cel_id'], sha1(m['indoklas']), sha1(m['forras_kereses'])].append(i)
    return index


def regi_ir(alap):
    """A lista régi sorainak teljes sor szerinti lenyomata a megadott commit táblájából."""
    t = subprocess.run(['git', '-C', GY, 'show', '%s:%s' % (alap, JEL)], capture_output=True, check=True).stdout.decode('utf-8').split('\n')
    index, ki = sorindex(t), {}
    for r in lista('csere.tsv'):
        k = (r['id'], r['regi_igehely'], r['jelolt_tipus'], r['cel_id'], r['regi_indoklas_sha1'], r['regi_forras_kereses_sha1'])
        if len(index[k]) != 1:
            sys.exit('HIBA: a régi sor %d-szer áll: %s' % (len(index[k]), k[:2]))
        ki[k] = sha1(t[index[k][0]])
    with open(os.path.join(GY, *REGI.split('/')), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# A Károli-háló listájának régi sorai: a kulcs és a TELJES régi sor sha1-e | GENERÁLT: beir_karoli_halo.py --regi %s\n'
                '# proveniencia: scope=%scsere.tsv régi sorai | forras=%s:%s | ts=2026-12-27\n' % (alap, K, alap, JEL))
        f.write('\t'.join(KULCS + ('sor_sha1',)) + '\n' + ''.join('\t'.join(k + (h,)) + '\n' for k, h in ki.items()))
    print('%s: %d régi sor' % (REGI, len(ki)))
    return 0


def ref(regi, motivum, versek):
    jelek = ['D77', 'D102'] + [d for d, h in DONTES.items() if any((motivum, v) in h for v in versek)]
    return ' · '.join([regi] * bool(regi) + [j for j in jelek if j not in regi.split(' · ')])


def visszaolvas(elotte):
    """A beírt táblák a lemezről, a listák felől mérve (nem a memóriabeli tervhez). `elotte`: {út: a sorok az írás előtt}. -> bajok."""
    baj, t = [], olvas(JEL)
    s = [x.split('\t') for x in t if x and not x.startswith('#')]
    fej, van = s[0], collections.Counter()
    for x in s[1:]:
        m = dict(zip(fej, x))
        van[m['id'], m['igehely'], m['jelolt_tipus'], m['cel_id'], m['forras_kereses'], m['indoklas'], m['karoli_szo']] += 1
    cs = lista('csere.tsv')
    for r in cs:
        if r['sorsa'] != 'megszunik' and van[r['id'], r['uj_igehely'], r['jelolt_tipus'], r['cel_id'], r['uj_forras_kereses'],
                                            r['uj_indoklas'], r['uj_karoli_szo']] != 1:
            baj.append('%s: a lista új sora nem áll pontosan egyszer: %s %s' % (JEL, r['id'], r['uj_igehely']))
    novekmeny = sum(r['sorsa'] == 'uj' for r in cs) - sum(r['sorsa'] == 'megszunik' for r in cs)
    if len(t) - len(elotte[JEL]) != novekmeny:
        baj.append('%s: %+d sor, a lista szerint %+d' % (JEL, len(t) - len(elotte[JEL]), novekmeny))
    t = olvas(OKOK)
    for r in lista('okok_csere.tsv'):
        if t.count(r['uj_sor'].replace('⇥', '\t')) != 1 or t.count(r['regi_sor'].replace('⇥', '\t')):
            baj.append('%s: a lista új sora nem áll, vagy a régi megmaradt: %s' % (OKOK, r['uj_sor'][:60]))
    arva = {r['sor_sha1'] for r in lista('arva_olvasoi_indoklasok.tsv')}
    t = olvas(OLV)
    if any(x and sha1(x) in arva for x in t) or len(elotte[OLV]) - len(t) != len(arva):
        baj.append('%s: nem pontosan a lista %d árva sora tűnt el' % (OLV, len(arva)))
    blokk = collections.defaultdict(list)
    for r in lista('blokk_csere.tsv'):
        blokk[r['fajl']].append(r)
    for ut, rs in blokk.items():
        fej = next(x for x in elotte[ut] if x and not x.startswith('#')).split('\t')
        kell = collections.Counter(elotte[ut])
        for r in rs:
            regi = elotte[ut][int(r['fajl_sora']) - 1]
            kell[regi] -= 1
            if r['muvelet'] != 'torles':
                m = regi.split('\t')
                m[fej.index('blokk')] = r['uj_blokk']
                kell['\t'.join(m)] += 1
        if +kell != collections.Counter(olvas(ut)):
            baj.append('%s: a beírt blokklista nem a lista szerinti' % ut)
    return baj


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ir', action='store_true')
    ap.add_argument('--regi', metavar='COMMIT', help='a teljes régi sorok lenyomatának újraírása ebből a commitból')
    a = ap.parse_args()
    if a.regi:
        return regi_ir(a.regi)
    meret = LM.bajok(GY, [K + x for x in LISTAK])
    if meret:
        print('\n'.join('HIBA: ' + x for x in meret) + '\nírás előtt megállt; hiba: %d' % len(meret))
        return 1
    T, hiba, db = {JEL: olvas(JEL), OKOK: olvas(OKOK), OLV: olvas(OLV)}, [], collections.Counter()

    # 1. jeloltek.tsv
    t = T[JEL]
    fi = next(i for i, x in enumerate(t) if x and not x.startswith('#'))
    fej = t[fi].split('\t')
    index = sorindex(t)
    teljes = {tuple(x[:-1]): x[-1] for x in (y.split('\t') for y in LM.adatsorok(os.path.join(GY, *REGI.split('/')))[1:])}
    helyre = collections.OrderedDict()          # régi sorindex -> az új sorok (a megszűnőnél üres)
    for r in lista('csere.tsv'):
        k = (r['id'], r['regi_igehely'], r['jelolt_tipus'], r['cel_id'], r['regi_indoklas_sha1'], r['regi_forras_kereses_sha1'])
        if len(index[k]) != 1:
            hiba.append('jeloltek: a régi sor %d-szer áll: %s %s' % (len(index[k]), r['id'], r['regi_igehely']))
            continue
        if teljes.get(k) != sha1(t[index[k][0]]):
            hiba.append('jeloltek: a teljes régi sor nem a lista készítésekori: %s %s' % (r['id'], r['regi_igehely']))
            continue
        uj = helyre.setdefault(index[k][0], [])
        db[r['sorsa']] += 1
        if r['sorsa'] == 'megszunik':
            continue
        m = dict(zip(fej, t[index[k][0]].split('\t')))
        m.update(igehely=r['uj_igehely'], forras_kereses=r['uj_forras_kereses'], indoklas=r['uj_indoklas'], karoli_szo=r['uj_karoli_szo'],
                 dontes_ref=ref(m['dontes_ref'], r['id'], r['versek'].split('; ')))
        uj.append('\t'.join(m[o] for o in fej))
    T[JEL] = [y for i, x in enumerate(t) for y in (helyre[i] if i in helyre else [x])]
    kulcsok = collections.Counter(tuple(dict(zip(fej, x.split('\t')))[o] for o in ('id', 'igehely', 'jelolt_tipus', 'cel_id'))
                                  for x in T[JEL][fi + 1:] if x)
    regik = collections.Counter(tuple(dict(zip(fej, x.split('\t')))[o] for o in ('id', 'igehely', 'jelolt_tipus', 'cel_id'))
                                for x in t[fi + 1:] if x)
    hiba += ['jeloltek: kettőzött kulcs: %s' % (k,) for k, n in kulcsok.items() if n > max(1, regik[k])]

    # 2. elutasitasi_okok.tsv: két minta; 3. olvasoi_indoklasok.tsv: az árva sorok törlése
    for r in lista('okok_csere.tsv'):
        regi, uj = (r[o].replace('⇥', '\t') for o in ('regi_sor', 'uj_sor'))
        if T[OKOK].count(regi) != 1 or sha1(uj) != r['uj_sor_sha1']:
            hiba.append('elutasitasi_okok: a régi sor %d-szer áll: %s' % (T[OKOK].count(regi), regi[:60]))
            continue
        T[OKOK][T[OKOK].index(regi)] = uj
        db['okok'] += 1
    arva = {r['sor_sha1'] for r in lista('arva_olvasoi_indoklasok.tsv')}
    talalt = collections.Counter(sha1(x) for x in T[OLV] if x and sha1(x) in arva)
    hiba += ['olvasoi_indoklasok: az árva sor %d-szer áll: %s' % (talalt[h], h) for h in arva if talalt[h] != 1]
    T[OLV] = [x for x in T[OLV] if not x or sha1(x) not in arva]
    db['arva'] = sum(talalt.values())

    # 4. a három blokklista: a teljes régi sor sha1-e; az azonos sorok közül a lista sorszáma dönt
    blokk = collections.defaultdict(list)
    for r in lista('blokk_csere.tsv'):
        blokk[r['fajl']].append(r)
    for ut, rs in blokk.items():
        t = T[ut] = olvas(ut)
        fej_b = next(x for x in t if x and not x.startswith('#')).split('\t')
        torol = set()
        for r in rs:
            i = int(r['fajl_sora']) - 1
            if i >= len(t) or sha1(t[i]) != r['sor_sha1']:
                hiba.append('%s %s. sor: nem a lista régi sora' % (ut, r['fajl_sora']))
                continue
            m = dict(zip(fej_b, t[i].split('\t')))
            if (m['igehely'], m['blokk']) != (r['igehely'], r['regi_blokk']):
                hiba.append('%s %s. sor: más vers vagy blokk' % (ut, r['fajl_sora']))
            elif r['muvelet'] == 'torles':
                torol.add(i)
                db['blokk_torles'] += 1
            else:
                m['blokk'] = r['uj_blokk']
                t[i] = '\t'.join(m[o] for o in fej_b)
                db['blokk_csere'] += 1
        T[ut] = [x for i, x in enumerate(t) if i not in torol]
    zaro = 'jeloltek: csere %d, új %d, törölt %d; okok: %d; árva: %d; blokk: csere %d, törölt %d; hiba: %d' % (
        db['megmarad'], db['uj'], db['megszunik'], db['okok'], db['arva'], db['blokk_csere'], db['blokk_torles'], len(hiba))
    baj = LM.zarosor_baj('adatok', 'karoli_halo_zarosor', zaro)
    hiba += [baj] if baj and not hiba else []
    for h in hiba[:40]:
        print('HIBA: ' + h)
    print(zaro)
    if hiba:
        return 1
    if a.ir:
        elotte = {ut: olvas(ut) for ut in T}
        for ut, t in T.items():
            with open(os.path.join(GY, *ut.split('/')), 'w', encoding='utf-8', newline='') as f:
                f.write('\n'.join(t))
        baj = visszaolvas(elotte)
        print('\n'.join(['HIBA, beírás után: ' + x for x in baj] + ['beírva: %d fájl; visszaolvasva, eltérés: %d' % (len(T), len(baj))]))
        return 1 if baj else 0
    return 0


if __name__ == '__main__':
    sys.exit(main())
