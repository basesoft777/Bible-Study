#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F281 jegyzék: a kísérleti olvasófelület elemei (kártyák, lekérdezések, formák, vitatottak) a naplókból, gépi olvasással.

A darabszámokat ellenőrzi; eltérésnél `JegyzekHiba` (a számot nem igazítja). Kézi másolás nincs: minden név, csoport és indok a
megnevezett naplókból jön. A `nyelv`, a `hatokor` és az alapállás szabálya itt áll (szabály, nem adat).

Használat: python eszkozok/olvaso_kiserlet/jegyzek.py   (a darabszámokat írja ki)
"""
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok', 'olvaso_szerver'))

N = os.path.join(GYOKER, 'naplok')
TERV = os.path.join(N, 'F268_OLVASO_TERV.md')
BES = os.path.join(N, 'F268_KULSO_BESOROLAS_2026-12-08')
PLUSZ = os.path.join(N, 'PLUSZ_ADATBLOKK_FELMERES_2026-12-06.md')
FELULET = os.path.join(N, 'OLVASO_FELULET_STATIKUSAN_2026-12-01.md')

MODELLEK = (('astra', 'GPT-6.2 Astra'), ('codex', 'GPT-5.3 Codex'), ('argon', 'Gemini 4 Argon'))

# csak angol forrású kártyák; a többi szótári kártyában magyar fordítás is lehet: „vegyes”
NYELV_EN = {'szo.bdb_angol', 'szo.thayer', 'szo.lsj', 'szo.mcged', 'szo.sece_h', 'szo.sece_g', 'szo.oshl', 'szo.ubs_dntg', 'szo.sdgnt',
            'vers.bsb', 'vers.kjv', 'vers.ubs', 'vers.atyak', 'vers.rabbinikus', 'biblia.kjv', 't.lexikon_hivatkozasok'}
NYELV_VEGYES = {'szo.tbesh', 'szo.tbesg', 'szo.ubs_dbh', 'szo.sdbh', 'szo.tw_h', 'szo.tw_g', 'szo.ebben', 'vers.nave', 'vers.lxx_szavak',
                'vers.macula_morf', 'vers.macula_gorog', 'vers.targum', 'vers.vulgata', 'vers.glossa', 'szo.usz', 'vers.lxx_dontes',
                'szo.bdb_apparatus', 'szo.magyar_gorog', 'szo.szotar', 'szo.szotar@g', 'szo.nyelvtani', 't.bdb_aranyminta'}
# a t.* táblák hatóköre (szó vagy vers kulcsú adat)
T_SZO = {'t.bdb_aranyminta', 't.bdb_forras_javitas', 't.bdb_igehely_javitas', 't.bdb_jp_sefaria', 't.bdb_karoli', 't.karoli_variancia',
         't.kiejtes_heber_kivetelek', 't.lexikon_hivatkozasok', 't.strong_parok', 't.thayer_aranyminta'}
KISERLET = (('kiserlet.lxx_elem', 'Az elem görög LXX-megfelelője a héber elemkártyán', 'vers'),
            ('kiserlet.szolap_link', 'Szó-lap link a héber elemkártyán (csak futó helyi olvasóval nyílik)', 'vers'))


class JegyzekHiba(Exception):
    pass


def olvas(ut):
    with open(ut, encoding='utf-8') as f:
        return f.read()


def ellenoriz(mit, kapott, vart):
    if kapott != vart:
        raise JegyzekHiba('%s: %r, elvárt %r' % (mit, kapott, vart))


def szakasz(szoveg, eleje, vege):
    """A `eleje` címsortól a `vege` címsorig tartó rész (a vége nélkül)."""
    i = szoveg.index('\n' + eleje)
    j = szoveg.index('\n' + vege, i + 1)
    return szoveg[i:j]


def tabla_sorok(szoveg):
    """A markdown-táblák adatsorai (cellalista); a fejléc és az elválasztó kimarad."""
    ki, elozo_elvalaszto = [], False
    for s in szoveg.split('\n'):
        s = s.strip()
        if not s.startswith('|'):
            elozo_elvalaszto = False
            continue
        c = [x.strip() for x in s.strip('|').split('|')]
        if all(re.fullmatch(r':?-{2,}:?', x) for x in c if x):
            elozo_elvalaszto = True
            continue
        if elozo_elvalaszto:
            ki.append(c)
    return ki


def kartya_id(cella):
    m = re.search(r'`([^`]+)`', cella)
    return m.group(1) if m else None


def modell_tsv(fajl, fej):
    """A modellválasz TSV-blokkja: {id: (ítélet, utak, indok)}."""
    sorok = olvas(os.path.join(BES, fajl)).split('\n')
    ki, bent = {}, False
    for s in sorok:
        c = s.split('\t')
        if c[0] == fej[0] and len(c) > 1 and c[1] == fej[1]:
            bent = True
            continue
        if bent:
            if s.startswith('```') or not s.strip():
                if ki:
                    bent = False
                continue
            if len(c) >= 2:
                c += [''] * (4 - len(c))
                ki[c[0].strip().strip('`')] = (c[1].strip(), c[2].strip(), c[3].strip())
    return ki


def vitatott_blokk(mi, tsv, kulcs):
    ml = []
    for rovid, nev in MODELLEK:
        if kulcs not in tsv[rovid]:
            raise JegyzekHiba('a(z) %s modell válaszából hiányzik: %s' % (nev, kulcs))
        it, utak, indok = tsv[rovid][kulcs]
        ml.append({'nev': nev, 'itelet': it, 'utak': utak, 'indok': indok})
    return {'mi': mi, 'modellek': ml}


def kerdesek(terv):
    """{kérdés-azonosító: (kérdés, [kártyák])} a 2.2–2.7 útjaiból."""
    ki = {}
    r = szakasz(terv, '### 2.2', '### 2.8')
    for c in tabla_sorok(r):
        if re.fullmatch(r'\d\.\d+', c[0]):
            ki[c[0]] = (c[1], re.findall(r'`([^`]+)`', c[2]) if len(c) > 7 else [])
    return ki


def kartyak():
    terv = olvas(TERV)
    alap = []
    for s in olvas(os.path.join(BES, 'kerdes_szoveg.md')).split('\n'):
        m = re.match(r'^`([^`]+)` \| ([^|]+) \| (.+)$', s.strip())
        if m:
            alap.append((m.group(1), m.group(2).strip(), m.group(3).strip()))
    ellenoriz('kártyák száma', len(alap), 134)

    kell = {kartya_id(c[0]) for c in tabla_sorok(szakasz(terv, '### 2.8', '### 2.9')) if kartya_id(c[0])}
    nem = {kartya_id(c[0]): c[2] for c in tabla_sorok(szakasz(terv, '### 2.9', '### 2.10')) if kartya_id(c[0])}
    kerd = {kartya_id(c[0]): '%s: %s' % (c[1], c[2]) for c in tabla_sorok(szakasz(terv, '### 2.10', '### 2.11')) if kartya_id(c[0])}
    ellenoriz('kell kártyák', len(kell), 66)
    ellenoriz('nem kell kártyák', len(nem), 66)
    ellenoriz('kérdés kártyák', len(kerd), 2)

    kiem = set()
    for c in tabla_sorok(szakasz(olvas(PLUSZ), '**2.1', '**2.2')):
        if '**Új:**' in c[0] or len(c) < 2:
            continue
        for m in re.finditer(r'`([^`]+)`(\s*\(H, G\))?', c[1]):
            kiem.add(m.group(1))
            if m.group(2):
                kiem.add(m.group(1) + '@g')
    ellenoriz('kiemelt kártyák', len(kiem), 12)

    kq = kerdesek(terv)
    vit = {}
    for c in tabla_sorok(szakasz(olvas(os.path.join(BES, 'OSSZEVETES.md')), '## Kártyák, ahol', '## A szerkesztőre')):
        if kartya_id(c[0]):
            vit[kartya_id(c[0])] = c[1]
    ellenoriz('vitatott kártyák', len(vit), 19)
    tsv = {r: modell_tsv(r + '_valasz.md', ('kartya', 'kell')) for r, _ in MODELLEK}

    from blokkok import BLOKK_ID
    ki = []
    for kid, tipus, leiras in alap:
        if kid in kell:
            csop = 'kell'
            q_ = [k for k, (_, ks) in sorted(kq.items()) if kid in ks]
            indok = '; '.join('%s %s' % (k, kq[k][0]) for k in q_) or 'az olvasóterv 2.8 „kell” listája'
        elif kid in nem:
            csop, indok = 'nem_kell', nem[kid]
        elif kid in kerd:
            csop, indok = 'kerdes', kerd[kid]
        else:
            raise JegyzekHiba('csoport nélküli kártya: %s' % kid)
        b = BLOKK_ID.get(kid.replace('@g', ''))
        cim = str(b.cim) if b else leiras
        if kid.endswith('@g'):
            cim += ' (görög)'
        ki.append({'id': kid, 'nev': cim, 'leiras': leiras, 'tipus': tipus, 'csoport': csop, 'indok': indok,
                   'nyelv': 'en' if kid in NYELV_EN else 'vegyes' if kid in NYELV_VEGYES else 'hu',
                   'hatokor': kartya_hatokor(kid), 'alap': 'be' if csop == 'kell' else 'ki', 'kiemelt': kid in kiem,
                   'vitatott': vitatott_blokk(vit[kid], tsv, kid) if kid in vit else None, 'megjegyzes': None})
    for kid, nev, hat in KISERLET:
        ki.append({'id': kid, 'nev': nev, 'leiras': nev, 'tipus': 'kiserlet', 'csoport': 'kiserlet',
                   'indok': 'a szerkesztő 2026-12-08-i kérése: „Igen, kapcsolhatón”', 'nyelv': 'hu', 'hatokor': hat, 'alap': 'ki',
                   'kiemelt': False, 'vitatott': None, 'megjegyzes': 'nem a 134 kártya része; a héber elemkártyán, az el[].lxx és el[].s mezőből'})
    return ki


def kartya_hatokor(kid):
    p = kid.split('.')[0]
    if p == 'szo':
        return 'szo'
    if p == 'kereses':
        return 'keres'
    if p == 'lex':
        return 'lexikon'
    if p in ('biblia', 'szoveg'):
        return 'fejezet'
    if kid in T_SZO:
        return 'szo'
    return 'vers'


LEK_HATOKOR = {'P1': 'szo', 'P2': 'keres', 'P3': 'szo', 'P4': 'keres', 'P5': 'keres', 'P6': 'szo', 'P7': 'vers', 'P8': 'lexikon',
               'P9': 'vers', 'P10': 'fejezet', 'P11': 'vers', 'P11b': 'vers', 'P12': 'lexikon', 'P13': 'szo', 'P14': 'szo', 'P15': 'szo',
               'P16': 'keres', 'P17': 'vers', 'P18': 'lexikon', 'P19': 'szo', 'P20': 'vers', 'P21': 'vers', 'P22': 'vers', 'P24': 'lexikon',
               'P25': 'lexikon', 'P26': 'lexikon', 'Pugras': 'keres', 'PD3': 'szo', 'PD4': 'keres'}


def lekerdezes_id(pont, nev):
    if pont == '11. sz.':
        return 'P11b'
    if re.fullmatch(r'\d+', pont):
        return 'P' + pont
    m = re.search(r'\((D\d)\)', nev)
    if m:
        return 'P' + m.group(1)
    if 'igehely-ugrás' in nev:
        return 'Pugras'
    raise JegyzekHiba('ismeretlen lekérdezés-pont: %r %r' % (pont, nev))


def lekerdezesek():
    terv = olvas(TERV)
    kq = kerdesek(terv)
    sorok = tabla_sorok(szakasz(terv, '## 3b', '## 4.'))
    ellenoriz('lekérdezések száma', len(sorok), 29)
    ossz = olvas(os.path.join(BES, 'OSSZEVETES2.md'))
    vit = {}
    for c in tabla_sorok(szakasz(ossz, '## Lekérdezések, ahol', '## Mockup-elemek')):
        vit['P' + c[0]] = c[2]
    ellenoriz('vitatott lekérdezések', len(vit), 6)
    tsv = {r: modell_tsv(r + '_valasz2.md', ('lekerdezes', 'hely')) for r, _ in MODELLEK}
    ki, szam = [], {}
    for c in sorok:
        pont, nev, hely, ut, megj = c[0], c[1], c[3], c[4], c[6] if len(c) > 6 else ''
        kid = lekerdezes_id(pont, nev)
        csop = ('lexikonlap' if hely == 'lexikonlap' else 'mockup' if hely == 'a mockupon' else 'kizart' if hely == 'kizárva'
                else 'olvaso' if hely.startswith('olvasó') else None)
        if csop is None:
            raise JegyzekHiba('ismeretlen hely: %r' % hely)
        szam[csop] = szam.get(csop, 0) + 1
        kerd = [kq[k][0] for k in re.findall(r'\d\.\d+', ut) if k in kq]
        leiras = ' '.join(kerd) or nev
        ki.append({'id': kid, 'nev': nev, 'leiras': leiras, 'csoport': csop,
                   'indok': '; '.join(x for x in (ut if ut != '—' else '', megj) if x) or hely,
                   'nyelv': 'hu', 'hatokor': LEK_HATOKOR[kid], 'alap': 'be' if csop in ('olvaso', 'mockup') else 'ki', 'kiemelt': False,
                   'vitatott': vitatott_blokk(vit[kid], tsv, kid) if kid in vit else None, 'megjegyzes': None})
    ellenoriz('lekérdezés-csoportok', (szam.get('olvaso'), szam.get('mockup'), szam.get('lexikonlap'), szam.get('kizart')), (21, 1, 6, 1))
    ellenoriz('lekérdezés-azonosítók', len({x['id'] for x in ki}), 29)
    return ki


def fm_hatokor(n):
    if n in ('3', '4', '5', '6', '7', '8'):
        return 'keres'
    if n in ('19', '26', '27') or n.isdigit() and 36 <= int(n) <= 42:
        return 'szo'
    if n.isdigit() and 43 <= int(n) <= 47:
        return 'lexikon'
    if n in ('15', '16', '17', '28', '29', '33', '34'):
        return 'vers'
    return 'fejezet'


F_FM = {'F7': 'FM26', 'F9': 'FM28', 'F1': 'FM30', 'F15': 'FM31', 'F2': 'FM35', 'F6': 'FM36'}


def formak():
    terv = olvas(TERV)
    sorok = [c for c in tabla_sorok(szakasz(terv, '## 3. Forma', '## 3b')) if re.fullmatch(r'\d+[ab]?', c[0])]
    ellenoriz('FM-elemek száma', len(sorok), 47)
    vit = {}
    ossz = olvas(os.path.join(BES, 'OSSZEVETES2.md'))
    for c in tabla_sorok(szakasz(ossz, '## Mockup-elemek', '## Hiányzó')):
        vit[c[0]] = c[2]
    ellenoriz('vitatott elemek', len(vit), 18)
    tsv = {r: modell_tsv(r + '_valasz2.md', ('elem', 'sors')) for r, _ in MODELLEK}
    ki, szam = [], {}
    for c in sorok:
        n, nev, eredet, hordoz, ut, sors, megj = (c + [''] * 7)[:7]
        csop = {'marad': 'marad', 'nem kell': 'nem_kell', 'a mockupon': 'mockup'}.get(sors)
        if csop is None:
            raise JegyzekHiba('ismeretlen sors: %r (FM%s)' % (sors, n))
        szam[csop] = szam.get(csop, 0) + 1
        fid = 'FM' + n
        ki.append({'id': fid, 'nev': nev, 'leiras': megj or nev, 'csoport': csop, 'indok': '%s; útvonal: %s' % (eredet, ut), 'nyelv': 'hu',
                   'hatokor': fm_hatokor(n), 'alap': 'ki' if csop == 'nem_kell' else 'be', 'kiemelt': False,
                   'vitatott': vitatott_blokk(vit[fid], tsv, fid) if fid in vit else None, 'megjegyzes': None, 'megfelel': None,
                   'eredet': eredet, 'hordoz': re.findall(r'`([^`]+)`', hordoz)})
    ellenoriz('FM-csoportok', (szam.get('marad'), szam.get('nem_kell'), szam.get('mockup')), (36, 10, 1))
    fsz = tabla_sorok(szakasz(olvas(FELULET), '## 2.', '## 3.'))
    f21 = [c for c in fsz if re.fullmatch(r'F\d+', c[0]) and int(c[0][1:]) <= 21]
    ellenoriz('F1–F21', [c[0] for c in f21], ['F%d' % i for i in range(1, 22)])
    hat = {x['id']: x['hatokor'] for x in ki}
    for c in f21:
        # a zárójelben a forrásul szolgáló szoftverek neve áll: a felületre nem kerül (brief 2. szakasz 2. pont)
        ki.append({'id': c[0], 'nev': re.sub(r'\s*\([^()]*(?:\([^()]*\)[^()]*)*\)\s*$', '', c[1]).split('Guide: ')[-1].strip(), 'leiras': '', 'csoport': 'mas_szoftver', 'indok': 'más szoftverek felületi funkciója (%s)' % c[2],
                   'nyelv': 'hu', 'hatokor': hat.get(F_FM.get(c[0]), 'fejezet'), 'alap': 'ki', 'kiemelt': False, 'vitatott': None,
                   'megjegyzes': None, 'megfelel': F_FM.get(c[0])})
    return ki


def jegyzek():
    return {'kartyak': kartyak(), 'lekerdezesek': lekerdezesek(), 'formak': formak()}


if __name__ == '__main__':
    j = jegyzek()
    for k, v in j.items():
        cs = {}
        for x in v:
            cs[x['csoport']] = cs.get(x['csoport'], 0) + 1
        print(k, len(v), cs, 'vitatott:', sum(1 for x in v if x['vitatott']), 'kiemelt:', sum(1 for x in v if x['kiemelt']))
