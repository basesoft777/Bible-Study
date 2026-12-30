"""lapgen.bemenet.konyvek — a könyvek rendje, szövetsége és teljes neve (B63).

A normalizáló tábla sorrendje maga a kánoni sorrend; az Újszövetség a tábla záró 27 sora (Máté–Jelenések).
Könyvnév csak innen jön: a kódban könyvnév-alias nincs (GK-17). A Károli-fordítás adatfájljának saját könyvalakja
(a Siralmak `Sir` alakban; F270, F241-K6) a B80 táblából jön (`konkordancia/Karoli_KH_MEK_konyvaliasok.tsv`, `karoli_1908`
sorok): a lapra a B63 alakja kerül (`JSir`), a belső kulcsok (Károli, TAHOT, LXX) adat-alakban maradnak.
"""
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.szoveg import Igehely, Nev, SzovegHiba

_OSZLOPOK = ('STEPBible-rövidítés', 'Magyar rövidítés', 'Teljes magyar könyvnév', 'Forrás-alakok')
_USZ_ELSO, _USZ_UTOLSO, _USZ_DB = 'Mat', 'Rev', 27
_ALIAS_OSZLOPOK = ('forras', 'rovidites', 'step', 'megjegyzes')
_ALIAS_KAROLI = 'karoli_1908'
NEV_TIPUS = 'konyv'


class Konyvek:
    def __init__(self, sorrend, ujszovetsegi, nevek, step_rov=None, forras_alak=None, adat_lap=None):
        self._sorrend, self._ujszovetsegi, self._nevek = sorrend, ujszovetsegi, nevek
        self._adat_lap = dict(adat_lap or {})
        self._lap_adat = {lap: adat for adat, lap in self._adat_lap.items()}
        self._step_rov = dict(step_rov or {})
        self._rov_step = {rov: step for step, rov in self._step_rov.items()}
        self._forras_alak = dict(forras_alak or {})

    @property
    def adat_alak(self):
        """{az adatfájl könyvalakja: a lapra kerülő alak} (a B80 `karoli_1908` soraiból; pl. `{'Sir': 'JSir'}`)."""
        return dict(self._adat_lap)

    def lap_igehely(self, igehely):
        """A lapra kerülő igehely: az adat-alakú könyv a tábla alakjára cserélve (`Sir 2:8` → `JSir 2:8`); más
        igehely változatlan (ugyanaz az objektum)."""
        lap = self._adat_lap.get(igehely.konyv)
        if lap is None:
            return igehely
        return Igehely(lap + igehely.kod[len(igehely.konyv):])

    def adat_kod(self, kod):
        """Az igehelykód adat-alakja: a tábla alakjáról vissza az adatfájl alakjára (`JSir 2:8` → `Sir 2:8`); más
        kód változatlan."""
        for lap, adat in self._lap_adat.items():
            if kod.startswith(lap + ' '):
                return adat + kod[len(lap):]
        return kod

    def forrasalak_igehely(self, nyers):
        """Igehely egy belső adatmező szövegéből: ha a könyvnév a tábla `Forrás-alakok` oszlopában áll (pl. `Zef`),
        a magyar rövidítésre cserélve (`Sof`); ismeretlen könyvnév BemenetHiba (a lapra csak a tábla alakja kerül)."""
        try:
            hely = Igehely(nyers.strip())
        except SzovegHiba as hiba:
            raise BemenetHiba('érvénytelen igehely: %r (%s)' % (nyers, hiba)) from None
        if hely.konyv in self._sorrend:
            return hely
        if hely.konyv in self._adat_lap:
            return self.lap_igehely(hely)
        if hely.konyv not in self._forras_alak:
            raise BemenetHiba('B63: ismeretlen könyvnév: %s (a normalizáló tábla rövidítései és forrás-alakjai közt '
                              'nincs)' % hely.konyv)
        return Igehely(self._forras_alak[hely.konyv] + hely.kod[len(hely.konyv):])

    def ismert(self, konyv):
        return konyv in self._sorrend

    def sorszam(self, konyv):
        try:
            return self._sorrend[konyv]
        except KeyError:
            raise BemenetHiba('B63: ismeretlen könyvnév: %s (a normalizáló táblában nincs ilyen rövidítés)'
                              % konyv) from None

    def osszes(self):
        """A normalizáló tábla minden könyve, kánoni rendben."""
        return tuple(sorted(self._sorrend, key=self._sorrend.get))

    def ujszovetsegi(self, konyv):
        self.sorszam(konyv)
        return konyv in self._ujszovetsegi

    def elso(self, konyv):  # ok: NINCS
        """Igaz, ha a könyv a kánon első könyve (a tábla első sora)."""
        return self.sorszam(konyv) == 0

    def nev(self, konyv):
        """A könyv teljes magyar neve névtábla-elemként."""
        self.sorszam(konyv)
        return self._nevek[konyv]

    def rendezo_kulcs(self, igehely):
        """Kánoni rendezőkulcs: (könyv sorszáma, fejezet, vers); tartománynál a kezdőpont."""
        return (self.sorszam(igehely.konyv), igehely.fejezet, igehely.vers)

    def kanoni_kulcs(self, igehely):
        """A példák és táblasorok kánoni rendezőkulcsa (F241.Z16, O52): a könyvtáblán kívüli könyv (pl. Sir, a
        deuterokanonikus Sirák) helye a sor végén, a stabil rendezésben eredeti sorrendjében."""
        igehely = self.lap_igehely(igehely)
        if not self.ismert(igehely.konyv):
            return (1, 0, 0, 0)
        return (0,) + self.rendezo_kulcs(igehely)

    def step_ismert(self, step):
        """Igaz, ha a STEPBible-rövidítés a táblában áll."""
        return step in self._step_rov

    def step_rov(self, step):
        """A STEPBible-rövidítés (`Gen`) magyar rövidítése (`1Móz`); ismeretlennél BemenetHiba."""
        try:
            return self._step_rov[step]
        except KeyError:
            raise BemenetHiba('B63: ismeretlen STEPBible-rövidítés: %s' % step) from None

    def step_vers(self, igehely):
        """Az egyetlen vers STEPBible-alakja (`1Móz 3:16` → `Gen.3.16`); tartománynál None (versenként nem
        kereshető)."""
        if igehely.kod != '%s %d:%d' % (igehely.konyv, igehely.fejezet, igehely.vers):
            return None
        self.sorszam(igehely.konyv)
        return '%s.%d.%d' % (self._rov_step[igehely.konyv], igehely.fejezet, igehely.vers)

    def igehely(self, nyers):
        """Igehely a nyers alakból; ismeretlen könyv vagy hibás alak BemenetHiba."""
        try:
            hely = Igehely(nyers.strip())
        except SzovegHiba as hiba:
            raise BemenetHiba('érvénytelen igehely: %r (%s)' % (nyers, hiba)) from None
        self.sorszam(hely.konyv)
        return hely


def b63_konyvek(b):
    """B63 — a könyvnév-normalizáló tábla: kánoni sorrend, szövetség, teljes név."""
    tabla = b._tabla('B63', oszlopok=_OSZLOPOK)
    step, rov, teljes, alakok = (tabla.oszlop(o) for o in _OSZLOPOK)
    sorrend, nevek, stepek, forras_alak = {}, {}, [], {}
    for i, sor in enumerate(tabla.sorok):
        if sor[rov] in sorrend:
            raise BemenetHiba('B63: ismétlődő magyar rövidítés: %s' % sor[rov])
        sorrend[sor[rov]] = i
        nevek[sor[rov]] = Nev(NEV_TIPUS, sor[rov], sor[teljes])
        stepek.append(sor[step])
        for alak in sor[alakok].split(','):
            alak = alak.strip()
            if alak and alak != sor[rov]:
                forras_alak[alak] = sor[rov]
    if _USZ_ELSO not in stepek or stepek[-1] != _USZ_UTOLSO or len(stepek) - stepek.index(_USZ_ELSO) != _USZ_DB:
        raise BemenetHiba('B63: az Újszövetség nem a tábla záró %d sora' % _USZ_DB)
    ujszov = frozenset(sor[rov] for sor in tabla.sorok[stepek.index(_USZ_ELSO):])
    # a forrás-alak csak akkor rövidítés-csere, ha maga nem magyar rövidítés (a tábla alakja mindig nyer)
    forras_alak = {a: r for a, r in forras_alak.items() if a not in sorrend}
    step_rov = {sor[step]: sor[rov] for sor in tabla.sorok}
    return Konyvek(sorrend, ujszov, nevek, step_rov, forras_alak, b80_karoli_konyvalak(b, step_rov, sorrend))


def b80_karoli_konyvalak(b, step_rov, sorrend):
    """A B80 `karoli_1908` soraiból {adatalak: a B63 magyar rövidítése}. A B80 csak akkor olvasódik, ha a jegyzékben
    szerepel (a tesztek minirepóinak jegyzékében nincs: üres leképezés). A B63 magyar rövidítését nem írhatja felül."""
    if 'B80' not in b.jegyzek_azonositok():
        return {}
    tabla = b._tabla('B80', oszlopok=_ALIAS_OSZLOPOK)
    ki = {}
    for sor in tabla.szotarak():
        if sor['forras'] != _ALIAS_KAROLI or sor['rovidites'] in sorrend:
            continue
        if sor['step'] not in step_rov:
            raise BemenetHiba('B80: ismeretlen STEPBible-rövidítés: %s' % sor['step'])
        ki[sor['rovidites']] = step_rov[sor['step']]
    return ki
