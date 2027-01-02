#!/usr/bin/env python
"""A közös beolvasztó ellenőrzője (F241-KI23.1).

  python eszkozok/beolvaszto/teszt_beolvaszto.py                   minden teszt
  python eszkozok/beolvaszto/teszt_beolvaszto.py TESZTNEV [...]    csak a megnevezettek (párhuzamos futtatáshoz)
  python eszkozok/beolvaszto/teszt_beolvaszto.py --terv MAPPA      a mappa csere-terveinek ellenőrzése (KI23.10)

A tesztek ideiglenes git-repóban, kis táblákkal, a valódi motorral és CLI-vel futnak; a repót nem írják.
`--terv`: a mappa `*.tsv` fájljai a csere-oszlopok + `dontes` (csere / elvetve / nyitott) és `csoport`. A `csere`
sorok átmennek a tanúkapun és a mai adatra illeszkednek (szárazon, fájlnév- és sorrendben egymásra épülve); a
`nyitott` és `elvetve` sornak van `indok`-a, a `nyitott` `tanuk` mezője legalább egy megnézett tanút nevez meg.
Elhagyható záró oszlop a `cella_hash` (ennek híján a `proveniencia` `cella_sha1=` értéke): ha a fájl bármely sora
hordoz hash-t, mindegyiknek kell, és a mappa előtti cellára kell illenie.
"""
import collections
import contextlib
import glob
import hashlib
import io
import json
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
import atemelt as M  # noqa: E402
import atemelt_thayer as T  # noqa: E402
import beolvaszt as B  # noqa: E402

GYOKER = B.GYOKER
CLI = os.path.join(ITT, 'beolvaszt.py')
TERV_OSZLOPOK = B.CSERE_OSZLOPOK + ('dontes', 'csoport')
BRESIT = '\u05d1\u05b0\u05bc\u05e8\u05b5\u05d0\u05e9\u05c1\u05b4\u0596\u05d9\u05ea'     # 1Móz 1:1 első szava
JO_TANU = 'TAHOT::1Móz 1:1::igazol::%s ;; KAROLI::1Móz 1:1::igazol::Kezdetben teremté' % BRESIT


# ---------------------------------------------------------------------------
# A --terv mód
# ---------------------------------------------------------------------------
def _elavult_itelet(elotte, r, h):
    """A `--terv` mód elavulás-őre a mappa feldolgozása előtti táblákhoz mérve: a hiba leírása vagy None."""
    if not h:
        return 'üres `cella_hash` (hash-t hordozó fájlban minden sorban kell)'
    B.tabla_csalad(r['tabla'], r['kulcs'])
    t = elotte.tabla(r['tabla'])
    talalat = t.keres_mind(B.kulcs_bont(r['kulcs']))
    if len(talalat) == 1 and B.cella_hash(t.cella(talalat[0], r['mezo'])) == h:
        return None
    return 'elavult ítélet, újraolvasandó: %s %s %s' % (r['tabla'], r['kulcs'], r['mezo'])


def terv_ellenoriz(mappa, gyoker=GYOKER):
    """(rendben-e, a kimenet sorai)."""
    fajlok = sorted(glob.glob(os.path.join(glob.escape(mappa), '*.tsv')))
    if not fajlok:
        return False, ['BUKÁS: nincs *.tsv a mappában: %s' % mappa]
    jegyzek = B.Jegyzek.betolt(gyoker)
    allapot, elotte = B.Allapot(B.Tablak(gyoker)), B.Tablak(gyoker)     # `elotte`: a mappa előtti állapot
    hibak, csoportok, ossz = [], collections.defaultdict(collections.Counter), 0
    figyelmeztetes, terv_cserek = [], []
    for ut in fajlok:
        nev = os.path.basename(ut)
        try:
            sorok = B.tsv_sorok(B.fajl_bajtok(ut), TERV_OSZLOPOK, nev, zaro=('regi_proba', 'cella_hash'))
        except B.Hiba as e:
            hibak.append(str(e))
            continue
        hashek = []
        for r in sorok:
            try:
                hashek.append(B.sor_hash(r))
            except B.Hiba as e:
                hibak.append('%s %d. sor: %s' % (nev, r['_sor'], e))
                hashek.append(None)
        kotelezo = any('cella_hash' in r for r in sorok) or any(h != '' for h in hashek)
        if sorok and not kotelezo:
            figyelmeztetes.append('figyelmeztetés: %s: nincs cella-hash, az elavulás nem ellenőrizhető' % nev)
        for r, h in zip(sorok, hashek):
            ossz += 1
            hely = '%s %d. sor' % (nev, r['_sor'])
            dontes = r['dontes']
            csoportok[r['csoport']][dontes] += 1
            if dontes == 'csere':
                terv_cserek.append(dict(r, _fajl=nev))
            if h is None:
                continue
            if kotelezo:
                try:
                    baj = _elavult_itelet(elotte, r, h)
                except B.Hiba as e:
                    baj = str(e)
                if baj:
                    hibak.append('%s: %s' % (hely, baj))
                    continue
            if dontes == 'csere':
                try:
                    B.csere_ellenoriz(r, nev)
                    jo, ok = B.tanu_itelet(r, jegyzek, gyoker)
                    if not jo:
                        hibak.append('%s: tanúkapu: %s' % (hely, ok))
                        continue
                    _uj, elut = B.cserek_alkalmazasa(allapot, [r], 'terv', ossz, jegyzek, nev=nev, elavulas=False)
                    hibak += ['%s: tanúkapu: %s' % (hely, ok) for _r, ok in elut]
                except B.Hiba as e:
                    hibak.append('%s: %s' % (hely, e))
            elif dontes in ('elvetve', 'nyitott'):
                if not r['indok'].strip():
                    hibak.append('%s: üres `indok`' % hely)
                if dontes == 'nyitott':
                    tetelek = B.tanu_bont(r['tanuk'])
                    if not tetelek or any(jegyzek.tetel_tanuja(t[0])[0] is None for t in tetelek):
                        hibak.append('%s: a `nyitott` sor `tanuk` mezője nem nevez meg megnézett tanút' % hely)
            else:
                hibak.append('%s: ismeretlen `dontes`: %r' % (hely, dontes))
    if not ossz:
        hibak.append('0 sor a mappában')
    try:
        B.kulcs_erintkezes(elotte, terv_cserek)         # a teljes mappára, fájlhatáron át is
    except B.Hiba as e:
        hibak.append(str(e))
    ki = ['csoport %s: %s' % (cs or '(üres)', ', '.join('%s=%d' % x for x in sorted(c.items())))
          for cs, c in sorted(csoportok.items())]
    ki += figyelmeztetes + ['HIBA ' + h for h in hibak[:100]]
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
    with open(os.path.join(gyoker, '.git', 'info', 'exclude'), 'a', encoding='utf-8') as f:
        f.write('/%s\n/%s\n' % (REGI_LISTA, B.REGI_LISTAK_UT))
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


def cli(gyoker, parancs, *args, env=None, folyamat=False, regi_lista=True):
    """(kilépési kód, kimenet): a CLI `main`-je folyamaton belül; `folyamat=True`: valódi alfolyamatként."""
    argv = [parancs, '--gyoker', gyoker] + list(args)
    if parancs == 'beolvaszt' and regi_lista:       # a teszt által kézzel átírt fájl (pl. az elutasítottaké) sorai is
        try:
            _regi_listara(gyoker, B.tsv_sorok(B.fajl_bajtok(args[0]) or b'', B.CSERE_OSZLOPOK, '', zaro=B.CSERE_ZARO))
        except B.Hiba:
            pass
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


REGI_PROV = 'scope=teszt | forras=teszt | ts=2026-12-22'       # az ilyen sor régi listán áll (`_regi_listara`)
ZART_EREDETI = B.ZART_REGI_LISTAK
REGI_LISTA = 'regi_teszt.tsv'            # a tesztrepó gitje nem követi (`repo_epit`)


def _regi_listara(gyoker, sorok):
    """A tesztrepó zárt régi listájára veszi a `REGI_PROV` sorokat: ezekhez a kapu nem kér `regi_proba` mezőt."""
    uj = [_sor(*[r[o] for o in B.REGI_AZONOSSAG] + ['csere']) for r in sorok
          if r.get('proveniencia', '').startswith(REGI_PROV) and 'regi_proba' not in r]
    if uj:
        meglevo = (olvas(gyoker, REGI_LISTA) or b'').decode('utf-8').split('\n')[1:-1]
        ut = _ir(gyoker, REGI_LISTA, [_sor(*B.REGI_AZONOSSAG + ('dontes',))] + list(dict.fromkeys(meglevo + uj)))
        sha = hashlib.sha1(B.fajl_bajtok(ut)).hexdigest()
        _ir(gyoker, B.REGI_LISTAK_UT, [_sor('fajl', 'sha1', 'megjegyzes'), _sor(REGI_LISTA, sha, 'teszt')])
        B.ZART_REGI_LISTAK |= {(REGI_LISTA, sha)}               # csak a tesztfolyamatban; a valódi lista: ZART_EREDETI


def cs(regi, uj, elof='1/1', tanuk=JO_TANU, tabla='adat/forditasok.tsv', k=None, mezo='forditas_hu', **tobbi):
    return dict(tabla=tabla, kulcs=k or kulcs('G0001', 'sz1'), mezo=mezo, elofordulas=elof, regi=regi, uj=uj,
                ok='teszt', tanuk=tanuk, indok='teszt', **dict(dict(proveniencia=REGI_PROV), **tobbi))


def csere_fajl(gyoker, sorok, nev='csere.tsv', oszlopok=B.CSERE_OSZLOPOK):
    _regi_listara(gyoker, sorok)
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
    """Minden fájl tartalma a .git és a tesztek régi listája nélkül."""
    ki = {}
    for gy, mappak, fajlok in os.walk(gyoker):
        if '.git' in mappak:
            mappak.remove('.git')
        for f in fajlok:
            if f in (os.path.basename(REGI_LISTA), os.path.basename(B.REGI_LISTAK_UT)):
                continue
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
        # valódi folyamatban a tesztek régi listája nem él: a sor próbával megy
        ut = csere_fajl(g, [cs('beta', 'BETA', regi_proba='hibas::G0001 sz1::nem_keresheto: magyar szöveg')],
                        oszlopok=B.CSERE_OSZLOPOK + ('regi_proba',))
        kod, ki = cli(g, 'beolvaszt', ut, '--lanc', 'l1', folyamat=True, regi_lista=False)
        var(kod, ki)
        assert pillanat(g) == elotte, 'a próba írt'
        kod, ki = cli(g, 'beolvaszt', ut, '--lanc', 'l1', '--ir', folyamat=True, regi_lista=False)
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


LEKERULT_UT = 'naplok/BEOLVASZTAS/bdb_pr/listak/tilto_lekerult.tsv'
ENGEDELY_UT = 'naplok/BEOLVASZTAS/bdb_pr/engedelyezett_torlesek.tsv'


def _lekerult_sorok(rel):
    with open(os.path.join(GYOKER, *rel.split('/')), encoding='utf-8-sig') as f:
        sorok = [x.rstrip('\r\n') for x in f if x.strip() and not x.startswith('#')]
    fej = sorok[0].split('\t')
    return [dict(zip(fej, x.split('\t'))) for x in sorok[1:]]


NYITOTT_UT = 'naplok/BEOLVASZTAS/bdb_pr/nyitott_cserek.tsv'

# zárt listák (DT-F241kibdbe): (strong, nyelv, kulcsbeli szakasz, tiltott_regi, tiltott_uj)
LEKERULT_EGYTANUS = frozenset({
    ('H4480', 'angol', '8', '2Sam', 'Psa'),
    ('H4480', 'angol', '14', 'Job', 'Psa'),
    ('H4480', 'magyar', 'sz36', '1Kir', '5Móz'),
    ('H5542', 'angol', '2', 'Hab 80:8', 'Psa 80:8'),
    ('H9009', 'angol', '15', '1Ki', 'Psa'),
})
LEKERULT_NEM_IGAZOLT_JEL = frozenset({
    ('H6307', 'angol', '3', 'Arabic', 'Arabic […]'),
    ('H7479', 'angol', '2', 'Arabic', 'Arabic […]'),
    ('H7507', 'angol', '2', 'Arabic', 'Arabic […]'),
    ('H7559', 'angol', '4', 'Syriac', 'Syriac […]'),
})


def _lekerult_azon(r):
    k = dict(x.partition('=')[::2] for x in r['kulcs'].split('|'))
    szakasz = k.get('sorszam') or k.get('jelentes_szam')
    return r['strong'], r['nyelv'], szakasz, r['tiltott_regi'], r['tiltott_uj']


def _lekerult_zart_bajok(sorok):
    """A zárt listák minden eleme pontosan egyszer áll a névsorban."""
    db = collections.Counter(_lekerult_azon(r) for r in sorok)
    return ['%s: a zárt listás sor %d-szor szerepel, nem egyszer' % (e, db[e])
            for e in sorted(LEKERULT_EGYTANUS | LEKERULT_NEM_IGAZOLT_JEL) if db[e] != 1]


def _lekerult_bajok(sorok, engedelyek, jegyzek, sefaria_van, nyitott):
    """A tiltólistáról lekerült sor vagy pontosan egy, azonos kulcsú engedélysorral, vagy két megnevezett tanúval
    (SEFARIA_BDB és TAHOT, `igazol`, az idézet a tanúfájlban megtalálható) mehet át. Két zárt, név szerinti út még:
    egytanús sor (`LEKERULT_EGYTANUS`), illetve nem igazolt jel nyitott tétellel (`LEKERULT_NEM_IGAZOLT_JEL`).
    Visszaadja a hibás sorok leírását."""
    def megvan(t, nev):
        return t[0] == nev and t[2] == 'igazol' and \
            (nev == 'SEFARIA_BDB' and not sefaria_van or jegyzek.idezet_megvan(t[0], t[1], t[3]))

    bajok = []
    for r in sorok:
        nev = '%s %s → %s' % (r['strong'], r['tiltott_regi'], r['tiltott_uj'])
        if 'strong=%s|' % r['strong'] not in r['kulcs'] + '|':
            bajok.append(nev + ': a `kulcs` nem a Strong-számé')
        elif r['engedelysor'] != '-':
            jel = r['engedelysor'].split(': ', 1)[-1]
            db = sum((e['tabla'], e['kulcs'], e['mezo']) == (r['tabla'], r['kulcs'], r['mezo'])
                     and '%s → %s (%s)' % (e['regi'], e['uj'], e['fajta']) == jel for e in engedelyek)
            if db != 1:
                bajok.append(nev + ': az azonos kulcsú engedélysorok száma %d, nem 1' % db)
        elif _lekerult_azon(r) in LEKERULT_EGYTANUS:
            # a H5542 versében nincs ott a szó (a szócikk a görög szövegre hivatkozik): a tanú a Sefaria
            tanu = 'SEFARIA_BDB' if r['strong'] == 'H5542' else 'TAHOT'
            tanuk = B.tanu_bont(r['ok'].partition('egytanus: ')[2]) or []
            if len(tanuk) != 1 or not megvan(tanuk[0], tanu):
                bajok.append(nev + ': nem pontosan egy megtalálható %s tanú áll az „egytanus: ” után' % tanu)
        elif _lekerult_azon(r) in LEKERULT_NEM_IGAZOLT_JEL:
            strong, nyelv, szakasz = _lekerult_azon(r)[:3]
            db = sum((n['nyelv'], n['strong'], n['szakasz'], n['osztaly']) == (nyelv, strong, szakasz, 'jel_hamis_gyanu')
                     for n in nyitott)
            if 'nem igazolt jel' not in r['ok']:
                bajok.append(nev + ': az `ok` nem mondja: „nem igazolt jel”')
            if db != 1:
                bajok.append(nev + ': a `jel_hamis_gyanu` nyitott tételek száma %d, nem 1' % db)
        else:
            tanuk = B.tanu_bont(r['ok'].partition('tanuk: ')[2]) or []
            for tanu in ('SEFARIA_BDB', 'TAHOT'):
                if not any(megvan(t, tanu) for t in tanuk):
                    bajok.append(nev + ': nincs megtalálható %s tanú' % tanu)
    return bajok


def test_n_tilto_lekerult():
    sorok, engedelyek = _lekerult_sorok(LEKERULT_UT), _lekerult_sorok(ENGEDELY_UT)
    nyitott = _lekerult_sorok(NYITOTT_UT)
    j = B.Jegyzek.betolt(GYOKER)
    j.archivum_nelkul()                                           # üres mappa is hiányzó archívum
    sefaria_van = j.archivum_lista is None
    if not sefaria_van:
        print('FIGYELEM test_n_tilto_lekerult: nincs tanúarchívum, a Sefaria-idézetek keresése kimarad')
    bajok = _lekerult_bajok(sorok, engedelyek, j, sefaria_van, nyitott) + _lekerult_zart_bajok(sorok)
    assert sorok and not bajok, bajok
    # próbasértés az engedélysoros ágon: másik kulcs, illetve kétszeres engedélysor
    e = next(r for r in sorok if r['engedelysor'] != '-')
    assert _lekerult_bajok([dict(e, mezo='nincs_ilyen')], engedelyek, j, sefaria_van, nyitott)
    assert _lekerult_bajok([e], engedelyek * 2, j, sefaria_van, nyitott)
    # próbasértés a tanús ágon: hiányzó tanú, cáfoló tanú, meg nem található idézet
    t = next(r for r in sorok if r['engedelysor'] == '-' and 'tanuk: ' in r['ok'])
    fej, _, tetelek = t['ok'].partition('tanuk: ')
    sef, tahot = tetelek.split(' ;; ', 1)
    rosszak = [sef, tahot, tetelek.replace('::igazol::', '::cafol::'),
               sef + ' ;; ' + tahot.rsplit('::', 1)[0] + '::nincs ilyen szó']
    if sefaria_van:
        rosszak.append(sef.rsplit('::', 1)[0] + '::nincs ilyen idézet ;; ' + tahot)
    for rossz in rosszak:
        assert _lekerult_bajok([dict(t, ok=fej + 'tanuk: ' + rossz)], engedelyek, j, sefaria_van, nyitott), rossz
    # próbasértés az egytanús ágon: listán kívüli sor, hiányzó, kettőzött, meg nem található tanú
    egy = [r for r in sorok if _lekerult_azon(r) in LEKERULT_EGYTANUS]
    u = next(r for r in egy if r['strong'] != 'H5542')
    fej, _, tetel = u['ok'].partition('egytanus: ')
    assert _lekerult_bajok([dict(u, tiltott_regi='nincs_ilyen')], engedelyek, j, sefaria_van, nyitott)
    for rossz in ('', tetel + ' ;; ' + tetel, tetel.replace('::igazol::', '::cafol::'),
                  tetel.rsplit('::', 1)[0] + '::nincs ilyen szó'):
        assert _lekerult_bajok([dict(u, ok=fej + 'egytanus: ' + rossz)], engedelyek, j, sefaria_van, nyitott), rossz
    # próbasértés a jeles ágon: hiányzó és kettőzött nyitott tétel, hiányzó megjelölés
    jel = next(r for r in sorok if _lekerult_azon(r) in LEKERULT_NEM_IGAZOLT_JEL)
    assert _lekerult_bajok([jel], engedelyek, j, sefaria_van, [])
    assert _lekerult_bajok([jel], engedelyek, j, sefaria_van, nyitott * 2)
    assert _lekerult_bajok([dict(jel, ok='-')], engedelyek, j, sefaria_van, nyitott)
    assert _lekerult_zart_bajok(sorok + [jel]) and _lekerult_zart_bajok([r for r in sorok if r is not u])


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


def test_n_forditasok_csaladja():
    """F241-KI23.26: a TBESG cellája írható, a STEPBible családjával; más szótár továbbra is hiba."""
    for szotar, vart in (('BDB', 'bdb'), ('Thayer', 'thayer'), ('TBESG', 'stepbible')):
        assert B.tabla_csalad('adat/forditasok.tsv', 'szotar=%s|strong=G1093' % szotar) == vart, szotar
    for kulcs in ('szotar=TBESH|strong=H1', 'strong=G1093'):
        _hiba_varhato(lambda: B.tabla_csalad('adat/forditasok.tsv', kulcs), 'kulcsában')


def test_n_thayer_teljes_csaladja():
    """F241-KI23.26: a Thayer teljes szócikke írható, a Thayer családjával; más konkordancia-tábla továbbra is hiba."""
    assert B.tabla_csalad('konkordancia/Thayer_teljes.tsv', 'Strong_padded=G2671') == 'thayer'
    _hiba_varhato(lambda: B.tabla_csalad('konkordancia/TBESG.tsv', 'Strong=G2671'), 'ismeretlen tábla')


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


# ---------------------------------------------------------------------------
# Visszavonás későbbi lánc után (KI23.12)
# ---------------------------------------------------------------------------
F_ = B.FORDITASOK
SZ_ = 'adat/thayer_szakaszok.tsv'
H_OSZLOPOK = B.CSERE_OSZLOPOK + ('cella_hash',)


def _ch(szoveg):
    """A cella-hash független orákuluma."""
    return hashlib.sha1(szoveg.encode('utf-8')).hexdigest()


def commit(g):
    _git(g, 'add', '-A')
    _git(g, 'commit', '-q', '--allow-empty', '-m', 'lepes')


def ford(g, strong='G0001', sz='sz1', szotar='Thayer', mezo='forditas_hu'):
    return cella(g, F_, kulcs(strong, sz, szotar), mezo)


def vissza(g, azon, vart=0):
    n = naplo_ut(g, azon.rsplit('-', 1)[0])
    kod, ki = cli(g, 'visszavon', n, azon, '--indok', 'x', '--ir')
    var(kod, ki, vart)
    return ki


def mer(g, *lancok):
    """Utómérés naplónként és együtt is zöld."""
    utak = [naplo_ut(g, x) for x in lancok]
    for u in utak:
        var(*cli(g, 'utomeres', u))
    var(*cli(g, 'utomeres', *utak))
    var(*cli(g, 'visszajatszas', *reversed(utak)))


def test_v1_visszavonas_kesobbi_lancok_utan():
    with ideiglenes_repo() as g:
        sz2, g2, bdb = kulcs('G0001', 'sz2'), kulcs('G0002', 'sz1'), kulcs('H0001', 'sz1', 'BDB')
        var(*beolvaszt(g, [cs('beta', 'BETA'), cs('gamma', 'GAMMA')], '--ir'))
        commit(g)
        var(*beolvaszt(g, [cs('masik', 'MASIK', k=sz2), cs('kezi', 'KEZI', mezo='allapot')], '--ir', lanc='l2'))
        commit(g)
        var(*beolvaszt(g, [cs('elavult', 'ELAVULT', k=g2), cs('magyar', 'MAGYAR', k=bdb)], '--ir', lanc='l3'))
        commit(g)
        vissza(g, 'l1-00001')
        assert ford(g) == ALFA.replace('gamma', 'GAMMA'), ford(g)
        allas = ford(g, mezo='allapot'), ford(g, sz='sz2'), ford(g, 'G0002'), ford(g, 'H0001', szotar='BDB')
        assert allas == ('KEZI', 'MASIK szoveg', 'ELAVULT forditas', 'bdb MAGYAR'), allas
        mer(g, 'l1', 'l2', 'l3')
        commit(g)
        var(*beolvaszt(g, [cs('szoveg', 'SZOVEG', k=sz2)], '--ir', lanc='l2'))
        vissza(g, 'l2-00001')
        assert ford(g, sz='sz2') == 'masik SZOVEG'
        mer(g, 'l1', 'l2', 'l3')


def test_v2_ugyanaz_a_cella():
    sz2 = kulcs('G0001', 'sz2')
    with ideiglenes_repo() as g:
        eredeti = olvas(g, F_)
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        commit(g)
        var(*beolvaszt(g, [cs('gamma', 'GAMMA')], '--ir', lanc='l2'))
        commit(g)
        elotte = pillanat(g)
        ki = vissza(g, 'l1-00001', vart=2)
        assert 'későbbi lánc írta ugyanezt a cellát; előbb vond vissza: l2-00001' in ki, ki
        # a `regi` az idegen lánc utáni szövegre szólna: ütközést kell jelezni, nem `regi`-hibát
        for sor in (cs('delta', 'DELTA'), cs('GAMMA', 'G')):
            kod, ki = beolvaszt(g, [sor], '--ir')
            var(kod, ki, 2)
            assert 'előbb vond vissza: l2-00001' in ki, ki
        assert pillanat(g) == elotte
        vissza(g, 'l2-00001')
        vissza(g, 'l1-00001')
        assert olvas(g, F_) == eredeti
        mer(g, 'l1', 'l2')
    # az idegen lánc csak egy korábbi cseréjét vonta vissza: nincs élő sora, új láncnév kell
    with ideiglenes_repo() as g:
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir', lanc='l2'))
        commit(g)
        var(*beolvaszt(g, [cs('masik', 'MASIK', k=sz2)], '--ir'))
        commit(g)
        vissza(g, 'l2-00001')
        commit(g)
        elotte = pillanat(g)
        kod, ki = beolvaszt(g, [cs('gamma', 'G')], '--ir')
        var(kod, ki, 2)
        assert 'l2-00002' in ki and 'új láncnévvel' in ki and 'előbb vond vissza' not in ki, ki
        assert pillanat(g) == elotte
        var(*beolvaszt(g, [cs('gamma', 'G')], '--ir', lanc='l3'))
        mer(g, 'l1', 'l2', 'l3')


def _szakasz_csere(regi, uj, sz, mezo='szoveg'):
    return cs(regi, uj, tabla=SZ_, k='strong=G0001|sorszam=%s' % sz, mezo=mezo)


def test_v3_szakasztabla():
    hsh = lambda g, sz: ford(g, sz=sz, mezo='forras_hash')
    with ideiglenes_repo() as g:
        eredeti = olvas(g, F_), olvas(g, SZ_)
        var(*beolvaszt(g, [_szakasz_csere('second', 'SECOND', 2)], '--ir'))
        commit(g)
        var(*beolvaszt(g, [_szakasz_csere('first', 'FIRST', 1)], '--ir', lanc='l2'))
        commit(g)
        vissza(g, 'l1-00001')
        assert (hsh(g, 'sz1'), hsh(g, 'sz2')) == (_h('', 'FIRST section'), _h('1.', 'second section'))
        mer(g, 'l1', 'l2')
        vissza(g, 'l2-00001')
        assert (olvas(g, F_), olvas(g, SZ_)) == eredeti
        mer(g, 'l1', 'l2')
    # egy szakasz `szoveg` és `jel` mezője közös hash-t ad: egy egység
    with ideiglenes_repo() as g:
        eredeti = olvas(g, F_), olvas(g, SZ_)
        var(*beolvaszt(g, [_szakasz_csere('second', 'SECOND', 2)], '--ir'))
        commit(g)
        var(*beolvaszt(g, [_szakasz_csere('1.', '2.', 2, 'jel')], '--ir', lanc='l2'))
        commit(g)
        elotte = pillanat(g)
        ki = vissza(g, 'l1-00001', vart=2)
        assert 'előbb vond vissza: l2-00001' in ki and pillanat(g) == elotte, ki
        kod, ki = beolvaszt(g, [_szakasz_csere('section', 'SECTION', 2)], '--ir')
        var(kod, ki, 2)
        assert 'előbb vond vissza: l2-00001' in ki and pillanat(g) == elotte, ki
        vissza(g, 'l2-00001')
        vissza(g, 'l1-00001')
        assert (olvas(g, F_), olvas(g, SZ_)) == eredeti
        mer(g, 'l1', 'l2')


def test_v4_kezi_atiras_idegen_lanc_mellett():
    with ideiglenes_repo() as g:
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        commit(g)
        var(*beolvaszt(g, [cs('masik', 'MASIK', k=kulcs('G0001', 'sz2'))], '--ir', lanc='l2'))
        commit(g)
        mer(g, 'l1', 'l2')
        tabla = os.path.join(g, 'adat', 'forditasok.tsv')
        for a, b, resz in (('elavult forditas', 'kezzel atirt', 'kulcs'), ('MASIK szoveg', 'kezzel atirt', 'l2-00001'),
                           ('BETA', 'Beta', 'kulcs')):
            regi = _atir(tabla, a, b)
            elotte = pillanat(g)
            kod, ki = cli(g, 'utomeres', naplo_ut(g))
            assert kod == 1 and resz in ki, (a, ki)
            vissza(g, 'l1-00001', vart=2)
            assert pillanat(g) == elotte
            with open(tabla, 'wb') as f:
                f.write(regi)
        # az l1 sora az l2 alapjában áll: utólag meghamisítva az l2 minden művelete megáll
        regi = _atir(naplo_ut(g), 'teszt\tscope=teszt', 'mas\tscope=teszt')
        elotte = pillanat(g)
        kod, ki = cli(g, 'utomeres', naplo_ut(g, 'l2'))
        assert kod == 1 and 'l1 lánc' in ki and 'nem előtagja' in ki, ki
        ki = vissza(g, 'l2-00001', vart=2)
        assert 'nem előtagja' in ki and pillanat(g) == elotte, ki
        with open(naplo_ut(g), 'wb') as f:
            f.write(regi)
        mer(g, 'l1', 'l2')


def test_v5_parhuzamos_agak():
    with ideiglenes_repo() as g:
        eredeti = olvas(g, F_)
        _git(g, 'checkout', '-q', '-b', 'a')
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        commit(g)
        _git(g, 'checkout', '-q', 'main')
        _git(g, 'checkout', '-q', '-b', 'b')
        var(*beolvaszt(g, [cs('elavult', 'ELAVULT', k=kulcs('G0002', 'sz1'))], '--ir', lanc='l2'))
        commit(g)
        _git(g, 'checkout', '-q', 'a')
        _git(g, 'merge', '-q', '--no-ff', '-m', 'merge b', 'b')
        mer(g, 'l1', 'l2')
        vissza(g, 'l1-00001')
        mer(g, 'l1', 'l2')
        vissza(g, 'l2-00001')
        assert olvas(g, F_) == eredeti
        mer(g, 'l1', 'l2')


def test_v6_nem_commitolt_sorok():
    sz2 = kulcs('G0001', 'sz2')
    with ideiglenes_repo() as g:
        eredeti = olvas(g, F_)
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        commit(g)
        var(*beolvaszt(g, [cs('masik', 'MASIK', k=sz2)], '--ir', lanc='l2'))
        mer(g, 'l1', 'l2')
        vissza(g, 'l1-00001')
        assert (ford(g), ford(g, sz='sz2')) == (ALFA, 'MASIK szoveg')
        var(*beolvaszt(g, [cs('gamma', 'GAMMA')], '--ir'))
        mer(g, 'l1', 'l2')
        vissza(g, 'l2-00001')
        vissza(g, 'l1-00003')
        assert olvas(g, F_) == eredeti
        mer(g, 'l1', 'l2')
    with ideiglenes_repo() as g:
        eredeti = olvas(g, F_)
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        var(*beolvaszt(g, [cs('masik', 'MASIK', k=sz2)], '--ir', lanc='l2'))
        vissza(g, 'l1-00001')
        mer(g, 'l1', 'l2')
        vissza(g, 'l2-00001')
        assert olvas(g, F_) == eredeti


@contextlib.contextmanager
def _linearis_tortenet():
    """Csak előre haladó történetben, ami egyszer őse volt a HEAD-nek, az is marad: az ős-ellenőrzés git-hívása egyszer
    fut (a valódi ellenőrzést a `test_q` méri)."""
    valodi, ose = B.alap_ellenoriz, set()

    def alap(gyoker, sha):
        if (gyoker, sha) not in ose:
            valodi(gyoker, sha)
            ose.add((gyoker, sha))
    B.alap_ellenoriz = alap
    try:
        yield
    finally:
        B.alap_ellenoriz = valodi


def test_v7_harom_lanc_fuzz():
    """Rögzített magú véletlen beolvasztás, visszavonás, commit három lánccal: minden lépés vagy tisztán megáll, vagy
    utána minden napló utómérése zöld; élő sorok nélkül a táblák az eredetiek."""
    rnd = random.Random(2312)
    lancok = ('l1', 'l2', 'l3')
    cellak = [(F_, kulcs('G0001', 'sz1'), 'forditas_hu'), (F_, kulcs('G0001', 'sz2'), 'forditas_hu'),
              (F_, kulcs('G0002', 'sz1'), 'forditas_hu'), (SZ_, 'strong=G0001|sorszam=1', 'szoveg'),
              (SZ_, 'strong=G0001|sorszam=2', 'szoveg'), (SZ_, 'strong=G0001|sorszam=2', 'jel'),
              (SZ_, 'strong=G0002|sorszam=1', 'szoveg')]
    m = collections.Counter()
    for _kor in range(3):
        with ideiglenes_repo() as g, _linearis_tortenet():
            eredeti = olvas(g, F_), olvas(g, SZ_)

            def naplok():
                return [naplo_ut(g, x) for x in lancok if os.path.exists(naplo_ut(g, x))]

            def elok():
                ki = []
                for u in naplok():
                    sorok = B.Naplo.olvas(u).sorok
                    halott = {s['vonatkozik'] for s in sorok if s['fajta'] == 'visszavonas'}
                    ki += [s['azon'] for s in sorok if s['fajta'] == 'csere' and s['azon'] not in halott]
                return ki

            def lep(fajta, futtat):
                elotte = pillanat(g)
                kod, ki = futtat()
                if kod:
                    assert pillanat(g) == elotte, ki
                    assert 'Traceback' not in ki, ki
                    m['megallt'] += 1
                    m['utkozes'] += int('későbbi lánc' in ki)
                    return False
                m[fajta] += 1
                if naplok():
                    var(*cli(g, 'utomeres', *naplok()))
                return True

            def visszavonas(azon):
                return lep('visszavonas', lambda: cli(g, 'visszavon', naplo_ut(g, azon.rsplit('-', 1)[0]), azon,
                                                      '--indok', 'x', '--ir'))

            for _ in range(16):
                v = rnd.random()
                if v < 0.2:
                    commit(g)
                    m['commit'] += 1
                elif v < 0.45 and elok():
                    visszavonas(rnd.choice(elok()))
                else:
                    rel, k, mezo = rnd.choice(cellak)
                    szoveg = cella(g, rel, k, mezo)
                    if not szoveg:
                        continue
                    p = rnd.randrange(len(szoveg))
                    regi = szoveg[p:p + rnd.randint(1, 3)]
                    uj = ''.join(rnd.choice('xyz') for _ in range(rnd.randint(1, 2)))
                    if regi == uj:
                        continue
                    pozik = B.elofordulasok(szoveg, regi)
                    sor = cs(regi, uj, elof='%d/%d' % (pozik.index(p) + 1, len(pozik)), tabla=rel, k=k, mezo=mezo)
                    lanc = rnd.choice(lancok)
                    lep('csere', lambda: beolvaszt(g, [sor], '--ir', lanc=lanc))
            while elok():
                sorban = rnd.sample(elok(), len(elok()))
                assert any(visszavonas(x) for x in sorban), ('elakadt a visszavonás', sorban)
            assert (olvas(g, F_), olvas(g, SZ_)) == eredeti
    assert m['csere'] >= 15 and m['visszavonas'] >= 15 and m['utkozes'] >= 3 and m['commit'] >= 5, m


# ---------------------------------------------------------------------------
# Elavulás-őr (KI23.12)
# ---------------------------------------------------------------------------
def hbeolvaszt(g, sorok, *args, lanc='l1'):
    """Beolvasztás `cella_hash` oszlopos csere-fájlból."""
    return cli(g, 'beolvaszt', csere_fajl(g, sorok, 'h.tsv', H_OSZLOPOK), '--lanc', lanc, *args)


def test_w1_egy_elavult_sor():
    with ideiglenes_repo() as g:
        elotte = pillanat(g)
        sorok = [cs('beta', 'BETA', cella_hash=_ch(ALFA)),
                 cs('masik', 'MASIK', k=kulcs('G0001', 'sz2'), cella_hash=_ch('masik szoveg')),
                 cs('elavult', 'ELAVULT', k=kulcs('G0002', 'sz1'), tanuk='', cella_hash=_ch('mas szoveg'))]
        kod, ki = hbeolvaszt(g, sorok, '--ir')
        var(kod, ki, 1)
        assert 'elavult=1' in ki and 'tanu_nelkul' not in ki and pillanat(g) == elotte, ki
        elut = os.path.join(os.path.dirname(g), 'elut.tsv')
        kod, ki = hbeolvaszt(g, sorok, '--ir', '--elutasitott', elut)
        var(kod, ki, 1)
        assert 'elavult=1' in ki, ki
        assert (ford(g), ford(g, sz='sz2'), ford(g, 'G0002')) == (ALFA.replace('beta', 'BETA'), 'MASIK szoveg',
                                                                  'elavult forditas')
        assert len(B.Naplo.olvas(naplo_ut(g)).sorok) == 2
        with open(elut, encoding='utf-8') as f:
            assert '\telavult: ' in f.read()


def test_w2_azonos_kiindulo_hash():
    h0 = _ch(ALFA)
    with ideiglenes_repo() as g:
        var(*hbeolvaszt(g, [cs('beta', 'b1', cella_hash=h0), cs('b1', 'b2', cella_hash=h0),
                            cs('b2', 'b3', cella_hash=h0)], '--ir'))
        assert ford(g) == ALFA.replace('beta', 'b3')
        mer(g, 'l1')
    with ideiglenes_repo() as g:
        elotte = pillanat(g)
        kod, ki = hbeolvaszt(g, [cs('beta', 'b1', cella_hash=h0),
                                 cs('b1', 'b2', cella_hash=_ch(ALFA.replace('beta', 'b1')))], '--ir')
        var(kod, ki, 1)
        assert 'elavult=1' in ki and pillanat(g) == elotte, ki


def test_w3_folytatas_idegen_lanc_es_eltunt_sor():
    h0, sz2 = _ch(ALFA), kulcs('G0001', 'sz2')
    with ideiglenes_repo() as g:
        var(*hbeolvaszt(g, [cs('beta', 'BETA', cella_hash=h0)], '--ir'))
        var(*hbeolvaszt(g, [cs('gamma', 'GAMMA', cella_hash=_ch(ford(g)))], '--ir'))        # a mai szöveg hash-e
        var(*hbeolvaszt(g, [cs('delta', 'DELTA', cella_hash=h0)], '--ir'))                  # az alap hash-e
        assert ford(g) == ALFA.replace('beta', 'BETA').replace('gamma', 'GAMMA').replace('delta', 'DELTA')
        commit(g)
        var(*beolvaszt(g, [cs('masik', 'MASIK', k=sz2)], '--ir', lanc='l2'))
        commit(g)
        elotte = pillanat(g)
        kod, ki = hbeolvaszt(g, [cs('szoveg', 'SZOVEG', k=sz2, cella_hash=_ch('masik szoveg'))], '--ir')
        var(kod, ki, 1)
        assert 'elavult=1' in ki and 'l2-00001' in ki, ki
        mai = [cs('szoveg', 'SZOVEG', k=sz2, cella_hash=_ch('MASIK szoveg'))]
        kod, ki = hbeolvaszt(g, mai, '--ir')
        var(kod, ki, 2)
        assert 'új láncnévvel' in ki and 'l2-00001' in ki and pillanat(g) == elotte, ki
        var(*hbeolvaszt(g, mai, '--ir', lanc='l3'))
        mer(g, 'l1', 'l2', 'l3')
        # a sor azóta eltűnt a táblából
        ut = os.path.join(g, 'adat', 'forditasok.tsv')
        sorok = B.fajl_bajtok(ut).split(b'\n')
        with open(ut, 'wb') as f:
            f.write(b'\n'.join(x for x in sorok if not x.startswith(b'BDB\t')))
        commit(g)
        bdb = kulcs('H0001', 'sz1', 'BDB')
        kod, ki = hbeolvaszt(g, [cs('bdb', 'x', k=bdb, cella_hash=_ch('bdb magyar'))], '--ir', lanc='l4')
        var(kod, ki, 1)
        assert 'elavult=1' in ki and 'eltűnt' in ki, ki
        var(*beolvaszt(g, [cs('bdb', 'x', k=bdb)], '--ir', lanc='l4'), vart=2)              # hash nélkül Hiba marad


def test_w4_elutasitott_es_hibas_alak():
    h0 = _ch(ALFA)
    with ideiglenes_repo() as g:
        elut = os.path.join(os.path.dirname(g), 'elut.tsv')
        var(*hbeolvaszt(g, [cs('beta', 'BETA', tanuk='', cella_hash=h0)], '--ir', '--elutasitott', elut), vart=1)
        with open(elut, encoding='utf-8') as f:
            szoveg = f.read()
        fej, sor = szoveg.split('\n')[1:3]
        assert tuple(fej.split('\t')) == H_OSZLOPOK + ('okkod',) and sor.split('\t')[-2] == h0, szoveg
        with open(elut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg.replace('\tteszt\t\tteszt\t', '\tteszt\t%s\tteszt\t' % JO_TANU))
        var(*cli(g, 'beolvaszt', elut, '--lanc', 'l1', '--ir'))
        assert ford(g) == ALFA.replace('beta', 'BETA')
        elotte = pillanat(g)
        for rossz in ('ABC', h0.upper(), h0[:39]):
            kod, ki = hbeolvaszt(g, [cs('gamma', 'G', cella_hash=rossz)], '--ir')
            var(kod, ki, 2)
            assert 'hexa' in ki and pillanat(g) == elotte, ki
        # érvényes hash mellett a nem illő `regi` listahiba
        kod, ki = hbeolvaszt(g, [cs('nincsilyen', 'x', cella_hash=_ch(ford(g)))], '--ir')
        var(kod, ki, 2)
        assert 'nem 1-szer' in ki and pillanat(g) == elotte, ki
        # hash nélkül (hiányzó oszlop vagy üres érték) a mai viselkedés, egy jelzősorral
        kod, ki = beolvaszt(g, [cs('gamma', 'G')], '--ir')
        var(kod, ki)
        assert 'cella_hash nélkül jött: 1 sor' in ki, ki
        kod, ki = hbeolvaszt(g, [cs('delta', 'D', cella_hash='')], '--ir')
        var(kod, ki)
        assert 'cella_hash nélkül jött: 1 sor' in ki, ki


def test_w5_terv_hash():
    with ideiglenes_repo() as g:
        elotte, h0 = pillanat(g), _ch(ALFA)

        def terv(nev, sorok, oszlopok=TERV_OSZLOPOK + ('cella_hash',)):
            mappa = os.path.join(os.path.dirname(g), nev)
            os.makedirs(mappa, exist_ok=True)
            csere_fajl(g, sorok, os.path.join(nev, 't.tsv'), oszlopok)
            rendben, ki = terv_ellenoriz(mappa, g)
            return rendben, '\n'.join(ki)

        def s(regi, uj, dontes, h=h0, **tobbi):
            return dict(cs(regi, uj, **tobbi), dontes=dontes, csoport='A', cella_hash=h)
        nyitott = s('x', 'y', 'nyitott', tanuk='KAROLI::1Móz 1:1::nem_dont::x')
        # a hash a mappa feldolgozása előtti állapotra szól: az egymásra épülő sorok is zöldek
        rendben, ki = terv('jo', [s('beta', 'BETA', 'csere'), s('BETA g', 'B g', 'csere'), nyitott,
                                  s('x', 'y', 'elvetve')])
        assert rendben, ki
        for sor in (dict(nyitott, cella_hash='0' * 40), s('x', 'y', 'elvetve', '0' * 40),
                    s('beta', 'BETA', 'csere', '0' * 40)):
            rendben, ki = terv('regi', [sor])
            assert not rendben and 'elavult ítélet, újraolvasandó' in ki, ki
        rendben, ki = terv('ures', [s('beta', 'BETA', 'csere'), s('x', 'y', 'elvetve', '')])
        assert not rendben and '2. sor' not in ki and '3. sor: üres `cella_hash`' in ki, ki
        rendben, ki = terv('nelkul', [s('beta', 'BETA', 'csere')], TERV_OSZLOPOK)
        assert rendben and 'nincs cella-hash' in ki, ki
        assert pillanat(g) == elotte


def test_w6_hash_parancs():
    with ideiglenes_repo() as g:
        mappa = os.path.dirname(g)
        oszlopok = B.CSERE_OSZLOPOK + ('okkod',)
        f = csere_fajl(g, [cs('beta', 'BETA', okkod=''),
                           cs('masik', 'MASIK', k=kulcs('G0001', 'sz2'), okkod='')], 'k.tsv', oszlopok)
        bajtok = b'# megjegyzes\n' + B.fajl_bajtok(f)
        with open(f, 'wb') as fajl:
            fajl.write(bajtok)

        def olvasott(ut):
            sorok = [x.split('\t') for x in B.fajl_bajtok(ut).decode('utf-8').split('\n') if x]
            assert sorok[0] == ['# megjegyzes'] and tuple(sorok[1]) == B.CSERE_OSZLOPOK + ('cella_hash', 'okkod'), sorok
            return [x[-2] for x in sorok[2:]]
        kod, ki = cli(g, 'hash', f)
        var(kod, ki)
        assert 'sor: 2' in ki and '--ki nélkül' in ki and B.fajl_bajtok(f) == bajtok, ki
        kesz = os.path.join(mappa, 'kesz.tsv')
        var(*cli(g, 'hash', f, '--ki', kesz))
        assert olvasott(kesz) == [_ch(ALFA), _ch('masik szoveg')]
        var(*beolvaszt(g, [cs('gamma', 'G')], '--ir'))
        alap, mai = os.path.join(mappa, 'alap.tsv'), os.path.join(mappa, 'mai.tsv')
        var(*cli(g, 'hash', f, '--ref', 'HEAD', '--ki', alap))
        var(*cli(g, 'hash', f, '--ki', mai))
        assert olvasott(alap)[0] == _ch(ALFA) and olvasott(mai)[0] == _ch(ALFA.replace('gamma', 'G'))
        # meglévő oszlopot nem ír felül: az eltérő sort felsorolja
        regi = B.fajl_bajtok(kesz)
        kod, ki = cli(g, 'hash', kesz, '--ki', kesz)
        var(kod, ki, 1)
        assert '3. sor' in ki and '4. sor' not in ki and 'eltérő (elavult): 1' in ki and B.fajl_bajtok(kesz) == regi, ki
        var(*cli(g, 'hash', mai))
        commit(g)
        var(*cli(g, 'beolvaszt', mai, '--lanc', 'l2', '--ir'))
        assert 'BETA' in ford(g) and ford(g, sz='sz2') == 'MASIK szoveg'
        rossz = _ir(mappa, 'rossz.tsv', [_sor('tabla', 'kulcs'), _sor(F_, kulcs('G0001', 'sz1'))])
        var(*cli(g, 'hash', rossz), vart=2)


def test_w7_proveniencia_hash():
    h0, sz2 = _ch(ALFA), kulcs('G0001', 'sz2')
    prov = lambda h: REGI_PROV + ' | cella_sha1=%s | ts=2026-12-22' % h
    p = lambda h, **tobbi: dict(cs('beta', 'BETA', **tobbi), proveniencia=prov(h))
    with ideiglenes_repo() as g:
        elotte = pillanat(g)
        kod, ki = beolvaszt(g, [p('0' * 40)], '--ir')
        var(kod, ki, 1)
        assert 'elavult=1' in ki and pillanat(g) == elotte, ki
        kod, ki = hbeolvaszt(g, [p('0' * 40, cella_hash=h0)], '--ir')
        var(kod, ki, 2)
        assert 'eltérnek' in ki and pillanat(g) == elotte, ki
        for rossz in ('XYZ', h0.upper(), h0[:39], ''):
            kod, ki = beolvaszt(g, [p(rossz)], '--ir')
            var(kod, ki, 2)
            assert 'hexa' in ki and pillanat(g) == elotte, (rossz, ki)

        # --terv: ha a fájl egy sora hordoz hash-t, mindegyiknek kell
        def terv(sorok):
            mappa = os.path.join(os.path.dirname(g), 'terv')
            os.makedirs(mappa, exist_ok=True)
            csere_fajl(g, [dict(r, dontes='csere', csoport='A') for r in sorok], os.path.join('terv', 't.tsv'),
                       TERV_OSZLOPOK)
            rendben, ki_ = terv_ellenoriz(mappa, g)
            return rendben, '\n'.join(ki_)
        masik = cs('masik', 'MASIK', k=sz2)
        rendben, ki = terv([p(h0), dict(masik, proveniencia=prov(_ch('masik szoveg')))])
        assert rendben and 'nincs cella-hash' not in ki, ki
        rendben, ki = terv([p(h0), masik])
        assert not rendben and 'üres `cella_hash`' in ki, ki
        rendben, ki = terv([p('0' * 40)])
        assert not rendben and 'elavult ítélet, újraolvasandó' in ki, ki
        rendben, ki = terv([p('XYZ')])
        assert not rendben and 'hexa' in ki, ki

        # a `hash` parancs a proveniencia értékét viszi az oszlopba, nem számol frisset
        f = csere_fajl(g, [p('0' * 40), masik], 'k.tsv')
        kesz = os.path.join(os.path.dirname(g), 'kesz.tsv')
        kod, ki = cli(g, 'hash', f, '--ki', kesz)
        var(kod, ki, 1)
        assert 'eltérő (elavult): 1' in ki and '2. sor' in ki, ki
        sorok = [x.split('\t') for x in B.fajl_bajtok(kesz).decode('utf-8').split('\n') if x]
        assert [x[-1] for x in sorok[1:]] == ['0' * 40, _ch('masik szoveg')], sorok

        # a naplóba a proveniencia változatlanul megy át
        kod, ki = beolvaszt(g, [p(h0)], '--ir')
        var(kod, ki)
        assert 'cella_hash nélkül' not in ki, ki
        assert B.Naplo.olvas(naplo_ut(g)).sorok[0]['proveniencia'] == prov(h0)
        mer(g, 'l1')


def test_w8_mar_beirt_sor_hash_sel():
    """A már beírt cserével azonos, a régi szövegre szóló sor `elavult`, a fájl többi sora bemegy; a mai szövegre szóló
    hash-sel és hash nélkül az egész fájl megáll, mint eddig."""
    with ideiglenes_repo() as g:
        k2, o = kulcs('G0001', 'sz2'), B.CSERE_OSZLOPOK + ('cella_hash',)
        regi = B.cella_hash(cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu'))
        masik = cs('masik', 'MASIK', k=k2, cella_hash=B.cella_hash('masik szoveg'))
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        for h in (B.cella_hash(cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forditas_hu')), ''):
            elotte = pillanat(g)
            kod, ki = cli(g, 'beolvaszt', csere_fajl(g, [cs('beta', 'BETA', cella_hash=h), masik], oszlopok=o),
                          '--lanc', 'l2', '--ir')
            var(kod, ki, 2)
            assert 'már be van írva (l1-00001)' in ki and pillanat(g) == elotte, ki
        kod, ki = cli(g, 'beolvaszt', csere_fajl(g, [cs('beta', 'BETA', cella_hash=regi), masik], oszlopok=o),
                      '--lanc', 'l2', '--ir', '--elutasitott', os.path.join(g, 'elut.tsv'))
        var(kod, ki, 1)
        assert 'elavult=1' in ki and 'csere: 1' in ki, ki
        assert cella(g, 'adat/forditasok.tsv', k2, 'forditas_hu') == 'MASIK szoveg'
        var(*cli(g, 'utomeres', naplo_ut(g), naplo_ut(g, 'l2')))


def test_v8_kozben_irt_idegen_lanc():
    """Az elkészítés és a kiírás között beíró másik lánc: a kiírás előtti friss ellenőrzés megállít."""
    with ideiglenes_repo() as g:
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        _git(g, 'add', '-A')
        _git(g, 'commit', '-qm', 'l1')
        e = B.visszavon_keszit(g, naplo_ut(g), 'l1-00001', 'x')
        var(*beolvaszt(g, [cs('gamma', 'GAMMA')], '--ir', lanc='l2'))
        elotte = pillanat(g)
        _hiba_varhato(lambda: B.iras(e), 'l2-00001')
        assert pillanat(g) == elotte


# ---------------------------------------------------------------------------
# A KI23.12 ellenőri körének javításai
# ---------------------------------------------------------------------------
def _allit(kimenet_par, vart, *reszek):
    """A CLI-hívás kilépési kódja és a kimenet részei."""
    kod, ki = kimenet_par
    var(kod, ki, vart)
    for x in reszek:
        assert x in ki, (x, ki)
    return ki


def test_v9_kulcsoszlop_idegen_lanc():
    """Ha egy lánc a másik kulcsában álló oszlopot írta át, mindkét lánc mérhető és visszavonható marad."""
    tabla = 'konkordancia/TAHOT_kivonat.tsv'
    tanu = 'KAROLI::1Móz 1:1::igazol::Kezdetben ;; BDB::H0001::igazol::angol'
    k_strong = 'Igehely=1Móz 1:1|Strong-szám=H7225'
    for commitolt in (True, False):
        with ideiglenes_repo() as g:
            eredeti = olvas(g, tabla)
            k_szoto = 'Igehely=1Móz 1:1|Szótő=%s' % cella(g, tabla, k_strong, 'Szótő')
            var(*beolvaszt(g, [cs('beginning', 'start', tabla=tabla, k=k_strong, mezo='Angol tükörfordítás',
                                  tanuk=tanu)], '--ir'))
            if commitolt:
                commit(g)
            var(*beolvaszt(g, [cs('H7225', 'H7226', tabla=tabla, k=k_szoto, mezo='Strong-szám', tanuk=tanu)], '--ir',
                           lanc='l2'))
            commit(g)
            mer(g, 'l1', 'l2')
            vissza(g, 'l1-00001')
            mer(g, 'l1', 'l2')
            vissza(g, 'l2-00001')
            assert olvas(g, tabla) == eredeti
            mer(g, 'l1', 'l2')


def _parhuzamos(g, s1, s2, vegso):
    """l1 az `a`, l2 a `b` ágon ugyanabból az alapból, majd merge; ütközésnél a G0001 sz1 cellába a `vegso` kerül."""
    alap = olvas(g, F_)
    _git(g, 'checkout', '-q', '-b', 'a')
    var(*beolvaszt(g, [s1], '--ir'))
    commit(g)
    _git(g, 'checkout', '-q', 'main')
    _git(g, 'checkout', '-q', '-b', 'b')
    var(*beolvaszt(g, [s2], '--ir', lanc='l2'))
    commit(g)
    _git(g, 'checkout', '-q', 'a')
    r = subprocess.run(['git', '-C', g, '-c', 'user.name=teszt', '-c', 'user.email=teszt@example.invalid',
                        '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=nincs', 'merge', '-q', '--no-ff', '-m',
                        'merge b', 'b'], capture_output=True)
    if r.returncode:
        with open(os.path.join(g, 'adat', 'forditasok.tsv'), 'wb') as f:
            f.write(alap.replace(ALFA.encode('utf-8'), vegso.encode('utf-8')))
        commit(g)


def test_v10_parhuzamos_agak_azonos_cella():
    """Párhuzamos ágakon írt cellát egyik lánc sem von vissza: az üzenet ezt mondja, nem küldi őket egymásra."""
    par = 'párhuzamos ágakon írt cella (l1-00001, l2-00001): egyik lánc sem vonhatja vissza'
    for vegso, uj1, s2 in ((ALFA.replace('beta', 'BETA').replace('gamma', 'GAMMA'), 'BETA', ('gamma', 'GAMMA')),
                           (ALFA.replace('beta', 'B').replace('gamma', 'GAMMA'), 'B', ('gamma', 'GAMMA')),
                           (ALFA.replace('beta', 'BETA'), 'BETA', ('beta', 'BETA'))):
        with ideiglenes_repo() as g:
            _parhuzamos(g, cs('beta', uj1), cs(*s2), vegso)
            assert ford(g) == vegso, ford(g)
            elotte = pillanat(g)
            m1, m2 = (cli(g, 'utomeres', naplo_ut(g, x)) for x in ('l1', 'l2'))
            if s2 == ('beta', 'BETA'):
                _allit(m1, 1, 'nem áll elő', 'párhuzamos ágakon')
                _allit(m2, 1, 'nem áll elő', 'párhuzamos ágakon')
                for azon in ('l1-00001', 'l2-00001'):
                    ki = vissza(g, azon, vart=2)
                    assert 'párhuzamos ágakon' in ki and 'előbb vond vissza' not in ki, ki
            elif uj1 == 'BETA':
                var(*m1)
                var(*m2)
                for azon in ('l1-00001', 'l2-00001'):
                    ki = vissza(g, azon, vart=2)
                    assert par in ki and 'előbb vond vissza' not in ki, ki
                ki = _allit(beolvaszt(g, [cs('delta', 'D')], '--ir'), 2, par)
                assert 'előbb vond vissza' not in ki, ki
            else:
                _allit(m1, 1, 'nem áll elő', 'párhuzamos ágakon')
                var(*m2)
                ki = vissza(g, 'l2-00001', vart=2)
                assert par in ki, ki
            assert pillanat(g) == elotte
            var(*beolvaszt(g, [cs('epsilon', 'EPS')], '--ir', lanc='l3'))         # új láncnévvel javítható
            var(*cli(g, 'utomeres', naplo_ut(g, 'l3')))


def _hamis_naplo(g, sor):
    """Kézzel írt, egysoros idegen napló a HEAD alapra."""
    ut = naplo_ut(g, 'hamis')
    os.makedirs(os.path.dirname(ut))
    teljes = dict(dict.fromkeys(B.NAPLO_OSZLOPOK, ''), azon='hamis-00001', lanc='hamis', tabla=F_,
                  kulcs=kulcs('G0001', 'sz2'), pozicio='0', indok='x', proveniencia='manual')
    teljes.update(sor)
    with open(ut, 'wb') as f:
        f.write(B.Naplo.uj('hamis', _git(g, 'rev-parse', 'HEAD')).bovitve([teljes]).bajtok)


def test_szf_feloldott_szamu_idegen_lanc():
    """DT-F241dog: az idegen lánc helyőrzőjét a számkiosztás napló szerint átírta a táblában, a naplójában nem."""
    uj = 'beta DT-F9ab DT-F9abc DT-F9ab-2'
    jo = 'beta DT7 DT-F9abc DT-F9ab-2'
    fej, sor = 'helyorzo\tvegleges\tdatum\tforras', 'DT-F9ab\tDT7\t2026-12-28\tszamkiosztas.py'
    with ideiglenes_repo() as g:
        var(*beolvaszt(g, [cs('gamma', 'GAMMA')], '--ir'))
        commit(g)
        var(*beolvaszt(g, [cs('beta', uj)], '--ir', lanc='l2'))
        commit(g)
        ut = os.path.join(g, 'adat', 'forditasok.tsv')
        nyers = olvas(g, F_)

        def tabla(alak):
            assert nyers.count(uj.encode('utf-8')) == 1
            with open(ut, 'wb') as f:
                f.write(nyers.replace(uj.encode('utf-8'), alak.encode('utf-8')))

        var(*cli(g, 'utomeres', naplo_ut(g)))                       # az ideiglenes alak továbbra is jó
        tabla(jo)
        _allit(cli(g, 'utomeres', naplo_ut(g)), 1, 'nem áll elő')   # számkiosztási napló nélkül
        _ir(g, 'adat/szamkiosztas_naplo.tsv', [fej, sor])
        var(*cli(g, 'utomeres', naplo_ut(g)))
        for rossz in (jo.replace('DT7', 'DT8'),                     # más végleges szám
                      jo.replace('beta', 'betaa'),                  # feloldott szám és egy karakter eltérés
                      jo.replace('DT-F9abc', 'DT7c'),               # hosszabb azonosító eleje nem cserélődik
                      jo.replace('DT-F9ab-2', 'DT7-2')):
            tabla(rossz)
            _allit(cli(g, 'utomeres', naplo_ut(g)), 1, 'nem áll elő')
        tabla(jo)
        _ir(g, 'adat/szamkiosztas_naplo.tsv', [fej, sor, sor.replace('DT7', 'DT8')])
        _allit(cli(g, 'utomeres', naplo_ut(g)), 1, 'nem áll elő')   # ellentmondó napló: nincs feloldás
        for vegleges in ('DT7 (hamis allitas)', 'N7'):              # hibás alakú pár: a cella vele átírva is bukás
            hibas = sor.replace('DT7', vegleges)
            tabla(jo.replace('DT7', vegleges))
            _ir(g, 'adat/szamkiosztas_naplo.tsv', [fej, hibas])
            _allit(cli(g, 'utomeres', naplo_ut(g)), 1, 'nem áll elő')
            tabla(jo)
            _ir(g, 'adat/szamkiosztas_naplo.tsv', [fej, sor, hibas])
            _allit(cli(g, 'utomeres', naplo_ut(g)), 1, 'nem áll elő')   # egy hibás sor az egész helyőrzőt kizárja
        _ir(g, 'adat/szamkiosztas_naplo.tsv', [fej, sor])
        tabla(jo.replace('beta ', 'beta  '))                        # a szóközeltérés is eltérés
        _allit(cli(g, 'utomeres', naplo_ut(g)), 1, 'nem áll elő')
        _ir(g, 'adat/szamkiosztas_naplo.tsv', [fej, sor, sor.replace('DT-F9ab', 'DT-F9abc').replace('DT7', 'DT8')])
        tabla(jo)                                                   # részben feloldott cella
        _allit(cli(g, 'utomeres', naplo_ut(g)), 1, 'nem áll elő')
        tabla(jo.replace('DT-F9abc', 'DT8'))
        var(*cli(g, 'utomeres', naplo_ut(g)))


def test_v11_idegen_lanc_tanuja():
    """A figyelembe vett idegen láncot az utómérés is ellenőrzi, és minden parancs felsorolja."""
    tabla_ut = lambda g: os.path.join(g, 'adat', 'forditasok.tsv')
    sor = 'figyelembe vett további láncok: l2'
    with ideiglenes_repo() as g:
        ki = _allit(beolvaszt(g, [cs('beta', 'BETA')], '--ir'), 0)
        assert 'további láncok' not in ki, ki
        commit(g)
        ki = _allit(beolvaszt(g, [cs('masik', 'MASIK', k=kulcs('G0001', 'sz2'))], '--ir', lanc='l2'), 0)
        assert 'további láncok' not in ki, ki                       # l2 alapjában az l1 már benne van
        for parancs in ('utomeres', 'visszajatszas'):
            _allit(cli(g, parancs, naplo_ut(g)), 0, sor)
            ki = _allit(cli(g, parancs, naplo_ut(g), naplo_ut(g, 'l2')), 0)
            assert 'további láncok' not in ki, ki
        assert 'csere: 1, ' in cli(g, 'utomeres', naplo_ut(g))[1]
        _allit(beolvaszt(g, [cs('gamma', 'GAMMA')], '--ir'), 0, sor)
        _allit(cli(g, 'visszavon', naplo_ut(g), 'l1-00001', '--indok', 'x', '--ir'), 0, sor)
    with ideiglenes_repo() as g:
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        commit(g)
        _hamis_naplo(g, dict(fajta='csere', mezo='forditas_hu', regi='masik', uj='HAMIS'))
        _atir(tabla_ut(g), 'masik szoveg', 'HAMIS szoveg')
        _allit(cli(g, 'utomeres', naplo_ut(g)), 1, 'idegen lánc: hamis-00001: tanúkapu: tanu_nelkul',
               'figyelembe vett további láncok: hamis', 'csere: 1, ', 'tanúkapun bukott: 0')
    with ideiglenes_repo() as g:
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        commit(g)
        h = _h('1.', 'second section')
        _hamis_naplo(g, dict(fajta='szarmaztatott', mezo='forras_hash', regi=h, uj='0' * 40))
        _atir(tabla_ut(g), h, '0' * 40)
        _allit(cli(g, 'utomeres', naplo_ut(g)), 1, 'idegen lánc: hamis: visszajátszás:', 'kiváltó nélkül')


def test_w9_masodik_elofordulas():
    """A hash-es második előfordulás megkapja az útmutatást, és hosszabb környezettel bemegy."""
    h = _ch(ALFA)
    with ideiglenes_repo() as g:
        elut = os.path.join(os.path.dirname(g), 'elut.tsv')
        var(*hbeolvaszt(g, [cs('alfa', 'ALFA', '1/2', cella_hash=h), cs('alfa', 'ALFA', tanuk='', cella_hash=h)],
                        '--ir', '--elutasitott', elut), vart=1)
        elotte = pillanat(g)
        _allit(hbeolvaszt(g, [cs('alfa', 'ALFA', cella_hash=h)], '--ir'), 1, 'elavult: ez a csere már be van írva',
               'másik előfordulásáról', 'hosszabb környezettel')
        assert pillanat(g) == elotte
        var(*hbeolvaszt(g, [cs('alfa delta', 'ALFA delta', cella_hash=h)], '--ir'))
        assert ford(g) == 'ALFA beta gamma ALFA delta epsilon', ford(g)


def test_w10_hash_ki_nem_ir_felul():
    with ideiglenes_repo() as g:
        var(*beolvaszt(g, [cs('gamma', 'G')], '--ir'))
        f = csere_fajl(g, [cs('beta', 'B')])
        for cel in (os.path.join(g, 'adat', 'forditasok.tsv'), naplo_ut(g), f):
            elotte, fajl = pillanat(g), B.fajl_bajtok(cel)
            _allit(cli(g, 'hash', f, '--ki', cel), 2, 'nem ír felül')
            assert pillanat(g) == elotte and B.fajl_bajtok(cel) == fajl
        uj = os.path.join(os.path.dirname(g), 'uj.tsv')
        var(*cli(g, 'hash', f, '--ki', uj))
        assert os.path.exists(uj)


def test_w11_eltunt_sor_beirt_csere():
    """Már beírt cserével azonos sor, amelynek a táblasora eltűnt: `elavult`, a többi megy; több sorra illő kulcs a
    fájlnévvel és a sorszámmal áll meg."""
    bdb, h = kulcs('H0001', 'sz1', 'BDB'), _ch('bdb magyar')
    with ideiglenes_repo() as g:
        r = cs('bdb', 'BDB', k=bdb, cella_hash=h)
        var(*hbeolvaszt(g, [r], '--ir'))
        commit(g)
        ut = os.path.join(g, 'adat', 'forditasok.tsv')
        sorok = B.fajl_bajtok(ut).split(b'\n')
        with open(ut, 'wb') as f:
            f.write(b'\n'.join(sorok[:-1] + [x for x in sorok if x.startswith(b'BDB\t')] + sorok[-1:]))
        commit(g)
        elotte = pillanat(g)
        _allit(hbeolvaszt(g, [r], '--ir', lanc='l4'), 2, 'h.tsv 2. sor', '2 sorra illik')
        assert pillanat(g) == elotte
        with open(ut, 'wb') as f:
            f.write(b'\n'.join(x for x in sorok if not x.startswith(b'BDB\t')))
        commit(g)
        elut = os.path.join(os.path.dirname(g), 'elut.tsv')
        _allit(hbeolvaszt(g, [r, cs('beta', 'BETA', cella_hash=_ch(ALFA))], '--ir', '--elutasitott', elut,
                          lanc='l4'), 1, 'elavult=1', 'a sor eltűnt')
        assert ford(g) == ALFA.replace('beta', 'BETA')


def test_w12_beirt_alaki_sor():
    """A már beírt alaki sor újra beadva `elavult`, a többi megy; a jogos második alaki csere bemegy."""
    szoveg = "az 'egy' meg 'egy' szo"
    with ideiglenes_repo() as g:
        _atir(os.path.join(g, 'adat', 'forditasok.tsv'), ALFA, szoveg)
        commit(g)
        alaki = lambda elof: cs("'egy'", '„egy”', elof, tanuk='ALAKI::idezojel', cella_hash=_ch(szoveg))
        elut = os.path.join(os.path.dirname(g), 'elut.tsv')
        var(*hbeolvaszt(g, [alaki('1/2')], '--ir'))
        _allit(hbeolvaszt(g, [alaki('1/2'), cs('szo', 'SZO', cella_hash=_ch(ford(g)))], '--ir', '--elutasitott', elut),
               1, 'elavult=1', 'elavult: ez a csere már be van írva (l1-00001)', 'csere: 1, ')
        assert ford(g) == "az „egy” meg 'egy' SZO", ford(g)
        var(*hbeolvaszt(g, [alaki('1/1')], '--ir'))                       # a második, azonos alaki csere
        assert ford(g) == 'az „egy” meg „egy” SZO', ford(g)
        os.remove(elut)
        _allit(hbeolvaszt(g, [alaki('1/1'), cs('meg', 'MEG', cella_hash=_ch(ford(g)))], '--ir', '--elutasitott', elut),
               1, 'elavult=1', 'csere: 1, ')
        assert ford(g) == 'az „egy” MEG „egy” SZO', ford(g)
        var(*cli(g, 'utomeres', naplo_ut(g)))


def test_v12_nem_commitolt_idegen():
    """Nem commitolt idegen lánc mellett a tanács a commit: se új láncnév, se visszavonás."""
    uzenet = 'a(z) l1 lánc sorai nincsenek commitolva: előbb commitold'
    with ideiglenes_repo() as g:
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        elotte = pillanat(g)
        sorok = [cs('gamma', 'G', cella_hash=_ch(ford(g)))]                 # a mai szöveg hash-e
        for par in (hbeolvaszt(g, sorok, '--ir', lanc='l2'), beolvaszt(g, [cs('gamma', 'G')], '--ir', lanc='l3')):
            ki = _allit(par, 2, uzenet)
            assert 'új láncnévvel' not in ki and 'előbb vond vissza' not in ki, ki
        assert pillanat(g) == elotte
        commit(g)
        var(*beolvaszt(g, [cs('gamma', 'G')], '--ir', lanc='l2'))


def test_v13_jel_szoveg_egyseg():
    """A szakasz másik mezőjét író idegen lánc: az üzenet azt a mezőt nevezi meg, és mondja, hogy egy egység."""
    jel, szoveg = ('1.', '2.', 'jel'), ('second', 'SECOND', 'szoveg')
    for idegen, sajat, hash_alap in ((jel, szoveg, 'second section'), (szoveg, jel, '1.')):
        with ideiglenes_repo() as g:
            var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
            commit(g)
            var(*beolvaszt(g, [_szakasz_csere(idegen[0], idegen[1], 2, idegen[2])], '--ir', lanc='l2'))
            commit(g)
            elotte = pillanat(g)
            sorok = [dict(_szakasz_csere(sajat[0], sajat[1], 2, sajat[2]), cella_hash=_ch(hash_alap)),
                     cs('masik', 'MASIK', k=kulcs('G0001', 'sz2'), cella_hash=_ch('masik szoveg'))]
            ki = _allit(hbeolvaszt(g, sorok, '--ir', '--elutasitott', os.path.join(g, 'elut.tsv')), 2,
                        'a `%s` mezőt írta' % idegen[2], 'egy egység', 'előbb vond vissza: l2-00001')
            assert 'írta ugyanezt a cellát' not in ki and pillanat(g) == elotte, ki


def test_w13_hianyzo_hash():
    with ideiglenes_repo() as g:
        f = csere_fajl(g, [cs('beta', 'B', cella_hash='')], 'x.tsv', H_OSZLOPOK)
        elotte = B.fajl_bajtok(f)
        ki = _allit(cli(g, 'hash', f), 1, 'hiányzó hash: x.tsv 2. sor', 'eltérő (elavult): 0, hiányzó hash: 1')
        assert 'elavult: x.tsv' not in ki and B.fajl_bajtok(f) == elotte, ki


def _atcimkezett(g, elso, tanu, commitolt=True):
    """TAHOT, 1Móz 1:1: A sor H0001, B sor H0002, azonos glosszával; l1 beírja az `elso` cserét, l2 eltolja a címkéket
    (B: H0002 -> H0003, A: H0001 -> H0002)."""
    tabla = 'konkordancia/TAHOT_kivonat.tsv'
    ut = os.path.join(g, *tabla.split('/'))
    sorok = B.fajl_bajtok(ut).decode('utf-8').split('\n')
    ki = []
    for x in sorok[1:3]:
        m = x.split('\t')
        m[1], m[5] = 'H000%d' % (len(ki) + 1), 'in'
        ki.append('\t'.join(m))
    with open(ut, 'wb') as f:
        f.write('\n'.join([sorok[0]] + ki + sorok[3:]).encode('utf-8'))
    commit(g)
    var(*beolvaszt(g, [elso], '--ir'))
    commit(g)
    csere = [cs(a, b, tabla=tabla, k='Igehely=1Móz 1:1|Strong-szám=%s' % a, mezo='Rövid jelentés', tanuk=tanu)
             for a, b in (('H0002', 'H0003'), ('H0001', 'H0002'))]
    szotok = [m.split('\t')[4] for m in ki]
    for r, sz in zip(csere, reversed(szotok)):
        r.update(k='', kulcs='Igehely=1Móz 1:1|Szótő=%s' % sz, mezo='Strong-szám')
    var(*beolvaszt(g, csere, '--ir', lanc='l2'))
    if commitolt:
        commit(g)
    return tabla


CIMKE_TANU = 'KAROLI::1Móz 1:1::igazol::Kezdetben ;; BDB::H0001::igazol::angol'


def test_v14_atcimkezett_kulcs_visszavonas():
    """A régi kulcs ma egy másik sorra illik: a visszavonás után is mindkét lánc mérhető és visszavonható."""
    with ideiglenes_repo() as g:
        elso = cs('in', 'IN', tabla='konkordancia/TAHOT_kivonat.tsv', k='Igehely=1Móz 1:1|Strong-szám=H0002',
                  mezo='Rövid jelentés', tanuk=CIMKE_TANU)
        _atcimkezett(g, elso, CIMKE_TANU)
        mer(g, 'l1', 'l2')
        vissza(g, 'l1-00001')
        mer(g, 'l1', 'l2')
        vissza(g, 'l2-00002')
        vissza(g, 'l2-00001')
        mer(g, 'l1', 'l2')


def test_v15_atcimkezett_kulcs_uj_csere():
    """Átcímkézett tábla után a meglévő láncba adott csere nem íródhat a kulcs régi sorába: megáll; új lánccal a mai sorba
    megy. Nem commitolt átcímkézésnél új lánccal is megáll."""
    o = B.CSERE_OSZLOPOK + ('cella_hash',)
    for commitolt in (True, False):
        with ideiglenes_repo() as g:
            tabla = _atcimkezett(g, cs('beta', 'BETA'), CIMKE_TANU, commitolt)
            k_uj, k_b = 'Igehely=1Móz 1:1|Strong-szám=H0002', 'Igehely=1Móz 1:1|Strong-szám=H0003'
            r = cs('in', 'IN', tabla=tabla, k=k_uj, mezo='Rövid jelentés', tanuk=CIMKE_TANU,
                   cella_hash=B.cella_hash('in'))
            elotte = pillanat(g)
            for oszlopok in (o, B.CSERE_OSZLOPOK):
                for lanc in ('l1',) if commitolt else ('l1', 'l3'):
                    kod, ki = cli(g, 'beolvaszt', csere_fajl(g, [r], oszlopok=oszlopok), '--lanc', lanc, '--ir')
                    var(kod, ki, 2)
                    assert 'a kulcs oszlopát idegen lánc átírta (l2-0000' in ki and pillanat(g) == elotte, ki
                    assert ('előbb commitold' in ki) == (not commitolt), ki
            if commitolt:
                var(*beolvaszt(g, [r], '--ir', lanc='l3'))
                assert cella(g, tabla, k_uj, 'Rövid jelentés') == 'IN' and cella(g, tabla, k_b, 'Rövid jelentés') == 'in'
                mer(g, 'l1', 'l2', 'l3')


def test_v16_nem_commitolt_meglevo_lanc():
    """Meglévő láncnál a commit után új láncnév kell: a tanács ezt is mondja, és a tanácsolt út járható."""
    with ideiglenes_repo() as g:
        var(*beolvaszt(g, [cs('masik', 'MASIK', k=kulcs('G0001', 'sz2'))], '--ir', lanc='l2'))
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        kod, ki = beolvaszt(g, [cs('gamma', 'GAMMA')], '--ir', lanc='l2')
        var(kod, ki, 2)
        assert 'előbb commitold; utána a csere új láncnévvel' in ki and 'l1-00001' in ki, ki
        commit(g)
        var(*beolvaszt(g, [cs('gamma', 'GAMMA')], '--ir', lanc='l3'))
        mer(g, 'l1', 'l2', 'l3')


def _ket_cimke(g):
    """TAHOT, 1Móz 1:1: A sor H0001, B sor H0002, mindkettő glosszája `in`; -> (tábla, {A, B: Szótő szerinti kulcs})."""
    tabla = 'konkordancia/TAHOT_kivonat.tsv'
    ut = os.path.join(g, *tabla.split('/'))
    sorok = B.fajl_bajtok(ut).decode('utf-8').split('\n')
    allando = {}
    for i, nev in ((1, 'A'), (2, 'B')):
        m = sorok[i].split('\t')
        m[1], m[5] = 'H000%d' % i, 'in'
        sorok[i] = '\t'.join(m)
        allando[nev] = 'Igehely=1Móz 1:1|Szótő=%s' % m[4]
    with open(ut, 'wb') as f:
        f.write('\n'.join(sorok).encode('utf-8'))
    commit(g)
    return tabla, allando


def _strong(szam):
    return 'Igehely=1Móz 1:1|Strong-szám=%s' % szam


def test_x1_kulcsoszlop_egy_fajlban():
    """Ha a fájl egy kulcsoszlopot is átír, a rá épülő kulcsú sor megáll: különben a B sorra készült csere az A sorba
    íródna, érvényes hash-sel, zöld utóméréssel."""
    with ideiglenes_repo() as g:
        tabla, allando = _ket_cimke(g)

        def atir(nev, a, b, **t):
            return cs(a, b, tabla=tabla, k=allando[nev], mezo='Strong-szám', **dict(dict(tanuk=CIMKE_TANU), **t))

        def glossza(kulcs_, **t):
            return cs('in', 'IN', tabla=tabla, k=kulcs_, mezo='Rövid jelentés', tanuk=CIMKE_TANU, **t)
        b3, a2 = atir('B', 'H0002', 'H0003'), atir('A', 'H0001', 'H0002')
        elotte = pillanat(g)
        bukik = [
            [b3, a2, glossza(_strong('H0002'))],                    # a fájl előtti kulcs, amely utána az A sorra illik
            [b3, a2, glossza(_strong('H0003'))],                    # az átírás utáni kulcs
            [glossza(_strong('H0002')), b3, a2],                    # a sorrend nem számít
            [a2, glossza('Strong-szám=H0002|Szótő=' + allando['A'].split('=')[-1])],
            [dict(b3, tanuk=''), glossza(_strong('H0002'))],        # az elutasított átíró sor is számít
        ]
        o = B.CSERE_OSZLOPOK + ('cella_hash',)
        for sorok in bukik:
            hash_sel = [dict(r, cella_hash=_ch('in' if r['mezo'] != 'Strong-szám' else r['regi'])) for r in sorok]
            for oszlopok, s in ((B.CSERE_OSZLOPOK, sorok), (o, hash_sel)):
                kod, ki = cli(g, 'beolvaszt', csere_fajl(g, s, oszlopok=oszlopok), '--lanc', 'l1', '--ir',
                              '--elutasitott', os.path.join(os.path.dirname(g), 'elut.tsv'))
                var(kod, ki, 2)
                assert 'a kulcs `Strong-szám` oszlopát ugyanitt' in ki and 'külön fájlban' in ki, ki
                assert pillanat(g) == elotte
            # a --terv mód a teljes mappára, fájlhatáron át is
            mappa = os.path.join(os.path.dirname(g), 'terv')
            shutil.rmtree(mappa, ignore_errors=True)
            os.makedirs(mappa)
            for n, r in enumerate(hash_sel):
                csere_fajl(g, [dict(r, tanuk=CIMKE_TANU, dontes='csere', csoport='x')],
                           os.path.join('terv', '%d.tsv' % n), TERV_OSZLOPOK + ('cella_hash',))
            rendben, ki = terv_ellenoriz(mappa, g)
            assert not rendben and 'ugyanitt a(z)' in '\n'.join(ki), ki
        # nem érintkező kulcs mehet; a két fájlra bontott út a szándékolt sorba ír
        var(*beolvaszt(g, [b3, glossza(_strong('H0001'))], '--ir'))
        assert cella(g, tabla, allando['A'], 'Rövid jelentés') == 'IN'
        var(*beolvaszt(g, [glossza(_strong('H0003'))], '--ir'))
        assert cella(g, tabla, allando['B'], 'Rövid jelentés') == 'IN'
        mer(g, 'l1')


def test_x2_atirt_kulcs_ujra_beadva():
    """A már beírt (hash-sel elavult) átíró sor kiesik, de a vele beadott, régi kulcsú sort akkor is megállítja."""
    with ideiglenes_repo() as g:
        tabla, allando = _ket_cimke(g)
        r = [cs(a, b, tabla=tabla, k=allando[nev], mezo='Strong-szám', tanuk=CIMKE_TANU, cella_hash=_ch(a))
             for nev, a, b in (('B', 'H0002', 'H0003'), ('A', 'H0001', 'H0002'))]
        var(*hbeolvaszt(g, r, '--ir'))
        elotte = pillanat(g)
        kod, ki = hbeolvaszt(g, r + [cs('in', 'IN', tabla=tabla, k=_strong('H0002'), mezo='Rövid jelentés',
                                        tanuk=CIMKE_TANU, cella_hash=_ch('in'))], '--ir')
        var(kod, ki, 2)
        assert 'ugyanitt' in ki and pillanat(g) == elotte, ki


def test_x3_mar_beirt_masik_sorban():
    """Átcímkézés után a másik sor azonos szövegű, jogos cseréje nem „már be van írva”; a valódi ismétlés igen."""
    with ideiglenes_repo() as g:
        r = cs('in', 'IN', tabla='konkordancia/TAHOT_kivonat.tsv', k=_strong('H0002'), mezo='Rövid jelentés',
               tanuk=CIMKE_TANU)
        tabla = _atcimkezett(g, r, CIMKE_TANU)              # l1 a B sort írta, utána a H0002 az A sor kulcsa
        assert cella(g, tabla, _strong('H0002'), 'Rövid jelentés') == 'in'
        o = B.CSERE_OSZLOPOK + ('cella_hash',)
        var(*cli(g, 'beolvaszt', csere_fajl(g, [dict(r, cella_hash=_ch('in'))], oszlopok=o), '--lanc', 'l3', '--ir'))
        assert cella(g, tabla, _strong('H0002'), 'Rövid jelentés') == 'IN'
        mer(g, 'l1', 'l2', 'l3')
        kod, ki = beolvaszt(g, [r], '--ir', lanc='l3')
        var(kod, ki, 2)
        assert 'már be van írva (l3-00001)' in ki, ki


BSZ_ = 'adat/bdb_szakaszok.tsv'
BSZ_K = 'strong=H0001|sorszam=1'
G_ = '\u05f3'
BDB_SZOVEG = 'father %sבנה Gen 1:1, ד %sבנה end' % (G_, G_)


def _bdb_repo(g):
    """A tesztrepóba BDB-szakasztábla kerül, a fordítássor hash-e a szakaszé."""
    _ir(g, BSZ_, [_sor('strong', 'sorszam', 'jel', 'szoveg'), _sor('H0001', '1', '', BDB_SZOVEG),
                  _sor('H0001', '2', '', 'other section')])
    _atir(os.path.join(g, *F_.split('/')), _h('', 'bdb section'), _h('', BDB_SZOVEG))


def _mert_repo(g, *sorok, naplo='mérés: 990/1000; fajta 595/600; vak 50/50; gyenge 13/15; 97/100; 49/49; 48/50'):
    """Mért módszerek jegyzéke, mérési naplóval, szkripttel és eredménytáblával; a sorok az alapsortól térnek el."""
    if not os.path.exists(os.path.join(g, *BSZ_.split('/'))):
        _bdb_repo(g)
    _ir(g, 'naplok/M/naplo.md', [naplo])
    _ir(g, 'naplok/M/szkript.py', ['# teszt'])
    _ir(g, 'naplok/M/eredmeny.tsv', [_sor('kulcs', 'alak')] + [_sor(k, 'section') for k in (BSZ_K, 'h1')])
    alap = dict(nev='M1', csalad='m1', magaban='nem', magaban_eleg='-', tabla=BSZ_, mezo='szoveg', hibafajta='teszt',
                jel='-', kuszob='98', ut='naplok/M/eredmeny.tsv', kulcs_oszlop='kulcs', idezet_oszlopok='alak',
                szkript='naplok/M/szkript.py', meres_naplo='naplok/M/naplo.md', helyes='990', osszes='1000',
                fajta_helyes='595', fajta_osszes='600', vak_helyes='50', vak_osszes='50', megjegyzes='teszt')
    _ir(g, B.MERT_UT, [_sor(*B.MERT_OSZLOPOK)] + [_sor(*(dict(alap, **s)[o] for o in B.MERT_OSZLOPOK)) for s in sorok])


KAROLI_T = 'KAROLI::1Móz 1:1::igazol::Kezdetben'
MAGABAN = dict(magaban='igen', magaban_eleg='D62: teszt | 2026-12-22 | „elég”')


def _itelet(g, tanuk, **t):
    return B.tanu_itelet(dict(cs('father', 'FATHER', tabla=BSZ_, k=BSZ_K, mezo='szoveg', tanuk=tanuk), **t),
                         B.Jegyzek.betolt(g), g)


def _okkod(g, tanuk, **t):
    return B.okkod(_itelet(g, tanuk, **t)[1])


def test_y1_mert_tanu():
    """A mért tanú a két tanú egyike; mérés, vak minta, 98% (a hibafajtán is), arány és hatókör nélkül elutasítva."""
    jo = 'M1@99.1::h1::igazol::section'
    ketto = jo + ' ;; ' + KAROLI_T
    with ideiglenes_repo() as g:
        _mert_repo(g, {})
        assert _itelet(g, ketto) == (True, 'rendben'), _itelet(g, ketto)
        assert _okkod(g, jo) == 'egytanus'                                          # magában nem elég
        assert _okkod(g, jo + ' ;; SECE_H::H0001::igazol::angol') == 'nincs_szerkesztett'
        assert _okkod(g, ketto.replace('section', 'nincs ilyen')) == 'idezet_nincs_meg'
        assert _okkod(g, ketto + ' ;; TAHOT::1Móz 1:1::cafol::x') == 'ellentmondo'
        assert _okkod(g, ketto.replace('igazol', 'cafol', 1)) == 'ellentmondo'
        for arany in ('M1', 'M1@', 'M1@99.2', 'M1@99', 'M1@99.17'):                 # 595/600 = 99,16…%, lefelé
            assert _okkod(g, ketto.replace('M1@99.1', arany)) == 'mert_arany', arany
        for rossz in ('M9@99.1', 'KAROLI@99.1'):
            assert _okkod(g, ketto.replace('M1@99.1', rossz)) == 'tanu_ismeretlen', rossz
        for t in (dict(ok='mas'), dict(mezo='jel'), dict(tabla='adat/bdb_mas.tsv')):
            assert _okkod(g, ketto, **t) == 'mert_hatokor', t
        # végig a CLI-n: írás, utómérés, és a jegyzék későbbi átírása a naplót is elbuktatja
        commit(g)
        var(*beolvaszt(g, [cs('father', 'FATHER', tabla=BSZ_, k=BSZ_K, mezo='szoveg', tanuk=ketto)], '--ir'))
        mer(g, 'l1')
        _mert_repo(g, dict(fajta_helyes='13', fajta_osszes='15'))
        kod, ki = cli(g, 'utomeres', naplo_ut(g))
        assert kod == 1 and 'mert_arany_alacsony' in ki, ki
        # hiányzó mérés
        for t in [{o: '-'} for o in ('ut', 'szkript', 'meres_naplo')] + \
                [{a: '-', b: '-'} for a, b in B.MERT_SZAMPAROK] + \
                [dict(szkript='naplok/M/nincs.py'), dict(ut='naplok/M/nincs.tsv'), dict(meres_naplo='naplok/M/x.md'),
                 dict(helyes='991'), dict(fajta_helyes='594'), dict(vak_helyes='49'), dict(helyes='99', osszes='100')]:
            _mert_repo(g, t)
            assert _okkod(g, ketto) == 'mert_nincs_meres', (t, _itelet(g, ketto))
        # a teljes anyagon jó, a hibafajtán 13/15: elutasítva; és fordítva is
        for t in (dict(fajta_helyes='13', fajta_osszes='15'), dict(helyes='97', osszes='100')):
            _mert_repo(g, t)
            assert _okkod(g, ketto) == 'mert_arany_alacsony', t
        for t in (dict(vak_helyes='49', vak_osszes='49'), dict(vak_helyes='48', vak_osszes='50')):
            _mert_repo(g, t)
            assert _okkod(g, ketto) == 'mert_vak', t
        _mert_repo(g, dict(jel='kikovetkeztetett'))
        assert _okkod(g, ketto) == 'mert_jel' and _itelet(g, ketto, indok='kikovetkeztetett: x')[0]
        # a határ: pontosan 98% elég, egy hellyel kevesebb nem
        for db, vart in ((588, 'rendben'), (587, 'mert_arany_alacsony')):
            _mert_repo(g, dict(fajta_helyes=str(db)), naplo='990/1000 50/50 %d/600' % db)
            assert _okkod(g, ketto.replace('99.1', '98.0')) == vart, db


def test_y2_ket_gyenge_modszer():
    """Két 98% alatti módszer magától nem adódik össze; az együttes sor a saját mért számpárjával tanú."""
    with ideiglenes_repo() as g:
        gyenge = dict(fajta_helyes='13', fajta_osszes='15')
        _mert_repo(g, dict(gyenge, nev='GY1', csalad='gy1'), dict(gyenge, nev='GY2', csalad='gy2'),
                   dict(nev='GY1_GY2', csalad='gy'))
        egyik, masik = 'GY1@86.6::h1::igazol::section', 'GY2@86.6::h1::igazol::section'
        for t in (egyik + ' ;; ' + masik, egyik + ' ;; ' + masik + ' ;; ' + KAROLI_T):
            assert _okkod(g, t) == 'mert_arany_alacsony', t
        assert _itelet(g, 'GY1_GY2@99.1::h1::igazol::section ;; ' + KAROLI_T)[0]


def test_y3_magaban_eleg():
    """Egyetlen mért tanú csak kimondott szerkesztői döntéssel, a BDB-n elég; mérés, vak minta és `cafol` itt is köt."""
    egy = 'M1@99.1::%s::igazol::section' % BSZ_K
    with ideiglenes_repo() as g:
        _mert_repo(g, MAGABAN)
        assert _itelet(g, egy) == (True, 'rendben'), _itelet(g, egy)
        assert _itelet(g, egy, kulcs='sorszam=1|strong=H0001')[0]
        # az eredménytábla egy másik helye nem jogosít erre a sorra
        assert _okkod(g, egy.replace(BSZ_K, 'h1')) == 'mert_hatokor'
        assert _okkod(g, egy, kulcs='strong=H0001|sorszam=2') == 'mert_hatokor'
        assert _okkod(g, egy, ok='mas') == 'mert_hatokor'
        assert _okkod(g, egy + ' ;; TAHOT::1Móz 1:1::cafol::x') == 'ellentmondo'
        assert _okkod(g, egy.replace('section', 'nincs ilyen')) == 'idezet_nincs_meg'
        _mert_repo(g, dict(MAGABAN, vak_helyes='49', vak_osszes='49'))
        assert _okkod(g, egy) == 'mert_vak'
        _mert_repo(g, dict(MAGABAN, fajta_helyes='13', fajta_osszes='15'))
        assert _okkod(g, egy) == 'mert_arany_alacsony'
        # küszöb nélküli sor (a BDB verses tanúja): a mérés akkor is kötelező
        _mert_repo(g, dict(MAGABAN, kuszob='-', fajta_helyes='13', fajta_osszes='15'))
        assert _itelet(g, egy.replace('99.1', '86.6'))[0]
        _mert_repo(g, dict(MAGABAN, kuszob='-', fajta_helyes='-', fajta_osszes='-'))
        assert _okkod(g, egy) == 'mert_nincs_meres'
        # hibás jegyzéksor: a jegyzék be sem töltődik
        for t, resz in ((dict(magaban='igen'), 'szerkesztői döntésre'),
                        (dict(MAGABAN, magaban_eleg='D62: teszt'), 'szerkesztői döntésre'),
                        (dict(MAGABAN, magaban='nem'), 'szerkesztői döntésre'),
                        (dict(MAGABAN, tabla=F_, mezo='forditas_hu'), 'csak a BDB'),
                        (dict(kuszob='-'), 'a küszöb 98'), (dict(kuszob='90'), 'a küszöb 98'),
                        (dict(nev='TAHOT'), 'foglalt név'), (dict(hibafajta='a,b'), 'egyetlen hibafajta'),
                        (dict(helyes='1001'), 'hibás számpár'), (dict(vak_osszes='-'), 'hibás számpár'),
                        (dict(ut='../x.tsv'), 'a repó gyökeréhez'), (dict(jel=''), 'üres mező'),
                        (dict(idezet_oszlopok='kulcs'), 'nem idézhető')):
            _mert_repo(g, t)
            _hiba_varhato(lambda: B.Jegyzek.betolt(g), resz)


def test_y3h_tipusonkenti_kuszob():
    """Az angol BDB új soraira fajtánkénti korlát; 98 alatt rontássor is kell, legfeljebb 1 rontással."""
    assert B.MERT_FAJTA_KUSZOB == {'rovidites_jel': 90, 'kotojel': 90, 'kodtoredek': 90, 'szorend': 95,
                                   'betucsere': 95, 'kieses': 95, 'egyeb': 95, 'igehely': 98}
    assert (B.MERT_KUSZOB, B.MERT_VAK_MIN, B.MERT_RONTAS_MAX) == (98, 50, 1)

    def futtat(g, fajta, kuszob, vak, fajta_db=None, teljes=990, rontas='1'):
        fajta_db = vak if fajta_db is None else fajta_db
        naplo = '%d/1000 %d/60 %d/60' % (teljes, fajta_db, vak)
        if rontas is not None:
            naplo += '\n' + _sor('rontas:', 'M1', '%d/60' % vak, rontas)
        _mert_repo(g, dict(hibafajta=fajta, kuszob=str(kuszob), helyes=str(teljes), fajta_helyes=str(fajta_db),
                           fajta_osszes='60', vak_helyes=str(vak), vak_osszes='60'), naplo=naplo)
        arany = '%d.%d' % divmod(fajta_db * 1000 // 60, 10)
        return _okkod(g, 'M1@%s::h1::igazol::section ;; %s' % (arany, KAROLI_T), ok=fajta)

    with ideiglenes_repo() as g:
        for fajta, kuszob in B.MERT_FAJTA_KUSZOB.items():
            hatar = {90: 54, 95: 57, 98: 59}[kuszob]
            assert futtat(g, fajta, kuszob, hatar) == 'rendben', fajta
            assert futtat(g, fajta, kuszob, hatar - 1) == 'mert_vak', fajta
            assert futtat(g, fajta, kuszob, hatar, fajta_db=hatar - 1) == 'mert_arany_alacsony', fajta
            assert futtat(g, fajta, kuszob, hatar, teljes=kuszob * 10 - 1) == 'mert_arany_alacsony', fajta
        # rontás: 0 és 1 elég, 2 nem; hiányzó, hibás, idegen mintájú vagy kettőzött sor sem
        assert futtat(g, 'kotojel', 90, 54, rontas='0') == 'rendben'
        assert futtat(g, 'kotojel', 90, 54, rontas='2') == 'mert_vak'
        for rontas in (None, '', '-', '1\n' + _sor('rontas:', 'M1', '54/60', '0')):
            assert futtat(g, 'kotojel', 90, 54, rontas=rontas) == 'mert_nincs_meres', rontas
        assert futtat(g, 'kotojel', 90, 54, rontas=None) == 'mert_nincs_meres'
        _mert_repo(g, dict(hibafajta='kotojel', kuszob='90', fajta_helyes='54', fajta_osszes='60', vak_helyes='54',
                           vak_osszes='60'), naplo='990/1000 54/60\n' + _sor('rontas:', 'M1', '55/60', '0'))
        assert _okkod(g, 'M1@90.0::h1::igazol::section ;; ' + KAROLI_T, ok='kotojel') == 'mert_nincs_meres'
        # a 98-as sor változatlan: a fajta korlátja nem lazít rajta, és rontássor sem kell hozzá
        assert futtat(g, 'kotojel', 98, 57, rontas=None) == 'mert_vak'
        assert futtat(g, 'kotojel', 98, 59, rontas=None) == 'rendben'
        # a fajtához nem tartozó küszöb, és más tábla: a jegyzék be sem töltődik
        for t in (dict(hibafajta='kotojel', kuszob='95'), dict(hibafajta='szorend', kuszob='90'),
                  dict(hibafajta='igehely', kuszob='95'), dict(hibafajta='teszt', kuszob='95'),
                  dict(hibafajta='kotojel', kuszob='89'),
                  dict(hibafajta='kotojel', kuszob='90', tabla='konkordancia/SECE_G_teljes.tsv'),
                  dict(hibafajta='kotojel', kuszob='90', mezo='jel')):
            _mert_repo(g, t)
            _hiba_varhato(lambda: B.Jegyzek.betolt(g), 'a küszöb')
        # magyar pár: csak azonos mérésű angol alapsorral, és az angol rontássorát használja
        alap = dict(MAGABAN, hibafajta='kotojel', kuszob='90', fajta_helyes='54', fajta_osszes='60',
                    vak_helyes='54', vak_osszes='60')
        naplo = '990/1000 54/60\n' + _sor('rontas:', 'M1', '54/60', '1')
        for magaban in (alap, dict(alap, magaban='nem', magaban_eleg='-')):
            hu = dict(magaban, nev='M1_HU', tabla=F_, mezo='forditas_hu')
            _mert_repo(g, magaban, hu, naplo=naplo)
            j = B.Jegyzek.betolt(g)
            kulcs = 'szotar=BDB|strong=H0001'
            sor = dict(tabla=F_, mezo='forditas_hu', ok='kotojel', kulcs=kulcs, indok='')
            assert j.mert_baj(j.tanuk['M1_HU'], kulcs, '90.0', sor) is None
            for rossz in ((hu,), (dict(magaban, kuszob='98'), hu)):
                _mert_repo(g, *rossz, naplo=naplo)
                _hiba_varhato(lambda: B.Jegyzek.betolt(g), 'párja')


@contextlib.contextmanager
def _visszaallit_vak(sha):
    try:
        yield
    finally:
        B.LSJ_VAK_SHA1 = sha


def _lsj_vak_ir(g, sorok):
    """Teszt-ítéletfájl a `(csoport, strong, ítélet)` sorokból; a lenyomata (a `LSJ_VAK_SHA1` alakjában)."""
    _ir(g, B.LSJ_VAK_UT, ['# teszt', _sor('tetel', 'csoport', 'strong', 'perseus_itelet')] +
        [_sor('T', *x) for x in sorok])
    par = sorted('%s\t%s' % x[1:] for x in sorok if not x[0].startswith('ep_'))
    return hashlib.sha1('\n'.join(par).encode('utf-8')).hexdigest()


def test_y3b_lsj_perseus_magaban():
    """Magában elég a Perseus mért tanú az LSJ-n is, de csak a 292 pótolt szócikkre; a küszöbök változatlanok."""
    LSJ = 'konkordancia/LSJ_teljes.tsv'
    eredeti_vak = B.LSJ_VAK_SHA1
    with ideiglenes_repo() as g, _visszaallit_vak(eredeti_vak):
        os.makedirs(os.path.join(g, 'adat'), exist_ok=True)
        B.LSJ_VAK_SHA1 = _lsj_vak_ir(g, [('gepi', 'G0153', 'sajat')])    # más módszer sora: a rendes feltételek élnek
        lista = os.path.join(g, *B.LSJ_LISTA_UT.split('/'))
        shutil.copyfile(os.path.join(GYOKER, *B.LSJ_LISTA_UT.split('/')), lista)
        benne, kivul = 'G0089', 'G0002'                             # perseus_csere, ill. nincs_szocikk
        _ir(g, LSJ, [_sor('Strong_padded', 'Strong_eredeti', 'Teljes_szocikk'),
                     _sor(benne, 'x', 'angol'), _sor(kivul, 'x', 'angol')])
        lsj_sor = dict(MAGABAN, nev='PERSEUS_XML', csalad='perseus', tabla=LSJ, mezo='Teljes_szocikk')

        def jegyzek(**t):
            _mert_repo(g, dict(lsj_sor, **t))
            _ir(g, 'naplok/M/eredmeny.tsv', [_sor('kulcs', 'alak')] +
                [_sor('Strong_padded=' + s, 'section') for s in (benne, kivul)])

        def itelet(strong=benne, tobbi='', tabla=LSJ, tanu=None, **s):
            k = 'Strong_padded=' + strong
            tanuk = (tanu or 'PERSEUS_XML@99.1::%s::igazol::section' % k) + tobbi
            r = cs('angol', 'ANGOL', tabla=tabla, k=k, mezo='Teljes_szocikk', tanuk=tanuk)
            return B.tanu_itelet(dict(r, **s), B.Jegyzek.betolt(g), g)

        def okkod(*a, **t):
            return B.okkod(itelet(*a, **t)[1])
        jegyzek()
        assert itelet() == (True, 'rendben'), itelet()
        assert okkod(kivul) == 'tanu_nelkul'                        # a 292-n kívüli szócikk
        assert okkod(tabla='konkordancia/SECE_G_teljes.tsv') == 'mert_hatokor'                       # más tábla
        assert okkod(tanu='LSJ::%s::igazol::angol' % benne) == 'tanu_nelkul'                         # más (nem mért) tanú
        assert okkod(tobbi=' ;; TAHOT::1Móz 1:1::cafol::x') == 'ellentmondo'
        jegyzek(vak_helyes='49', vak_osszes='49')
        assert okkod() == 'mert_vak'
        jegyzek(fajta_helyes='13', fajta_osszes='15')
        assert okkod() == 'mert_arany_alacsony'
        jegyzek(helyes='97', osszes='100')
        assert okkod() == 'mert_arany_alacsony'
        for t in (dict(nev='M1'), dict(kuszob='-'), dict(mezo='jel'), dict(tabla='konkordancia/SECE_G_teljes.tsv')):
            jegyzek(**t)
            _hiba_varhato(lambda: B.Jegyzek.betolt(g), 'csak a BDB')
        jegyzek(csalad='m1')
        _hiba_varhato(lambda: B.Jegyzek.betolt(g), 'családja `perseus`')
        jegyzek()
        with open(lista, 'a', encoding='utf-8', newline='\n') as f:    # a lista nem bővíthető csendben
            f.write(_sor(kivul, 'perseus_csere') + '\n')
        _hiba_varhato(itelet, '292 kulcstól')
        with open(os.path.join(GYOKER, *B.LSJ_LISTA_UT.split('/')), encoding='utf-8') as f:
            eredeti = f.read()
        for regi, uj in (('gepi_lemma_egyezes', 'dontes_pontos'), ('perseus_szulo', 'perseus_csere')):   # modszer, tipus
            sorok = eredeti.split('\n')
            n = next(i for i, x in enumerate(sorok) if regi in x.split('\t') and x.split('\t')[1].startswith('perseus_'))
            sorok[n] = '\t'.join(uj if x == regi else x for x in sorok[n].split('\t'))
            with open(lista, 'w', encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(sorok))
            _hiba_varhato(itelet, '292 kulcstól')


def test_y3c_lsj_vak_itelet():
    """Teljesen megítélt módszernél az 50 alatti minta és a 98% alatti arány elég, de csak a „jó” sorra; hiányos ítéletnél a
    rendes feltételek élnek."""
    LSJ = 'konkordancia/LSJ_teljes.tsv'
    pontos_jo, gepi = 'G0111', 'G0153'                              # dontes_pontos; megítélt gepi sor (60/181: hiányos)
    with ideiglenes_repo() as g:
        os.makedirs(os.path.join(g, 'adat'), exist_ok=True)
        lista = os.path.join(g, *B.LSJ_LISTA_UT.split('/'))
        shutil.copyfile(os.path.join(GYOKER, *B.LSJ_LISTA_UT.split('/')), lista)
        with open(lista, encoding='utf-8') as f:
            sorok = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
        d = [dict(zip(sorok[0], x)) for x in sorok[1:]]
        pontos = [x['strong'] for x in d if x['modszer'] == 'dontes_pontos' and x['tipus'].startswith('perseus_')]
        assert len(pontos) == 54 and pontos_jo in pontos
        gyenge = dict(MAGABAN, nev='PERSEUS_XML', csalad='perseus', tabla=LSJ, mezo='Teljes_szocikk',
                      vak_helyes='49', vak_osszes='49', fajta_helyes='13', fajta_osszes='15')
        _ir(g, LSJ, [_sor('Strong_padded', 'Strong_eredeti', 'Teljes_szocikk')])
        _mert_repo(g, gyenge)

        def itelet_fajl(kulcsok):
            return _lsj_vak_ir(g, [('dontes_pontos', k, 'vegyes' if k in B.LSJ_NEM_JO else 'sajat') for k in kulcsok] +
                               [('gepi', gepi, 'sajat')])

        def mas_uton(strong):
            """Két független tanúval, Perseus nélkül."""
            r = cs('angol', 'ANGOL', tabla=LSJ, k='Strong_padded=' + strong, mezo='Teljes_szocikk',
                   tanuk='TAHOT::1Móz 1:1::igazol::%s ;; KAROLI::1Móz 1:1::igazol::Kezdetben' % BRESIT)
            return B.tanu_itelet(r, B.Jegyzek.betolt(g), g)

        def itelet(strong):
            _ir(g, 'naplok/M/eredmeny.tsv', [_sor('kulcs', 'alak'), _sor('Strong_padded=' + strong, 'section')])
            k = 'Strong_padded=' + strong
            r = cs('angol', 'ANGOL', tabla=LSJ, k=k, mezo='Teljes_szocikk',
                   tanuk='PERSEUS_XML@86.6::%s::igazol::section' % k)
            return B.tanu_itelet(r, B.Jegyzek.betolt(g), g)

        eredeti = B.LSJ_VAK_SHA1
        try:
            _hiba_varhato(lambda: itelet(pontos_jo), 'vak ítéletei hiányoznak')     # hiányzó ítéletfájl a 292 kulcson: hiba
            _mert_repo(g, dict(gyenge, vak_helyes='50', vak_osszes='50', fajta_helyes='50', fajta_osszes='50'))
            _hiba_varhato(lambda: itelet(pontos_jo), 'vak ítéletei hiányoznak')     # jó arányokkal is
            for k in B.LSJ_NEM_JO:                                  # a két nem jó sor ítéletfájl nélkül sem megy be
                assert B.okkod(itelet(k)[1]) == 'mert_vak' and 'semmilyen úton' in itelet(k)[1], itelet(k)
                assert B.okkod(mas_uton(k)[1]) == 'mert_vak', mas_uton(k)
            assert mas_uton(pontos_jo) == (True, 'rendben'), mas_uton(pontos_jo)
            _mert_repo(g, gyenge)
            B.LSJ_VAK_SHA1 = itelet_fajl(pontos)
            assert itelet(pontos_jo) == (True, 'rendben'), itelet(pontos_jo)
            for k in ('G1390', 'G1650'):
                assert B.okkod(itelet(k)[1]) == 'mert_vak' and 'nem „jó”' in itelet(k)[1], itelet(k)
            assert B.okkod(itelet(gepi)[1]) == 'mert_vak'           # hiányosan megítélt módszer
            B.LSJ_VAK_SHA1 = itelet_fajl([k for k in pontos if k != 'G0124'])
            assert B.okkod(itelet(pontos_jo)[1]) == 'mert_vak'      # egy sor ítélete hiányzik: rendes feltételek
            _mert_repo(g, dict(gyenge, vak_helyes='50', vak_osszes='50'))
            assert B.okkod(itelet(pontos_jo)[1]) == 'mert_arany_alacsony'
            _mert_repo(g, dict(gyenge, fajta_helyes='-', fajta_osszes='-'))
            B.LSJ_VAK_SHA1 = itelet_fajl(pontos)
            assert B.okkod(itelet(pontos_jo)[1]) == 'mert_nincs_meres'       # a mérés továbbra is kötelező
            _mert_repo(g, gyenge)
            B.LSJ_VAK_SHA1 = eredeti                                # a fájl eltér a jóváhagyottól
            _hiba_varhato(lambda: itelet(pontos_jo), 'vak ítéletei eltérnek')
        finally:
            B.LSJ_VAK_SHA1 = eredeti


def test_s1_sajat_sornaplo():
    """A saját sornaplót az őrző teszt méri: létezik, be van kötve és zöld; hiányuk és a fajta nélküli vagy ismeretlen
    fajtájú napló bukik."""
    orzo = 'eszkozok/teszt_versmegf_javitas.py'
    with ideiglenes_repo() as g:
        sha = _git(g, 'rev-parse', 'HEAD')
        def naplo(fejlec, lanc='versszam', tabla='konkordancia/Karoli_versmegfeleltetes.tsv', mappa='versszam'):
            sor = _sor(lanc + '-00001', lanc, 'csere', tabla, 'igehely_karoli=1Kir 4:21', 'igehely_mt', '0', '', '5:1',
                       'x', 'KJV_STRONGS::1Kir 4:21::igazol::0.9', 'i', 'manual', '')
            _ir(g, 'naplok/BEOLVASZTAS/%s/naplo.tsv' % mappa, [
                '%s | lanc=%s | alap=%s | fogyasztó nem olvassa%s' % (B.NAPLO_CIM, lanc, sha, fejlec),
                _sor(*B.NAPLO_OSZLOPOK), sor])

        def fut():
            return cli(g, 'utomeres', naplo_ut(g, 'versszam'))

        def bekot(*tesztek):
            _ir(g, B.VEDELEM_UT, ['TESZTEK = %r' % (tesztek,)])
        jo = ' | fajta=sajat_sornaplo | orzo=' + orzo
        naplo(jo)
        _ir(g, orzo, ['raise SystemExit(0)'])
        bekot(orzo)
        var(*fut())
        assert 'az őrző teszttel mérve' in fut()[1]
        os.remove(os.path.join(g, *orzo.split('/')))                  # 1. az őrző teszt nem létezik
        kod, ki = fut()
        assert kod == 1 and 'nem létezik' in ki, ki
        _ir(g, orzo, ['raise SystemExit(0)'])
        bekot('eszkozok/mas.py')                                      # 2. nincs bekötve
        kod, ki = fut()
        assert kod == 1 and 'nincs bekötve' in ki, ki
        bekot(orzo)
        _ir(g, orzo, ['raise SystemExit(3)'])                         # 3. piros
        _ir(g, 'eszkozok/teszt_orzo.py', ['raise SystemExit(0)'])     # zárt lista: más lánc, tábla vagy őrző nem mentesít
        _ir(g, orzo, ['raise SystemExit(0)'])
        bekot(orzo, 'eszkozok/teszt_orzo.py')
        for kw in (dict(lanc='sece_itelet'), dict(tabla='konkordancia/SECE_G_teljes.tsv'),
                   dict(fejlec=' | fajta=sajat_sornaplo | orzo=eszkozok/teszt_orzo.py')):
            naplo(**dict(dict(fejlec=jo), **kw))
            kod, ki = fut()
            assert kod == 1 and 'nincs a zárt listán' in ki, (kw, ki)
        naplo(jo, mappa='hamis')                                      # ugyanaz a lánc, tábla és őrző más helyen: nem mentesít
        kod, ki = cli(g, 'utomeres', naplo_ut(g, 'hamis'))
        assert kod == 1 and 'nincs a zárt listán' in ki, ki
        os.remove(naplo_ut(g, 'hamis'))
        naplo(jo)
        bekot(orzo)
        _ir(g, orzo, ['raise SystemExit(3)'])
        kod, ki = fut()
        assert kod == 1 and 'bukik (kód 3)' in ki, ki
        _ir(g, orzo, ['raise SystemExit(0)'])
        for fejlec in ('', ' | fajta=mas | orzo=' + orzo):            # fajta nélküli, ismeretlen: a szigorú szabály
            naplo(fejlec)
            kod, ki = fut()
            assert kod == 1 and 'az őrző teszttel' not in ki, (fejlec, ki)


def test_y3f_magyar_par_kapu():
    """A `_HU` tanú csak elfogadott, élő angol párral: azonos Strong, szakasz, változás és hely; bukó próbák."""
    alap = dict(MAGABAN, nev='M1', csalad='m1')
    par = dict(alap, nev='M1_HU', tabla=F_, mezo='forditas_hu')
    en_t = 'see Gen 1:2; and Gen 1:2; end'
    hu_t = 'lásd 1Móz 1:2; és 1Móz 1:2; vége'
    bdb_k = lambda sz, js='sz1': 'szotar=BDB|strong=H0001|entry_id=H1|jelentes_szam=%s|mezo=forditas_hu' % js
    en_k = 'strong=H0001|sorszam=%s'
    with ideiglenes_repo() as g:
        _ir(g, BSZ_, [_sor('strong', 'sorszam', 'jel', 'szoveg'), _sor('H0001', '1', '', en_t), _sor('H0001', '2', '', en_t)])
        _ir(g, F_, [_sor('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo', 'forras_hash', 'forditas_hu'),
                    _sor('BDB', 'H0001', 'H1', 'sz1', 'forditas_hu', '-', hu_t),
                    _sor('BDB', 'H0001', 'H1', 'sz2', 'forditas_hu', '-', hu_t),
                    _sor('BDB', 'H0001', 'H1', 'teljes', 'forditas_hu', '-', hu_t + ' || ' + hu_t)])
        _mert_repo(g, alap, par)
        _ir(g, 'naplok/M/eredmeny.tsv', [_sor('kulcs', 'alak')] + [_sor(x, '1:3') for x in (
            en_k % 1, en_k % 2, bdb_k(1), bdb_k(1, 'sz2'), bdb_k(1, 'teljes'))])
        _git(g, 'add', '-A')
        _git(g, 'commit', '-q', '-m', 'alap')

        def en(sz=1, hely=1, uj='1:3', tanu='M1'):
            return dict(cs('1:2', uj, '%d/2' % hely, '%s@99.1::%s::igazol::1:3' % (tanu, en_k % sz), BSZ_, en_k % sz, 'szoveg'),
                        indok='teszt angol')

        def hu(k=None, hely=1, jel=None, n=2, uj='1:3'):
            k = k or bdb_k(1)
            indok = 'teszt magyar' + (' | par=%s#%d/2#%s' % (jel[0], jel[1], B.par_hash('1:2', '1:3')) if jel else '')
            return dict(cs('1:2', uj, '%d/%d' % (hely, n), 'M1_HU@99.1::%s::igazol::1:3' % k, F_, k, 'forditas_hu'),
                        indok=indok)

        def futtat(*sorok):
            _regi_listara(g, sorok)
            a = B.Allapot(B.Tablak(g))
            el = B.cserek_alkalmazasa(a, [dict(x, _sor=i) for i, x in enumerate(sorok, 2)], 'proba', 1,
                                      B.Jegyzek.betolt(g))[1]
            return a, [ok for _r, ok in el]

        def bukik(resz, *sorok):
            el = futtat(*sorok)[1]
            assert el and el[-1].startswith('mert_par') and resz in el[-1], el

        jo = hu(jel=(en_k % 1, 1))
        a, el = futtat(en(), jo)
        assert not el and not a.par_bajok(), el
        a, el = futtat(en(2), hu(bdb_k(1, 'teljes'), 3, (en_k % 2, 1), 4))      # `teljes`: a pár szakasza
        assert not el and not a.par_bajok(), el
        bukik('pontosan egy `par=', en(), hu())                                 # pár nélküli magyar sor
        bukik('nincs ilyen elfogadott', jo)                                     # nincs angol csere
        bukik('eltérő hely', en(), hu(hely=2, jel=(en_k % 1, 1)))               # eltérő hely
        bukik('eltérő szakasz', en(), hu(bdb_k(1, 'sz2'), jel=(en_k % 1, 1)))   # eltérő szakasz
        bukik('eltérő hely', en(2), hu(bdb_k(1, 'teljes'), 1, (en_k % 2, 1), 4))    # `teljes`: másik szakasz helye
        bukik('eltérő héber/hivatkozás-változás', en(), hu(jel=(en_k % 1, 1), uj='1:4'))
        el = futtat(en(tanu='NINCS'), jo)[1]                                    # elutasított angol pár
        assert len(el) == 2 and el[0].startswith('tanu_ismeretlen') and 'nincs ilyen elfogadott' in el[1], el
        a, el = futtat(en(), jo)                                                # egy angol sor egyszer pár
        assert 'egy másik soré' in a.par_vizsgal(dict(jo, lanc='proba'), hu_t, hu_t.index('1:2'))
        # Thayer-cella: a `_HU` tanú ott nem számít
        ok = B.tanu_itelet(hu(kulcs('G0001', 'sz1'), jel=(en_k % 1, 1)), B.Jegyzek.betolt(g), g)
        assert not ok[0] and ok[1].startswith('mert_hatokor'), ok
        a, el = futtat(en(), jo)                                                # elbukó angol pár (utómérés)
        assert list(a.par_bajok(lambda s: False).values())[0].startswith('mert_par: az angol pár')

        # beadás, majd a visszavont angol pár: az utómérés és a visszajátszás is jelzi a magyart
        var = cli(g, 'beolvaszt', csere_fajl(g, [en(), jo]), '--lanc', 'proba', '--ir')
        assert var[0] == 0, var
        n = os.path.join(g, 'naplok', 'BEOLVASZTAS', 'proba', 'naplo.tsv')
        for parancs in ('utomeres', 'visszajatszas'):
            var = cli(g, parancs, n)
            assert var[0] == 0, var
        var = cli(g, 'visszavon', n, B.Naplo.olvas(n).sorok[0]['azon'], '--indok', 'teszt', '--ir')
        assert var[0] == 0, var
        for parancs in ('utomeres', 'visszajatszas'):
            var = cli(g, parancs, n)
            assert var[0] == 1 and 'vissza van vonva' in var[1], var



def test_y3h_latin_magyar_par():
    """A `mert_par` latin betűs szónál: csak betűre azonos csere, azonos darabszámmal és hellyel; bukó próbák."""
    B_ = B.par_betu
    assert B_('see (qameƒ), x', 5, 'qameƒ', 'qameṣ') == ('qameƒ', 'qameṣ', 0, 1)
    assert B_('lásd qameƒ-ban', 9, 'ƒ', 'ṣ') == ('qameƒ', 'qameṣ', 0, 1)          # a kötőjeles rag nem része
    assert B_('a qameƒ, qameƒu, qameƒ', 17, 'qameƒ', 'qameṣ') == ('qameƒ', 'qameṣ', 1, 2)     # csak önálló szó számít
    assert B_('x Ba- al, y', 4, '- ', '') == ('Ba- al', 'Baal', 0, 1)               # szétszakadt szó
    assert B_('x בָּרָא y', 2, 'בָּרָא', 'בָּרָה') is None and B_('a, b', 1, ',', ';') is None
    alap = dict(MAGABAN, nev='M1', csalad='m1')
    par = dict(alap, nev='M1_HU', tabla=F_, mezo='forditas_hu')
    en_k, regi, uj = 'strong=H0001|sorszam=%s', 'qameƒ', 'qameṣ'
    bdb_k = lambda js='sz1': 'szotar=BDB|strong=H0001|entry_id=H1|jelentes_szam=%s|mezo=forditas_hu' % js

    def fut(en_t, hu_t, sorok, js='sz1', en2='second'):
        with ideiglenes_repo() as g:
            _ir(g, BSZ_, [_sor('strong', 'sorszam', 'jel', 'szoveg'), _sor('H0001', '1', '', en_t), _sor('H0001', '2', '', en2)])
            _ir(g, F_, [_sor('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo', 'forras_hash', 'forditas_hu'),
                        _sor('BDB', 'H0001', 'H1', js, 'forditas_hu', '-', hu_t)])
            _mert_repo(g, alap, par)
            _ir(g, 'naplok/M/eredmeny.tsv', [_sor('kulcs', 'alak')] + [_sor(x, 'alak') for x in (en_k % 1, en_k % 2, bdb_k(js))])
            cserek = []
            for i, (nyelv, sz, elof, r, u) in enumerate(sorok, 2):
                k, tabla, mezo, tanu = (en_k % sz, BSZ_, 'szoveg', 'M1') if nyelv == 'en' else (bdb_k(js), F_, 'forditas_hu', 'M1_HU')
                indok = 'teszt' if nyelv == 'en' else 'teszt | par=%s#%s#%s' % (en_k % sz, sorok[0][2], B.par_hash(*sorok[0][3:]))
                cserek.append(dict(cs(r, u, elof, '%s@99.1::%s::igazol::alak' % (tanu, k), tabla, k, mezo), indok=indok, _sor=i))
            _regi_listara(g, cserek)
            a = B.Allapot(B.Tablak(g))
            return a, [ok for _r, ok in B.cserek_alkalmazasa(a, cserek, 'proba', 1, B.Jegyzek.betolt(g))[1]]
    jo = [('en', 1, '1/1', regi, uj), ('hu', 1, '1/1', regi, uj)]
    a, el = fut('see qameƒ here', 'lásd qameƒ-ban itt', jo)
    assert not el and not a.par_bajok(), el
    a, el = fut('x', 'a qameƒ; b qameƒ', [('en', 2, '1/1', regi, uj), ('hu', 2, '2/2', regi, uj)], 'teljes', 'see qameƒ')
    assert len(el) == 1 and 'a betűs szó cseréje eltér' in el[0], el                # a magyarban többször áll
    a, el = fut('one qameƒ', 'a qameƒ; b qameƒ', [('en', 2, '1/1', regi, uj), ('hu', 2, '2/2', regi, uj)], 'teljes', 'see qameƒ')
    assert not el and not a.par_bajok(), el                                         # `teljes`: a 2. szakaszé a 2.
    for en_t, hu_t, sorok in (
            ('see qameƒ here', 'lásd qameƒ', [jo[0], ('hu', 1, '1/1', regi, 'qameš')]),           # más új alak
            ('see qameƒ here', 'lásd qamaƒ', [jo[0], ('hu', 1, '1/1', 'qamaƒ', 'qamaṣ')]),        # más régi alak
            ('see qameƒ here', 'a qameƒ, b qameƒ', [jo[0], ('hu', 1, '1/2', regi, uj)]),          # eltérő darabszám
            ('a qameƒ b qameƒ', 'a qameƒ b qameƒ', [('en', 1, '1/2', regi, uj), ('hu', 1, '2/2', regi, uj)])):    # más hely
        el = fut(en_t, hu_t, sorok)[1]
        assert len(el) == 1 and el[0].startswith('mert_par: a betűs szó cseréje eltér'), el
    el = fut('see qameƒ 1:2', 'lásd qameƒ 1:2', [('en', 1, '1/1', 'qameƒ 1:2', 'qameṣ 1:3'), ('hu', 1, '1/1', regi, uj)])[1]
    assert len(el) == 1 and 'nem ugyanazt a betűs szót' in el[0], el                # az angol pár számot is változtat
    el = fut('see qameƒ here', 'lásd qameƒ, itt', [jo[0], ('hu', 1, '1/1', ',', ';')])[1]
    assert len(el) == 1 and 'a betűs szó cseréje eltér' in el[0], el                # más írásjelcsere, mint az angolé


def test_y3i_irasjel_magyar_par():
    """A `mert_par` puszta írásjelnél és szóköznél: csak betűre azonosan álló rész, azonos darabszámmal és hellyel (a szerkesztő,
    2026-12-30: „igen”); a lefordított szó melletti írásjel, a betű-, szám- és maqqéfváltozás nem írásjelcsere."""
    P = B.par_irasjel
    assert P('x גְּשִׁי; y', 2, 'גְּשִׁי;', 'גְּשִׁי') == ('גְּשִׁי;', 'גְּשִׁי', 0, 1)
    assert P('a 29:4; b c 29:4; b', 12, '29:4; b', '29:4 b;') == ('29:4; b', '29:4 b;', 1, 2)
    assert P('x 9:10 a, y', 6, ' ', '') == ('9:10 a,', '9:10a,', 0, 1)              # szóköz: a két szomszéd szó együtt
    assert P('x (דג || y', 2, '(דג ||', '(|| דג') == ('(דג ||', '(|| דג', 0, 1)
    assert P('אבגד', 2, '', ' ') == ('אבגד', 'אב גד', 0, 1)
    for regi, uj in (('דג', 'דב'), ('דג־דג', 'דג דג'), ('3:4', '3:5'), ('ab', 'ac'), ('a,', 'a,')):
        assert P('x %s y' % regi, 2, regi, uj) is None, (regi, uj)
    assert P('x , y', 2, ',', ';') is None                                          # betű és szám nélküli rész
    alap = dict(MAGABAN, nev='M1', csalad='m1')
    par = dict(alap, nev='M1_HU', tabla=F_, mezo='forditas_hu')
    en_k, hu_k = 'strong=H0001|sorszam=%s', 'szotar=BDB|strong=H0001|entry_id=H1|jelentes_szam=%s|mezo=forditas_hu'

    def fut(en_t, hu_t, regi, uj, h_regi, h_uj, sz=1, js='sz1', elof='1/1', h_elof='1/1', en2='second'):
        with ideiglenes_repo() as g:
            _ir(g, BSZ_, [_sor('strong', 'sorszam', 'jel', 'szoveg'), _sor('H0001', '1', '', en_t), _sor('H0001', '2', '', en2)])
            _ir(g, F_, [_sor('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo', 'forras_hash', 'forditas_hu'),
                        _sor('BDB', 'H0001', 'H1', js, 'forditas_hu', '-', hu_t)])
            _mert_repo(g, alap, par)
            _ir(g, 'naplok/M/eredmeny.tsv', [_sor('kulcs', 'alak')] + [_sor(x, 'alak') for x in (en_k % 1, en_k % 2, hu_k % js)])
            t = '%s@99.1::%s::igazol::alak'
            cserek = [dict(cs(regi, uj, elof, t % ('M1', en_k % sz), BSZ_, en_k % sz, 'szoveg'), indok='teszt', _sor=2),
                      dict(cs(h_regi, h_uj, h_elof, t % ('M1_HU', hu_k % js), F_, hu_k % js, 'forditas_hu'), _sor=3,
                           indok='teszt | par=%s#%s#%s' % (en_k % sz, elof, B.par_hash(regi, uj)))]
            _regi_listara(g, cserek)
            a = B.Allapot(B.Tablak(g))
            el = [ok for _r, ok in B.cserek_alkalmazasa(a, cserek, 'proba', 1, B.Jegyzek.betolt(g))[1]]
            assert el or not a.par_bajok()
            return el
    assert not fut('see 29:4; b here', 'lásd 29:4; b itt', '29:4; b', '29:4 b;', '29:4; b', '29:4 b;')
    assert not fut('p 9:1,,', 'a 9:1,, b 9:1,,', '9:1,,', '9:1,', '9:1,,', '9:1,', 2, 'teljes', h_elof='2/2', en2='c 9:1,, d')
    for x in (('see 9:1,, here', 'a 9:1,, b 9:1,,', '9:1,,', '9:1,', '9:1,,', '9:1,', 1, 'sz1', '1/1', '1/2'),        # eltérő darabszám
              ('see 9:1,, here', 'a 9:1,, b', '9:1,,', '9:1,', '9:1,,', '9:1;'),                                     # más új alak
              ('the throat> x', 'a torok> x', 'throat>', 'throat', 'torok>', 'torok'),                                # lefordított szó
              ('see 9:1,, here', 'a 9:1,, b', '9:1,,', '9:2,', '9:1,,', '9:1,')):                                    # az angol számot is ír át
        el = fut(*x)
        assert len(el) == 1 and el[0].startswith('mert_par'), (x, el)


def test_y3d_egyenkent_atnezett():
    """Az 50 alatti vak mintát csak a zárt, lenyomatolt lista `igazolt` sora váltja ki, csak a felsorolt tanúknál."""
    nev = 'BDB_VERS_IGEHELY'
    alap = dict(MAGABAN, nev=nev, csalad='heber_szoveg', kuszob='-', vak_helyes='42', vak_osszes='42')
    sor = (BSZ_, BSZ_K, 'szoveg', 'father', 'FATHER', 'igazolt')
    eredeti = B.EGYENKENT_DB, B.EGYENKENT_SHA1
    with ideiglenes_repo() as g:
        def mert(sor_):
            _mert_repo(g, sor_, naplo='mérés: 990/1000; 595/600; 42/42; 40/42')
        mert(alap)
        tanu = '%s@99.1::%s::igazol::section' % (nev, BSZ_K)

        def lista(sorok, kot=True):
            _ir(g, B.EGYENKENT_UT, [_sor(*B.EGYENKENT_OSZLOPOK)] + [_sor(*(s + ('D',))) for s in sorok])
            if kot:
                kanon = sorted(_sor(*s) for s in sorok)
                B.EGYENKENT_DB = len(kanon)
                B.EGYENKENT_SHA1 = hashlib.sha1(chr(10).join(kanon).encode('utf-8')).hexdigest()
        try:
            assert _okkod(g, tanu) == 'mert_vak'                            # lista nélkül
            lista([sor])
            assert _itelet(g, tanu) == (True, 'rendben'), _itelet(g, tanu)
            for t in (dict(uj='FATHERS'), dict(regi='fathe'), dict(mezo='jel')):     # listán kívüli sor
                assert _okkod(g, tanu, **t) in ('mert_vak', 'mert_hatokor'), t
            assert _okkod(g, tanu, uj='FATHERS') == 'mert_vak'
            lista([sor, (BSZ_, BSZ_K, 'szoveg', 'father', 'FATHERS', 'igazolt')], kot=False)     # módosított lista
            _hiba_varhato(lambda: _itelet(g, tanu), 'eltér a jóváhagyottól')
            lista([sor[:5] + ('nyitva',)])
            assert _okkod(g, tanu) == 'mert_vak'                            # „nyitva” ítéletű sor
            lista([sor])
            mert(dict(alap, nev='M1', csalad='m1'))                # a lista más tanút nem ment fel
            assert _okkod(g, tanu.replace(nev, 'M1')) == 'mert_vak'
            mert(dict(alap, vak_helyes='40'))                      # a 98%-ot nem váltja ki
            assert _okkod(g, tanu) == 'mert_vak'
        finally:
            B.EGYENKENT_DB, B.EGYENKENT_SHA1 = eredeti


def test_y3e_magyar_mert_par():
    """A `_HU` sor a BDB magyar cellájára: csak azonos mérésű alapsor párjaként, csak BDB-kulcson."""
    alap = dict(MAGABAN, nev='M1')
    par = dict(MAGABAN, nev='M1_HU', tabla=F_, mezo='forditas_hu')
    with ideiglenes_repo() as g:
        def itelet(k):
            _ir(g, 'naplok/M/eredmeny.tsv', [_sor('kulcs', 'alak'), _sor(k, 'section')])
            r = cs('a', 'b', k=k, tanuk='M1_HU@99.1::%s::igazol::section' % k)
            return B.tanu_itelet(r, B.Jegyzek.betolt(g), g)
        _mert_repo(g, alap, par)
        assert itelet(kulcs('H0001', 'sz1', 'BDB')) == (True, 'rendben'), itelet(kulcs('H0001', 'sz1', 'BDB'))
        assert B.okkod(itelet(kulcs('G0001', 'sz1'))[1]) == 'mert_hatokor'      # Thayer-cella
        for sorok in ([par], [alap, dict(par, fajta_helyes='594')]):
            _mert_repo(g, *sorok)
            _hiba_varhato(lambda: B.Jegyzek.betolt(g), 'magyar mért sor')
        _mert_repo(g, alap, dict(par, nev='M1_EN'))
        _hiba_varhato(lambda: B.Jegyzek.betolt(g), 'magában elég mért tanú csak a BDB')


def test_y3g_zart_igehely_par():
    """A `BDB_VERS_IGEHELY_HU` csak a zárt lista `igazolt` során ÉS ugyanazt cserélő, elfogadott angol párral; a mérése nem elég."""
    nev = 'BDB_VERS_IGEHELY'
    alap = dict(MAGABAN, nev=nev, csalad='heber_szoveg', kuszob='-', hibafajta='igehely')
    par = dict(alap, nev=nev + '_HU', tabla=F_, mezo='forditas_hu', magaban_eleg='D86 és D96: zárt lista | 2026-12-24 | „Igen”')
    en_k, hu_k = 'strong=H0001|sorszam=1', 'szotar=BDB|strong=H0001|entry_id=H1|jelentes_szam=sz1|mezo=forditas_hu'
    eredeti = B.EGYENKENT_DB, B.EGYENKENT_SHA1
    with ideiglenes_repo() as g:
        _ir(g, BSZ_, [_sor('strong', 'sorszam', 'jel', 'szoveg'), _sor('H0001', '1', '', 'see Gen 1:2; end')])
        _ir(g, F_, [_sor('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo', 'forras_hash', 'forditas_hu'),
                    _sor('BDB', 'H0001', 'H1', 'sz1', 'forditas_hu', '-', 'lásd 1Móz 1:2; vége')])

        def meres(**kw):
            _mert_repo(g, dict(alap, **kw), dict(par, **kw), naplo='mérés: 990/1000; 595/600; 42/42; 60/60')
            _ir(g, 'naplok/M/eredmeny.tsv', [_sor('kulcs', 'alak'), _sor(en_k, '1:3'), _sor(hu_k, '1:3')])

        def lista(*sorok):
            _ir(g, B.EGYENKENT_UT, [_sor(*B.EGYENKENT_OSZLOPOK)] + [_sor(*(s + ('D86',))) for s in sorok])
            kanon = sorted(_sor(*s) for s in sorok)
            B.EGYENKENT_DB = len(kanon)
            B.EGYENKENT_SHA1 = hashlib.sha1(chr(10).join(kanon).encode('utf-8')).hexdigest()

        def en(uj='1:3'):
            return dict(cs('1:2', uj, '1/1', '%s@99.1::%s::igazol::1:3' % (nev, en_k), BSZ_, en_k, 'szoveg'), ok='igehely',
                        indok='teszt angol')

        def hu(par_uj='1:3', jel=True):
            indok = 'teszt' + (' | par=%s#1/1#%s' % (en_k, B.par_hash('1:2', par_uj)) if jel else '')
            return dict(cs('1:2', '1:3', '1/1', '%s_HU@99.1::%s::igazol::1:3' % (nev, hu_k), F_, hu_k, 'forditas_hu'),
                        ok='igehely', indok=indok)

        def okok(*sorok):
            _regi_listara(g, sorok)
            return [ok for _r, ok in B.cserek_alkalmazasa(B.Allapot(B.Tablak(g)), [dict(x, _sor=i) for i, x in enumerate(sorok, 2)],
                                                          'proba', 1, B.Jegyzek.betolt(g))[1]]
        E = lambda uj='1:3', itelet='igazolt': (BSZ_, en_k, 'szoveg', '1:2', uj, itelet)
        H = lambda itelet='igazolt': (F_, hu_k, 'forditas_hu', '1:2', '1:3', itelet)
        try:
            meres(vak_helyes='42', vak_osszes='42')
            _git(g, 'add', '-A')
            _git(g, 'commit', '-q', '-m', 'alap')
            lista(E(), H())
            assert okok(en(), hu()) == [], okok(en(), hu())
            el = okok(hu())                                                 # nincs angol pár
            assert len(el) == 1 and el[0].startswith('mert_par'), el
            el = okok(en(), hu(jel=False))                                  # az angol pár nincs megnevezve
            assert len(el) == 1 and el[0].startswith('mert_par'), el
            lista(E('1:4'), H())                                            # az angol pár más cserét tesz
            el = okok(en('1:4'), hu('1:4'))
            assert len(el) == 1 and 'eltérő héber/hivatkozás-változás' in el[0], el
            for sorok in ((E(),), (E(), H('nyitva'))):                      # nincs az átnézettek közt; nem „igazolt”
                lista(*sorok)
                el = okok(en(), hu())
                assert len(el) == 1 and el[0].startswith('mert_zart'), el
            lista(E())
            meres(vak_helyes='60', vak_osszes='60')                         # a mérés egymagában nem elég
            el = okok(en(), hu())
            assert len(el) == 1 and el[0].startswith('mert_zart'), el
        finally:
            B.EGYENKENT_DB, B.EGYENKENT_SHA1 = eredeti


def test_y4_valodi_mert_jegyzek():
    """A valódi sorok: mérés nélkül elutasít, magában elég csak a BDB szakasztábláján, (D71) a `PERSEUS_XML` az LSJ-n, és (D62; a
    gazda 2. döntése, 2026-12-24) a szakasztábla felsorolt `_HU` párjai a magyar cellán (öt sor; DT-F241dpq, DT-F241dps: hat-hat OPUS sor); Thayer-sor nincs."""
    magyar = ('BDB_VERS_SZOREND_HU', 'BDB_VERS_IGEHELY_HU', 'BDB_VERS_BETU_HU', 'SEFARIA_BDB_SZOREND_HU', 'SEFARIA_BDB_BETU_HU') + tuple(
        'SEFARIA_BDB_OPUS_%s_HU' % f for f in ('EGYEB', 'SZOREND', 'BETUCSERE', 'ROVIDITES_JEL', 'KOTOJEL', 'KIESES')) + tuple(  # DT-F241dpq
        'OPUS_ITELET_%s_HU' % f for f in ('EGYEB', 'SZOREND', 'BETUCSERE', 'ROVIDITES_JEL', 'KOTOJEL', 'KODTOREDEK'))  # DT-F241dps

    def engedett(nev, tabla, mezo):
        return (tabla, mezo) == (BSZ_, 'szoveg') or (nev, tabla, mezo) == (B.LSJ_TANU, B.LSJ_TABLA, B.LSJ_MEZO) or \
            nev in magyar and (tabla, mezo) == (F_, 'forditas_hu')
    ellenpeldak = [('ISMERETLEN_HU', F_, 'forditas_hu'), (B.LSJ_TANU, 'konkordancia/SECE_G_teljes.tsv', B.LSJ_MEZO),
                   (B.LSJ_TANU, F_, 'forditas_hu')] + [(n, F_, 'szoveg') for n in magyar] + [(n, B.LSJ_TABLA, B.LSJ_MEZO) for n in magyar]
    assert not [x for x in ellenpeldak if engedett(*x)]
    j = B.Jegyzek.betolt(GYOKER)
    mert = {n: t for n, t in j.tanuk.items() if t.get('mert')}
    assert {'BDB_VERS_SZOREND', 'BDB_VERS_IGEHELY', 'BDB_VERS_BETU', 'SEFARIA_BDB_SZOREND', 'SEFARIA_BDB_BETU'} <= set(mert)
    for nev, t in mert.items():
        assert t['magaban'] == 'nem' or engedett(nev, t['tabla'], t['mezo']), nev
        assert 'thayer' not in t['tabla'] and (t['kuszob'] == '-') == nev.startswith('BDB_VERS_'), nev
        if t['fajta_osszes'] == '-':
            s = cs('a', 'b', tabla=t['tabla'], k=BSZ_K, mezo=t['mezo'],
                   tanuk='%s@99.0::%s::igazol::xx' % (nev, BSZ_K))
            assert B.okkod(B.tanu_itelet(dict(s, ok=t['hibafajta']), j, GYOKER)[1]) == 'mert_nincs_meres', nev
    assert mert['SEFARIA_BDB_SZOREND']['csalad'] == j.tanuk['SEFARIA_BDB']['csalad']


def test_y5_heber_szoveg_egy_csalad():
    """TAHOT és Macula a héber szövegre egy tanú, a görög–héber párosításra kettő; egy tanú két oszlopa sem kettő."""
    with ideiglenes_repo() as g:
        _ir(g, 'konkordancia/Macula_heber_teszt.tsv', [
            _sor('karoli', 'szo', 'strong', 'lemma', 'gloss', 'gorog_lxx', 'gorog_strong'),
            _sor('1Móz 1:1', BRESIT, 'H7225', 'רֵאשִׁית', 'beginning', 'ἀρχῇ', 'G0746')])
        _ir(g, 'adat/lxx_strong_javitas.tsv', B.fajl_bajtok(os.path.join(GYOKER, 'adat', 'lxx_strong_javitas.tsv'))
            .decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n'))
        _bdb_repo(g)
        t_szo, t_strong = 'TAHOT::1Móz 1:1::igazol::' + BRESIT, 'TAHOT::1Móz 1:1::igazol::H7225'
        m = 'MACULA_HEBER::1Móz 1:1::igazol::'
        for tanuk, vart in ((t_szo + ' ;; ' + m + BRESIT, 'egytanus'),
                            (t_szo + ' ;; ' + m + 'רֵאשִׁית', 'egytanus'),
                            (t_szo + ' ;; ' + t_strong, 'egytanus'),
                            (t_szo + ' ;; ' + m + 'G0746', 'rendben'),
                            (t_szo + ' ;; ' + m + BRESIT + ' ;; ' + KAROLI_T, 'rendben'),
                            (t_szo + ' ;; ' + KAROLI_T, 'rendben'),
                            (m + BRESIT + ' ;; ' + KAROLI_T, 'rendben')):
            assert _okkod(g, tanuk) == vart, (tanuk, _itelet(g, tanuk))


def test_z1_et_torles():
    ET = 'ALAKI::et_torles'
    assert A.szerkesztesek('et_torles', 'uo. 59, 3 [ET] ὁ; 5 [ET]; x[ET]') == [(9, 14, ''), (19, 24, ''), (27, 31, '')]
    for t in ('x [ET]y', '5[ET]3', '[ ET ]', '[et]'):
        assert not A.szerkesztesek('et_torles', t), t
    with ideiglenes_repo() as g:
        _atir(os.path.join(g, *F_.split('/')), ALFA, 'alfa 5, 3 [ET] beta [ET]; x')
        _bdb_repo(g)
        commit(g)
        elotte = pillanat(g)
        for r, vart in ((cs(' [ET]', '', '1/2', tanuk=ET, k=kulcs('H0001', 'sz1', 'BDB')), 'alaki_hatokor'),
                        (cs('father', '', tanuk=ET, tabla=BSZ_, k=BSZ_K, mezo='szoveg'), 'alaki_hatokor'),
                        (cs('3 [ET]', '', tanuk=ET), 'alaki_nem_szabaly'),              # más törlés is
                        (cs(' [ET] beta', ' béta', tanuk=ET), 'alaki_nem_szabaly'),
                        (cs('[ET]', '', '1/2', tanuk=ET), 'alaki_nem_szabaly')):        # kettős szóköz maradna
            kod, ki = beolvaszt(g, [r], '--ir')
            var(kod, ki, 1)
            assert vart + '=1' in ki and pillanat(g) == elotte, (r, ki)
        var(*beolvaszt(g, [cs(' [ET]', '', '1/2', tanuk=ET), cs(' [ET]', '', '1/1', tanuk=ET)], '--ir'))
        assert ford(g) == 'alfa 5, 3 beta; x', ford(g)
        mer(g, 'l1')
        for azon in ('l1-00001', 'l1-00002'):
            vissza(g, azon)
        assert olvas(g, F_) == elotte[os.path.join(*F_.split('/'))]


def test_z2_geres_hely():
    """A ׳ csak a futam első szaván kerül a szó végére; tartalmi eltérés alaki úton nem mehet be; a szakasz hash-e
    alaki sorral is követve, visszavonás után bájtra az eredeti."""
    GH = 'ALAKI::geres_hely'
    rossz, jo = G_ + 'בנה', 'בנה' + G_
    assert [x[2] for x in A.szerkesztesek('geres_hely', BDB_SZOVEG)] == [jo]
    for t in ('ד %s' % rossz, '\u1d505 %s' % rossz, '\u1d510 %s' % rossz, rossz + '(x', rossz + '[x', rossz + "'", rossz + G_, jo):
        assert not A.szerkesztesek('geres_hely', t), t
    assert A.szerkesztesek('geres_hely', rossz) and A.szerkesztesek('geres_hely', 'ד Gen 5 ' + rossz)
    with ideiglenes_repo() as g:
        _bdb_repo(g)
        commit(g)
        elotte = pillanat(g)

        def r(regi, uj, elof='1/1', **t):
            return cs(regi, uj, elof, **dict(dict(tabla=BSZ_, k=BSZ_K, mezo='szoveg', tanuk=GH), **t))
        for sor, vart in ((r(rossz, jo, '2/2'), 'alaki_nem_szabaly'),                                # a futam belsejében
                          (r('ד ' + rossz, 'ד ' + jo), 'alaki_nem_szabaly'),
                          (r('ד ' + rossz, 'בנה ד' + G_), 'alaki_nem_szabaly'),                       # szórend is
                          (r(rossz, 'בנא' + G_, '1/2'), 'alaki_nem_szabaly'),                         # mássalhangzó is
                          (r(rossz, 'בנה', '1/2'), 'alaki_nem_szabaly'),                              # a jel eltűnne
                          (r('father', 'FATHER'), 'alaki_nem_szabaly'),
                          (cs('beta', 'b', tanuk=GH), 'alaki_hatokor'),
                          (cs('second', 's', tabla=SZ_, k='strong=G0001|sorszam=2', mezo='szoveg', tanuk=GH),
                           'alaki_hatokor')):
            kod, ki = beolvaszt(g, [sor], '--ir')
            var(kod, ki, 1)
            assert vart + '=1' in ki and pillanat(g) == elotte, (sor, ki)
        k_ford = kulcs('H0001', 'sz1', 'BDB')
        var(*beolvaszt(g, [r(rossz, jo, '1/2')], '--ir'))
        uj = 'father %s Gen 1:1, ד %s end' % (jo, rossz)
        assert cella(g, BSZ_, BSZ_K, 'szoveg') == uj and cella(g, F_, k_ford, 'forras_hash') == _h('', uj)
        mer(g, 'l1')
        vissza(g, 'l1-00001')
        assert cella(g, F_, k_ford, 'forras_hash') == _h('', BDB_SZOVEG)
        assert all(olvas(g, x) == elotte[os.path.join(*x.split('/'))] for x in (BSZ_, F_))
        mer(g, 'l1')


def _bdb_minta(szabaly):
    """A `teszt_minta_bdb.tsv` egy szabályra szóló sorai: a javítás előtti adatból rögzítve, az élő tábla változásától független."""
    t = B.Tablak(ITT).tabla('teszt_minta_bdb.tsv')
    return [{o: t.cella(i, o) for o in t.fej} for i in t.adat_sorok() if t.cella(i, 'szabaly') == szabaly]


def _alkalmaz(szabaly, x):
    for s, v, uj in reversed(A.szerkesztesek(szabaly, x)):
        x = x[:s] + uj + x[v:]
    return x


def test_z3_geres_rogzitett_minta():
    """A szabály a rögzített BDB-mintán a várt alakot adja, ismételve nem lép, csak a ׳ helye változik, és a KI22
    szórend-javaslataival egyezik (a két H4984-sor kihagyásjel-szóköze kivételével)."""
    lep, elter = 0, []
    for r in _bdb_minta('geres_hely'):
        uj, e = _alkalmaz('geres_hely', r['bemenet']), A.szerkesztesek('geres_hely', r['bemenet'])
        assert uj == r['vart'], (ascii(r), ascii(uj))
        assert uj.replace(G_, '') == r['bemenet'].replace(G_, '') and not A.szerkesztesek('geres_hely', uj), ascii(r)
        lep += bool(e)
        szavak = re.split('[ ()\\[\\]\u05be,.;]+', r['javaslat'])
        if not all(x in szavak for _s, _v, x in e):
            elter.append(r['strong'])
    assert (lep, elter) == (188, ['H4984', 'H4984']), (lep, elter)


# A KI23.2 naplójának (naplok/BEOLVASZTAS/sece/naplo.tsv) 14 visszavont cseréje: (azon, görög szó, hely, régi, új)
SECE_VISSZAVONT = (
    ('sece-00022', 'G1410', '1Móz 13:16', '\u05d9\u05b8\u05d0\u05b7\u05dc', '\u05d9\u05b8\u05db\u05b9\u05dc'),
    ('sece-00023', 'G1588', '1Krón 7:40', '\u05d1\u05b0\u05bc\u05e8\u05b4\u05d9', '\u05d1\u05b8\u05bc\u05e8\u05b7\u05e8'),
    ('sece-00024', 'G1658', '1Kir 21:8', '\ufb2b\u05b7\u05e8', '\u05d7\u05b9\u05e8'),
    ('sece-00026', 'G2048', 'Ézs 5:9', '\u05d1\u05b8\u05bc\u05de\u05b8\u05d4', '\u05e9\u05b7\u05c1\u05de\u05b8\u05bc\u05d4'),
    ('sece-00038', 'G3310', '1Móz 14:24', '\u05d7\u05b6\u05dc\u05b6\u05d3', '\u05d7\u05b5\u05dc\u05b6\u05e7'),
    ('sece-00045', 'G4128', '2Krón 11:12', '\u05d2\u05b9\u05bc\u05d1\u05b7\u05d4\u05bc', '\u05e8\u05b8\u05d1\u05b8\u05d4'),
    ('sece-00046', 'G4133', '1Móz 39:6', '\u05e2\u05b4\u05dd', '\u05d0\u05b4\u05dd'),
    ('sece-00050', 'G4383', '1Móz 2:6', '\u05e4\u05b5\u05bc\u05d0\u05b8\u05d4', '\u05e4\u05b8\u05bc\u05e0\u05b6\u05d4'),
    ('sece-00060', 'G0093', 'Jób 36:10', '\u05d0\u05b7\u05d5\u05b8\u05bc\u05d4', '\u05d0\u05b8\u05d5\u05b6\u05df'),
    ('sece-00066', 'G0877', 'Préd 9:23', '\ufb2b\u05b8\u05db\u05b7\u05dc', '\u05e1\u05b8\u05db\u05b8\u05dc'),
    ('sece-00073', 'G1587', 'Náh 1:4', '\u05e2\u05b8\u05de\u05b8\u05dc', '\u05d0\u05b8\u05de\u05b7\u05dc'),
    ('sece-00080', 'G2309', 'Jób 23:13', '\u05e2\u05b8\u05d5\u05b8\u05d4', '\u05d0\u05b8\u05d5\u05b8\u05d4'),
    ('sece-00091', 'G3474', 'Jer 5:21', '\ufb2b\u05b8\u05db\u05b7\u05dc', '\u05e1\u05b8\u05db\u05b8\u05dc'),
    ('sece-00105', 'G4745', 'Ez 42:3', '\u05e2\u05b7\u05ea\u05b4\u05bc\u05d9\u05e7', '\u05d0\u05b7\u05ea\u05b4\u05bc\u05d9\u05e7'),
)
# az öt élő sora, amelynek régi alakja a vers egy MÁSIK szavában is áll
SECE_MAS_SZO = (
    ('sece-00008', 'G0622', '2Móz 10:7', '\u05e2\u05b8\u05d1\u05b7\u05d3', '\u05d0\u05b8\u05d1\u05b7\u05d3'),
    ('sece-00009', 'G0684', '5Móz 8:19', '\u05e2\u05b8\u05d1\u05b7\u05d3', '\u05d0\u05b8\u05d1\u05b7\u05d3'),
    ('sece-00043', 'G3765', 'Jób 7:8', '\u05e2\u05b7\u05d9\u05b4\u05df', '\u05d0\u05b7\u05d9\u05b4\u05df'),
    ('sece-00064', 'G0455', 'Ézs 63:19', '\u05e7\u05b8\u05e8\u05b8\u05d0', '\u05e7\u05b8\u05e8\u05b7\u05e2'),
    ('sece-00082', 'G2561', 'Eszt 8:6', '\u05e8\u05b8\u05d0\u05b8\u05d4', '\u05e8\u05b8\u05e2\u05b8\u05d4'),
)


# a három sor a javítás ELŐTTI szövegével, rögzítve: az élő tábla a javítás beolvadása után már nem tartalmazza a régi alakot
SECE_ROGZITETT = (
    ('G1658\tG1658\tἐλεύθερος (eleútheros\uff5cel-yoo\'-ther-os\uff5cadjective\uff5cfree) [Grk] ἐλεύθερος LN: 37.134, 87.84 GK: G1801 '
        'Hebrew: \u05d7\u05b9\u05d5\u05e8, \u05d7\u05c7\u05e4\u05b0\ufb2a\u05b4\u05d9, \u05e0\u05b6\u05e4\u05b6\ufb2a, \ufb2b\u05b7\u05e8 Derivation: probably from the alternate of ἔρχομαι; Strong\'s: unrestrained ('
        'to go at pleasure), i.e. (as a citizen) not a slave (whether freeborn or manumitted), or (genitive case) exemp'
        't (from obligation or liability) KJV: --free (man, woman), at liberty. See: ἔρχομαι'),
    ('G2048\tG2048\tἔρημος (érēmos\uff5cer\'-ay-mos\uff5cadjective\uff5cwilderness) [Grk] ἔρημος LN: 1.86, 35.55, 85.84 GK: G2245 Hebr'
        'ew: \u05d1\u05b8\u05bc\u05de\u05b8\u05d4, \u05d7\u05b8\u05e8\u05b7\u05d1, \u05d9\u05b0\ufb2a\u05b4\u05d9\u05de\u05b9\u05d5\u05df, \u05db\u05b8\u05bc\u05d7\u05b7\u05d3, \u05de\u05b4\u05d3\u05b0\u05d1\u05b8\u05bc\u05e8, \u05de\u05b4\u05d3\u05b0\u05d1\u05b8\u05bc\u05e8, \u05de\u05b9\u05d5\u05e8\u05b8\ufb2a, \u05de\u05b0\ufb2a\u05b7\u05de\u05b8\u05bc\u05d4, \u05e0\u05b6\u05d2\u05b6\u05d1, \u05e2\u05b2\u05e8\u05b8\u05d1\u05b8\u05d4, \u05e6\u05b4\u05d9\u05b8\u05bc\u05d4, \ufb2a\u05b8\u05de\u05b5\u05dd, \u05ea\u05b9\u05bc'
        '\u05d4\u05d5\u05bc Derivation: of uncertain affinity; lonesome, i.e. (by implication) waste (usually as a noun, χώρα being im'
        'plied) KJV: --desert, desolate, solitary, wilderness. See: χώρα'),
    ('G2671\tG2671\tκατάρα (katára\uff5ckat-ar\'-ah\uff5cnoun\uff5ccurse) [Grk] κατάρα LN: 33.471, 33.473, 33.474 GK: G2932 Hebrew: \u05d1\u05b6'
        '\u05bc\u05d4\u05b8\u05dc\u05b8\u05d4, \u05de\u05b0\u05d0\u05b5\u05e8\u05b8\u05d4, \u05e2\u05b8\u05dc\u05b8\u05d4, \u05e7\u05b8\u05d1\u05b7\u05d1, \u05e7\u05b0\u05dc\u05b8\u05dc\u05b8\u05d4, \ufb2a\u05b0\u05de\u05b8\u05de\u05b8\u05d4 Derivation: from κατά (intensive) and ἀρά; Strong\'s: imprecati'
        'on, execration KJV: --curse(-d, ing). See: κατά See: ἀρά'),
)


def _sece_repo(g):
    """A KI23.2 három valódi sora (naplok/BEOLVASZTAS/sece/naplo.tsv, sece-00024, -00026, -00001) a rögzített
    régi SECE-sorokkal és a valódi TAHOT- és Macula-sorokkal."""
    versek = {'1Kir 21:8', 'Jer 29:2', 'Ézs 5:9', 'Ez 36:2', 'Jób 31:30', '1Móz 1:1'}

    def masol(rel, oszlop, jo):
        t = B.Tablak(GYOKER).tabla(rel)
        _ir(g, rel, ['\t'.join(t.fej)] + [t.sorok[i].rstrip('\r') for i in t.adat_sorok() if t.cella(i, oszlop) in jo])
    _ir(g, 'konkordancia/SECE_G_teljes.tsv', ['\t'.join(B.Tablak(GYOKER).tabla('konkordancia/SECE_G_teljes.tsv').fej)] + list(SECE_ROGZITETT))
    masol('konkordancia/TAHOT_kivonat.tsv', 'Igehely', versek)
    for konyv in ('Kiralyok_1', 'Jeremias', 'Ezsaias', 'Ezekiel', 'Job'):
        masol('konkordancia/Macula_heber_%s.tsv' % konyv, 'karoli', versek)
    masol('konkordancia/LXX_OS/ezekiel.tsv', 'igehely_karoli', versek)
    shutil.copyfile(os.path.join(GYOKER, 'adat', 'lxx_strong_javitas.tsv'), _ir(g, 'adat/lxx_strong_javitas.tsv', []))
    commit(g)

    def sor(strong, hely, regi, uj, **t):
        tanuk = ' ;; '.join('%s::%s::igazol::%s' % x for x in (('MACULA_HEBER', hely, uj), ('TAHOT', hely, uj),
                                                               ('MACULA_HEBER', hely, strong)))
        return cs(regi, uj, tabla='konkordancia/SECE_G_teljes.tsv', k='Strong_padded=' + strong, mezo='Teljes_szocikk',
                  tanuk=tanuk, **t)
    return (sor('G1658', '1Kir 21:8', '\ufb2b\u05b7\u05e8', '\u05d7\u05b9\u05e8'), sor('G2048', 'Ézs 5:9', '\u05d1\u05b8\u05bc\u05de\u05b8\u05d4', '\u05e9\u05b7\u05c1\u05de\u05b8\u05bc\u05d4'),
            sor('G2671', 'Jób 31:30', '\u05e2\u05b8\u05dc\u05b8\u05d4', '\u05d0\u05b8\u05dc\u05b8\u05d4'))


def test_q1_regi_proba():
    """A régi alak próbája: csak igazoltan hibás alak írható át; a gép a megnézett helyeken maga is keres, a Strong
    nélküli Macula-soroknál is. Az eddig készült sor mező nélkül, változatlanul megy."""
    o = B.CSERE_OSZLOPOK + ('regi_proba',)
    with ideiglenes_repo() as g:
        g1658, g2048, jo = _sece_repo(g)
        elotte = pillanat(g)

        def be(r, proba=None, ir='--ir', lanc='l1'):
            r = dict(r, **({} if proba is None else {'regi_proba': proba}))
            return cli(g, 'beolvaszt', csere_fajl(g, [r], oszlopok=B.CSERE_OSZLOPOK if proba is None else o),
                       '--lanc', lanc, ir)
        esetek = [
            # a שַׂר ott áll, de a Macula nem párosítja: nem eldönthető
            (g1658, 'hibas::1Kir 21:8; Jer 29:2::gepi', 'regi_proba_nem_eldontheto'),
            (g1658, 'nem_eldontheto::Jer 29:2::gepi', 'regi_proba_nem_hibas'),      # gépi találat nélkül is bukik
            (g1658, 'nem_eldontheto::1Kir 21:8::gepi', 'regi_proba_nem_hibas'),
            # a gép maga találja meg a Strong nélküli Macula-párt (Ez 36:2), a lista más helyet ad meg; kézi ítélet sem elég
            (g2048, 'hibas::Ézs 5:9::gepi', 'regi_alak_valos'),
            (g2048, 'nem_eldontheto::Ézs 5:9::gepi::kezi: X | 2026-12-23 | a vers másik szava', 'regi_alak_valos'),
            (g1658, 'nem_eldontheto::Jer 29:2::gepi::kezi: X | 2026-12-23', 'regi_proba_alak'),
            (g1658, 'nem_eldontheto::Jer 29:2::gepi::kezi:  | 2026-12-23 | a vers másik szava', 'regi_proba_alak'),
            (g1658, 'hibas::Jer 29:2::gepi::kezi: X | 2026-12-23 | a vers másik szava', 'regi_proba_alak'),
            (jo, '', 'regi_proba_hianyzik'),
            (jo, 'hibas::::gepi', 'regi_proba_alak'), (jo, 'hibas::-::gepi', 'regi_proba_alak'),
            (jo, 'hibas', 'regi_proba_alak'), (jo, 'jo::Jób 31:30::gepi', 'regi_proba_alak'),
            (jo, 'hibas::Jób 31:30::nem_keresheto:', 'regi_proba_alak'),
            (jo, 'hibas::Jób 31:30::nem_keresheto: nem néztem', 'regi_proba_alak'),    # géppel kereshető volna
            (jo, 'hibas::Jób 99:1::gepi', 'regi_proba_alak')]                          # nem létező hely
        for r, proba, vart in esetek:
            kod, ki = be(r, proba)
            var(kod, ki, 1)
            assert vart + '=1' in ki and pillanat(g) == elotte, (proba, ki)
        # megnevezett kézi ítélettel a nem eldönthető sor is bemehet
        var(*be(g1658, 'nem_eldontheto::Jer 29:2::gepi::kezi: X | 2026-12-23 | a vers másik szava', ir='--gyoker=' + g))
        # új sor mező nélkül: elutasítva, akkor is, ha a zárt lista napján (2026-12-22) készült
        for prov in ('manual', 'scope=x | ts=2026-12-22', 'scope=x | ts=2026-12-23', 'scope=x'):
            kod, ki = be(dict(jo, proveniencia=prov))
            assert kod == 1 and 'regi_proba_hianyzik=1' in ki, (prov, ki)
        # a --terv mód is ugyanezt adja
        mappa = os.path.join(os.path.dirname(g), 'terv')
        os.makedirs(mappa)
        for proba, vart in ((esetek[0][1], 'regi_proba_nem_eldontheto'), ('hibas::1Kir 21:8::gepi', '')):
            csere_fajl(g, [dict(g1658, regi_proba=proba, dontes='csere', csoport='x')], os.path.join('terv', 't.tsv'),
                       TERV_OSZLOPOK + ('regi_proba',))
            rendben, ki = terv_ellenoriz(mappa, g)
            assert rendben == (not vart) and vart in '\n'.join(ki), ki
        # a jó sor átmegy; a napló oszlopai nem változnak, a próba az `indok`-ban áll
        var(*be(dict(jo, proveniencia='manual'), 'hibas::Jób 31:30::gepi'))
        n = B.Naplo.olvas(naplo_ut(g))
        assert n.sorok[0]['indok'] == 'teszt | régi alak próbája: hibas::Jób 31:30::gepi', n.sorok
        mer(g, 'l1')
        # nem héber régi alak: a mező mondja ki, hogy nem kereshető
        kod, ki = be(cs('beta', 'BETA', proveniencia='manual'), 'hibas::1Móz 1:1::gepi', lanc='l2')
        assert kod == 1 and 'regi_proba_alak=1' in ki, ki
        var(*be(cs('beta', 'BETA', proveniencia='manual'), 'hibas::G0001 sz1::nem_keresheto: magyar szöveg', lanc='l2'))


def test_q2_regi_lista_valtozatlan():
    """A zárt felsorolásban álló régi lista sora mező nélkül bemegy, a naplója visszajátszható és mérhető; ha a lista
    megváltozik, vagy a sor nem azonos, a próba kell. A valódi felsorolás a KI23.10 három listája, élő hash-sel."""
    valodi = B.Jegyzek.betolt(GYOKER).regi_sorok()
    assert len(valodi) == 10 and {x[0] for x in valodi} == {F_}, len(valodi)
    with ideiglenes_repo() as g:
        *_x, jo = _sece_repo(g)
        ut = csere_fajl(g, [jo])
        lista = os.path.join(g, *REGI_LISTA.split('/'))
        eredeti = B.fajl_bajtok(lista)
        for bajtok in (eredeti + b'\n', eredeti.replace(b'\tcsere', b'\tnyitott')):
            with open(lista, 'wb') as f:
                f.write(bajtok)
            kod, ki = cli(g, 'beolvaszt', ut, '--lanc', 'l1', '--ir', regi_lista=False)
            assert kod == 1 and 'regi_proba_hianyzik=1' in ki, ki
        with open(lista, 'wb') as f:
            f.write(eredeti)
        var(*cli(g, 'beolvaszt', ut, '--lanc', 'l1', '--ir', regi_lista=False))
        s = B.Naplo.olvas(naplo_ut(g)).sorok
        assert tuple(s[0]) == B.NAPLO_OSZLOPOK and s[0]['indok'] == 'teszt' and len(s) == 1, s
        # a napló régi sora akkor is mérhető, ha a mai kapun új sorként próba kellene hozzá
        regi = _atir(naplo_ut(g), REGI_PROV, 'manual')
        assert regi
        mer(g, 'l1')
        var(*cli(g, 'visszajatszas', naplo_ut(g)))
        vissza(g, 'l1-00001')
        mer(g, 'l1')


def test_q4_ki23_2_sorai():
    """A KI23.2 visszavont sorai a valódi adaton, a saját tanúhelyükkel: a gép a görög szó Macula-párjai közt a G1588 és a
    G2048 régi alakját találja meg; a többit a README név szerint sorolja fel. Az öt élő sor, amelynek régi alakja a vers
    más szavában áll, nem eldönthető, és megnevezett kézi ítélettel írható be."""
    j = B.Jegyzek.betolt(GYOKER)

    def baj(sor, proba):
        _azon, strong, hely, regi, uj = sor
        r = cs(regi, uj, tabla='konkordancia/SECE_G_teljes.tsv', k='Strong_padded=' + strong, mezo='Teljes_szocikk',
               regi_proba=proba % hely)
        return B.okkod(B.regi_proba_baj(r, j) or 'rendben')
    talalt = {s[1] for s in SECE_VISSZAVONT if baj(s, 'hibas::%s::gepi') == 'regi_alak_valos'}
    assert len(SECE_VISSZAVONT) == 14 and talalt == {'G1588', 'G2048'}, talalt
    with open(os.path.join(ITT, 'README.md'), encoding='utf-8') as f:
        leiras = f.read()
    assert all(s[0] in leiras for s in SECE_VISSZAVONT + SECE_MAS_SZO)
    for s in SECE_MAS_SZO:
        assert baj(s, 'hibas::%s::gepi') == 'regi_proba_nem_eldontheto', s
        assert baj(s, 'nem_eldontheto::%s::gepi') == 'regi_proba_nem_hibas', s
        assert baj(s, 'nem_eldontheto::%s::gepi::kezi: X (KI23.2) | 2026-12-22 | a vers másik szava') == 'rendben', s


def test_q5_alaki_cimke():
    """Az alaki besorolást a kapu a két alakból számolja: tartalmi csere alaki címkével (a `tanuk` vagy az `ok` mezőben)
    nem megy be, próba nélkül és próbával sem."""
    o = B.CSERE_OSZLOPOK + ('regi_proba',)
    with ideiglenes_repo() as g:
        _alaki_repo(g)
        elotte = pillanat(g)
        for r, vart in ((cs('Pindar', 'Hésziodosz', tanuk='ALAKI::nevalak', proveniencia='manual'), 'alaki_nem_szabaly'),
                        (dict(cs('Pindar', 'Pindarosz', proveniencia='manual'), ok='alaki'), 'regi_proba_hianyzik')):
            for t in ({}, dict(regi_proba='')) + (({'regi_proba': '-'},) if 'ALAKI' in r['tanuk'] else ()):
                kod, ki = cli(g, 'beolvaszt', csere_fajl(g, [dict(r, **t)], oszlopok=o if t else B.CSERE_OSZLOPOK),
                              '--lanc', 'l1', '--ir')
                assert kod == 1 and vart + '=1' in ki and pillanat(g) == elotte, (r['uj'], t, ki)
        var(*beolvaszt(g, [cs('Pindar', 'Pindarosz', tanuk='ALAKI::nevalak', proveniencia='manual')], '--ir'))


def test_q3_regi_alak_kereses():
    """A gépi keresés határai: ékezet és holam-írásmód nem számít, a magánhangzó igen; több szó sorrendben."""
    j = B.Jegyzek.betolt(GYOKER)

    def van(regi, hely):
        t = B.regi_alak_helyen(regi, hely, j)
        return t and t[0]
    assert van(BRESIT, '1Móz 1:1') and van('ראשית', '1Móz 1:1') and van('אֱלֹהִים', '1Móz 1:1')
    assert van('בָּמָה', 'Ez 36:2') and van('שַׂר', 'Jer 29:2') and not van('שַׁר', 'Jer 29:2')
    assert van('שָׂרֵי יְהוּדָה', 'Jer 29:2') and van('יְהוּדָה שָׂרֵי', 'Jer 29:2') is False
    assert van('הַשָּׁמַיִם,', '1Móz 1:1')
    for regi, hely in (('Gen 1:1', '1Móz 1:1'), ('בנה Gen', '1Móz 1:1'), ('שַׂר', 'H0001/5'), ('beta', '1Móz 1:1')):
        assert B.regi_alak_helyen(regi, hely, j) is None, regi


def test_r1_valtozo_szo():
    """A próba a cellában ténylegesen eltűnő héber szót nézi: a `regi` szűkítése (részszó), bővítése változatlan szomszéddal
    vagy latin környezettel nem kerüli ki."""
    v = B.valtozo_heber
    bama, sama, harav = SECE_VISSZAVONT[3][3], SECE_VISSZAVONT[3][4], 'חָרַב'
    cella_ = 'Hebrew: %s, %s, x' % (bama, harav)
    for regi, uj in ((bama, sama), (bama[:-1], sama[:-1]), (bama[1:], 'א' + bama[1:]), ('Hebrew: ' + bama, 'Greek: ' + sama),
                     (bama + ', ' + harav, sama + ', ' + harav), (cella_, cella_.replace(bama, sama)), (bama + ', ', '')):
        szavak, _sor_ = v(cella_, cella_.index(regi), regi, uj)
        assert szavak == B._heber_szavak(bama), (regi, uj, szavak)
    # a régi szó hátrébb írva sem marad észrevétlen
    assert B._heber_szavak(bama)[0] in v(cella_, 8, bama + ', ' + harav, sama + ', ' + harav + ' ' + bama)[0]
    assert v(cella_, 0, 'Hebrew: ', 'Héber: ') == ([], '')                          # héber szó nem változik
    assert v(cella_, cella_.index('x'), 'x', 'y') == ([], '')
    assert v('a %s (b) %s c' % (bama, harav), 0, 'a %s (b) %s' % (bama, harav), 'a %s (b) %s' % (harav, bama)) == \
        ([], ' '.join(B._heber_szavak(bama + ' ' + harav)))                         # átrendezés: a szósor
    assert v(bama, 0, bama, bama + ' ' + harav) == ([], B._heber_szavak(bama)[0])   # beszúrás
    o = B.CSERE_OSZLOPOK + ('regi_proba',)
    with ideiglenes_repo() as g:
        g1658, g2048, _jo = _sece_repo(g)
        c = cella(g, 'konkordancia/SECE_G_teljes.tsv', 'Strong_padded=G1658', 'Teljes_szocikk')
        latin = c[c.index('Hebrew'):c.index(g1658['regi'])]
        elotte = pillanat(g)
        for r, bal, jobb, proba, vart in (
                (g2048, '', '', 'hibas::Ézs 5:9::gepi', 'regi_alak_valos'),
                (g2048, '', ', ' + harav, 'hibas::Ézs 5:9::gepi', 'regi_alak_valos'),
                (g2048, 'Hebrew: ', '', 'hibas::Ézs 5:9::gepi', 'regi_alak_valos'),
                (g2048, 'Hebrew: ', '', 'hibas::x::nem_keresheto: vegyes szöveg', 'regi_alak_valos'),
                (g1658, latin, '', 'hibas::Jer 29:2::nem_keresheto: vegyes szöveg',
                 'regi_proba_nem_eldontheto'),
                (g1658, latin, '', 'hibas::Jer 29:2::gepi', 'regi_proba_nem_eldontheto')):
            for vag in (0, 1) if not jobb else (0,):
                regi, uj = bal + r['regi'] + jobb, bal + r['uj'] + jobb
                if vag:
                    regi, uj = regi[:-1], uj + '\u05d0'                             # részszó: az utolsó betű nélkül
                kod, ki = cli(g, 'beolvaszt', csere_fajl(g, [dict(r, regi=regi, uj=uj, regi_proba=proba)], oszlopok=o),
                              '--lanc', 'l1', '--ir')
                assert kod == 1 and vart + '=1' in ki and pillanat(g) == elotte, (regi, uj, proba, ki)


def test_r2_helyek_es_kezi_itelet():
    """Héber régi alaknál a hely létező igehely, a `nem_keresheto` csak kézi ítélettel megy; a kézi ítéletben név, valós
    nap és érdemi indok áll."""
    o = B.CSERE_OSZLOPOK + ('regi_proba',)
    kezi = 'nem_eldontheto::Jer 29:2::gepi::kezi: %s'
    with ideiglenes_repo() as g:
        g1658, _g2048, _jo = _sece_repo(g)
        elotte = pillanat(g)

        def be(proba, vart):
            kod, ki = cli(g, 'beolvaszt', csere_fajl(g, [dict(g1658, regi_proba=proba)], oszlopok=o), '--lanc', 'l1')
            assert (kod == 0 if vart == 'rendben' else kod == 1 and vart + '=1' in ki), (proba, ki)
            assert pillanat(g) == elotte
        for hely in ('nincs', 'semmi', '?', 'n/a', '.', '1Móz 1:1; xx', '1Móz 1:1', '1Móz 99:1'):
            be('hibas::%s::nem_keresheto: x' % hely, 'regi_proba_alak')
        for hely in ('nincs', '1Móz 1:1; xx', '1Kir 21:8; 1Móz 99:1'):
            be('hibas::%s::gepi' % hely, 'regi_proba_alak')
            for ker in ('gepi', 'nem_keresheto: a szótár szava'):
                be('nem_eldontheto::%s::%s::kezi: X | 2026-12-23 | a vers másik szava' % (hely, ker), 'regi_proba_alak')
        be('nem_eldontheto::1Móz 1:1::nem_keresheto: a szótár szava::kezi: X | 2026-12-23 | a vers másik szava', 'rendben')
        for x in ('- | 0000-99-99 | -', 'gep | 2026-12-23 | .', '12 | 2026-12-23 | a vers másik szava',
                  'X | 2026-02-30 | a vers másik szava', 'X | 0001-01-01 | a vers másik szava',
                  'X | 2999-01-01 | a vers másik szava', 'X | 2026-12-23 | mert', 'X | 2026-12-23 | mert mert mert',
                  'X | 2026-12-23 | 1 2 3 4', 'X | 2026-12-23'):
            be(kezi % x, 'regi_proba_alak')
        be(kezi % 'X | 2026-12-23 | a vers másik szava', 'rendben')


def test_r3_sajat_hely_es_ketes_strong():
    """A sor saját TAHOT- és Macula-helyét a gép maga nézi meg; a többértelmű görög szó Macula-párja nem végleges tiltás."""
    j = B.Jegyzek.betolt(GYOKER)

    def baj(regi, uj, strong, tanuk, proba):
        r = cs(regi, uj, tabla='konkordancia/SECE_G_teljes.tsv', k='Strong_padded=' + strong, mezo='Teljes_szocikk',
               tanuk=tanuk, regi_proba=proba)
        return B.okkod(B.regi_proba_baj(r, j) or 'rendben')
    kezi = 'nem_eldontheto::1Móz 1:1::gepi::kezi: X | 2026-12-23 | a vers másik szava'
    for _azon, strong, hely, regi, uj in SECE_MAS_SZO:
        for nev in B.HEBER_TANUK:
            tanuk = 'KAROLI::x::igazol::y ;; %s::%s::igazol::%s' % (nev, hely, uj)
            assert baj(regi, uj, strong, tanuk, 'hibas::1Móz 1:1::gepi') == 'regi_proba_nem_eldontheto', (strong, nev)
            assert baj(regi, uj, strong, tanuk, kezi) == 'rendben', strong
    # G2919 (κρίνω, ítél): a Hós 14:6 κρίνον (liliom) alakja κρίνω is lehet
    susan = 'שׁוּשַׁן'
    assert baj(susan, 'שָׁפַט', 'G2919', JO_TANU, 'hibas::1Móz 1:1::gepi') == 'regi_proba_nem_eldontheto'
    assert baj(susan, 'שָׁפַט', 'G2919', JO_TANU, kezi) == 'rendben'
    assert baj('שָׁפַט', susan, 'G2919', JO_TANU, kezi) == 'regi_alak_valos'          # az egyértelmű pár tiltás marad


def test_r4_strong_nelkuli_lxx_szo():
    """A Strong-szám nélküli LXX-szó (Ruth 1:20 πικράν ~ „Πικρά”) rokon alakja a G4088 (πικρία) nem biztos párja: a régi
    alak (מָרָא) nem írható át kézi ítélet nélkül (F241-KI23.11 bukó mintája)."""
    j = B.Jegyzek.betolt(GYOKER)
    mara, uj = '\u05de\u05b8\u05e8\u05b8\u05d0', '\u05de\u05b8\u05e8\u05b8\u05d4'
    r = cs(mara, uj, tabla='konkordancia/SECE_G_teljes.tsv', k='Strong_padded=G4088', mezo='Teljes_szocikk',
           tanuk='TAHOT::2Móz 15:23::igazol::%s ;; MACULA_HEBER::2Móz 15:23::igazol::%s' % (uj, uj),
           regi_proba='hibas::2Móz 15:23::gepi')
    assert any(p[1].startswith('RUT 1:20!9') and not p[3] for p in j.gorog_parok('G4088'))
    assert B.okkod(B.regi_proba_baj(r, j) or 'rendben') == 'regi_proba_nem_eldontheto', B.regi_proba_baj(r, j)
    kezi = dict(r, regi_proba='nem_eldontheto::2Móz 15:23::gepi::kezi: X | 2026-12-23 | a vers másik szava')
    assert B.regi_proba_baj(kezi, j) is None
    # nem rokon görög szónál (λόγος) a Strong nélküli πικράν nem pár
    assert not any(p[1].startswith('RUT 1:20!9') for p in j.gorog_parok('G3056'))
    assert B._rokon_gorog('πικραν', {'πικρια'}) and not B._rokon_gorog('καταρα', {'καταβαινω'})
    # az LXX_OS-ben sehol meg nem levő alakú Strong nélküli Macula-token is nem biztos pár (Dán 3:28 λατρεύσωσι ~ G2999)
    assert any(p[1].startswith('DAN') and 'λατρε' in p[1] and not p[3] for p in j.gorog_parok('G2999'))
    for szo, lemma in (('λογω', 'λογοσ'), ('οδον', 'οδοσ'), ('υιου', 'υιοσ'), ('θεου', 'θεοσ')):   # rövid szavak ragozva
        assert B._rokon_gorog(szo, {lemma}), (szo, lemma)
    assert not B._rokon_gorog('λογιζομαι', {'λογοσ'}) and not B._rokon_gorog('υιοθεσια', {'υιοσ'})


def test_x4_mar_beirt_beszurt_sor_utan():
    """Naplón kívül beszúrt vagy törölt sor után a sorindex nem azonosít: a már beírt csere új láncon sem írható be
    kétszer. Más sorra, a naplózott állapotban továbbra is mehet (`test_x3`)."""
    for ujsor in (True, False):
        with ideiglenes_repo() as g:
            r = cs('beta', 'beta x')
            var(*beolvaszt(g, [r], '--ir'))
            commit(g)
            ut = os.path.join(g, *F_.split('/'))
            sorok = B.fajl_bajtok(ut).decode('utf-8').split('\n')
            i = next(i for i, x in enumerate(sorok) if x.startswith('szotar\t')) + 1
            assert 'beta x' in sorok[i]
            minta = sorok[i].replace('G0001', 'G0000').replace('beta x', 'mas')
            sorok[i:i] = [minta, minta.replace('G0000', 'G0009')] if ujsor else [minta]
            if not ujsor:                                       # a sorok száma változatlan, a helyük nem
                del sorok[i + 2]
            with open(ut, 'wb') as f:
                f.write('\n'.join(sorok).encode('utf-8'))
            commit(g)
            elotte = pillanat(g)
            for lanc in ('l2', 'l3'):
                kod, ki = beolvaszt(g, [r], '--ir', lanc=lanc)
                var(kod, ki, 2)
                assert 'már be van írva (l1-00001)' in ki and pillanat(g) == elotte, ki


def test_x5_sajat_kulcsot_iro_sor():
    """A saját kulcsoszlopát átíró sor egymagában is megáll, a teendőt megnevező üzenettel; állandó kulccsal bemegy."""
    with ideiglenes_repo() as g:
        tabla, allando = _ket_cimke(g)
        r = cs('H0002', 'H0003', tabla=tabla, k=_strong('H0002'), mezo='Strong-szám', tanuk=CIMKE_TANU)
        elotte = pillanat(g)
        kod, ki = beolvaszt(g, [r], '--ir')
        var(kod, ki, 2)
        assert 'a saját kulcsának `Strong-szám` oszlopát' in ki and 'külön fájlban' not in ki, ki
        assert pillanat(g) == elotte
        var(*beolvaszt(g, [dict(r, kulcs=allando['B'])], '--ir'))
        mer(g, 'l1')


def test_q6_zart_lista_a_kodban():
    """A `regi_listak.tsv` bővítése vagy hash-ének átírása nem ad mentességet: csak a kódban álló három lista számít."""
    t = B.Tablak(GYOKER).tabla(B.REGI_LISTAK_UT)
    assert {(t.cella(i, 'fajl'), t.cella(i, 'sha1')) for i in t.adat_sorok()} == set(ZART_EREDETI) and len(ZART_EREDETI) == 3
    with ideiglenes_repo() as g:
        r = cs('beta', 'BETA', proveniencia='manual')
        for fajl in ('naplok/THAYER_DONTESEK/glossza.tsv', 'uj_lista.tsv'):
            ut = _ir(g, fajl, [_sor(*B.REGI_AZONOSSAG + ('dontes',)), _sor(*[r[o] for o in B.REGI_AZONOSSAG] + ['csere'])])
            _ir(g, B.REGI_LISTAK_UT, [_sor('fajl', 'sha1', 'megjegyzes'),
                                      _sor(fajl, hashlib.sha1(B.fajl_bajtok(ut)).hexdigest(), 'x')])
            elotte = pillanat(g)
            kod, ki = cli(g, 'beolvaszt', csere_fajl(g, [r]), '--lanc', 'l1', '--ir', regi_lista=False)
            var(kod, ki, 2)
            assert 'a felsorolás zárt' in ki and pillanat(g) == elotte, ki


# ---------------------------------------------------------------------------
# Az átemelt BDB-napló (F241-KI23.9)
# ---------------------------------------------------------------------------
H = {'alef': '\u05d0', 'mem': '\u05de', 'pe': '\u05e4', 'res': '\u05e8', 'dalet': '\u05d3', 'rafe': '\u05bf', 'maqqef': '\u05be'}
SZO1, SZO2 = '\u05d9\u05d5\u05dd', '\u05d2\u05d3\u05d5\u05dc'                    # két héber szó a szórendcseréhez
MEMES, PES = '\u05de\u05e0\u05d9\u05dd', '\u05e4\u05e0\u05d9\u05dd'
DALETES, RESES = '\u05e9\u05d3\u05d4', '\u05e9\u05e8\u05d4'
EN_K = 'strong=H0001|sorszam=%d'
EN_SZ = {1: 'alpha %s %s end' % (SZO2, SZO1), 2: 'beta %s end 5:6 Gen Arabic, x' % MEMES,
         3: 'gamma %s end qal' % DALETES}


def _hu_k(sz):
    return 'szotar=BDB|strong=H0001|entry_id=H1|jelentes_szam=sz%d|mezo=forditas_hu' % sz


def _at_alap(g):
    """A tesztrepó BDB-táblái a mai (régi) sémában, commitolva; a 3. szakasz fordításának hash-e idegen."""
    _ir(g, M.SZAKASZOK, ['# GENERÁLT: régi', '# forras: régi', _sor('strong', 'sorszam', 'jel', 'szoveg', 'belso_fejek')] + [
        _sor('H0001', str(n), '', sz, '%d|qal|x' % sz.index('qal') if 'qal' in sz else '') for n, sz in EN_SZ.items()])
    fej = olvas(g, B.FORDITASOK).decode('utf-8').split('\n')[:5]
    _ir(g, B.FORDITASOK, fej + [_ford('BDB', 'H0001', 'H1', 'sz%d' % n, _h('', sz) if n < 3 else 'f' * 40,
                                      'magyar %s %s' % (SZO2, SZO1)) for n, sz in EN_SZ.items()])
    commit(g)


def _at_sor(regi, uj, ok, tanuk, k=EN_K % 1, tabla=M.SZAKASZOK, mezo='szoveg'):
    return dict(tabla=tabla, kulcs=k, mezo=mezo, regi=regi, uj=uj, ok=ok, tanuk=tanuk)


JO_SOROK = (_at_sor('%s %s' % (SZO2, SZO1), '%s %s' % (SZO1, SZO2), 'heber_sorrend', 'ATEMELT::szorend'),
            _at_sor(MEMES, PES, 'pe_mem', 'ATEMELT::mem_pe', EN_K % 2),
            _at_sor('%s %s' % (SZO2, SZO1), '%s %s' % (SZO1, SZO2), 'heber_sorrend', 'ATEMELT::szorend', _hu_k(1),
                    B.FORDITASOK, 'forditas_hu'))


def _potlo(tabla, k, mezo, regi, uj, ok, indok='teszt-ok'):
    return dict(tabla=tabla, kulcs=k, mezo=mezo, pozicio='0', regi=regi, uj=uj, ok=ok, tanuk='', indok=indok,
                proveniencia='manual', vonatkozik='', fajta='szarmaztatott')

NEM_ELO = (('alpha', 'ALPHA', EN_K % 1),)                   # tiltott csere, amely a tesztnaplóban nem él


def _at_naplo(g, sorok=JO_SOROK, potlok=(), fej=' | uj_oszlop=%s:eredet | fejsor=%s' % (M.SZAKASZOK, M.SZAKASZOK),
              rogzit=True, lanc='bdb_pr', eredet=True, tabla_ir=True, tilto=NEM_ELO):
    """Kézzel írt, utólagos napló és a hozzá illő mai táblák (új `eredet` oszloppal, új fejsorokkal)."""
    alap = _git(g, 'rev-parse', 'HEAD')
    a, ki = B.Allapot(B.Tablak(g)), []
    for r in sorok:
        t = a.tablak.tabla(r['tabla'])
        s = dict(r, azon=B.azonosito(lanc, len(ki) + 1), lanc=lanc, fajta='csere', indok='i', proveniencia='manual', vonatkozik='',
                 pozicio=str(t.cella(t.keres(r['kulcs']), r['mezo']).index(r['regi'])))
        ki.append(s)
        for d in a.lep(dict(s, tanuk='')):
            ki.append(B._szarmaztatott_sor(B.azonosito(lanc, len(ki) + 1), lanc, d))
    for p in potlok:
        s = dict(p, azon=B.azonosito(lanc, len(ki) + 1), lanc=lanc)
        t = a.tablak.tabla(p['tabla'])
        t.ir(t.keres(p['kulcs']), p['mezo'], p['uj'])
        ki.append(s)
    if tabla_ir:
        for rel in (M.SZAKASZOK, B.FORDITASOK):
            x = a.tablak.tabla(rel).bajtok().decode('utf-8').split('\n')[:-1]
            if rel == M.SZAKASZOK and eredet:
                x = ['# GONDOZOTT', '# új fejsor', x[2] + '\teredet'] + [y + '\tjavitott' for y in x[3:]]
            _ir(g, rel, x)
    ut = _ir(g, 'naplok/BEOLVASZTAS/%s/naplo.tsv' % lanc, [
        '# BEOLVASZTÁSI NAPLÓ | lanc=%s | alap=%s%s | fogyasztó nem olvassa' % (lanc, alap, fej),
        _sor(*B.NAPLO_OSZLOPOK)] + [_sor(*[s[o] for o in B.NAPLO_OSZLOPOK]) for s in ki])
    _at_tilto(g, tilto)
    _at_jegyzek(g, *(B.lenyomat(g, ut)[:2] if rogzit else ('-', '-')))
    return ut


def test_eredet_koveti_a_cseret():
    """A beolvasztó a gondozott szakasztábla `eredet` mezőjét is írja: új cserénél magától, a korábbi hiányt az `eredet`
    parancs pótolja; idegen alakú értékhez és nem érintett sorhoz nem nyúl."""
    with _at_repo() as (g, ut):
        rel = M.SZAKASZOK
        tut = os.path.join(g, *rel.split('/'))
        with open(tut, encoding='utf-8', newline='') as f:
            szoveg = f.read()
        with open(tut, 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg.replace('\tjavitott\n', '\tnyers\n').rstrip('\n') + '\n')
        n = B.Naplo.olvas(ut)
        elok = collections.defaultdict(set)
        for s in n.sorok:
            if s['fajta'] == 'csere' and s['tabla'] == rel:
                elok[s['kulcs']] |= set(s['ok'].split('+'))
        assert elok
        elotte = pillanat(g)
        kod, ki = cli(g, 'eredet', ut)
        var(kod, ki)
        assert 'pótolt eredet: %d (próba' % len(elok) in ki and pillanat(g) == elotte, ki
        kod, ki = cli(g, 'eredet', ut, '--ir')
        var(kod, ki)
        t = B.Tablak(g).tabla(rel)
        for i in t.adat_sorok():
            k = 'strong=%s|sorszam=%s' % (t.cella(i, 'strong'), t.cella(i, 'sorszam'))
            vart = 'javitott:' + ','.join(sorted(elok[k])) if k in elok else 'nyers'
            assert t.cella(i, 'eredet') == vart, (k, t.cella(i, 'eredet'), vart)
        kod, ki = cli(g, 'eredet', ut)
        assert kod == 0 and 'pótolt eredet: 0' in ki, ki
        _at_mer(g, 0)
        # új csere: a kiírandó tábla `eredet`-je a meglévő osztályok és az új `ok` uniója
        kulcs = EN_K % 1
        volt = cella(g, rel, kulcs, 'eredet').split(':', 1)[1].split(',')
        allapot, munka = B._alapbol(g, n, ut, {rel})
        x = dict(tabla=rel, kulcs=kulcs, mezo='szoveg', regi='end', uj='END', ok='maqqef+hivatkozas', tanuk='', indok='i', proveniencia='manual',
                 azon=B.azonosito('bdb_pr', len(n.sorok) + 1), lanc='bdb_pr', fajta='csere', vonatkozik='')
        x['pozicio'] = str(cella(g, rel, kulcs, 'szoveg').index('end'))
        allapot.lep(x)
        B._eredmeny_epit(g, ut, n, allapot, [x], [], None, munka)
        kell = 'javitott:' + ','.join(sorted(set(volt) | {'maqqef', 'hivatkozas'}))
        assert munka.tabla(rel).cella(munka.tabla(rel).keres(kulcs), 'eredet') == kell
        t = munka.tabla(rel)
        t.ir(t.keres(kulcs), 'eredet', 'javitott')
        assert not B.eredet_kovet(t, t.keres(kulcs), ['maqqef'])


def _at_tilto(g, sorok=NEM_ELO, tabla=M.SZAKASZOK, mezo='szoveg'):
    return _ir(g, M.TILTO, ['# Tiltólista', _sor(*M.TILTO_OSZLOPOK)]
               + [_sor(tabla, k, mezo, regi, uj, 'teszt-ok', 'forras') for regi, uj, k in sorok])


def _at_jegyzek(g, bajt, sha, lanc=M.LANC, naplo=M.NAPLO, dontes=M.DONTES, tobb=(), tilto=None, engedely=None):
    """A jegyzék; `tilto`, `engedely`: a tiltó- és az engedélylista (bajt, sha1) mezője, alapból a mai fájlé („-”, ha nincs)."""
    if engedely is None:
        e = B.fajl_bajtok(os.path.join(g, *M.ENGEDELY.split('/')))
        engedely = ('-', '-') if e is None else (len(B._lf(e)), hashlib.sha1(B._lf(e)).hexdigest())
    if tilto is None:
        b = B._lf(B.fajl_bajtok(os.path.join(g, *M.TILTO.split('/'))) or b'')
        tilto = len(b), hashlib.sha1(b).hexdigest()
    _ir(g, M.JEGYZEK_UT, [_sor(*M.JEGYZEK_OSZLOPOK), _sor(lanc, naplo, str(bajt), sha, dontes, M.TILTO, str(tilto[0]), tilto[1], M.ENGEDELY,
                                             str(engedely[0]), engedely[1])] + list(tobb))


def _at_mer(g, vart, *reszek, ut=None):
    kod, ki = cli(g, 'utomeres', ut or os.path.join(g, *M.NAPLO.split('/')), env={'PARDES_TANU_BDB': os.path.join(g, 'sefaria')})
    var(kod, ki, vart)
    for x in reszek:
        assert x in ki, (x, ki)
    return ki


@contextlib.contextmanager
def _at_repo(*args, **kw):
    with ideiglenes_repo() as g:
        _at_alap(g)
        ut = _at_naplo(g, *args, **kw)
        yield g, ut


def test_za1_rogzitett_naplo():
    """A rögzített napló zöld; hiányzó vagy eltérő hash-nél, hiányzó vagy hibás jegyzéknél minden átemelt sor bukik."""
    with _at_repo() as (g, ut):
        ki = _at_mer(g, 0, 'átemelt (a rögzített bdb_pr napló sora): 3', 'új oszlop: %s:eredet' % M.SZAKASZOK)
        assert 'tanúkapun bukott: 0' in ki
        db, sha = B.lenyomat(g, ut)[:2]
        _at_jegyzek(g, '-', '-')
        _at_mer(g, 1, 'atemelt_nincs_rogzitve', 'nincs kitöltve')
        for hibas in ((db, 'a' * 40), (db - 1, sha), (db + 1, sha), ('0', hashlib.sha1(b'').hexdigest())):
            _at_jegyzek(g, *hibas)
            _at_mer(g, 1, 'atemelt_nincs_rogzitve')
        for hibas in (dict(lanc='l1'), dict(naplo='naplok/BEOLVASZTAS/l1/naplo.tsv'), dict(dontes='-'),
                      dict(dontes=M.DONTES.replace('D79', 'D62')), dict(tobb=[_sor('l1', 'x', '1', sha, M.DONTES, M.TILTO, '1', sha, '-', '-', '-')])):
            _at_jegyzek(g, db, sha, **hibas)
            _at_mer(g, 2, 'pontosan egy sor')
        os.remove(os.path.join(g, *M.JEGYZEK_UT.split('/')))
        _at_mer(g, 1, 'atemelt_nincs_rogzitve: nincs jegyzék', 'tiltólista: nincs jegyzék')
        _at_jegyzek(g, db, sha)
        _at_mer(g, 0)
        # a rögzített sor utólagos átírása: az új tartalom hash-e más
        b = B.fajl_bajtok(ut).decode('utf-8')
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(b.replace('\ti\tmanual', '\tj\tmanual', 1))
        _at_mer(g, 1, 'hash-eltérés')
        # CRLF-es munkafa (autocrlf) ugyanaz a napló
        with open(ut, 'w', encoding='utf-8', newline='\r\n') as f:
            f.write(b)
        _at_mer(g, 0)
    t = B.Tablak(GYOKER).tabla(M.JEGYZEK_UT)                    # a valódi jegyzék olvasható
    assert [t.cella(i, 'lanc') for i in t.adat_sorok()] == [M.LANC, 'thayer']
    B.rogzitett(GYOKER)


def test_za2_uj_csere_mas_lanc():
    """Új csere, a rögzített rész után hozzáfűzött sor, más lánc és más tábla a címkével bukik; a visszavonás megy."""
    with _at_repo() as (g, ut):
        r = dict(cs(PES, MEMES, tanuk='ATEMELT::mem_pe', tabla=M.SZAKASZOK, k=EN_K % 2, mezo='szoveg'), ok='pe_mem',
                 regi_proba='hibas::1Móz 1:1::gepi')
        commit(g)
        for lanc in ('bdb_pr', 'l1'):
            elotte = pillanat(g)
            kod, ki = cli(g, 'beolvaszt', csere_fajl(g, [r], oszlopok=B.CSERE_OSZLOPOK + ('regi_proba',)), '--lanc', lanc, '--ir')
            var(kod, ki, 1)
            assert 'atemelt_uj_csere' in ki and pillanat(g) == elotte, ki
        # a hozzáfűzött átemelt sor (érvényes visszajátszás mellett) nem a rögzített rész
        a = B.Allapot(B.Tablak(g, B.git_olvaso(g, B.Naplo.olvas(ut).alap)))
        n = B.Naplo.olvas(ut)
        B.visszajatssz(a, n.sorok)
        k = len(n.sorok) + 1
        s = dict(_at_sor('beta', 'BETA', 'sef_rend', 'ATEMELT::egyeb', EN_K % 2), azon=B.azonosito('bdb_pr', k), lanc='bdb_pr',
                 fajta='csere', pozicio='0', indok='i', proveniencia='manual', vonatkozik='')
        uj = [s] + [B._szarmaztatott_sor(B.azonosito('bdb_pr', k + 1), 'bdb_pr', d) for d in a.lep(s)]
        eredeti = B.fajl_bajtok(ut)
        with open(ut, 'wb') as f:
            f.write(n.bovitve(uj).bajtok)
        _at_mer(g, 1, '%s: tanúkapu: atemelt_uj_csere' % s['azon'])
        with open(ut, 'wb') as f:
            f.write(eredeti)
        kod, ki = cli(g, 'visszavon', ut, 'bdb_pr-00001', '--indok', 'teszt', '--ir')
        var(kod, ki)
        ki = _at_mer(g, 0, 'visszavont: 1')
        assert cella(g, M.SZAKASZOK, EN_K % 1, 'szoveg') == EN_SZ[1] and cella(g, M.SZAKASZOK, EN_K % 1, 'eredet') == 'javitott'
        assert cella(g, B.FORDITASOK, _hu_k(1), 'forras_hash') == _h('', EN_SZ[1])
    with _at_repo(lanc='l1', rogzit=False) as (g, ut):          # más lánc naplója
        _at_mer(g, 1, 'atemelt_nincs_rogzitve', ut=ut)
        try:
            B.lenyomat(g, ut)
            raise AssertionError('más lánc naplója rögzíthető')
        except B.Hiba:
            pass
    k = 'szotar=Thayer|strong=G0001|entry_id=G1|jelentes_szam=sz1|mezo=forditas_hu'
    with _at_repo([_at_sor('beta gamma', 'gamma beta', 'sef_rend', 'ATEMELT::egyeb', k, B.FORDITASOK, 'forditas_hu')]) as (g, _u):
        _at_mer(g, 1, 'atemelt_hatokor')
    with ideiglenes_repo() as g:                                # a rögzített bdb_pr mellett más lánc a rögzített sorral
        _at_alap(g)
        ut = _at_naplo(g)
        jegyzek = B.Jegyzek.betolt(g)
        s = B.Naplo.olvas(ut).sorok[0]
        assert B.tanu_itelet(s, jegyzek, g) == (True, 'rendben')
        for m, ertek in (('lanc', 'l1'), ('azon', 'bdb_pr-00002'), ('pozicio', '7'), ('kulcs', EN_K % 2), ('uj', 'x'), ('indok', 'j'),
                         ('tanuk', 'ATEMELT::egyeb')):
            jo, ok = B.tanu_itelet(dict(s, **{m: ertek}), jegyzek, g)
            assert not jo and ok.startswith('atemelt_uj_csere'), (m, ok)


SEF = 'SEFARIA_BDB::a.json::igazol::'


def _at_itel(regi, uj, ok, tanuk, k=EN_K % 1, szoveg=None):
    """Az `utomeres` ítélete egyetlen rögzített sorra: 'rendben' vagy az okkód."""
    with ideiglenes_repo() as g:
        _at_alap(g)
        t = olvas(g, M.SZAKASZOK).decode('utf-8').split('\n')[:-1]
        _ir(g, M.SZAKASZOK, t + [_sor('H0001', '9', '', 'Arabic ' + regi + ' vege', '')])
        _ir(g, 'sefaria/a.json', [json.dumps([{'parent_lexicon': 'BDB Dictionary', 'headword': 'x', 'content': {'senses': [
            {'definition': 'Arabic \u062f\u0645, 5:6; Ex 7:8 %s %s; %s, %s Joel; Arabic 7:8 vege Arabic \u03c8 7:8 vege' % (
                PES, SZO1, RESES, SZO2)}]}}],
            ensure_ascii=False)])
        commit(g)
        _at_naplo(g, [_at_sor(regi, uj, ok, tanuk, EN_K % 9)])
        kod, ki = cli(g, 'utomeres', os.path.join(g, *M.NAPLO.split('/')), env={'PARDES_TANU_BDB': os.path.join(g, 'sefaria')})
        m = re.search(r'tanúkapu: (\w+)', ki)
        assert (kod == 0) == (m is None), ki
        return m.group(1) if m else 'rendben'


def test_za3_archivum_nelkul():
    """`--archivum-nelkul`: csak hiányzó archívumnál hat, csak a visszakeresést hagyja ki, kiírja, és csak az utómérésé."""
    def mer(g, archivum, *kapcsolo):
        return cli(g, 'utomeres', os.path.join(g, *M.NAPLO.split('/')), *kapcsolo, env={'PARDES_TANU_BDB': os.path.join(g, archivum)})

    def lista(g, *nevek):
        _ir(g, B.ARCHIVUM_LISTA_UT, ['# lista', _sor('ut', 'meret', 'sha256')] + [_sor('bdb/api/' + n, '1', 'x') for n in nevek])

    K, KIMARADT = '--archivum-nelkul', 'KIMARADT: SEFARIA_BDB'
    for idezet, meglevo in ((PES, 0), (SZO1 + ' ' + PES, 1)):          # az archívumban álló, illetve ott nem álló idézet
        with ideiglenes_repo() as g:
            _at_alap(g)
            t = olvas(g, M.SZAKASZOK).decode('utf-8').split('\n')[:-1]
            _ir(g, M.SZAKASZOK, t + [_sor('H0001', '9', '', 'Arabic ' + MEMES + ' vege', '')])
            _ir(g, 'sefaria/a.json', [json.dumps([{'parent_lexicon': 'BDB Dictionary', 'headword': 'x', 'content': {'senses': [
                {'definition': PES}]}}], ensure_ascii=False)])
            commit(g)
            _at_naplo(g, [_at_sor(MEMES, PES, 'pe_mem', 'ATEMELT::massalhangzos ;; ' + SEF + idezet, EN_K % 9)])
            os.makedirs(os.path.join(g, 'ures'))
            lista(g, 'a.json')
            for kapcsolo in ((), (K,)):                                 # meglévő archívumnál a kapcsoló hatástalan
                kod, ki = mer(g, 'sefaria', *kapcsolo)
                assert kod == meglevo and KIMARADT not in ki and ('idezet_nincs_meg' in ki) == bool(meglevo), ki
            for hianyzo in ('nincs_ilyen', 'ures'):
                kod, ki = mer(g, hianyzo)                               # kapcsoló nélkül a hiányzó archívum bukás
                assert kod == 1 and 'idezet_nincs_meg' in ki and KIMARADT not in ki, ki
                kod, ki = mer(g, hianyzo, K)
                assert kod == 0 and KIMARADT in ki and '1 egyedi idézet (1 fájl)' in ki, ki
            lista(g, 'b.json')                                          # a listán nem álló fájl továbbra is bukás
            kod, ki = mer(g, 'nincs_ilyen', K)
            assert kod == 1 and 'idezet_nincs_meg' in ki and KIMARADT not in ki, ki
            os.remove(os.path.join(g, *B.ARCHIVUM_LISTA_UT.split('/')))
            kod, ki = mer(g, 'nincs_ilyen', K)
            assert kod == 2 and 'hash-listája sincs meg' in ki, ki
    with ideiglenes_repo() as g:                                        # a többi feltétel archívum nélkül is mér
        _at_alap(g)
        t = olvas(g, M.SZAKASZOK).decode('utf-8').split('\n')[:-1]
        _ir(g, M.SZAKASZOK, t + [_sor('H0001', '9', '', 'Arabic ' + MEMES + ' vege', '')])
        commit(g)
        _at_naplo(g, [_at_sor(MEMES, PES, 'pe_mem', 'ATEMELT::massalhangzos ;; ' + SEF + SZO1, EN_K % 9)])
        lista(g, 'a.json')
        kod, ki = mer(g, 'nincs_ilyen', K)
        assert kod == 1 and 'atemelt_igazolas' in ki and KIMARADT in ki, ki
    for parancs in ('beolvaszt', 'visszavon', 'visszajatszas'):
        with contextlib.redirect_stderr(io.StringIO()):
            try:
                B._parser().parse_args([parancs, 'x', 'y', '--lanc', 'l', '--indok', 'i', K][:3 if parancs == 'visszajatszas' else None]
                                       + ([K] if parancs == 'visszajatszas' else []))
                raise AssertionError('%s: az archívum nélküli mód csak az utómérésé' % parancs)
            except SystemExit:
                pass


def test_za3_osztalyok():
    """A megtartott osztály magában elég; a tiltott csak saját, soronkénti igazolással; a félrecímkézett sor bukik."""
    rend = ('%s %s' % (SZO2, SZO1), '%s %s' % (SZO1, SZO2))
    maq = ('%s%s %s' % (SZO1, H['rafe'], SZO2), '%s%s%s' % (SZO1, H['maqqef'], SZO2))
    for regi, uj, ok, tanuk, vart in (
            rend + ('heber_sorrend', 'ATEMELT::szorend', 'rendben'),
            maq + ('maqqef', 'ATEMELT::kotojel', 'rendben'),
            (MEMES, PES, 'pe_mem', 'ATEMELT::mem_pe', 'rendben'),
            (MEMES, PES, 'maqqef+pe_mem', 'ATEMELT::mem_pe', 'rendben'),
            ('Sh®°ôl', 'Sheʾôl', 'atiras', 'ATEMELT::atiras', 'rendben'),
            rend + ('sef_rend', 'ATEMELT::egyeb', 'rendben'),
            (MEMES, PES, 'pe_mem', 'ATEMELT::massalhangzos ;; ' + SEF + PES, 'rendben'),
            (MEMES, PES, 'pe_mem', 'ATEMELT::massalhangzos', 'atemelt_igazolas'),
            (MEMES, PES, 'pe_mem', 'ATEMELT::massalhangzos ;; ' + SEF + SZO1, 'atemelt_igazolas'),
            # a címke nem az `ok` szerinti osztály, vagy nem létező osztály
            rend + ('heber_sorrend', 'ATEMELT::mem_pe', 'atemelt_osztaly'),
            rend + ('uj_osztaly', 'ATEMELT::egyeb', 'atemelt_osztaly'),
            rend + ('heber_sorrend', 'ATEMELT::minden', 'atemelt_osztaly'),
            rend + ('heber_sorrend', 'ATEMELT::', 'atemelt_osztaly'),
            # rés–dálet: saját igazolás nélkül semmilyen címkével
            (DALETES, RESES, 'res_dalet', 'ATEMELT::res_dalet', 'atemelt_igazolas'),
            (DALETES, RESES, 'res_dalet', 'ATEMELT::egyeb', 'atemelt_osztaly'),
            (DALETES, RESES, 'maqqef+res_dalet', 'ATEMELT::kotojel', 'atemelt_osztaly'),
            (DALETES, RESES, 'betu', 'ATEMELT::egyeb', 'atemelt_igazolas'),
            (DALETES, RESES, 'heber_sorrend', 'ATEMELT::szorend', 'atemelt_igazolas'),
            (DALETES, RESES, 'res_dalet', 'ATEMELT::res_dalet ;; ' + SEF + SZO1, 'atemelt_igazolas'),
            (DALETES, RESES, 'res_dalet', 'ATEMELT::res_dalet ;; ' + SEF + DALETES, 'idezet_nincs_meg'),
            (DALETES, RESES, 'res_dalet', 'ATEMELT::res_dalet ;; ' + SEF + RESES, 'rendben'),
            # B78
            ('Hós', 'Jóel', 'B78', 'ATEMELT::B78', 'atemelt_igazolas'),
            ('Hós', 'Jóel', 'B78', 'ATEMELT::egyeb', 'atemelt_osztaly'),
            ('Hós', 'Jóel', 'B78', 'ATEMELT::B78 ;; ' + SEF + '5:6', 'atemelt_igazolas'),
            ('Hós', 'Jóel', 'B78', 'ATEMELT::B78 ;; ' + SEF + 'Joel', 'rendben'),
            ('x,;', 'x;', 'B78', 'ATEMELT::B78 ;; ' + SEF + '5:6', 'atemelt_igazolas'),
            # hivatkozás és igehely
            ('7:9', '7:8', 'hivatkozas', 'ATEMELT::hivatkozas', 'atemelt_igazolas'),
            ('7:9', '7:8', 'igehely', 'ATEMELT::igehely', 'atemelt_igazolas'),
            ('7:9', '7:8', 'igehely', 'ATEMELT::igehely ;; ' + SEF + '5:6', 'atemelt_igazolas'),
            ('7:9', '7:8', 'igehely', 'ATEMELT::igehely ;; ' + SEF + 'Ex 7:8', 'rendben'),
            ('Lev 7:8', 'Exod 7:8', 'hivatkozas', 'ATEMELT::igehely ;; ' + SEF + 'Ex 7:8', 'rendben'),
            ('2Móz 1:2', '1Móz 1:1', 'hivatkozas_kezi', 'ATEMELT::igehely ;; TAHOT::1Móz 1:1::igazol::' + BRESIT, 'rendben'),
            ('7:8 Dan', '7:8 ', 'hivatkozas', 'ATEMELT::hivatkozas ;; ' + SEF + '7:8', 'atemelt_igazolas'),
            # „[…]”
            ('q', 'q […]', 'hivatkozas', 'ATEMELT::hivatkozas', 'atemelt_igazolas'),
            ('q', 'q […]', 'sef_rend', 'ATEMELT::egyeb', 'atemelt_igazolas'),
            ('q', 'q […]', 'hivatkozas', 'ATEMELT::hivatkozas ;; ' + SEF + 'Ex 7:8', 'atemelt_igazolas'),
            ('q', 'q […]', 'hivatkozas', 'ATEMELT::hivatkozas ;; ' + SEF + '\u062f\u0645, 5:6; Ex', 'atemelt_igazolas'),
            ('q', 'q […]', 'hivatkozas', 'ATEMELT::hivatkozas ;; ' + SEF + 'Arabic \u062f\u0645', 'rendben'),
            # a visszaírt jel (D79): csak a jel, legfeljebb a kiesett szó vesszője helyén
            ('q', 'q […]', 'hivatkozas', 'ATEMELT::kiesesjel', 'rendben'),
            ('q , ,', 'q […],', 'hivatkozas', 'ATEMELT::kiesesjel', 'rendben'),
            ('q , ;', 'q […];', 'hivatkozas+pe_mem', 'ATEMELT::kiesesjel', 'rendben'),
            ('q', 'q […]', 'heber_sorrend', 'ATEMELT::kiesesjel', 'atemelt_osztaly'),
            ('q […]', 'q', 'hivatkozas', 'ATEMELT::kiesesjel', 'atemelt_osztaly'),
            ('q 7:9', 'q […] 7:8', 'hivatkozas', 'ATEMELT::kiesesjel', 'atemelt_osztaly'),
            ('q', 'q […] \u062f\u0645', 'hivatkozas', 'ATEMELT::kiesesjel', 'atemelt_osztaly'),
            ('q', 'q […],', 'hivatkozas', 'ATEMELT::kiesesjel', 'atemelt_osztaly'),
            # a jel mellől csak szóköz és vessző tűnhet el: szám és szó nem olvadhat össze
            ('q 1:1, 12', 'q 1:112 […]', 'hivatkozas', 'ATEMELT::kiesesjel', 'atemelt_osztaly'),
            ('1:2,3', '1:23 […]', 'hivatkozas', 'ATEMELT::kiesesjel', 'atemelt_osztaly'),
            ('5:6 Gen Arabic', '5:6GenArabic […]', 'hivatkozas', 'ATEMELT::kiesesjel', 'atemelt_osztaly'),
            ('ab cd', 'abcd […]', 'hivatkozas', 'ATEMELT::kiesesjel', 'atemelt_osztaly'),
            ('a, b c', 'a b c […]', 'hivatkozas', 'ATEMELT::kiesesjel', 'atemelt_osztaly'),
            ('5:6', '5[…]:6', 'hivatkozas', 'ATEMELT::kiesesjel', 'atemelt_osztaly'),
            ('q […] a', 'q […] a […]', 'hivatkozas', 'ATEMELT::kiesesjel', 'rendben'),
            # a megtartott osztályok változásai együtt is állhatnak
            (MEMES + ' ' + SZO1, SZO1 + ' ' + PES, 'heber_sorrend', 'ATEMELT::szorend', 'rendben'),
            (maq[0] + ' ' + MEMES, PES + ' ' + maq[1], 'maqqef', 'ATEMELT::kotojel', 'rendben'),
            (SZO1 + H['alef'] + SZO2, SZO1 + H['maqqef'] + SZO2, 'maqqef', 'ATEMELT::kotojel', 'rendben'),
            (rend[0] + ',;', '(' + rend[1] + ';', 'heber_sorrend', 'ATEMELT::szorend', 'rendben'),       # írásjel: csak kiírva
            # versrész-betű, tartomány, a táblán kívüli átírás, új héber szó, betű: nem megtartott változás
            (rend[0] + ' 5:6a', rend[1] + ' 5:6b', 'heber_sorrend', 'ATEMELT::szorend', 'atemelt_igazolas'),
            (rend[0] + ' 5:6-8', rend[1] + ' 5:6, 8', 'heber_sorrend', 'ATEMELT::szorend', 'atemelt_igazolas'),
            (rend[0] + ' 5:6, 8', rend[1] + ' 5:6\u20138', 'heber_sorrend', 'ATEMELT::szorend', 'atemelt_igazolas'),
            ('Sh®°ôl', 'Gehenna', 'atiras', 'ATEMELT::atiras', 'atemelt_igazolas'),
            ('Sh®°ôl', 'Seól', 'atiras', 'ATEMELT::atiras', 'atemelt_igazolas'),                         # az angol lapon
            (SZO1, SZO2, 'sef_rend', 'ATEMELT::egyeb', 'atemelt_igazolas'),
            (SZO1, SZO1[::-1], 'betu', 'ATEMELT::egyeb', 'atemelt_igazolas'),
            (SZO1, SZO1 + ' ' + SZO2, 'sef_rend', 'ATEMELT::egyeb', 'atemelt_igazolas'),
            (SZO1 + H['alef'] + ' ' + SZO2, SZO2 + ' ' + SZO1, 'heber_sorrend', 'ATEMELT::szorend', 'atemelt_igazolas'),
            # igazolt csere mellett eltűnő elem: teljes idézettel, a két szomszéd szóval sem megy át
            ('5:6; 7:9', '7:8', 'igehely', 'ATEMELT::igehely ;; ' + SEF + 'Ex 7:8', 'atemelt_igazolas'),
            ('5:6; 7:9', '7:8', 'igehely', 'ATEMELT::igehely ;; ' + SEF + 'Arabic 7:8 vege', 'atemelt_igazolas'),
            ('5:6; 7:9', '7:8; 5:6', 'igehely', 'ATEMELT::igehely ;; ' + SEF + 'Ex 7:8', 'atemelt_igazolas'),
            ('Hos Amos 7:8', 'Joel 7:8', 'hivatkozas', 'ATEMELT::hivatkozas ;; ' + SEF + 'Joel', 'atemelt_igazolas'),
            ('valami egy 7:9', 'Ex 7:8', 'hivatkozas', 'ATEMELT::hivatkozas ;; ' + SEF + 'Ex 7:8', 'atemelt_igazolas'),
            ('5:6a 7:9', '5:6b 7:8', 'igehely', 'ATEMELT::igehely ;; ' + SEF + 'Ex 7:8', 'atemelt_igazolas'),
            ('Psalm Gen 7:8', 'Psa 7:8', 'hivatkozas', 'ATEMELT::hivatkozas ;; ' + SEF + '\u03c8 7:8', 'atemelt_igazolas'),
            ('Psalm Gen 7:8', 'Psa 7:8', 'hivatkozas', 'ATEMELT::hivatkozas ;; ' + SEF + 'Arabic \u03c8 7:8 vege', 'atemelt_igazolas'),
            # a megtartott osztály sora mást is változtat
            (rend[0] + ' 5:7', rend[1] + ' 5:6', 'heber_sorrend', 'ATEMELT::szorend', 'atemelt_igazolas'),
            (rend[0] + ' Hos', rend[1] + ' Joel', 'heber_sorrend', 'ATEMELT::szorend', 'atemelt_igazolas'),
            (SZO1, SZO2, 'heber_sorrend', 'ATEMELT::szorend', 'atemelt_igazolas'),
            (PES, MEMES, 'pe_mem', 'ATEMELT::mem_pe', 'atemelt_igazolas'),
            ('Sh®°ôl Hos', 'Sheʾôl Joel', 'atiras', 'ATEMELT::atiras', 'atemelt_igazolas'),
            # cáfoló tanú, hibás tétel, a címke nem az első tag
            rend + ('heber_sorrend', 'ATEMELT::szorend ;; SEFARIA_BDB::a.json::cafol::' + rend[0], 'ellentmondo'),
            rend + ('heber_sorrend', 'ATEMELT::szorend ;; valami', 'alak_hibas'),
            rend + ('heber_sorrend', SEF + PES + ' ;; ATEMELT::szorend', 'alak_hibas')):
        kapott = _at_itel(regi, uj, ok, tanuk)
        assert kapott == vart, (regi, uj, ok, tanuk, kapott, vart)
    for regi, uj, idezet, c in (                                # más hely, ill. szóhatár nélkül illő idézet sem igazol törlést
            ('5:6; 7:9', '7:8', 'Arabic 7:8 vege', 'Arabic 7:8 vege tobb Hos 7:8 Amos'),
            ('Gen Ex 7:9', 'Ex 7:8', 'Lev Ex 7:8 vege', 'Ex 7:8 vege, Lev Ex 7:8 vege'),
            ('5:6; 7:9', '7:8', 'Gen 17:8 vege 7:8', 'Gen 1 7:8 vege')):
        assert 'idézet nem igazolja' in (M.igazolas_hianya(regi, uj, [('a.json', idezet)], c) or ''), (regi, uj, idezet)


def test_za4_sema_engedely():
    """Csak a név szerint engedett új oszlop és fejsor marad ki az összevetésből, és csak a napló fejlécének kérésére."""
    with _at_repo() as (g, ut):
        var(*cli(g, 'visszajatszas', ut))
        t = olvas(g, M.SZAKASZOK).decode('utf-8')
        for mi, mire in (('\teredet\n', '\tmasik\n'), ('# új fejsor\n', '# új fejsor\n# többlet\n'), ('alpha', 'ALPHA'),
                         ('0|', '1|'), ('\tjavitott\n', '\n')):
            if mi not in t:
                continue
            _ir(g, M.SZAKASZOK, t.replace(mi, mire, 1).split('\n')[:-1])
            var(*cli(g, 'visszajatszas', ut), 1)
        _ir(g, M.SZAKASZOK, t.replace('\tjavitott', '\tnyers', 1).split('\n')[:-1])
        var(*cli(g, 'visszajatszas', ut))
        _at_jegyzek(g, '-', '-')                                # rögzítés nélkül nincs sémaengedély
        var(*cli(g, 'visszajatszas', ut), 1)
    for fej in ('', ' | uj_oszlop=%s:eredet' % M.SZAKASZOK, ' | fejsor=%s' % M.SZAKASZOK):
        with _at_repo(fej=fej) as (g, ut):                      # amit a fejléc nem kér, azon megáll
            var(*cli(g, 'visszajatszas', ut), 1)
    for fej in (' | uj_oszlop=%s:masik' % M.SZAKASZOK, ' | uj_oszlop=%s:eredet' % B.FORDITASOK, ' | fejsor=%s' % B.FORDITASOK):
        with ideiglenes_repo() as g:
            _at_alap(g)
            try:
                _at_naplo(g, fej=fej)
                raise AssertionError('nem engedett kérés: %s' % fej)
            except B.Hiba as e:
                assert 'nem engedett' in str(e), e
    with ideiglenes_repo() as g:                                # más lánc új oszlopa rögzített napló nélkül
        _at_alap(g)
        ut = _at_naplo(g, lanc='l1', rogzit=False)
        var(*cli(g, 'visszajatszas', ut), 1)


def _jeloszlop(g, ertekek=('', '', ''), nev='folytatas', elore=False):
    """A tesztrepó szakasztáblája a naplón kívüli jeloszloppal (a végén, ill. `elore`: az `eredet` előtt)."""
    x = [y.split('\t') for y in olvas(g, M.SZAKASZOK).decode('utf-8').split('\n')[:-1]]
    for y, e in zip(x[2:], (nev,) + tuple(ertekek)):
        y.insert(len(y) - 1 if elore else len(y), e)
    _ir(g, M.SZAKASZOK, ['\t'.join(y) for y in x])


def test_jeloszlop_a_naplon_kivul():
    """A `folytatas` oszlop (F241-KI23.21) név szerint, utolsó oszlopként és kötött értékkel marad ki az összevetésből."""
    with _at_repo() as (g, ut):
        _jeloszlop(g, ('', 'utalas', 'zarojel'))
        var(*cli(g, 'visszajatszas', ut))
        t = olvas(g, M.SZAKASZOK).decode('utf-8')
        for mi, mire, uzenet in (('\tutalas\n', '\tszemét\n', 'értéke nem megengedett'), ('\tutalas\n', '\tUtalas\n', 'értéke nem megengedett'),
                                 ('\tutalas\n', '\n', 'mező áll'), ('alpha', 'ALPHA', 'nem egyezik')):
            assert mi in t, mi
            _ir(g, M.SZAKASZOK, t.replace(mi, mire, 1).split('\n')[:-1])
            kod, ki = cli(g, 'visszajatszas', ut)
            var(kod, ki, 1)
            assert uzenet in ki, (mi, mire, ki)
        # a visszavonás kiírása után az oszlop megvan, és a visszajátszás tiszta
        _ir(g, M.SZAKASZOK, t.split('\n')[:-1])
        azon = next(s['azon'] for s in B.Naplo.olvas(ut).sorok if s['fajta'] == 'csere')
        var(*cli(g, 'visszavon', ut, azon, '--indok', 'teszt', '--ir'))
        x = olvas(g, M.SZAKASZOK).decode('utf-8').split('\n')[2:-1]
        assert [y.split('\t')[-1] for y in x] == ['folytatas', '', 'utalas', 'zarojel'], x
        var(*cli(g, 'visszajatszas', ut))
    for kw in (dict(nev='masik'), dict(nev='folytatas', elore=True), dict(nev='Folytatas')):      # ismeretlen vagy nem utolsó oszlop
        with _at_repo() as (g, ut):
            _jeloszlop(g, **kw)
            var(*cli(g, 'visszajatszas', ut), 1)
    with _at_repo() as (g, ut):                                 # az oszlop cserével nem írható
        _jeloszlop(g, ('', 'utalas', ''))
        r = cs('utalas', 'zarojel', tabla=M.SZAKASZOK, k=EN_K % 2, mezo='folytatas')
        kod, ki = beolvaszt(g, [r])
        assert kod == 2 and 'cserével nem írható' in ki, (kod, ki)


def test_jeloszlop_az_alapban_is():
    """Ha a lánc alapja már hordozza az oszlopot, a jel későbbi változása sem töri el a visszajátszást, a szemét igen."""
    with ideiglenes_repo() as g:
        _ir(g, M.SZAKASZOK, ['# a', '# b', _sor('strong', 'sorszam', 'jel', 'szoveg', 'folytatas'), _sor('H0001', '1', '', 'alpha', ''),
                             _sor('H0001', '2', '', 'beta', 'utalas')])
        commit(g)
        vart = B.Tablak(g, B.git_olvaso(g, _git(g, 'rev-parse', 'HEAD')))
        t = olvas(g, M.SZAKASZOK).decode('utf-8')
        for uj, jo in ((t, True), (t.replace('utalas', 'zarojel'), True), (t.replace('\tutalas', '\t'), True), (t.replace('beta', 'BETA'), False),
                       (t.replace('utalas', 'x'), False), (t.replace('\tfolytatas', '').replace('alpha\t', 'alpha').replace('\tutalas', ''), False)):
            _ir(g, M.SZAKASZOK, uj.split('\n')[:-1])
            try:
                B.egyezik_vagy_hiba(vart, B.Tablak(g), {M.SZAKASZOK})
                assert jo, uj
            except B.Hiba:
                assert not jo, uj


def test_k1_az_utomeres_resze():
    """A K1 kapu az `utomeres` kötelező része: bizonyíték nélküli jel és jelöletlen hamis határ is bukás."""
    with _at_repo() as (g, ut):
        _jeloszlop(g)
        _at_mer(g, 0)
        _jeloszlop_ertek(g, 2, 'utalas')
        _at_mer(g, 1, 'K1 kapu (`folytatas`): 1 hiba', 'bizonyítéka ma nincs meg')
        _jeloszlop_ertek(g, 2, '')
        _at_mer(g, 0)
    regi, EN_SZ[2] = EN_SZ[2], EN_SZ[2] + ' (see'
    regi3, EN_SZ[3] = EN_SZ[3], '4); ' + EN_SZ[3]
    try:
        with _at_repo() as (g, ut):                            # jelöletlen hamis határ, oszloppal és anélkül is
            t = olvas(g, M.SZAKASZOK).decode('utf-8').split('\n')[:-1]
            _ir(g, M.SZAKASZOK, [t[0], t[1], t[2] + '\tjelolo'] + [x + '\tbekezdes' for x in t[3:]])
            hibak = B.folytatas_hibak(g, {M.SZAKASZOK})
            assert len(hibak) == 1 and 'jelöletlen hamis szakaszhatár (zarojel)' in hibak[0], hibak
    finally:
        EN_SZ[2], EN_SZ[3] = regi, regi3


def _jeloszlop_ertek(g, sorszam, ertek):
    x = olvas(g, M.SZAKASZOK).decode('utf-8').split('\n')[:-1]
    i = 2 + sorszam
    x[i] = '\t'.join(x[i].split('\t')[:-1] + [ertek])
    _ir(g, M.SZAKASZOK, x)


POTLOK = (_potlo(M.SZAKASZOK, EN_K % 3, 'belso_fejek', '%d|qal|x' % EN_SZ[3].index('qal'),
                 '%d|qal|x' % (EN_SZ[3].index('qal') + 2), M.METAADAT),
          _potlo(B.FORDITASOK, _hu_k(1), 'megjegyzes', '', 'beolvasztva', M.METAADAT),
          _potlo(B.FORDITASOK, _hu_k(3), 'forras_hash', 'f' * 40, _h('', EN_SZ[3].replace('gamma', 'gammaxx')), M.HASH_POTLAS))
POT_SOROK = JO_SOROK + (_at_sor('gamma', 'gammaxx', 'atiras', 'ATEMELT::atiras', EN_K % 3),)


def test_za5_potlo_sorok():
    """`metaadat` és `forras_hash_potlas`: csak a megnevezett mezőkre, ellenőrzött értékkel, csak a rögzített naplóban."""
    def replay(potlok, vart, resz='', **kw):
        with _at_repo(POT_SOROK, potlok, **kw) as (g, ut):
            kod, ki = cli(g, 'visszajatszas', ut)
            var(kod, ki, vart)
            assert resz in ki, (resz, ki)
    replay(POTLOK, 0)
    replay(POTLOK, 1, 'csak a rögzített átemelt naplóban', rogzit=False)
    replay(POTLOK, 1, 'csak a rögzített átemelt naplóban', rogzit=False, lanc='l1')
    fej, meg, hsh = POTLOK
    for p, resz in ((dict(fej, uj='0|qal|x'), 'nem a jelére mutat'), (dict(fej, uj='16|end|x'), 'csak a pozícióit'),
                    (dict(fej, mezo='jel', regi='', uj='1.'), 'nem írhatja ezt a mezőt'),
                    (dict(meg, regi='x'), 'teljes mai cella'), (dict(meg, uj='  '), 'csak bővíthető'), (dict(meg, indok=''), '`indok`'),
                    (dict(meg, mezo='modell', regi='m', uj='m; x'), 'nem írhatja ezt a mezőt'),
                    (dict(meg, kulcs=kulcs('G0001', 'sz1')), 'nem írhatja ezt a mezőt'),
                    (dict(meg, mezo='forditas_hu', regi='', uj='x'), 'nem írhatja ezt a mezőt'),
                    (dict(meg, vonatkozik='bdb_pr-00001'), '`vonatkozik`'),
                    (dict(hsh, uj='a' * 40), 'a szakasz mai SHA-1-e'), (dict(hsh, regi='e' * 40), 'a szakasz mai SHA-1-e'),
                    (dict(hsh, indok=' '), '`indok`'), (dict(hsh, mezo='modell'), 'csak a BDB-szakasz'),
                    (dict(meg, ok='szarmaztatott'), 'kiváltó nélkül')):
        replay([p], 1, resz)
    with _at_repo(JO_SOROK, [dict(hsh, uj=_h('', EN_SZ[3]))]) as (g, ut):       # a lánc nem írta a szakaszt
        kod, ki = cli(g, 'visszajatszas', ut)
        var(kod, ki, 1)
        assert 'előtte nem írta' in ki, ki
    bovul = _potlo(B.FORDITASOK, _hu_k(1), 'megjegyzes', 'beolvasztva', 'beolvasztva; másodszor', M.METAADAT)
    replay(POTLOK + (bovul,), 0)
    replay(POTLOK + (dict(bovul, uj='mas'),), 1, 'csak bővíthető')
    # a pótolt hash-ű szakasz cseréjének visszavonása: a hash a szakaszé, nem a régi idegen érték
    sorok = JO_SOROK + (_at_sor('%s %s' % (SZO2, SZO1), '%s %s' % (SZO1, SZO2), 'heber_sorrend', 'ATEMELT::szorend', _hu_k(3),
                                B.FORDITASOK, 'forditas_hu'),
                        _at_sor('gamma', 'delta', 'sef_rend', 'ATEMELT::egyeb', EN_K % 3))
    with _at_repo(sorok, [dict(hsh, uj=_h('', EN_SZ[3].replace('gamma', 'delta')))]) as (g, ut):
        azon = next(s['azon'] for s in B.Naplo.olvas(ut).sorok if s['regi'] == 'gamma')
        var(*cli(g, 'visszavon', ut, azon, '--indok', 'teszt', '--ir'))
        assert cella(g, B.FORDITASOK, _hu_k(3), 'forras_hash') == _h('', EN_SZ[3])
        var(*cli(g, 'visszajatszas', ut))


def test_za6_mas_lanc_a_rogzitett_mellett():
    """A rögzített napló idegen láncként: a másik lánc a régi alapjáról mérhető, a saját sorain a mai szigorral."""
    with ideiglenes_repo() as g:
        _at_alap(g)
        var(*beolvaszt(g, [cs('beta', 'BETA')], '--ir'))
        l1 = {rel: olvas(g, rel) for rel in (B.FORDITASOK, 'naplok/BEOLVASZTAS/l1/naplo.tsv')}
        _git(g, 'checkout', '-q', '--', B.FORDITASOK)
        shutil.rmtree(os.path.join(g, 'naplok'))
        ut = _at_naplo(g, POT_SOROK, POTLOK)
        t, i = B.Tablak(g).tabla(B.FORDITASOK), None
        i = t.keres(kulcs('G0001', 'sz1'))
        t.ir(i, 'forditas_hu', t.cella(i, 'forditas_hu').replace('beta', 'BETA'))
        with open(os.path.join(g, *B.FORDITASOK.split('/')), 'wb') as f:
            f.write(t.bajtok())
        l1ut = _ir(g, 'naplok/BEOLVASZTAS/l1/naplo.tsv', l1['naplok/BEOLVASZTAS/l1/naplo.tsv'].decode('utf-8').split('\n')[:-1])
        commit(g)
        for u in (ut, l1ut):
            var(*cli(g, 'visszajatszas', u))
        var(*cli(g, 'visszajatszas', ut, l1ut))
        _at_jegyzek(g, '-', '-')
        var(*cli(g, 'utomeres', l1ut), 1)


def test_za7_ket_alaki_szabaly():
    """`maqqef_rafe`, `seol_atiras`: a régi szabállyal egyeznek, és csak teljes szerkesztést fogadnak el, bájtra."""
    r, m = H['rafe'], H['maqqef']
    t = 'x %s%s %s y Sh®°ôl z' % (SZO1, r, SZO2)
    regi, uj = '%s%s %s y' % (SZO1, r, SZO2), '%s%s%s y' % (SZO1, m, SZO2)
    ok = A.szabaly_szerint
    assert ok('maqqef_rafe', t, 2, regi, uj)
    for p, a, b in ((2, regi, uj + '!'), (2, regi, regi), (3, regi, uj), (2, SZO1 + r, SZO1 + m), (0, 'x', 'z'),
                    (2, regi + ' Sh®°ôl', uj + ' Sheʾôl')):
        assert not ok('maqqef_rafe', t, p, a, b), (p, a, b)
    s = t.index('Sh')
    en, hu = M.SZAKASZOK, M.FORDITASOK
    assert ok('seol_atiras', t, s, 'Sh®°ôl', 'Sheʾôl', en) and ok('seol_atiras', t, s, 'Sh®°ôl z', 'Seól z', hu)
    for uj2, tabla in (('Seól', en), ('Sheʾôl', hu), ('Sheʾôl', None), ('sheʾôl', en), ('Sheʾôl', 'adat/mas.tsv')):
        assert not ok('seol_atiras', t, s, 'Sh®°ôl', uj2, tabla), (uj2, tabla)
    for nev in ('maqqef_rafe', 'seol_atiras'):
        for tabla, mezo, k, vart in ((en, 'szoveg', 'strong=H1', True), (hu, 'forditas_hu', 'szotar=BDB|strong=H1', True),
                                     (hu, 'forditas_hu', 'szotar=Thayer|strong=G1', False), (en, 'jel', 'strong=H1', False),
                                     ('adat/thayer_szakaszok.tsv', 'szoveg', 'strong=G1', False)):
            assert A.hatokorben(nev, dict(tabla=tabla, mezo=mezo, kulcs=k)) == vart, (nev, tabla, mezo, k)
    with ideiglenes_repo() as g:                                # a valódi kapun át, tanú nélkül
        _ir(g, M.SZAKASZOK, [_sor('strong', 'sorszam', 'jel', 'szoveg'), _sor('H0001', '1', '', t)])
        commit(g)
        alap = dict(tabla=M.SZAKASZOK, k=EN_K % 1, mezo='szoveg', proveniencia='manual')
        var(*beolvaszt(g, [cs(regi, uj, tanuk='ALAKI::maqqef_rafe', **alap), cs('Sh®°ôl', 'Sheʾôl', tanuk='ALAKI::seol_atiras', **alap)],
                       '--ir'))
        mer(g, 'l1')
        kod, ki = beolvaszt(g, [cs('Sheʾôl', 'Seól', tanuk='ALAKI::seol_atiras', **alap)], '--ir')
        var(kod, ki, 1)
        assert 'alaki_nem_szabaly' in ki, ki


def test_za9_angol_maradek():
    """`angol_maradek`: csak a zárt tábla helye, bájtra; címben és bibliaidézetben álló angol szó marad; csak a magyar BDB."""
    ok, hu = A.szabaly_szerint, M.FORDITASOK
    for t, regi, uj in (('Qal absolute 1Móz 3:4', 'absolute', 'abszolút használatban'), ('Dr^critical note', 'critical note', 'kritikai jegyzet'),
                        ('a status constructusban stative, x', ' stative', ''), ('5Móz 32:15 (status absolutus)', 'status absolutus', 'abszolút használatban'),
                        ('többes szám absolute mindig névelővel', 'absolute', 'status absolutus')):
        assert ok('angol_maradek', t, t.index(regi), regi, uj, hu), t
        assert not ok('angol_maradek', t, t.index(regi), regi, uj + 'x', hu), t
    for t in ('Phi^St. construct 63', 'Green, Critical Note on Ján 1:43', 'főnév, status absolutus', 'Gerber^Verb. denominative 12', 'absolutely'):
        assert A.szerkesztesek('angol_maradek', t, hu) == [], t
    for tabla, mezo, k, vart in ((hu, 'forditas_hu', 'szotar=BDB|strong=H1', True), (hu, 'forditas_hu', 'szotar=Thayer|strong=G1', False),
                                 (M.SZAKASZOK, 'szoveg', 'strong=H1', False)):
        assert A.hatokorben('angol_maradek', dict(tabla=tabla, mezo=mezo, kulcs=k)) == vart, (tabla, k)


def test_zaa_zart_hely():
    """`zart_hely` (DT-F241dpz): csak a hét jóváhagyott hely környezetében lép; ugyanaz a szó máshol marad."""
    for t, vart in (('approximately 3 4-Janmiles north of east from Lydda', 'approximately 3 1/4 miles north of east from Lydda'),
                    ('körülbelül 3 4-Janmérföldre Lyddától', 'körülbelül 3 1/4 mérföldre Lyddától'),
                    ('modern Ammâ132-Janmiles northeast from Heshbon', 'modern ʿAmmân, 13 1/2 miles northeast from Heshbon'),
                    ('a mai Ammâ132-Janmiles északkeletre Hesbontól', 'a mai ʿAmmân, 13 1/2 mérföldre északkeletre Hesbontól'),
                    ('2Kin 6:25 4-Jankab; on', '2Kin 6:25 1/4 kab; on'), ('Bo^Hieroz. Participle 2, 81 ff.', 'Bo^Hieroz. Pt. 2, 81 ff.'),
                    ('RA^1867, plural 7, Dr^Sm', 'RA^1867, Pl. 7, Dr^Sm'),
                    ('Jastr^Rel. Babylonian passive különösen 202 k.', 'Jastr^Rel. Bab. passim különösen 202 k.'),
                    ('Descriptive Atlas of Cesn. Collective^l, többes szám lxvi.', 'Descriptive Atlas of Cesn. Coll.^l, Pl. lxvi.')):
        (s, e, uj), = A.szerkesztesek('zart_hely', t, M.SZAKASZOK)
        assert t[:s] + uj + t[e:] == vart, t
        assert A.szabaly_szerint('zart_hely', t, s, t[s:e], uj, M.FORDITASOK) and not A.szabaly_szerint('zart_hely', t, s, t[s:e], uj + 'x', M.FORDITASOK), t
    for t in ('Qal Participle 2, 81', 'plural 7, Dr^Sm', 'Babylonian passive', 'Jer 3 4-Janmiles', 'Collective^l, plural', 'RA^1868, plural 7, Dr^Sm'):
        assert A.szerkesztesek('zart_hely', t, M.SZAKASZOK) == [], t
    assert not A.hatokorben('zart_hely', dict(tabla=M.FORDITASOK, mezo='forditas_hu', kulcs='szotar=Thayer|strong=G1'))


def test_zab_zart_hely_hu():
    """`zart_hely_hu` (DT-F241dqa): csak a jóváhagyott helyek környezetében lép, és csak a magyar BDB-ben."""
    for t, vart in (('(vö. arab l. ), mindig ', '(vö. arab V.), mindig '),
                    ('alakra vö. arab ragozás, l. infinitivus Sta^§ 267)', 'alakra vö. arab V. ragozás infinitivus Sta^§ 267)'),
                    ('κατοικοῦντα ἔ Αἰγύπτῳ', 'κατοικοῦντα ἐν Αἰγύπτῳ'),
                    ('ix. 14, 1 Ζωαν; ᵑ9 Sua', 'ix. 14, 1 Σωαν; ᵑ9 Sua'),
                    ('(head-tires AV:m RV), olv. מַרְאשֵׁיכֶם, 13:8 (head-tiresAV:m RV), olv. מֵרָאשֵׁיכֶם a fejetekről', '(head-tires AV:m RV), olv. מֵרָאשֵׁיכֶם a fejetekről'),
                    ('-lel, שָׁת,, 1Móz 41:33', '-lel, שָׁת, 1Móz 41:33'),
                    ('שַׂר-lel, פָּקִיד,, stb., 1Móz 41:34', 'שַׂר-lel, פָּקִיד, stb., 1Móz 41:34')):
        (s, e, uj), = A.szerkesztesek('zart_hely_hu', t, M.FORDITASOK)
        assert t[:s] + uj + t[e:] == vart, t
        assert A.szabaly_szerint('zart_hely_hu', t, s, t[s:e], uj, M.FORDITASOK) and not A.szabaly_szerint('zart_hely_hu', t, s, t[s:e], uj + 'x', M.FORDITASOK), t
    for t in ('arab l. ), mindig ', '(vö. arab l. ), olykor ', 'arab ragozás, l. infinitivus Sta^§ 267)', 'Αἰγύπτῳ ἔ Αἰγύπτῳ', 'Jos^Ant. ix. 15, 1 Ζωαν; ᵑ9 Sua', '(head-tires AV:m RV), olv. מַרְאשֵׁיכֶם a fejetekről', 'מלך,, 1Móz 41:33', 'שָׁת,, 1Móz 41:33', 'פָּקִיד,, stb., 1Móz 41:35'):
        assert A.szerkesztesek('zart_hely_hu', t, M.FORDITASOK) == [], t
    hu = dict(tabla=M.FORDITASOK, mezo='forditas_hu', kulcs='szotar=BDB|strong=H5953')
    assert A.hatokorben('zart_hely_hu', hu)
    for valt in (dict(kulcs='szotar=Thayer|strong=G1'), dict(tabla=M.SZAKASZOK, mezo='szoveg', kulcs='strong=H5953|sorszam=7')):
        assert not A.hatokorben('zart_hely_hu', dict(hu, **valt)), valt


def test_za8_maqqef_rafe_rogzitett_minta():
    """A szabály szerkesztései együtt a régi `maqqef_javit` rögzített kimenetét adják."""
    minta = _bdb_minta('maqqef_rafe')
    for r in minta:
        assert _alkalmaz('maqqef_rafe', r['bemenet']) == r['vart'], ascii(r)
    assert len(minta) == 500 and sum(r['bemenet'] != r['vart'] for r in minta) == 264


def test_za9_tiltolista():
    """A tiltólistán álló, élő csere bukik: megtartott osztállyal, új azonosítóval, más környezettel, több sorra bontva is;
    a visszavont és a máshol álló nem."""
    rend = ('%s %s' % (SZO2, SZO1), '%s %s' % (SZO1, SZO2), EN_K % 1)
    with _at_repo(tilto=[rend]) as (g, ut):                     # megtartott osztály, önmagában átmenne
        ki = _at_mer(g, 1, 'tiltólistás csere él: bdb_pr-00001', 'tiltólista-kapu: 1 hiba', '„%s” → „%s”' % rend[:2], 'teszt-ok')
        assert 'tanúkapun bukott: 0' in ki and 'HIBA: 1' in ki, ki
        commit(g)
        var(*cli(g, 'visszavon', ut, 'bdb_pr-00001', '--indok', 'tiltott', '--ir'))
        _at_mer(g, 0, 'visszavont: 1')                          # visszavonva rendben
        commit(g)
        # újra beadva, új azonosítóval, két tanúval sem írható be
        elotte = pillanat(g)
        r = dict(cs(rend[0], rend[1], tabla=M.SZAKASZOK, k=EN_K % 1, mezo='szoveg'), regi_proba='hibas::1Móz 1:1::gepi')
        for lanc in ('bdb_pr', 'l1'):
            kod, ki = cli(g, 'beolvaszt', csere_fajl(g, [r], oszlopok=B.CSERE_OSZLOPOK + ('regi_proba',)), '--lanc', lanc, '--ir')
            assert kod == 2 and 'tiltólistás csere él' in ki and pillanat(g) == elotte, ki
    # az azonosító és a sorrend nem számít: ugyanaz a csere a napló más sorában
    with _at_repo((JO_SOROK[1], JO_SOROK[2], JO_SOROK[0]), tilto=[rend]) as (g, ut):
        azon = next(s['azon'] for s in B.Naplo.olvas(ut).sorok if s['kulcs'] == EN_K % 1 and s['fajta'] == 'csere')
        assert azon != 'bdb_pr-00001'
        _at_mer(g, 1, 'tiltólistás csere él: %s' % azon)
    # a tiltott sor környezettel; az élő környezettel; a kulcs tagjai más sorrendben
    for t in ((rend[0] + ' end', rend[1] + ' end', EN_K % 1), ('alpha ' + rend[0], 'alpha ' + rend[1], 'sorszam=1|strong=H0001')):
        with _at_repo(tilto=[t]) as (g, ut):
            _at_mer(g, 1, 'tiltólistás csere él: bdb_pr-00001')
    for t in ((rend[0] + ' masik', rend[1] + ' masik', EN_K % 1), rend[:2] + (EN_K % 2,)):
        with _at_repo(tilto=[t]) as (g, ut):                    # nem mérhető listasor: a kapu nem hallgat el
            _at_mer(g, 1, 'nem áll a nyers szövegben')
    def at(regi, uj):
        return _at_sor(regi, uj, 'sef_rend', 'ATEMELT::egyeb', EN_K % 2)
    for sorok, t in (([at('beta %s end' % MEMES, 'beta %s end' % PES)], (MEMES, PES)),              # bővebb élő sor
                     ([at('beta', 'x'), at(MEMES, PES)], ('beta ' + MEMES, 'x ' + PES)),              # két élő sor együtt
                     ([at('Gen Arabic', 'Gen […] Arabic')], ('Gen', 'Gen […]'))):                   # beszúrás
        with _at_repo(sorok, tilto=[t + (EN_K % 2,)]) as (g, ut):
            ki = _at_mer(g, 1, 'tiltólistás csere él: bdb_pr-00001')
            assert ki.count('tiltólistás csere él') == 1, ki
    # ha a napló nem játszható vissza, a tiltott sor akkor is név szerint áll a hibák között
    with _at_repo(tilto=[rend]) as (g, ut):
        _ir(g, M.SZAKASZOK, olvas(g, M.SZAKASZOK).decode('utf-8').replace('alpha', 'ALPHA').split('\n')[:-1])
        _at_mer(g, 1, 'visszajátszás:', 'tiltólistás csere él: bdb_pr-00001')


def test_za10_tiltolista_lenyomat():
    """Hiányzó, üres, csonkított, átírt vagy rögzítetlen tiltólista: bukás, más lánc mérésénél is; a rossz kulcsú sor is."""
    ket = NEM_ELO + (('beta', 'BETA', EN_K % 2),)
    with _at_repo(tilto=ket) as (g, ut):
        _at_mer(g, 0)
        eredeti = olvas(g, M.TILTO).decode('utf-8').split('\n')[:-1]
        db_sha = B.lenyomat(g, ut)[:2]
        for sorok, resz in ((eredeti[:-1], 'lenyomat-eltérés'), (eredeti[:-2], 'üres'), ([], 'a fejléc nem'),
                            (eredeti[:1], 'a fejléc nem'), (eredeti + [eredeti[-1]], 'lenyomat-eltérés'),
                            ([x.replace('BETA', 'gamma') for x in eredeti], 'lenyomat-eltérés')):
            _ir(g, M.TILTO, sorok)
            _at_mer(g, 1, 'tiltólista: ', resz, 'tanúkapun bukott: 0')
        os.remove(os.path.join(g, *M.TILTO.split('/')))
        _at_mer(g, 1, 'tiltólista: nincs meg')
        try:
            B.lenyomat(g, ut)
            raise AssertionError('tiltólista nélkül rögzíthető')
        except B.Hiba:
            pass
        with open(os.path.join(g, *M.TILTO.split('/')), 'w', encoding='utf-8', newline='\r\n') as f:
            f.write('\n'.join(eredeti) + '\n')                  # CRLF-es munkafa: ugyanaz a lista
        _at_mer(g, 0)
        _at_jegyzek(g, *db_sha, tilto=('-', '-'))
        _at_mer(g, 1, 'a tiltólista lenyomata nincs kitöltve')
        _ir(g, M.TILTO, eredeti[:-2])                           # az üresre csonkított lista új lenyomattal sem fogadható el
        _at_jegyzek(g, *db_sha)
        _at_mer(g, 1, 'tiltólista: üres')
    for t, resz in ((('a', 'b', EN_K % 7), 'tiltólista: '), (('a', 'a', EN_K % 1), 'üres vagy változatlan')):
        with _at_repo(tilto=[t]) as (g, ut):
            _at_mer(g, 1, resz)
    with ideiglenes_repo() as g:                                # `bdb_pr` napló nélkül nem kell tiltólista
        assert B.tiltolista(g) == ([], None)


def test_za11_tiltolista_netto_valtozas():
    """A tiltólista a nyers és a végső szöveg nettó eltérésére szól: átírt szomszéd, láncolt csere, más pontozás, másik lánc és
    áthelyezett „[…]” jel sem kerüli meg; a cella más helyén álló, környezettel elválasztott csere nem találat."""
    def at(regi, uj, ok='sef_rend', tanuk='ATEMELT::egyeb'):
        return _at_sor(regi, uj, ok, tanuk, EN_K % 2)
    jel = lambda regi, uj: at(regi, uj, 'hivatkozas', 'ATEMELT::kiesesjel')         # noqa: E731
    mp, szoveg = (MEMES, PES), EN_SZ[2]                         # „beta <mem> end 5:6 Gen Arabic, x”
    el = 'tiltólistás csere él: bdb_pr-0000'
    for sorok, t, vart in (
            ([at(*mp), jel('end', 'end […]')], (MEMES + ' end', MEMES + ' end […]'), 1),            # átírt szomszéd
            ([at(*mp), jel('end', 'end […]')], (MEMES + ' end', PES + ' end'), 1),
            ([at(MEMES, SZO1), at(SZO1, PES)], mp, 1),                                              # láncolt csere
            ([at('end', 'x'), at(MEMES + ' x', PES + ' x')], (MEMES + ' end', PES + ' end'), 1),
            ([at(MEMES, PES[0] + '\u05b8' + PES[1:])], mp, 1),                                      # más pontozással
            ([at('Gen Arabic', 'Arabic x')], ('Gen', 'Arabic'), 1),                                 # eltolódás balra, jobbra
            ([at('Gen Arabic', 'x Gen')], ('Arabic', 'Gen'), 1),
            ([at('Gen Arabic', 'Arabic Gen')], ('Gen', 'Arabic'), 0),                               # szórendcsere
            ([at(MEMES, SZO1), at(SZO1, SZO2)], mp, 0),                                             # harmadik alak
            ([jel('Arabic', 'Arabic […]')], ('Arabic', 'Arabic […]'), 1),
            ([jel(',', '[…],')], ('Arabic', 'Arabic […]'), 1),                                      # „Arabic[…],”
            ([jel('Arabic', '[…] Arabic')], ('Arabic', 'Arabic […]'), 1),                           # a szó másik oldalán
            ([jel(', x', ', […] x')], ('Arabic', 'Arabic […]'), 1),                                 # az írásjel másik oldalán
            ([jel('beta', 'beta […]')], ('Arabic', 'Arabic […]'), 0),
            ([jel('Gen Arabic', 'Gen […] Arabic')], ('beta', 'beta […]'), 0)):
        with _at_repo(sorok, tilto=[t + (EN_K % 2,)]) as (g, _ut):
            ki = cli(g, 'utomeres', os.path.join(g, *M.NAPLO.split('/')))[1]
            assert ki.count(el) == vart, (sorok, t, vart, ki)
    for t, vart in ((('x Arabic', 'x Arabic […]'), []), (('Gen Arabic', 'Gen Arabic […]'), [8])):  # a környezet a nyers helyet jelöli
        nyers = szoveg + ' Arabic'
        assert M.tilto_el(dict(regi=t[0], uj=t[1]), nyers, nyers.replace('Gen Arabic', 'Gen Arabic […]')) == vart, (t, vart)
    # másik lánc végzi el a tiltott csere második felét
    with _at_repo([at(MEMES, SZO1)], tilto=[mp + (EN_K % 2,)]) as (g, _ut):
        assert 'tiltólistás' not in _at_mer(g, 1, 'héber szó')
        commit(g)
        r = dict(cs(SZO1, PES, tabla=M.SZAKASZOK, k=EN_K % 2, mezo='szoveg'), regi_proba='hibas::1Móz 1:1::gepi')
        elotte = pillanat(g)
        kod, ki = cli(g, 'beolvaszt', csere_fajl(g, [r], oszlopok=B.CSERE_OSZLOPOK + ('regi_proba',)), '--lanc', 'l1', '--ir')
        assert kod == 2 and 'tiltólistás csere él' in ki and pillanat(g) == elotte, ki


def test_za12_csere_szele():
    """A csere a szomszéd írásjegyekkel sem olvaszthat össze szót vagy számot, és kiírandó az írásjel- és pontozásváltozás."""
    def at(regi, uj):
        return _at_sor(regi, uj, 'sef_rend', 'ATEMELT::egyeb', EN_K % 2)
    for s in (at('Gen ', 'Gen'), at('5:6 ', '5:6')):
        with _at_repo([s]) as (g, _ut):
            _at_mer(g, 1, 'bdb_pr-00001: tanúkapu: atemelt_szel', 'tanúkapun bukott: 1')
    for sz, regi, uj, vart in (('Ex 5:6-8 vege', '-', ', ', 1), ('Ex 5:6, 8 vege', ', ', '-', 1), ('Ex 5:6, 8 vege', ',', '-', 1),
                               ('Ex 5:6 - 8 vege', '-', ',', 1), ('Ex 5:6 a vege', ' a', 'a', 1), ('Ex 5:6, 8 vege', ',', ';', 0)):
        with ideiglenes_repo() as g:
            _at_alap(g)
            _ir(g, M.SZAKASZOK, olvas(g, M.SZAKASZOK).decode('utf-8').split('\n')[:-1] + [_sor('H0001', '9', '', sz, '')])
            commit(g)
            _at_naplo(g, [_at_sor(regi, uj, 'sef_rend', 'ATEMELT::egyeb', EN_K % 9)])
            ki = cli(g, 'utomeres', os.path.join(g, *M.NAPLO.split('/')))[1]
            assert ('atemelt_szel' in ki) == bool(vart), (sz, regi, uj, ki)
    assert M.szel_baj('Ex ', '5:6', '5:7', '-8') is None          # a szám cseréje a tartományban: az igazolás dolga
    with _at_repo([at('Arabic,', '(Arabic'), at(MEMES, MEMES[0] + '\u05b8' + MEMES[1:])]) as (g, _ut):
        _at_mer(g, 0, 'írásjel-változást is hordoz (nem hiba, nézendő): 1: bdb_pr-00001',
                'pontozás-változást is hordoz (nem hiba, nézendő): 1: bdb_pr-0000')


def test_za13_belso_fejek_visszavonas_utan():
    """A `belso_fejek` a VÉGSŐ szövegre méretik; a visszavonás a pozíciót saját, géppel újraszámolt sorral viszi vissza."""
    fej, hol = POTLOK[0], (M.SZAKASZOK, EN_K % 3, 'belso_fejek')
    with _at_repo(POT_SOROK, POTLOK) as (g, ut):
        azon = next(s['azon'] for s in B.Naplo.olvas(ut).sorok if s['regi'] == 'gamma')
        var(*cli(g, 'visszavon', ut, azon, '--indok', 'teszt', '--ir'))
        assert cella(g, *hol) == fej['regi'], cella(g, *hol)
        _at_mer(g, 0, 'visszavont: 1')
        jo, tabla = B.fajl_bajtok(ut).decode('utf-8'), olvas(g, M.SZAKASZOK).decode('utf-8')
        sor = jo.rstrip('\n').split('\n')[-1]
        assert sor.split('\t')[9] == M.FEJ_KOVETES, sor

        def ir(naplo, mezo):
            _ir(g, 'naplok/BEOLVASZTAS/bdb_pr/naplo.tsv', naplo.rstrip('\n').split('\n'))
            _ir(g, M.SZAKASZOK, tabla.replace(fej['regi'], mezo).rstrip('\n').split('\n'))
        ir(jo.replace(sor + '\n', ''), fej['uj'])               # a követő sor nélkül a mező rossz helyre mutat
        _at_mer(g, 1, 'belso_fejek: strong=H0001|sorszam=3', 'nem a jelére mutat')
        ir(jo.replace(sor, sor.replace(fej['regi'], '0|qal|x')), '0|qal|x')
        _at_mer(g, 1, 'nem a gép számolta')
        ir(jo, fej['regi'])
        _at_mer(g, 0)
    assert M.fej_kovetes('3|b|x;8|c|y', 'a  b    cc', 1, '', ' ') is None                     # a kiindulás sem volt jó
    assert M.fej_kovetes('2|b|x;4|c|y', 'aXXX b c', 1, ' ', 'XXX ') == '5|b|x;7|c|y'


# ---------------------------------------------------------------------------
# Az engedélylista (F241-KI23.9): név szerint engedett törlések
# ---------------------------------------------------------------------------
SEF_EN = ('see also here', 'Psalm \u03c8 34:1 and Isa 5:6', 'see \u062f\u0645 also', 'see […] also',
          '2 Ch 14:7; 17:17; 23:9; 26:14; 32:5', '\u03c8 19:5; 77:19 = 97:4, 90:2; 96:13', '2 Ch 14:7\u00d72, 17:17',
          '2 Ch 14:7 and 17:17', '2 Ch 14:7 (17:17)', '2 Ch 14:7; \u05d0; 17:17', '2 Ch 14:7; Isa 1:1; 17:17',
          'Psa 96:13 and Psa 107:12; Josh 8:33; Hos 5:1; Ezra 9:1; 2Chr 5:13; Cant 4:6; Joel 4:2; Joel 3:1; Psa 96:99')
# (Károli- = TAHOT-hely, MT-szám; üres: azonos)
VERSEK = (('Zsolt 96:13', ''), ('Zsolt 107:12', ''), ('Józs 8:33', ''), ('Hós 5:1', ''), ('Ezsd 9:1', ''), ('2Krón 5:13', ''),
          ('Én 4:6', ''), ('Jóel 3:2', '4:2'), ('Jóel 3:1', '4:1'), ('Jóel 2:28', '3:1'), ('Ézs 96:13', ''))


def _e(regi, uj, fajta, biz, k=EN_K % 9, elof=1, cella=None, tabla=M.SZAKASZOK, mezo='szoveg', hely=None):
    return dict(tabla=tabla, kulcs=k, mezo=mezo, cella_hash=cella, elofordulas=str(elof), regi=regi, uj=uj, fajta=fajta,
                bizonyitek=biz, naplo_azon='bdb_pr-00001', hely_ellenorzes=hely)


def _engedely_ir(g, cellak, lista, fejlec='# Engedélylista'):
    sorok = [dict(e, cella_hash=e['cella_hash'] or B.cella_hash(cellak[e['kulcs']]),           # None: a fajta rendes alakja
                  hely_ellenorzes=e['hely_ellenorzes'] if e['hely_ellenorzes'] is not None else
                  'igazolt: teszt' if e['fajta'] in M.HELYET_IGAZOLO else '-') for e in lista]
    return _ir(g, M.ENGEDELY, [fejlec, _sor(*M.ENGEDELY_OSZLOPOK)]
               + [_sor(*[e[o] for o in M.ENGEDELY_OSZLOPOK]) for e in sorok])


@contextlib.contextmanager
def _eng_repo(cella, sorok, lista, strong='H0001', fejlec='# Engedélylista', magyar=False, sorszam='9', entry='H1',
              versben=(), versek=()):
    "Tesztrepó a 9. szakaszban `cella` nyers szöveggel, a `sorok` naplójával és a `lista` engedélyeivel."
    k = 'strong=%s|sorszam=%s' % (strong, sorszam)
    hely = dict(kulcs=k)
    if magyar:
        hely = dict(kulcs='szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=sz%s|mezo=forditas_hu' % (strong, entry, sorszam),
                    tabla=B.FORDITASOK, mezo='forditas_hu')
        k = hely['kulcs']
    sorok = [dict(r, **hely) for r in sorok]
    lista = None if lista is None else [dict(e, **hely) for e in lista]
    with ideiglenes_repo() as g:
        _at_alap(g)
        t = olvas(g, M.SZAKASZOK).decode('utf-8').split('\n')[:-1]
        _ir(g, M.SZAKASZOK, t + [_sor(strong, sorszam, '', 'angol' if magyar else cella, '')])
        if magyar:
            f = olvas(g, B.FORDITASOK).decode('utf-8').split('\n')[:-1]
            _ir(g, B.FORDITASOK, f + [_ford('BDB', strong, entry, 'sz' + sorszam, _h('', 'angol'), cella)])
        _ir(g, 'sefaria/a.json', [json.dumps([{'parent_lexicon': 'BDB Dictionary', 'headword': 'x', 'content': {'senses': [
            {'definition': x} for x in SEF_EN]}}], ensure_ascii=False)])
        t = olvas(g, 'konkordancia/TAHOT_kivonat.tsv').decode('utf-8').rstrip('\n').split('\n')
        _ir(g, 'konkordancia/TAHOT_kivonat.tsv', t + [_sor(*[v, 'H7225', BRESIT] + ['x'] * (len(t[0].split('\t')) - 3))
                                                      for v, _mt in VERSEK]
            + [_sor(*[v, st, BRESIT] + ['x'] * (len(t[0].split('\t')) - 3)) for v, st in versben])
        _ir(g, M.VERSTABLA, [_sor('igehely_karoli', 'igehely_kjv', 'igehely_mt')]
            + [_sor(v, '', mt) for v, mt in VERSEK + tuple((v, '') for v in versek)])
        commit(g)
        ut = _at_naplo(g, sorok)
        if lista is not None:
            _engedely_ir(g, {k: cella}, lista, fejlec)
            _at_jegyzek(g, *B.lenyomat(g, ut)[:2])
        yield g, ut


def _eng(cella, sorok, lista, vart, *reszek, **kw):
    with _eng_repo(cella, sorok, lista, **kw) as (g, _ut):
        return _at_mer(g, vart, *reszek)


BUKIK = 'bdb_pr-00001: tanúkapu: atemelt_igazolas'
HASZNALATLAN = 'engedélylista: használatlan sor'


def _fajta_esetek():
    "{fajta: (cella, naplósor, listasor, strong)}: fajtánként egy átmenő eset."
    sef = SEF + 'see also here'
    return {
        'jel_folyamatos': ('delta see […] also here end', _at_sor('see […] also', 'see also', 'sef_rend', 'ATEMELT::egyeb'),
                           _e('see […] also', 'see also', 'jel_folyamatos', sef), 'H0001'),
        'jel_hamis': ('zeta see […] also end', _at_sor('see […] also', 'see also', 'sef_rend', 'ATEMELT::egyeb'),
                      _e('see […] also', 'see also', 'jel_hamis', M.HAMIS_BIZONYITEK), 'H2498'),
        'kettozott_konyv': ('eta Neh Neh 1:2 end', _at_sor('Neh Neh 1:2', 'Neh 1:2', 'hivatkozas', 'ATEMELT::hivatkozas'),
                            _e('Neh Neh 1:2', 'Neh 1:2', 'kettozott_konyv', M.ISMETLES), 'H0001'),
        'ket_konyv': ('theta Psalm Gen 34:1 end',
                      _at_sor('Psalm Gen 34:1', 'Psalm 34:1', 'hivatkozas', 'ATEMELT::hivatkozas'),
                      _e('Psalm Gen 34:1', 'Psalm 34:1', 'ket_konyv', SEF + 'Psalm \u03c8 34:1'), 'H0001'),
        'konyvcsere': _kcs(*KCS_JOK[0]) + ('H0001',)}


def test_zb1_fajtak():
    "Fajtánként: listával átmegy; lista nélkül, más cella_hash-sel, lista-lenyomattal vagy előfordulással elbukik."
    for fajta, (cella, sor, e, strong) in _fajta_esetek().items():
        _eng(cella, [sor], [e], 0, 'tanúkapun bukott: 0', strong=strong)
        ki = _eng(cella, [sor], None, 1, BUKIK, strong=strong)
        assert 'engedélylista' not in ki, (fajta, ki)
        _eng(cella, [sor], [dict(e, cella_hash='a' * 40)], 1, BUKIK, 'a `cella_hash` nem a nyers celláé', HASZNALATLAN,
             strong=strong)
        _eng(cella, [sor], [dict(e, elofordulas='2')], 1, BUKIK, 'a 2. előfordulás nincs meg', HASZNALATLAN, strong=strong)
        with _eng_repo(cella, [sor], [e], strong=strong) as (g, ut):
            db, sha = B.lenyomat(g, ut)[:2]
            jo = B.lenyomat(g, ut)[4:]
            for hibas, resz in (((jo[0], 'a' * 40), 'lenyomat-eltérés'), ((jo[0] + 1, jo[1]), 'lenyomat-eltérés'),
                                (('-', '-'), 'nincs kitöltve a jegyzékben')):
                _at_jegyzek(g, db, sha, engedely=hibas)
                _at_mer(g, 1, BUKIK, 'engedélylista: ', resz)
            _at_jegyzek(g, db, sha)
            _at_mer(g, 0)
            b = olvas(g, M.ENGEDELY)                            # a rögzítés utáni átírás
            with open(os.path.join(g, *M.ENGEDELY.split('/')), 'wb') as f:
                f.write(b + b'# megjegyzes\n')
            _at_mer(g, 1, BUKIK, 'lenyomat-eltérés')
            os.remove(os.path.join(g, *M.ENGEDELY.split('/')))
            _at_mer(g, 1, BUKIK, 'engedélylista: nincs meg')


def test_zb2_elofordulas_es_egyeb_valtozas():
    "A törlés csak a megadott előforduláson; a sor egyéb változását a rendes szabály méri."
    cella = 'iota Neh Neh 1:2 y Neh Neh 1:2 z'
    sor = _at_sor('y Neh Neh 1:2', 'y Neh 1:2', 'hivatkozas', 'ATEMELT::hivatkozas')
    e = _e('Neh Neh 1:2', 'Neh 1:2', 'kettozott_konyv', M.ISMETLES, elof=2)
    _eng(cella, [sor], [e], 0)
    _eng(cella, [sor], [dict(e, elofordulas='1')], 1, BUKIK, 'nem ezen az előforduláson', HASZNALATLAN)
    cella = 'kappa Neh Neh 1:2 and 5:6 %s %s end' % (SZO2, SZO1)
    e = _e('Neh Neh 1:2', 'Neh 1:2', 'kettozott_konyv', M.ISMETLES)
    rossz = _at_sor('Neh Neh 1:2 and 5:6', 'Neh 1:2 and 5:7', 'hivatkozas', 'ATEMELT::hivatkozas')
    ki = _eng(cella, [rossz], [e], 1, BUKIK, 'szám')
    assert HASZNALATLAN not in ki, ki                       # a listasor a sorhoz tartozik, a többi változás bukik
    jo = _at_sor('Neh Neh 1:2 and 5:6 %s %s' % (SZO2, SZO1), 'Neh 1:2 and 5:6 %s %s' % (SZO1, SZO2), 'heber_sorrend',
                 'ATEMELT::szorend')
    _eng(cella, [jo], [e], 0)
    _eng(cella, [jo], None, 1, BUKIK)
    # az ablakon belül (vagy a szélén) más is változik: nem a listasor változása
    for regi, uj in (('Neh Neh 1:2', 'Neh 1:3'), ('Neh Neh 1:2 and', 'Neh 1:2, and')):
        _eng(cella, [_at_sor(regi, uj, 'hivatkozas', 'ATEMELT::hivatkozas')], [e], 1, BUKIK, HASZNALATLAN)
    # a törölt elem máshová írása: a törlés engedett, a beírás igazolatlan
    mas = _at_sor('Neh Neh 1:2 and', 'Neh 1:2 and Neh', 'hivatkozas', 'ATEMELT::hivatkozas')
    _eng(cella, [mas], [e], 1, BUKIK)
    # két listás törlés egy sorban; a lánc korábbi sora eltolja a helyet; a visszavonás után a listasor a sorhoz tartozik
    cella = 'lambda q Neh Neh 1:2 x Ex Exod 3:4 end'
    sorok = [_at_sor('lambda q', 'lambda q […]', 'hivatkozas', 'ATEMELT::kiesesjel'),
             _at_sor('Neh Neh 1:2 x Ex Exod 3:4', 'Neh 1:2 x Exod 3:4', 'hivatkozas', 'ATEMELT::hivatkozas')]
    lista = [e, _e('Ex Exod 3:4', 'Exod 3:4', 'kettozott_konyv', M.ISMETLES)]
    _eng(cella, sorok, lista[:1], 1, 'bdb_pr-00002: tanúkapu: atemelt_igazolas')   # a két törlés egyike nincs a listán
    with _eng_repo(cella, sorok, lista) as (g, ut):
        _at_mer(g, 0, 'tanúkapun bukott: 0')
        azon = next(s['azon'] for s in B.Naplo.olvas(ut).sorok if s['fajta'] == 'csere' and s['regi'].startswith('Neh'))
        var(*cli(g, 'visszavon', ut, azon, '--indok', 'teszt', '--ir'))
        _at_mer(g, 0, 'visszavont: 1')


def test_zb3_onigazolas():
    "A listasor önmagát is igazolja, fajtánként; [BDB: …] idézeten belül nem adható; a használatlan sor hiba."
    esetek = _fajta_esetek()

    def bukik(eset, resz, strong=None, cella=None, sor=None, **e_uj):
        c, s, e, st = esetek[eset]
        _eng(cella or c, [sor or s], [dict(e, **e_uj)], 1, BUKIK, resz, HASZNALATLAN, strong=strong or st)
    bukik('jel_folyamatos', 'az idézet nincs meg', bizonyitek=SEF + 'see also there')
    bukik('jel_folyamatos', '„[…]” jelet hordoz', bizonyitek=SEF + 'see […] also')
    bukik('jel_folyamatos', 'nem latin és nem héber', bizonyitek=SEF + 'see \u062f\u0645 also')
    bukik('jel_folyamatos', 'egy `SEFARIA_BDB::', bizonyitek='manual')
    bukik('jel_hamis', '`jel_hamis` csak erre adható', strong='H0001')
    bukik('jel_hamis', 'a `bizonyitek` nem', bizonyitek='manual')
    bukik('kettozott_konyv', 'a `bizonyitek` nem', bizonyitek='manual')
    bukik('ket_konyv', 'a megmaradó könyvet', uj='Gen 34:1',
          sor=_at_sor('Psalm Gen 34:1', 'Gen 34:1', 'hivatkozas', 'ATEMELT::hivatkozas'))
    bukik('ket_konyv', 'a megmaradó könyvet', bizonyitek=SEF + 'Isa 5:6')
    bukik('ket_konyv', 'a két könyvnév nem ugyanaz', fajta='kettozott_konyv', bizonyitek=M.ISMETLES)
    bukik('kettozott_konyv', '(ez `kettozott_konyv`)', fajta='ket_konyv', bizonyitek=SEF + 'see also here')
    bukik('jel_folyamatos', 'nem pontosan egy könyvnév', fajta='kettozott_konyv', bizonyitek=M.ISMETLES)
    bukik('kettozott_konyv', 'nem csak „[…]” jelben', fajta='jel_folyamatos')
    bukik('jel_folyamatos', '[BDB: …] idézeten belül', cella='delta [BDB: a […] see […] also] end')
    # a [BDB: …] idézet után álló hely rendben
    c, s, e, _st = esetek['jel_folyamatos']
    _eng('delta [BDB: a […] b] see […] also here end', [s], [e], 0)
    # a TAHOT-hely maga a vers: a megmaradó könyv és szám; más vers nem igazol
    cella = 'mu Exod Gen 1:1 end'
    sor = _at_sor('Exod Gen 1:1', 'Gen 1:1', 'hivatkozas', 'ATEMELT::hivatkozas')
    tahot = 'TAHOT::1Móz 1:1::igazol::' + BRESIT
    _eng(cella, [sor], [_e('Exod Gen 1:1', 'Gen 1:1', 'ket_konyv', tahot)], 0)
    _eng(cella, [_at_sor('Exod Gen 1:1', 'Exod 1:1', 'hivatkozas', 'ATEMELT::hivatkozas')],
         [_e('Exod Gen 1:1', 'Exod 1:1', 'ket_konyv', tahot)], 1, BUKIK, 'a megmaradó könyvet')
    # magyar cella, Zsoltár/Zsolt
    sor = _at_sor('Zsoltár Zsolt 1:1', 'Zsolt 1:1', 'hivatkozas', 'ATEMELT::hivatkozas')
    _eng('nu Zsoltár Zsolt 1:1 vege', [sor], [_e('Zsoltár Zsolt 1:1', 'Zsolt 1:1', 'kettozott_konyv', M.ISMETLES)], 0)
    # használatlan listasor átmenő napló mellett is hiba
    c, s, e, _st = esetek['kettozott_konyv']
    _eng(c, [s], [e, dict(e, regi='eta Neh Neh', uj='eta Neh')], 1, HASZNALATLAN, 'tanúkapun bukott: 0')


def test_zb6_hely_ellenorzes():
    "`jel_folyamatos`, `ket_konyv`: „igazolt: …” kötelező; a másik két fajtánál pontosan „-”. Eltérésnél az egész lista hiba."
    for fajta, (cella, sor, e, strong) in _fajta_esetek().items():
        kezi = fajta in M.HELYET_IGAZOLO
        rosszak = ('', '-', 'igazolt: ', 'igazolt:   ', 'igazolt:x', 'nem igazolt') if kezi else ('', 'igazolt: x', '- ')
        _eng(cella, [sor], [dict(e, hely_ellenorzes='igazolt: a fejszó' if kezi else '-')], 0, strong=strong)
        for rossz in rosszak:
            k = 'strong=%s|sorszam=9' % strong
            with _eng_repo(cella, [sor], [e], strong=strong) as (g, ut):
                naplo = B._lf(B.Naplo.olvas(ut).bajtok)
                _engedely_ir(g, {k: cella}, [dict(e, kulcs=k, hely_ellenorzes=rossz)])
                b = B._lf(B.fajl_bajtok(os.path.join(g, *M.ENGEDELY.split('/'))))
                _at_jegyzek(g, len(naplo), hashlib.sha1(naplo).hexdigest(),
                            engedely=(len(b), hashlib.sha1(b).hexdigest()))
                _at_mer(g, 1, BUKIK, 'engedélylista: ', 'hibás alak: a `hely_ellenorzes` oszlop `%s`' % fajta,
                        '„igazolt: <szöveg>”' if kezi else 'pontosan „-”')


def _tah(hely):
    return 'TAHOT::%s::igazol::%s' % (hely, BRESIT)


def _kcs(regi, uj, sef, tah):
    "(cella, naplósor, listasor) egy `konyvcsere` esethez; `sef`: a Sefaria-idézet, `tah`: a TAHOT-hely."
    return ('pi see %s end' % regi, _at_sor(regi, uj, 'hivatkozas', 'ATEMELT::hivatkozas'),
            _e(regi, uj, 'konyvcsere', '%s%s ;; %s' % (SEF, sef, _tah(tah))))


KCS_JOK = (('1Chron 96:13', 'Psa 96:13', 'Psa 96:13', 'Zsolt 96:13'),
           ('Paslm Isa 107:12', 'Psa 107:12', 'Psa 107:12', 'Zsolt 107:12'),
           ('Joel Exodus 8:33', 'Josh 8:33', 'Josh 8:33', 'Józs 8:33'),
           ('(exceptHos Josh 5:1', '(except Hos 5:1', 'Hos 5:1', 'Hós 5:1'),
           ('pluralEzra Dan 9:1', 'plural Ezra 9:1', 'Ezra 9:1', 'Ezsd 9:1'),
           ('1Chron 5:13', '2Chr 5:13', '2Chr 5:13', '2Krón 5:13'),
           ('Songs 2Chr 4:6', 'Songs 4:6', 'Cant 4:6', 'Én 4:6'),
           ('Isa 4:2', 'Joel 4:2', 'Joel 4:2', 'Jóel 3:2'),               # versszámozás: a meglévő tábla szerint
           ('Isa 3:1', 'Joel 3:1', 'Joel 3:1', 'Jóel 2:28'))


def test_zb7_konyvcsere():
    "`konyvcsere`: a jó sor átmegy; lista, bármelyik tanú vagy a célvers híján, más változással elbukik."
    for eset in KCS_JOK:
        cella, sor, e = _kcs(*eset)
        _eng(cella, [sor], [e], 0, 'tanúkapun bukott: 0')
        ki = _eng(cella, [sor], None, 1, BUKIK)
        assert 'engedélylista' not in ki, ki
    cella, sor, e = _kcs(*KCS_JOK[0])
    sef, tah = e['bizonyitek'].split(' ;; ')
    nincs = 'a `konyvcsere` tanúja mindkettő'
    for uj_e, resz in (
            (dict(e, bizonyitek=sef), nincs), (dict(e, bizonyitek=tah), nincs), (dict(e, bizonyitek=sef + ' ;; ' + sef), nincs),
            (dict(e, cella_hash='a' * 40), 'a `cella_hash` nem a nyers celláé'),
            (dict(e, elofordulas='2'), 'a 2. előfordulás nincs meg'),
            (dict(e, bizonyitek=SEF + 'Josh 8:33 ;; ' + tah), 'nem a beírt könyvet és számot'),
            (dict(e, bizonyitek=sef + ' ;; ' + _tah('Ézs 96:13')), 'a `TAHOT` hely nem a célvers'),
            (dict(e, bizonyitek=sef + ' ;; ' + _tah('Zsolt 107:12')), 'a `TAHOT` hely nem a célvers'),
            (dict(e, bizonyitek=sef + ' ;; TAHOT::Zsolt 96:13::igazol::nincs ilyen'), 'az idézet nincs meg: TAHOT')):
        _eng(cella, [sor], [uj_e], 1, BUKIK, resz, HASZNALATLAN)
    # nem létező célvers
    c, s2, e2 = _kcs('1Chron 96:99', 'Psa 96:99', 'Psa 96:99', 'Zsolt 96:99')
    _eng(c, [s2], [e2], 1, BUKIK, 'az idézet nincs meg: TAHOT Zsolt 96:99', HASZNALATLAN)
    # MT-szám, amely a táblában más Károli-vers: a betű szerinti hely nem célvers
    c, s2, e2 = _kcs('Isa 3:1', 'Joel 3:1', 'Joel 3:1', 'Jóel 3:1')
    _eng(c, [s2], [e2], 1, BUKIK, 'a `TAHOT` hely nem a célvers', HASZNALATLAN)
    alak = 'nem egyetlen könyvnévre cseréli'
    for regi, uj in (('1Chron 96:13', 'Psa 96:14'),                 # más szám
                     ('Isa 1:1; 1Chron 96:13', 'Psa 96:13'),        # eltűnő hivatkozás
                     ('Pslam Isa 107:12', 'Psa 107:12'),            # nem zárt listás torz szó
                     ('see Isa 96:13', 'so Psa 96:13'),             # más szó változása
                     ('Joel Exodus 8:33', 'Joel Josh 8:33'),        # két könyv marad
                     ('exceptHos Josh 5:1', 'Hos 5:1'),             # a tapadt „except” elveszne
                     ('1Chron 96:13', 'Paslm 96:13'),               # torz szó beírása
                     ('1Chron 96:13', 'Psa  96:13')):               # más karakter (szóköz)
        c, s2, e2 = _kcs(regi, uj, 'Psa 96:13', 'Zsolt 96:13')
        _eng(c, [s2], [e2], 1, BUKIK, alak, HASZNALATLAN)
    _eng('rho [BDB: a […] see 1Chron 96:13] end', [sor], [e], 1, BUKIK, '[BDB: …] idézeten belül', HASZNALATLAN)
    # listán kívüli sor: a másik hely listasora nem engedi
    _eng('pi see 1Chron 96:13 and Isa 107:12 end', [_at_sor('Isa 107:12', 'Psa 107:12', 'hivatkozas', 'ATEMELT::hivatkozas')],
         [e], 1, BUKIK, 'nem ezen az előforduláson', HASZNALATLAN)
    # a sor mást is változtat (szórend): a rendes szabály méri; igazolatlan szám bukik
    cella = 'sigma %s %s 1Chron 96:13 and 5:6 end' % (SZO2, SZO1)
    regi = '%s %s 1Chron 96:13 and 5:6' % (SZO2, SZO1)
    _eng(cella, [_at_sor(regi, '%s %s Psa 96:13 and 5:6' % (SZO1, SZO2), 'heber_sorrend', 'ATEMELT::szorend')], [e], 0)
    ki = _eng(cella, [_at_sor(regi, '%s %s Psa 96:13 and 5:7' % (SZO1, SZO2), 'heber_sorrend', 'ATEMELT::szorend')], [e], 1,
              BUKIK, 'szám')
    assert HASZNALATLAN not in ki, ki


EGY_CELLAK = {
    'strong=H3781|sorszam=2':
        '\u05db\u05b7\u05e9\u05b4\u05bc\u05c1\u05d9\u05dc noun [masculine] axe (according to Vrss and context; Late Hebrew id.; \u1d517 Jer 46:22; probably from felling; Aramaic loan-word according to Fr\xe4^74; but word not commonin Aramaic) \u2014 \u05f3\u05d1\u05b0\u05bc\u05db \u05d9\u05b7\u05d4\u05b2\u05dc\u05b9\u05de\u05d5\u05bc\u05df \u05d5\u05b0\u05db\u05b7\u05d9\u05dc\u05b7\u05de\u05bc\u05d5\u05ba\u05ea Paslm Jer 74:6.',
    'strong=H4709|sorszam=2':
        '\u05de\u05b4\u05e6\u05b0\u05de\u05b8\u05bc\u05d4 proper name, of a location (properly outlook-point or +?; with article (exceptHos Josh 5:1)); \u2014',
    'strong=H6981|sorszam=3':
        'Chron Judg 9:19; Judg 26:1; (\u05e7\u05b9\u05e8\u05b5\u05d0);',
    'szotar=BDB|strong=H3781|entry_id=H3781|jelentes_szam=sz2|mezo=forditas_hu':
        '\u05db\u05b7\u05e9\u05b4\u05bc\u05c1\u05d9\u05dc [h\xedmnem\u0171] f\u0151n\xe9v fejsze (Vrss \xe9s a sz\xf6veg\xf6sszef\xfcgg\xe9s szerint; k\xe9s\u0151i h\xe9ber ua.; \u1d517 Jer 46:22; val\xf3sz\xedn\u0171leg a led\xf6nt\xe9sb\u0151l; ar\xe1mi j\xf6vev\xe9nysz\xf3 Fr\xe4^74 szerint, de a sz\xf3 nem gyakori az ar\xe1miban) \u2014 \u05f3\u05d1\u05b0\u05bc\u05db \u05d9\u05b7\u05d4\u05b2\u05dc\u05b9\u05de\u05d5\u05bc\u05df \u05d5\u05b0\u05db\u05b7\u05d9\u05dc\u05b7\u05de\u05bc\u05d5\u05ba\u05ea Paslm Zsolt 74:6.',
}
EGY_VERSEK = ('Zsolt 74:6', '1Krón 9:19', 'Józs 5:1', 'Bír 9:19', 'Jer 74:6')


def _egy(kulcs, regi, uj, hely, versben=None, cella=None, strong=None, **e_uj):
    "(args, kw) egy egytanús listahelyhez: a valódi nyers cella, a saját kulcsán, `TAHOT`-tanúval."
    d = B.kulcs_bont(kulcs)
    magyar = 'szotar' in d
    strong = strong or d['strong']
    e = dict(_e(regi, uj, 'konyvcsere', _tah(hely)), **e_uj)
    return ((cella or EGY_CELLAK[kulcs], [_at_sor(regi, uj, 'hivatkozas', 'ATEMELT::hivatkozas')], [e]),
            dict(strong=strong, magyar=magyar, sorszam=(d.get('sorszam') or d['jelentes_szam'][2:]),
                 entry=d.get('entry_id', 'H1'), versben=((hely, strong),) if versben is None else versben, versek=EGY_VERSEK))


CELVERS = {'Psa 74:6': 'Zsolt 74:6', 'Zsolt 74:6': 'Zsolt 74:6', '(except Hos 5:1': 'Hós 5:1', '1Chr 9:19': '1Krón 9:19'}


def test_zb8_egytanus_helyek():
    "A zárt listás helyen a TAHOT egyedül elég; más helyen, hash-sel, alakkal, Strong híján vagy két jelölt verssel nem."
    assert len(M.EGYTANUS) == 4
    nincs = 'egyedül a `TAHOT` csak a zárt listán'
    for _tabla, kulcs, hash_, regi, uj in sorted(M.EGYTANUS):
        assert B.cella_hash(EGY_CELLAK[kulcs]) == hash_, kulcs
        args, kw = _egy(kulcs, regi, uj, CELVERS[uj])
        _eng(*args, 0, 'tanúkapun bukott: 0', **kw)
    _tabla, kulcs, _hash, regi, uj = next(x for x in sorted(M.EGYTANUS) if 'H6981' in x[1])
    cella = EGY_CELLAK[kulcs]

    def bukik(resz, k=kulcs, r=regi, u=uj, **kw_uj):
        args, kw = _egy(k, r, u, CELVERS.get(u, '1Krón 9:19'), **kw_uj)
        _eng(*args, 1, BUKIK, resz, HASZNALATLAN, **kw)
    bukik(nincs, k='strong=H6981|sorszam=4', cella=cella)               # negyedik hely ugyanilyen indokkal
    bukik(nincs, cella=cella + ' x')                                    # eltérő cella_hash
    bukik(nincs, r=regi + ';', u=uj + ';')                              # más régi/új alak
    bukik(nincs, u='2Chr 9:19')
    bukik('az egytanús helyen a szócikk Strong-száma (H6981) nem áll a célversben', versben=(('1Krón 9:19', 'H7225'),))
    bukik('a nyersben álló másik könyv versében', versben=(('1Krón 9:19', 'H6981'), ('Bír 9:19', 'H6981')))


OROKOLT = 'öröklött könyvnévnél a szócikk Strong-száma (H0001) nem áll a célversben'


def test_zb9_orokolt_konyvnev():
    "Öröklött könyvnév a Sefaria-idézetben: csak számlánc, és a szócikk Strong-száma a célversben; a közvetlen alak változatlan."
    def fut(idezet, regi, uj, tah, vart, *reszek, strong='H0001'):
        c, sor, e = _kcs(regi, uj, idezet, tah)
        _eng(c, [sor], [e], vart, *reszek, versben=((tah, strong),), versek=('2Krón 32:5', '2Krón 17:17', 'Zsolt 96:13'))
    lanc = '2 Ch 14:7; 17:17; 23:9; 26:14; 32:5'
    zsolt = '\u03c8 19:5; 77:19 = 97:4, 90:2; 96:13'
    fut(lanc, 'Isa 32:5', '2Chr 32:5', '2Krón 32:5', 0)
    fut('2 Ch 14:7\u00d72, 17:17', 'Isa 17:17', '2Chr 17:17', '2Krón 17:17', 0)
    fut(zsolt, '1Chron 96:13', 'Psa 96:13', 'Zsolt 96:13', 0)
    fut(lanc, 'Isa 32:5', '2Chr 32:5', '2Krón 32:5', 1, BUKIK, OROKOLT, HASZNALATLAN, strong='H0002')
    for rossz in ('2 Ch 14:7 and 17:17', '2 Ch 14:7 (17:17)', '2 Ch 14:7; \u05d0; 17:17', '2 Ch 14:7; Isa 1:1; 17:17'):
        fut(rossz, 'Isa 17:17', '2Chr 17:17', '2Krón 17:17', 1, BUKIK, 'nem a beírt könyvet és számot', HASZNALATLAN)
    fut('2Chr 5:13', 'Isa 5:13', '2Chr 5:13', '2Krón 5:13', 0, strong='H0002')     # közvetlenül: Strong-mérés nélkül


def test_zb5_magyar_cella():
    "A magyar fordítás cellájában ugyanaz a kapu: jel az idézettel és a hamis jel a Strong szerint."
    sor = _at_sor('lásd […] még', 'lásd még', 'sef_rend', 'ATEMELT::egyeb')
    for e, strong in ((_e('lásd […] még', 'lásd még', 'jel_folyamatos', SEF + 'see also here'), 'H0001'),
                      (_e('lásd […] még', 'lásd még', 'jel_hamis', M.HAMIS_BIZONYITEK), 'H7139')):
        _eng('omikron lásd […] még vége', [sor], [e], 0, strong=strong, magyar=True)
        _eng('omikron lásd […] még vége', [sor], None, 1, BUKIK, strong=strong, magyar=True)


def test_zb4_lista_alakja():
    "Ismeretlen fajta, hibás alak, duplikált sor: az egész lista hiba, és egy engedély sem él."
    c, s, e, _st = _fajta_esetek()['kettozott_konyv']
    jo = dict(e, naplo_azon='x')
    for rossz, resz in ((dict(jo, fajta='egyeb', elofordulas='2'), 'ismeretlen fajta'), (dict(jo, elofordulas='0'), 'hibás alak'),
                        (dict(jo, cella_hash='x', elofordulas='2'), 'hibás alak'), (dict(jo, bizonyitek='', elofordulas='2'), 'hibás alak'),
                        (dict(jo, uj='Neh 1:3', elofordulas='2'), 'hibás alak'), (jo, 'duplikált sor')):
        k = 'strong=H0001|sorszam=9'
        with _eng_repo(c, [s], [e]) as (g, ut):
            _engedely_ir(g, {k: c}, [dict(x, kulcs=k) for x in (e, rossz)])
            try:
                B.lenyomat(g, ut)
                raise AssertionError('a hibás lista lenyomata nem adható ki: %s' % resz)
            except B.Hiba as x:
                assert resz in str(x), x
            b = B._lf(B.fajl_bajtok(os.path.join(g, *M.ENGEDELY.split('/'))))
            db = B._lf(B.Naplo.olvas(ut).bajtok)
            _at_jegyzek(g, len(db), hashlib.sha1(db).hexdigest(), engedely=(len(b), hashlib.sha1(b).hexdigest()))
            _at_mer(g, 1, BUKIK, 'engedélylista: ', resz)


# ---------------------------------------------------------------------------
# Az átemelt Thayer-napló (F241-KI23.4)
# ---------------------------------------------------------------------------
TP = M.THAYER_PROFIL
TH_SZ = 'alfa > %s %s beta, ; Fil 1:18 (gamma)) %s %s vege' % (SZO2, SZO1, MEMES, SZO1)
TH_EN = 'first Phi 1:18, ; end'
TH_TILTO = ((B.FORDITASOK, 'forditas_hu', 'Fil 1:18', 'Filem 1:18'), (B.FORDITASOK, 'forditas_hu', MEMES + ' ' + SZO1, SZO1 + ' ' + MEMES))
TH_SAJAT = ' ;; THAYER::G0001::nem_dont::angol szocikk'


def _th_sor(regi, uj, ok, tanuk, tabla=B.FORDITASOK, mezo='forditas_hu', k=None, **tobbi):
    return dict(cs(regi, uj, tanuk=tanuk, tabla=tabla, k=k or kulcs('G0001', 'sz1'), mezo=mezo, regi_proba='-', **tobbi), ok=ok)


def _th_sorok():
    return [_th_sor('>', '', 'arva_jel', 'ATEMELT::arva_jel'),
            _th_sor('%s %s beta' % (SZO2, SZO1), '%s %s beta' % (SZO1, SZO2), 'heber_sorrend', 'ATEMELT::szorend'),
            _th_sor(', ;', ', […];', 'jel', 'ATEMELT::kiesesjel' + TH_SAJAT),
            _th_sor('))', ')', 'b78:zarojel', 'ATEMELT::zarojel'),
            _th_sor(', ;', ', […];', 'jel', 'ATEMELT::kiesesjel' + TH_SAJAT, 'adat/thayer_szakaszok.tsv', 'szoveg', 'strong=G0001|sorszam=1')]


def _th_fajl(g, sorok):
    return csere_fajl(g, sorok, oszlopok=B.CSERE_OSZLOPOK + ('regi_proba',))


def _th_jegyzek(g, *mezok):
    """A jegyzék: a (rögzítetlen) `bdb_pr` sor és a Thayer-sor a megadott lenyomattal."""
    _at_jegyzek(g, '-', '-', tilto=('-', '-'), engedely=('-', '-'),
                tobb=[_sor(TP.lanc, TP.naplo, str(mezok[0]), mezok[1], TP.dontes, TP.tilto, str(mezok[2]), mezok[3], '-', '-', '-')])


# a mesterséges repó héber szórend- és „… szóra” sorai: a zárt vak listára a `_vak_sorok` alatt kerülnek
TH_VAK = tuple(('G0001', 'sz1', r, u) for r, u in (
    ('%s %s beta' % (SZO2, SZO1), '%s %s beta' % (SZO1, SZO2)), (MEMES + ' ' + SZO1, SZO1 + ' ' + MEMES),
    ('%s %s vege' % (MEMES, SZO1), '%s %s vege' % (SZO1, MEMES)),
    ('%s %s' % (SZO1, SZO2), '%s %s' % (SZO2, SZO1)), ('x %s %s 5:6' % (SZO1, SZO2), 'x %s %s 5:6' % (SZO2, SZO1)),
    (SZO1 + ' ' + SZO2 + H['maqqef'], SZO2 + H['maqqef'] + SZO1),
    ('Septuaginta a %s szóra' % SZO1, 'Septuaginta a %s fordítására használja' % SZO1)))


@contextlib.contextmanager
def _vak_sorok():
    regi = T.VAK_ELFOGADOTT
    T.VAK_ELFOGADOTT = regi | {T.vak_lenyomat(*x) for x in TH_VAK}
    try:
        yield
    finally:
        T.VAK_ELFOGADOTT = regi


@contextlib.contextmanager
def _th_repo(tilto=TH_TILTO):
    with _vak_sorok(), ideiglenes_repo() as g:
        _ir(g, B.FORDITASOK, [x.replace(ALFA, TH_SZ).replace(_h('', 'first section'), _h('', TH_EN))
                              for x in olvas(g, B.FORDITASOK).decode('utf-8').split('\n')[:-1]])
        _ir(g, 'adat/thayer_szakaszok.tsv', [x.replace('first section', TH_EN)
                                             for x in olvas(g, 'adat/thayer_szakaszok.tsv').decode('utf-8').split('\n')[:-1]])
        _ir(g, TP.tilto, ['# Tiltólista', _sor(*M.TILTO_OSZLOPOK)] + [_sor(t, kulcs('G0001', 'sz1'), m, r, u, 'ok', 'f') for t, m, r, u in tilto])
        commit(g)
        yield g, naplo_ut(g, TP.lanc)


def _th_terv(g, ut, sorok, vart=0):
    """A tervezett napló lenyomata: (a hat mező, kimenet)."""
    elotte = pillanat(g)
    kod, ki = cli(g, 'lenyomat', ut, '--csere', _th_fajl(g, sorok), '--alap', 'HEAD')
    var(kod, ki, vart)
    assert pillanat(g) == elotte
    m = re.search(r'bajt=(\d+) sha1=(\w+) tilto_bajt=(\d+) tilto_sha1=(\w+) engedely_bajt=- engedely_sha1=-', ki)
    return m and m.groups(), ki


def _th_beir(g, sorok, *args):
    return cli(g, 'beolvaszt', _th_fajl(g, sorok), '--lanc', TP.lanc, '--alap', 'HEAD', '--ir', *args)


def _th_bukik(g, vart, *reszek, f=None):
    """A hívás a várt kóddal bukik, és semmit nem ír."""
    elotte = pillanat(g)
    kod, ki = f()
    var(kod, ki, vart)
    for x in reszek:
        assert x in ki, (x, ki)
    assert pillanat(g) == elotte


def test_zc1_thayer_felvetel():
    """Tervezett lenyomat, jegyzéksor, beírás, utómérés; a rögzítés előtt, más sorokkal és a napló után semmi nem megy be."""
    sorok, most, orak = _th_sorok(), B._most, iter(range(10 ** 6))
    B._most = lambda: 'ora-%d' % next(orak)                     # minden hívás más „perc”: a lenyomat nem függhet tőle
    try:
        _zc1(sorok)
    finally:
        B._most = most


def _zc1(sorok):
    with _th_repo() as (g, ut):
        _th_bukik(g, 1, 'atemelt_nincs_rogzitve', f=lambda: _th_beir(g, sorok))                         # nincs jegyzék
        mezok, ki = _th_terv(g, ut, sorok)
        assert 'csere: 5' in ki, ki
        _th_jegyzek(g, '-', '-', *mezok[2:])
        _th_bukik(g, 1, 'atemelt_nincs_rogzitve', f=lambda: _th_beir(g, sorok))                         # kitöltetlen
        _th_jegyzek(g, *mezok)
        for mas in (sorok[:-1], sorok + [_th_sor('alfa', 'ALFA', 'teszt', JO_TANU)], sorok[1:] + sorok[:1],
                    [dict(sorok[0], indok='más')] + sorok[1:]):
            mas = [dict(r, regi_proba='hibas::1Móz 1:1::nem_keresheto: nem héber szó') if r['tanuk'] == JO_TANU else r for r in mas]
            _th_bukik(g, 2, 'atemelt_nincs_rogzitve', f=lambda m=mas: _th_beir(g, m))
        _th_bukik(g, 1, 'atemelt_osztaly: ismeretlen', f=lambda: cli(                                  # más lánc
            g, 'beolvaszt', _th_fajl(g, sorok[:1]), '--lanc', 'l1', '--ir'))
        _th_bukik(g, 2, 'naplójának helye', f=lambda: _th_beir(g, sorok, '--naplo', os.path.join(g, 'mas.tsv')))
        var(*_th_beir(g, sorok))
        ki = _at_mer(g, 0, 'átemelt (a rögzített thayer napló sora): 5', ut=ut)
        assert B.lenyomat(g, ut) == (int(mezok[0]), mezok[1], int(mezok[2]), mezok[3], '-', '-')
        assert '[…]' in cella(g, 'adat/thayer_szakaszok.tsv', 'strong=G0001|sorszam=1', 'szoveg')
        commit(g)
        for lanc, ok in ((TP.lanc, 'atemelt_uj_csere'), ('l1', 'atemelt_osztaly: ismeretlen')):         # új átemelt sor
            _th_bukik(g, 1, ok, f=lambda x=lanc: cli(g, 'beolvaszt', _th_fajl(
                g, [_th_sor('(gamma)', 'gamma)', 'b78:zarojel', 'ATEMELT::zarojel')]), '--lanc', x, '--ir'))
        _th_bukik(g, 2, 'még meg nem lévő', f=lambda: cli(g, 'lenyomat', ut, '--csere', _th_fajl(g, sorok), '--alap', 'HEAD'))
        _th_jegyzek(g, '-', '-', *mezok[2:])
        _at_mer(g, 1, 'atemelt_nincs_rogzitve', ut=ut)
        _th_jegyzek(g, *mezok)
        var(*cli(g, 'visszavon', ut, 'thayer-00001', '--indok', 'teszt', '--ir'))
        _at_mer(g, 0, 'visszavont: 1', ut=ut)


def test_zc2_thayer_utolag_irt_sor():
    """A rögzített napló utáni, kézzel írt átemelt sor, az átírt sor és az engedélyt kérő fejléc bukik."""
    with _th_repo() as (g, ut):
        mezok, _ki = _th_terv(g, ut, _th_sorok())
        _th_jegyzek(g, *mezok)
        var(*_th_beir(g, _th_sorok()))
        n = B.Naplo.olvas(ut)
        a = B._sajat_visszajatszas(g, n)
        szoveg = a.tablak.tabla(B.FORDITASOK).cella(a.tablak.tabla(B.FORDITASOK).keres(kulcs('G0001', 'sz1')), 'forditas_hu')
        k = len(n.sorok) + 1
        s = dict(_th_sor('%s %s vege' % (MEMES, SZO1), '%s %s vege' % (SZO1, MEMES), 'heber_sorrend', 'ATEMELT::szorend'), lanc=TP.lanc,
                 azon=B.azonosito(TP.lanc, k), fajta='csere', pozicio=str(szoveg.index(MEMES + ' ' + SZO1 + ' vege')), vonatkozik='')
        a.lep(s)
        eredeti, tabla = B.fajl_bajtok(ut), olvas(g, B.FORDITASOK)
        with open(ut, 'wb') as f:
            f.write(n.bovitve([s]).bajtok)
        with open(os.path.join(g, *B.FORDITASOK.split('/')), 'wb') as f:
            f.write(a.tablak.tabla(B.FORDITASOK).bajtok())
        _at_mer(g, 1, '%s: tanúkapu: atemelt_uj_csere' % s['azon'], 'tiltólistás csere él: %s' % s['azon'], ut=ut)
        with open(os.path.join(g, *B.FORDITASOK.split('/')), 'wb') as f:
            f.write(tabla)
        for regi, uj, resz in ((b'\tteszt\tmanual', b'\tmas\tmanual', 'hash-eltérés'), (b'\tteszt\t', b'\tmas\t', 'hash-eltérés')):
            if regi in eredeti:
                with open(ut, 'wb') as f:
                    f.write(eredeti.replace(regi, uj, 1))
                _at_mer(g, 1, resz, ut=ut)
        fejes = eredeti.replace(b' | fogyaszt', b' | fejsor=adat/bdb_szakaszok.tsv | fogyaszt', 1)
        assert fejes != eredeti
        with open(ut, 'wb') as f:
            f.write(fejes)
        try:
            B.lenyomat(g, ut)
            raise AssertionError('engedélyt kérő fejléc rögzíthető')
        except B.Hiba as e:
            assert 'engedélyt nem kérhet' in str(e)


def test_zc3_thayer_tiltolista():
    """A tiltott csere átemelt sorként és két tanúval, a saját és más láncról sem mehet be; a lista épsége kötelező."""
    jo = dict(tanuk=JO_TANU, regi_proba='hibas::1Móz 1:1::nem_keresheto: nem héber szó')
    fil = dict(_th_sor('Fil 1:18', 'Filem 1:18', 'filemon', JO_TANU), **jo)
    rend = _th_sor(MEMES + ' ' + SZO1, SZO1 + ' ' + MEMES, 'heber_sorrend', 'ATEMELT::szorend')
    with _th_repo() as (g, ut):
        for r in (fil, rend, _th_sor('%s %s vege' % (MEMES, SZO1), '%s %s vege' % (SZO1, MEMES), 'heber_sorrend', 'ATEMELT::szorend')):
            _th_terv(g, ut, _th_sorok() + [r], 2)
            assert 'tiltólistás csere él' in _th_terv(g, ut, [r], 2)[1]
        mezok, _ki = _th_terv(g, ut, _th_sorok())
        _th_jegyzek(g, *mezok)
        var(*_th_beir(g, _th_sorok()))
        commit(g)
        for lanc in (TP.lanc, 'l1'):
            _th_bukik(g, 2, 'tiltólistás csere él', f=lambda x=lanc: cli(g, 'beolvaszt', _th_fajl(g, [fil]), '--lanc', x, '--ir'))
        _th_jegyzek(g, mezok[0], mezok[1], '-', '-')
        _at_mer(g, 1, 'a tiltólista lenyomata nincs kitöltve', ut=ut)
        _th_jegyzek(g, *mezok)
        os.remove(os.path.join(g, *TP.tilto.split('/')))
        _at_mer(g, 1, 'tiltólista: nincs meg', ut=ut)
    with _th_repo() as (g, ut):                                 # az első beírás sem mehet a lista rögzítése nélkül
        mezok, _ki = _th_terv(g, ut, _th_sorok())
        _th_jegyzek(g, mezok[0], mezok[1], '-', '-')
        _th_bukik(g, 2, 'a tiltólista lenyomata nincs kitöltve', f=lambda: _th_beir(g, _th_sorok()))


def test_zc7_thayer_tiltott_hely():
    """Az `uj` = „*” sor: a hely bármilyen átírása bukik, más rövidítéssel, harmadik sorrenddel, két tanúval is; a máshol álló nem."""
    jo = dict(tanuk=JO_TANU, regi_proba='hibas::1Móz 1:1::nem_keresheto: nem héber szó')
    harom = '%s %s vege' % (MEMES, SZO1)
    csillag = ((B.FORDITASOK, 'forditas_hu', 'Fil 1:18', '*'), (B.FORDITASOK, 'forditas_hu', harom, '*'))
    with _th_repo(tilto=csillag) as (g, ut):
        mezok, _ki = _th_terv(g, ut, _th_sorok())               # a többi hely írható
        for uj in ('Filem 1:18', 'Filemon 1:18', 'Philem 1:18', 'Phlm 1:18'):
            assert 'tiltólistás csere él' in _th_terv(g, ut, [dict(_th_sor('Fil 1:18', uj, 'filemon', JO_TANU), **jo)], 2)[1]
        assert 'tiltólistás csere él' in _th_terv(g, ut, [_th_sor(MEMES + ' ' + SZO1, SZO1 + ' ' + MEMES, 'heber_sorrend', 'ATEMELT::szorend')], 2)[1]
        _th_jegyzek(g, *mezok)
        var(*_th_beir(g, _th_sorok()))
        _at_mer(g, 0, ut=ut)
        commit(g)
        for lanc in (TP.lanc, 'l1'):
            _th_bukik(g, 2, 'tiltólistás csere él', f=lambda x=lanc: cli(g, 'beolvaszt', _th_fajl(
                g, [dict(_th_sor('Fil 1:18', 'Filemon 1:18', 'filemon', JO_TANU), **jo)]), '--lanc', x, '--ir'))
    t = {'regi': 'a b', 'uj': '*'}                              # a `bdb_pr` listáján a „*” közönséges szöveg
    assert M.tilto_el(t, 'x a b y', 'x b a y') == [] and M.tilto_el(dict(t, _barmely=True), 'x a b y', 'x b a y') == [2]
    valodi = [x.split('\t') for x in olvas(GYOKER, TP.tilto).decode('utf-8').replace('\r', '').split('\n')[2:-1]]
    # 10 sor; a G1188 sz2 és a G4750 sz3 csak a köztes alakot tiltja, a végleges alakot közvetlen csere írja (2026-12-25)
    assert len(valodi) == 10
    nevezett = {x[1].split('|')[1] for x in valodi if x[4] != '*'}
    assert nevezett == {'strong=G1188', 'strong=G4750'}, nevezett
    for strong, sz, regi, uj in (x for x in T.EGYEB_ZART if x[0] in ('G1188', 'G4750')):
        sorai = [x for x in valodi if 'strong=%s|' % strong in x[1] and x[2] == 'forditas_hu' and x[4] != '*']
        assert len(sorai) == 1 and sorai[0][3] == regi and sorai[0][4] != uj, (strong, sorai)


def test_zc4_thayer_osztalyok():
    """Osztályonként a jó csere és a szabályt sértők: idegen osztály, idegen tábla, túlnyúló változtatás."""
    hu, en = B.FORDITASOK, 'adat/thayer_szakaszok.tsv'
    ab, ba = '%s %s' % (SZO1, SZO2), '%s %s' % (SZO2, SZO1)
    th, lsj = ('THAYER', 'G0001', 'x, ; y'), ('LSJ', 'G1624', 'Pl. Sph. 222a')
    sof = T.SOFISTA['G1624', 'sz4']
    esetek = [
        (True, 'arva_jel', '>', '', hu, ()), (False, 'arva_jel', '>', ' ', hu, ()), (False, 'arva_jel', '>;', ';', hu, ()),
        (False, 'arva_jel', ')', '', hu, ()), (False, 'arva_jel', '>', '', en, ()),
        (True, 'zarojel', '(ας, ἡ', 'ας, ἡ', hu, ()), (True, 'zarojel', '(x]', '[x]', hu, ()), (True, 'zarojel', '22:16>; x', '22:16; x', hu, ()),
        (True, 'zarojel', '213.', '213.)', hu, ()), (True, 'zarojel', '21:31 ().)', '21:31).)', hu, ()),
        (False, 'zarojel', '(ας', 'αν', hu, ()), (False, 'zarojel', '((x))', 'x', hu, ()), (False, 'zarojel', '(x)', 'x', hu, ()),
        (False, 'zarojel', '213', '213>', hu, ()), (False, 'zarojel', '(12 3', '123', hu, ()), (False, 'zarojel', 'a b', 'ab', hu, ()),
        (True, 'szorend', ab, ba, hu, ()), (True, 'szorend', 'x ' + ab + ' 5:6', 'x ' + ba + ' 5:6', hu, ()),
        (True, 'szorend', SZO1 + ' ' + SZO2 + H['maqqef'], SZO2 + H['maqqef'] + SZO1, hu, ()),
        (False, 'szorend', ab, ab, hu, ()), (False, 'szorend', ab, SZO2 + ' ' + MEMES, hu, ()), (False, 'szorend', ab, SZO2, hu, ()),
        (False, 'szorend', 'x ' + ab, ba + ' x', hu, ()), (False, 'szorend', ab + ' 5:6', ba + ' 5:7', hu, ()), (False, 'szorend', 'x y', 'y x', hu, ()),
        (False, 'szorend', SZO1 + '\u05b8 ' + SZO2, SZO2 + ' ' + SZO1, hu, ()), (False, 'szorend', ab, ba, en, ()),
        (False, 'szorend', '%s szóra, 5:6, és a %s' % (SZO1, SZO2), '%s szóra, 5:6, és a %s' % (SZO2, SZO1), hu, ()),
        (False, 'szorend', '%s, %s' % (SZO1, SZO2), '%s, %s' % (SZO2, SZO1), hu, ()),
        (False, 'egyeb', '%s, felhő, és %s' % (SZO1, SZO2), '%s, felhő, és %s' % (SZO2, SZO1), hu, ()),
        (False, 'heber_betu', DALETES, RESES, hu, (('MACULA_HEBER', '1Móz 1:1', RESES),)),
        (False, 'zarojel', '68(69', '6869', hu, ()), (False, 'zarojel', 'nem(csak', 'nemcsak', hu, ()), (False, 'zarojel', '12)3', '123', hu, ()),
        (False, 'zarojel', '3:(5', '3:5', hu, ()), (False, 'zarojel', 'ανα(κεφαλαιόω', 'ανακεφαλαιόω', hu, ()),
        (False, 'kiesesjel', '3:10, ;', '3:1 0, […];', en, (th,)), (False, 'kiesesjel', 'nem igaz, ;', 'nemigaz, […];', hu, (th,)),
        (False, 'egyeb', 'Septuaginta nem a %s szóra' % SZO1, 'Septuaginta nem a %s fordítására használja' % SZO1, hu, ()),
        (True, 'egyeb', 'Septuaginta a %s szóra' % SZO1, 'Septuaginta a %s fordítására használja' % SZO1, hu, ()),
        (False, 'egyeb', 'Septuaginta a %s szóra' % SZO1, 'Septuaginta a %s fordítására használja' % SZO2, hu, ()),
        (False, 'egyeb', 'Septuaginta a x szóra', 'Septuaginta a x fordítására használja', hu, ()),
        (False, 'egyeb', 'Sept.622γέροντα', 'Sept. 622 γέροντα', hu, ()), (False, 'egyeb', 'Sept.622γέροντα', 'Sept. 623 γέροντα', hu, ()),
        (False, 'egyeb', 'Aeschylus', 'Aiszkhülosz', hu, ()), (False, 'egyeb', 'Verfiuchung,Verwünschung', 'Verfluchung, Verwünschung', hu, ()),
        (False, 'ketseges_nev', 'Sophocles', 'Szophoklész', hu, ()),
        (True, 'kiesesjel', ', ;', ', […];', en, (th,)), (True, 'kiesesjel', ', ; ;', ', […]; […];', hu, (th,)),
        (False, 'kiesesjel', ', ;', ', […];', hu, ()), (False, 'kiesesjel', ', ;', ', […];', hu, (('THAYER', 'G0002', 'x, ; y'),)),
        (False, 'kiesesjel', ', ;', ' […];', hu, (th,)), (False, 'kiesesjel', ', […];', ', ;', hu, (th,)),
        (False, 'kiesesjel', 'x ;', 'x […];', hu, (th,)), (False, 'kiesesjel', ', ;', ', Mt 5:6 […];', hu, (th,)),
        (False, 'beszuras', 'x', 'x y', en, ()), (False, 'sofista', *sof, hu, (lsj,)), (False, 'minden', '>', '', hu, ())]
    okok = {o: ok for ok, o in reversed(list(T.OK_OSZTALY.items()))}      # osztályonként az első ok
    with _vak_sorok():
        for jo, osztaly, regi, uj, tabla, tanuk in esetek:
            baj = T.tartalom_baj(osztaly, tabla, {'strong': 'G0001', 'jelentes_szam': 'sz1', 'sorszam': '1'}, okok.get(osztaly, 'x'), regi, uj, tanuk)
            assert (baj is None) == jo, (osztaly, regi, uj, baj)
    for jo, regi, uj, tabla in ((True, 'Sophocles', 'Szophoklész', hu), (True, 'Sophocles-tól', 'Szophoklésztől', hu),
                                (True, 'Sophoclestől', 'Szophoklésztől', hu), (True, 'Homer', 'Homérosz', hu), (False, 'Homer', 'Szophoklész', hu),
                                (False, 'Plato', 'Platón', hu), (False, 'Sophocles', 'Szophoklésztől', hu), (False, 'Sophocles', 'Szophoklész', en)):
        baj = T.tartalom_baj('ketseges_nev', tabla, {'strong': 'G2718', 'jelentes_szam': 'sz2'}, 'ketseges_nev', regi, uj, ())
        assert (baj is None) == jo, (regi, uj, baj)
    # a zárt listák sora csak a saját helyén, a saját szövegével él
    k = {'strong': 'G1624', 'jelentes_szam': 'sz4'}
    assert T.tartalom_baj('sofista', hu, k, 'sofista', *sof, (lsj,)) is None
    for kk, par, tanuk in ((dict(k, jelentes_szam='sz5'), sof, (lsj,)), (k, (sof[0], sof[1] + 'x'), (lsj,)), (k, sof, ()),
                           (k, sof, (('LSJ', 'G1624', 'S. Ph. 222'),))):
        assert T.tartalom_baj('sofista', hu, kk, 'sofista', *par, tanuk), (kk, par, tanuk)
    assert len(T.SOFISTA) == 4 and len(T.BESZURASOK) == 15 and len(T.EGYEB_ZART) == 30 and len(T.BETU_ZART) == 15 and len(T.NEV_HELYEK) == 42
    for (strong, sz, regi, uj), osztaly, ok in [(x, 'egyeb', 'b78:egyeb') for x in T.EGYEB_ZART] + [(x, 'heber_betu', 'b78:heber_betu')
                                                                                                   for x in T.BETU_ZART]:
        k = {'strong': strong, 'jelentes_szam': sz}
        assert T.tartalom_baj(osztaly, hu, k, ok, regi, uj, ()) is None
        assert T.tartalom_baj(osztaly, hu, dict(k, strong='G0001'), ok, regi, uj, ())
        assert T.tartalom_baj(osztaly, hu, k, ok, regi, uj + '.', ())
    # az `ok` más osztályé
    for ok in ('heber_sorrend', 'jel', 'arva_jel+jel', ''):
        assert 'ok' in T.tartalom_baj('zarojel', hu, {'strong': 'G0001'}, ok, '(x', 'x', ())


def test_zc5_thayer_hely():
    """A cella szövegében mért hiba: nem árva „>”, romló zárójel-egyensúly, Platón műve, összeolvadó szám."""
    for osztaly, szoveg, regi, uj, jo in (
            ('arva_jel', 'Mt 5:6> x', '>', '', True), ('arva_jel', '<b> x', '>', '', False), ('arva_jel', 'Ján 10:25>k.; x', '>', '', True),
            ('arva_jel', '5:6>7', '>', '', False), ('arva_jel', 'ab>cd', '>', '', False), ('arva_jel', '5:6>kezd', '>', '', False),
            ('arva_jel', '5:7>k)', '>', '', True), ('arva_jel', '14:8>f; x', '>', '', True), ('arva_jel', '14:8>fel', '>', '', False),
            ('zarojel', 'a (b', '(', '', True), ('zarojel', 'a (b)', '(', '', False), ('zarojel', 'a) (b', ')', '', True),
            ('zarojel', '(b]', '(', '[', True), ('zarojel', '(b)', '(', '[', False),
            ('ketseges_nev', 'így Sophocles, El. 3', 'Sophocles', 'Szophoklész', True),
            ('ketseges_nev', 'Platón, Sophocles 222', 'Sophocles', 'Szophoklész', False),
            ('ketseges_nev', 'l. Sophocles Lexicon', 'Sophocles', 'Szophoklész', False),
            ('ketseges_nev', 'E. A. Sophocles szerint', 'Sophocles', 'Szophoklész', False)):
        p = szoveg.index(regi)
        baj = B.atemelt_szel(TP.lanc, 'ATEMELT::' + osztaly, szoveg, p, regi, uj)
        assert (baj is None) == jo, (osztaly, szoveg, baj)
    assert B.atemelt_szel('bdb_pr', 'ATEMELT::arva_jel', '10:25>k.', 5, '>', '')        # a kivétel csak a Thayer-láncé
    with _th_repo() as (g, ut):                                 # a kapu névvel utasítja el, a többi sor nélküle is mérhető
        _m, ki = _th_terv(g, ut, _th_sorok() + [_th_sor('(gamma)', 'gamma)', 'b78:zarojel', 'ATEMELT::zarojel')], 1)
        assert 'atemelt_szel=1' in ki and 'párosítatlan' in ki, ki


def test_zc6_thayer_jegyzek_alakja():
    """Láncanként egy sor, kötött sorrendben, saját döntéssel, engedélylista nélkül; a Thayer-sor a `bdb_pr` láncot nem érinti."""
    with _at_repo() as (g, ut):
        db, sha = B.lenyomat(g, ut)[:2]
        jo = [TP.lanc, TP.naplo, '-', '-', TP.dontes, TP.tilto, '-', '-', '-', '-', '-']
        _at_jegyzek(g, db, sha, tobb=[_sor(*jo)])
        _at_mer(g, 0, 'átemelt (a rögzített bdb_pr napló sora): 3')
        for i, ertek in ((0, 'l1'), (1, M.NAPLO), (4, M.DONTES), (5, M.TILTO), (8, M.ENGEDELY), (9, '12'), (10, sha)):
            _at_jegyzek(g, db, sha, tobb=[_sor(*jo[:i] + [ertek] + jo[i + 1:])])
            _at_mer(g, 2, 'pontosan egy sor')
        _at_jegyzek(g, db, sha, tobb=[_sor(*jo)] * 2)
        _at_mer(g, 2, 'pontosan egy sor')
        s = dict(B.Naplo.olvas(ut).sorok[0], lanc=TP.lanc)       # a BDB sora Thayer-láncnéven sem él
        _at_jegyzek(g, db, sha, tobb=[_sor(*jo)])
        assert B.tanu_itelet(s, B.Jegyzek.betolt(g), g)[1].startswith('atemelt_nincs_rogzitve')


def test_zc8_thayer_tiltott_hely_szelei():
    """„*” sor: a régi alak megtartása mellé írt új alak, a tapadó szám vagy betű és a zárójeles régi alak is bukik; a
    cella más helyén végzett csere átmegy."""
    jo = dict(tanuk=JO_TANU, regi_proba='hibas::1Móz 1:1::nem_keresheto: nem héber szó')
    harom = '%s %s vege' % (MEMES, SZO1)
    csillag = ((B.FORDITASOK, 'forditas_hu', 'Fil 1:18', '*'), (B.FORDITASOK, 'forditas_hu', harom, '*'))
    with _th_repo(tilto=csillag) as (g, ut):
        for uj in ('Filem 1:18, Fil 1:18', 'Fil 1:189', '2Fil 1:18', 'Fil 1:18 (Filem 1:18)'):
            ki = _th_terv(g, ut, [dict(_th_sor('Fil 1:18', uj, 'filemon', JO_TANU), **jo)], 2)[1]
            assert 'tiltólistás csere él' in ki, (uj, ki)
        forditva = '%s %s vege (%s)' % (SZO1, MEMES, harom)
        ki = _th_terv(g, ut, [dict(_th_sor(harom, forditva, 'heber_sorrend', JO_TANU), **jo)], 2)[1]
        assert 'tiltólistás csere él' in ki, ki
    nyers = 'x Ef 1:1; Fil 1:18; Róm 10:13> y'
    for regi, cella, alak in (('Fil 1:18', nyers, 'Fil'), ('Phi 1:18', nyers.replace('Fil', 'Phi'), 'Phi')):
        t = {'regi': regi, 'uj': '*', '_barmely': True}
        uj = '%sm 1:18' % alak[:2] if alak == 'Phi' else 'Filem 1:18'
        for rossz in (uj, '%s, %s' % (uj, regi), regi + '9', '2' + regi, '%s (%s)' % (regi, uj), '(%s) %s' % (uj, regi)):
            utana = cella.replace(regi, rossz)
            assert M.tilto_el(t, cella, utana), (rossz, 'tilto_el')
            assert M.azonos_csere(t, cella, utana) and M.azonos_csere(t, regi, rossz), (rossz, 'azonos_csere')
        assert M.tilto_el(t, regi + ' y', uj + ', ' + regi + ' y') and M.tilto_el(t, 'x ' + regi, 'x ' + regi + ', ' + uj)
        for jo_utana in (cella.replace('10:13>', '10:13'), cella.replace('x ', 'z ', 1), cella + ' [\u2026]', cella,
                         cella.replace('; ' + regi, ', [\u2026]; ' + regi), cella.replace(regi + ';', regi + ',')):
            assert M.tilto_el(t, cella, jo_utana) == [], jo_utana
            assert not M.azonos_csere(t, cella, jo_utana), jo_utana
    t = {'regi': SZO1 + ' ' + SZO2, 'uj': '*', '_barmely': True}      # a zárójelben álló szomszéd szópár megfordulhat
    cella = 'x (vagy %s %s) %s, y' % (MEMES, PES, t['regi'])
    assert M.tilto_el(t, cella, cella.replace(MEMES + ' ' + PES, PES + ' ' + MEMES)) == []
    assert M.tilto_el(t, cella, cella.replace(MEMES + ' ' + PES, PES + ' ' + MEMES + ' ' + SZO2 + ' ' + SZO1))


def test_zc9_thayer_egyeb_szokoz():
    """A szóköz beszúrása nem nyitott minta: csak a négy jóváhagyott sor él."""
    k = {'strong': 'G5590', 'jelentes_szam': 'sz1'}
    for regi, uj in (('1Móz 9:4', '1 Móz 9:4'), ('2:12a', '2:12 a'), ('Sept.622γέροντα', 'Sept. 622 γέροντα')):
        assert T.tartalom_baj('egyeb', B.FORDITASOK, k, 'b78:egyeb', regi, uj, ()), (regi, uj)
    negy = [x for x in T.EGYEB_ZART if x[0] in ('G4561', 'G4893', 'G0804', 'G1896')]
    assert len(negy) == 4 and len(T.EGYEB_ZART) == 30
    for strong, sz, regi, uj in negy:
        assert T.tartalom_baj('egyeb', B.FORDITASOK, {'strong': strong, 'jelentes_szam': sz}, 'b78:egyeb', regi, uj, ()) is None


def test_zc10_thayer_zarojel_egy_helyen():
    """A zárójel nem kerülhet át másik szóhoz: az `uj` a `regi`-ből egy helyen végzett cserével áll elő."""
    for strong, regi, uj in (('G5100', '(223) jegyzet)', '223 (jegyzet)'),
                             ('G2889', '(Ján 17:21; Ef 1:4; 1Pét 1:20) (ehhez l', 'Ján 17:21; Ef 1:4; 1Pét 1:20 (ehhez l)')):
        assert T.tartalom_baj('zarojel', B.FORDITASOK, {'strong': strong, 'jelentes_szam': 'sz5'}, 'b78:zarojel', regi, uj, ()), uj


def test_zc11_thayer_vak_lista():
    """Szórend és „… szóra” csak a vak ítélettel elfogadott, a sorhoz kötött listából; a lista az ítélettáblákból áll elő."""
    pe, al, el, dib = '\u05e4', '\u05e2\u05b7\u05dc', '\u05d0\u05b6\u05dc', '\u05d3\u05b4\u05bc\u05d1\u05b6\u05bc\u05e8'
    pf, mq = '\u05e4\u05b6\u05bc\u05d4', H['maqqef']
    for strong, osztaly, ok, regi, uj in (
            ('G1941', 'szorend', 'heber_sorrend', pe + ' ' + al, al + ' ' + pe),
            ('G1941', 'szorend', 'heber_sorrend', el + mq + pf + ' ' + dib, dib + mq + el + ' ' + pf),
            ('G1105', 'egyeb', 'b78:egyeb', 'Septuaginta a %s szóra' % SZO1, 'Septuaginta a %s fordítására használja' % SZO1),
            ('G0001', 'egyeb', 'b78:egyeb', SZO1 + ' ' + SZO2, SZO2 + ' ' + SZO1)):
        baj = T.tartalom_baj(osztaly, B.FORDITASOK, {'strong': strong, 'jelentes_szam': 'teljes'}, ok, regi, uj, ())
        assert baj, (strong, regi, uj)
    lista, sorok = _vak_elfogadott()
    assert lista == set(T.VAK_ELFOGADOTT), (len(lista - set(T.VAK_ELFOGADOTT)), len(set(T.VAK_ELFOGADOTT) - lista))
    for r in sorok:
        k = dict(x.split('=', 1) for x in r['kulcs'].split('|'))
        osztaly, ok = ('szorend', 'heber_sorrend') if r['osztaly'] == 'heber_sorrend' else ('egyeb', 'b78:egyeb')
        assert T.tartalom_baj(osztaly, B.FORDITASOK, k, ok, r['regi'], r['uj'], ()) is None, r['azon']


def _vak_elfogadott():
    """A vak ítélettáblákból: a `heber_sorrend` és a `b78:egyeb` héber szórend- és „… szóra” sorai, ahol az ítélet az új
    alak, és a sor nem maradt nyitott. A `valtozaslista.tsv` csak az `azon` -> szöveg megfeleltetés."""
    mappa = os.path.join(GYOKER, 'naplok', 'BEOLVASZTAS', 'thayer')

    def olvas_tsv(*ut):
        with open(os.path.join(mappa, *ut), encoding='utf-8', newline='') as f:
            s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.strip() and not x.startswith('# ')]
        return [dict(zip(s[0], r + [''] * (len(s[0]) - len(r)))) for r in s[1:]]
    jo = set()
    for kulcsfajl, reszek in (('kulcs.tsv', (1, 2, 3)), ('kulcs_teljes.tsv', (4, 5))):
        kulcsok = {r['sorszam']: r for r in olvas_tsv('vak', kulcsfajl)}
        for n in reszek:
            for v in olvas_tsv('vak', 'valasz_%d.tsv' % n):
                k = kulcsok[v['sorszam']]
                if v['jobb'] == {'A': 'B', 'B': 'A'}[k['melyik_a_regi']]:
                    jo.add(k['azon'])
    sorok = [r for r in olvas_tsv('valtozaslista.tsv') if r['azon'] in jo and r['allapot'] not in ('nyitott', 'helyettesitett')
             and (r['osztaly'] == 'heber_sorrend' or r['osztaly'] == 'b78:egyeb'
                  and (T._SZORA.fullmatch(r['regi']) or T._atrendezes(r['regi'], r['uj'])))]
    lista = set()
    for r in sorok:
        k = dict(x.split('=', 1) for x in r['kulcs'].split('|'))
        lista.add(hashlib.sha1('\t'.join((k['strong'], k['jelentes_szam'], r['regi'], r['uj'])).encode('utf-8')).hexdigest()[:16])
    return lista, sorok


def test_zc12_thayer_kiesesjel_vers():
    """A vers-tanú a cellához kötött: a vers áll a cellában, vagy tartalmazza a címszó Strong-számát."""
    jegyzek = B.Jegyzek.betolt(GYOKER)

    class Rogz:
        felvetel, hiba, cella = True, '', ''

        def mai_cella(self, _sor):
            return self.cella
    jegyzek.atemelt_thayer = r = Rogz()

    def itelet(strong, cella, hely, idezet):
        r.cella = cella
        sor = _th_sor(', ;', ', [\u2026];', 'jel', 'ATEMELT::kiesesjel ;; MACULA_GOROG::%s::nem_dont::%s' % (hely, idezet),
                      k='szotar=Thayer|strong=%s|entry_id=%s|jelentes_szam=sz1|mezo=forditas_hu' % (strong, strong))
        return B.thayer_itelet(sor, jegyzek, GYOKER)
    for strong in ('G0001', 'G4151'):
        jo, ok = itelet(strong, 'valami, ; más', 'Mt 1:1', 'Βίβλος')
        assert not jo and 'atemelt_osztaly' in ok, (strong, ok)
        assert not itelet(strong, 'Mt 1:11, ; más', 'Mt 1:1', 'Βίβλος')[0]      # a „Mt 1:11” nem a „Mt 1:1”
        assert itelet(strong, 'l. Mt 1:1, ; más', 'Mt 1:1', 'Βίβλος') == (True, 'rendben')
    assert itelet('G3326', 'valami, ; más', 'Jel 7:9', 'Μετὰ') == (True, 'rendben')


# ---------------------------------------------------------------------------
# F241-KI23.18: fejpozíció-követés minden láncon, hash-követés visszavonáskor, rövidítőjel-szabály
# ---------------------------------------------------------------------------
_FEJ_SZOVEG = 'abc father qal x'


def _fej_repo(g):
    """BDB-szakasz belső fejjel, magában elég mért tanúval, commitolva."""
    _ir(g, BSZ_, [_sor('strong', 'sorszam', 'jel', 'szoveg', 'belso_fejek'),
                  _sor('H0001', '1', '', _FEJ_SZOVEG, '11|qal|x')])
    _atir(os.path.join(g, *F_.split('/')), _h('', 'bdb section'), _h('', _FEJ_SZOVEG))
    _mert_repo(g, dict(MAGABAN, nev='M1'))
    _git(g, 'add', '-A')
    _git(g, 'commit', '-qm', 'fej')


def _fej_csere(regi, uj):
    return cs(regi, uj, tabla=BSZ_, k=BSZ_K, mezo='szoveg', tanuk='M1@99.1::%s::igazol::section' % BSZ_K)


def test_zd1_belso_fejek_barmely_lanc():
    """Nem átemelt lánc `szoveg`-írása is követi a belső fej pozícióját; ha nem követhető, semmi nem íródik."""
    with ideiglenes_repo() as g:
        _fej_repo(g)
        eredeti = olvas(g, BSZ_)
        var(*beolvaszt(g, [_fej_csere('father', 'FATHERS')], '--ir'))
        assert cella(g, BSZ_, BSZ_K, 'belso_fejek') == '12|qal|x', cella(g, BSZ_, BSZ_K, 'belso_fejek')
        n = naplo_ut(g)
        assert [s['ok'] for s in B.Naplo.olvas(n).sorok] == ['teszt', 'szarmaztatott', M.FEJ_KOVETES]
        var(*cli(g, 'utomeres', n))
        var(*cli(g, 'visszavon', n, 'l1-00001', '--indok', 'x', '--ir'))
        assert olvas(g, BSZ_) == eredeti
        var(*cli(g, 'utomeres', n))
    with ideiglenes_repo() as g:
        _fej_repo(g)
        eredeti = pillanat(g)
        kod, ki = beolvaszt(g, [_fej_csere('qal', 'QQQ')], '--ir')
        assert kod == 2 and 'belso_fejek' in ki, (kod, ki)
        assert pillanat(g) == eredeti


def _kotott_repo(g, javitott):
    """A fordítássor hash-e a lánc alapjában már a javított szövegé."""
    _atir(os.path.join(g, 'adat', 'forditasok.tsv'), _h('', 'first section'), _h('', javitott))
    _git(g, 'commit', '-qam', 'javitott szovegre forditva')


def test_zd2_visszavonas_hash_koveti():
    """A lánc által soha nem írt, a visszavonás előtt összhangban álló fordítás-hash követi a visszavont szakaszt."""
    T_, k = 'adat/thayer_szakaszok.tsv', 'strong=G0001|sorszam=1'
    hsh = lambda g: cella(g, 'adat/forditasok.tsv', kulcs('G0001', 'sz1'), 'forras_hash')
    with ideiglenes_repo() as g:
        _kotott_repo(g, 'FIRST section')
        var(*beolvaszt(g, [cs('first', 'FIRST', tabla=T_, k=k, mezo='szoveg')], '--ir'))
        n = naplo_ut(g)
        var(*cli(g, 'visszavon', n, 'l1-00001', '--indok', 'x', '--ir'))
        assert hsh(g) == _h('', 'first section'), hsh(g)
        sorok = B.Naplo.olvas(n).sorok
        assert [(s['fajta'], s['ok']) for s in sorok] == [('csere', 'teszt'), ('visszavonas', 'teszt'),
                                                          ('szarmaztatott', B.HASH_VISSZA)], sorok
        var(*cli(g, 'utomeres', n))
        var(*cli(g, 'visszajatszas', n))
        # kézzel átírt követő sor nem megy át
        jo = B.fajl_bajtok(n).decode('utf-8')
        _ir(g, 'naplok/BEOLVASZTAS/l1/naplo.tsv', jo.replace(_h('', 'first section'), 'a' * 40).rstrip('\n').split('\n'))
        kod, ki = cli(g, 'utomeres', n)
        assert kod == 1 and B.HASH_VISSZA in ki, (kod, ki)
    with ideiglenes_repo() as g:          # két csere, a második visszavonása után az elsőé is követ
        _kotott_repo(g, 'FIRST SECTION')
        var(*beolvaszt(g, [cs('first', 'FIRST', tabla=T_, k=k, mezo='szoveg'),
                           cs('section', 'SECTION', tabla=T_, k=k, mezo='szoveg')], '--ir'))
        n = naplo_ut(g)
        var(*cli(g, 'visszavon', n, 'l1-00002', '--indok', 'x', '--ir'))
        assert hsh(g) == _h('', 'FIRST section'), hsh(g)
        var(*cli(g, 'visszavon', n, 'l1-00001', '--indok', 'x', '--ir'))
        assert hsh(g) == _h('', 'first section'), hsh(g)
        var(*cli(g, 'utomeres', n))
    with ideiglenes_repo() as g:          # összhangban nem álló (elavult) fordítás-hash marad
        _atir(os.path.join(g, 'adat', 'forditasok.tsv'), _h('', 'first section'), 'b' * 40)
        _git(g, 'commit', '-qam', 'elavult')
        var(*beolvaszt(g, [cs('first', 'FIRST', tabla=T_, k=k, mezo='szoveg')], '--ir'))
        var(*cli(g, 'visszavon', naplo_ut(g), 'l1-00001', '--indok', 'x', '--ir'))
        assert hsh(g) == 'b' * 40
        assert [s['fajta'] for s in B.Naplo.olvas(naplo_ut(g)).sorok] == ['csere', 'visszavonas']


_GER = '\u05f3'
_AV, _ALEF = '\u05d0\u05b8\u05d1', '\u05d0'          # אָב, א
_ROV_FEJ = _AV + ' fej'
_ROV_EN = 'x ' + _GER + _ALEF + ' y; z ' + _GER + '\u05d2 w; q ' + _ALEF + ' ' + _GER + '\u05d1\u05d9\u05ea v'


def _minta(csoport, nyelv, arany):
    return _sor('minta:', 'rovidites_jel', nyelv, csoport, arany)


def _rov_repo(g, mintak=(), en=_ROV_EN, hu=_ROV_EN):
    """Rövidítőjeles BDB-cella (angol és magyar) címszóval; `mintak`: (csoport, tábla, helyes, összes)."""
    _ir(g, BSZ_, [_sor('strong', 'sorszam', 'utvonal', 'jel', 'szoveg'),
                  _sor('H0001', '1', 'fej', '', _ROV_FEJ), _sor('H0001', '2', 'x', '', en)])
    _atir(os.path.join(g, *F_.split('/')), _h('', 'bdb section'), _h('', _ROV_FEJ))
    _ir(g, 'adat/forditasok.tsv', (olvas(g, F_).decode('utf-8').rstrip('\n').split('\n')
                                   + [_ford('BDB', 'H0001', 'H1', 'sz2', _h('', en), hu)]))
    _ir(g, 'konkordancia/Strong_szotar.tsv', [_sor('Strong-szám', 'Szótő'), _sor('H0001', _AV)])
    _ir(g, 'naplok/M/minta.md', [_minta(cs_, 'angol' if tabla == BSZ_ else 'magyar', '%d/%d' % (h, o))
                                 for cs_, tabla, h, o in mintak] + ['vak: 50/50; 49/49; 48/50'])
    _ir(g, B.ALAKI_MINTAK_UT, [_sor(*B.ALAKI_MINTA_OSZLOPOK)] + [
        _sor('rovidites_jel', tabla, cs_, str(h), str(o), 'naplok/M/minta.md') for cs_, tabla, h, o in mintak])
    _git(g, 'add', '-A')
    _git(g, 'commit', '-qm', 'rovidites')


def _rov(regi, uj, sz='2', tabla=None):
    tabla = tabla or BSZ_
    if tabla == BSZ_:
        k, mezo = 'strong=H0001|sorszam=%s' % sz, 'szoveg'
    else:
        k, mezo = 'szotar=BDB|strong=H0001|entry_id=H1|jelentes_szam=sz%s|mezo=forditas_hu' % sz, 'forditas_hu'
    return cs(regi, uj, tabla=tabla, k=k, mezo=mezo, tanuk='ALAKI::rovidites_jel')


def test_zd3_rovidites_jel_szabaly():
    """A rövidítőjel csak címszó- (vagy Jahve-) tanúval, G0–G3 helyen, csoportonként és nyelvenként mért vak mintával megy be."""
    jo = _rov(_GER + _ALEF, _ALEF + _GER)                       # G1, címszó: אָב
    nincs_tanu = _rov(_GER + '\u05d2', '\u05d2' + _GER)          # ג nem a címszó kezdete
    G1 = ('G1', BSZ_, 50, 50)
    for mintak, vart in (((), 1), ((('G1', BSZ_, 49, 49),), 2), ((('G1', BSZ_, 48, 50),), 2),
                         ((('G1', F_, 50, 50),), 1), ((('G2', BSZ_, 50, 50),), 1), ((G1,), 0)):
        with ideiglenes_repo() as g:
            _rov_repo(g, mintak)
            kod, ki = beolvaszt(g, [jo], '--ir')
            okkod = 'bukó minta' if vart == 2 else 'alaki_nem_szabaly'
            assert kod == vart and (kod == 0 or okkod in ki), (mintak, kod, ki)
    with ideiglenes_repo() as g:
        _rov_repo(g, (G1, ('G1', F_, 50, 50)))
        kod, ki = beolvaszt(g, [nincs_tanu], '--ir')
        assert kod == 1 and 'alaki_nem_szabaly' in ki, ki
        magyar = _rov(_GER + _ALEF, _ALEF + _GER, tabla=F_)
        var(*beolvaszt(g, [jo, magyar], '--ir'))
        assert cella(g, BSZ_, 'strong=H0001|sorszam=2', 'szoveg').startswith('x ' + _ALEF + _GER)
        kod, ki = cli(g, 'utomeres', naplo_ut(g))
        var(kod, ki)
        assert 'alaki (tanú nélkül, szabályból): 2' in ki, ki
    # a lap és az olvasó ütköző helye (X1), a szabály nélküli X2 és a jó cseréből eltérő új alak sosem megy be
    with ideiglenes_repo() as g:
        utk = 'x ' + _ALEF + ' ' + _GER + _ALEF + ' y'
        _rov_repo(g, tuple((c, BSZ_, 50, 50) for c in ('G0', 'G1', 'G2', 'G3')), en=utk)
        for sor in (_rov(_GER + _ALEF, _ALEF + _GER), _rov(_ALEF + ' ' + _GER + _ALEF, _ALEF + _GER + ' ' + _ALEF)):
            kod, ki = beolvaszt(g, [sor], '--ir')
            assert kod == 1 and 'alaki_nem_szabaly' in ki, ki
    # X11: a futam előtt árva geres áll, a hátsó jel két rövidített szó egyike: nem írható
    with ideiglenes_repo() as g:
        _rov_repo(g, (G1, ('JAHVE', BSZ_, 50, 50)), en='x ' + _GER + _AV + ' ' + _GER + '\u05d9 y; z ' + _GER + '\u05d9 w')
        kod, ki = beolvaszt(g, [_rov(_GER + '\u05d9', '\u05d9' + _GER, tabla=BSZ_) | {'elofordulas': '1/2'}], '--ir')
        assert kod == 1 and 'alaki_nem_szabaly' in ki, ki
        var(*beolvaszt(g, [_rov(_GER + '\u05d9', '\u05d9' + _GER) | {'elofordulas': '2/2'}], '--ir'))
    # a szó a betű (és magánhangzója) után kantillációs jellel folytatódik: a jel a szó belsejébe kerülne
    with ideiglenes_repo() as g:
        _rov_repo(g, (G1,), en='x ' + _GER + '\u05d0\u05b8\u05ab\u05d7\u05dc y')
        kod, ki = beolvaszt(g, [_rov(_GER + '\u05d0\u05b8', '\u05d0\u05b8' + _GER)], '--ir')
        assert kod == 1 and 'alaki_nem_szabaly' in ki, ki
    # G2: a jel a megelőző rövid szóé; a csere vége után a következő szó jön, ez nem a szó belseje
    with ideiglenes_repo() as g:
        _rov_repo(g, (('G2', BSZ_, 50, 50),), en='q ' + _ALEF + ' ' + _GER + '\u05d1\u05d9\u05ea v')
        var(*beolvaszt(g, [_rov(_ALEF + ' ' + _GER, _ALEF + _GER + ' ')], '--ir'))
    assert A.cimszavak([], ['x ' + _AV[0] + _GER + _AV[1:]]) == A.cimszavak([], ['x ' + _AV]) == {'\u05d0\u05d1'}


_Y = '\u05d9'
_ITELET_UT = 'eszkozok/beolvaszto/alaki_iteletek.tsv'
_MINDEN = tuple((c, BSZ_, 50, 50) for c in ('G0', 'G1', 'G2', 'G3', 'JAHVE'))


def _lemma(g, lemma):
    _ir(g, 'konkordancia/Strong_szotar.tsv', [_sor('Strong-szám', 'Szótő'), _sor('H0001', lemma)])
    _git(g, 'commit', '-qam', 'lemma')


def test_ze1_g0_csak_sajat_itelettel():
    """A G0 helyet a csoportminta nem engedi be: pontosan egy `igazolt` ítéletsor kell, amelyet a megnevezett napló
    tartalmaz."""
    en = 'x ' + _ALEF + _Y + '\u05d1\u05bf ' + _GER + _Y + '\u05ea v'
    with ideiglenes_repo() as g:
        _rov_repo(g, _MINDEN, en=en)
        _lemma(g, '\u05d1\u05d9\u05ea')
        _cs, s, v, uj, _tanu = A.rovidites_helyek(en, {'\u05d0\u05d1', '\u05d1\u05d9\u05ea'})[0]
        assert _cs == 'G0' and _tanu, (_cs, _tanu)
        csere = _rov(en[s:v], uj)
        sor = [BSZ_, 'strong=H0001|sorszam=2', 'szoveg', '1/1', en[s:v], uj, 'igazolt', 'naplok/M/g0.md']
        fej = _sor('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'itelet', 'naplo')

        def itelet(sorok, naplo=_sor(*sor[:7])):
            _ir(g, _ITELET_UT, [fej] + [_sor(*x) for x in sorok])
            _ir(g, 'naplok/M/g0.md', [naplo])
            _git(g, 'add', 'naplok/M/g0.md')
        for sorok, naplo in (([], 'x'), ([sor[:6] + ['nem', sor[7]]], None), ([sor, sor], None), ([sor], 'más')):
            itelet(sorok, _sor(*sor[:7]) if naplo is None else naplo)
            kod, ki = beolvaszt(g, [csere], '--ir')
            assert kod == 1 and 'alaki_nem_szabaly' in ki, (sorok, naplo, kod, ki)
        itelet([sor])
        var(*beolvaszt(g, [csere], '--ir'))
        assert uj in cella(g, BSZ_, 'strong=H0001|sorszam=2', 'szoveg')


def test_ze2_jahve_kulon_csoport():
    """A Jahve-tanús helyet a G1–G3 mintája nem engedi be, a JAHVE mintája pedig a címszavas helyet nem."""
    en = 'x ' + _GER + _Y + ' y; z ' + _GER + _ALEF + ' w'
    for minta, jahve, cimszo in (((('G1', BSZ_, 50, 50),), 1, 0), ((('JAHVE', BSZ_, 50, 50),), 0, 1)):
        with ideiglenes_repo() as g:
            _rov_repo(g, minta, en=en)
            kod, ki = beolvaszt(g, [_rov(_GER + _Y, _Y + _GER)], '--ir')
            assert kod == jahve, (minta, kod, ki)
        with ideiglenes_repo() as g:
            _rov_repo(g, minta, en=en)
            kod, ki = beolvaszt(g, [_rov(_GER + _ALEF, _ALEF + _GER)], '--ir')
            assert kod == cimszo, (minta, kod, ki)


def test_ze3_x11_a_lanc_elotti_szovegen():
    """A szomszédos jel javítása nem teszi írhatóvá a lánc előtti szövegen X11 helyet, sem egy fájlban, sem egymás után."""
    en = 'x ' + _GER + _AV + ' ' + _GER + _Y + ' y'
    elso, masodik = _rov(_GER + _AV, _AV + _GER), _rov(_GER + _Y, _Y + _GER)
    for egyben in (True, False):
        with ideiglenes_repo() as g:
            _rov_repo(g, _MINDEN, en=en)
            _lemma(g, '\u05d0\u05d1\u05d2')
            if egyben:
                kod, ki = beolvaszt(g, [elso, masodik], '--ir')
            else:
                var(*beolvaszt(g, [elso], '--ir'))
                kod, ki = beolvaszt(g, [masodik], '--ir')
            assert kod == 1 and 'alaki_nem_szabaly' in ki, (egyben, kod, ki)
            assert _GER + _Y in cella(g, BSZ_, 'strong=H0001|sorszam=2', 'szoveg'), ki


def _fej2_repo(g, szoveg, fej):
    _ir(g, BSZ_, [_sor('strong', 'sorszam', 'jel', 'szoveg', 'belso_fejek'), _sor('H0001', '1', '', szoveg, fej)])
    _atir(os.path.join(g, *F_.split('/')), _h('', 'bdb section'), _h('', szoveg))
    _mert_repo(g, dict(MAGABAN, nev='M1'))
    _git(g, 'add', '-A')
    _git(g, 'commit', '-qm', 'fej2')


def test_ze4_erintett_fej_nem_ugrik_a_legkozelebbire():
    """Ha a csere a fej jelét érinti és a jel többször áll, a kiírás megáll; a cserén kívüli (csak eltolt) fej a helyére
    kerül; visszavonásnál a pozíció visszaáll, és az utómérés észreveszi, ha nem."""
    with ideiglenes_repo() as g:
        _fej2_repo(g, 'abc qal x section qal y', '4|qal|x')
        eredeti = pillanat(g)
        kod, ki = beolvaszt(g, [_fej_csere('abc qal', 'abc QQQ')], '--ir')
        assert kod == 2 and 'belso_fejek' in ki, (kod, ki)
        assert pillanat(g) == eredeti
    with ideiglenes_repo() as g:          # a teljes régi szöveg a csere változatlan vége: a második jel tolódik, nem az első
        _fej2_repo(g, 'qal a section b qal c', '16|qal|x')
        var(*beolvaszt(g, [_fej_csere('qal a section b qal', 'EEEEEEEEEEEE qal a section b qal')], '--ir'))
        assert cella(g, BSZ_, BSZ_K, 'belso_fejek') == '29|qal|x', cella(g, BSZ_, BSZ_K, 'belso_fejek')
    with ideiglenes_repo() as g:
        _fej2_repo(g, 'ab qal qal', '3|qal|x')
        var(*beolvaszt(g, [_fej_csere('ab', 'abcdef')], '--ir'))
        assert cella(g, BSZ_, BSZ_K, 'belso_fejek') == '7|qal|x'
        n = naplo_ut(g)
        var(*cli(g, 'visszavon', n, 'l1-00001', '--indok', 'x', '--ir'))
        assert cella(g, BSZ_, BSZ_K, 'belso_fejek') == '3|qal|x'
        var(*cli(g, 'utomeres', n))
        # a visszaállító sor nélkül (a tábla a csere utáni pozíción maradt) az utómérés bukik
        sorok = B.fajl_bajtok(n).decode('utf-8').rstrip('\n').split('\n')
        _ir(g, 'naplok/BEOLVASZTAS/l1/naplo.tsv', sorok[:-1])
        _atir(os.path.join(g, *BSZ_.split('/')), '3|qal|x', '7|qal|x')
        kod, ki = cli(g, 'utomeres', n)
        assert kod == 1 and 'belso_fejek' in ki, (kod, ki)


def test_ze5_mintakapu_szamhatar_csoport_nyelv_hibas_sor():
    """A mintasor csoportja, nyelve és aránya pontosan egyezik; egy bukó sor megállít."""
    jo = ('G1', BSZ_, 50, 50)
    for naplo, mintak in ((_minta('G1', 'angol', '150/500'), (jo,)), (_minta('G3', 'magyar', '50/50'), (jo,)),
                          (_minta('G1', 'magyar', '50/50'), (jo,)),
                          (_minta('G1', 'angol', '50/50') + '\n' + _minta('G1', 'angol', '80/100'),
                           (jo, ('G1', BSZ_, 80, 100)))):
        with ideiglenes_repo() as g:
            _rov_repo(g, mintak)
            _ir(g, 'naplok/M/minta.md', [naplo])
            _git(g, 'commit', '-qam', 'naplo')
            kod, ki = beolvaszt(g, [_rov(_GER + _ALEF, _ALEF + _GER)], '--ir')
            assert kod != 0 and 'alaki_mintak.tsv' in ki, (naplo, kod, ki)


def test_ze6_kettozott_geres():
    """Ha a betű után már geres áll, a jel nem kerül mellé."""
    with ideiglenes_repo() as g:
        _rov_repo(g, _MINDEN, en='dread, ' + _GER + _Y + _GER + '\u05e4, i.e.')
        kod, ki = beolvaszt(g, [_rov(_GER + _Y, _Y + _GER)], '--ir')
        assert kod == 1 and 'alaki_nem_szabaly' in ki, (kod, ki)


def test_ze7_csak_valodi_cimszo_tanu():
    """A `bekezdes` és az `alcimszo` jelölőjű fej-sor első szava nem tanú; a fő címsoré igen."""
    penna = '\u05e4\u05b8\u05bc\u05e0\u05b8\u05d4'          # פָּנָה
    en = 'x ' + _GER + '\u05e4 y'
    for jelolo, vart in (('bekezdes', 1), ('alcimszo', 1), ('fej', 0)):
        with ideiglenes_repo() as g:
            _rov_repo(g, (('G1', BSZ_, 50, 50),), en=en)
            _ir(g, BSZ_, [_sor('strong', 'sorszam', 'utvonal', 'jelolo', 'jel', 'szoveg'),
                          _sor('H0001', '1', 'fej', 'fej', '', _ROV_FEJ), _sor('H0001', '2', 'x', '', '', en),
                          _sor('H0001', '3', 'fej', jelolo, '', penna + ' x')])
            _git(g, 'commit', '-qam', 'jelolo')
            kod, ki = beolvaszt(g, [_rov(_GER + '\u05e4', '\u05e4' + _GER)], '--ir')
            assert kod == vart, (jelolo, kod, ki)


def test_ze8_tanut_elvivo_visszavonas_megall():
    """A címszót adó csere nem vonható vissza, amíg a rá épülő rövidítőjel-sor él."""
    en = 'x ' + _GER + '\u05d2 y'
    with ideiglenes_repo() as g:
        _rov_repo(g, (('G1', BSZ_, 50, 50),), en=en)
        _mert_repo(g, dict(MAGABAN, nev='M1'))
        _git(g, 'add', '-A')
        _git(g, 'commit', '-qm', 'm')
        k1 = 'strong=H0001|sorszam=1'
        c1 = cs(_AV, '\u05d2\u05d1', tabla=BSZ_, k=k1, mezo='szoveg', tanuk='M1@99.1::%s::igazol::section' % k1)
        var(*beolvaszt(g, [c1, _rov(_GER + '\u05d2', '\u05d2' + _GER)], '--ir'))
        n = naplo_ut(g)
        elotte = pillanat(g)
        alaki = next(s['azon'] for s in B.Naplo.olvas(n).sorok if s['tanuk'] == 'ALAKI::rovidites_jel')
        kod, ki = cli(g, 'visszavon', n, 'l1-00001', '--indok', 'x', '--ir')
        assert kod == 2 and alaki in ki, (kod, ki)
        assert pillanat(g) == elotte
        var(*cli(g, 'visszavon', n, alaki, '--indok', 'x', '--ir'))
        var(*cli(g, 'visszavon', n, 'l1-00001', '--indok', 'x', '--ir'))
        var(*cli(g, 'utomeres', n))


def test_ze9_jahve_tanu_kiosztott_donteszammal():
    """A Jahve-tanú szövege a kiosztott döntésszámot nevezi meg, nem a helyőrzőt (E32)."""
    tanu = A.rovidites_helyek('x ' + _GER + _Y + ' y', set())[0][-1]
    assert 'DT445' in tanu and 'DT-F' not in tanu, tanu


def test_x_kiesesjel_egytanu():
    """DT-F241kibdca: a zárt listás sor egy Sefaria-tanúval megy be, ha csak jelet ír be és a szó a helyén hiányzik."""
    arab, szir = '\u0635\u064e\u063a\u064e\u0627', '\u072b\u0712\u0710'
    k = kulcs('H0001', 'sz1', 'BDB')
    h = B.cella_hash('bdb magyar')
    with ideiglenes_repo() as g:
        _ir(g, 'sefaria/b.json', ['[{"parent_lexicon": "BDB Dictionary", "headword": "x", "content": {"senses": '
                                  '[{"definition": "bdb %s magyar"}]}}]' % arab])
        env = {'PARDES_TANU_BDB': os.path.join(g, 'sefaria')}
        idezet = 'bdb %s magyar' % arab

        def sor(uj='bdb […] magyar', q=idezet, hash_=h):
            return cs('bdb magyar', uj, k=k, tanuk='SEFARIA_BDB::b.json::igazol::' + q, cella_hash=hash_,
                      proveniencia='scope=teszt | forras=teszt | elofordulas=1/1 | cella_sha1=%s | ts=2026-12-24' % hash_,
                      regi_proba='-')

        def fut(r):
            ut = csere_fajl(g, [r], oszlopok=B.CSERE_OSZLOPOK + ('regi_proba', 'cella_hash'))
            return cli(g, 'beolvaszt', ut, '--lanc', 'kieses', '--ir', env=env)

        def lista(*sorok):
            ut = _ir(g, B.KIESES_LISTA_UT, [_sor(*B.KIESES_OSZLOPOK)] + [_sor(*x) for x in sorok])
            B.KIESES_LISTA_SHA1 = hashlib.sha1(B.fajl_bajtok(ut)).hexdigest()

        eredeti = B.KIESES_LISTA_SHA1
        jo = (B.FORDITASOK, k, '1/1', h, 'b.json')
        try:
            elotte = pillanat(g)
            kod, ki = fut(sor())                                    # nincs lista: ma sem megy át
            var(kod, ki, 1)
            assert 'egytanus=1' in ki and pillanat(g) == elotte, ki
            lista((B.FORDITASOK, k, '1/1', h, 'mas.json'))         # a listán más tanúfájl áll
            elotte = pillanat(g)
            kod, ki = fut(sor())
            var(kod, ki, 1)
            assert 'egytanus=1' in ki and pillanat(g) == elotte, ki
            lista(jo)
            elotte = pillanat(g)
            for vart, r in (('kieses_jel', sor('bdb […], magyar')),                    # írásjelet is beszúr
                            ('kieses_jel', sor('bdb […] magyarul')),                   # szót változtat
                            ('kieses_jel', sor('bdbmagyar […]')),                      # szóközt vesz el
                            ('kieses_jel', sor(q='bdb magyar')),                       # az idézetben nincs idegen szó
                            ('kieses_jel', sor('bdb […] […] magyar')),                 # több jel, mint hiányzó szó
                            ('idezet_nincs_meg', sor(q='bdb %s magyar' % szir)),       # rossz idézet
                            ('elavult', sor(hash_=B.cella_hash('mas szoveg')))):
                kod, ki = fut(r)
                var(kod, ki, 1)
                assert vart + '=1' in ki and pillanat(g) == elotte, '%s helyett: %s' % (vart, ki)
            _ir(g, B.KIESES_LISTA_UT, [_sor(*B.KIESES_OSZLOPOK), _sor(*jo), _sor(*jo)])   # átírt lista
            kod, ki = fut(sor())
            var(kod, ki, 2)
            lista(jo)
            kod, ki = fut(sor())
            var(kod, ki)
            assert cella(g, B.FORDITASOK, k, 'forditas_hu') == 'bdb […] magyar', ki
            kod, ki = cli(g, 'utomeres', naplo_ut(g, 'kieses'), env=env)
            var(kod, ki)
        finally:
            B.KIESES_LISTA_SHA1 = eredeti
    # a helyfüggő próba: a szó a `regi` helyén (a két szomszéd szó között) hiányozzon; máshol állhat
    r = {'regi': ' , ', 'uj': ' […], '}
    assert B.kieses_hely_baj(r, arab, 'x ' + arab + ' , y', len('x ' + arab))
    assert not B.kieses_hely_baj(r, arab, arab + ' x , y', len(arab + ' x'))


def _tart(regi, uj, sorszam='2', elof='1/1'):
    k = 'strong=H0001|sorszam=%s' % sorszam
    return cs(regi, uj, elof=elof, tabla=BSZ_, k=k, mezo='szoveg', tanuk='M1@99.1::%s::igazol::section' % k)


def _tart_repo(g, mintak, en, lemma=_AV):
    """`_rov_repo` a tartalmi cseréhez szükséges mért tanúval."""
    _rov_repo(g, mintak, en=en)
    _mert_repo(g, dict(MAGABAN, nev='M1'))
    _ir(g, 'naplok/M/eredmeny.tsv', [_sor('kulcs', 'alak')]
        + [_sor('strong=H0001|sorszam=%s' % i, 'section') for i in '12'])
    _ir(g, 'konkordancia/Strong_szotar.tsv', [_sor('Strong-szám', 'Szótő'), _sor('H0001', lemma)])
    _git(g, 'add', '-A')
    _git(g, 'commit', '-qm', 'tart')


def _szakasz2(g):
    return cella(g, BSZ_, 'strong=H0001|sorszam=2', 'szoveg')


def test_zf1_mintasor_kotott_alaku():
    """Csak a `minta:<tab>szabály<tab>nyelv<tab>csoport<tab>jo/osszes` sor minta; vegyes vagy más alakú sor nem."""
    jo = _minta('G1', 'angol', '50/50')
    rosszak = ('G1 angol: 45/50, magyar: 50/50', 'G1 angol: 49/50; G2 angol: 50/50',
               'G1 angol nem mérve; 50/50 a G3 magyar mintája', 'G1-G3 angol: 50/50', 'G1 angol: 50/50',
               jo.replace('\t', ' '), jo + '\tx', 'x ' + jo, _minta('G1', 'angolul', '50/50'),
               _minta('G2', 'angol', '50/50'))
    for naplo, vart in [(x, 2) for x in rosszak] + [(jo, 0)]:
        with ideiglenes_repo() as g:
            _rov_repo(g, (('G1', BSZ_, 50, 50),))
            _ir(g, 'naplok/M/minta.md', [naplo])
            _git(g, 'commit', '-qam', 'naplo')
            kod, ki = beolvaszt(g, [_rov(_GER + _ALEF, _ALEF + _GER)], '--ir')
            assert kod == vart and (kod == 0 or 'mintasor' in ki), (naplo, kod, ki)


def test_zf2_uj_lanc_nem_ir_a_korabbi_rovidites_melle():
    """Ha a cella mezőjében másik lánc élő `rovidites_jel` sora áll, új lánc oda nem ír; a másik mezőbe és a sor
    visszavonása után igen."""
    en = 'x ' + _GER + _AV + ' ' + _GER + _Y + ' y'
    elso, masodik = _rov(_GER + _AV, _AV + _GER), _rov(_GER + _Y, _Y + _GER)
    mintak = _MINDEN + tuple((c, F_, 50, 50) for c in ('G1', 'G3', 'JAHVE'))
    with ideiglenes_repo() as g:
        _rov_repo(g, mintak, en=en, hu=en)
        _lemma(g, '\u05d0\u05d1\u05d2')
        var(*beolvaszt(g, [elso], '--ir'))
        _git(g, 'add', '-A')
        _git(g, 'commit', '-qm', 'l1')
        elotte = pillanat(g)
        kod, ki = beolvaszt(g, [masodik], '--ir', lanc='l2')
        assert kod == 2 and 'l1-00001' in ki, (kod, ki)
        assert pillanat(g) == elotte
        var(*beolvaszt(g, [_rov(_GER + _AV, _AV + _GER, tabla=F_)], '--ir', lanc='l3'))
        _git(g, 'add', '-A')
        _git(g, 'commit', '-qm', 'l3')
        var(*cli(g, 'visszavon', naplo_ut(g), 'l1-00001', '--indok', 'x', '--ir'))
        _git(g, 'commit', '-qam', 'vissza')
        var(*beolvaszt(g, [elso], '--ir', lanc='l2'))


def test_zf3_geres_sorszam_eltolasa():
    """Ha a lánc egy tartalmi cseréje gerest töröl, egy másik betesz (a darabszám egyezik), a mezőbe nem ír rövidítőjelet."""
    en = 'sec ' + _GER + '\u05d2, x ' + _GER + _AV + ' ' + _GER + _Y + ' y; end'
    with ideiglenes_repo() as g:
        _tart_repo(g, _MINDEN, en, lemma='\u05d0\u05d1\u05d2')
        var(*beolvaszt(g, [_tart('sec ' + _GER + '\u05d2', 'sec \u05d2'), _tart('end', 'end ' + _GER + '\u05d2')], '--ir'))
        for sor in (_rov(_GER + _AV, _AV + _GER), _rov(_GER + _Y, _Y + _GER)):
            kod, ki = beolvaszt(g, [sor], '--ir')
            assert kod == 1 and 'alaki_nem_szabaly' in ki, (kod, ki)
    # a helyben maradó geres melletti tartalmi csere nem tilt
    with ideiglenes_repo() as g:
        _tart_repo(g, _MINDEN, 'sec x ' + _GER + _ALEF + ' y')
        var(*beolvaszt(g, [_tart('sec', 'Sec'), _rov(_GER + _ALEF, _ALEF + _GER)], '--ir'))
    assert not A.geres_mozdult(_GER + 'ab', _GER + 'ac') and A.geres_mozdult(_GER + 'ab', 'ab' + _GER)


def test_zf4_x1_a_lap_szabalyaval():
    """Az X1 a lap mintáját nézi: a geres előtti és utáni jel mellett sem lesz a hely G2."""
    en = 'x ' + _ALEF + ' ' + _GER + '\u05d1' + _GER + ' y'
    with ideiglenes_repo() as g:
        _rov_repo(g, _MINDEN, en=en)
        kod, ki = beolvaszt(g, [_rov(_ALEF + ' ' + _GER, _ALEF + _GER + ' ')], '--ir')
        assert kod == 1 and 'alaki_nem_szabaly' in ki, (kod, ki)
    assert A.rovidites_helyek(en, {'\u05d0\u05d1'})[0][0] == 'X1'


def test_zf5_g0_naploja_nem_kaputabla():
    """A G0 ítélet naplója csak a naplok/ alatti, követett fájl lehet."""
    en = 'x ' + _ALEF + _Y + '\u05d1\u05bf ' + _GER + _Y + '\u05ea v'
    _cs, s, v, uj, _tanu = A.rovidites_helyek(en, {'\u05d1\u05d9\u05ea'})[0]
    sor = [BSZ_, 'strong=H0001|sorszam=2', 'szoveg', '1/1', en[s:v], uj, 'igazolt']
    fej = _sor('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'itelet', 'naplo')
    for naplo, koveti, vart in ((_ITELET_UT, True, 1), (B.ALAKI_MINTAK_UT, True, 1), ('dontesek/g0.md', True, 1),
                                ('naplok/M/g0.md', False, 1), ('naplok/M/g0.md', True, 0)):
        with ideiglenes_repo() as g:
            _rov_repo(g, (), en=en)
            _lemma(g, '\u05d1\u05d9\u05ea')
            _ir(g, _ITELET_UT, [fej, _sor(*sor, naplo)])
            if naplo == B.ALAKI_MINTAK_UT:          # a mintatábla megjegyzésében ott áll a sor
                _ir(g, naplo, ['# x\t' + _sor(*sor), _sor(*B.ALAKI_MINTA_OSZLOPOK)])
            elif naplo != _ITELET_UT:
                _ir(g, naplo, [_sor(*sor)])
            if koveti:
                _git(g, 'add', '-A')
            kod, ki = beolvaszt(g, [_rov(en[s:v], uj)], '--ir')
            assert kod == vart, (naplo, koveti, kod, ki)


def test_zf6_teljes_tanu_a_visszavonas_es_a_csere_utan():
    """A versengő címszó visszaállása (visszavonás) és a címszót elvivő vagy versengőt hozó tartalmi csere megáll, a függő
    sor azonosítójával."""
    gb = '\u05d2\u05d1'
    jo, mintak = _rov(_GER + _ALEF, _ALEF + _GER), (('G1', BSZ_, 50, 50),)
    # visszavonás: a visszaálló címszóval a futam másik szava is lehet rövidítés
    with ideiglenes_repo() as g:
        _tart_repo(g, mintak, 'x ' + _GER + _ALEF + ' \u05d2 y')
        _atir(os.path.join(g, *BSZ_.split('/')), _ROV_FEJ, gb + ' fej')
        _git(g, 'commit', '-qam', 'fej')
        var(*beolvaszt(g, [_tart(gb, _AV, sorszam='1'), jo], '--ir'))
        elotte = pillanat(g)
        kod, ki = cli(g, 'visszavon', naplo_ut(g), 'l1-00001', '--indok', 'x', '--ir')
        assert kod == 2 and 'tanúja' in ki and 'l1-00002' in ki, (kod, ki)
        assert pillanat(g) == elotte
    # tartalmi csere, ugyanazon a láncon és másikon: a címszó elvész
    for lanc, azon in (('l1', 'l1-00003'), ('l2', 'l1-00003')):
        with ideiglenes_repo() as g:
            _tart_repo(g, mintak, 'x ' + _GER + '\u05d2 y')
            var(*beolvaszt(g, [_tart(_AV, gb, sorszam='1'), _rov(_GER + '\u05d2', '\u05d2' + _GER)], '--ir'))
            _git(g, 'add', '-A')
            _git(g, 'commit', '-qm', 'l1')
            elotte = pillanat(g)
            kod, ki = beolvaszt(g, [_tart(gb, _AV, sorszam='1')], '--ir', lanc=lanc)
            assert kod == 2 and 'tanúja' in ki and azon in ki, (lanc, kod, ki)
            assert pillanat(g) == elotte
    # tartalmi csere, amely a futamba versengő szót hoz
    for lanc in ('l1', 'l2'):
        with ideiglenes_repo() as g:
            _tart_repo(g, mintak, 'x ' + _GER + _ALEF + ' y')
            var(*beolvaszt(g, [jo], '--ir'))
            _git(g, 'add', '-A')
            _git(g, 'commit', '-qm', 'l1')
            kod, ki = beolvaszt(g, [_tart(' y', ' \u05d5' + _ALEF + ' y')], '--ir', lanc=lanc)
            assert kod == 2 and 'tanúja' in ki and 'l1-00001' in ki, (lanc, kod, ki)
            var(*beolvaszt(g, [_tart(' y', ' z')], '--ir', lanc=lanc))


@contextlib.contextmanager
def _potlas_repo(regi_hash=None, lista=None):
    """Mesterséges beszúrás: a fordítás a tapadt („firstdicta”) szövegre készült, a beírt alak szóközös. -> (g, ut, sorok, régi, új hash)."""
    koz = TH_EN.replace('first', 'first dicta')
    regi, uj = _h('', TH_EN.replace('first', 'firstdicta')), _h('', koz)
    mentett = T.BESZURASOK, T.FORRAS_HASH_POTLAS, T.MAGYAR_SZOKOZ, T.EGYEB_ZART
    T.BESZURASOK = {('G0001', '1'): hashlib.sha1(b'first\tfirst dicta').hexdigest()}
    T.FORRAS_HASH_POTLAS = {('G0001', '1'): lista or (regi, uj)}
    T.MAGYAR_SZOKOZ, T.EGYEB_ZART = {('G0001', '1'): 1}, T.EGYEB_ZART | {('G0001', 'sz1', 'alfa', 'al fa')}
    try:
        with _th_repo() as (g, ut):
            _ir(g, B.FORDITASOK, [x.replace(_h('', TH_EN), regi_hash or regi) for x in olvas(g, B.FORDITASOK).decode('utf-8').split('\n')[:-1]])
            commit(g)
            sorok = [_th_sor('alfa', 'al fa', 'beszuras_szokoz', 'ATEMELT::egyeb'),
                     _th_sor('first', 'first dicta', 'beszuras', 'ATEMELT::beszuras', 'adat/thayer_szakaszok.tsv', 'szoveg', 'strong=G0001|sorszam=1')]
            yield g, ut, sorok, regi, uj
    finally:
        T.BESZURASOK, T.FORRAS_HASH_POTLAS, T.MAGYAR_SZOKOZ, T.EGYEB_ZART = mentett


def test_zc13_thayer_forras_hash_potlas():
    """A pótló sort a lánc első felvétele írja, zárt listából; idegen régi hash, 15. sor és utólagos sor bukik; visszavonásnál a régi áll vissza."""
    hash_ = lambda g: cella(g, B.FORDITASOK, kulcs('G0001', 'sz1'), 'forras_hash')
    with _potlas_repo() as (g, ut, sorok, regi, uj):
        assert 'szóköze még hiányzik' in _th_terv(g, ut, sorok[1:], 2)[1]
        mezok, _ki = _th_terv(g, ut, sorok)
        _th_jegyzek(g, *mezok)
        var(*_th_beir(g, sorok))
        assert hash_(g) == uj
        n = B.Naplo.olvas(ut)
        potlo = [s for s in n.sorok if s['ok'] == M.HASH_POTLAS]
        assert len(potlo) == 1 and potlo[0] is n.sorok[-1] and (potlo[0]['regi'], potlo[0]['uj']) == (regi, uj), potlo
        _at_mer(g, 0, ut=ut)
        commit(g)
        a = B._sajat_visszajatszas(g, n)
        for p, resz in ((dict(potlo[0], kulcs=kulcs('G0001', 'sz2')), 'nem a zárt lista'), (potlo[0], 'nem a cella mai értéke'),
                        (dict(potlo[0], ok=M.METAADAT), 'csak Thayer-fordítás'), (dict(potlo[0], mezo='megjegyzes'), 'csak Thayer-fordítás')):
            try:
                a.potlo_lep(p)
                raise AssertionError('a pótló sor átment: %s' % resz)
            except B.Hiba as e:
                assert resz in str(e), (resz, e)
        eredeti = B.fajl_bajtok(ut)                             # utólag írt pótló sor
        with open(ut, 'wb') as f:
            f.write(n.bovitve([dict(potlo[0], azon=B.azonosito(TP.lanc, len(n.sorok) + 1))]).bajtok)
        _at_mer(g, 1, 'csak a rögzített átemelt naplóban', ut=ut)
        with open(ut, 'wb') as f:
            f.write(eredeti)
        var(*cli(g, 'visszavon', ut, next(s['azon'] for s in n.sorok if s['ok'] == 'beszuras'), '--indok', 'teszt', '--ir'))
        assert hash_(g) == regi                                 # a magyar a beszúrt szöveget hordozza: elavultnak kell látszania
        _at_mer(g, 0, ut=ut)
    idegen = 'f' * 40
    with _potlas_repo(regi_hash=idegen) as (g, ut, sorok, _r, uj):          # más, valóban elavult hash a zárt lista helyén
        assert 'nem a cella mai értéke' in _th_terv(g, ut, sorok, 2)[1]
    with _potlas_repo(regi_hash=idegen, lista=(idegen, _h('', TH_EN.replace('first', 'first dicta')))) as (g, ut, sorok, _r, uj):
        assert 'visszacserélésével nem áll elő' in _th_terv(g, ut, sorok, 2)[1]
    lista = T.FORRAS_HASH_POTLAS
    assert len(lista) == 14 and set(lista) == set(T.BESZURASOK) - {('G5132', '5')} and set(T.MAGYAR_SZOKOZ) < set(lista) and sorted(T.MAGYAR_SZOKOZ.values()) == [1, 1, 1, 1, 1, 4]
    regi, uj = lista['G1100', '4']
    assert T.potlas_baj('G1100', '4', regi, uj, uj, regi, 1) is None
    for args, resz in ((('G3778', '4', regi, uj, uj, regi, 1), 'nem a zárt lista'), (('G5132', '5', regi, uj, uj, regi, 1), 'nem a zárt lista'),
                       (('G1100', '4', idegen, uj, uj, idegen, 1), 'nem a zárt listáé'), (('G1100', '4', regi, uj, idegen, regi, 1), 'mai SHA-1'),
                       (('G1100', '4', regi, uj, uj, None, 1), 'nem áll elő'), (('G1100', '4', regi, uj, uj, regi, 0), 'szóköze')):
        assert resz in (T.potlas_baj(*args) or ''), (args, resz)


def test_zc14_thayer_ures_zarojel():
    """Üres zárójelbe írt „[…]”: a kapu a nyers lexikonból igazolja; minden más bukik."""
    import sqlite3
    jel, hu, en, ok = '[\u2026]', B.FORDITASOK, 'adat/thayer_szakaszok.tsv', 'ures_zarojel'
    th = (('THAYER', 'G1941', '(from Joe 2:32 ())'),)
    ures, tele = (lambda s: 'x (from Joe 2:32 ()) y'), (lambda s: 'x (from Joe 2:32 (3:5)) y')

    def baj(regi, uj, nyers=ures, tanuk=th, tabla=hu, k='G1941', ok_=ok, osztaly='kiesesjel'):
        return T.tartalom_baj(osztaly, tabla, {'strong': k, 'jelentes_szam': 'sz7', 'sorszam': '7'}, ok_, regi, uj, tanuk, nyers=nyers)
    assert baj('Joe 2:32 ()', 'Joe 2:32 (%s)' % jel, tabla=en) is None
    for r in ('Jóel 2:32 ()', 'Jóel 2:32-ből ()', 'Jóel 2:32 nyomán ()'):
        assert baj(r, r[:-1] + jel + ')') is None, r
    r, u = 'Jóel 2:32 ()', 'Jóel 2:32 (%s)' % jel
    for args, kw in ((('Jóel 2:32 (3:5)', 'Jóel 2:32 (%s)' % jel), {}), (('Jóel 2:32 (3)', u), {}),                # nem üres zárójel
                     ((r, u), dict(nyers=tele)), ((r, u), dict(nyers=lambda s: 'x Joe 2:32 y')), ((r, u), dict(nyers=lambda s: None)),
                     ((r, u), dict(nyers=lambda s: 'Joe 2:32 (<TOPIC:x>)')), ((r, u), dict(nyers=lambda s: 'Joe 2:32 () és Joe 2:32 (3:5)')),
                     ((r, 'Jóel 2:32'), {}), ((r, 'Jóel 2:32 ' + jel), {}), ((r, 'Jóel 2:32 (3:5)'), {}),        # a zárójel törlése, pótlás
                     ((r, u + ' x'), {}), (('Zsolt 2:32 ()', 'Zsolt 2:32 (%s)' % jel), {}), (('Jóel 2:27 ()', 'Jóel 2:27 (%s)' % jel), {}),
                     ((r, u), dict(tanuk=())), ((r, u), dict(tanuk=(('THAYER', 'G0001', 'Joe 2:32 ()'),))),
                     ((r, u), dict(ok_='jel')), ((r, u), dict(osztaly='zarojel'))):
        assert baj(*args, **kw), (args, kw)
    with _at_repo() as (g, ut):                                 # más lánc
        s = dict(B.Naplo.olvas(ut).sorok[0], regi=r, uj=u, ok=ok, tanuk='ATEMELT::kiesesjel ;; THAYER::G1941::nem_dont::(from Joe 2:32 ())')
        for lanc in (M.LANC, 'l1'):
            assert not B.tanu_itelet(dict(s, lanc=lanc), B.Jegyzek.betolt(g), g)[0], lanc
        os.makedirs(os.path.join(g, 'konkordancia', 'lexikonok_nyers'), exist_ok=True)
        c = sqlite3.connect(os.path.join(g, *T.NYERS_LEXIKON.split('/')))
        c.execute('CREATE TABLE Lexicon (Topic TEXT, Definition TEXT)')
        c.execute('INSERT INTO Lexicon VALUES (?, ?)', ('G7', '<p>a <ref onclick="x">Joe 2:32</ref> () b (<TOPIC:y>)</p>'))
        c.commit()
        c.close()
        assert T.nyers_szocikk(g, 'G0007') == 'a Joe 2:32 () b (<TOPIC:y>)' and T.nyers_szocikk(g, 'G0008') is None
    # a valódi nyers forrás mind a 12 helyen üres
    for strong, cv in (('G0129', '2:31'), ('G1399', '2:29'), ('G1400', '2:29'), ('G1401', '2:29'), ('G1510', '2:28'), ('G1510', '2:32'),
                       ('G1565', '2:29'), ('G1941', '2:32'), ('G2016', '2:31'), ('G2250', '2:31'), ('G2586', '2:30'), ('G4982', '2:32')):
        assert 'Joe %s ()' % cv in T.nyers_szocikk(GYOKER, strong), (strong, cv)


def test_x_thayer_potlas():
    """DT-F241dmi: a Thayer-pótlás egyetlen tanúja a nyers lexikon; csak pótolhat, és csak a Thayer-szakaszon meg a fordításán számít."""
    class J:
        gyoker = 'teszt'

    ek, hk = 'strong=G0007|sorszam=2', 'szotar=Thayer|strong=G0007|entry_id=G7|jelentes_szam=sz2|mezo=forditas_hu'
    idezet = 'πρωι, followed by a genitive (§ 414), Mar'

    def sor(tabla=B.THAYER.SZAKASZOK, mezo='szoveg', kulcs_=ek, regi='πρωι Mar', uj=idezet, indok='DT-F241dmi'):
        return dict(tabla=tabla, mezo=mezo, kulcs=kulcs_, regi=regi, uj=uj, indok=indok)

    def itelet(s, tetel=None):
        return B.engedely_itelet(s, tetel or (B.LEXIKON_TANU, 'G0007', 'igazol', idezet), J())
    eredeti = B.THAYER.nyers_szocikk
    B.THAYER.nyers_szocikk = lambda gy, st: {'G0007': 'a πρωι<, followed by a genitive (§ 414), Mar 16:2 B. D. <TOPIC:Rain>)'}.get(st)
    try:
        assert B.THAYER.lexikon_szoveg('teszt', 'G0007').endswith('Mar 16:2 B. D. Rain)')
        magyar = sor(B.FORDITASOK, 'forditas_hu', hk, 'πρωι Mk', 'πρωι, utána birtokos eset (§ 414), Mk')
        modell = sor(B.FORDITASOK, 'modell', hk, 'claude-a', 'claude-a; claude-b (kiegészítés)')
        for s in (sor(), magyar, modell):
            assert itelet(s) == (True, 'rendben'), itelet(s)
        for s, tetel in (
                (sor(uj='πρωι, followed by the genitive (§ 414), Mar'), None),                    # nem betűre a lexikoné
                (sor(regi='πρωι, elvett Mar'), None),                                             # a régiből elvesz
                (dict(magyar, uj='πρωι, utána birtokos eset (§ 415), Mk'), None),                 # idegen szám
                (dict(magyar, uj='πρωι, ὀψέ (§ 414), Mk'), None),                                 # idegen görög szó
                (dict(modell, uj='claude-b (kiegészítés)'), None), (dict(modell, uj='claude-a; más'), None),
                (dict(sor(), indok='döntésszám nélkül'), None),
                (sor(), (B.LEXIKON_TANU, 'G0008', 'igazol', idezet)), (sor(), (B.LEXIKON_TANU, 'G0007', 'nem_dont', idezet)),
                (sor(), ('SEFARIA_BDB', 'b.json', 'igazol', idezet)),                              # más tanú itt nem számít
                (dict(magyar, kulcs=hk.replace('Thayer', 'BDB')), None),                          # a BDB-n ez a tanú nem számít
                (sor(), (B.LEXIKON_TANU, 'G0007', 'igazol', 'nincs a szócikkben'))):
            jo, ok = itelet(s, tetel)
            assert not jo and ok.split(':')[0] in ('nev_engedely', 'idezet_nincs_meg'), (s, tetel, ok)
    finally:
        B.THAYER.nyers_szocikk = eredeti

    class A:
        def __init__(self, szoveg):
            self.tablak, self.sz = self, szoveg

        def tabla(self, _ut):
            return self

        def keres_mind(self, k):
            assert k == dict(strong='G0007', sorszam='2'), k
            return [0]

        def cella(self, _i, _o):
            return self.sz
    par = dict(magyar, indok='DT-F241dmi; angol_par=„%s”' % idezet)
    tetel = (B.LEXIKON_TANU, 'G0007', 'igazol', idezet)
    assert B.engedely_hely_baj(par, tetel, A('a %s 16:2' % idezet), None) is None
    assert 'angol pár' in B.engedely_hely_baj(par, tetel, A('a πρωι Mar 16:2'), None)              # az angol még nincs pótolva
    assert 'angol_par' in B.engedely_hely_baj(magyar, tetel, A(idezet), None)
    assert B.engedely_hely_baj(sor(), tetel, None, None) is None


def test_x_nev_engedely():
    """DT-F241dkz: név szerinti engedély: csak a rögzített lista betűre azonos sora megy át, és csak ha a tanúidézet a cserét hordozza."""
    arab = '\u0635\u064e\u063a\u064e\u0627'
    k = kulcs('H0001', 'sz1', 'BDB')
    ut_l = 'eszkozok/beolvaszto/nev_engedely/teszt.tsv'
    magyar, angol = 'bdb arab […] szó magyar', 'bdb Arabic word section'
    with ideiglenes_repo() as g:
        _ir(g, BSZ_, [_sor('strong', 'sorszam', 'jel', 'szoveg'), _sor('H0001', '1', '', angol)])
        t = B.Tabla(B.FORDITASOK, B.fajl_bajtok(os.path.join(g, *B.FORDITASOK.split('/'))))
        t.ir(t.keres(k), 'forditas_hu', magyar)
        with open(os.path.join(g, *B.FORDITASOK.split('/')), 'wb') as f:
            f.write(t.bajtok())
        _ir(g, 'sefaria/b.json', ['[{"parent_lexicon": "BDB Dictionary", "headword": "x", "strong_numbers": ["2"], "content": {"senses": '
                                  '[{"definition": "bdb Arabic word section; cf. Arabic %s other"}]}}]' % arab])
        _ir(g, B.DICT_BDB_UT, ['[{"top": "H0001", "def": "bdb <i>Arabic</i>&#x200E; word section"}, {"top": "H0002", "def": "x Arabic word"}]'])
        _git(g, 'add', '-A')
        _git(g, 'commit', '-q', '-m', 'teszt')
        env = {'PARDES_TANU_BDB': os.path.join(g, 'sefaria')}
        h = B.cella_hash(magyar)

        def sor(regi='arab […] szó', uj='arab szó', tanu='SEFARIA_BDB::b.json::igazol::bdb Arabic word', par='bdb Arabic word',
                dontes='DT-F241dkz', hash_=h):
            return dict(cs(regi, uj, k=k, tanuk=tanu, cella_hash=hash_, regi_proba='-',
                           proveniencia='scope=teszt | forras=teszt | elofordulas=1/1 | cella_sha1=%s | ts=2026-12-27' % hash_),
                        indok='hamis jel (%s); angol_par=„%s”' % (dontes, par))

        def fajl(r):
            return csere_fajl(g, [r], oszlopok=B.CSERE_OSZLOPOK + ('regi_proba', 'cella_hash'))

        def fut(r, engedve=True):
            ut = fajl(r)
            if engedve:             # a lista maga a cserefájl
                with open(ut, 'rb') as f:
                    b = f.read()
                cel = os.path.join(g, *ut_l.split('/'))
                os.makedirs(os.path.dirname(cel), exist_ok=True)
                with open(cel, 'wb') as f:
                    f.write(b)
                B.ENGEDELY_LISTAK = ((ut_l, B.engedely_lenyomat(b)),)
            elotte = pillanat(g)
            kod, ki = cli(g, 'beolvaszt', ut, '--lanc', 'nev', '--ir', env=env)
            return kod, ki, pillanat(g) == elotte

        eredeti = B.ENGEDELY_LISTAK
        dict_ = 'DICT_BDB::H0001::igazol::bdb Arabic word'
        try:
            B.ENGEDELY_LISTAK = ()
            for r, vart in ((sor(), 'egytanus'), (sor(tanu=dict_), 'tanu_ismeretlen')):       # engedély nélkül semmi nem változott
                kod, ki, all_ = fut(r, engedve=False)
                var(kod, ki, 1)
                assert vart + '=1' in ki and all_, ki
            for vart, r in (
                    ('nev_engedely', sor(uj='arab szól')),                                    # nem csak jelet töröl, héber szót sem ír
                    ('nev_engedely', sor(tanu='SEFARIA_BDB::b.json::igazol::cf. Arabic %s other' % arab)),    # ott kiesett szó áll
                    ('nev_engedely', sor(tanu='SEFARIA_BDB::b.json::igazol::word section')),  # nem mutatja a nyelvnevet
                    ('nev_engedely', sor(tanu='SEFARIA_BDB::b.json::nem_dont::bdb Arabic word')),
                    ('idezet_nincs_meg', sor(tanu='SEFARIA_BDB::b.json::igazol::bdb Arabic worm')),
                    ('nev_engedely', sor(par='Arabic nincs ilyen')),                          # az angol pár nem így áll
                    ('nev_engedely', sor(dontes='döntésszám nélkül')),
                    ('nev_engedely', sor(tanu='DICT_BDB::H0002::igazol::x Arabic word')),     # idegen szócikk
                    ('idezet_nincs_meg', sor(tanu='DICT_BDB::H0001::igazol::x Arabic word')),
                    ('elavult', sor(hash_=B.cella_hash('mas szoveg')))):
                kod, ki, all_ = fut(r)
                var(kod, ki, 1)
                assert vart + '=1' in ki and all_, '%s helyett: %s' % (vart, ki)
            fut(sor(uj='arab szól'))                                    # a lista mást enged, mint a cserefájl
            kod, ki, all_ = fut(sor(), engedve=False)
            var(kod, ki, 1)
            assert 'egytanus=1' in ki and all_, ki
            B.ENGEDELY_LISTAK = ((ut_l, '0' * 40),)                     # átírt lista
            kod, ki, all_ = fut(sor(), engedve=False)
            var(kod, ki, 2)
            assert all_, ki
            lista = os.path.join(g, *ut_l.split('/'))
            for tanu in (sor()['tanuk'], dict_):                        # DictBDB: a szónak nincs Sefaria-szócikke
                kod, ki, _a = fut(sor(tanu=tanu))
                var(kod, ki)
                assert cella(g, B.FORDITASOK, k, 'forditas_hu') == 'bdb arab szó magyar', ki
                kod, ki = cli(g, 'utomeres', naplo_ut(g, 'nev'), env=env)
                var(kod, ki)
                with open(lista, 'rb') as f:
                    b = f.read()
                # a számkiosztás a listát átírja, a lánc naplóját nem; a lista más szavának átírása viszont bukás
                for regi_, uj_, vart in ((b'DT-F241dkz', b'DT1270', 0), (b'hamis jel', b'mas jel', 1), (b'DT-F241dkz', b'-', 1)):
                    atirt = b.replace(regi_, uj_)
                    assert atirt != b
                    with open(lista, 'wb') as f:
                        f.write(atirt)
                    B.ENGEDELY_LISTAK = ((ut_l, B.engedely_lenyomat(atirt)),)
                    kod, ki = cli(g, 'utomeres', naplo_ut(g, 'nev'), env=env)
                    var(kod, ki, vart)
                B.ENGEDELY_LISTAK = ()                                  # az engedély visszavonása a beírt sort is bukássá teszi
                kod, ki = cli(g, 'utomeres', naplo_ut(g, 'nev'), env=env)
                var(kod, ki, 1)
                _git(g, 'checkout', '-q', '--', '.')
                _git(g, 'clean', '-qfd')
        finally:
            B.ENGEDELY_LISTAK = eredeti
        _ir(g, 'sefaria/c.json', ['[{"parent_lexicon": "BDB Dictionary", "headword": "y", "strong_numbers": ["1"], "content": {}}]'])
        j = B.Jegyzek.betolt(g)
        regi_env = os.environ.get('PARDES_TANU_BDB')
        os.environ['PARDES_TANU_BDB'] = env['PARDES_TANU_BDB']
        try:                                                            # van szócikk: a DictBDB nem elég
            baj = B.engedely_hely_baj(sor(tanu=dict_), B.tanu_bont(dict_)[0], None, j)
            assert baj and 'Sefaria-szócikke' in baj, baj
            _ir(g, BSZ_, [_sor('strong', 'sorszam', 'jel', 'szoveg'), _sor('H0001', '1', '', angol), _sor('H0001', '2', '', 'x bdb Arabic word y')])
            sef, all_ = B.tanu_bont(sor()['tanuk'])[0], B.Allapot(B.Tablak(g))
            assert B.engedely_hely_baj(sor(), sef, all_, j) is None                                    # `sz1`: csak a saját szakasza számít
            t_ = dict(sor(), kulcs=kulcs('H0001', 'teljes', 'BDB'))
            assert 'angol pár' in B.engedely_hely_baj(t_, sef, all_, j)                                # `teljes`: két szakaszban is áll
            _ir(g, BSZ_, [_sor('strong', 'sorszam', 'jel', 'szoveg'), _sor('H0001', '1', '', 'x'), _sor('H0001', '2', '', angol)])
            assert B.engedely_hely_baj(t_, sef, B.Allapot(B.Tablak(g)), j) is None
        finally:
            os.environ.pop('PARDES_TANU_BDB') if regi_env is None else os.environ.__setitem__('PARDES_TANU_BDB', regi_env)


def test_x_nev_engedely_egytanus_helyek():
    """A két lap egytanús helyeinek alakja: az `uj` héber szavai és jelei sorban az idézetéi (DT-F241dky)."""
    a, b, szir = '\u05d0\u05b7\u05d1', '\u05d2\u05b8\u05d3', '\u072b\u0712'

    class J:
        def idezet_megvan(self, *_a):
            return True

    def baj(regi, uj, idezet):
        s = {'tabla': BSZ_, 'kulcs': 'strong=H0001|sorszam=1', 'mezo': 'szoveg', 'regi': regi, 'uj': uj, 'indok': 'DT-F241dky'}
        return B.engedely_itelet(s, ('SEFARIA_BDB', 'b.json', 'igazol', idezet), J())

    assert baj('%s %s,' % (b, a), '%s, %s' % (a, b), 'x %s, %s y' % (a, b))[0]                                  # két szó rendje
    assert not baj('%s %s,' % (b, a), '%s, %s' % (a, b), 'x %s, %s y' % (b, a))[0]                              # az idézet mást mond
    assert not baj('%s %s,' % (b, a), '%s, %s' % (a, b), 'x %s y' % a)[0]
    assert baj('%s, ( of)' % a, '%s, […] ([…] of)' % a, '%s, %s (assim. of %s)' % (a, szir, szir))[0]           # két kiesett szó jele
    assert not baj('%s, ( of)' % a, '%s, […] ([…] of)' % a, '%s, %s (assim.)' % (a, szir))[0]
    assert not baj('abc', 'abd', 'abd')[0]                                                                       # sem jel, sem héber szó


def test_x_nev_engedely_lenyomat_szamkiosztas():
    """A számkiosztás (DT-F… -> végleges szám) nem avultatja el a listát; bármi más igen."""
    b = 'a\tb\nx (DT-F241dkz)\ty\n'.encode()
    assert B.engedely_lenyomat(b) == B.engedely_lenyomat(b'# DT-F241dkz\n' + b.replace(b'DT-F241dkz', b'DT1301'))
    assert B.engedely_lenyomat(b) != B.engedely_lenyomat(b.replace(b'x', b'z'))


def test_x_nev_engedely_eles_lista():
    """Az éles listák lenyomata a kódban rögzített; minden sorukban döntésszám és egyetlen tanú áll."""
    for ut, vart in B.ENGEDELY_LISTAK:
        b = B.fajl_bajtok(os.path.join(GYOKER, *ut.split('/')))
        assert b is not None and B.engedely_lenyomat(b) == vart, ut
        for r in B.tsv_sorok(b, B.CSERE_OSZLOPOK, ut, B.CSERE_ZARO):
            assert B._ENGEDELY_DONTES_RX.search(r['indok']) and len(B.tanu_bont(r['tanuk'])) == 1, r['kulcs']


def test_y_geres_index_a_teljes_bejarassal_egyezik():
    """A cellánkénti index ugyanazt adja, mint a régi, minden soron végigmenő meghatározás, visszavont sor mellett is."""
    cellak = [(F_, i, 'forditas_hu') for i in range(4)]
    g_ = A.GERES
    sorok = [('a', 0, 'JO', 'x' + g_, 'x'), ('b', 1, 'JO', 'y', 'z'), ('c', 2, 'ALAKI::nevalak', 'x' + g_, 'x'),
             ('d', 0, 'JO', 'y', 'z'), ('e', 1, 'JO', 'q', 'q' + g_)]

    def regi(a, ck):
        return any(k == ck and x not in a.visszavont and A.szabaly_neve(s['tanuk']) is None
                   and A.geres_mozdult(s['regi'], s['uj']) for x, (s, k, _kivett) in a.sorok.items())

    a = B.Allapot(None)
    for azon, i, tanuk, r, u in sorok:                  # a `lep` két írása
        a.sorok[azon] = ({'tanuk': tanuk, 'regi': r, 'uj': u}, cellak[i], [])
        a.cella_sorok[cellak[i]].append(azon)
    for visszavont, vart in ((set(), [True, True, False, False]), ({'a'}, [False, True, False, False]),
                             ({'a', 'e'}, [False, False, False, False])):
        a.visszavont = visszavont
        assert [a._geres_mozdult(c) for c in cellak] == [regi(a, c) for c in cellak] == vart, visszavont
    # a valódi léptetőn is: az index a `sorok`-kal együtt töltődik
    with ideiglenes_repo() as g:
        var(*beolvaszt(g, [cs('beta', 'be' + A.GERES + 'ta'), cs('masik', 'MASIK', k=kulcs('G0001', 'sz2'))], '--ir'))
        naplo = B.Naplo.olvas(naplo_ut(g))
        a = B.visszajatssz(B.Allapot(B.Tablak(g, B.git_olvaso(g, naplo.alap))), naplo.sorok)
        assert {k: v for k, v in a.cella_sorok.items()} == {
            c: [x for x, (_s, k, _kv) in a.sorok.items() if k == c] for _s, c, _kv in a.sorok.values()}, a.cella_sorok
        assert [a._geres_mozdult(c) for c in a.cella_sorok] == [True, False]


def test_y_idegen_sorindex_naplonkent_egyszer_es_lustan():
    with ideiglenes_repo() as g:
        alap = _git(g, 'rev-parse', 'HEAD')
        var(*beolvaszt(g, [cs('beta', 'BETA'), cs('gamma', 'GAMMA')], '--ir'))
        commit(g)
        var(*beolvaszt(g, [cs('delta', 'DELTA'), cs('epsilon', 'EPSILON')], '--ir', lanc='l2'))
        commit(g)
        eredeti, hivasok = B._sorindexek, []
        B._sorindexek = lambda gy, n: hivasok.append(n.lanc) or eredeti(gy, n)
        try:
            assert B.idegen_hatasok(g, naplo_ut(g, 'l3'), alap, {'adat/thayer_szakaszok.tsv'}) == {} and not hivasok, hivasok
            assert B.idegen_hatasok(g, naplo_ut(g, 'l3'), alap, {F_})
            assert sorted(hivasok) == ['l1', 'l2'], hivasok
        finally:
            B._sorindexek = eredeti


def test_y_iteletnaplo_ls_files_egyszer():
    with ideiglenes_repo() as g:
        ut = 'naplok/itelet.md'
        _ir(g, ut, ['elotte', 'a\tb', 'utana'])
        _git(g, 'add', ut)
        eredeti, hivasok = B._git, []
        B._git = lambda gy, *args: hivasok.append(args) or eredeti(gy, *args)
        try:
            a = B.Allapot(B.Tablak(g))
            for _ in range(3):
                assert '\ta\tb\t' in a._itelet_naplo(ut) and '\tb\tutana\t' not in a._itelet_naplo(ut)
                assert a._itelet_naplo('naplok/nincs.md') is None
        finally:
            B._git = eredeti
        assert [x[-1] for x in hivasok if x[0] == 'ls-files'] == [ut, 'naplok/nincs.md'], hivasok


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
    mind = {n: f for n, f in sorted(globals().items()) if n.startswith('test_') and callable(f)}
    ismeretlen = [x for x in argv if x not in mind]
    if ismeretlen:
        print('ismeretlen kapcsoló vagy tesztnév: %s' % ' '.join(ismeretlen), file=sys.stderr)
        return 2
    tesztek = [(n, f) for n, f in mind.items() if not argv or n in argv]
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
