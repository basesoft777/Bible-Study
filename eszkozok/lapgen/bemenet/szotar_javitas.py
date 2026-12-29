"""lapgen.bemenet.szotar_javitas — B78: a szótári magyar szöveg javítótáblája és a nyersjel-kapu (218c 3. gyökér).

A 4.2 szótári kártya (és a belőle vett glosszák) magyar szövege két táblából jön: a BDB-szakaszok fordítása (B18,
`adat/bdb_szakasz_hu.tsv`) és a Thayer-szakaszok fordítása (B14, `adat/forditasok.tsv` `sz<n>` sorai). A Thayer
javításai a forrásszövegbe olvadtak (F241-KI23.4), a gerinc a B78-at csak a BDB-re alkalmazza. A forrás egyes
helyein a digitalizálás vagy a fordítás nyers maradéka áll (feloldatlan rövidítés, „[ET]”, „,;”, betű+szám+görög
tapadás, nyitva maradt zárójel, a következő szócikk átcsúszott utalója). A forrástáblák nem íródnak át (DT28): a
javítás egy kézi tábla (`adat/szotar_hu_javitas.tsv`, SEMA 2.77) pontos egyezéssel illesztett cseréje, amelyet a
gerinc a szöveg betöltésekor, a `Jegyzek.forrasszoveg` határa előtt kötelezően alkalmaz. A javított szöveg a forrás
szövegeként idéződik tovább (egy hely, egy szöveg: a kártya, a glossza és a 2.1 tábla ugyanazt látja).

Kapuk:
- a javítósor `hibas_alak`-ja a forrásszövegben pontosan egyszer áll; ha nem (a forrás változott, a sor elavult), a
  generálás megáll (BemenetHiba);
- nyersjel-kapu: a javítás utáni szótári szövegben nem lehet „[ET]”, „,;”, betű+szám+görög tapadás, és a szócikk
  szövegében a zárójeleknek párban kell állniuk; a találat a hellyel és a javasolt javítósorral kiadási módban
  BUKÁS, munka módban figyelmeztetés (D43: a próbalap így mutatja meg, hány javítósor kell).
"""
import re

from lapgen.bemenet.jegyzek import BemenetHiba

OSZLOPOK = ('szotar', 'strong', 'kulcs', 'hibas_alak', 'javitott_alak', 'tetel', 'indok', 'dontes_ref',
            'proveniencia')
SZOTARAK = ('BDB', 'Thayer')
_STRONG_RX = re.compile(r'[GH]\d{4}$')
_KULCS_RX = {'BDB': re.compile(r'\d+$'), 'Thayer': re.compile(r'sz\d+$')}
_PROV_RX = re.compile(r'^(?:manual\b|scope=)')

# a nyersjel-kapu mintái (a szótári szöveg egy sorában)
NYERSJEL_MINTAK = (
    ('ET', re.compile(r'\[ET\]'), 'a forrás belső „[ET]” jele'),
    ('VESSZO_PONTOSVESSZO', re.compile(r',\s*;'), '„,;” (elveszett zárójel vagy szó)'),
    ('TAPADAS', re.compile(r'[A-Za-z]\.?\d+[Ͱ-Ͽἀ-῿]'), 'betű+szám+görög tapadás'),
)
_RESZLET = 40


class SzotarHuJavitas:
    """A javítósorok: {(szótár, Strong, kulcs): [(hibás alak, javított alak, sorazonosító)]}, a tábla rendjében."""

    def __init__(self, sorok):
        self._sorok = sorok

    def javit(self, szotar, strong, kulcs, szoveg):  # ok: #919
        """A (szótár, Strong, kulcs) sor magyar szövege a javítósorok cseréivel. Ha egy hibás alak nem pontosan
        egyszer áll a szövegben, BemenetHiba (a sor elavult vagy nem egyértelmű)."""
        for hibas, javitott, azon in self._sorok.get((szotar, strong, kulcs), ()):
            n = (szoveg or '').count(hibas)
            if n != 1:
                raise BemenetHiba('B78: %s: a hibás alak a forrásszövegben %d-szer áll (pontosan egyszer kell): %r — a '
                                  'javítósor elavult (a forrás változott) vagy nem egyértelmű' % (azon, n, hibas))
            szoveg = szoveg.replace(hibas, javitott)
        return szoveg

    def kulcsok(self):
        return tuple(self._sorok)


def _reszlet(szoveg, kezd, veg):
    return szoveg[max(0, kezd - _RESZLET):veg + _RESZLET]


def nyersjel_talalatok(szoveg):
    """[(minta, részlet)] a szöveg nyers jeleire (a sor szintű minták)."""
    ki = []
    for nev, rx, _leiras in NYERSJEL_MINTAK:
        for m in rx.finditer(szoveg or ''):
            ki.append((nev, _reszlet(szoveg, m.start(), m.end())))
    return ki


# A BDB arámi szócikkeinek nyelvtani utalása (Kautzsch, Marti: „K^§ 57 b) 7))”, „[בִּאישׁ K^§ 11, 8b)]”) a pontot
# és az alpontot egyoldalú „)”-lel jelöli; ez nem zárójel (F241-D20, BDB-ZAROJEL (d)). Csak ezekben a láncokban:
# a Gesenius-, Driver-, Stade-, Olshausen-utalás („Ges^§ 67v)”, „Dr^§ 141, 142)”) „)”-je valódi zárójel.
# A láncban a „Beisp.” és OCR-alakja, a „Belsp.”/„Belsp,” (H7985) egyaránt jel.
_UTALAS_LANC_ELEJE = re.compile(r'(?:\b[KM][\^:]|\?\^|\()\s*$')
_UTALAS_LANC = re.compile(r'^(?:[\s\d,.;:)§]|\b\d*[a-zα-ω]\b|Be[il]sp[.,]|Anm\.)*$')
_UTALAS_BETUJEL = re.compile(r'(?:^|(?<=[\s,.;:(]))\d{0,3}[a-zα-ω]$')
_UTALAS_SZAMJEL = re.compile(r'(?:^|(?<=[\s,.;:(]))\d{1,3}$')
_UTALAS_UTANA = re.compile(r'\s?(?:\)|\d{0,3}[a-zα-ω]\))')
_UTALAS_LANC_HOSSZ = 40


def utalasjelek(szoveg):  # ok: #1198
    """A „)” pozíciói, amelyek a Kautzsch/Marti-utalás pont- vagy alpontjelei: betűjel („b)”, „8b)”, „β)”), vagy
    szám, amelyet újabb „)” vagy betűjel követ („7))”, „1) a)”); a jel a „K^§”/„M^§” (vagy „(§”) óta álló,
    csak számokból, egybetűs jelekből, írásjelekből, „Beisp.”/„Belsp.”-ből (a „Belsp” a „Beisp.” OCR-alakja) és „Anm.”-ből álló láncban áll."""
    t = szoveg or ''
    ki = []
    for i, c in enumerate(t):
        if c != ')':
            continue
        elotte = t[max(0, i - 6):i]
        if not (_UTALAS_BETUJEL.search(elotte) or (_UTALAS_SZAMJEL.search(elotte) and _UTALAS_UTANA.match(t, i + 1))):
            continue
        p = t.rfind('§', 0, i)
        if p < 0 or i - p > _UTALAS_LANC_HOSSZ or not _UTALAS_LANC.match(t[p + 1:i]):
            continue
        eleje = p
        while eleje > 0 and t[eleje - 1] in '§ ':
            eleje -= 1
        if _UTALAS_LANC_ELEJE.search(t[max(0, eleje - 4):eleje]):
            ki.append(i)
    return ki


def _zarojel_verem(szoveg, kihagy=frozenset()):
    verem, ki = [], []
    for i, c in enumerate(szoveg or ''):
        if i in kihagy:
            continue
        if c == '(':
            verem.append(i)
        elif c == ')':
            if verem:
                verem.pop()
            else:
                ki.append(('zaro', i))
    return ki + [('nyito', i) for i in verem]


def zarojel_hibak(szoveg):
    """[(fajta, pozíció)] a párban nem álló zárójelekre: „zaro” a nyitó nélküli záró, „nyito” a lezáratlan nyitó.
    A Kautzsch/Marti-utalás egyoldalú jelei (`utalasjelek`) nem zárójelek: ha nélkülük a szöveg zárójelei párban
    állnak, nincs hiba; ha nem, a hiba az eredeti szöveg szerint áll (a jelek kihagyása valódi hibát nem takar el)."""
    hibak = _zarojel_verem(szoveg)
    if hibak:
        jelek = frozenset(utalasjelek(szoveg))
        if jelek and not _zarojel_verem(szoveg, jelek):
            return []
    return hibak


def nyersjel_kapu(szotar, strong, sorok, szocikk_szovegek):
    """`nyersjel_hibak`, találatnál BemenetHiba (a kiadási mód kapuja egy Strongra)."""
    hibak = nyersjel_hibak(szotar, strong, sorok, szocikk_szovegek)
    if hibak:
        raise BemenetHiba(KAPU_UZENET + '\n  ' + '\n  '.join(hibak))


KAPU_UZENET = ('B78: a szótári szövegben nyers jel áll (kiadott lapra nem kerülhet; a javítás helye a BDB-nél a B78 '
               'javítótábla, SEMA 2.77, a Thayernél maga a forrásszöveg):')


def nyersjel_hibak(szotar, strong, sorok, szocikk_szovegek):
    """A javítás utáni szótári szöveg nyers jelei egy Strongra (D43: kiadási módban BUKÁS, munka módban
    figyelmeztetés). `sorok`: [(kulcs, a sor javított szövege)] (a forrás sorai: a hely és a javasolt javítósor
    ezekre mutat); `szocikk_szovegek`: a szócikkek kész szövegei (a tagolás és a zárójel-javítás után),
    szócikkenként egy-egy lista: a zárójelek párossága ezeken mérődik (a BDB szakasza több forrássoron át
    folytatódhat). Kimenet: a találatok sorai, a helyekkel és a javasolt javítósorokkal."""
    hibak = []
    for kulcs, szoveg in sorok:
        for nev, reszlet in nyersjel_talalatok(szoveg):
            hibak.append('%s %s %s: %s „%s” — javasolt sor: %s\t%s\t%s\t<a hibás alak a részletből>\t<javított alak>'
                         % (szotar, strong, kulcs, nev, reszlet.replace('\n', ' '), szotar, strong, kulcs))
    for szovegek in szocikk_szovegek:
        egesz = ' '.join(s for s in szovegek if s)
        if zarojel_hibak(egesz):
            for kulcs, szoveg in sorok:
                for fajta, i in zarojel_hibak(szoveg):
                    hibak.append('%s %s %s: ZAROJEL (%s) — %s — javasolt sor: %s\t%s\t%s\t<…>\t<…>'
                                 % (szotar, strong, kulcs, fajta, _reszlet(szoveg, i, i + 1).replace('\n', ' '),
                                    szotar, strong, kulcs))
            if not any('ZAROJEL' in h for h in hibak):
                hibak.append('%s %s: ZAROJEL — a szócikk szövegében a zárójelek nem állnak párban' % (szotar, strong))
            break
    return hibak


def b78_szotar_hu_javitas(b):
    """B78 — a szótári magyar szöveg javítótáblája, a betöltő kapujával (l. a modul leírását)."""
    def betolt():
        tabla = b._tabla('B78', oszlopok=OSZLOPOK)
        sorok, latott = {}, set()
        for i, r in enumerate(tabla.szotarak(), 1):
            azon = 'sor %d (%s %s %s)' % (i, r['szotar'], r['strong'], r['kulcs'])
            if r['szotar'] not in SZOTARAK:
                raise BemenetHiba('B78: %s: ismeretlen szótár (%s)' % (azon, ', '.join(SZOTARAK)))
            if not _STRONG_RX.match(r['strong']):
                raise BemenetHiba('B78: %s: a Strong G#### vagy H#### alakú legyen' % azon)
            if not _KULCS_RX[r['szotar']].match(r['kulcs']):
                raise BemenetHiba('B78: %s: a kulcs a BDB-nél a sorszám, a Thayernél sz<n>' % azon)
            if not r['hibas_alak']:
                raise BemenetHiba('B78: %s: üres hibás alak' % azon)
            if r['hibas_alak'] == r['javitott_alak']:
                raise BemenetHiba('B78: %s: a javított alak azonos a hibással' % azon)
            for mezo in ('tetel', 'indok', 'dontes_ref'):
                if not r[mezo].strip():
                    raise BemenetHiba('B78: %s: üres `%s`' % (azon, mezo))
            if not _PROV_RX.match(r['proveniencia']):
                raise BemenetHiba('B78: %s: a proveniencia `manual` vagy `scope=…` legyen' % azon)
            k = (r['szotar'], r['strong'], r['kulcs'], r['hibas_alak'])
            if k in latott:
                raise BemenetHiba('B78: %s: ismétlődő sor' % azon)
            latott.add(k)
            if nyersjel_talalatok(r['javitott_alak']):
                raise BemenetHiba('B78: %s: a javított alak maga is nyers jelet hordoz' % azon)
            sorok.setdefault((r['szotar'], r['strong'], r['kulcs']), []).append(
                (r['hibas_alak'], r['javitott_alak'], azon))
        return SzotarHuJavitas(sorok)
    return b.egyszer('B78', betolt)
