#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F281: a kísérleti olvasófelület összeépítése egyetlen önálló HTML-fájlba.

Bemenet: `naplok/f268_kiserlet/adat.json` és `adat_nagy.json.gz` (a kivonat írja). Kimenet: `naplok/f268_kiserlet/kiserlet.html`.
A versek kártyasorát ez a fájl rendereli a HTML-be (a `kapu.py` ezt olvassa), a többit a beágyazott JS. A kimenet determinisztikus.

Használat: python eszkozok/olvaso_kiserlet/epit.py [--mappa naplok/f268_kiserlet]
"""
import argparse
import base64
import os
import re
import sys
from html import escape

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(ITT))
SZERVER = os.path.join(GYOKER, 'eszkozok', 'olvaso_szerver')
sys.path.insert(0, ITT)
sys.path.insert(0, SZERVER)
import arculat  # noqa: E402
import kapu  # noqa: E402

MAPPA = os.path.join(GYOKER, 'naplok', 'f268_kiserlet')
FEJLEC = '<!-- # GENERÁLT: eszkozok/olvaso_kiserlet/epit.py, kézzel szerkeszteni tilos -->'
# az olvasó stíluslapjának blokk-osztályai: csak az ezeket érintő szabályokat vesszük át
BLOKK_OSZTALY = re.compile(
    r'(?:\.(?:blokk|adat|tabla-doboz|forras|forrasnev|forrasszoveg|megj|ures|lista|jelleg|jelleg-forras|jelleg-gepi|jelleg-modell|heb|gor|gr|'
    r'heber-sor|he|he-szo|he-szocsoport|he-szocsoport-fej|he-szocsoport-csempek|he-fo|at|mf|lx|nyelvtani|lxx-sor|gk|nincs-st|'
    r'angol-sor|angol-kis|angol-eredeti|ang-csempe|ang|st|st-link|sorok|sor|fo|ubs|ubs-jelentes|dom|def|helyek|jsz|jelmagyarazat|jel-cimke|'
    r'krit|allapot|bdb-ebben|bdb-itt|bdb-vonatkozhat|bdb-jelzes|szk[\w-]*|fejezet-nave|targum|karoli-itt|szolap|alak|glossza-sor|torzs|par|'
    r'szoveg|gordul|igehely|strong|karoli-szoveg|rovidites)(?![\w-])|\babbr\b|\bmark\b|\bsup\b|\[lang="he"\])')
KIHAGY = re.compile(r'\.(?:reszletek|lap-|jobb-oszlop|szoveg-oszlop|il-|talalat|valaszto|fulek|ful\b|cimkek|cimke|szocim|szo\b|alapjel|'
                    r'versszam|vers\b|logo)')


def blokk_css():
    """Az `olvaso.css` blokk-osztályokat érintő szabályai (a felső szintű és az @media-szabályok is)."""
    with open(os.path.join(SZERVER, 'statikus', 'olvaso.css'), encoding='utf-8') as f:
        css = re.sub(r'/\*.*?\*/', '', f.read(), flags=re.S)
    ki, i, n = [], 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0:
            break
        melyseg, k = 1, j + 1
        while k < n and melyseg:
            melyseg += {'{': 1, '}': -1}.get(css[k], 0)
            k += 1
        fej, test = css[i:j].strip(), css[j:k]
        i = k
        if fej.startswith('@'):
            continue
        valaszt = [s.strip() for s in fej.split(',')]
        jo = [s for s in valaszt if BLOKK_OSZTALY.search(s) and not KIHAGY.search(s) and not s.startswith('body')]
        if jo:
            ki.append(', '.join(jo) + ' ' + test)
    return '\n'.join(ki)


def e(x):
    return escape(str(x), quote=True)


def massal(a):
    return a.rstrip('/')


def versek_html(d):
    ki = []
    for i, v in enumerate(d['versek'], 1):
        ig, szam = v['ig'], v['ig'].split(':')[1]
        csop = {}
        for t in v['el']:
            csop.setdefault(t['g'], []).append(t)
        hu = {w['n']: w for w in v['hu']}
        elemek = {t['n']: t for t in v['el']}
        szavak = {x['g']: x for x in v['szavak']}

        folyo = ' '.join(
            '<span class="fszo">%s</span>' % ''.join('<span class="fs" data-er="%d">%s</span>' % (t['n'], e(massal(t['a']))) for t in csop[g])
            for g in sorted(csop))

        magyar, hely = [], 0
        for w in v['hu']:
            magyar.append(e(v['szoveg'][hely:w['i']]))
            magyar.append('<span class="fs" data-hu="%d">%s</span>' % (w['n'], e(w['s'])))
            hely = w['e']
        magyar.append(e(v['szoveg'][hely:]))

        keretek = []
        for g in sorted(csop):
            el = csop[g]
            kartyak = []
            for t in el:
                par = ', '.join(hu[h]['s'] for h, x in v['parok'] if x == t['n'])
                szab = not par and t['szab']
                par = par or (kapu.SZAB_FELIRAT if t['szab'] else '—')
                oszt = 'ek' + (' nyt' if t['nyt'] else '') + (' nev' if t['nev'] else '')
                resz = ['<div class="%s" data-er="%d" data-s="%s" tabindex="0" role="button">' % (oszt, t['n'], e(t['s'])),
                        '<span class="alak" lang="he" dir="rtl">%s</span>' % e(massal(t['a']))]
                if t['k']:
                    resz.append('<span class="kiej">%s</span>' % e(t['k']))
                resz += ['<span class="str">%s</span>' % e(t['s']), '<span class="gl">%s</span>' % e(kapu.itt(t))]
                hibak = kapu.szoveg_hibai(d['ismert_hibak'], t['s'], ig, kapu.itt(t))
                if hibak:
                    resz.append('<span class="hibajel" title="%s">ismert hiba</span>' % e(' · '.join('helyesen: %s; %s' % (h['helyes'], h['leiras']) for h in hibak)))   # a jelentés alatt, nem a nyelvtani soré
                resz.append('<span class="mf">%s</span>' % e(t['mf']))
                resz.append('<span class="hu%s">%s</span>' % (' szab' if szab else '', e(par)))
                if t['lxx']:
                    resz.append('<span class="lx"><span lang="grc">%s</span> %s</span>' % (e(t['lxx']), e(t['lxx_s'] or '')))
                else:
                    resz.append('<span class="lx">LXX: nincs adat</span>')
                if not t['nyt']:
                    resz.append('<span class="szolap"><a data-ut="/Jon/1/%s?szo=%s&amp;ful=szo#v%s">szó-lap (%s)</a> <small>csak futó helyi olvasóval nyílik</small></span>'
                                % (szam, e(t['s']), szam, e(t['s'])))
                resz.append('</div>')
                kartyak.append(''.join(resz))
            # az egész írott szó és a kiejtése a keret fején; az elemkártyán csak az egyelemű szóé áll
            fej = '<div class="eszo-egesz" lang="he" dir="rtl">%s</div><div class="eszo-kiej">%s</div>' % (
                e(''.join(massal(t['a']) for t in el)), e(szavak[g]['k'] or '—')) if len(el) > 1 else ''
            keretek.append('<div class="eszo">%s<div class="eszo-elemek">%s</div></div>' % (fej, ''.join(kartyak)))

        magyar_kartyak = []
        for w in v['hu']:
            parok = [elemek[x] for h, x in v['parok'] if h == w['n']]
            irott = {}
            for t in parok:
                irott.setdefault(t['g'], []).append(t)
            sorok = ''.join('<span class="p"><span class="he" lang="he" dir="rtl">%s</span> %s</span>'
                            % (e(''.join(massal(t['a']) for t in ts)), e('+'.join(t['s'] for t in ts))) for _, ts in sorted(irott.items()))
            utana = v['szoveg'][w['e']:]
            irj = re.match(r'^[^\w\s]*', utana).group(0)
            magyar_kartyak.append('<div class="hk" data-hu="%d" tabindex="0" role="button"><span class="szo">%s%s</span>%s</div>'
                                  % (w['n'], e(w['s']), e(irj), sorok or '<span class="p">—</span>'))

        ki.append('<section class="vb" data-ig="%s" id="v%d">\n<div class="vfej"><button type="button" class="vszam" aria-label="%s, részletek">%s</button>'
                  '<span class="margo"></span></div>\n<p class="folyo er heber" dir="rtl" lang="he">%s</p>\n<p class="folyo hu">%s</p>\n'
                  '<div class="kartyasor"><div class="kartyak er heber" dir="rtl">%s</div>\n<div class="kartyak mag">%s</div></div>\n'
                  '<div class="valatt"></div>\n</section>' % (e(ig), i, e(ig), e(szam), folyo, ''.join(magyar), ''.join(keretek),
                                                                ''.join(magyar_kartyak)))
    return '\n'.join(ki)


def epit(mappa):
    d = kapu.betolt(mappa)
    with open(os.path.join(mappa, 'adat.json'), encoding='utf-8') as f:
        adat = f.read().strip().replace('</', '<\\/')
    with open(os.path.join(mappa, 'adat_nagy.json.gz'), 'rb') as f:
        nagy = base64.b64encode(f.read()).decode('ascii')

    def olvas(nev):
        with open(os.path.join(ITT, nev), encoding='utf-8') as f:
            return f.read()
    stilus = '\n'.join((arculat.Arculat.betolt().css, blokk_css(), olvas('sablon.css')))
    html = olvas('sablon.html').replace('@@FEJLEC@@', FEJLEC).replace('@@STILUS@@', stilus)
    elott, utan = html.split('@@VERSEK@@')
    utan, veg = utan.split('@@ADAT@@')
    veg, veg2 = veg.split('@@NAGY@@')
    veg2 = veg2.replace('@@SCRIPT@@', olvas('sablon.js').replace('</', '<\\/'))
    return ''.join((elott, versek_html(d), utan, adat, veg, nagy, veg2))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--mappa', default=MAPPA)
    a = ap.parse_args(argv)
    ki = epit(a.mappa)
    ut = os.path.join(a.mappa, 'kiserlet.html')
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(ki)
    print('kész: %s (%.1f MB)' % (ut, os.path.getsize(ut) / 1e6))
    return 0


if __name__ == '__main__':
    sys.exit(main())
