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

BDB_LANCOK = E.BDB_LANCOK
# az ellenőri kör előtti futás (commit 9059448ea; mért: 33e512160; ts 2026-12-23T00:41), az összevetéshez
ELOTTE = {'ítéletsor': 34497, 'elszámolt tábla': 175, 'bevitelre': 5897, 'bevitt (teljesen mért)': 15,
          'bevitt (adatban)': 924, 'nincs bevíve': 2038, 'részben': 1783, 'nem mérhető': 1137, 'D62 vak minta': 0,
          'mar_kezelt, nincs bent': 0, 'kimaradt': 28600, 'egyedi, bevitelre': 5427}


def git(gyoker, *a):
    return subprocess.run(['git', '-C', gyoker] + list(a), capture_output=True, check=True).stdout.decode().strip()


def tabla(fej, sorok):
    return ['| ' + ' | '.join(fej) + ' |', '|' + '---|' * len(fej)] + \
        ['| ' + ' | '.join(str(x) for x in r) + ' |' for r in sorok]


def szamok(ss):
    o = collections.Counter(s.osztaly for s in ss)
    a = collections.Counter((s.osztaly, s.alfaj) for s in ss)
    return [len(ss), o['bevitt'] + o['hianyzo'], a[('bevitt', '')], a[('bevitt', E.ADATBAN)], o['hianyzo'],
            a[('hianyzo', 'nincs_bevive')], a[('hianyzo', 'reszben')], a[('hianyzo', 'nem_merheto')], o['kimaradt'],
            a[('hianyzo', 'd62_vak_minta')], a[('hianyzo', 'mar_kezelt_nincs_bent')],
            sum(map(E.bent_de_kimaradt, ss)), len(ss) - o['bevitt'] - o['hianyzo'] - o['kimaradt']]


SZAMFEJ = ['ítélet', 'bevitelre', 'bevitt (teljesen mért)', 'bevitt (adatban, megj. nem mért)', 'hiányzó',
           'ebből nincs bevíve', 'részben', 'nem mérhető', 'kimaradt', 'D62 vak minta', 'mar_kezelt nincs bent',
           'kimaradt, de bent', 'maradék']


def ir(ut, gyoker, sorok, jegy, ki_mappa):
    sha = git(gyoker, 'rev-parse', '--short', git(gyoker, 'merge-base', 'HEAD', 'origin/main'))
    ts = datetime.datetime.now().strftime('%Y-%m-%dT%H:%M')
    prov = '`scope=%s | forras=eszkozok/elszamolas/elszamolas.py (tablak.tsv, profilok.tsv), mérő: eszkozok/azonossag ' \
           '(alap c666ad894, mért: %s) | ts=%s`' % ('%s', sha, ts)
    o = collections.Counter(s.osztaly for s in sorok)
    a = collections.Counter((s.osztaly, s.alfaj) for s in sorok)
    k = collections.Counter(s.alfaj for s in sorok if s.osztaly == 'kimaradt')
    egy = E.egyedi(sorok)
    ea = collections.Counter((v[0], v[1]) for v in egy.values())
    bevitelre = o['bevitt'] + o['hianyzo']
    ebent = sum(n for (os_, _al), n in ea.items() if os_ == 'bevitt')
    ereszben = ea[('hianyzo', 'reszben')]
    elsz = [j for j in jegy if j['besorolas'] == 'elszamolt']
    ng = [j for j in jegy if j['besorolas'] == 'nem_gepi']
    bes = collections.Counter(j['besorolas'] for j in jegy)
    maradek = len(sorok) - o['bevitt'] - o['hianyzo'] - o['kimaradt']
    L = ['# KI22.11 — elszámolás: ítélet → adat → cikk → olvasó', '',
         '**Mért lelet:** %d bevitelre való ítéletsorból (bevitt + hiányzó) bevitt %d (teljesen mért %d, adatban bent, de a '
         'megjelenítés nem mért %d), hiányzó %d (részben, azaz javítórétegben bent %d; nincs bevíve %d; nem mérhető %d). '
         'Egyedi (kulcs szerinti) hely: %d bevitelre, ebből bevitt %d, részben %d, nincs bevíve %d, nem mérhető %d. '
         'A hiányzóból a D62 szerint írható, de még nincs bent (vak minta feltétel) %d, `mar_kezelt`, de nincs bent %d '
         '(egyedi helyen: %d, ill. %d).'
         % (bevitelre, o['bevitt'], a[('bevitt', '')], a[('bevitt', E.ADATBAN)], o['hianyzo'], a[('hianyzo', 'reszben')],
            a[('hianyzo', 'nincs_bevive')], a[('hianyzo', 'nem_merheto')], len(egy), ebent, ereszben,
            ea[('hianyzo', 'nincs_bevive')], ea[('hianyzo', 'nem_merheto')], a[('hianyzo', 'd62_vak_minta')],
            a[('hianyzo', 'mar_kezelt_nincs_bent')], ea[('hianyzo', 'd62_vak_minta')],
            ea[('hianyzo', 'mar_kezelt_nincs_bent')]), '',
         prov % 'a tablak.tsv minden elszámolt táblája', '',
         'Összes ítéletsor: %d, %d elszámolt táblában; okkal kimaradt %d (nem hiba, nem igazolt, felülírt stb.: nem hiányzó '
         'sor); maradék %d.' % (len(sorok), len(elsz), o['kimaradt'], maradek), '',
         '`bevitt (teljesen mért)` = minden értelmezhető réteg J, az angol nyers adat is. `bevitt (adatban, megjelenítés nem '
         'mért)` = az adatban mérten ott a javítás, de a cikkre / olvasóra nincs mérő vagy H. A nyers adattáblát a javítások '
         'többsége nem írja át: ami csak javítórétegben (B78, forrásjavítás-tábla, lapgen) van bent, az `részben`.', '',
         'A mért adat: a `%s` commit (origin/main, az ágba olvasztva; a saját ág csak `eszkozok/elszamolas/` és '
         '`naplok/ELSZAMOLAS_meres/` fájlokat ad hozzá). Az eszköz adatot nem ír, ítéletet nem bírál felül. A négy réteg a '
         'KI22.2 mérőé; a cikk a lapgen függvényeivel, lap nélkül mérve.' % sha, '',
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
        egyl[v[2]]['bevitt_adatban' if v[1] == E.ADATBAN else v[1] or v[0]] += 1
    L += tabla(['lánc'] + SZAMFEJ, [[l] + szamok(ss) for l, ss in sorted(lancok.items(), key=lambda x: -len(x[1]))]
               + [['**összesen**'] + szamok(sorok)])
    L += ['', 'Egyedi hibahelyek (a bevitt és hiányzó sorok kulcsonként, a legrosszabb osztállyal; ugyanaz a hely több '
          'táblában egyszer):', '']
    L += tabla(['lánc', 'egyedi', 'bevitt (teljes)', 'bevitt (adatban)', 'részben', 'nincs bevíve', 'nem mérhető',
                'D62 vak minta', 'mar_kezelt nincs bent'],
               [[l, sum(c.values()), c['bevitt'], c['bevitt_adatban'], c['reszben'], c['nincs_bevive'], c['nem_merheto'],
                 c['d62_vak_minta'], c['mar_kezelt_nincs_bent']]
                for l, c in sorted(egyl.items(), key=lambda x: -sum(x[1].values()))])
    L += ['', '## 4. Kimaradt okonként', '']
    L += tabla(['okkód', 'sor'], [[x, k[x]] for x in E.OKKODOK])
    L += ['', '## 5. Rétegek (a bevitt és hiányzó sorokon)', '']
    ret = []
    for i, nev in enumerate(E.RETEGEK):
        c = collections.Counter(s.retegek[i] for s in sorok if s.osztaly in ('bevitt', 'hianyzo'))
        ret.append([nev, c['J'], c['R'], c['H'], c['-']])
    L += tabla(['réteg', 'J', 'R', 'H', '- (nem jeleníti meg)'], ret)
    bdb = [s for s in sorok if s.lanc in BDB_LANCOK and s.osztaly in ('bevitt', 'hianyzo')]
    ego = collections.Counter('bevitt' if v[0] == 'bevitt' else v[1] for v in egy.values() if v[2] in BDB_LANCOK)
    br = collections.Counter((s.osztaly, s.alfaj) for s in bdb)
    tanu = [s for s in bdb if '/TANU_meres/' in s.tabla and s.elofajta == 'hiba']
    tr = collections.Counter((s.osztaly, s.alfaj) for s in tanu)
    tanu_egyeb = sum(1 for s in bdb if '/TANU_meres/' in s.tabla and s.elofajta != 'hiba')
    van_j, nincs_j = E.reszben_bontas(bdb)
    res = [s for s in bdb if s.alfaj == 'reszben']
    L += ['', '## 6. BDB (a KI23.5 bemenete)', '', prov % 'bdb_igehely, bdb_szorend és bdb_betu lánc, bevitt + hianyzo', '',
          '**A KI23.5 mutatója:** `nincs_bevive` + `reszben` + `nem_merheto` (%d sor), és mellettük a `d62_vak_minta` (%d) és a '
          '`mar_kezelt_nincs_bent` (%d). A `részben` kettébontva: a javítóréteg elfedi a rossz nyers adatot (van J réteg) %d; '
          'semelyik mért réteg nem jó %d. A `részben` sorok közül a nyers magyar R %d, az olvasó R %d.'
          % (sum(1 for s in bdb if s.alfaj in ('nincs_bevive', 'reszben', 'nem_merheto')),
             sum(1 for s in bdb if s.alfaj == 'd62_vak_minta'), sum(1 for s in bdb if s.alfaj == 'mar_kezelt_nincs_bent'),
             van_j, nincs_j, sum(1 for s in res if s.retegek[1] == 'R'), sum(1 for s in res if s.retegek[3] == 'R')), '',
          'BDB-láncok: %d bevitelre való sor; részben (javítórétegben bent, a nyers adat rossz) %d, nincs bevíve %d, nem '
          'mérhető %d, bevitt %d. Egyedi helyen: részben %d, nincs bevíve %d, nem mérhető %d, bevitt %d.'
          % (len(bdb), br[('hianyzo', 'reszben')], br[('hianyzo', 'nincs_bevive')], br[('hianyzo', 'nem_merheto')],
             br[('bevitt', '')] + br[('bevitt', E.ADATBAN)], ego['reszben'], ego['nincs_bevive'], ego['nem_merheto'],
             ego['bevitt']), '',
          'Ebből a KI22.9 kéttanús lista (`TANU_meres/`) beírhatónak ítélt (D56) sora %d: részben %d, nincs bevíve %d, '
          'nem mérhető %d, bevitt %d. (A lista nem beírható sorai közül %d van javítórétegben bent.) A soronkénti lista: '
          '`sorok.tsv`, `osztaly=hianyzo` (az `ok` oszlop a fenti alfaj).'
          % (len(tanu), tr[('hianyzo', 'reszben')], tr[('hianyzo', 'nincs_bevive')], tr[('hianyzo', 'nem_merheto')],
             tr[('bevitt', '')] + tr[('bevitt', E.ADATBAN)], tanu_egyeb), '',
          '## 7. Táblánként', '', 'Teljes oszlopkészlet (alfajok, okkódok, rétegenkénti J/R/H/-): `osszesito.tsv`.', '']
    cs = collections.OrderedDict((j['fajl'], []) for j in elsz)
    for s in sorok:
        cs[s.tabla].append(s)
    L += tabla(['tábla'] + SZAMFEJ, [[f] + szamok(ss) for f, ss in cs.items()])
    L += proba_szakasz(ki_mappa, prov) + gyujto_szakasz(ki_mappa, prov)
    L += ellenor_szakasz(gyoker, sorok, egy, elsz, ki_mappa, prov)
    L += masodik_kor_szakasz(gyoker, sorok, prov)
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
          '- %d sorban a `ma` az alapállapot nyers adatában nem áll (a nyers héberben a maqaf rafe-jellel kódolt, ill. a '
          'tábla `ma` alakja nem az adaté), ezért mind a négy réteg H; korábbi (12-11-i) alapállapot sem segít. A '
          'javítótáblák ellenőrzése ezeknél is fut.' % sum(1 for s in sorok if 'alapállapotban sem állt' in s.indok),
          '- A `javítótáblában bent` jel adat-tény (a sor a javítótáblában áll), nem a megjelenítés mérése.',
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


def ellenor_szakasz(gyoker, sorok, egy, elsz, ki_mappa, prov):
    """Az ellenőri kör (ellenor.md) tételei és az előtte / utána számok; a nem létező versek listája."""
    o = collections.Counter(s.osztaly for s in sorok)
    a = collections.Counter((s.osztaly, s.alfaj) for s in sorok)
    utana = {'ítéletsor': len(sorok), 'elszámolt tábla': len(elsz), 'bevitelre': o['bevitt'] + o['hianyzo'],
             'bevitt (teljesen mért)': a[('bevitt', '')], 'bevitt (adatban)': a[('bevitt', E.ADATBAN)],
             'nincs bevíve': a[('hianyzo', 'nincs_bevive')], 'részben': a[('hianyzo', 'reszben')],
             'nem mérhető': a[('hianyzo', 'nem_merheto')], 'D62 vak minta': a[('hianyzo', 'd62_vak_minta')],
             'mar_kezelt, nincs bent': a[('hianyzo', 'mar_kezelt_nincs_bent')], 'kimaradt': o['kimaradt'],
             'egyedi, bevitelre': len(egy)}
    n = E.nem_letezo_versek(sorok, E.vers_keszlet(gyoker))
    mind = sorted(k for k, ss in n.items() if all(s.osztaly == 'kimaradt' and not s.jav for s in ss))
    csak_ni = sum(1 for k in mind if {s.alfaj for s in n[k]} == {'nem_igazolt'})
    E.ir_tsv(os.path.join(ki_mappa, 'nem_letezo_vers.tsv'),
             [['strong', 'igehely', 'sor', 'okok']]
             + [[k[0], k[1], str(len(n[k])), ','.join(sorted({s.alfaj for s in n[k]}))] for k in mind])
    d62 = sum(1 for s in sorok if E.feltetel(s))
    mk = sum(1 for s in sorok if s.fajta == 'mar_kezelt')
    az = sum(1 for s in sorok if s.indok.startswith('a javaslat a javítás előtti'))
    L = ['', '## Ellenőri kör (`ellenor.md`: ELTÉRÉS 7 tétel) — mi lett vele', '',
         '1. **D62** — javítva: a D62 szerint írható %d sor (szórend: `l11_irhato.tsv` tagság; igehely: a 44 `gyanús` sor; '
         'betűcsere: az `l12_sorok.tsv` most elszámolt, 20 csak-Sefaria + 9 csak-vers) bevitelre való; ami nincs bent, '
         '`d62_vak_minta`, a `sorok.tsv` `feltetel` oszlopa jelöli. A 9 kéttanús betűcsere `hiba`.' % d62,
         '2. **Más szakasz javítósora** — javítva: a javítósor szakaszszáma a saját tábla számozásában egyezzen; a '
         '`jelolt_marad`-nak jelölt helyre más előfordulás javítósora nem számít.',
         '3. **KI23.5 mutató** — javítva (6. pont).',
         '4. **`mar_kezelt`** — javítva: a mérés szerint be nem vitt sor `hianyzo / mar_kezelt_nincs_bent` (%d `mar_kezelt` '
         'sorból %d); a nem létező versek alább.' % (mk, a[('hianyzo', 'mar_kezelt_nincs_bent')]),
         '5. **Teszt** — javítva: az `itelet`, `javitoreteg`, `adat`, `feltetel` és az `osszesito.tsv` újraszámolva, a `bevitt` '
         'sorok újramérve. A CI-bekötés nincs meg (írható körön kívül).',
         '6. **Álbevitt** — javítva: a javítás előtti értékkel azonos javaslat `nem_hiba` (%d sor, ebből 19 Károli-alak a '
         '`6237b632c^` tábla szerint).' % az,
         '7. **Kihagyott táblák** — javítva: `BDB_KONYVFELOLDAS_csere` és `GLOSSZA_FORDITAS_atnezes` elszámolt, '
         '`BDB_KONYVFELOLDAS_kezi` kizárt (nincs ítéletoszlop).', '',
         'Előtte (commit `9059448ea`, mért `33e512160`) / utána. A különbségben a javítások, az új táblák és a main '
         'adatváltozása együtt van.', '', prov % 'az összes elszámolt tábla, előtte / utána', '']
    L += tabla(['szám', 'előtte', 'utána'], [[k, ELOTTE[k], utana[k]] for k in ELOTTE])
    L += ['', '### Nem létező versre mutató, kimaradt, javítótáblában sem lévő kulcsok', '',
          prov % 'minden lánc BDB-szótárú sorainak igehely-kulcsai; verskészlet: Macula, TAHOT, KJV, Károli együtt', '',
          '%d (Strong, igehely) kulcs, ebből csak `nem_igazolt` %d. Táblában: `nem_letezo_vers.tsv`. Csak számolva és '
          'listázva, az osztályuk nem változott.' % (len(mind), csak_ni), '',
          '; '.join('%s %s' % k for k in mind)]
    return L


def masodik_kor_szakasz(gyoker, sorok, prov):
    """A 2. ellenőri kör tételei, és név szerint a kétséges javítósor-megfeleltetések."""
    ks = E.ketseges_sorok(sorok, E.Kornyezet(gyoker))
    tabla_ = 'adat/bdb_forras_javitas.tsv'
    if os.path.isfile(os.path.join(gyoker, tabla_)):
        fej = [prov % (tabla_ + ': a szakaszban több előfordulásban nyitott futam'), '',
               'A futam a szakaszban többször áll, és nem minden előfordulásához van `javitva` sor, ezért nem döntöttük el, '
               'hogy a sor javítása bent van-e: a nyitott sor érvényes marad, a `javitoreteg` üres. %d sor:' % len(ks), '']
    else:
        fej = [prov % ', '.join(E.MEGSZUNT_TABLAK[tabla_]), '',
               'Tárgytalan, nem mért: a `%s` megszűnt, a javításai a szótárszövegben állnak. A bevitelt az angol és a '
               'magyar réteg közvetlenül méri; javítósor, amelyet meg kellene feleltetni, nincs.' % tabla_]
        return masodik_kor_fej() + fej
    return masodik_kor_fej() + fej + tabla(
        ['tábla', 'sorkulcs', 'szakasz', 'előfordulás', 'osztály', 'ok'],
        [[s.tabla, E.cella(s.sorkulcs()).replace('|', ' · '), s.szakasz, E.elofordulas(s), s.osztaly, s.alfaj] for s in ks])


def masodik_kor_fej():
    return ['', '## 2. ellenőri kör (`ellenor.md`, „2. kör”) — mi lett vele', '',
            '1. **Nyitott hely** — javítva: a `jelolt_marad` sor csak akkor zár ki, ha ugyanarra a szakaszra és előfordulásra '
            'nincs a záró írásjeltől eltekintve azonos alakú `javitva` sor.',
            '2. **Nem létező versek** — javítva: minden lánc BDB-szótárú sora számít. A korábbi 164 / 144 eltérés levezetése: '
            '`nem_letezo_elteres.md`.',
            '3. **Felülírás más helyről** — javítva: a szakasz és az előfordulás egyezzen, ahol mindkét sor megadja.', '',
            '### Nem eldöntött javítósor-megfeleltetés', '']


def fajl_sorszam(gyoker, jegy, mintak):
    db = fajlok = 0
    for j in jegy:
        if j['besorolas'] == 'kizart' and any(m in j['fajl'] for m in mintak) and j['fajl'].endswith('.tsv'):
            fajlok += 1
            db += len(E.tsv_tabla(os.path.join(gyoker, j['fajl']))[1])
    return fajlok, db


def proba_szakasz(ki_mappa, prov):
    ut = os.path.join(ki_mappa, 'proba.tsv')
    if not os.path.isfile(ut):
        return []
    ps = E.tsv_dict(ut)
    e = sum(1 for p in ps if p['latszik_elotte'] == 'igen')
    u = sum(1 for p in ps if p['latszik_utana'] == 'igen')
    kontroll = sum(1 for p in ps if p['jelleg'] == 'kontroll')
    import proba
    return ['', '## Próba: látja-e a számláló a független forrásból bent lévő javításokat?', '',
            prov % 'proba.tsv: a javító commitok diffjéből vett és az ellenőri körhöz felvett %d sor, közte %d kontroll'
            % (len(ps), kontroll), '',
            '**%d sorból a javítás előtt %d, utána %d látszik a vártnak megfelelően.** Az adatállapot a próbánál rögzített '
            '(`%s`). „Látszik”: a kulcs bevitelre való sorainak osztálya pontosan a várt (a „jobb” sem jó).'
            % (len(ps), e, u, proba.PROBA_ALLAPOT), '',
            'A felismerési hibák okai: (1) az adatban bent lévő, de nem mérhető megjelenítésű javítás „hiányzó” volt; (2) a '
            'javítótáblás javítás „nincs bevíve” lett, ha a cikk rétege nem volt mérhető; (3) a `mar_kezelt` sorok '
            'mérés nélkül maradtak ki; (4) a kettőzött könyvnevű `ma` (`Dan Dan 3:28`) „nem teljes hivatkozás” volt.', ''] \
        + tabla(['lánc', 'Strong', 'ma', 'helyes', 'előtte', 'utána', 'bizonyíték'],
                [[p['lanc'] + (' (kontroll)' if p['jelleg'] == 'kontroll' else ''), p['strong'], p['ma'], p['helyes'],
                  p['elotte'], p['utana'], p['bizonyitek']] for p in ps])


def gyujto_szakasz(ki_mappa, prov):
    ut = os.path.join(ki_mappa, 'gyujto.tsv')
    if not os.path.isfile(ut):
        return []
    with open(ut, encoding='utf-8') as f:
        fej = f.readline().lstrip('# ').strip()
    gs = E.tsv_dict(ut)
    at = collections.Counter(('%s/%s' % (g['fo_osztaly'], g['fo_ok']), '%s/%s' % (g['gyujto_osztaly'], g['gyujto_ok']),
                              ''.join(g['fo_' + n] for n in E.RETEGEK), ''.join(g['gyujto_' + n] for n in E.RETEGEK))
                             for g in gs)
    return ['', '## Gyűjtőág (külön; a fő szám a main-é)', '',
            'A versszámozás-lánc (KI23.13) csak a gyűjtőágon van. A BDB-láncok mérendő sorai ott is mérve: %s. A lánc '
            'saját ítélettáblája (`naplok/BEOLVASZTAS/versszam/itelet.tsv`) nincs a mainen, nincs elszámolva.' % fej, ''] \
        + tabla(['osztály a mainen', 'osztály a gyűjtőágon', 'rétegek a mainen (angol, magyar, cikk, olvasó)',
                 'rétegek a gyűjtőágon', 'sor'], [list(k) + [n] for k, n in at.most_common(20)])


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
    adat_jo = sum(1 for s in sorok if s.osztaly == 'bevitt' and s.alfaj == E.ADATBAN)
    import elemzo
    tanu_konyv = []
    for r in E.kotelezo_dict(gyoker, 'naplok/TANU_meres/igehely.tsv'):    # hiányzó, üres tábla hiba, nem „0 sor”
        a, m = elemzo.cel_hivatkozas(r['angol_alak']), elemzo.cel_hivatkozas(r['regi'])
        if a and m and a[0][0] != m[0][0]:
            tanu_konyv.append(r['strong'])
    maqaf = sum(1 for s in sorok if s.tabla.endswith('szorend.tsv') and 'alapállapotban sem állt' in s.indok)
    bent_el = sum(1 for s in sorok if s.alfaj == 'ellentmondas' and E.bent_de_kimaradt(s))
    return [
        '1. **Hatókör — új motívumadat átnézése** (F178/F194/F239_U1b, %d tábla, %d sor) és **motívum-jelöltdöntés** (%d tábla, '
        '%d sor) kizárva: nem hibajavítás-ítélet. Kell-e ezekre is „ítélet → adat” elszámolás?' % (mf + jm),
        '2. **F172 illesztés-minta** (%d f172-tábla, összesen %d sor; a `helyes=N` sorok valódi illesztési hibák lehetnek) kizárva, '
        'mintamérésként. Javítandó-e, vagy marad mérés?' % f172,
        '3. **`valószínű` BDB-sorok** (maradek_2: %d sor a mérés szerint nincs teljesen bent) `nem_igazolt`, mert a D56 '
        'kéttanús szabálya; a terv KU17.1-re sorolja. Jó ez így?' % val,
        '4. **Ellentmondások**: %d korábban `hiba` BDB-sort egy későbbi ítélet cáfol vagy vitat (kimaradt: `ellentmondas`); '
        'ezen felül a kéttanús tábla %d `gyanus_magyar` sora maga is `ellentmondas` (a terv szerint a magyar javítást '
        '„vissza” kell állítani). Az `ellentmondas` sorok közül %d javítása már bent van (javítótáblában vagy adatban). Ezek '
        'a KI23.5 hatókörében vannak-e?' % (ell, tm, bent_el),
        '5. **Nincs mérő**: pontcím (%d sor) és a számláló-ítéletek (%d sor) elszámolatlan „nem mérhető”. Kell-e '
        'pontcím-mérő a KI22.2-be, vagy a KI26.1 kapu kivételt kap a lap/sor-szintű ítéletekre? A kapu különben '
        'ezeken bukik.' % (pont, szam),
        '6. **A kihagyott BDB-sorok** (`nem_all_a_magyarban` stb.) hibának számítanak (az alkalmazás akadálya nem cáfolja a '
        'javaslatot); a „régi vers MT-ben helyes” és társai, valamint amelynek a régi igehelye a héber számozásban a '
        'Strong-szóval áll, `nem_hiba`. Helyes-e ez az olvasat?',
        '7. **Jelöletlen névcsere**: a két helyi `KULSO_DEEPSEEK_SECE_*_itelet` tsv tartalma azonos a mainen álló '
        '`KULSO_CODEX_SECE_elso_kez_*_itelet` fájlokkal; a mainen lévő md-fejléc szerint a fájlokat 2026-12-19-én '
        'nevezték át, mert a Codex írta őket. Törölhetők-e a helyi régi nevűek?',
        '8. **A D62 alkalmazásának olvasata**: (a) az írható sor a vak mintáig is „bevitelre való”; (b) a 44 igehely '
        'mért tévedése a `KOZVETETT_TANU_meres` szerint 1/31 = 3,2% (98% alatt), a D62 mégis névvel sorolja: a vak minta '
        'dönt, jó így? (c) a betűcsere 20 + 9 sora az `l12_sorok.tsv` oszlopaiból vezetve (a számok egyeznek a jelentés '
        '38 = 9 + 20 + 9 bontásával); javasolt alakot a tábla nem ad.',
        '9. **Mit jelentsen a KI26.1-ben a „be nem vitt”?** A javítások a nyers angol adattáblát nem írják át, ezért a '
        'javítórétegben bent lévő tétel `részben` (%d sor). A `részben` elfogadott állapot-e, vagy a nyers réteg javítása '
        'a cél?' % reszben,
        '10. **Adatban bent, megjelenítés nem mért**: %d sor. Kell-e mérő ezekre, vagy a KI26.1 elfogadja az alfajt?'
        % adat_jo,
        '11. **A `TANU_meres/igehely.tsv` `regi` oszlopa %d sorban más könyvet ír, mint az `angol_alak`** (%s; pl. '
        'Lam helyett Jób). Itt az elszámolás az angol alakot használja; a KI23.5 ne a `regi` oszlopot keresse.'
        % (len(tanu_konyv), ', '.join(sorted(set(tanu_konyv)))),
        '12. **A mérő nem látja a maqafos héber `ma` alakot** a nyers BDB-ben (%d szórend-sor H): a KI22.2 mérőjének '
        'javítása kell-e?' % maqaf,
        '13. **A teszt CI-bekötése** (`.github/`, `push_elott.py`): írható körön kívül, ki köti be?',
        '14. **Nem létező versek** (lásd „Ellenőri kör”): javítandó adathiba-e, és melyik task írja be? Minden soruk ma '
        'kimaradt (többnyire `nem_igazolt` és `eldontetlen` ítélet miatt).',
        '15. **További, javaslat-oszlopos táblák** (`javasolt_alak`, `javaslat`, `javitott_alak` fejléccel: pl. '
        '`ELOSZURES_*`, `LEKTOR_*`, `F121_*`, `THAYER_ELES_*`) a jelölt-szabálynak ma sem jelöltek, nincsenek átnézve. '
        'Kell-e a szabályt ezekre is bővíteni?',
    ]
