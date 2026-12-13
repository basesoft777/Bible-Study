"""A SECE-HEBER-BETUCSERE besorolás sorainak építése (F241-D20, forras tag): a jellemzőtábla (sece_jellemzo.tsv) és a kézi
döntések (dontesek.tsv) -> adat/sece_javitas.tsv, adat/sece_betucsere_itelet.tsv és adat/javitosor_ok.tsv új sorai,
először a kimeneti könyvtárba. Csak olvas a repóból.
Használat: python epit.py <repó> <kimeneti könyvtár>"""
import collections
import os
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
gy, ki = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(gy, 'eszkozok'))
import folt_szamlalo as fs
import lxx_strong_javitas as LXJ
N = os.path.join(gy, 'naplok', 'F241_D20_team_jegyzetek', 'sece_besorolas')
PROV = ('scope=konkordancia/Macula_heber_*.tsv (39 fájl; lxx_strong_javitas.macula_tokenek: görög Strong, héber lemma, Strong, '
        'glossza, felszíni alak) × konkordancia/SECE_G_teljes.tsv (Hebrew: mező, nyers elem) × konkordancia/TBESH.txt × '
        'adat/glosszak_heber_hu.tsv | forras=naplok/F241_D20_team_jegyzetek/sece_besorolas/sece_jellemzo.py, felszin2.py, tbesh.py '
        '(saját olvasó szkriptek); kézi besorolás: dontesek.tsv | ts=2026-12-12T17:28:06+01:00')
sor = [l.rstrip('\n').split('\t') for l in open(os.path.join(N, 'sece_jellemzo.tsv'), encoding='utf-8')]
fej = sor[0]; sor = sor[1:]
I = {k: i for i, k in enumerate(fej)}
dont = {}
for l in open(os.path.join(N, 'dontesek.tsv'), encoding='utf-8'):
    if l.startswith('#') or l.startswith('sor\t'):
        continue
    f = l.rstrip('\n').split('\t')
    dont[int(f[0])] = (f[1], f[2] if len(f) > 2 else '')
# pontozott Macula-lemma és első tokenek a (görög, Macula-alak) párhoz
kell = {(x[I['g']], x[I['masik']]) for x in sor}
pont = collections.defaultdict(collections.Counter); refs = collections.defaultdict(list)
for t, g, _ in LXJ.macula_tokenek(os.path.join(gy, 'konkordancia'), LXJ.javitasok(gy)):
    k = (g, fs.massalhangzo(t['lemma']))
    if k in kell:
        pont[k][fs.nfc(t['lemma'])] += 1
        if len(refs[k]) < 2:
            refs[k].append('%s „%s”' % (t['ref'], t.get('gloss', '')))
# a SECE nyers elemei (bájtra)
rx = re.compile(r'\sHebrew:\s(.*?)\sDerivation:')
nyers = collections.defaultdict(set)
for s in fs.tsv(os.path.join(gy, 'konkordancia', 'SECE_G_teljes.tsv')):
    if len(s) >= 3 and re.match(r'^G\d{4}$', s[0]):
        m = rx.search(' ' + s[2] + ' ')
        if m:
            nyers[s[0]].update(e.strip() for e in m.group(1).split(','))
jav, itel, okk = [], [], []
latott = {}
szam = collections.Counter()
for x in sor:
    n = int(x[I['sor']]); g, ny, l, masik = x[I['g']], x[I['sece_nyers']], x[I['sece_l']], x[I['masik']]
    if ny not in nyers[g]:
        sys.exit('MEGÁLL: a nyers alak nincs bájtra a SECE-ben: %s %r' % (g, ny))
    mn = int(x[I['masik_n']])
    kulcs = (g, ny, masik)
    if kulcs in latott and n not in dont:
        szam['ismetlodo'] += 1   # a SECE-lista ugyanazt az elemet kétszer tartalmazza: egy táblasor fedi
        continue
    ok, megj = dont.get(n, ('ne', ''))
    if n not in dont and mn >= 2:
        sys.exit('MEGÁLL: 2+ tokenes sor kézi döntés nélkül: %d' % n)
    if kulcs in latott:
        sys.exit('MEGÁLL: ismétlődő kulcs kétszer döntve: %r' % (kulcs,))
    latott[kulcs] = ok
    mpar = 'a görög szót a Macula %d-szer a %s alakhoz köti (%s; első token: %s)' % (
        mn, masik, x[I['masik_strong_gl']] or x[I['masik_strong']] or 'Strong nélkül', '; '.join(refs[(g, masik)]))
    if ok == 'hiba':
        javitott = pont[(g, masik)].most_common(1)[0][0]
        ind = ('betűcsere (%s): %s; a SECE-alak (%s) Macula-tokenjei (n=%s; %s) a görög jelentést nem adják. Macula-tokennel '
               'igazolt javítás (DT-F241tma).') % (x[I['betupar']], mpar, l, x[I['sece_l_n']], x[I['sece_l_gloss']][:80] or 'nincs')
        jav.append([g, ny, javitott, ind, PROV])
        okk.append(['adat/sece_javitas.tsv', '%s|%s' % (g, ny), 'SECE-HEBER-BETUCSERE'])
    elif ok == 'nem_hiba':
        if megj == 'felszin':
            ind = ('írásváltozat, nem betűcsere: a SECE-alak a Maculában a %s lemma felszíni alakja (%s token, pl. %s); %s.' % (
                masik, x[I['felszin_pontos']], x[I['felszin_pelda']], mpar))
        elif megj == 'tbesh':
            ind = ('szótári alakváltozat, nem betűcsere: a SECE-alak a Macula-pár Strong-számának TBESH-lemmája (%s); %s.' % (
                x[I['tbesh_masik_egyezik']], mpar))
        else:
            ind = '%s; %s.' % (megj.replace('glossza: ', 'létező szó a görög jelentéssel: ').replace('plene: ', 'írásváltozat (plene): '), mpar)
        itel.append([g, ny, masik, 'nem_hiba', ind, PROV])
    else:
        if megj:
            ind = 'nem eldönthető: %s; %s.' % (megj, mpar)
        else:
            ind = ('nem eldönthető, gyenge tanú: %s; a SECE-alak (%s) Macula-tokenjei (n=%s) sem igazolják a görög jelentést.' % (
                mpar, l, x[I['sece_l_n']]))
        itel.append([g, ny, masik, 'nem_eldontheto', ind, PROV])
    szam[ok] += 1
for nev, t in (('sece_javitas_sorok.tsv', jav), ('itelet_sorok.tsv', itel), ('javitosor_ok_sorok.tsv', okk)):
    for r in t:
        assert all('\t' not in m and '\n' not in m for m in r), r
    open(os.path.join(ki, nev), 'w', encoding='utf-8').write(''.join('\t'.join(r) + '\n' for r in t))
print(dict(szam), 'javitas', len(jav), 'itelet', len(itel))
