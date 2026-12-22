#!/usr/bin/env python
"""A közös beolvasztó ellenőrzője (F241-KI23.1).

  python eszkozok/beolvaszto/teszt_beolvaszto.py                   minden teszt
  python eszkozok/beolvaszto/teszt_beolvaszto.py --terv MAPPA      a mappa csere-terveinek ellenőrzése (KI23.10)

A tesztek ideiglenes git-repóban, kis táblákkal, a valódi motorral és CLI-vel futnak; a repót nem írják.
`--terv`: a mappa `*.tsv` fájljai a csere-oszlopok + `dontes` (csere / elvetve / nyitott) és `csoport`. A `csere`
sorok átmennek a tanúkapun és a mai adatra illeszkednek (szárazon, fájlnév- és sorrendben egymásra épülve); a
`nyitott` és `elvetve` sornak van `indok`-a, a `nyitott` `tanuk` mezője legalább egy megnézett tanút nevez meg.
"""
import collections
import contextlib
import glob
import hashlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import traceback

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
if ITT not in sys.path:
    sys.path.insert(0, ITT)
import beolvaszt as B  # noqa: E402

GYOKER = B.GYOKER
CLI = os.path.join(ITT, 'beolvaszt.py')
TERV_OSZLOPOK = B.CSERE_OSZLOPOK + ('dontes', 'csoport')
BRESIT = '\u05d1\u05b0\u05bc\u05e8\u05b5\u05d0\u05e9\u05c1\u05b4\u0596\u05d9\u05ea'     # 1Móz 1:1 első szava
JO_TANU = 'TAHOT::1Móz 1:1::igazol::%s ;; KAROLI::1Móz 1:1::igazol::Kezdetben teremté' % BRESIT


# ---------------------------------------------------------------------------
# A --terv mód
# ---------------------------------------------------------------------------
def terv_ellenoriz(mappa, gyoker=GYOKER):
    """(rendben-e, a kimenet sorai)."""
    fajlok = sorted(glob.glob(os.path.join(glob.escape(mappa), '*.tsv')))
    if not fajlok:
        return False, ['BUKÁS: nincs *.tsv a mappában: %s' % mappa]
    jegyzek = B.Jegyzek.betolt(gyoker)
    allapot = B.Allapot(B.Tablak(gyoker))
    hibak, csoportok, ossz = [], collections.defaultdict(collections.Counter), 0
    for ut in fajlok:
        nev = os.path.basename(ut)
        try:
            sorok = B.tsv_sorok(B.fajl_bajtok(ut), TERV_OSZLOPOK, nev)
        except B.Hiba as e:
            hibak.append(str(e))
            continue
        for r in sorok:
            ossz += 1
            hely = '%s %d. sor' % (nev, r['_sor'])
            dontes = r['dontes']
            csoportok[r['csoport']][dontes] += 1
            if dontes == 'csere':
                try:
                    B.csere_ellenoriz(r, nev)
                    jo, ok = B.tanu_itelet(r, jegyzek, gyoker)
                    if not jo:
                        hibak.append('%s: tanúkapu: %s' % (hely, ok))
                        continue
                    B.cserek_alkalmazasa(allapot, [r], 'terv', ossz, jegyzek, nev=nev)
                except B.Hiba as e:
                    hibak.append('%s: %s' % (hely, e))
            elif dontes in ('elvetve', 'nyitott'):
                if not r['indok'].strip():
                    hibak.append('%s: üres `indok`' % hely)
                if dontes == 'nyitott':
                    tetelek = B.tanu_bont(r['tanuk'])
                    if not tetelek or any(t[0] not in jegyzek.tanuk for t in tetelek):
                        hibak.append('%s: a `nyitott` sor `tanuk` mezője nem nevez meg megnézett tanút' % hely)
            else:
                hibak.append('%s: ismeretlen `dontes`: %r' % (hely, dontes))
    if not ossz:
        hibak.append('0 sor a mappában')
    ki = ['csoport %s: %s' % (cs or '(üres)', ', '.join('%s=%d' % x for x in sorted(c.items())))
          for cs, c in sorted(csoportok.items())]
    ki += ['HIBA ' + h for h in hibak[:100]]
    ki.append('%d sor, %d hiba: %s' % (ossz, len(hibak), 'RENDBEN' if not hibak else 'BUKÁS'))
    return not hibak, ki


# ---------------------------------------------------------------------------
# Ideiglenes repó
# ---------------------------------------------------------------------------
def _git(gyoker, *args):
    r = subprocess.run(['git', '-C', gyoker, '-c', 'user.name=teszt', '-c', 'user.email=teszt@example.invalid',
                        '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=nincs'] + list(args),
                       capture_output=True, text=True, encoding='utf-8')
    assert r.returncode == 0, 'git %s: %s' % (args, r.stderr)
    return r.stdout.strip()


def _ir(gyoker, rel, sorok):
    ut = os.path.join(gyoker, *rel.split('/'))
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(''.join(s + '\n' for s in sorok))
    return ut


def _sor(*m):
    return '\t'.join(m)


def _h(jel, szoveg):
    return hashlib.sha1(' '.join(x for x in (jel, szoveg) if x).encode('utf-8')).hexdigest()


ALFA = 'alfa beta gamma alfa delta epsilon'


def _ford(szotar, strong, entry, sz, hsh, szoveg):
    return _sor(szotar, strong, entry, sz, 'forditas_hu', hsh, szoveg, 'kezi', 'm', '2026-12-22', '1', '')


def repo_epit(gyoker):
    _ir(gyoker, 'adat/forditasok.tsv', [
        '# Forditasi gyorsitotar (teszt).',
        _sor('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo', 'forras_hash', 'forditas_hu', 'allapot',
             'modell', 'datum', 'terminologia_verzio', 'megjegyzes'),
        _ford('Thayer', 'G0001', 'G1', 'sz1', _h('', 'first section'), ALFA),
        _ford('Thayer', 'G0001', 'G1', 'sz2', _h('1.', 'second section'), 'masik szoveg'),
        _ford('Thayer', 'G0002', 'G2', 'sz1', 'regi-hash', 'elavult forditas'),
        _ford('BDB', 'H0001', 'H1', 'sz1', _h('', 'bdb section'), 'bdb magyar'),
    ])
    _ir(gyoker, 'adat/thayer_szakaszok.tsv', [
        '# GENERÁLT: teszt', '# forras: teszt',
        _sor('strong', 'sorszam', 'utvonal', 'jel', 'szoveg', 'illesztes'),
        _sor('G0001', '1', 'cim', '', 'first section', 'egyezik'),
        _sor('G0001', '2', 'fej', '1.', 'second section', 'egyezik'),
        _sor('G0002', '1', 'fej', '', 'stale section', 'egyezik'),
    ])
    _ir(gyoker, 'konkordancia/TAHOT_kivonat.tsv', [
        _sor('Igehely', 'Strong-szám', 'Ragozott alak'),
        _sor('1Móz 1:1', 'H9003', BRESIT[:3]), _sor('1Móz 1:1', 'H7225', BRESIT[3:])])
    _ir(gyoker, 'konkordancia/TAGNT_kivonat.tsv', [
        _sor('Igehely', 'Strong-szám', 'Ragozott alak'), _sor('1Móz 1:1', 'G0976', 'Βίβλος')])
    _ir(gyoker, 'konkordancia/Karoli_1908.tsv', [
        _sor('Igehely', 'Károli-szöveg (teljes vers)'),
        _sor('1Móz 1:1', 'Kezdetben teremté Isten az eget és a földet.')])
    _ir(gyoker, 'konkordancia/Karoli_KH_MEK.tsv', [
        _sor('igehely', 'kapcsolodo', 'mek_alak', 'proveniencia'),
        _sor('Gen.1.1', 'Gen.2.4', '1 Móz. 2,4.', 'scope=teszt')])
    for nev, strong in (('BDB_teljes_unabridged', 'H0001'), ('Thayer_teljes', 'G0001'), ('SECE_H_teljes', 'H0001')):
        _ir(gyoker, 'konkordancia/%s.tsv' % nev, [
            _sor('Strong_padded', 'Strong_eredeti', 'Teljes_szocikk'), _sor(strong, 'x', 'angol szocikk szovege')])
    _ir(gyoker, 'sefaria/a.json', ['[{"content": {"senses": [{"definition": "<i>to</i> sharpen"}]}}]'])
    shutil.copyfile(os.path.join(ITT, 'tanuk.tsv'), _ir(gyoker, B.JEGYZEK_UT, []))
    _git(gyoker, 'init', '-q', '-b', 'main')
    _git(gyoker, 'config', 'core.autocrlf', 'false')
    _git(gyoker, 'add', '-A')
    _git(gyoker, 'commit', '-q', '-m', 'alap')


@contextlib.contextmanager
def ideiglenes_repo():
    with tempfile.TemporaryDirectory(prefix='beolvaszto-', ignore_cleanup_errors=True) as d:
        gyoker = os.path.join(d, 'repo')
        os.makedirs(gyoker)
        repo_epit(gyoker)
        yield gyoker


def cli(gyoker, parancs, *args, env=None, folyamat=False):
    """(kilépési kód, kimenet): a CLI `main`-je folyamaton belül; `folyamat=True`: valódi alfolyamatként."""
    argv = [parancs, '--gyoker', gyoker] + list(args)
    if folyamat:
        r = subprocess.run([sys.executable, CLI] + argv, capture_output=True,
                           env=dict(os.environ, PYTHONIOENCODING='utf-8', **(env or {})))
        return r.returncode, (r.stdout + r.stderr).decode('utf-8', errors='replace')
    ki, regi = io.StringIO(), {k: os.environ.get(k) for k in env or {}}
    os.environ.update(env or {})
    try:
        with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(ki):
            try:
                kod = B.main(argv)
            except SystemExit as e:
                kod = e.code
    finally:
        for k, v in regi.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
    return kod, ki.getvalue()


def kulcs(strong, sz, szotar='Thayer'):
    return 'szotar=%s|strong=%s|jelentes_szam=%s|mezo=forditas_hu' % (szotar, strong, sz)


def cs(regi, uj, elof='1/1', tanuk=JO_TANU, tabla='adat/forditasok.tsv', k=None, mezo='forditas_hu', **tobbi):
    return dict(tabla=tabla, kulcs=k or kulcs('G0001', 'sz1'), mezo=mezo, elofordulas=elof, regi=regi, uj=uj,
                ok='teszt', tanuk=tanuk, indok='teszt', proveniencia='manual', **tobbi)


def csere_fajl(gyoker, sorok, nev='csere.tsv', oszlopok=B.CSERE_OSZLOPOK):
    ut = os.path.join(os.path.dirname(gyoker), nev)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(oszlopok) + '\n' + ''.join('\t'.join(r[o] for o in oszlopok) + '\n' for r in sorok))
    return ut


def olvas(gyoker, rel):
    return B.fajl_bajtok(os.path.join(gyoker, *rel.split('/')))


def cella(gyoker, rel, k, mezo):
    t = B.Tablak(gyoker).tabla(rel)
    return t.cella(t.keres(k), mezo)


def naplo_ut(gyoker, lanc='l1'):
    return os.path.join(gyoker, 'naplok', 'BEOLVASZTAS', lanc, 'naplo.tsv')


def pillanat(gyoker):
    """Minden fájl tartalma a .git nélkül."""
    ki = {}
    for gy, mappak, fajlok in os.walk(gyoker):
        if '.git' in mappak:
            mappak.remove('.git')
        for f in fajlok:
            ki[os.path.relpath(os.path.join(gy, f), gyoker)] = B.fajl_bajtok(os.path.join(gy, f))
    return ki


def beolvaszt(gyoker, sorok, *args, lanc='l1', env=None, folyamat=False):
    return cli(gyoker, 'beolvaszt', csere_fajl(gyoker, sorok), '--lanc', lanc, *args, env=env, folyamat=folyamat)


def var(kod, kimenet, vart=0):
    assert kod == vart, 'kilépés %d (várt %d):\n%s' % (kod, vart, kimenet)


# ---------------------------------------------------------------------------
# Tesztek
# ---------------------------------------------------------------------------
def test_a_tanukapu():
    T, K = 'TAHOT::1Móz 1:1::igazol::%s' % BRESIT, 'KAROLI::1Móz 1:1::igazol::Kezdetben'
    esetek = [
        ('tanu_nelkul', ''),
        ('tanu_nelkul', 'TAHOT::1Móz 1:1::nem_dont::x'),
        ('egytanus', T),
        ('egytanus', T + ' ;; TAGNT::1Móz 1:1::igazol::Βίβλος'),
        ('nincs_szerkesztett', 'BDB::H0001::igazol::angol ;; SECE_H::H0001::igazol::angol'),
        ('egytanus', 'THAYER_1889::1::igazol::xx ;; ' + T),
        ('egytanus', 'THAYER::G0001::igazol::angol ;; ' + T),
        ('ellentmondo', JO_TANU + ' ;; BDB::H0001::cafol::angol'),
        ('ellentmondo', JO_TANU + ' ;; THAYER_1889::1::cafol::xx'),
        ('tanu_ismeretlen', JO_TANU + ' ;; XYZ::1::igazol::xx'),
        ('idezet_nincs_meg', T + ' ;; KAROLI::1Móz 1:1::igazol::nincs ilyen'),
        ('idezet_nincs_meg', T + ' ;; KAROLI::9Móz 9:9::igazol::Kezdetben'),
        ('idezet_nincs_meg', T + ' ;; KAROLI::1Móz 1:1::igazol::K'),
        ('idezet_nincs_meg', T + ' ;; KAROLI::1Móz 1:1::igazol::1Móz 1:1'),          # a kulcsoszlop nem tanúság
        ('idezet_nincs_meg', T + ' ;; LSJ::G0001::igazol::angol'),                    # hiányzó tanúfájl
        ('alak_hibas', 'TAHOT::1Móz 1:1'),
        ('alak_hibas', 'TAHOT::1Móz 1:1::talan::xx'),
    ]
    with ideiglenes_repo() as g:
        elotte = pillanat(g)
        for vart, tanuk in esetek:
            kod, ki = beolvaszt(g, [cs('beta', 'BETA', tanuk=tanuk)], '--ir')
            var(kod, ki, 1)
            assert vart + '=1' in ki, '%s helyett: %s' % (vart, ki)
            assert pillanat(g) == elotte, 'változott a repó: %s' % tanuk
        # a szkennelt akkor sem számít, ha a családja nem a tábláé (BDB-tábla, thayer családú szken)
        r = cs('magyar', 'MAGYAR', k=kulcs('H0001', 'sz1', 'BDB'), tanuk='THAYER_1889::1::igazol::xx ;; ' + T)
        kod, ki = beolvaszt(g, [r], '--ir')
        var(kod, ki, 1)
        assert 'egytanus=1' in ki and pillanat(g) == elotte, ki
        # a tanú saját fájlja nem tanú
        r = cs('Gen.2.4', 'Gen.2.5', tabla='konkordancia/Karoli_KH_MEK.tsv', k='igehely=Gen.1.1', mezo='kapcsolodo',
               tanuk=T + ' ;; KAROLI_MEK::Gen.1.1::igazol::Gen.2.4')
        kod, ki = beolvaszt(g, [r], '--ir')
        var(kod, ki, 1)
        assert 'egytanus=1' in ki and pillanat(g) == elotte, ki
        # szerkezeti hibák: 2-es kilépés, semmi nem íródik
        for rossz in (cs('regi-hash', 'x' * 40, mezo='forras_hash', k=kulcs('G0002', 'sz1')),
                      cs('a', 'b', tabla='adat/motivumok.tsv'), cs('a', 'b', tabla='adat/thayer_/../x.tsv'),
                      cs('', 'b'), cs('beta', 'beta'), cs('beta', 'b', elof='2/1'),
                      cs('G0001', 'G0009', mezo='strong'), cs('alfa', 'b', elof='1/2', k='szotar=Thayer')):
            kod, ki = beolvaszt(g, [rossz], '--ir')
            var(kod, ki, 2)
            assert pillanat(g) == elotte, ki


def test_b_ket_fuggetlen_tanu():
    with ideiglenes_repo() as g:
        elotte = pillanat(g)
        kod, ki = beolvaszt(g, [cs('beta', 'BETA')], folyamat=True)
        var(kod, ki)
        assert pillanat(g) == elotte, 'a próba írt'
        kod, ki = beolvaszt(g, [cs('beta', 'BETA')], '--ir', folyamat=True)
        var(kod, ki)
        utana = pillanat(g)
        valtozott = {p.replace(os.sep, '/') for p in set(elotte) | set(utana) if elotte.get(p) != utana.get(p)}
        assert valtozott == {'adat/forditasok.tsv', 'naplok/BEOLVASZTAS/l1/naplo.tsv'}, valtozott
        regi = elotte[os.path.join('adat', 'forditasok.tsv')]
        assert utana[os.path.join('adat', 'forditasok.tsv')] == regi.replace(b'alfa beta', b'alfa BETA')
        naplo = B.Naplo.olvas(naplo_ut(g))
        assert [s['azon'] for s in naplo.sorok] == ['l1-00001'] and naplo.sorok[0]['pozicio'] == '5'
        var(*cli(g, 'visszajatszas', naplo_ut(g), folyamat=True))
        kod, ki = cli(g, 'utomeres', naplo_ut(g), folyamat=True)
        var(kod, ki)
        assert 'tanú elleni ellentmondás: 0' in ki
        # mappa típusú tanú (repón kívüli archívum) + szerkesztett
        r = cs('gamma', 'GAMMA', tanuk='SEFARIA_BDB::a.json::igazol::to sharpen ;; KAROLI::1Móz 1:1::igazol::Isten')
        kod, ki = beolvaszt(g, [r], '--ir', env={'PARDES_TANU_BDB': os.path.join(g, 'sefaria')})
        var(kod, ki)
        assert 'GAMMA' in cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu')
        # --elutasitott: a jó bemegy, a rossz az okkal a fájlba kerül
        elut = os.path.join(os.path.dirname(g), 'elut.tsv')
        sorok = [cs('delta', 'DELTA'), cs('epsilon', 'EPSILON', tanuk='')]
        elotte = pillanat(g)
        var(*beolvaszt(g, sorok, '--ir'), vart=1)
        assert pillanat(g) == elotte
        var(*beolvaszt(g, sorok, '--ir', '--elutasitott', elut))
        t = cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu')
        assert 'DELTA' in t and 'epsilon' in t
        with open(elut, encoding='utf-8') as f:
            assert 'tanu_nelkul' in f.read()
        kod, ki = beolvaszt(g, sorok[1:], '--ir', '--elutasitott', os.path.join(g, 'adat', 'forditasok.tsv'))
        var(kod, ki, 2)


def test_c_egymasra_epulo():
    with ideiglenes_repo() as g:
        elotte = pillanat(g)
        for rossz in ([cs('beta', 'BETA'), cs('alfa', 'x', elof='1/1')],
                      [cs('beta', 'BETA'), cs('nincsen', 'x')]):
            var(*beolvaszt(g, rossz, '--ir'), vart=2)
            assert pillanat(g) == elotte
        # átfedő számolás: az „aa” az „aaa”-ban kétszer áll
        sorok = [cs('beta', 'aaa'), cs('aa', 'Z', elof='2/2'), cs('aZ', 'Q')]
        var(*beolvaszt(g, sorok, '--ir'))
        assert cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu') == \
            'alfa Q gamma alfa delta epsilon'
        elso = B.fajl_bajtok(naplo_ut(g))
        var(*beolvaszt(g, [cs('alfa', 'ALFA', elof='2/2')], '--ir'))
        assert B.fajl_bajtok(naplo_ut(g)).startswith(elso), 'a napló nem csak bővült'
        assert [s['azon'] for s in B.Naplo.olvas(naplo_ut(g)).sorok] == ['l1-%05d' % i for i in range(1, 5)]
        var(*cli(g, 'utomeres', naplo_ut(g)))


def test_d_visszavonas():
    with ideiglenes_repo() as g:
        eredeti = olvas(g, 'adat/forditasok.tsv')
        n = naplo_ut(g)
        # 1: gamma; 2: a korábbi szövegrész hossza változik (eltolja az 1-est); 3: törlés; 4: az 1-est átfedi
        sorok = [cs('gamma', 'GGG'), cs('beta', 'b'), cs(' delta', ''), cs('GG ', 'K')]
        var(*beolvaszt(g, sorok, '--ir'))
        szoveg = lambda: cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu')
        assert szoveg() == 'alfa b GKalfa epsilon', szoveg()
        elotte = pillanat(g)
        kod, ki = cli(g, 'visszavon', n, 'l1-00001', '--indok', 'x', '--ir')
        var(kod, ki, 2)
        assert 'l1-00004' in ki and pillanat(g) == elotte, ki
        var(*cli(g, 'visszavon', n, 'l1-00002', '--indok', 'x'))
        assert pillanat(g) == elotte, 'a próba írt'
        var(*cli(g, 'visszavon', n, 'l1-00002', '--indok', 'x', '--ir'))          # középső, eltolódó pozíció
        assert szoveg() == 'alfa beta GKalfa epsilon', szoveg()
        var(*cli(g, 'visszavon', n, 'l1-00002', '--indok', 'x', '--ir'), vart=2)  # kétszer nem
        var(*cli(g, 'visszavon', n, 'l1-00005', '--indok', 'x', '--ir'), vart=2)  # visszavonás nem vonható vissza
        for azon in ('l1-00004', 'l1-00001', 'l1-00003'):
            var(*cli(g, 'visszavon', n, azon, '--indok', 'x', '--ir'))
        assert olvas(g, 'adat/forditasok.tsv') == eredeti, szoveg()
        var(*cli(g, 'visszajatszas', n))
        var(*cli(g, 'utomeres', n))


def test_e_kezi_atiras():
    with ideiglenes_repo() as g:
        n = naplo_ut(g)
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        tabla = os.path.join(g, 'adat', 'forditasok.tsv')
        jo = B.fajl_bajtok(tabla)
        with open(tabla, 'wb') as f:
            f.write(jo.replace(b'masik szoveg', b'kezzel atirt'))
        kod, ki = cli(g, 'visszajatszas', n)
        var(kod, ki, 1)
        assert 'kulcs' in ki
        var(*cli(g, 'utomeres', n), vart=1)
        elotte = pillanat(g)
        var(*beolvaszt(g, [cs('gamma', 'G')], '--ir'), vart=2)
        var(*cli(g, 'visszavon', n, 'l1-00001', '--indok', 'x', '--ir'), vart=2)
        assert pillanat(g) == elotte
        with open(tabla, 'wb') as f:
            f.write(jo)
        var(*cli(g, 'utomeres', n))
        naplo = B.fajl_bajtok(n)
        with open(n, 'wb') as f:
            f.write(naplo.replace('Kezdetben teremté'.encode(), 'kitalált idézet'.encode()))
        kod, ki = cli(g, 'utomeres', n)
        var(kod, ki, 1)
        assert 'idezet_nincs_meg' in ki


def test_f_szarmaztatott_hash():
    with ideiglenes_repo() as g:
        eredeti = olvas(g, 'adat/forditasok.tsv'), olvas(g, 'adat/thayer_szakaszok.tsv')
        n = naplo_ut(g)
        hsh = lambda st, sz: cella(g, 'adat/forditasok.tsv', kulcs(st, sz), 'forras_hash')
        sorok = [cs('second', 'SECOND', tabla='adat/thayer_szakaszok.tsv', k='strong=G0001|sorszam=2', mezo='szoveg'),
                 cs('stale', 'STALE', tabla='adat/thayer_szakaszok.tsv', k='strong=G0002|sorszam=1', mezo='szoveg')]
        kod, ki = beolvaszt(g, sorok, '--ir')
        var(kod, ki)
        assert hsh('G0001', 'sz2') == _h('1.', 'SECOND section')
        assert hsh('G0002', 'sz1') == 'regi-hash' and 'FIGYELEM' in ki
        fajtak = [s['fajta'] for s in B.Naplo.olvas(n).sorok]
        assert fajtak == ['csere', 'szarmaztatott', 'csere'], fajtak
        var(*cli(g, 'utomeres', n))
        var(*cli(g, 'visszavon', n, 'l1-00002', '--indok', 'x', '--ir'), vart=2)
        var(*cli(g, 'visszavon', n, 'l1-00001', '--indok', 'x', '--ir'))
        assert hsh('G0001', 'sz2') == _h('1.', 'second section')
        var(*cli(g, 'visszavon', n, 'l1-00003', '--indok', 'x', '--ir'))
        assert (olvas(g, 'adat/forditasok.tsv'), olvas(g, 'adat/thayer_szakaszok.tsv')) == eredeti
        var(*cli(g, 'utomeres', n))

    # a fordítás a javítóréteg szövegére készült: a beolvasztás után a hash magától egyezik, nincs figyelmeztetés
    with ideiglenes_repo() as g:
        k = 'strong=G0002|sorszam=1'
        szoveg = cella(g, 'adat/thayer_szakaszok.tsv', k, 'szoveg').replace('stale', 'STALE')
        jo = _h(cella(g, 'adat/thayer_szakaszok.tsv', k, 'jel'), szoveg)
        ut = os.path.join(g, 'adat', 'forditasok.tsv')
        with open(ut, 'rb') as f_:
            regi = f_.read()
        with open(ut, 'wb') as f_:
            f_.write(regi.replace(b'regi-hash', jo.encode('ascii')))
        _git(g, 'commit', '-qam', 'javitott hash')
        kod, ki = beolvaszt(g, [cs('stale', 'STALE', tabla='adat/thayer_szakaszok.tsv', k=k, mezo='szoveg')], '--ir')
        var(kod, ki)
        assert 'FIGYELEM' not in ki, ki
        assert cella(g, 'adat/forditasok.tsv', kulcs('G0002', 'sz1'), 'forras_hash') == jo
        assert [s['fajta'] for s in B.Naplo.olvas(naplo_ut(g)).sorok] == ['csere']


def test_g_proba_nem_irhato():
    with ideiglenes_repo() as g:
        elotte = pillanat(g)
        proba = B.alkalmaz(B.Tablak(g), [cs('beta', 'BETA', tanuk='')], proba=True)
        for rossz in (proba, None):
            try:
                B.iras(rossz)
            except B.Hiba:
                pass
            else:
                raise AssertionError('próbamódú eredmény kiíródott')
        e = B.beolvaszt_keszit(g, csere_fajl(g, [cs('beta', 'BETA')]), 'l1')
        # a hamisítás a naplót is követi, tehát csak az újra lefutó tanúkapu állíthatja meg
        e.uj_sorok[0]['tanuk'] = ''
        e.uj_naplo = e.regi_naplo.bovitve(e.uj_sorok)
        ut = os.path.abspath(naplo_ut(g))
        e.fajlok[ut] = (e.fajlok[ut][0], e.uj_naplo.bajtok)
        try:
            B.iras(e)
        except B.Hiba as h:
            assert 'tanúkapu' in str(h), h
        else:
            raise AssertionError('a tanúkapu a kiírásnál nem futott újra')
        assert pillanat(g) == elotte
        kod, _ki = cli(g, 'beolvaszt', csere_fajl(g, [cs('beta', 'BETA', tanuk='')]), '--lanc', 'l1', '--proba')
        assert kod != 0 and pillanat(g) == elotte


def test_h_thayer_proba():
    import thayer_proba
    m, okok = thayer_proba.meres(GYOKER)
    szamok = (m['szakasz'], m['elter'], m['egyezik'], m['tobbi'], m['tobbi_valtozatlan'])
    assert szamok == (17220, 1932, 1932, 15288, 15288), szamok
    assert (m['elavult'], m['elavult_elter']) == (49, 7), (m['elavult'], m['elavult_elter'])
    assert m['visszajatszas_egyezik'] and m['visszavonas_eredeti'] and m['visszavont_szakasz'] >= 200
    assert m['kapu_atment'] == 0 and okok == {'tanu_nelkul': m['csere']}, okok


def test_i_valodi_jegyzek():
    j = B.Jegyzek.betolt(GYOKER)
    for nev, t in j.tanuk.items():
        if t['tipus'] != 'tsv':
            continue
        fajlok = j.fajlok(nev)
        assert fajlok, '%s: nincs fájl' % nev
        for ut in fajlok:
            with open(ut, encoding='utf-8-sig', newline='') as f:
                fej = next(s for s in f if s.strip() and not s.startswith('#')).rstrip('\r\n').split('\t')
            assert t['kulcs_oszlop'] in fej, '%s: nincs %s oszlop: %s' % (nev, t['kulcs_oszlop'], ut)
    for nev in ('TAHOT', 'MACULA_HEBER'):
        assert j.idezet_megvan(nev, '1Móz 1:1', BRESIT), nev
        assert not j.idezet_megvan(nev, '1Móz 1:2', BRESIT), nev


def test_j_gyujtoag_kesz():
    ut = os.path.join(GYOKER, 'eszkozok')
    if ut not in sys.path:
        sys.path.insert(0, ut)
    import terv_futtat as TF
    with tempfile.TemporaryDirectory(prefix='beolvaszto-kesz-', ignore_cleanup_errors=True) as d:
        g = os.path.join(d, 'repo')
        os.makedirs(g)
        _git(g, 'init', '-q', '-b', 'main')
        _git(g, 'config', 'core.autocrlf', 'false')

        def task(azon, irhato, fugg=''):
            r = dict.fromkeys(TF.TASK_OSZLOPOK, '')
            r.update(szal='s', task=azon, ellenorzo='python -c "pass"', irhato=irhato, fugg=fugg)
            return '\t'.join(r[o] for o in TF.TASK_OSZLOPOK)
        _ir(g, TF.TASK_TABLA, ['\t'.join(TF.TASK_OSZLOPOK), task('K.1', 'a/'), task('K.2', 'b/'),
                               task('K.3', 'a/', 'K.2')])
        _git(g, 'add', '-A')
        _git(g, 'commit', '-q', '-m', 'alap')
        _git(g, 'checkout', '-q', '-b', 'gyujto')
        merge = {}
        for lanc in ('a', 'b'):
            _git(g, 'checkout', '-q', '-b', 'lanc-' + lanc, 'gyujto')
            _ir(g, '%s/naplo.tsv' % lanc, ['x'])
            _git(g, 'add', '-A')
            _git(g, 'commit', '-q', '-m', lanc)
            _git(g, 'checkout', '-q', 'gyujto')
            _git(g, 'merge', '-q', '--no-ff', '-m', 'merge ' + lanc, 'lanc-' + lanc)
            merge[lanc] = _git(g, 'rev-parse', 'HEAD')

        def kesz(task_, pr=None, merge_=None):
            ki = io.StringIO()
            with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(ki):
                kod = TF.kesz_pr_parancs('s', task_, 'main', 120, g, pr, merge_)
            return kod, ki.getvalue()

        regi_cel, regi_hely = TF.gh_pr_cel, os.environ.get('TERV_KESZ_FA_HELY')
        os.environ['TERV_KESZ_FA_HELY'] = os.path.join(d, 'fak')
        try:
            # (a) a lánc merge-commitja: csak a lánc diffje
            for azon, lanc in (('K.1', 'a'), ('K.2', 'b')):
                kod, ki = kesz(azon, merge_=merge[lanc])
                assert kod == 0 and ki.startswith('KÉSZ') and '1 változott fájl' in ki, ki
            # (b) nyitott draft PR: a draft elfogadott, de a diff az egész gyűjtőágé
            fej = merge['b']
            TF.gh_pr_cel = lambda szam, gyoker=None: {'state': 'OPEN', 'isDraft': True, 'mergeCommit': None,
                                                      'headRefOid': fej}
            kod, ki = kesz('K.1', pr='1')
            assert kod == 1 and ki.startswith('NEM') and 'írhatón kívül: b/naplo.tsv' in ki, ki
            kod, ki = kesz('K.3', pr='1')
            assert kod == 0 and ki.startswith('KÉSZ') and '2 változott fájl' in ki, ki
        finally:
            TF.gh_pr_cel = regi_cel
            if regi_hely is None:
                os.environ.pop('TERV_KESZ_FA_HELY', None)
            else:
                os.environ['TERV_KESZ_FA_HELY'] = regi_hely


def test_k_irasi_hiba():
    """Ha a második fájl cseréje elbukik, az első visszaáll, ideiglenes fájl és új mappa nem marad."""
    with ideiglenes_repo() as g:
        elotte = pillanat(g)
        e = B.beolvaszt_keszit(g, csere_fajl(g, [cs('beta', 'BETA')]), 'l1')
        valodi, hivas = os.replace, []

        def rossz(a, b):
            hivas.append(b)
            if len(hivas) == 2:
                raise PermissionError('teszt')
            valodi(a, b)
        os.replace = rossz
        try:
            B.iras(e)
        except PermissionError:
            pass
        else:
            raise AssertionError('nem bukott el')
        finally:
            os.replace = valodi
        assert len(hivas) == 2 and pillanat(g) == elotte
        assert not os.path.exists(os.path.join(g, 'naplok'))


def test_l_terv_mod():
    with ideiglenes_repo() as g:
        elotte = pillanat(g)
        jo, rossz, ures = (os.path.join(os.path.dirname(g), x) for x in ('jo', 'rossz', 'ures'))
        for m in (jo, rossz, ures):
            os.makedirs(m)

        def ir(mappa, sorok):
            csere_fajl(g, sorok, os.path.join(os.path.basename(mappa), 't.tsv'), TERV_OSZLOPOK)
        ir(jo, [cs('beta', 'BETA', dontes='csere', csoport='A'),
                cs('BETA g', 'B g', dontes='csere', csoport='A'),
                cs('x', 'y', tanuk='KAROLI::1Móz 1:1::nem_dont::x', dontes='nyitott', csoport='B'),
                cs('x', 'y', tanuk='', dontes='elvetve', csoport='B')])
        rendben, ki = terv_ellenoriz(jo, g)
        assert rendben and 'csoport A: csere=2' in ki, ki
        ir(rossz, [cs('beta', 'BETA', tanuk='', dontes='csere', csoport='A'),
                   cs('nincsen', 'y', dontes='csere', csoport='A'),
                   cs('x', 'y', tanuk='', dontes='nyitott', csoport='B'),
                   dict(cs('x', 'y', dontes='elvetve', csoport='B'), indok=''),
                   cs('x', 'y', dontes='talan', csoport='B')])
        rendben, ki = terv_ellenoriz(rossz, g)
        assert not rendben and ki[-1].startswith('5 sor, 5 hiba'), ki
        assert not terv_ellenoriz(ures, g)[0]
        ir(ures, [])
        assert not terv_ellenoriz(ures, g)[0]
        assert pillanat(g) == elotte


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ['--terv']:
        gyoker = GYOKER
        if len(argv) == 4 and argv[2] == '--gyoker':
            gyoker = os.path.abspath(argv[3])
        elif len(argv) != 2:
            print('használat: teszt_beolvaszto.py --terv MAPPA [--gyoker MAPPA]', file=sys.stderr)
            return 2
        try:
            rendben, ki = terv_ellenoriz(argv[1], gyoker)
        except B.Hiba as e:
            rendben, ki = False, ['BUKÁS: %s' % e]
        print('\n'.join(ki))
        return 0 if rendben else 1
    if argv:
        print('ismeretlen kapcsoló: %s' % ' '.join(argv), file=sys.stderr)
        return 2
    tesztek = [(n, f) for n, f in sorted(globals().items()) if n.startswith('test_') and callable(f)]
    bukott = 0
    for nev, f in tesztek:
        try:
            f()
            print('OK    %s' % nev)
        except Exception:
            bukott += 1
            print('HIBA  %s' % nev)
            traceback.print_exc(file=sys.stdout)
    print('%d teszt, %d hiba' % (len(tesztek), bukott))
    return 1 if bukott else 0


if __name__ == '__main__':
    sys.exit(main())
