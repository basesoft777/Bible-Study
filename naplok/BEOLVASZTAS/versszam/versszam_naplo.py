"""F241 (KI23.13): a versszám-javítás csere-naplója (naplo.tsv, a közös beolvasztó naplóformájában) és számlálója.

A javítás kizárólag a konkordancia/Karoli_versmegfeleltetes.tsv-ben él: tábla = alap-tábla (a napló `alap` commitja)
+ a napló visszajátszása + egy `# F241 javítás` fejlécsor. A javítótábla (…_javitas.tsv) a sorokat nem tartalmazza.

Módok (python naplok/BEOLVASZTAS/versszam/versszam_naplo.py <mód>):
  epit                      bemenet.tsv + alap-tábla -> naplo.tsv (csak ha még nincs napló, vagy bájtra azonos)
  ir                        alap-tábla a gitből + napló visszajátszva -> a fő tábla
  ellenoriz                 a fő tábla = visszajátszás, bájtra
  visszavon AZON --indok "…" [--ir]   a vers összes cellája visszaáll (pótolt versnél a sor megszűnik); a napló csak
                            bővül `visszavonas` sorokkal; `--ir` nélkül próba
  szamol [--tabla UT]       a teljes ÓSZ hibás verseinek száma a mérés és az itelet.tsv szerint (hibaokok:
                            VERSSZAM-MT-HIANY); az utolsó kiírt szám az összeg

A naplóban Károli-versenként egy `csere` sor (igehely_mt; ha az nem változik, az első változó cella), utána a vers többi
változott cellája `szarmaztatott` sorként (`vonatkozik` = a csere azonosítója); a visszavonás `visszavonas` sorának
származtatottai rá mutatnak. A beolvasztó `beolvaszt.py visszajatszas/visszavon` parancsa ezt a naplót nem játssza le
(üres `regi`, sorpótlás): csak az alakja közös. TSV-olvasás split('\\t'), írás '\\t'.join (a csv modul nélkül).
"""
import argparse
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
ALAP = 'c4d20be550e54bd626a1459f6803895a1d177405'
LANC = 'versszam'
TABLA_REL = 'konkordancia/Karoli_versmegfeleltetes.tsv'
TABLA = os.path.join(ROOT, *TABLA_REL.split('/'))
BEMENET = os.path.join(ITT, 'bemenet.tsv')
NAPLO = os.path.join(ITT, 'naplo.tsv')
NAPLO_CIM = '# BEOLVASZTÁSI NAPLÓ'
# saját sornapló (nem tanúkapus): a közös beolvasztó utómérése ezt az őrző tesztet követeli
NAPLO_FAJTA = 'fajta=sajat_sornaplo | orzo=eszkozok/teszt_versmegf_javitas.py'
OSZLOPOK = ('azon', 'lanc', 'fajta', 'tabla', 'kulcs', 'mezo', 'pozicio', 'regi', 'uj', 'ok', 'tanuk', 'indok',
            'proveniencia', 'vonatkozik')
FEJ = ('igehely_karoli', 'igehely_kjv', 'igehely_mt', 'osztaly', 'forras', 'megjegyzes')
OK_KOD = 'VERSSZAM-MT-HIANY'
FEJSOR = ('# F241 javítás (KI23.13, D60): az ÓSZ igehely_mt két szövegtanús mérése (forras=ket_tanu_f241 sorok); összevont '
          'versnél az első MT-vers (kivétel: Ézs 64:1, l. itelet.tsv); a csere-napló: naplok/BEOLVASZTAS/versszam/naplo.tsv '
          '(alkalmazó és visszavonó: versszam_naplo.py); kézzel nem szerkesztendő | ts=2026-12-22')
FEJSOR_ELOZO = '# F91 javítás'


class Hiba(Exception):
    pass


def olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return f.read()


def ir_fajl(ut, szoveg):
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)


def git_fajl(ref, rel):
    r = subprocess.run(['git', '-C', ROOT, 'show', '%s:%s' % (ref, rel)], capture_output=True)
    if r.returncode:
        raise Hiba('git show %s:%s: %s' % (ref[:9], rel, r.stderr.decode('utf-8', 'replace').strip()))
    return r.stdout.decode('utf-8')


def tabla_bont(szoveg):
    """-> (fejlécsorok, oszlopfej, {kulcs: [6 mező]}) a sorrend megtartásával."""
    if not szoveg.endswith('\n') or '\r' in szoveg:
        raise Hiba('a tábla sorvége hibás (LF, záró sorvég kell)')
    fej, oszlop, adat = [], None, {}
    for s in szoveg[:-1].split('\n'):
        if s.startswith('#'):
            fej.append(s)
        elif oszlop is None:
            oszlop = s
        else:
            p = s.split('\t')
            if len(p) != len(FEJ) or p[0] in adat:
                raise Hiba('hibás vagy kettős táblasor: %r' % s[:80])
            adat[p[0]] = p
    if oszlop is None or tuple(oszlop.split('\t')) != FEJ:
        raise Hiba('a tábla oszlopfeje hibás')
    return fej, oszlop, adat


def naplo_bont(szoveg):
    """-> (alap SHA, [naplósor-dict])."""
    sorok = szoveg.split('\n')
    mezok = dict(x.split('=', 1) for x in sorok[0].split(' | ')[1:] if '=' in x)
    if not sorok[0].startswith(NAPLO_CIM) or mezok.get('lanc') != LANC or \
            not re.fullmatch('[0-9a-f]{40}', mezok.get('alap', '')):
        raise Hiba('a napló első sora hibás')
    adat = [x.split('\t') for x in sorok[1:] if x and not x.startswith('#')]
    if not adat or tuple(adat[0]) != OSZLOPOK:
        raise Hiba('a napló fejléce hibás')
    ki = []
    for n, m in enumerate(adat[1:], 1):
        if len(m) != len(OSZLOPOK):
            raise Hiba('a %d. naplósor mezőszáma hibás' % n)
        r = dict(zip(OSZLOPOK, m))
        if r['azon'] != '%s-%05d' % (LANC, n) or r['fajta'] not in ('csere', 'visszavonas', 'szarmaztatott'):
            raise Hiba('a %d. naplósor hibás: %s' % (n, r['azon']))
        ki.append(r)
    return mezok['alap'], ki


def naplo_szoveg(alap, sorok, fejlec=True):
    elo = ('%s | lanc=%s | alap=%s | fogyasztó nem olvassa | %s\n%s\n'
           % (NAPLO_CIM, LANC, alap, NAPLO_FAJTA, '\t'.join(OSZLOPOK))
           if fejlec else '')
    return elo + ''.join('\t'.join(s[o] for o in OSZLOPOK) + '\n' for s in sorok)


def vers(sor):
    oszlop, _, ertek = sor['kulcs'].partition('=')
    if oszlop != 'igehely_karoli' or sor['tabla'] != TABLA_REL or sor['mezo'] not in FEJ:
        raise Hiba('%s: idegen kulcs, tábla vagy mező' % sor['azon'])
    return ertek


def alkalmaz(adat, sorok):
    """A naplósorok sorban az {kulcs: mezők} adatra (helyben); minden sor `regi` értékének egyeznie kell.

    A hiányzó versnek az első sor nyit üres sort; amelyik sor `igehely_karoli` cellája a végén üres, megszűnik.
    -> az érintett versek halmaza.
    """
    erintett = set()
    for s in sorok:
        k = vers(s)
        if k not in adat:
            if s['regi']:
                raise Hiba('%s: nincs ilyen sor: %s' % (s['azon'], k))
            adat[k] = [''] * len(FEJ)
        i = FEJ.index(s['mezo'])
        if adat[k][i] != s['regi']:
            raise Hiba('%s: a `regi` nem egyezik (%s %s: %r, a naplóban %r)'
                       % (s['azon'], k, s['mezo'], adat[k][i], s['regi']))
        adat[k][i] = s['uj']
        erintett.add(k)
    for k in erintett:
        if not adat[k][0]:
            if any(adat[k]):
                raise Hiba('%s: félig törölt sor' % k)
            del adat[k]
        elif adat[k][0] != k:
            raise Hiba('%s: a sor kulcsa eltér: %r' % (k, adat[k][0]))
    return erintett


def visszajatszas(alap_szoveg, sorok):
    """Az alap-tábla + napló + az F241 fejlécsor -> a fő tábla szövege; a nem érintett sorok bájtra azonosak."""
    fej, oszlop, adat = tabla_bont(alap_szoveg)
    alap_adat = {k: list(v) for k, v in adat.items()}
    erintett = alkalmaz(adat, sorok)
    if any(adat.get(k) != v for k, v in alap_adat.items() if k not in erintett):
        raise Hiba('a napló által nem érintett sor változott')
    hely = [i for i, s in enumerate(fej) if s.startswith(FEJSOR_ELOZO)]
    if len(hely) != 1 or any(s.startswith('# F241 javítás') for s in fej):
        raise Hiba('az alap-tábla fejléce nem a várt')
    fej = fej[:hely[0] + 1] + [FEJSOR] + fej[hely[0] + 1:]
    if list(alap_adat) != sorted(alap_adat):
        raise Hiba('az alap-tábla nincs rendezve')
    return '\n'.join(fej + [oszlop] + ['\t'.join(adat[k]) for k in sorted(adat)]) + '\n'


def elo_cserek(sorok):
    """{vers: a vers élő (vissza nem vont) `csere` sorának azonosítója}."""
    halott = {s['vonatkozik'] for s in sorok if s['fajta'] == 'visszavonas'}
    return {vers(s): s['azon'] for s in sorok if s['fajta'] == 'csere' and s['azon'] not in halott}


def visszavonas_sorok(sorok, azon, indok):
    """A `azon` csere-sor (és származtatottai) visszavonásának új naplósorai."""
    x = next((s for s in sorok if s['azon'] == azon and s['fajta'] == 'csere'), None)
    if x is None:
        raise Hiba('nincs ilyen csere-sor a naplóban: %s' % azon)
    if elo_cserek(sorok).get(vers(x)) != azon:
        raise Hiba('%s: már vissza van vonva' % azon)
    if not indok.strip() or '\t' in indok or '\n' in indok:
        raise Hiba('az indok kötelező, tab és sortörés nélkül')
    cella = [x] + [s for s in sorok if s['fajta'] == 'szarmaztatott' and s['vonatkozik'] == azon]
    ki = []
    for s in cella:
        u = dict(s)
        u.update(azon='%s-%05d' % (LANC, len(sorok) + len(ki) + 1), regi=s['uj'], uj=s['regi'], indok=indok,
                 proveniencia='manual', tanuk='')
        if not ki:
            u.update(fajta='visszavonas', vonatkozik=azon)
        else:
            u.update(fajta='szarmaztatott', ok='szarmaztatott', vonatkozik=ki[0]['azon'])
        ki.append(u)
    return ki


def tanu_tetelek(kk, kjv, m, uj):
    """A két tanú tényleges ítélete a beírt `uj` MT-versről."""
    ki = []
    for nev, hely, mt, pont in (('TAHOT', kk, m['a_mt'], m['a_pont']),
                                ('KJV_STRONGS', '%s %s' % (kk.rsplit(' ', 1)[0], kjv), m['b_mt'], m['b_pont'])):
        itelet = 'nem_dont' if not mt else ('igazol' if mt == uj else 'cafol')
        ki.append('%s::%s::%s::%s' % (nev, hely, itelet, pont))
    return ' ;; '.join(ki)


def naplo_epit(bemenet_szoveg, meres_szoveg, alap_szoveg):
    """bemenet.tsv + meres.tsv (a tanúk ítélete) + alap-tábla -> a napló sorai."""
    _f, _o, adat = tabla_bont(alap_szoveg)
    meres = [s.split('\t') for s in meres_szoveg.split('\n') if s and not s.startswith('#')]
    meres = {p[0]: dict(zip(meres[0], p)) for p in meres[1:]}
    bem = [s.split('\t') for s in bemenet_szoveg.split('\n') if s and not s.startswith('#')]
    if tuple(bem[0]) != FEJ + ('proveniencia',):
        raise Hiba('a bemenet fejléce hibás')
    ki = []

    def sor(**k):
        s = dict(azon='%s-%05d' % (LANC, len(ki) + 1), lanc=LANC, tabla=TABLA_REL, pozicio='0', **k)
        ki.append(s)
        return s['azon']

    for p in bem[1:]:
        uj = dict(zip(FEJ + ('proveniencia',), p))
        kk = uj['igehely_karoli']
        regi = dict(zip(FEJ, adat.get(kk, [''] * len(FEJ))))
        kulcs = 'igehely_karoli=%s' % kk
        utolso = uj['megjegyzes'].split(' · ')[-1]
        if '(naplok/BEOLVASZTAS/versszam/itelet.tsv): ' in utolso:
            indok = 'kézi ítélet (itelet.tsv): ' + utolso.split('(naplok/BEOLVASZTAS/versszam/itelet.tsv): ')[1]
        elif utolso.startswith('F241: '):
            indok = 'F241 KI23.13: ' + utolso[len('F241: '):]
        else:
            indok = utolso
        fo = next(m for m in ('igehely_mt', 'osztaly') if regi[m] != uj[m])
        azon = sor(fajta='csere', kulcs=kulcs, mezo=fo, regi=regi[fo], uj=uj[fo], ok=OK_KOD,
                   tanuk=tanu_tetelek(kk, uj['igehely_kjv'], meres[kk], uj['igehely_mt']), indok=indok,
                   proveniencia=uj['proveniencia'], vonatkozik='')
        for mezo in FEJ:
            if mezo != fo and regi[mezo] != uj[mezo]:
                sor(fajta='szarmaztatott', kulcs=kulcs, mezo=mezo, regi=regi[mezo], uj=uj[mezo], ok='szarmaztatott',
                    tanuk='', indok='a csere sorhoz tartozó cella', proveniencia=uj['proveniencia'], vonatkozik=azon)
    return ki


def epit():
    sorok = naplo_epit(olvas(BEMENET), olvas(os.path.join(ITT, 'meres.tsv')), git_fajl(ALAP, TABLA_REL))
    uj = naplo_szoveg(ALAP, sorok)
    if os.path.exists(NAPLO):
        if olvas(NAPLO) != uj:
            raise Hiba('a napló már létezik, és eltér: nem írom felül (a napló csak bővülhet)')
        print('naplo.tsv: bájtra azonos (%d sor), nem írtam' % len(sorok))
        return
    ir_fajl(NAPLO, uj)
    print('naplo.tsv: %d sor, ebből csere %d' % (len(sorok), sum(1 for s in sorok if s['fajta'] == 'csere')))


def vart_tabla(sorok=None, alap=None):
    if sorok is None:
        alap, sorok = naplo_bont(olvas(NAPLO))
    return visszajatszas(git_fajl(alap, TABLA_REL), sorok)


def ir_tabla():
    uj = vart_tabla()
    if olvas(TABLA) == uj:
        print('a fő tábla már a visszajátszott állapot, nem írtam')
        return
    ir_fajl(TABLA, uj)
    print('a fő tábla kiírva')


def elteres(vart, mai):
    """None, ha bájtra azonos; különben az első eltérő sor leírása."""
    if vart == mai:
        return None
    a, b = vart.split('\n'), mai.split('\n')
    i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    return 'a fő tábla eltér a visszajátszástól a %d. sortól: %r' % (i + 1, (b[i] if i < len(b) else '')[:120])


def ellenoriz():
    alap, sorok = naplo_bont(olvas(NAPLO))
    x = elteres(vart_tabla(sorok, alap), olvas(TABLA))
    if x:
        raise Hiba(x)
    print('rendben: a fő tábla = alap (%s) + napló (%d sor, élő vers %d), bájtra'
          % (alap[:9], len(sorok), len(elo_cserek(sorok))))


def visszavon(azon, indok, iras):
    alap, sorok = naplo_bont(olvas(NAPLO))
    if olvas(TABLA) != vart_tabla(sorok, alap):
        raise Hiba('a fő tábla eltér a visszajátszástól; előbb ezt kell rendezni')
    uj = visszavonas_sorok(sorok, azon, indok)
    tabla = vart_tabla(sorok + uj, alap)
    for s in uj:
        print('%s %s %s %s: %r -> %r' % (s['azon'], s['fajta'], s['kulcs'], s['mezo'], s['regi'][:60], s['uj'][:60]))
    if not iras:
        print('próba: semmi nem íródott (--ir)')
        return
    ir_fajl(NAPLO, olvas(NAPLO) + naplo_szoveg(alap, uj, fejlec=False))
    ir_fajl(TABLA, tabla)
    print('visszavonva: %s (%d naplósor)' % (azon, len(uj)))


def szamol(tabla_ut):
    """Hibás az a vers, amelynek a táblabeli (üresnél azonosnak vett) MT-száma eltér a mért vagy ítélt számtól, a hiányzó
    táblasor, a nyitott ítélet, és amelyre sem egyértelmű mérés, sem ítélet nincs."""
    sys.path.insert(0, ITT)
    import versszam_meres as M
    ss = M.meres(tabla_ut)[0]
    itelet = M.itelet()
    hibak = []
    for s in ss:
        it = itelet.get(s['hely'])
        sajat = '%d:%d' % s['k']
        tabla_mt = None if s['kat'] == 'hianyzo_sor' else (s['mt_mai'] or sajat)
        dontott = {x for x in (s['a_mt'], s['b_mt']) if x}
        helyes = it[0] if it else (dontott.pop() if len(dontott) == 1 else '')
        if it and it[1] == 'nyitott':
            ok = 'nyitott ítélet'
        elif tabla_mt is None:
            ok = 'hiányzó táblasor, helyes: %s' % (helyes or '?')
        elif not helyes:
            ok = 'nincs egyértelmű mérés és nincs ítélet'
        elif tabla_mt != helyes:
            ok = 'tábla %s, helyes %s' % (tabla_mt, helyes)
        else:
            continue
        hibak.append('%s: %s' % (s['hely'], ok))
    for h in hibak:
        print(h)
    print('VERSSZAM-MT-HIANY, hibás vers összesen: %d' % len(hibak))


def main():
    ap = argparse.ArgumentParser(description='A versszám-javítás csere-naplója.')
    al = ap.add_subparsers(dest='mod', required=True)
    for nev in ('epit', 'ir', 'ellenoriz'):
        al.add_parser(nev)
    v = al.add_parser('visszavon')
    v.add_argument('azon')
    v.add_argument('--indok', required=True)
    v.add_argument('--ir', action='store_true')
    s = al.add_parser('szamol')
    s.add_argument('--tabla', default=TABLA)
    a = ap.parse_args()
    try:
        if a.mod == 'epit':
            epit()
        elif a.mod == 'ir':
            ir_tabla()
        elif a.mod == 'ellenoriz':
            ellenoriz()
        elif a.mod == 'visszavon':
            visszavon(a.azon, a.indok, a.ir)
        else:
            szamol(a.tabla)
    except Hiba as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
