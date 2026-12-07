"""F268.5: a karcsú olvasó alulról számolt becslése a 66 „kell” kártyából (terv 2.8).

Bemenet: a tervezőtábla kartyak.json-ja (artifact d5408205-…, verzió 1796627466-a866) és a 12 új kártya
(naplok/plusz_adatblokk_2026-12-06/uj_kartyak.json); a kell-lista a naplok/F268_OLVASO_TERV.md 2.8-ból.
A besorolás (kategória, szakasz, csoport, óra) kézi értelmezés a `mai_hely` mezőből és a pardes.db
táblalistájából (manual); az órák a ×1,7 előtti session-órák, a szorzást a szkript végzi.

Használat: python naplok/f268_mockup/alulrol_szamolas.py <kartyak.json> [<kimenet.tsv>]
"""
import json
import os
import re
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# kategória: K = ma kész és megjelenik; B = az adat megvan, bekötendő; U = új (adat vagy kulcs hiányzik)
# szakasz: 1 = ingyenes alap olvasó offline-nal; 2 = vers nézet (kibontott rész) és előfizetés;
#          M = a mai lapon marad (a karcsú olvasó nem írja át: szó-lap tanulmányi része, keresőlap)
# csoport: a munka egysége; ora: ×1,7 előtti session-óra kártyánként; megj: egy sor
B = {
 # --- 1. szakasz: A0 fejezetnézet, bibliaválasztó, offline
 'szoveg.karoli':      ('K', '1', 'A0 szöveg és bibliaválasztó', 0.25, 'a fejezetlap szövegoszlopa; offline csomag része'),
 'biblia.modern':      ('K', '1', 'A0 szöveg és bibliaválasztó', 0.25, 'bibliaválasztó'),
 'biblia.kjv':         ('K', '1', 'A0 szöveg és bibliaválasztó', 0.25, 'bibliaválasztó; a folyó szöveg közkincs (DT210)'),
 'vers.kjv':           ('K', '1', 'A0 szöveg és bibliaválasztó', 0.0, 'kész, de a Strong-réteg licence tisztázatlan: nyilvánosan nem jelenhet meg, munka most nincs'),
 # --- 1. szakasz: R1 rövid szókártya (ingyenes, offline)
 'vers.par':           ('K', '1', 'R1 szókártya, rövid', 0.25, 'Károli–Strong pár; offline'),
 'szoveg.par':         ('K', '1', 'R1 szókártya, rövid', 0.25, 'az A0 aláhúzás-kapcsolója (alapból ki)'),
 'szo.szotar':         ('K', '1', 'R1 szókártya, rövid', 0.25, 'alapszótár; offline'),
 'szo.szotar@g':       ('K', '1', 'R1 szókártya, rövid', 0.25, 'a görög glossza magyarul 4,9%: a fordítás (N177, kb. 5 USD) adatmunka, nem olvasó-munka'),
 'szo.bdb_apparatus':  ('K', '1', 'R1 szókártya, rövid', 0.25, 'rövid alak az ingyenesben (S28); a teljes a 2. szakasz kapuja mögött'),
 'szo.magyar_gorog':   ('K', '1', 'R1 szókártya, rövid', 0.25, 'mint a BDB'),
 'vers.morf_hu':       ('K', '1', 'R1 szókártya, rövid', 0.25, 'magyar feloldás'),
 'vers.macula_morf':   ('K', '1', 'R1 szókártya, rövid', 0.25, 'kód, alapból ki'),
 'szo.ebben':          ('K', '1', 'R1 szókártya, első sor (módosul)', 1.0, 'a szókártya első sora a versre érvényes pont forrásjelöléssel (2.2): ma a szó-panelen követő blokk'),
 'vers.jelentespont':  ('B', '1', 'R1 szókártya, első sor (módosul)', 3.0, 'adat kész (bdb_vers_jelentes, thayer_vers_jelentes); blokk + osztály (pontos/egyjelentésű/közelítő/nyelvtani): a felmérés 3 órája (PLUSZ_ADATBLOKK 10.)'),
 'szo.kiejtes':        ('B', '1', 'R1 szókártya, kiejtés', 1.0, 'szabálytáblák a pardes.db-ben; a szó-panelre: a felmérés 1 órája'),
 't.kiejtes_heber_kivetelek': ('B', '1', 'R1 szókártya, kiejtés', 0.0, 'adatként a szo.kiejtes mögött (1 sor), annak órájában'),
 'vers.gorog_morf':    ('U', '1', 'R1 szókártya, görög alak', 3.0, 'nincs a pardes.db-ben (konkordancia/Macula_gorog.tsv); betöltés + magyar kódkulcs: a felmérés 3 órája; az első kiadás kód-feloldással is indulhat'),
 # --- 1. szakasz: saját kereszthivatkozás (jel az A0-n, panel)
 'vers.motivum':       ('K', '1', 'Saját kereszthivatkozás: jel és panel (módosul)', 1.0, 'ma a Motívum fülön; új: a margójel az A0-n (249 igehely) és a panel elején'),
 'vers.kapcsolat':     ('K', '1', 'Saját kereszthivatkozás: jel és panel (módosul)', 0.5, 'a panel saját részébe, funkcióval és indoklással'),
 't.motivum_kapcsolatok': ('B', '1', 'Saját kereszthivatkozás: jel és panel (módosul)', 0.5, 'adat a pardes.db-ben (3 sor); a panel saját részébe'),
 't.igehely_tartomany': ('B', '1', 'Saját kereszthivatkozás: jel és panel (módosul)', 0.5, 'adat a pardes.db-ben (1 408 sor); az „1Móz 14:18-20” alak feloldása a jelhez'),
 'lex.kivonat':        ('B', '1', 'Saját kereszthivatkozás: jel és panel (módosul)', 1.0, 'a lexikonlap generált kivonatából versenként egy sor; az ALVIL-001 kivonata ma helyőrző (forráshiány, nem olvasó-munka)'),
 'vers.tanulmany':     ('K', '1', 'Saját kereszthivatkozás: jel és panel (módosul)', 0.25, 'a motívumsor mellé'),
 'vers.kh':            ('K', '1', 'Kereszthivatkozás panel, külső rész', 0.25, 'a saját rész alá, forrásjelöléssel'),
 'vers.tsk':           ('K', '1', 'Kereszthivatkozás panel, külső rész', 0.5, 'szavazat szerinti sorrend (N282)'),
 'vers.tipnr':         ('K', '1', 'A0 névjel', 0.25, 'a „nevek” kapcsoló mögött'),
 # --- 2. szakasz: vers nézet és kibontott rész (R2)
 'vers.karoli':        ('K', '2', 'R2 vers nézet: csempék', 0.25, ''),
 'vers.heber_csempe':  ('K', '2', 'R2 vers nézet: csempék', 0.25, ''),
 'biblia.tahot':       ('K', '2', 'R2 vers nézet: csempék', 0.25, ''),
 'biblia.tagnt':       ('K', '2', 'R2 vers nézet: csempék', 0.25, ''),
 'vers.eredeti':       ('K', '2', 'R2 vers nézet: csempék', 0.25, ''),
 'vers.ubs':           ('K', '2', 'R2 vers nézet: csempék', 0.25, '„angol eredeti”'),
 't.frazis_pozicio':   ('B', '2', 'R2 vers nézet: csempék', 1.0, 'adat a pardes.db-ben (1,1 millió sor); a Károli-pár kiemelése'),
 'vers.nyelvtani':     ('B', '2', 'R2 vers nézet: nyelvtan', 1.5, 'adat kész (grammatikai_strongok); a felmérés 1,5 órája'),
 'vers.lxx_csempe':    ('K', '2', 'R2 vers nézet: LXX-kapcsoló', 0.25, ''),
 'vers.lxx_szavak':    ('K', '2', 'R2 vers nézet: LXX-kapcsoló', 0.25, 'a konkordancia (2.15) R3-on is'),
 'vers.macula_gorog':  ('K', '2', 'R2 vers nézet: LXX-kapcsoló', 0.25, ''),
 'vers.lxx_dontes':    ('K', '2', 'R2 vers nézet: LXX-kapcsoló', 0.25, ''),
 'biblia.lxx':         ('K', '2', 'R2 vers nézet: LXX-kapcsoló', 0.25, ''),
 'vers.lxx_tobblet':   ('B', '2', 'R2 vers nézet: LXX-kapcsoló', 1.0, 'a blokk kész, de az LXX_tobblet_szakaszok tábla nincs a pardes.db-ben: 106 jelölt sor betöltésre vár'),
 'vers.versszamozas':  ('K', '2', 'R2 vers nézet: eltérésjelzők', 0.5, 'csak eltérésnél be: feltételes megjelenítés'),
 'vers.lxx_versszam':  ('K', '2', 'R2 vers nézet: eltérésjelzők', 0.25, 'mint fent'),
 'vers.valtozat':      ('B', '2', 'R2 vers nézet: eltérésjelzők', 3.0, 'adat kész, de nincs a pardes.db-ben (konkordancia/TAGNT_valtozatok.tsv, SBLGNT_apparatus.tsv); betöltés + blokk: a felmérés 3 órája'),
 # --- 2. szakasz: R3 előfizetői mélység (a szó-lap teljes mélysége)
 't.bdb_karoli':       ('B', '2', 'R3 előfizetői mélység: új bekötés', 1.0, 'adat a pardes.db-ben (62 526 sor); a magyar BDB-szócikk igehelyeinél: a felmérés 1 órája'),
 'szo.rokon_nyelvek':  ('B', '2', 'R3 előfizetői mélység: új bekötés', 1.0, 'adat kész, de nincs a pardes.db-ben (konkordancia/BDB_rokon_irasok.tsv): a felmérés 1 órája'),
 'szo.bdb_angol':      ('K', '2', 'R3 előfizetői mélység: kapu mögé', 0.1, '„angol eredeti”; csak a jogosultság-kapu'),
 'szo.thayer':         ('K', '2', 'R3 előfizetői mélység: kapu mögé', 0.1, 'mint fent'),
 'szo.tbesh':          ('K', '2', 'R3 előfizetői mélység: kapu mögé', 0.1, 'mint fent'),
 'szo.tbesg':          ('K', '2', 'R3 előfizetői mélység: kapu mögé', 0.1, 'mint fent'),
 'szo.sdbh':           ('K', '2', 'R3 előfizetői mélység: kapu mögé', 0.1, 'mint fent'),
 'szo.sdgnt':          ('K', '2', 'R3 előfizetői mélység: kapu mögé', 0.1, 'mint fent'),
 'szo.ubs_dbh':        ('K', '2', 'R3 előfizetői mélység: kapu mögé', 0.1, 'mint fent'),
 'szo.ubs_dntg':       ('K', '2', 'R3 előfizetői mélység: kapu mögé', 0.1, 'mint fent'),
 'szo.oshl_csalad':    ('K', '2', 'R3 előfizetői mélység: kapu mögé', 0.1, 'mint fent'),
 'szo.lsj':            ('K', '2', 'R3 előfizetői mélység: kapu mögé', 0.1, 'mint fent'),
 # --- a mai lapon marad (a karcsú olvasó nem írja át)
 'szo.karoli_alakok':  ('K', 'M', 'Szó-lap, tanulmányi rész (mai lap)', 0.0, 'a mai szó-panelen; a 2.16 hamis-párhuzam jelzés új szabály: a mai lapon nem jelenik meg'),
 'szo.karoli_alakok@g': ('K', 'M', 'Szó-lap, tanulmányi rész (mai lap)', 0.0, 'mint fent'),
 'szo.elofordulas':    ('K', 'M', 'Szó-lap, tanulmányi rész (mai lap)', 0.0, ''),
 'szo.elofordulas@g':  ('K', 'M', 'Szó-lap, tanulmányi rész (mai lap)', 0.0, ''),
 'szo.usz':            ('K', 'M', 'Szó-lap, tanulmányi rész (mai lap)', 0.0, ''),
 'szo.lxx_bridge':     ('K', 'M', 'Szó-lap, tanulmányi rész (mai lap)', 0.0, ''),
 'szo.heber_hatter':   ('K', 'M', 'Szó-lap, tanulmányi rész (mai lap)', 0.0, ''),
 'kereses.szo':        ('K', 'M', 'Keresőlap (mai lap)', 0.0, 'a nem fizetőnek cím- és kivonat-keresés (DT1003) a jogosultság-munka része'),
 'kereses.frazis':     ('K', 'M', 'Keresőlap (mai lap)', 0.0, ''),
 'kereses.strong':     ('K', 'M', 'Keresőlap (mai lap)', 0.0, 'a két Strong egy versben (5.6) offline indexe nem a karcsú része'),
 'kereses.heber':      ('K', 'M', 'Keresőlap (mai lap)', 0.0, ''),
}

# a mai lapon maradó kártyák ára, ha a végső állapotban az új felületre kerülnek (a karcsú 5. „később” oszlopa)
KESOBB = {'Szó-lap, tanulmányi rész (mai lap)': 0.25, 'Keresőlap (mai lap)': 0.5}
SZ = 1.7


def kell_lista():
    t = open(os.path.join(R, 'naplok', 'F268_OLVASO_TERV.md'), encoding='utf-8').read()
    sec = t.split('**A kell-kártyák útonként**')[1].split('### 2.9')[0]
    return re.findall(r'^\| `([^`]+)`', sec, re.M)


def main(kartyak, ki=None):
    K = {k['id']: k for k in json.load(open(kartyak, encoding='utf-8'))}
    for x in json.load(open(os.path.join(R, 'naplok', 'plusz_adatblokk_2026-12-06', 'uj_kartyak.json'), encoding='utf-8')):
        K.setdefault(x['id'], x)
    kell = kell_lista()
    assert len(kell) == 66, len(kell)
    assert set(kell) == set(B), (set(kell) ^ set(B))
    sorok = []
    for i in kell:
        kat, sz, cs, ora, megj = B[i]
        sorok.append([i, K[i]['tipus'], K[i]['mai_hely'], kat, sz, cs, ora, megj])
    if ki:
        with open(ki, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\t'.join(['kartya', 'tipus', 'mai_hely', 'kategoria', 'szakasz', 'csoport', 'ora_nyers', 'megjegyzes']) + '\n')
            for s in sorok:
                f.write('\t'.join(str(x).replace('\t', ' ') for x in s) + '\n')
    # összesítés
    kat_sz = defaultdict(int)
    for s in sorok:
        kat_sz[(s[3], s[4])] += 1
    print('kategória × szakasz:', dict(sorted(kat_sz.items())))
    cs = defaultdict(lambda: [0, 0.0, set(), set()])
    for s in sorok:
        c = cs[(s[4], s[5])]
        c[0] += 1; c[1] += s[6]; c[2].add(s[3]); c[3].add(s[0])
    ossz = defaultdict(float)
    print('| szakasz | csoport | kártya | kategória | óra (nyers) | ×1,7 |')
    for (sz, nev), (n, o, kk, ids) in sorted(cs.items()):
        print(f'| {sz} | {nev} | {n} | {"/".join(sorted(kk))} | {o:.2f} | {o*SZ:.1f} |')
        ossz[sz] += o
    for sz in sorted(ossz):
        print(f'szakasz {sz}: {ossz[sz]:.2f} nyers, {ossz[sz]*SZ:.1f} ×1,7')
    kes = sum(KESOBB[s[5]] for s in sorok if s[4] == 'M')
    print(f'később (a mai lapon maradók átírása): {kes:.2f} nyers, {kes*SZ:.1f} ×1,7')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
