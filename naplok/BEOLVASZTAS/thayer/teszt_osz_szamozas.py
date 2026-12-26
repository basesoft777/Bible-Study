#!/usr/bin/env python
"""Ismert, kézzel ellenőrzött esetek az `osz_szamozas.py` méréséhez (F241 KI23.4 előkészítés). Nem ír."""
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import osz_szamozas as O  # noqa: E402


def main():
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'naplo.tsv')):
        print('a versszámok már be vannak írva (naplo.tsv): a mérés bemenete, a beírás előtti tábla nincs meg; a beírt állapotot a '
              '`kapu_versszam.py --alap` és a `versszam_tabla.py --ellenoriz` méri. A teszt kimarad.')
        return 0
    kim, ki = O.kimenetek()                                  # beolvassa a modulokat is
    s = {(r[0], r[2]): dict(zip(O.FEJ, r)) for r in ki}
    M = O.Modell()
    hibak = []

    def egyenlo(nev, kapott, vart):
        if kapott != vart:
            hibak.append('%s: kapott %r, várt %r' % (nev, kapott, vart))

    def sor(nev, kulcs, **vart):
        r = s.get(kulcs)
        if r is None:
            hibak.append('%s: nincs sor %r' % (nev, kulcs))
            return
        for k, v in vart.items():
            egyenlo('%s.%s' % (nev, k), r[k], v)

    # LXX-zsoltár: „Psa 18:15 (Ps. 19:15>)”
    sor('lxx_zsoltar', ('G3051', '5'), thayer_szam='Zsolt 18:15', masodik_szam_a_szovegben='19:15', rend='lxx',
        karoli_helyes='Zsolt 19:15', olvaso_ma='teves_cel', biztos_ketes='biztos')
    # feliratos zsoltár (LXX 33 = MT/Károli 34, angolul eggyel kisebb versszám)
    sor('feliratos', ('G0018', '15'), thayer_szam='Zsolt 33:13', rend='lxx', karoli_helyes='Zsolt 34:13')
    egyenlo('felirat_jelzo', 'felirat_vers' in s[('G0018', '15')]['eltolas'], True)
    egyenlo('zs34_szamok', (M.szamok(('Zsolt', 34, 13))['angol'], M.szamok(('Zsolt', 34, 13))['lxx']),
            ({(34, 12)}, {(33, 13)}))
    # Jóel 2–3 / 3–4
    sor('joel', ('G0129', '29'), thayer_szam='Jóel 2:31', rend='angol=karoli', karoli_helyes='Jóel 2:31', olvaso_ma='jo')
    egyenlo('joel_szamok', M.szamok(('Jóel', 2, 31))['heber'], {(3, 4)})
    # Mal 3–4: a modell négy száma, és a Thayer „Mal 4:4 (3:22)” helye nyitott marad
    z = M.szamok(('Mal', 4, 1))
    egyenlo('mal_szamok', (z['heber'], z['lxx'], z['angol']), ({(3, 19)}, {(3, 19)}, {(4, 1)}))
    sor('mal', ('G2243', '4'), masodik_szam_a_szovegben='3:22', rend='nem_eldontheto', biztos_ketes='ketes')
    # Királyok: LXX 3 Királyok 20 ↔ 21 csere; 1Sám 20:42/21:1 határ
    sor('kiralyok_lxx', ('G1096', '142'), thayer_szam='1Kir 20:3', rend='lxx', karoli_helyes='1Kir 21:3', olvaso_ma='teves_cel')
    sor('1sam_hatar', ('G1515', '34'), thayer_szam='1Sám 20:42', karoli_helyes='1Sám 20:42', olvaso_ma='jo')
    egyenlo('2sam_nem_vitas_model', M.vitas('2Sám', (7, 14), M.jeloltek('2Sám', (7, 14))), False)
    # nem vitás hely: a mindhárom rendben azonos 1Móz 15:8, nincs a listában
    egyenlo('nem_vitas', M.vitas('1Móz', (15, 8), M.jeloltek('1Móz', (15, 8))), False)
    egyenlo('nem_vitas_nincs_sor', [r for r in ki if r[3] == '1Móz 15:8'], [])
    # az olvasó tokenizálója elnyeli a könyvsorszámmal kezdődő hivatkozást („, 3Móz”), a javított nem
    t = 'ApCsel 11:9 (3Móz 13:13, 3Móz 13:17, 3Móz 13:28)'
    egyenlo('javitott_tok', [x[:2] for x in O.tokenek(t)], [(11, 9), (13, 13), (13, 17), (13, 28)])
    egyenlo('olvaso_tok', [x[:2] for x in O.tokenek(t, olvaso=True)], [(11, 9), (13, 13), (13, 3), (13, 28)])
    # B2: átváltás-próba, minta, `_TH_FOLYT` javítás, lapok
    def tsv(ut):
        sorok = [x.split('\t') for x in kim[ut].split('\n') if x and not x.startswith('#')]
        return [dict(zip(sorok[0], r)) for r in sorok[1:]]

    at = {r['sorkulcs']: r for r in tsv(O.KI_A)}
    egyenlo('atvaltas_lxx', (at['G3051:5']['mai'], at['G3051:5']['uj'], at['G3051:5']['biztos_ketes']),
            ('Zsolt 18:15', 'Zsolt 19:15', 'biztos'))
    egyenlo('atvaltas_egyezo_nincs', 'G1515:34' in at, False)
    mi = tsv(O.KI_M)
    egyenlo('minta_db', len(mi), 40)
    egyenlo('minta_olvasott', [r for r in mi if r['eredmeny'] == 'nincs_olvasva'], [])
    egyenlo('minta_nincs_zsolt', [r for r in mi if r['thayer_szam'].startswith('Zsolt')], [])
    import re
    uj = re.compile(O.FOLYT_UJ)
    egyenlo('folyt_uj_konyv', uj.match(', 3Móz 13:17'), None)
    egyenlo('folyt_uj_vers', uj.match(', 17, 20').group(1), '17')
    lp = tsv(O.KI_L)
    egyenlo('lapok_reszhalmaz', {r['id'] for r in lp} <= {'ALVIL-001', 'ANTROP-001', 'HAMART-001', 'ISTENTISZT-001'}, True)
    egyenlo('lap_korlat_van', any(r['fajta'] == 'felso_korlat' for r in lp), True)
    # könyvszabály: a Zsolt 10–146 ketes helyei LXX szerint; a zárójeles második számra nem alkalmazzuk
    egyenlo('szabaly_zsolt', (at['G0603:1']['uj'], at['G0603:1']['alap']), ('Zsolt 37:7', 'ket_itelet(gep+vak); konyv_szabaly(Zsolt_10-146:lxx)'))
    egyenlo('jer_nincs_szabaly', [r for r in at.values() if r['alap'].startswith('konyv_szabaly(Jer')], [])
    egyenlo('folyt_uj_pont_nelkul', uj.match(', 15 Judit 10:9').group(1), '15')
    # 3. szerkesztői döntés (2026-12-23): teendő, csoport, cikkbeli alak
    egyenlo('dontes_zsolt', (at['G5356:1']['csoport'], at['G5356:1']['teendo'], at['G5356:1']['cikk_alak']),
            ('zsoltar', 'atvaltas', 'Zsolt 103:4 (Septuaginta-számozás: 102:4)'))
    egyenlo('dontes_allapot', at['G5356:1']['allapot'].startswith('irhato'), True)
    egyenlo('dontes_egyeb', sorted({r['allapot'].split()[0] for r in at.values() if r['csoport'] == 'egyeb_konyv'}), ['irhato', 'nyitott'])
    egyenlo('istentiszt', [(at[k]['teendo'], at[k]['cikk_alak']) for k in ('G1941:34', 'G1941:35', 'G1941:36')],
            [('valtozatlan', 'Zsolt 3:2'), ('valtozatlan', 'Zsolt 6:2'), ('valtozatlan', 'Zsolt 7:2')])
    egyenlo('ketes_uj_ures', [r['sorkulcs'] for r in at.values() if (r['teendo'] in ('nincs_link', 'nyitott')) != (r['uj'] == '')
                              or (r['teendo'] in ('nincs_link', 'nyitott')) != (r['biztos_ketes'] == 'ketes')], [])
    egyenlo('ketes_nincs_alak', [r['sorkulcs'] for r in at.values()
                                 if r['teendo'] in ('nincs_link', 'nyitott') and r['cikk_alak'] != r['thayer_szam']], [])
    modell = O.MODELL[0]
    itel = O.itelet_tabla()                                  # két egyező ítélet az egyetlen jelöltet is felülírhatja
    egyenlo('ketes_nincs_egyetlen_jelolt', [k for k in at if at[k]['teendo'] == 'nincs_link'
                                            and itel.get(tuple(k.split(':')), {}).get('vegso') != 'nincs_link'
                                            and O.egy_jelolt(O.EXTRA[tuple(k.split(':'))])], [])
    egyenlo('modell_van', modell is not None, True)
    egyenlo('par_elso', at['G2309:189']['cikk_alak'], 'Zsolt 40:7 (Septuaginta-számozás: 39:7)')
    egyenlo('par_masodik', (at['G2309:191']['uj'], at['G2309:191']['cikk_alak'].startswith('(nem ismétlődik')),
            (at['G2309:189']['uj'], True))
    egyenlo('par_forditott', at['G0880:2']['cikk_alak'], 'Zsolt 115:5 (Septuaginta-számozás: 113:13)')
    egyenlo('kezi_ketes', (at['G0932:130']['uj'], at['G2982:3']['uj']), ('Zsolt 145:11', 'Zsolt 22:2'))
    # a kétféle olvasat (vak/versszam_itelet.tsv): a Tervező javításai, gyenge szabály magában nem elég, nyitott sor nem ír
    egyenlo('tervezo', [(at[k]['teendo'], at[k]['uj']) for k in ('G3772:189', 'G2428:1', 'G2250:224', 'G0194:2', 'G2372:20', 'G5578:19')],
            [('valtozatlan', 'Dán 4:23'), ('atvaltas', 'Jób 41:3'), ('valtozatlan', 'Sof 1:18'), ('atvaltas', 'Jer 25:15'),
             ('atvaltas', 'Jer 25:15'), ('atvaltas', 'Jer 27:9')])
    egyenlo('gyenge_szabaly_magaban', [k for k, r in at.items() if r['alap'].startswith(O.NEM_BIZONYITEK)], [])
    egyenlo('nyitott_sorok', {k for k, r in at.items() if r['teendo'] == 'nyitott'},
            {':'.join(k) for k, i in itel.items() if i['vegso'] == 'nyitott'})
    egyenlo('nyitott_allapot', [k for k, r in at.items() if (r['teendo'] == 'nyitott') == r['allapot'].startswith('irhato')], [])
    egyenlo('itelet_ervenyesul', [':'.join(k) for k, i in itel.items() if i['vegso_vers'] and at[':'.join(k)]['uj'] != i['vegso_vers']], [])
    # második vak kör: a szóegyezéses zsoltársorok mind olvasva; két egyező vak ítélet dönt, különben a sor nyitott
    egyenlo('szoegyezes_magaban', [k for k, r in at.items() if r['alap'] == 'szo_az_lxx_versben' and r['teendo'] == 'atvaltas'], [])
    egyenlo('masodik_olvaso', [(at[k]['teendo'], at[k]['uj'], at[k]['alap']) for k in ('G4172:21', 'G2535:1', 'G5547:16')],
            [('atvaltas', 'Zsolt 48:3', 'ket_itelet(vak+vak2)'), ('valtozatlan', 'Zsolt 104:24', 'ket_itelet(vak+vak2)'),
             ('nincs_link', '', 'ket_itelet(vak+vak2)')])
    egyenlo('masodik_olvaso_elter', [at[k]['teendo'] for k in ('G0214:2', 'G2288:80', 'G3053:5')], ['nyitott'] * 3)
    # a kiírás A mintája: a Septuaginta-felirat csak ott áll, ahol a szám nem közös a héberrel és az angollal
    egyenlo('a_thayernel', (at['G0026:2']['cikk_alak'], at['G5555:3']['cikk_alak']),
            ('Préd 9:3 (a Thayernél: 9:1)', '2Móz 39:13 (Septuaginta-számozás: 36:20)'))
    for h in hibak:
        print('HIBA', h)
    print('teszt_osz_szamozas: %s' % ('%d hiba' % len(hibak) if hibak else 'rendben'))
    return int(bool(hibak))


if __name__ == '__main__':
    sys.exit(main())
