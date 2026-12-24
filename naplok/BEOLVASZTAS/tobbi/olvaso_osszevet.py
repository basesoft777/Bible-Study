#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: az olvasói szöveg összevetése a beírás előtti és utáni fa között (a fogyasztók saját függvényeivel).

    python naplok/BEOLVASZTAS/tobbi/olvaso_osszevet.py --elotte MAPPA --utana MAPPA [--ki MAPPA]

Mindkét fát külön folyamat olvassa (`--kinyer MAPPA`), a saját `eszkozok/` moduljaival. Mért réteg (romlás = a megjelenített
szöveg vagy lista változik, kivéve a név szerint kimondott ismert változást):
  lsj_olvaso    az olvasó LSJ-blokkja a 907 érintett Strongra (`azonossag/meres.py`, `blokkok._r_lsj`)
  lsj_tabla     a `pardes.db` `lsj` táblája (`lsj_forras_javit.alkalmaz`), minden sor
  lsj_jelzes    a javítótábla típusa, jelzése és szövege (a lapgen szülő-jelzése)
  lsj_nyers     a nyers cellát olvasók: `szo_eredet.lsj_fej_zarojel`, `lexikon_general.lsj_csonk` (ismert változás)
  lxx_token     a Macula-token görög Strongja a javítósegéden át (`lxx_strong_javitas.javit`)
  lxx_hid       `lxx_strong_javitas.bridge_sorok` (a `pardes.db` `lxx_bridge` táblája)
  versmegf      `tanulmany_kinyer.versmegfeleltetes` versenként, a `proveniencia` mező nélkül (a `tabla_elter` és a
                `tabla_leiras` nem olvassa; a javítótábla 7., a fő tábla 6 oszlopos)
  lexikon_lsj   a lexikonlap LSJ-hivatkozásmondata motívumonként (`lexikon_general._hivatkozas_szoveg`, görög 8. szerep)
  kh            a Károli-kereszthivatkozás fogyasztói lánca (`egyedi` + `elfogad`, a `lekerdez.py` szabálya), versenként
  kh_lapgen     a lapgen Károli-listája (`lapgen/bemenet/kereszthiv.py`), versenként
  kh_elvetett   a „nem megerősített, kihagyva” számláló (ismert változás: 0-ra esik)

TSV-olvasás split('\\t') (a csv modul nélkül).
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
ISMERT = ('lsj_nyers', 'kh_elvetett')
# Név szerint elfogadott változás (kapitányi döntés, 2026-12-24, DT-F241ka233a): csak pontosan ez az új mondat.
VART = {('lexikon_lsj', 'ISTENTISZT-001'):
        'a motívum saját tokenjeihez nincs LSJ-sor a `lexikon_hivatkozasok.tsv`-ben; LSJ-szócikk a rokon szavaknál '
        '(alább): G2564.'}
LAPTABLAK = ('elofordulasok', 'motivumok', 'lexikon_hivatkozasok')


def strongok():
    """A 907 érintett LSJ-Strong (255 csere, 652 kiürítés) a listákból (a kinyerő saját fájából független)."""
    ki = []
    for nev in ('lsj_csere_irhato.tsv', 'lsj_potszoveg_csere.tsv'):
        with open(os.path.join(ITT, nev), encoding='utf-8') as f:
            adat = [s for s in f.read().split('\n') if s and not s.startswith('#')]
        i = adat[0].split('\t').index('kulcs')
        ki += [s.split('\t')[i].partition('=')[2] for s in adat[1:]]
    return ki


def kinyer(g):
    """A `g` fa megjelenített rétegei: {réteg: {kulcs: érték}}."""
    for rel in ('eszkozok', 'eszkozok/olvaso_szerver', 'eszkozok/lapgen', 'eszkozok/azonossag'):
        sys.path.insert(0, os.path.join(g, *rel.split('/')))
    import meres
    import lsj_forras_javit as LJ
    import lxx_strong_javitas as L
    import tanulmany_kinyer as TK
    import karoli_kh_szuro as K
    import szo_eredet
    import lexikon_general as LG
    ki = {}

    fa = meres.Fa(g)
    ki['lsj_olvaso'] = {s: fa.olvaso('LSJ', s) for s in sys.stdin.read().split()}
    con = fa.con()
    ki['lsj_tabla'] = {r[0]: r[1] for r in con.execute('select strong, teljes_szocikk from lsj')}
    jav = LJ.betolt(os.path.join(g, LJ.TABLA))
    ki['lsj_jelzes'] = {s: [r['tipus'], r['jelzes'], r['szoveg']] for s, r in jav.items()}
    nyers = LJ.nyers_tabla(os.path.join(g, LJ.NYERS))
    ki['lsj_nyers'] = {s: [szo_eredet.lsj_fej_zarojel(sz), LG.lsj_csonk(s)] for s, sz in nyers.items()}

    konk = os.path.join(g, 'konkordancia')
    jt = L.javitasok(g)
    ki['lxx_token'] = {}
    for r, gs, _jv in L.macula_tokenek(konk, jt):
        x = r.get('xml_id', '')
        ki['lxx_token'][x] = ki['lxx_token'].get(x, '') + '|' + str(gs)
    ki['lxx_hid'] = {'%s %s' % (r['hebrew_strong'], r['greek_strong']): r['count'] for r in L.bridge_sorok(g)}
    ki['versmegf'] = {k: {o: v for o, v in s.items() if o != 'proveniencia'}
                      for k, s in TK.versmegfeleltetes().items()}
    motivumok = {}
    for r in LG.L.read_tsv_skip_comments(os.path.join(g, 'adat', 'elofordulasok.tsv')):
        motivumok.setdefault(r.get('motivum_id') or r.get('id'), []).append(r)
    ki['lexikon_lsj'] = {m: LG._hivatkozas_szoveg('gorog', 8, {'sorai': v}) for m, v in motivumok.items()}

    jo, ossz = {}, {}
    for r in K.egyedi(K._nyers_sorok() + K.mek_sorok()):
        k = r['Igehely']
        ossz[k] = ossz.get(k, 0) + 1
        if K.elfogad(k, r['Kapcsolódó igehely']):
            jo.setdefault(k, []).append([r['Kapcsolódó igehely'], r['Kapcsolódó igehely magyar megjelenítése']])
    ki['kh'] = jo
    ki['kh_elvetett'] = {k: n - len(jo.get(k, [])) for k, n in ossz.items() if n - len(jo.get(k, []))}

    import bemenet
    from bemenet import kereszthiv
    kh = kereszthiv._karoli_kh_epit(bemenet.Bemenet(g))
    ki['kh_lapgen'] = {k: [list(x) for x in v] for k, v in kh.sorok.items() if v}
    ki['kh_lapgen_elvetett'] = dict(kh.elvetett)
    return ki


def lap_strongok(g):
    """A kiadott rétegek (adat/ táblák) Strong-számai: ezekre eshet lapra kerülő változás."""
    ki = set()
    import re
    for nev in LAPTABLAK:
        with open(os.path.join(g, 'adat', nev + '.tsv'), encoding='utf-8') as f:
            ki |= {m.group(0) for m in re.finditer(r'\bG\d{4}\b', f.read())}
    return ki


def fut(g):
    with tempfile.TemporaryDirectory() as d:
        ut = os.path.join(d, 'k.json')
        r = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), '--kinyer', g, '--ki', ut],
                           input=' '.join(strongok()).encode(), env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        if r.returncode:
            sys.exit('HIBA: a kinyerés elbukott: %s' % g)
        with open(ut, encoding='utf-8') as f:
            return json.load(f)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--elotte')
    ap.add_argument('--utana')
    ap.add_argument('--kinyer', help=argparse.SUPPRESS)
    ap.add_argument('--ki', help='a teljes eltérés-lista mappája')
    a = ap.parse_args(argv)
    if a.kinyer:
        with open(a.ki, 'w', encoding='utf-8') as f:
            json.dump(kinyer(os.path.abspath(a.kinyer)), f, ensure_ascii=False)
        return 0
    regi, uj = fut(os.path.abspath(a.elotte)), fut(os.path.abspath(a.utana))
    lapon = lap_strongok(a.utana)
    romlott, sorok = 0, []
    for reteg in regi:
        x, y = regi[reteg], uj[reteg]
        elter = sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k))
        ismert = reteg in ISMERT or reteg == 'kh_lapgen_elvetett'
        vart = [] if ismert else [k for k in elter if (reteg, k) in VART and y.get(k) == VART[(reteg, k)]]
        romlott += 0 if ismert else len(elter) - len(vart)
        print('%-20s vizsgált %6d, eltérő %6d%s' % (reteg, len(set(x) | set(y)), len(elter),
                                                    ' (ismert változás)' if ismert else ''))
        for k in vart:
            print('  várt, névvel megadott változás: %s' % k)
        if not x and not y:
            continue
        sorok += [(reteg, k, json.dumps(x.get(k), ensure_ascii=False), json.dumps(y.get(k), ensure_ascii=False))
                  for k in elter]
        if reteg == 'lsj_nyers' and elter:
            zar = [k for k in elter if (x.get(k) or [None])[0] != (y.get(k) or [None])[0]]
            csonk = [k for k in elter if (x.get(k) or [None, None])[1] != (y.get(k) or [None, None])[1]]
            print('  szo_eredet LSJ-fej zárójele: %d Strong: %s' % (len(zar), ' '.join(zar)))
            print('  lsj_csonk: %d Strong: %s' % (len(csonk), ' '.join(csonk)))
            print('  ebből a lapra hivatkozott Strong (elofordulasok, motivumok, lexikon_hivatkozasok): %s'
                  % (' '.join(k for k in elter if k in lapon) or 'nincs'))
        if reteg.startswith('kh') and reteg.endswith('elvetett') and elter:
            print('  forrásvers: %d -> %d; kihagyott sor: %d -> %d' % (len(x), len(y), sum(x.values()), sum(y.values())))
    if a.ki:
        os.makedirs(a.ki, exist_ok=True)
        with open(os.path.join(a.ki, 'olvaso_elteresek.tsv'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('reteg\tkulcs\telotte\tutana\n' + ''.join('\t'.join(s) + '\n' for s in sorok))
    print('romlott hely: %d' % romlott)
    return 1 if romlott else 0


if __name__ == '__main__':
    sys.exit(main())
