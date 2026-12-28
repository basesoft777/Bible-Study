# -*- coding: utf-8 -*-
"""F241-KI23.26 („JAVÍTÁS 2”): két hibaok számlálója minden motívumon (adat/hibaokok.tsv). Csak olvas.
Futás a repó gyökeréből: python naplok/F241_KI23_26_szamlalo.py --ok KERESZTHIV-ELVETETT-UTALAS | DONTES-NELKULI-VERS
Az utolsó kiírt egész szám a mért érték."""
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, 'eszkozok')


def tsv(ut):
    with open(ut, encoding='utf-8') as f:
        return [s.rstrip('\n').split('\t') for s in f if s.strip() and not s.startswith('#')]


# a jelölés forrása, ha kereszthivatkozás-gyűjtemény ajánlotta (a forrás-mező első része, a napló-farok nélkül)
_AJANLAS = ('TSK', 'Károli-KH')
_HELY = re.compile(r'(?<![\w])([1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][A-Za-záéíóöőúüűÁÉÍÓÖŐÚÜŰ]{1,12}) (\d+):(\d+)(?:-\d+)?')
_TOVABBI = re.compile(r',\s*(\d+):(\d+)(?:-\d+)?')
_VERS = re.compile(r'^(.+?) (\d+):(\d+)$')
_JEL = ' | elvetett_utalas='


def _forrashelyek(fo):
    """A forrás-mező forrásversei: minden megnevezett igehely (a „, 4:12” folytatás az előző könyvével), a nyíl
    utáni célhely kivételével."""
    ki = []
    for m in _HELY.finditer(fo):
        cel = fo[:m.start()].rstrip().endswith(('→', '↔'))
        if not cel:
            ki.append('%s %s:%s' % (m.group(1), m.group(2), m.group(3)))
        veg = m.end()
        while True:
            t = _TOVABBI.match(fo, veg)
            if t is None:
                break
            if not cel:
                ki.append('%s %s:%s' % (m.group(1), t.group(1), t.group(2)))
            veg = t.end()
    return ki


class _Gyujtemenyek:
    """A két gyűjtemény a forrástáblákból, adat-alakú (`Sir 2:8`) magyar igehelyekkel: nem a lapgen szűrőjét és nem
    annak segédfüggvényeit hívja az igazoláshoz."""

    def __init__(self, konyvek, versek):
        self.versek = versek
        # a Károli-vers és a KJV-vers megfeleltetése (az Újszövetségre nincs sor: azonosság)
        self.k2j, self.j2k, self.ot = {}, {}, set()
        for r in _szotar('konkordancia/Karoli_versmegfeleltetes.tsv'):
            m = _VERS.match(r['igehely_karoli'])
            if m is None:
                continue
            self.ot.add(m.group(1))
            kj = r['igehely_kjv'].strip()
            if not kj and r['osztaly'] == 'MT' and r['forras'] == 'szamlalas':
                kj = r['igehely_mt'].strip()
            if kj:
                kj = '%s %s' % (m.group(1), kj)
                self.k2j[r['igehely_karoli']] = kj
                self.j2k.setdefault(kj, []).append(r['igehely_karoli'])
        self.tsk = {}
        for r in _szotar('konkordancia/TSK_kereszthivatkozasok.tsv'):
            self.tsk.setdefault(r['Igehely'], set()).add(r['Kapcsolódó igehely'])
        # Károli-KH: a javított táblában megerősített pár, amely a nyers táblában vagy a MEK-ben áll
        nyers = {(r['Igehely'], r['Kapcsolódó igehely']): r['Kapcsolódó igehely magyar megjelenítése']
                 for r in _szotar('konkordancia/Karoli_kereszthivatkozasok.tsv')}
        self.kh = {}
        for r in _szotar('konkordancia/Karoli_KH_javitott.tsv'):
            par = (r['igehely'], r['kapcsolodo'])
            if r['szint'] != 'megerositett' or not r['igehely'] or (par not in nyers and r['forras'] != 'MEK'):
                continue
            self.kh.setdefault(r['igehely'], set()).update(self._cel_versek(par[1], nyers.get(par), konyvek))
        self.step = {konyvek.step_rov(s): s for s in _step_kodok() if konyvek.step_ismert(s)}

    def _cel_versek(self, cel, megjelenites, konyvek):
        """A Károli-KH célhelyének versei: a könyv a STEPBible-alakból, a fejezet és a vers a magyar megjelenítésből
        (csak MEK-sornál a STEPBible-alakból)."""
        reszek = cel.split('-')[0].split('.')
        konyv = konyvek.adat_kod(konyvek.step_rov(reszek[0]) + ' ')[:-1]
        if megjelenites is None:
            hely = '%s:%s' % (reszek[1], reszek[2])
        else:
            hely = megjelenites.split(' ', 1)[1].replace(',', ':', 1)
        return self.versek('%s %s' % (konyv, hely))

    def tsk_igazolja(self, forras, vers_kodok):
        m = _VERS.match(forras)
        if m is None:
            return False
        ot = m.group(1) in self.ot
        kjv = self.k2j.get(forras) if ot else forras
        if not kjv:
            return False
        for cel in self.tsk.get(kjv, ()):
            c = _VERS.match(cel)
            if c is None:
                continue
            karoli = self.j2k.get(cel, ()) if c.group(1) in self.ot else (cel,)
            if any(v in karoli for v in vers_kodok):
                return True
        return False

    def karoli_igazolja(self, forras, vers_kodok):
        m = _VERS.match(forras)
        if m is None or m.group(1) not in self.step:
            return False
        cel = self.kh.get('%s.%s.%s' % (self.step[m.group(1)], m.group(2), m.group(3)), ())
        return any(v in cel for v in vers_kodok)


def _szotar(ut):
    sorok = [[c.rstrip('\r') for c in r] for r in tsv(ut)]
    return [dict(zip(sorok[0], r + [''] * (len(sorok[0]) - len(r)))) for r in sorok[1:]]


def _step_kodok():
    return [r['STEPBible-rövidítés'] for r in _szotar('konkordancia/Konyv_normalizalo_tabla.tsv')]


def elvetett():
    """A szűretlen döntésnapló azon előfordulás-jelöltjei, amelyeket kereszthivatkozás hozott, a megnevezett
    forrásversek egyikéről sem igazolja sem a Károli-KH megerősített szintje, sem a TSK, és nincs rajtuk
    `elvetett_utalas=` jel (DT-F241dna). Az igazolatlanság a forrástáblákból számol, nem a lapgen szűrőjéből."""
    from lapgen import bemenet
    from lapgen.bemenet.dontes import tartomany_versei
    from lapgen.bemenet.konyvek import b63_konyvek
    konyvek = b63_konyvek(bemenet.Bemenet(os.getcwd()))
    gy = _Gyujtemenyek(konyvek, tartomany_versei)

    def adat_alak(hely):
        """Forrásalak (`Zef`) és lapalak (`JSir`) → a táblák adat-alakja."""
        return konyvek.adat_kod(konyvek.forrasalak_igehely(hely).kod)

    ki = []
    for r in _szotar('adat/jeloltek.tsv'):
        mezo = r['forras_kereses']
        fo = re.split(r';\s*napló:', mezo.split(' | ')[0].strip())[0].strip()
        if r['jelolt_tipus'] != 'elofordulas' or not fo.startswith(_AJANLAS) or _JEL in mezo:
            continue
        forrasok = [adat_alak(h) for h in _forrashelyek(fo)]
        if not forrasok:
            # forrásvers nélkül csak a Károli-érintettségű jelölés igazolatlan
            if 'Károli-KH' in fo:
                ki.append((r['id'], r['igehely']))
            continue
        vers_kodok = [konyvek.adat_kod(v) for v in tartomany_versei(r['igehely'].strip())]
        if not any(gy.karoli_igazolja(f, vers_kodok) or gy.tsk_igazolja(f, vers_kodok) for f in forrasok):
            ki.append((r['id'], r['igehely']))
    return ki


def dontetlen():
    """A teljesség-mérés versei, amelyeknek sem előfordulásuk, sem jelöltsoruk, sem hivatkozott csoportjuk nincs
    (a döntöttség szabálya a lapgenével közös: `lapgen.dontetlen`, ahogy a `regresszio.py` független számlálója hívja;
    DT-F241dmk 2.)."""
    from lapgen.bemenet.dontes import tartomany_versei
    from lapgen.dontetlen import dontes_nelkul, hivatkozas, hivatkozott_tagok

    def szotar(ut):
        sorok = [[c.rstrip('\r') for c in r] for r in tsv(ut)]
        return [dict(zip(sorok[0], r)) for r in sorok[1:]]

    ki = []
    elo, jel = szotar('adat/elofordulasok.tsv'), szotar('adat/jeloltek.tsv')
    for nev in sorted(os.listdir('naplok')):
        if not (nev.startswith('F123_teljesseg_') and nev.endswith('-001.tsv')):
            continue
        m = nev[len('F123_teljesseg_'):-4]
        meres = {r['igehely'] for r in szotar('naplok/' + nev)}
        bl = 'naplok/%s_blokkok.tsv' % nev[:-4]
        lista = szotar(bl) if os.path.exists(bl) else []
        mind = [r for r in jel if r['id'] == m and r.get('jelolt_tipus') == 'elofordulas']
        tagok = hivatkozott_tagok(lista, (hivatkozas(r['forras_kereses']) for r in mind))
        dontott = [r['igehely'] for r in mind] + [r['igehely'] for r in elo if r['id'] == m]
        ki += [(m, v) for v in dontes_nelkul(meres, dontott, tagok, tartomany_versei)]
    return ki


if __name__ == '__main__':
    ok = {'KERESZTHIV-ELVETETT-UTALAS': elvetett, 'DONTES-NELKULI-VERS': dontetlen}[sys.argv[sys.argv.index('--ok') + 1]]
    lista = ok()
    for sor in lista:
        print('%s %s' % sor)
    print(len(lista))
