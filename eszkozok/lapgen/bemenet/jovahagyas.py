"""lapgen.bemenet.jovahagyas — a szerzői jóváhagyás frissessége kiadás módban (GK-27, T9; N221, DT933 (1)).

A szerző jóváhagyása a lap egy változatára szól (`adat/lap_atnezesek.tsv`, SEMA 2.48: `lap_commit`), és tartalmilag
a kézi prózára és a motívum adatára (DT933 (1)). A frissesség három esete:

- **friss** — egy érvényes átnézés `lap_commit`-ja a lap (`lexikon/<ID>_TUDOMANYOS.md`) mai utolsó commitja, és a
  motívum kézi bemeneteinek lenyomata abban a commitban és ma azonos (a lap még a jóváhagyott, de a kézi próza vagy
  az adat a munkafán azóta változhatott: akkor elavult);
- **csak generált változás** — a lap azóta változott, de a jóváhagyás tárgya nem: a motívum kézi bemeneteinek
  lenyomata (`konfig.JOVAHAGYAS_BEMENETEK`: a kézi forrás egésze, az adattáblák motívumsorai és minden motívumra
  szóló `*` soraik, D20 (2)) a jóváhagyott
  commitban és ma azonos. Ez új nézést nem kér, csak változásjegyzék-sort (a kiadás sora, `kiadasok.tsv`; a
  kiadott lap új kiadás nélküli változását az E28 őrzi);
- **elavult** — a kézi próza vagy a motívum adata a jóváhagyott változat óta változott: új nézés kell.

Érvényes átnézés-sor (SEMA 2.48): `ki` = `felhasználó`, nem üres `idezet`, és a `lap_commit` őse a mai HEAD-nek; több
ilyen sor közül a legutóbbi (dátum, azonos napon a táblabeli sorrend szerint).

A git-olvasás és a lenyomat nem tartalmi olvasás: nem kerül az olvasási naplóba (a frissességi kapuk mintájára,
`bemenet/frissesseg.py`). Csak kiadás módban fut; munka módban a mondat a korábbi változatot mondja, git nélkül.

GK27-HIANY-ELFEDES: ha a jegyzék valamely jóváhagyási útvonala (átnevezett vagy elírt fájl) a munkafán nem áll, akkor
a lenyomat mindkét oldalon ugyanazt az üres értéket adná, és a bemenet csendben kiesne a jóváhagyás tárgyából. Ez
mostantól kapubukás (`hianyzo_utvonalak`, a `frissesseg()` elején); a git-olvasás (`Git.tartalom`) és a munkafa-olvasó
(`_munkafa_olvaso`) csak a valóban nem létező útvonalra ad `None`-t, minden más hiba (git-hiba, dekódolási hiba)
`BemenetHiba`.
"""
import hashlib
import subprocess

from lapgen import konfig
from lapgen.bemenet.jegyzek import ID_HELYORZO, JEGYZEK_UTVONAL, BemenetHiba

from lapgen.ertekek import Frissesseg, Jovahagyas  # noqa: F401  (a fogyasztók `jovahagyas_be.` néven érik el)

_ATNEZES_OSZLOPOK = ('id', 'lap_commit', 'datum', 'ki', 'idezet')
_COMMIT_MIN = 7


def lap_utvonal(motivum):
    return '%s/%s_%s.md' % (konfig.CEL_NEV, motivum.kod, konfig.NEZET_TUDOMANYOS)


class Git:
    """A repó git-olvasása (csak olvas). A teszt hamis olvasót adhat helyette (ugyanezzel a négy metódussal)."""

    def __init__(self, gyoker):
        self.gyoker = gyoker

    def _git(self, *args):
        try:
            return subprocess.run(('git', '-C', self.gyoker) + args, capture_output=True, check=False)
        except OSError as e:
            raise BemenetHiba('GK-27: a git nem futtatható (%s): a jóváhagyás frissessége nem mérhető' % e) from None

    def utolso_commit(self, utvonal):
        r = self._git('log', '-1', '--format=%H', '--', utvonal)
        if r.returncode != 0:
            raise BemenetHiba('GK-27: git log hiba (%s): %s' % (utvonal, r.stderr.decode('utf-8', 'replace').strip()))
        return r.stdout.decode('ascii').strip() or None

    def teljes(self, commit):
        """A commit teljes hash-e; None, ha nincs ilyen commit."""
        r = self._git('rev-parse', '--verify', '--quiet', commit + '^{commit}')
        return r.stdout.decode('ascii').strip() if r.returncode == 0 else None

    def ose_a_headnek(self, commit):
        return self._git('merge-base', '--is-ancestor', commit, 'HEAD').returncode == 0

    def tartalom(self, commit, utvonal):
        """A fájl sorvég-normalizált szövege a commitban; None csak akkor, ha a fájl ott nem állt. Minden más hiba
        (nem létező commit, git-hiba, nem UTF-8 tartalom) `BemenetHiba` (GK27-HIANY-ELFEDES).

        A létezést `git ls-tree`-vel kérdezzük, nem `git cat-file -e`-vel: az utóbbi a hiányzó útvonalat és a más
        git-hibát (pl. nem létező commit) ugyanazzal a kilépési kóddal jelzi, így a hibát hiányként nyelné el; az
        `ls-tree` hibánál nem nulla kóddal, hiányzó útvonalnál üres kimenettel tér vissza."""
        r = self._git('ls-tree', '--full-tree', '--name-only', commit, '--', utvonal)
        if r.returncode != 0:
            raise BemenetHiba('GK-27: git ls-tree hiba (%s:%s): %s'
                              % (commit, utvonal, r.stderr.decode('utf-8', 'replace').strip()))
        if not r.stdout.strip():
            return None
        r = self._git('show', '%s:%s' % (commit, utvonal))
        if r.returncode != 0:
            raise BemenetHiba('GK-27: git show hiba (%s:%s): %s'
                              % (commit, utvonal, r.stderr.decode('utf-8', 'replace').strip()))
        try:
            return r.stdout.replace(b'\r\n', b'\n').decode('utf-8')
        except UnicodeDecodeError as e:
            raise BemenetHiba('GK-27: a fájl nem UTF-8 a commitban (%s:%s): %s' % (commit, utvonal, e)) from None


def _motivum_resz(utvonal, szoveg, kod, minden_oszlop=None):
    """A fájl motívumra eső része: az `<ID>`-s útvonalnál (a motívum saját fájlja) az egész; táblánál a fejléc (az első
    nem `#` sor) és azok a sorok, amelyeknek valamely cellája pontosan a motívum azonosítója. Ha a táblában a
    motívumnak nincs sora (vagy a tábla nem áll), a rész üres: a fejléc csak a motívum soraival együtt jóváhagyás
    tárgya, így egy új tábla (B76, F241.5b) vagy egy fejléc változása nem avultatja el a sor nélküli motívum
    jóváhagyását. `minden_oszlop` (`konfig.JOVAHAGYAS_MINDEN_MOTIVUM`): az az oszlop, amelynek `*` értékű sora minden
    motívumra szól, ezért minden motívum részébe tartozik (D20 (2))."""
    if ID_HELYORZO in utvonal:
        return '\x00nincs' if szoveg is None else szoveg
    if szoveg is None:
        return ''
    sorok = [s for s in szoveg.split('\n') if s.strip() and not s.startswith('#')]
    if not sorok:
        return ''
    m_i = None
    if minden_oszlop is not None:
        fej = sorok[0].split('\t')
        if minden_oszlop not in fej:
            raise BemenetHiba('GK-27: a minden motívumra szóló sorok oszlopa (%s) nincs a táblában (%s)'
                              % (minden_oszlop, utvonal))
        m_i = fej.index(minden_oszlop)

    def sajat_sor(s):
        cellak = s.split('\t')
        return kod in cellak or (m_i is not None and len(cellak) > m_i
                                 and cellak[m_i] == konfig.MINDEN_MOTIVUM_ID)
    sajat = [s for s in sorok[1:] if sajat_sor(s)]
    if not sajat:
        return ''
    return '\n'.join([sorok[0]] + sajat)


def utvonalak(b, motivum):
    """A motívum jóváhagyási bemeneteinek útvonalai a `konfig.JOVAHAGYAS_BEMENETEK` jegyzéksoraiból, (b_id, minta,
    útvonal) hármasokként a lenyomat sorrendjében; az útvonal-minta `<ID>`-je a motívum. Glob nem lehet bemenet."""
    ki = []
    for b_id in konfig.JOVAHAGYAS_BEMENETEK:
        for minta in (u.strip() for u in b.jegyzek_sor(b_id).utvonal.split(';')):
            if '*' in minta:
                raise BemenetHiba('GK-27: a jóváhagyás bemenete nem lehet glob (%s: %s)' % (b_id, minta))
            ki.append((b_id, minta, minta.replace(ID_HELYORZO, motivum.kod)))
    return ki


def _munkafan_all(b, utvonal):
    return b._fajl_all(utvonal)


def hianyzo_utvonalak(b, motivum):
    """A jóváhagyási bemenetek azon (b_id, útvonal) párjai, amelyek a munkafán nem állnak (GK27-HIANY-ELFEDES)."""
    return [(b_id, utvonal) for b_id, _minta, utvonal in utvonalak(b, motivum) if not _munkafan_all(b, utvonal)]


def lenyomat(b, motivum, olvas):
    """A motívum kézi bemeneteinek lenyomata (sha256): `olvas(útvonal)` a fájl szövege (None, ha nincs). A bemenetek
    a `konfig.JOVAHAGYAS_BEMENETEK` jegyzéksorai (`utvonalak`); az útvonal-minta `<ID>`-je a motívum."""
    h = hashlib.sha256()
    for b_id, minta, utvonal in utvonalak(b, motivum):
        resz = _motivum_resz(minta, olvas(utvonal), motivum.kod, konfig.JOVAHAGYAS_MINDEN_MOTIVUM.get(b_id))
        h.update(('%s\t%s\t%s\n' % (b_id, utvonal, hashlib.sha256(resz.encode('utf-8')).hexdigest()))
                 .encode('utf-8'))
    return h.hexdigest()


def _munkafa_olvaso(b):
    """A munkafa-olvasó: None csak a munkafán nem álló fájlra; a nem UTF-8 tartalom `BemenetHiba`, minden más hiba
    felmegy (GK27-HIANY-ELFEDES)."""
    def olvas(utvonal):
        if not _munkafan_all(b, utvonal):
            return None
        try:
            return b._fajl(utvonal, tarol=False)[0]
        except UnicodeDecodeError as e:
            raise BemenetHiba('GK-27: a fájl nem UTF-8 a munkafán (%s): %s' % (utvonal, e)) from None
    return olvas


def _atnezesek(b, motivum):
    """A motívum érvényes szerzői átnézés-sorai (lap_commit, dátum szöveg, sorszám) a táblabeli sorrendben."""
    _kiadas_ut, atnezes_ut, _javitas_ut = b._utvonalak('B48')
    ki = []
    for i, sor in enumerate(b._tabla('B48', utvonal=atnezes_ut, oszlopok=_ATNEZES_OSZLOPOK).szotarak()):
        commit = sor['lap_commit'].strip()
        if (sor['id'] == motivum.kod and sor['ki'] == konfig.SZERZO_ATNEZES and sor['idezet'].strip()
                and len(commit) >= _COMMIT_MIN):
            ki.append((commit, sor['datum'].strip(), i))
    return ki


def _datum_kulcs(datum):
    return datum.replace('-', '.')


def frissesseg(b, motivum, git=None):
    """GK-27 (T9): a szerzői jóváhagyás frissessége a lap mai állapotához (l. a modul leírását)."""
    git = git or Git(b.gyoker)
    hianyzo = hianyzo_utvonalak(b, motivum)
    if hianyzo:
        raise BemenetHiba('GK27-HIANY-ELFEDES: %s jóváhagyási bemenete a munkafán nem áll: %s. A jegyzék '
                          '(%s) útvonala hibás, vagy a fájl hiányzik; a lenyomat így csendben kihagyná a bemenetet a '
                          'jóváhagyás tárgyából' % (motivum.kod, '; '.join('%s %s' % h for h in hianyzo), JEGYZEK_UTVONAL))
    lap = lap_utvonal(motivum)
    utolso = git.utolso_commit(lap)
    if utolso is None:
        return Jovahagyas(Frissesseg.NINCS_LAP)
    ervenyes = []
    for commit, datum, i in _atnezesek(b, motivum):
        teljes = git.teljes(commit)
        if teljes is not None and git.ose_a_headnek(teljes):
            ervenyes.append((teljes, datum, i))
    if not ervenyes:
        return Jovahagyas(Frissesseg.NINCS_ATNEZES, lap_commit=utolso)
    egyezo = [e for e in ervenyes if e[0] == utolso]
    teljes, datum, _i = egyezo[0] if egyezo else max(ervenyes, key=lambda e: (_datum_kulcs(e[1]), e[2]))
    # A lenyomat az egyező `lap_commit` mellett is mér (A1 független ellenőrzés): a lap lehet még a jóváhagyott, a
    # kézi próza vagy az adat a munkafán azóta változhatott (DT933 (1): új nézés).
    akkor = lenyomat(b, motivum, lambda u: git.tartalom(teljes, u))
    ma = lenyomat(b, motivum, _munkafa_olvaso(b))
    if akkor != ma:
        allapot = Frissesseg.ELAVULT
    else:
        allapot = Frissesseg.FRISS if teljes == utolso else Frissesseg.CSAK_GENERALT
    return Jovahagyas(allapot, teljes, datum, utolso)
