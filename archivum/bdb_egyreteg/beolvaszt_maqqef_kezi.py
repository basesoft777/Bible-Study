#!/usr/bin/env python
"""ARCHÍV, egyszeri migráció (F241-BDB1, 2026-12-22): a `beolvaszt_maqqef_javit.py` átolvasásának tételes igazításai.

  - VEG: a rendezett futam végéről hiányzó maqqéf (a Sefaria-szövegben a következő, nálunk külön álló szóhoz köt);
  - KOTVE: a „szóköz” ítélet tanúja a szócikk egy másik mondata volt; az adott helyet a saját cikk vagy az idézett vers kötve adja;
  - REND: a futam a saját cikk ugyanazon helyének rendjét kapja, a jelölt-sora törlődik;
  - NYERS: tanú nélküli kötés, a nyers alak áll vissza.
Az angol és a magyar szövegben, a jelölttáblában és a naplókban. `[--ir] [--strong H4210]`; másodszor futtatva megáll. TSV: split / join."""
import hashlib
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

EN, HU, JEL = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv', 'adat/bdb_forras_jelolt.tsv'
N3, IG, MA = ('naplok/BDB_%s_2026-12-22.tsv' % x for x in ('BEOLVASZTAS_3', 'MAQQEF_IGAZOLT', 'MAQQEF_MARADEK'))
TETEL = [  # fajta, Strong, szakasz, mostani, helyes, tanú
    ('VEG', 'H0259', '8', 'האחד את האחד', 'האחד את־האחד', '2Sám 14:6 (TAHOT)'),
    ('VEG', 'H2015', '6', 'סְדֹם וְאֶת י', 'סְדֹם וְאֶת־י', 'BDB02466: וְאֶת־עֲמֹרָה'),
    ('VEG', 'H2329', '2', 'חוּג על ', 'חוּג על־ ', 'BDB02881: חוּג על־פני תהום'),
    ('VEG', 'H3559', '21', 'הכין לבב אֶל ', 'הכין לבב אֶל־ ', 'BDB04407: הכין לבב אֶל־י׳'),
    ('VEG', 'H3611', '3', 'טוֺב מִן ', 'טוֺב מִן־ ', 'BDB04487: טוֹב מִן־הָאַרְיֵה'),
    ('VEG', 'H5414', '35', 'אֶת־פָּנַי אֶל ', 'אֶת־פָּנַי אֶל־ ', 'BDB06591: אֶת־פָּנַי אֶל־אֲדֹנָי'),
    ('VEG', 'H5719', '2', 'עוֺרֵר אֶת חֲ', 'עוֺרֵר אֶת־חֲ', 'BDB07020: עוֹרֵר אֶת־ הֲנִיתוֹ'),
    ('KOTVE', 'H0885', '2', 'בְּנֵי יַעֲקָן', 'בְּנֵי־יַעֲקָן', '5Móz 10:6 (TAHOT)'),
    ('KOTVE', 'H1049', '2', 'בֵּית צוּר', 'בֵּית־צוּר', 'Józs 15:58 (TAHOT)'),
    ('KOTVE', 'H1571', '3', 'גַם הִוא', 'גַם־הִוא', 'BDB01872: וְהִיא־גַס־הִוא; 1Móz 20:5 (TAHOT)'),
    ('KOTVE', 'H1767', '8', 'מַה דַּי', 'מַה־דַּי', 'BDB H1767, 2Krón 30:3: לְמַה־דַּי'),
    ('KOTVE', 'H3588', '23', 'כִּי אִם', 'כִּי־אִם', 'a pár a TAHOT-ban máshol kötve'),
    ('KOTVE', 'H3588', '36', 'כִּי עַל־כֵּן', 'כִּי־עַל־כֵּן', '1Móz 18:5 (TAHOT)'),
    ('KOTVE', 'H4480', '23', 'מִן הוּא', 'מִן־הוּא', 'Ézs 18:2 (TAHOT)'),
    ('NYERS', 'H2022', '2', 'הוֺרֵי עָד', 'הוֺרֵיעָֿד', 'nincs tanú (javasolt olvasat)'),
    ('REND', 'H4210', '2', 'מ ׳קרח לבני־לַמְֿנַצֵּחַ', 'לַמְֿנַצֵּחַ לבני־קרח מ׳', 'BDB02673 (Zsolt 47:1): לַמְֿנַצֵּחַ לבני־קרח מ׳'),
]
nfd = lambda t: unicodedata.normalize('NFD', t)


def olvas(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read().split('\n')


def cserel(t, a, b):
    """Csere, NFD-n összevetve; a szöveg saját alakja (NFC/NFD) marad. (új, darab)"""
    for forma in (lambda x: x, nfd, lambda x: unicodedata.normalize('NFC', x)):
        if forma(a) in t:
            return t.replace(forma(a), forma(b)), t.count(forma(a))
    if nfd(a) in nfd(t):
        raise SystemExit('HIBA: vegyes normálforma: %s' % a)
    return t, 0


def main():
    en, hu, jel, n3, ig, ma = map(olvas, (EN, HU, JEL, N3, IG, MA))
    e = {c: i for i, c in enumerate(en[2].split('\t'))}
    h = {c: i for i, c in enumerate(hu[1].split('\t'))}
    sha = lambda m, t: hashlib.sha1(' '.join(x for x in (m[e['jel']], t) if x).encode('utf-8')).hexdigest()
    csak = sys.argv[sys.argv.index('--strong') + 1] if '--strong' in sys.argv else None
    for fajta, st, sz, a, b, tanu in TETEL:
        if csak and st != csak:
            continue
        db = {}
        rh = uh = None
        for n, s in enumerate(en[3:], 3):
            m = s.split('\t')
            if m[0] == st and m[e['sorszam']] == sz:
                t, db['en'] = cserel(m[e['szoveg']], a, b)
                if not db['en']:
                    raise SystemExit('HIBA: nincs meg (már lefutott?): %s/%s %s' % (st, sz, a))
                if m[e['belso_fejek']]:
                    raise SystemExit('HIBA: belso_fejek kézzel nézendő: %s/%s' % (st, sz))
                rh, uh = sha(m, m[e['szoveg']]), sha(m, t)
                m[e['szoveg']] = t
                o = set() if m[e['eredet']] == 'nyers' else set(m[e['eredet']].split(':', 1)[1].split(','))
                if fajta == 'KOTVE':
                    o.add('maqqef')
                m[e['eredet']] = 'javitott:' + ','.join(sorted(o)) if o else 'nyers'
                en[n] = '\t'.join(m)
        for n, s in enumerate(hu[2:], 2):
            m = s.split('\t')
            if s and m[h['szotar']] == 'BDB' and m[h['strong']] == st and m[h['mezo']] == 'forditas_hu' and m[h['jelentes_szam']] in ('sz' + sz, 'teljes'):
                t, k = cserel(m[h['forditas_hu']], a, b)
                if (st, sz) == ('H3588', '23'):          # csak a maszóra-jegyzet helye (4Móz 35:33; Neh 2:2 után)
                    t0 = m[h['forditas_hu']]
                    i = t0.find('Neh 2:2')
                    if i < 0 or t0.count('Neh 2:2') != 1:
                        raise SystemExit('HIBA: H3588/23 magyar hely')
                    r, k = cserel(t0[i:i + 60], a, b)
                    t = t0[:i] + r + t0[i + 60:]
                db[m[h['jelentes_szam']]] = k
                if m[h['forras_hash']] == rh:
                    m[h['forras_hash']] = uh
                m[h['forditas_hu']] = t
                hu[n] = '\t'.join(m)
        if fajta == 'REND':
            db['jelolt_torolve'] = len(jel)
            jel = [s for s in jel if not (s.split('\t')[0] == st and s.split('\t')[1:2] == [sz] and nfd(s.split('\t')[6]) == nfd(a))]
            db['jelolt_torolve'] -= len(jel)
            ma = [s for s in ma if s.split('\t')[1:2] != [st]]
            for ny, hely in (('en', sz), ('hu', 'teljes')):
                n3.insert(len(n3) - (n3[-1] == ''), '\t'.join([st, hely, ny, 'kezi', a, b, tanu]))
        for n, s in enumerate(jel[3:], 3):
            m = s.split('\t')
            if s and m[0] == st and m[1] == sz:
                m[6], k = cserel(m[6], a.strip(), b.strip())
                db['jelolt'] = db.get('jelolt', 0) + k
                jel[n] = '\t'.join(m)
        kin = 0
        for n in range(len(n3) - 1, 0, -1):
            m = n3[n].split('\t')
            if m[0] != st or not (m[1] in (sz, 'sz' + sz) or m[1] == 'teljes') or m[3] not in ('sef_rend', 'sef_szokoz'):
                continue
            if fajta == 'VEG':
                x = m[5]
                kulcs = nfd(a).strip().split(' ')
                if st == 'H0259' and nfd(x) == nfd('האחד את'):
                    m[4], m[5], m[6] = 'את־האחד האחד', b, tanu
                elif st == 'H2015':
                    m[5], _ = cserel(x, 'סְדֹם וְאֶת', 'סְדֹם וְאֶת־')
                elif nfd(x).endswith(kulcs[1] if st in ('H2329', 'H3611') else nfd('אֶת') if st == 'H5719' else nfd('אֶל')):
                    m[5] = x + '־'
                else:
                    continue
                n3[n] = '\t'.join(m)
                kin += 1
            elif m[3] == 'sef_szokoz' and cserel(nfd(b), nfd(m[4]), '')[1]:
                kin += 1
                if fajta == 'KOTVE':
                    ig.insert(len(ig) - (ig[-1] == ''), '\t'.join(m[:3] + ['kezi_kotve', m[4], m[4], tanu]))
                    del n3[n]
                else:
                    n3[n] = '\t'.join(m[:3] + ['nincs_tanu', m[4], b, tanu])
                    ma.insert(len(ma) - (ma[-1] == ''), '\t'.join([m[2], st, m[1], b, m[4], 'nincs_tanu: ' + tanu]))
            elif fajta == 'NYERS' and nfd(m[4]) == nfd('הוֺרֵי־עָד'):
                kin += 1
                n3[n] = '\t'.join(m[:3] + ['nincs_tanu', m[4], b, tanu])
                ma.insert(len(ma) - (ma[-1] == ''), '\t'.join([m[2], st, m[1], b, m[4], 'nincs_tanu: ' + tanu]))
        print(fajta, st, sz, db, 'naplósor', kin)
    if '--ir' in sys.argv:
        for p, t in ((EN, en), (HU, hu), (JEL, jel), (N3, n3), (IG, ig), (MA, ma)):
            with open(p, 'w', encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(t))
        print('írva')
    return 0


if __name__ == '__main__':
    sys.exit(main())
