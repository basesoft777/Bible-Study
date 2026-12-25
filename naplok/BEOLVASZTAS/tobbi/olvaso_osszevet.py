#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: az olvasói szöveg összevetése a beírás előtti és utáni fa között (a fogyasztók saját függvényeivel).

    python naplok/BEOLVASZTAS/tobbi/olvaso_osszevet.py --elotte MAPPA --utana MAPPA [--ki MAPPA]

Mindkét fát külön folyamat olvassa (`--kinyer MAPPA`), a saját `eszkozok/` moduljaival. Mért réteg (romlás = a megjelenített
szöveg vagy lista változik, kivéve a név szerint kimondott várt változást):
  lsj_olvaso    az olvasó LSJ-blokkja a 902 érintett Strongra (`azonossag/meres.py`, `blokkok._r_lsj`)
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
  kh_elvetett, kh_lapgen_elvetett
                a „nem megerősített, kihagyva” számláló forrásversenként (lekerdez, ill. lapgen)
  lexikon_kh_mondat
                a lexikonlap „a MEK … nem erősíti meg” mondatának adata motívumonként (a kihagyott helyek és darabszámuk)

Várt változás (minden más romlott hely):
  * DT-F241kaa: a G1941 mondata (ISTENTISZT-001), pontosan az `VART` szövege;
  * DT-F241kab: a számláló 0-ra esik (a forrásvers eltűnik a számlálóból), a MEK-mondat eltűnik a `VART_KH_LAPOK` 8
    lapján; kisebb, de nem nulla számláló, új számláló, megváltozott mondat vagy más lap: romlott;
  * DT-F241kac: a Perseus-előtag javítása (`eszkozok/lsj_elotag.py`), pontosan a hibás -> javított alak cseréje az
    olvasó blokkjában, az `lsj` táblában és a javítótábla szövegében;
  * KI23.3: a `lsj_javitosor_valtozas.tsv` Strongjai, pontosan a beadandó lista `uj` szövegével (a „nincs szócikk”
    helyére a szócikk, G1735-nél egy betű) az olvasó blokkjában, az `lsj` táblában és a javítótáblában;
  * `lsj_nyers`: ismert változás (a nyers cella maga a javított szöveg).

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
sys.path.insert(0, os.path.join(ROOT, 'eszkozok'))
import lsj_elotag as EL  # noqa: E402  (a várt előtag-javítás)
ISMERT = ('lsj_nyers',)
SZAMLALOK = ('kh_elvetett', 'kh_lapgen_elvetett')   # csak a 0-ra esés várt
# DT-F241kab: a „MEK … nem erősíti meg” mondat ezen a 8 lapon tűnik el (A_SZAL_PROBA.md: mérés a repó adatából)
VART_KH_LAPOK = ('ALVIL-001', 'ANTROP-001', 'HAMART-001', 'HODIT-001', 'ISTENTISZT-001', 'KIRALY-001', 'TEREMT-001',
                 'TEREMT-002')
ELOTAG_RETEGEK = ('lsj_olvaso', 'lsj_tabla', 'lsj_jelzes')
# Név szerint elfogadott változás (kapitányi döntés, 2026-12-24, DT-F241kaa): csak pontosan ez az új mondat.
VART = {('lexikon_lsj', 'ISTENTISZT-001'):
        'a motívum saját tokenjeihez nincs LSJ-sor a `lexikon_hivatkozasok.tsv`-ben; LSJ-szócikk a rokon szavaknál '
        '(alább): G2564.'}
LAPTABLAK = ('elofordulasok', 'motivumok', 'lexikon_hivatkozasok')


def _tsv(nev):
    with open(os.path.join(ITT, nev), encoding='utf-8') as f:
        adat = [x for x in f.read().split('\n') if x and not x.startswith('#')]
    fej = adat[0].split('\t')
    return [dict(zip(fej, x.split('\t'))) for x in adat[1:]]


def valtozo_sorok():
    """{strong: (tipus, jelzes, szoveg, a beadandó lista `uj` szövege)} a módosuló javítósorokra."""
    uj = {r['kulcs'].partition('=')[2]: r['uj'] for r in _tsv('lsj_csere_irhato.tsv')}
    return {r['strong']: (r['tipus'], r['jelzes'], r['szoveg'], uj.get(r['strong']))
            for r in _tsv('lsj_javitosor_valtozas.tsv')}


def strongok():
    """A 902 érintett LSJ-Strong (256 csere, 646 kiürítés) a listákból (a kinyerő saját fájából független)."""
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
    be = json.loads(sys.stdin.read())
    ki['lsj_olvaso'] = {s: fa.olvaso('LSJ', s) for s in be['strongok']}
    import blokkok
    # nem réteg: az olvasó blokkja a beadandó lista `uj` szövegével (a várt érték)
    ki['lsj_olvaso_vart'] = {s: meres.szetvalaszt(blokkok._r_lsj(u, fa.kontext(s))) for s, u in be['vart'].items()}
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
    LG.kh_index()                       # a lap mondata ebből a számlálóból áll össze (`blokk_kereszthivatkozasok`)
    ki['lexikon_kh_mondat'] = {}
    for m, v in motivumok.items():
        helyek = []
        for r in v:
            try:
                n = LG._kh_elvetett.get(LG.L.to_step(r['igehely']))
            except ValueError:
                continue
            if n:
                helyek.append([r['igehely'], n])
        if helyek:
            ki['lexikon_kh_mondat'][m] = sorted(helyek)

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
                           input=json.dumps({'strongok': strongok(), 'vart': {s: v[3] for s, v in valtozo_sorok().items()
                                                                             if v[3]}}).encode(), env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        if r.returncode:
            sys.exit('HIBA: a kinyerés elbukott: %s' % g)
        with open(ut, encoding='utf-8') as f:
            return json.load(f)


def elotag_csere(strong, ertek):
    """Az `ertek` minden szövegében a Strong hibás Perseus-előtagja javítva (egymásba ágyazott listában, szótárban is)."""
    hibas, jo = EL.javitasok()[strong][:2]
    if isinstance(ertek, str):
        return ertek.replace(hibas, jo)
    if isinstance(ertek, list):
        return [elotag_csere(strong, x) for x in ertek]
    if isinstance(ertek, dict):
        return {k: elotag_csere(strong, v) for k, v in ertek.items()}
    return ertek


def vart_valtozas(reteg, kulcs, regi, uj, valtozo=None, olvaso_vart=None):
    """Igaz, ha a `regi` -> `uj` eltérés a döntéssel megadott, várt változás (a modul docstringje)."""
    if (reteg, kulcs) in VART:
        return uj == VART[(reteg, kulcs)]
    if reteg in SZAMLALOK:
        return bool(regi) and not uj                        # csak 0-ra esés; a hiányzó kulcs a 0
    if reteg == 'lexikon_kh_mondat':
        return kulcs in VART_KH_LAPOK and bool(regi) and not uj
    if reteg in ELOTAG_RETEGEK and kulcs in (valtozo or {}):
        tipus, jelzes, szoveg, lista = valtozo[kulcs]
        if lista is None or (jelzes + ' ' if jelzes else '') + szoveg != lista or regi == uj:
            return False
        if reteg == 'lsj_tabla':
            return uj == lista
        if reteg == 'lsj_jelzes':
            return uj == [tipus, jelzes, szoveg]
        return uj == (olvaso_vart or {}).get(kulcs)
    if reteg in ELOTAG_RETEGEK and kulcs in EL.javitasok():
        javitott = elotag_csere(kulcs, regi)
        return javitott != regi and javitott == uj
    return False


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
    regi.pop('lsj_olvaso_vart', None)
    olvaso_vart = uj.pop('lsj_olvaso_vart', {})
    valtozo = valtozo_sorok()
    romlott, sorok = 0, []
    for reteg in regi:
        x, y = regi[reteg], uj[reteg]
        elter = sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k))
        ismert = reteg in ISMERT
        vart = [] if ismert else [k for k in elter if vart_valtozas(reteg, k, x.get(k), y.get(k), valtozo, olvaso_vart)]
        rossz = [] if ismert else [k for k in elter if k not in set(vart)]
        romlott += len(rossz)
        print('%-20s vizsgált %6d, eltérő %6d%s' % (reteg, len(set(x) | set(y)), len(elter),
                                                    ' (ismert változás)' if ismert else
                                                    ', ebből várt %d, romlott %d' % (len(vart), len(rossz))
                                                    if elter else ''))
        if reteg not in SZAMLALOK:                          # a számlálónál a várt kulcsok száma ezres nagyságrendű
            for k in vart:
                print('  várt, névvel megadott változás: %s' % k)
        for k in rossz[:20]:
            print('  ROMLOTT: %s' % k)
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
        if reteg in SZAMLALOK and elter:
            print('  forrásvers: %d -> %d; kihagyott sor: %d -> %d' % (len(x), len(y), sum(x.values()), sum(y.values())))
    if a.ki:
        os.makedirs(a.ki, exist_ok=True)
        with open(os.path.join(a.ki, 'olvaso_elteresek.tsv'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('reteg\tkulcs\telotte\tutana\n' + ''.join('\t'.join(s) + '\n' for s in sorok))
    print('romlott hely: %d' % romlott)
    return 1 if romlott else 0


if __name__ == '__main__':
    sys.exit(main())
