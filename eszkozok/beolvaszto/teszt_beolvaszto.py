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
import random
import re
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
import alaki_szabalyok as A  # noqa: E402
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
                    _uj, elut = B.cserek_alkalmazasa(allapot, [r], 'terv', ossz, jegyzek, nev=nev)
                    hibak += ['%s: tanúkapu: %s' % (hely, ok) for _r, ok in elut]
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
    step = _sor('Igehely', 'Strong-szám', 'Ragozott alak', 'Kiejtés', 'Szótő', 'Rövid jelentés', 'Angol tükörfordítás')
    _ir(gyoker, 'konkordancia/TAHOT_kivonat.tsv', [
        step, _sor('1Móz 1:1', 'H9003', BRESIT[:3], 'be.', 'ב', 'in', 'in'),
        _sor('1Móz 1:1', 'H7225', BRESIT[3:], 're.Shit', 'רֵאשִׁית', 'first', 'beginning')])
    _ir(gyoker, 'konkordancia/TAGNT_kivonat.tsv', [
        step, _sor('1Móz 1:1', 'G0976', 'Βίβλος', 'Biblos', 'βίβλος', 'book', 'book')])
    _ir(gyoker, 'konkordancia/Karoli_1908.tsv', [
        _sor('Igehely', 'Károli-szöveg (teljes vers)'),
        _sor('1Móz 1:1', 'Kezdetben teremté Isten az eget és a földet.')])
    _ir(gyoker, 'konkordancia/Karoli_KH_MEK.tsv', [
        _sor('igehely', 'kapcsolodo', 'mek_alak', 'proveniencia'),
        _sor('Gen.1.1', 'Gen.2.4', '1 Móz. 2,4.', 'scope=teszt')])
    for nev, strong in (('BDB_teljes_unabridged', 'H0001'), ('Thayer_teljes', 'G0001'), ('SECE_H_teljes', 'H0001')):
        _ir(gyoker, 'konkordancia/%s.tsv' % nev, [
            _sor('Strong_padded', 'Strong_eredeti', 'Teljes_szocikk'), _sor(strong, 'x', 'angol szocikk szovege')])
    _ir(gyoker, 'sefaria/a.json', [
        '[{"parent_lexicon": "BDB Dictionary", "headword": "x", "refs": ["Genesis 4:22"], '
        '"content": {"senses": [{"definition": "<i>to</i> sharpen"}]}}, '
        '{"parent_lexicon": "Klein Dictionary", "content": {"senses": [{"definition": "Klein szava"}]}}]'])
    shutil.copyfile(os.path.join(ITT, 'tanuk.tsv'), _ir(gyoker, B.JEGYZEK_UT, []))
    _git(gyoker, 'init', '-q', '-b', 'main')
    _git(gyoker, 'config', 'core.autocrlf', 'false')
    _git(gyoker, 'add', '-A')
    _git(gyoker, 'commit', '-q', '-m', 'alap')


_MINTA = {}


def _minta_repo():
    """A mintarepó egyszer épül fel (git init + commit), a tesztek a másolatát kapják."""
    if not _MINTA:
        d = tempfile.TemporaryDirectory(prefix='beolvaszto-minta-', ignore_cleanup_errors=True)
        gyoker = os.path.join(d.name, 'repo')
        os.makedirs(gyoker)
        repo_epit(gyoker)
        _MINTA.update(mappa=d, gyoker=gyoker)
    return _MINTA['gyoker']


@contextlib.contextmanager
def ideiglenes_repo():
    with tempfile.TemporaryDirectory(prefix='beolvaszto-', ignore_cleanup_errors=True) as d:
        gyoker = os.path.join(d, 'repo')
        shutil.copytree(_minta_repo(), gyoker)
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
        ('idezet_nincs_meg', K + ' ;; TAHOT::1Móz 1:1::igazol::re.Shit'),             # kizárt oszlop (Kiejtés)
        ('idezet_nincs_meg', K + ' ;; TAHOT::1Móz 1:1::igazol::03H72'),               # két cella határa
        ('idezet_nincs_meg', K + ' ;; TAHOT::1Móz 1:1::igazol::H722'),                # =oszlop: csak teljes cella
        ('idezet_nincs_meg', K + ' ;; TAHOT::1Móz 1:1::igazol::infirst'),             # nem szóoszlop: nem fűzhető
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
        kod, ki = beolvaszt(g, sorok, '--ir', '--elutasitott', elut)
        var(kod, ki, 1)                                     # elutasított sornál mindig 1, a többi beíródik
        assert 'a többi beíródott' in ki, ki
        t = cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu')
        assert 'DELTA' in t and 'epsilon' in t
        with open(elut, encoding='utf-8') as f:
            szoveg = f.read()
        assert 'tanu_nelkul' in szoveg
        # az elutasított fájl (záró `okkod` oszloppal) újra beadható: javítatlanul elutasítva, javítva bemegy
        kod, ki = cli(g, 'beolvaszt', elut, '--lanc', 'l1', '--ir')
        var(kod, ki, 1)
        assert 'tanu_nelkul=1' in ki, ki
        with open(elut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg.replace('\tteszt\t\tteszt\t', '\tteszt\t%s\tteszt\t' % JO_TANU))
        var(*cli(g, 'beolvaszt', elut, '--lanc', 'l1', '--ir'))
        assert 'EPSILON' in cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu')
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
    lapon = (m['elter_cim'], m['elter_tovabbi_fej'], m['elter_lapon'])
    assert lapon == (0, 16, 1916), lapon
    assert (m['lapra'], m['lapra_egyezik']) == (11533, 11533), (m['lapra'], m['lapra_egyezik'])
    assert (m['elavult'], m['elavult_elter']) == (49, 7), (m['elavult'], m['elavult_elter'])
    assert m['visszajatszas_egyezik'] and m['visszavonas_eredeti'] and m['visszavont_szakasz'] >= 200
    assert m['kapu_atment'] == 0 and okok == {'tanu_nelkul': m['csere']}, okok
    sorok, kapu = thayer_proba.alaki_meres(GYOKER)
    assert sorok == {'alaki: idezojel': 1798, 'alaki: nevalak': 637, 'alaki: zarojel_szokoz': 8,
                     'tartalmi: idézőjelpár héber betűvel': 4,
                     'tartalmi: kétséges névalak (Sophocles, Homer, „to <név>”)': 53,
                     'tartalmi: B78 kézi javítósor': 708, 'tartalmi: héber szórend': 316,
                     'tartalmi: árva „>” törlése': 342} and sum(sorok.values()) == m['csere'], sorok
    assert (kapu['javasolt'], kapu['bement'], kapu['elutasitva']) == (1541, 1541, 0), kapu
    assert (kapu['szakasz'], kapu['b78_nem_illik_utana'], kapu['glossza_valtozna']) == (1153, 20, 194), kapu
    assert kapu['visszajatszas_egyezik'] and kapu['visszavonas_eredeti'], kapu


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
            for o in [t['kulcs_oszlop']] + [o for o, _j in j.oszlopok(nev)]:
                assert o in fej, '%s: nincs %s oszlop: %s' % (nev, o, ut)
    for nev in ('TAHOT', 'MACULA_HEBER'):
        assert j.idezet_megvan(nev, '1Móz 1:1', BRESIT), nev
        assert not j.idezet_megvan(nev, '1Móz 1:2', BRESIT), nev
    # metaadat és a hely saját hivatkozása nem tanúság
    for nev, hely, idezet in (('MACULA_HEBER', '1Móz 1:1', 'GEN 1:1'), ('MACULA_HEBER', '1Móz 1:1', 'rendben'),
                              ('TAHOT', '1Móz 1:1', '03H72'), ('LXX_PAROK', '1Kir 13:34', '1 Kings 13:34'),
                              ('LXX_PAROK', '1Kir 13:34', 'H0127')):
        assert not j.idezet_megvan(nev, hely, idezet), (nev, idezet)
    assert j.idezet_megvan('LXX_PAROK', '1Kir 13:34', 'G0266')
    assert j.idezet_megvan('TAHOT', '1Móz 1:1', 'H7225')
    # többverses Macula-kulcs: minden tag kulcs
    for hely in ('5Móz 23:23', '5Móz 23:24'):
        assert j._tsv_index('MACULA_HEBER')[0].get(hely), hely
    assert '5Móz 23:23;5Móz 23:24' not in j._tsv_index('MACULA_HEBER')[0]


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


def _hiba_varhato(fuggveny, resz):
    try:
        fuggveny()
    except B.Hiba as e:
        assert resz in str(e), e
    else:
        raise AssertionError('nem adott hibát (%s)' % resz)


def _atir(ut, a, b, db=1):
    regi = B.fajl_bajtok(ut)
    assert a.encode('utf-8') in regi, a
    with open(ut, 'wb') as f:
        f.write(regi.replace(a.encode('utf-8'), b.encode('utf-8'), db))
    return regi


def test_m_tanu_oszlopok():
    with ideiglenes_repo() as g:
        _ir(g, 'konkordancia/Macula_heber_X.tsv', [
            '# GENERÁLT: teszt', _sor('ref', 'karoli', 'szo', 'lemma', 'strong', 'gloss', 'gorog_lxx', 'gorog_strong'),
            _sor('GEN 1:1', '1Móz 1:1;1Móz 1:2', 'abc', 'def', 'H0001', 'ghi', 'jkl', 'G0001'),
            _sor('GEN 1:3', '1Móz 1:3', 'abc', 'def', 'H0001', 'ghi', 'hibas', 'G0033')])
        jt = _ir(g, 'adat/lxx_strong_javitas.tsv', [
            _sor('alak_norm', 'hibas_strong', 'helyes_strong', 'ok', 'indok', 'proveniencia'),
            _sor('hibas', 'G0033', 'G0071', 'teszt', 'teszt', 'manual')])
        _ir(g, 'konkordancia/TAGNT_kivonat.tsv', [
            _sor('Igehely', 'Strong-szám', 'Ragozott alak', 'Szótő', 'Rövid jelentés', 'Angol tükörfordítás'),
            _sor('Mt 2:8', 'G2532+G1473', 'κἀγὼ', 'κἀγώ', 'and I', 'I also')])
        _ir(g, 'konkordancia/Karoli_KH_MEK.tsv', [
            _sor('igehely', 'kapcsolodo', 'mek_alak', 'proveniencia'), _sor('Gen.1.1', 'Act.14.15', 'Csel. 14,15.', 'x')])
        j = B.Jegyzek.betolt(g)
        # a Macula javítótáblás görög Strongja nem tanúság; javítótábla nélkül Hiba
        assert j.idezet_megvan('MACULA_HEBER', '1Móz 1:1', 'G0001')
        for strong in ('G0033', 'G0071'):          # a hibás és a javított címke sem (a javítás az LXX_OS-ből jön)
            assert not j.idezet_megvan('MACULA_HEBER', '1Móz 1:3', strong), strong
        os.remove(jt)
        _hiba_varhato(lambda: B.Jegyzek.betolt(g).idezet_megvan('MACULA_HEBER', '1Móz 1:3', 'G0071'), 'javítótáblája')
        # összetett Strong: a tagja elfogadott, a töredéke nem; a kereszthivatkozás csak egészben
        assert j.idezet_megvan('TAGNT', 'Mt 2:8', 'G1473') and j.idezet_megvan('TAGNT', 'Mt 2:8', 'G2532+G1473')
        assert not j.idezet_megvan('TAGNT', 'Mt 2:8', 'G147')
        assert j.idezet_megvan('KAROLI_MEK', 'Gen.1.1', 'Act.14.15')
        assert not j.idezet_megvan('KAROLI_MEK', 'Gen.1.1', 'Act.14.1')
        for hely in ('1Móz 1:1', '1Móz 1:2'):
            assert j.idezet_megvan('MACULA_HEBER', hely, 'abc'), hely
        assert not j.idezet_megvan('MACULA_HEBER', '1Móz 1:1;1Móz 1:2', 'abc')
        assert not j.idezet_megvan('MACULA_HEBER', '1Móz 1:1', 'GEN 1:1')
        assert j.idezet_megvan('TAHOT', '1Móz 1:1', 'H7225') and j.idezet_megvan('TAHOT', '1Móz 1:1', 'beginning')
        assert j.idezet_megvan('TAHOT', '1Móz 1:1', BRESIT)                  # szóoszlop: a sorok összefűzve
        # a jegyzék sem teheti tanúvá a kulcsoszlopot vagy a provenienciát
        jegyzek = os.path.join(g, *B.JEGYZEK_UT.split('/'))
        for rossz in ('=Igehely,Szótő', 'proveniencia,Szótő'):
            regi = _atir(jegyzek, 'Ragozott alak+,=Strong-szám,Szótő', rossz)
            _hiba_varhato(lambda: B.Jegyzek.betolt(g), 'nem idézhető oszlopot')
            with open(jegyzek, 'wb') as f:
                f.write(regi)
        # hiányzó megadott oszlop: Hiba, nem néma elutasítás
        _atir(os.path.join(g, 'konkordancia', 'TAHOT_kivonat.tsv'), 'Szótő', 'Szoto')
        elotte = pillanat(g)
        kod, ki = beolvaszt(g, [cs('beta', 'BETA')], '--ir')
        var(kod, ki, 2)
        assert 'nincs `Szótő` oszlop' in ki and pillanat(g) == elotte, ki


def test_t_ketszer_beadott_csere():
    """A kétszer beadott csere (`regi` az `uj` része) nem kettőzi a szöveget; a jogos ismétlés bemegy."""
    with ideiglenes_repo() as g:
        sor = [cs('beta', 'beta x')]
        var(*beolvaszt(g, sor, '--ir'))
        elotte = pillanat(g)
        kod, ki = beolvaszt(g, sor, '--ir')
        var(kod, ki, 2)
        assert 'már be van írva (l1-00001)' in ki and pillanat(g) == elotte, ki
        # ugyanaz a fájl másik láncnévvel sem megy be
        kod, ki = cli(g, 'beolvaszt', csere_fajl(g, sor), '--lanc', 'l2', '--ir')
        var(kod, ki, 2)
        assert 'már be van írva (l1-00001)' in ki and pillanat(g) == elotte, ki
        # az `alfa` kétszer áll a cellában: egy fájlban mindkettő javítható, külön beadásban csak környezettel
        ketto = [cs('alfa', 'alfa y', '1/2'), cs('alfa', 'alfa y', '2/2')]
        var(*beolvaszt(g, ketto, '--ir'))
        szoveg = lambda: cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu')
        assert szoveg().count('alfa y') == 2
        var(*beolvaszt(g, ketto[1:], '--ir'), vart=2)
        # egymásra épülő sorpár és a beírt–eredeti szöveg határára eső törlés: újra beadva megáll
        for par in ([cs('gamma', 'gamma p'), cs('gamma p', 'gamma p q')], [cs('delta epsilon', 'delta')]):
            var(*beolvaszt(g, par, '--ir'))
            elotte = pillanat(g)
            var(*beolvaszt(g, par, '--ir'), vart=2)
            assert pillanat(g) == elotte
        assert szoveg().count('gamma p q') == 1
        # visszavonás után ugyanaz a csere újra beadható
        var(*cli(g, 'visszavon', naplo_ut(g), 'l1-00001', '--indok', 'x', '--ir'))
        var(*beolvaszt(g, sor, '--ir'))
        assert cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu').count('beta x') == 1
        var(*cli(g, 'utomeres', naplo_ut(g)))


ALAKI_SZOVEG = "az ( Aeschylus ) és 'egy 'belso' szo' 5; E. A. Sophocles, Lexicon; Pindar 7> vege"


def _alaki_repo(g):
    """A mintarepó G0001 sz1 cellája az alaki próbaszöveggel, commitolva."""
    _atir(os.path.join(g, 'adat', 'forditasok.tsv'), cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu'),
          ALAKI_SZOVEG)
    _git(g, 'commit', '-qam', 'alaki')


def test_u_alaki_osztaly():
    """Tanú nélkül csak a zárt lista géppel újraszámolt cseréje megy be; a napló a szabályt soronként rögzíti."""
    with ideiglenes_repo() as g:
        _alaki_repo(g)
        eredeti = olvas(g, 'adat/forditasok.tsv')
        jo = [cs('( Aeschylus )', '(Aeschylus)', tanuk='ALAKI::zarojel_szokoz'),
              cs('Aeschylus', 'Aiszkhülosz', tanuk='ALAKI::nevalak'),
              cs("'egy 'belso' szo'", '„egy »belso« szo”', tanuk='ALAKI::idezojel')]
        var(*beolvaszt(g, jo, '--ir'))
        szoveg = lambda: cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu')
        assert szoveg() == 'az (Aiszkhülosz) és „egy »belso« szo” 5; E. A. Sophocles, Lexicon; Pindar 7> vege', szoveg()
        n = naplo_ut(g)
        assert [(s['fajta'], s['tanuk']) for s in B.Naplo.olvas(n).sorok] == [
            ('csere', 'ALAKI::' + x) for x in ('zarojel_szokoz', 'nevalak', 'idezojel')]
        kod, ki = cli(g, 'utomeres', n)
        var(kod, ki)
        assert 'alaki (tanú nélkül, szabályból): 3' in ki, ki
        # visszavonás: előbb a ráépülő sor
        for azon in ('l1-00002', 'l1-00003', 'l1-00001'):
            var(*cli(g, 'visszavon', n, azon, '--indok', 'x', '--ir'))
        assert olvas(g, 'adat/forditasok.tsv') == eredeti
        var(*cli(g, 'utomeres', n))


def test_u2_tartalmi_sor_az_alaki_osztalyban():
    """Tartalmi eltérést is hordozó, más helyű vagy hatókörön kívüli sor az alaki osztályon nem megy be."""
    T_ = 'adat/thayer_szakaszok.tsv'
    rossz = [
        (cs('Pindar 7', 'Pindarosz 8', tanuk='ALAKI::nevalak'), 'alaki_nem_szabaly'),          # a szám is változna
        (cs('Pindar 7', 'Pindarosz 7', tanuk='ALAKI::nevalak'), 'alaki_nem_szabaly'),          # nem a szabály szerkesztése
        (cs('Pindar', 'Hésziodosz', tanuk='ALAKI::nevalak'), 'alaki_nem_szabaly'),            # másik szerző
        (cs('Sophocles', 'Szophoklész', tanuk='ALAKI::nevalak'), 'alaki_nem_szabaly'),       # védett hely: modern szótár
        (cs("'egy 'belso' szo'", '„egy »belso« szó”', tanuk='ALAKI::idezojel'), 'alaki_nem_szabaly'),
        (cs("'egy 'belso' szo'", '„egy »belso« szo”', tanuk='ALAKI::nevalak'), 'alaki_nem_szabaly'),
        (cs('7>', '7', tanuk='ALAKI::zarojel_szokoz'), 'alaki_nem_szabaly'),                 # az árva „>” tartalmi
        (cs('7>', '7', tanuk='ALAKI::szetesett_jel'), 'alaki_ismeretlen'),
        (cs('Pindar', 'Pindarosz', tanuk='ALAKI::'), 'alaki_ismeretlen'),
        (cs('Pindar', 'Pindarosz', tanuk='ALAKI::nevalak ;; ' + JO_TANU), 'alaki_ismeretlen'),
        (cs('Pindar', 'Pindarosz', tanuk=JO_TANU + ' ;; ALAKI::nevalak'), 'alak_hibas'),
        (cs('second', 'SECOND', tabla=T_, k='strong=G0001|sorszam=2', mezo='szoveg', tanuk='ALAKI::nevalak'),
         'alaki_hatokor')]
    with ideiglenes_repo() as g:
        _alaki_repo(g)
        elotte = pillanat(g)
        for r, okkod in rossz:
            kod, ki = beolvaszt(g, [r], '--ir')
            var(kod, ki, 1)
            assert '%s=1' % okkod in ki and pillanat(g) == elotte, (r['regi'], r['tanuk'], ki)
        # a naplóba kézzel írt tartalmi sor alaki jelzéssel: a visszajátszás és az utómérés is elbukik
        var(*beolvaszt(g, [cs('Pindar', 'Pindarosz', tanuk='ALAKI::nevalak')], '--ir'))
        n = naplo_ut(g)
        _atir(n, 'Pindarosz', 'Hésziodosz')
        _atir(os.path.join(g, 'adat', 'forditasok.tsv'), 'Pindarosz', 'Hésziodosz')
        for parancs in ('visszajatszas', 'utomeres'):
            kod, ki = cli(g, parancs, n)
            assert kod == 1 and 'nem az `nevalak` alaki szabály eredménye' in ki, (parancs, ki)
        # a --terv mód is elutasítja
        mappa = os.path.join(os.path.dirname(g), 'terv')
        os.makedirs(mappa)
        csere_fajl(g, [dict(cs('5;', '6;', tanuk='ALAKI::nevalak'), dontes='csere', csoport='x')],
                   os.path.join('terv', 't.tsv'), TERV_OSZLOPOK)
        jo, ki = terv_ellenoriz(mappa, g)
        assert not jo and 'alaki_nem_szabaly' in '\n'.join(ki), ki


def test_u4_ketseges_hely_nem_alaki():
    """A modern szerző, a műcím és az átírásjel nem alaki; az ismert valódi helyek szövegével."""
    for t in ('(prof. Sophocles a ἡμέρα szótól függő)', 'l. Sophocles, mint fent, § 88', 'Nagelsbach, Homer. Theol.',
              'Crosby, Lex. to Xenophon, an.', 'Bonitz, Index to Aristotle, 544. o.', 'Sophocles-tól kezdve',
              'Pindar-tól kezdve'):
        assert not A.szerkesztesek('nevalak', t), t
    assert not A.szerkesztesek('idezojel', "az 'ayin \u05e2 szigmává ς' cseréjével")
    assert A.szerkesztesek('nevalak', 'Xenophon, an.') and A.szerkesztesek('idezojel', "az 'ayin' szó")


def test_u5_alaki_es_tartalmi_egy_cellaban():
    """Azonos alaki csere később is beadható; tartalmi sor nem húzható ki a ráépült alaki sor alól."""
    with ideiglenes_repo() as g:
        _atir(os.path.join(g, 'adat', 'forditasok.tsv'),
              cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu'), 'Pindar, Lexicon, o. 5; Strabo es Strabo')
        _git(g, 'commit', '-qam', 'alaki')
        n, nev = naplo_ut(g), 'ALAKI::nevalak'
        szoveg = lambda: cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu')
        var(*beolvaszt(g, [cs('Strabo', 'Sztrabón', '1/2', tanuk=nev)], '--ir'))
        var(*beolvaszt(g, [cs('Strabo', 'Sztrabón', '1/1', tanuk=nev)], '--ir'))
        assert szoveg().endswith('Sztrabón es Sztrabón')
        # ugyanaz harmadszor: a szabály már nem ad szerkesztést
        elotte = pillanat(g)
        var(*beolvaszt(g, [cs('Strabo', 'Sztrabón', '1/1', tanuk=nev)], '--ir'), vart=2)
        assert pillanat(g) == elotte
        # a „Pindar, Lexicon” védett; a tanús csere után alaki, de a tanús sor addig nem vonható vissza
        var(*beolvaszt(g, [cs('Pindar', 'Pindarosz', tanuk=nev)], '--ir'), vart=1)
        var(*beolvaszt(g, [cs('Lexicon', 'Ajax'), cs('Pindar', 'Pindarosz', tanuk=nev)], '--ir'))
        kod, ki = cli(g, 'visszavon', n, 'l1-00003', '--indok', 'x', '--ir')
        var(kod, ki, 2)
        assert 'előbb vond vissza: l1-00004' in ki, ki
        for azon in ('l1-00004', 'l1-00003', 'l1-00001'):
            var(*cli(g, 'visszavon', n, azon, '--indok', 'x', '--ir'))
        assert szoveg() == 'Pindar, Lexicon, o. 5; Strabo es Sztrabón', szoveg()
        var(*cli(g, 'utomeres', n))
    # hatókörön kívüli (BDB) alaki naplósor: már a visszajátszás is elbukik, a Thayer-sor ugyanígy átmegy
    tabla = '\n'.join([_sor('szotar', 'strong', 'jelentes_szam', 'mezo', 'forditas_hu'),
                       _sor('BDB', 'G0001', 'sz1', 'forditas_hu', 'Pindar x'),
                       _sor('Thayer', 'G0001', 'sz1', 'forditas_hu', 'Pindar x'), '']).encode()
    for szotar in ('Thayer', 'BDB'):
        sor = dict(cs('Pindar', 'Pindarosz', k=kulcs('G0001', 'sz1', szotar), tanuk=nev), azon='l-00001', lanc='l',
                   fajta='csere', pozicio='0', vonatkozik='')
        allapot = B.Allapot(B.Tablak('.', {B.FORDITASOK: tabla}.__getitem__))
        if szotar == 'Thayer':
            B.visszajatssz(allapot, [sor])
        else:
            _hiba_varhato(lambda: B.visszajatssz(allapot, [sor]), 'alaki szabály eredménye')


def test_u3_szabalyok_a_lapgennel_egyeznek():
    """A teljes Thayer-adaton a szabályok ugyanazt adják, mint a lapgen normalizálója; betűt és számot csak a névalak
    cserél."""
    ut = os.path.join(GYOKER, 'eszkozok')
    if ut not in sys.path:
        sys.path.insert(0, ut)
    from lapgen.bemenet import thayer_normalizalo as tn
    f = B.Tablak(GYOKER).tabla(B.FORDITASOK)
    db = collections.Counter()
    for i in f.adat_sorok():
        if f.cella(i, 'szotar') != 'Thayer' or f.cella(i, 'mezo') != 'forditas_hu':
            continue
        t = f.cella(i, 'forditas_hu')
        for nev, lapgen in (('nevalak', tn.nevalak), ('idezojel', tn.idezojel),
                            ('zarojel_szokoz', lambda x: tn._ZAROJEL_SZOKOZ_RX.sub(r'(\1)', x))):
            uj, kell = t, lapgen(t)
            for s, e, x in reversed(A.szerkesztesek(nev, t)):
                uj = uj[:s] + x + uj[e:]
                db[nev] += 1
            if uj != kell:                      # csak a név szerint kizárt, kétséges helyeken
                kizart = re.search(r'Sophocles|Homer| to (?:Xenophon|Aristotle)', t) if nev == 'nevalak' else \
                    A._HEBER.search(t) if nev == 'idezojel' else None
                assert kizart, (nev, i)
                db['kizart ' + nev] += 1
            if nev != 'nevalak':
                assert [c for c in uj if c.isalnum()] == [c for c in t if c.isalnum()], (nev, i)
    assert db['nevalak'] > 600 and db['idezojel'] > 800 and db['zarojel_szokoz'], db
    # az elavult és a `teljes` sorok is benne vannak (a próba 53 helye csak az élő szakaszoké)
    assert db['kizart nevalak'] == 54 and db['kizart idezojel'] == 2, db


def test_n_mappa_ut():
    with ideiglenes_repo() as g:
        # BDB-szócikk alakú tartalom: a szótárszűrő átengedné, csak az út ellenőrzése állíthatja meg
        titkos = '[{"parent_lexicon": "BDB Dictionary", "headword": "titkos szoveg"}]'
        for nev in ('a..json', '.x.json', 'a b.json'):
            _ir(g, 'sefaria/' + nev, [titkos])
        _ir(g, 'kivul.json', [titkos])
        regi = os.environ.get('PARDES_TANU_BDB')
        os.environ['PARDES_TANU_BDB'] = os.path.join(g, 'sefaria')
        valodi = os.path.realpath
        try:
            j = B.Jegyzek.betolt(g)
            assert j.idezet_megvan('SEFARIA_BDB', 'a.json', 'to sharpen')
            # más szótár szócikke és a metaadat (hivatkozáslista, szótárnév) nem a BDB tanúsága
            for idezet in ('Klein szava', 'Genesis 4:22', 'BDB Dictionary'):
                assert not j.idezet_megvan('SEFARIA_BDB', 'a.json', idezet), idezet
            meghajto = os.path.splitdrive(g)[0] or 'C:'
            for hely in ('a..json', '.x.json', 'a b.json', '../kivul.json', meghajto + 'a.json', 'sefaria'):
                assert not j.idezet_megvan('SEFARIA_BDB', hely, 'titkos') and \
                    not j.idezet_megvan('SEFARIA_BDB', hely, 'to sharpen'), hely
            # a mappán kívülre mutató (pl. szimbolikus) fájl: a feloldott út dönt
            kivul = os.path.join(g, 'kivul.json')
            os.path.realpath = lambda p, *a, **k: valodi(kivul) if p.endswith('a.json') else valodi(p, *a, **k)
            assert not j.idezet_megvan('SEFARIA_BDB', 'a.json', 'titkos')
        finally:
            os.path.realpath = valodi
            if regi is None:
                os.environ.pop('PARDES_TANU_BDB', None)
            else:
                os.environ['PARDES_TANU_BDB'] = regi


def test_o_visszavonas_hash_ket_sorrend():
    """A fordítás a javított szövegre készült: A után a hash magától egyezik, B származtatott sort ad."""
    for sorrend in (('l1-00002', 'l1-00001'), ('l1-00001', 'l1-00002')):
        with ideiglenes_repo() as g:
            _atir(os.path.join(g, 'adat', 'forditasok.tsv'), _h('', 'first section'), _h('', 'FIRST section'))
            _git(g, 'commit', '-qam', 'javitott szovegre forditva')
            eredeti = pillanat(g)
            k = 'strong=G0001|sorszam=1'
            sorok = [cs('first', 'FIRST', tabla='adat/thayer_szakaszok.tsv', k=k, mezo='szoveg'),
                     cs('section', 'SECTION', tabla='adat/thayer_szakaszok.tsv', k=k, mezo='szoveg')]
            var(*beolvaszt(g, sorok, '--ir'))
            n = naplo_ut(g)
            assert [s['fajta'] for s in B.Naplo.olvas(n).sorok] == ['csere', 'csere', 'szarmaztatott']
            azonok = {'l1-00001': 'l1-00001', 'l1-00002': 'l1-00002'}
            for azon in sorrend:
                var(*cli(g, 'visszavon', n, azonok[azon], '--indok', 'x', '--ir'))
                var(*cli(g, 'utomeres', n))
            utana = pillanat(g)
            for rel in ('adat/forditasok.tsv', 'adat/thayer_szakaszok.tsv'):
                ut = os.path.join(*rel.split('/'))
                assert utana[ut] == eredeti[ut], (sorrend, rel)


def test_o2_elso_csere_visszavonasa():
    """Az eredeti szövegről készült fordítás: két csere után az elsőt visszavonva a hash a mai szakaszra mutat."""
    with ideiglenes_repo() as g:
        k = 'strong=G0001|sorszam=1'
        sorok = [cs('first', 'FIRST', tabla='adat/thayer_szakaszok.tsv', k=k, mezo='szoveg'),
                 cs('section', 'SECTION', tabla='adat/thayer_szakaszok.tsv', k=k, mezo='szoveg')]
        var(*beolvaszt(g, sorok, '--ir'))
        var(*cli(g, 'visszavon', naplo_ut(g), 'l1-00001', '--indok', 'x', '--ir'))
        assert cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forras_hash') == _h('', 'first SECTION')
        var(*cli(g, 'utomeres', naplo_ut(g)))


def test_p_hash_fuzz():
    """Rögzített magú véletlen cserék és visszavonások: a hash mindig az élő cserékből adódik, mind visszavonva az
    eredeti bájtok állnak a fordítástáblában is, és a napló visszajátszható."""
    rnd = random.Random(20261222)
    T_, F_ = 'adat/thayer_szakaszok.tsv', B.FORDITASOK
    m = collections.Counter()

    def veletlen(minimum=0, maximum=2):
        return ''.join(rnd.choice('ab') for _ in range(rnd.randint(minimum, maximum)))

    def invarians(a):
        f = a.tablak.tabla(F_)
        for (lanc, tabla, i), t in a.tortenet.items():
            lancolat = a.elo_lancolat(lanc, tabla, i)
            sz = a.tablak.tabla(tabla)
            mai, eredeti = _h(sz.cella(i, 'jel'), sz.cella(i, 'szoveg')), _h(t['alap']['jel'], t['alap']['szoveg'])
            for j, h in t['hash'].items():
                # független orákulum: az eredeti szövegről készült fordítás hash-e mindig a mai szakaszé
                if h == eredeti:
                    assert f.cella(j, 'forras_hash') == mai, (lanc, i, j)
                    m['orakulum'] += 1
                for elotte, utana in lancolat:
                    if h == elotte:
                        h = utana
                assert f.cella(j, 'forras_hash') == h, (lanc, i, j)

    for kor in range(1500):
        szakaszok = {sz: (rnd.choice(['', 'a']), veletlen(1, 3)) for sz in '12'}
        t_sorok = [_sor('strong', 'sorszam', 'utvonal', 'jel', 'szoveg')] + \
            [_sor('G0001', sz, 'fej', j, s) for sz, (j, s) in szakaszok.items()]
        f_sorok = [_sor('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo', 'forras_hash')]
        for sz, (j, s) in szakaszok.items():
            for entry in ('G1', 'G01'):
                h0 = rnd.choice([_h(j, s), _h(rnd.choice(['', 'a']), veletlen(1, 3)), 'x'])
                f_sorok.append(_sor('Thayer', 'G0001', entry, 'sz' + sz, 'forditas_hu', h0))
        alap = {T_: ('\n'.join(t_sorok) + '\n').encode(), F_: ('\n'.join(f_sorok) + '\n').encode()}
        allapot = B.Allapot(B.Tablak('.', alap.__getitem__))
        sorok = []

        def elok():
            return [s for s in sorok if s['fajta'] == 'csere' and s['azon'] not in allapot.visszavont]

        def vissza_egyet(x):
            try:
                uj = B.visszavonas_sorok(allapot, x, len(sorok) + 1, 'fuzz')
            except B.Hiba:
                return False
            sorok.extend(uj)
            m['visszavonas'] += 1
            m['visszavonas_szarmaztatott'] += len(uj) - 1
            invarians(allapot)
            return True

        for _lepes in range(rnd.randint(2, 8)):
            if elok() and rnd.random() < 0.35:
                vissza_egyet(rnd.choice(elok()))
                continue
            sz, mezo = rnd.choice('12'), rnd.choice(['jel', 'szoveg', 'szoveg'])
            t = allapot.tablak.tabla(T_)
            k = 'strong=G0001|sorszam=%s' % sz
            szoveg = t.cella(t.keres(k), mezo)
            if not szoveg:
                continue
            p = rnd.randrange(len(szoveg))
            regi = szoveg[p:p + rnd.randint(1, 2)]
            uj = veletlen()
            if regi == uj:
                continue
            pozik = B.elofordulasok(szoveg, regi)
            r = cs(regi, uj, elof='%d/%d' % (pozik.index(p) + 1, len(pozik)), tabla=T_, k=k, mezo=mezo)
            if allapot.sajat_eredmenyen(allapot.cellakulcs(r), p, r):     # kétszer beadott csere: a motor elutasítja
                m['ismetelt'] += 1
                continue
            uj_sorok, _e = B.cserek_alkalmazasa(allapot, [r], 'f', len(sorok) + 1, kapu=False)
            sorok.extend(uj_sorok)
            m['csere'] += 1
            invarians(allapot)
        while elok():
            assert any(vissza_egyet(x) for x in rnd.sample(elok(), len(elok()))), 'elakadt a visszavonás'
        for rel in (T_, F_):
            assert allapot.tablak.tabla(rel).bajtok() == alap[rel], (kor, rel, sorok)
        ujra = B.visszajatssz(B.Allapot(B.Tablak('.', alap.__getitem__)), sorok)
        for rel in (T_, F_):
            assert ujra.tablak.tabla(rel).bajtok() == alap[rel], (kor, rel)
    assert m['visszavonas_szarmaztatott'] > 200 and m['visszavonas'] > 1000 and m['orakulum'] > 1000, m
    assert m['csere'] > 3000 and m['ismetelt'] < m['csere'] / 10, m


def test_q_alap_es_hatokor():
    with ideiglenes_repo() as g:
        tabla = os.path.join(g, 'adat', 'forditasok.tsv')
        _git(g, 'checkout', '-q', '-b', 'mas')
        _atir(tabla, 'masik szoveg', 'rejtett modositas')
        _git(g, 'commit', '-qam', 'mas ag')
        mas = _git(g, 'rev-parse', 'HEAD')
        _git(g, 'checkout', '-q', 'main')
        regi = _atir(tabla, 'masik szoveg', 'rejtett modositas')
        elotte = pillanat(g)
        kod, ki = beolvaszt(g, [cs('beta', 'BETA')], '--alap', 'mas', '--ir')
        var(kod, ki, 2)
        assert 'nem őse' in ki and pillanat(g) == elotte, ki
        with open(tabla, 'wb') as f:
            f.write(regi)
        # szakasz-csere származtatott sor nélkül: a fordítástábla akkor is összevetendő
        r = cs('stale', 'STALE', tabla='adat/thayer_szakaszok.tsv', k='strong=G0002|sorszam=1', mezo='szoveg')
        kod, ki = beolvaszt(g, [r], '--ir')
        var(kod, ki)
        assert 'FIGYELEM' in ki, ki
        n = naplo_ut(g)
        for parancs in ('utomeres', 'visszajatszas'):
            kod, ki = cli(g, parancs, n)
            var(kod, ki)
            assert 'összevetett táblák: adat/forditasok.tsv, adat/thayer_szakaszok.tsv' in ki, ki
        jo = _atir(tabla, 'masik szoveg', 'kezzel atirt')
        var(*cli(g, 'utomeres', n), vart=1)
        var(*cli(g, 'visszajatszas', n), vart=1)
        var(*cli(g, 'visszavon', n, 'l1-00001', '--indok', 'x', '--ir'), vart=2)
        with open(tabla, 'wb') as f:
            f.write(jo)
        # idegen alapú napló: utómérés, visszajátszás, visszavonás és hozzáfűzés is elutasítja
        _atir(n, B.Naplo.olvas(n).alap, mas)
        elotte = pillanat(g)
        for parancs, args, vart in (('utomeres', (), 1), ('visszajatszas', (), 1),
                                    ('visszavon', ('l1-00001', '--indok', 'x', '--ir'), 2)):
            kod, ki = cli(g, parancs, n, *args)
            var(kod, ki, vart)
            assert 'nem őse' in ki, ki
        kod, ki = beolvaszt(g, [cs('beta', 'BETA')], '--ir')
        var(kod, ki, 2)
        assert 'nem őse' in ki and pillanat(g) == elotte, ki


def test_r_visszavont_csere_az_utomeresben():
    for visszavon, vart in ((True, 0), (False, 1)):
        with ideiglenes_repo() as g:
            n = naplo_ut(g)
            var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
            if visszavon:
                var(*cli(g, 'visszavon', n, 'l1-00001', '--indok', 'x', '--ir'))
            _atir(os.path.join(g, 'konkordancia', 'Karoli_1908.tsv'), 'Kezdetben', 'Kezdetkor')   # a tanú változik
            kod, ki = cli(g, 'utomeres', n)
            var(kod, ki, vart)
            assert ('ebből visszavont: %d' % visszavon) in ki, ki


def test_s_naplo_vedelem():
    with ideiglenes_repo() as g:
        n = naplo_ut(g)
        r = cs('second', 'SECOND', tabla='adat/thayer_szakaszok.tsv', k='strong=G0001|sorszam=2', mezo='szoveg')
        var(*beolvaszt(g, [r], '--ir'))
        # a származtatott sor a visszajátszáskor pontosan egyezzen
        jo = _atir(n, _h('1.', 'SECOND section'), 'f' * 40)
        kod, ki = cli(g, 'visszajatszas', n)
        var(kod, ki, 1)
        assert 'származtatott' in ki, ki
        with open(n, 'wb') as f:
            f.write(jo)
        # folyamatos sorszám
        jo = _atir(n, '\nl1-00001\t', '\nl1-00007\t')
        kod, ki = cli(g, 'visszajatszas', n)
        var(kod, ki, 1)
        assert 'naplósor hibás' in ki, ki
        with open(n, 'wb') as f:
            f.write(jo)
        # a napló csak bővülhet: a régi rész (akár csak egy megjegyzéssor) sem változhat
        e = B.beolvaszt_keszit(g, csere_fajl(g, [cs('beta', 'BETA')]), 'l1')
        uj = e.uj_naplo.bajtok.replace(b'\n', b'\n# betoldott sor\n', 1)
        e.uj_naplo = B.Naplo.ertelmez(uj, 'x')
        e.fajlok[os.path.abspath(n)] = (e.fajlok[os.path.abspath(n)][0], uj)
        elotte = pillanat(g)
        _hiba_varhato(lambda: B.iras(e), 'csak bővülhet')
        assert pillanat(g) == elotte
        # közben megváltozott fájl: a másik író módosítása megmarad
        e = B.beolvaszt_keszit(g, csere_fajl(g, [cs('beta', 'BETA')]), 'l1')
        _atir(os.path.join(g, 'adat', 'forditasok.tsv'), 'bdb magyar', 'kozben mas')
        elotte = pillanat(g)
        _hiba_varhato(lambda: B.iras(e), 'közben megváltozott')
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
