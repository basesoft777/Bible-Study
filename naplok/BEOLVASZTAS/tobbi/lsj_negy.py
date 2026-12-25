"""KI23.3 — a D71 kiterjesztése négy szóra (G1672, G1673, G1674, G2203; a szerkesztő, 2026-12-25: „a javaslat szerint”):
ELŐKÉSZÍTÉS. Négy csere-sor a 249 soros lista alakjában, vak ítéletlap és külön megoldókulcs. Adatot nem ír, a beadandó
listát (lsj_csere_irhato.tsv) nem érinti; a sorok oda csak a független olvasó ítélete után kerülhetnek.

  python naplok/BEOLVASZTAS/tobbi/lsj_negy.py PERSEUS_XML_MAPPA

A szócikk azonosítója kézi (`manual`): az összetett TBESG-lemma miatt a gépi kulcs nem találja (lsj_potszoveg.py, KEZI).
"""
import os
import random
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
from lsj_vak_minta import tabla, rovid, J, GY  # noqa: E402
from sornaplo import alap_commit  # noqa: E402
import lsj_elotag as EL  # noqa: E402
import regi_proba as RP  # noqa: E402
import szaraz_proba as P  # noqa: E402

NEGY = {'G1672': 'eng5#n33819', 'G1673': 'eng5#n33822', 'G1674': 'eng5#n33824', 'G2203': 'eng7#n46195'}
ARANY = '%.1f' % (4271 * 1000 // 4274 / 10)      # mint a lsj_zaras.py-ban
TS = '2026-12-25'


def ki(nev, szoveg):
    with open(os.path.join(ITT, nev), 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)


def main(perseus_mappa):
    P.perseus_ellenoriz(perseus_mappa)
    per = {P.azon(e): e for e in J.perseus_beolvas(perseus_mappa)}
    nyers = J.nyers_tabla(os.path.join(GY, J.NYERS))
    hash_ = {r['strong']: r['cella_hash'] for r in tabla('lsj_potszoveg.tsv')}
    with open(os.path.join(ITT, 'lsj_csere_irhato.tsv'), encoding='utf-8') as f:
        fej = [s for s in f.read().split('\n') if not s.startswith('#')][0].split('\t')
    sorok = []
    for s, a in NEGY.items():
        e = per[a]
        regi, perseus = nyers[s], e['text']
        uj = EL.javit(s, perseus)
        assert P.sha1(regi) == hash_[s], s
        assert uj == perseus, (s, 'előtag-javítás is érinti')
        idezet = uj[:80].strip()
        assert '::' not in idezet and ';;' not in idezet, s
        kat, proba = RP.lsj_mezo(s, regi, uj)
        print(s, e['key_uni'], 'régi alak:', kat, '|', len(uj), 'karakter')
        kulcs = 'Strong_padded=' + s
        r = dict(tabla='konkordancia/LSJ_teljes.tsv', kulcs=kulcs, mezo='Teljes_szocikk', elofordulas='1/1', regi=regi, uj=uj,
                 ok='lsj_potszoveg_perseus', tanuk='PERSEUS_XML@%s::%s::igazol::%s' % (ARANY, kulcs, idezet),
                 indok='A1_nev_helyorzo; a Perseus-LSJ szócikke (%s); a TBESG-lemma összetett, ezért az azonosító kézi (manual); '
                       'D71 kiterjesztve: a szerkesztő, 2026-12-25: „a javaslat szerint”.' % e['key'],
                 proveniencia='scope=%s | forras=PerseusDL/lexica@%s %s (kézi azonosító: lsj_potszoveg.py) | ts=%s'
                              % (s, J.PERSEUS_COMMIT, a, TS),
                 regi_proba=proba, cella_hash=hash_[s])
        sorok.append(r)
    fejsor = ('# GENERÁLT: naplok/BEOLVASZTAS/tobbi/lsj_negy.py | scope=G1672, G1673, G1674, G2203 (vak ítélet előtt; nem beadandó) '
              '| forras=PerseusDL/lexica@%s + LSJ_teljes.tsv | alap=%s | ts=%s\n'
              % (J.PERSEUS_COMMIT, alap_commit('konkordancia/LSJ_teljes.tsv'), TS))
    ki('lsj_negy_csere.tsv', fejsor + ''.join('\t'.join(x) + '\n' for x in [fej] + [[r[o] for o in fej] for r in sorok]))

    # vak lap a lsj_vak_minta.py mintájára: a régi cella a modul sablonmondata (felismerhető volna), ezért helyette csali:
    # betűrendben közeli, a mérésben `teljes` ítéletű másik szó modul-szócikke
    szo = {}
    with open(os.path.join(GY, J.TBESG), encoding='utf-8-sig') as f:
        for s in f.read().split('\n'):
            p = s.split('\t')
            if len(p) > 6 and p[0][:1] == 'G' and p[0][1:5].isdigit():
                szo.setdefault(p[0][:5], (p[3].strip(), p[5].strip(), p[6].strip()))
    jo = [r for r in tabla('lsj_meres.tsv') if r['itelet_095'] == 'teljes']
    rnd = random.Random(2303)
    sorrend = list(sorok)
    rnd.shuffle(sorrend)
    lap, kulcs = [], [('tetel', 'csoport', 'strong', 'perseus_oldal', 'masik_fajta', 'masik_strong')]
    for i, r in enumerate(sorrend):
        s = r['kulcs'].split('=')[1]
        poz = sorted(jo, key=lambda x: (abs(int(x['strong'][1:]) - int(s[1:])), x['strong']))[:6]
        m = rnd.choice([x for x in poz if x['tbesg_lemma'] != szo[s][0]])['strong']
        p, csali = rovid([r['uj']]), rovid([nyers[m]])
        ford = rnd.random() < 0.5
        a, b = (csali, p) if ford else (p, csali)
        az = 'N%d' % (i + 1)
        lap.append('### %s\nszó: %s · %s · %s\nA: %s\nB: %s\n' % ((az,) + szo[s] + (a, b)))
        kulcs.append((az, 'd71_negy', s, 'B' if ford else 'A', 'csali', m))
    utasitas = ('Vak ítéletlap (4 tétel). Tételenként külön ítéld meg az A és a B szöveget a „szó:” sorhoz: sajat (a szó saját '
                'szócikke) | szulo (szülőszócikk, amely a szót tárgyalja) | vegyes (saját és idegen is) | mas (másik szó) | '
                'nem_dont.\nKimenet, soronként, tabulátorral: tétel, A ítélete, B ítélete, megjegyzés.\n\n')
    ki('lsj_negy_vak_lap.txt', utasitas + '\n'.join(lap))
    ki('lsj_negy_vak_kulcs.tsv', '\n'.join('\t'.join(k) for k in kulcs) + '\n')


if __name__ == '__main__':
    main(sys.argv[1])
