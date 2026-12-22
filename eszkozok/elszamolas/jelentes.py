#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A naplok/ELSZAMOLAS_meres/JELENTES.md előállítása a számolt sorokból."""
import collections
import datetime
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elszamolas as E  # noqa: E402

BDB_LANCOK = ('bdb_igehely', 'bdb_szorend')


def git(gyoker, *a):
    return subprocess.run(['git', '-C', gyoker] + list(a), capture_output=True, check=True).stdout.decode().strip()


def tabla(fej, sorok):
    return ['| ' + ' | '.join(fej) + ' |', '|' + '---|' * len(fej)] + \
        ['| ' + ' | '.join(str(x) for x in r) + ' |' for r in sorok]


def szamok(ss):
    o = collections.Counter(s.osztaly for s in ss)
    a = collections.Counter(s.alfaj for s in ss if s.osztaly == 'hianyzo')
    return [len(ss), o['bevitt'], o['hianyzo'], a['nincs_bevive'], a['reszben'], a['nem_merheto'], o['kimaradt'],
            len(ss) - o['bevitt'] - o['hianyzo'] - o['kimaradt']]


SZAMFEJ = ['ítélet', 'bevitt', 'hiányzó', 'ebből nincs bevíve', 'részben', 'nem mérhető', 'kimaradt', 'maradék']


def ir(ut, gyoker, sorok, jegy, ki_mappa):
    sha = git(gyoker, 'rev-parse', '--short', git(gyoker, 'merge-base', 'HEAD', 'origin/main'))
    ts = datetime.datetime.now().strftime('%Y-%m-%dT%H:%M')
    prov = '`scope=%s | forras=eszkozok/elszamolas/elszamolas.py (tablak.tsv, profilok.tsv), mérő: eszkozok/azonossag ' \
           '(alap c666ad894, mért: %s) | ts=%s`' % ('%s', sha, ts)
    o = collections.Counter(s.osztaly for s in sorok)
    a = collections.Counter(s.alfaj for s in sorok if s.osztaly == 'hianyzo')
    k = collections.Counter(s.alfaj for s in sorok if s.osztaly == 'kimaradt')
    egy = E.egyedi(sorok)
    ea = collections.Counter(v[1] or v[0] for v in egy.values())
    elsz = [j for j in jegy if j['besorolas'] == 'elszamolt']
    ng = [j for j in jegy if j['besorolas'] == 'nem_gepi']
    bes = collections.Counter(j['besorolas'] for j in jegy)
    maradek = len(sorok) - o['bevitt'] - o['hianyzo'] - o['kimaradt']
    L = ['# KI22.11 — elszámolás: ítélet → adat → cikk → olvasó', '',
         '**Mért lelet:** %d ítéletsor %d táblában — bevitt %d, hiányzó %d (nincs bevíve %d, részben %d, nem mérhető %d), '
         'okkal kimaradt %d, maradék %d; egyedi (kulcs szerinti) hibahely: %d, ebből bevitt %d, hiányzó %d.'
         % (len(sorok), len(elsz), o['bevitt'], o['hianyzo'], a['nincs_bevive'], a['reszben'], a['nem_merheto'],
            o['kimaradt'], maradek, len(egy), ea['bevitt'], len(egy) - ea['bevitt']), '',
         prov % 'a tablak.tsv minden elszámolt táblája', '',
         '`bevitt` = minden értelmezhető réteg J, az angol nyers adat is. A nyers adattáblát a javítások nem írják át: ami '
         'csak javítórétegben (B78, forrásjavítás-tábla, lapgen) van bent, az `részben`, nem `bevitt`.', '',
         'A mért adat: a `%s` commit (az ág alapja; a saját ág csak `eszkozok/elszamolas/` és `naplok/ELSZAMOLAS_meres/` '
         'fájlokat ad hozzá). Az eszköz adatot nem ír, ítéletet nem bírál felül. A négy réteg a KI22.2 mérőé; a cikk a '
         'lapgen függvényeivel, lap nélkül mérve.' % sha, '',
         '## 1. Nem gépi ítéletfájlok (nincs benne a fenti számokban)', '',
         'Soronkénti ítéletet hordoznak, de nem parszolhatók vagy nincs ítéletoszlopuk. Becsült sorszám: %d.'
         % sum(int(j['iteletsor']) for j in ng), '']
    L += tabla(['fájl', 'becsült sor', 'ok'], [[j['fajl'], j['iteletsor'], j['ok']] for j in ng])
    L += ['', '## 2. Jegyzék', '',
          'Jelölt fájl: %d — elszámolt %d, kizárt %d, összefoglaló (`szulo`) %d, nem gépi %d. Minden jelölt fájl pontosan egy '
          'besorolást kap (`eszkozok/elszamolas/tablak.tsv`, okkal).' % (len(jegy), bes['elszamolt'], bes['kizart'],
                                                                           bes['szulo'], bes['nem_gepi']), '',
          '## 3. Láncok', '', prov % 'az elszámolt táblák láncai', '']
    lancok = collections.OrderedDict()
    for s in sorok:
        lancok.setdefault(s.lanc, []).append(s)
    egyl = collections.defaultdict(collections.Counter)
    for v in egy.values():
        egyl[v[2]][v[1] or v[0]] += 1
    L += tabla(['lánc'] + SZAMFEJ, [[l] + szamok(ss) for l, ss in sorted(lancok.items(), key=lambda x: -len(x[1]))]
               + [['**összesen**'] + szamok(sorok)])
    L += ['', 'Egyedi hibahelyek (a bevitt és hiányzó sorok kulcsonként, a legrosszabb osztállyal; ugyanaz a hely több '
          'táblában egyszer):', '']
    L += tabla(['lánc', 'egyedi', 'bevitt', 'nincs bevíve', 'részben', 'nem mérhető'],
               [[l, sum(c.values()), c['bevitt'], c['nincs_bevive'], c['reszben'], c['nem_merheto']]
                for l, c in sorted(egyl.items(), key=lambda x: -sum(x[1].values()))])
    L += ['', '## 4. Kimaradt okonként', '']
    L += tabla(['okkód', 'sor'], [[x, k[x]] for x in E.OKKODOK])
    L += ['', '## 5. Rétegek (a bevitt és hiányzó sorokon)', '']
    ret = []
    for i, nev in enumerate(E.RETEGEK):
        c = collections.Counter(s.retegek[i] for s in sorok if s.osztaly in ('bevitt', 'hianyzo'))
        ret.append([nev, c['J'], c['R'], c['H'], c['-']])
    L += tabla(['réteg', 'J', 'R', 'H', '- (nem jeleníti meg)'], ret)
    bdb = [s for s in sorok if s.lanc in BDB_LANCOK and s.osztaly == 'hianyzo' and s.fajta == 'hiba']
    ego = {key: v for key, v in egy.items() if v[2] in BDB_LANCOK}
    ang = collections.Counter(s.retegek[0] for s in bdb)
    L += ['', '## 6. BDB (a KI23.5 bemenete)', '', prov % 'bdb_igehely és bdb_szorend lánc, hianyzo, fajta=hiba', '',
          'Igazolt, de a négy rétegen nem teljes BDB-sor: %d; egyedi hely: %d (ebből nincs bevíve %d, részben %d, nem '
          'mérhető %d). Az angol nyers réteg szerint a hiányzó sorok közül %d R, %d J, %d H. A soronkénti lista: '
          '`sorok.tsv`, `osztaly=hianyzo` és `tabla` a BDB-láncoké.'
          % (len(bdb), sum(1 for v in ego.values() if v[0] == 'hianyzo'),
             sum(1 for v in ego.values() if v[1] == 'nincs_bevive'), sum(1 for v in ego.values() if v[1] == 'reszben'),
             sum(1 for v in ego.values() if v[1] == 'nem_merheto'), ang['R'], ang['J'], ang['H']), '']
    tanu = [s for s in bdb if '/TANU_meres/' in s.tabla]
    L += ['Ebből a KI22.9 kéttanús lista (`TANU_meres/`, a D56 szerint beírható sorok) hiányzó sora: %d (igehely %d, '
          'szórend %d; nincs bevíve %d, részben %d, nem mérhető %d). A többi korábbi ítéletekből jön (két kéz, '
          'horgony-tanú, közvetett kéttanú); ezek közül a KI23.5 hatóköre a kapitány döntése (9. szakasz).'
          % (len(tanu), sum(1 for s in tanu if s.lanc == 'bdb_igehely'), sum(1 for s in tanu if s.lanc == 'bdb_szorend'),
             sum(1 for s in tanu if s.alfaj == 'nincs_bevive'), sum(1 for s in tanu if s.alfaj == 'reszben'),
             sum(1 for s in tanu if s.alfaj == 'nem_merheto')), '',
          '## 7. Táblánként', '', 'Teljes oszlopkészlet (alfajok, okkódok, rétegenkénti J/R/H/-): `osszesito.tsv`.', '']
    cs = collections.OrderedDict((j['fajl'], []) for j in elsz)
    for s in sorok:
        cs[s.tabla].append(s)
    L += tabla(['tábla'] + SZAMFEJ, [[f] + szamok(ss) for f, ss in cs.items()])
    L += ['', '## 8. Korlátok', '',
          '- „nem mérhető” jelentése: vagy a tábla nem ad (strong, ma, helyes) hármast (lap/sor szintű számláló-, próza-, '
          'pontcím-ítélet), vagy a rétegre nincs mérő (Károli-lemma, glossza-fordítás, B81-alsor, LXX-címke, '
          'kereszthivatkozás: az adat ellenőrzött, a megjelenítés nem). Nem számít jónak.',
          '- A számláló-ítéletek (K54) egymást követő mérések; a (csoport, lap, sor) kulcs a lap sorszámának változásakor '
          'nem párosít, ezért ugyanaz a hiba több sorban is szerepelhet. Az egyedi összesítés ennyiben felülbecsül.',
          '- A mérő a darabszámot a szócikkben nézi, nem az idézet helyét (KI22.2 korlát). Ha a `ma` az alapállapot '
          '(c666ad894) nyers rétegében sem állt, minden réteg H.',
          '- A kiadott lapot, a vers-nézetet és a keresést a mérő nem méri.',
          '- %d sorban az olvasó sem a `ma`, sem a `helyes` alakot nem mutatja felismerhetően (többnyire héber szórend, '
          'az olvasó futás közbeni átrendezése miatt): a réteg H.' % sum(
              1 for s in sorok if 'olvaso: sem a `ma`' in s.indok),
          '- Az ítéletérték-megfeleltetés a `profilok.tsv`-ben áll; a `valószínű` és az egy kézzel látott tétel '
          '(`nem_igazolt`) mért, és csak akkor `bevitt`, ha minden réteg J.', '',
          '## 9. Kérdések a kapitánynak', '']
    L += kerdesek(gyoker, sorok, jegy)
    helyi = os.path.join(ki_mappa, 'helyi.tsv')
    if os.path.isfile(helyi):
        _fej, hs = E.tsv_tabla(helyi)
        L += ['', '## 10. Helyi, követetlen fájlok (`--helyi`; a tartalmuk nincs a repóban)', '',
              'Nincsenek benne a fenti számokban; a teszt és a CI nem függ tőlük.', '']
        L += tabla(['fájl', 'ítéletsor', 'fajta', 'azonos tartalmú a mainen'], [m for _n, m in hs])
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(L) + '\n')


def fajl_sorszam(gyoker, jegy, mintak):
    db = fajlok = 0
    for j in jegy:
        if j['besorolas'] == 'kizart' and any(m in j['fajl'] for m in mintak) and j['fajl'].endswith('.tsv'):
            fajlok += 1
            db += len(E.tsv_tabla(os.path.join(gyoker, j['fajl']))[1])
    return fajlok, db


def kerdesek(gyoker, sorok, jegy):
    import re
    nem_ig = collections.Counter(s.tabla for s in sorok if s.osztaly == 'kimaradt' and s.alfaj == 'nem_igazolt')
    val = sum(1 for s in sorok if s.profil == 'bdb_maradek2' and s.ertek == 'valoszinu' and s.alfaj == 'nem_igazolt')
    ell = sum(1 for s in sorok if s.alfaj == 'ellentmondas' and s.elofajta == 'hiba' and s.lanc in BDB_LANCOK)
    pont = sum(1 for s in sorok if s.lanc == 'pontcim' and s.osztaly == 'hianyzo')
    szam = sum(1 for s in sorok if s.lanc == 'szamlalo' and s.osztaly == 'hianyzo')
    tm = sum(1 for s in sorok if s.tabla.endswith('TANU_meres/igehely.tsv') and s.ertek == 'gyanus_magyar')
    mf = fajl_sorszam(gyoker, jegy, ['F178_', 'F194_', 'F239_U1b'])
    jm = fajl_sorszam(gyoker, jegy, ['JELOLTEK_RETRO', 'jelolt_sorok', 'N14_hamart', 'T1_TEREMT', 'adat/jeloltek'])
    f172 = fajl_sorszam(gyoker, jegy, ['f172/'])
    reszben = sum(1 for s in sorok if s.osztaly == 'hianyzo' and s.alfaj == 'reszben')
    adat_jo = sum(1 for s in sorok if s.osztaly == 'hianyzo' and s.alfaj == 'nem_merheto' and s.adat == 'J')
    return [
        '1. **Hatókör — új motívumadat átnézése** (F178/F194/F239_U1b, %d tábla, %d sor) és **motívum-jelöltdöntés** (%d tábla, '
        '%d sor) kizárva: nem hibajavítás-ítélet. Kell-e ezekre is „ítélet → adat” elszámolás?' % (mf + jm),
        '2. **F172 illesztés-minta** (%d f172-tábla, összesen %d sor; a `helyes=N` sorok valódi illesztési hibák lehetnek) kizárva, '
        'mintamérésként. Javítandó-e, vagy marad mérés?' % f172,
        '3. **`valószínű` BDB-sorok** (maradek_2: %d sor a mérés szerint nincs teljesen bent) `nem_igazolt`, mert a D56 '
        'kéttanús szabálya; a terv KU17.1-re sorolja. Jó ez így?' % val,
        '4. **Ellentmondások**: %d korábban `hiba` BDB-sort egy későbbi ítélet cáfol vagy vitat (kimaradt: `ellentmondas`); '
        'ezen felül a kéttanús tábla %d `gyanus_magyar` sora maga is `ellentmondas` (a terv szerint a magyar javítást '
        '„vissza” kell állítani). Ezek a KI23.5 hatókörében vannak-e?' % (ell, tm),
        '5. **Nincs mérő**: pontcím (%d sor) és a számláló-ítéletek (%d sor) elszámolatlan „nem mérhető”. Kell-e '
        'pontcím-mérő a KI22.2-be, vagy a KI26.1 kapu kivételt kap a lap/sor-szintű ítéletekre? A kapu különben '
        'ezeken bukik.' % (pont, szam),
        '6. **A kihagyott BDB-sorok** (`nem_all_a_magyarban` stb.) hibának számítanak (az alkalmazás akadálya nem cáfolja a '
        'javaslatot); a „régi vers MT-ben helyes” és társai `nem_hiba`. Helyes-e ez az olvasat?',
        '7. **Jelöletlen névcsere**: a két helyi `KULSO_DEEPSEEK_SECE_*_itelet` tsv tartalma azonos a mainen álló '
        '`KULSO_CODEX_SECE_elso_kez_*_itelet` fájlokkal; a mainen lévő md-fejléc szerint a fájlokat 2026-12-19-én '
        'nevezték át, mert a Codex írta őket. Törölhetők-e a helyi régi nevűek?',
        '8. **`l12_sorok.tsv`** ítéletoszlop nélkül: a JELENTES 38 írható betűcseréjét valakinek soronként meg kell '
        'jelölnie, mielőtt elszámolható.',
        '9. **Mit jelentsen a KI26.1-ben a „be nem vitt”?** A javítások a nyers angol adattáblát nem írják át, ezért a '
        'javítórétegben bent lévő tétel `részben` (%d sor), és `bevitt` adatjavítás gyakorlatilag nincs. A `részben` '
        'elfogadott állapot-e, vagy a nyers réteg javítása a cél?' % reszben,
        '10. **Adat jó, megjelenítés nem mért**: %d sorban az adattábla már a javított értéket tartalmazza (glossza, '
        'Károli-lemma, versmegfeleltetés, B81), de nincs mérő a cikkre és az olvasóra, ezért `nem_merheto`. Kell-e mérő, '
        'vagy elég az adat-ellenőrzés?' % adat_jo,
    ]
