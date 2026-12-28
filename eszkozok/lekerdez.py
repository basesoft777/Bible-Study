#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lekerdez.py — a hétlépéses kutatási protokoll determinisztikus parancsai
(ATALAKITASI_TERV.md.md F2, 4.1, 4.3).

Minden parancs a saját provenienciáját írja ki utolsó sorként, szó szerint
másolható alakban az `adat/jeloltek.tsv` / `elofordulasok.tsv` proveniencia
mezőjébe (l. adat/SEMA.md 1.5). Nyers adat innen nem kerül a fő szál
kontextusába — csak ez a kimenet.

FONTOS: a proveniencia scope-jában soha nem `OT-full`, hanem `TAHOT-teljes`
(illetve `NT-teljes`) szerepel, amíg a TAHOT_kivonat.tsv lefedettségi rése
nincs véglegesen tisztázva (l. adat/SEMA.md 4., ATALAKITASI_TERV.md.md 9. pont
kockázat-táblája). A `TAHOT-teljes` azt jelenti: a kivonat egészére, nem az
Ószövetség kánonjának egészére vonatkozó állítás.
"""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path
from collections import defaultdict

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = Path(__file__).resolve().parent.parent
KONK = ROOT / "konkordancia"
ADAT = ROOT / "adat"

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tsk_kulcs  # noqa: E402  (F114: a TSK KJV-kulcsa -> Károli)
import karoli_kh_szuro  # noqa: E402  (F177: csak a MEK-kel megerősített Károli-KH sorok)
import szo_eredet  # noqa: E402  (F262: a szó eredetének közös kiolvasója)
from strong_util import strong_normalizal  # noqa: E402  (F62: az egyetlen Strong-normalizáló)


def cli_strong(nyers):
    """A CLI egyetlen Strong-számának ellenőrzése (F62, DT-F62a): a bemenet kisbetűsíthető
    és szóközölhető, de a SEMA 1.2 alakot (H0779) pontosan el kell érnie; nullázatlan vagy
    érvénytelen alakra hiba áll a helyes alakkal — nem néma nem-találat."""
    s = nyers.strip().upper()
    if not s.startswith(("H", "G")):
        print("A Strong-szám H vagy G előtaggal kezdődjön.", file=sys.stderr)
        sys.exit(1)
    try:
        jo = strong_normalizal(s)
    except ValueError as exc:
        # Javítást csak akkor javasolunk, ha ugyanannak a számnak a nullázott/nullamentesített
        # alakja érvényes (G020447 -> G20447); egyébként általános szabály, konkrét szám nélkül.
        javaslat = ""
        m = re.match(r"^([HG])(\d+)$", s)
        if m and m.group(2).lstrip("0"):
            try:
                javaslat = f" A Strong-szám {strong_normalizal(m.group(1) + m.group(2).lstrip('0'))} alakú legyen."
            except ValueError:
                pass
        print(f"Érvénytelen Strong-szám ({nyers!r}): H-kód legfeljebb négy jegy; G-kód négy jegy, "
              f"vagy öt jegy nem nulla kezdéssel; betűutótag és más karakter nem megengedett.{javaslat}",
              file=sys.stderr)
        sys.exit(1)
    if "+" in jo:
        print(f"Egyetlen Strong-számot adj meg, nem láncot ({nyers!r}).", file=sys.stderr)
        sys.exit(1)
    if jo != s:
        print(f"A Strong-szám {jo} alakú legyen (kapott: {nyers!r}).", file=sys.stderr)
        sys.exit(1)
    return jo

# ---------------------------------------------------------------------------
# Segéd: időbélyeg, TSV-olvasás
# ---------------------------------------------------------------------------

def ts():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M") + "Z"


def read_tsv(path, skip_comments=False):
    """TSV-olvasás a csv modul nélkül — l. CLAUDE.md, „TSV-olvasás".

    A mezők szabad magyar szöveget tartalmaznak idézőjelekkel; a csv modul ezt
    idézés-szintaxisnak veszi, és a kapcsolodas oszlop 79 sorában leszedi a
    határoló " jeleket. Egyetlen mező sem tartalmaz tabot, a szétvágás egyértelmű.

    skip_comments=True: néhány generált TSV (pl. grammatikai_strongok.tsv)
    '#'-tal kezdődő dokumentáló sorokkal indul a fejléc előtt.
    """
    with open(path, encoding="utf-8") as f:
        sorok = [ln.rstrip("\n").rstrip("\r") for ln in f]
    if skip_comments:
        sorok = [s for s in sorok if not s.startswith("#")]
    sorok = [s for s in sorok if s.strip()]
    fejlec = sorok[0].split("\t")
    ki = []
    for i, s in enumerate(sorok[1:], start=2):
        mezok = s.split("\t")
        if len(mezok) != len(fejlec):
            raise ValueError(
                "%s %d. sor: %d mező a fejléc %d mezője helyett"
                % (path, i, len(mezok), len(fejlec)))
        ki.append(dict(zip(fejlec, mezok)))
    return ki


def read_tsv_skip_comments(path):
    return read_tsv(path, skip_comments=True)


# ---------------------------------------------------------------------------
# Könyvnév-normalizálás — adat/SEMA.md 1.1
# ---------------------------------------------------------------------------

_book_cache = None


def book_tables():
    global _book_cache
    if _book_cache is None:
        rows = read_tsv(KONK / "Konyv_normalizalo_tabla.tsv")
        step2hu, hu2step = {}, {}
        for r in rows:
            step = r["STEPBible-rövidítés"].strip()
            hu = r["Magyar rövidítés"].strip()
            step2hu[step] = hu
            hu2step[hu] = step
        _book_cache = (step2hu, hu2step)
    return _book_cache


IGEHELY_STEP_RE = re.compile(r"^([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)$")

# F28 DT25 (d) — a „Sir” / „JSir” kezelése CSAK a scope-olvasásban.
# A Konyv_normalizalo_tabla.tsv-ben a Jeremiás siralmai Károli-rövidítése JSir
# lett (DT24 a), a magyar kulcsú adattáblák (TAHOT_kivonat, TSK, Karoli_1908,
# LXX_OS igehely_karoli) viszont továbbra is a „Sir” alakot használják, a
# STEPBible-kulcsúak (Karoli_kereszthivatkozasok) a „Lam”-ot. Az adatbeolvasás
# (parse_igehely, load_*) NEM változik: a parancssori scope-ot fordítjuk az
# adat alakjára. Így a rögzített proveniencia (`scope=range:Sir 2:8`,
# adat/auditok.tsv 169–171) a rögzített n-nel újrafuttatható, és a JSir alak
# ugyanezeken az utakon működik. A kimenet és a proveniencia scope-ja a
# parancssori alakot mutatja; a találatok igehelyei az adat alakjában
# („Sir”) állnak. (Az ÓSZ-adatokban a „Sir” csak a Siralmak lehet.)
# A Sirák fia könyvét jelentő „Sir”-t a `sir_ellenorzes` szűri ki (N-F142a).
SCOPE_ADAT_KONYV = {"JSir": "Sir"}   # parancssori könyv -> a magyar kulcsú adattáblák alakja
SCOPE_TABLA_KONYV = {"Sir": "JSir"}  # parancssori könyv -> a Konyv_normalizalo_tabla alakja


def _scope_adat_konyv(book):
    return SCOPE_ADAT_KONYV.get(book, book)


def scope_adat_igehely(igehely):
    """Parancssori igehely -> a magyar kulcsú adattáblák alakja ('JSir 2:8' -> 'Sir 2:8')."""
    igehely = igehely.strip()
    if " " in igehely:
        book, rest = igehely.rsplit(" ", 1)
        return f"{_scope_adat_konyv(book.strip())} {rest}"
    return igehely


IGEHELY_ARGUMENTUMOK = ("igehely", "szakasz")  # az alparancsok igehelyet fogadó argumentumai
SIR_RE = re.compile(r"^\s*Sir(\s+|\.)(.+)$")
SIRALMAK_FEJEZETEI = 5


def _sir_sirak(rest):
    """A „Sir” utáni rész („24:5”, „24,5”, „4:1-6:3”, „24”) túlnyúlik-e a Siralmak 5 fejezetén.

    Megengedőbb, mint a `parse_igehely`: a `tsk` a nem elemezhető alakra is n=0 sort írna."""
    volt_vers = False
    for resz in re.split(r"[-–—]", rest):
        m = re.match(r"\s*(\d+)\s*([:.,]?)", resz)
        if not m:
            continue
        if (m.group(2) or not volt_vers) and int(m.group(1)) > SIRALMAK_FEJEZETEI:
            return True  # a „2:8-10” 10-e vers, nem fejezet
        volt_vers = volt_vers or bool(m.group(2))
    return False


def sir_ellenorzes(args):
    """N-F142a: a parancssori „Sir” a Siralmak (JSir); a Sirák könyve nincs az adatban.

    1–5. fejezet: az eredmény marad, a stderr figyelmeztet. A 6. fejezettől, és a
    STEPBible-alakban („Sir.2.8”; ott a Siralmak „Lam”) csak a Sirák lehet: hiba, még a
    lekérdezés előtt, hogy n=0 proveniencia-sor vagy naplóbejegyzés ne keletkezzen."""
    figyelmeztet = False
    for nev in IGEHELY_ARGUMENTUMOK:
        ertek = getattr(args, nev, None) or []
        for hely in [ertek] if isinstance(ertek, str) else ertek:
            m = SIR_RE.match(hely)
            if not m:
                continue
            if m.group(1) == "." or _sir_sirak(m.group(2)):
                print(f"hiba: {hely!r} — a Sirák könyve nincs az adatban; a „Sir” itt a Jeremiás "
                      f"siralmai (JSir), {SIRALMAK_FEJEZETEI} fejezettel. Nem futott lekérdezés.",
                      file=sys.stderr)
                sys.exit(1)
            figyelmeztet = True
    if figyelmeztet:
        print("figyelem: a „Sir” itt a Jeremiás siralmai (JSir); a Sirák könyve nincs az adatban.",
              file=sys.stderr)


KONYV_ELLENORZOTT = ("tsk", "gerinc", "scan")  # ezek ismeretlen könyvre némán n=0 sort írnának
TSK_FEJEZET_VERS_RE = re.compile(r"[0-9]+:[0-9]+")  # a `tsk` egyetlen verset fogad


def _ismert_konyv(book):
    _, hu2step = book_tables()
    return SCOPE_TABLA_KONYV.get(book, book) in hu2step


def konyv_ellenorzes(args):
    """Ismeretlen könyv vagy nem elemezhető igehely a `tsk`, a `gerinc` és a `scan --szakasz`
    alatt: hiba még a lekérdezés előtt, hogy n=0 proveniencia-sor ne keletkezzen. A könyv a
    Konyv_normalizalo_tabla.tsv magyar rövidítése (és a „Sir”); ismert könyv üres találata
    továbbra is n=0. A könyvtári függvényeket (parse_*) nem érinti."""
    if args.parancs not in KONYV_ELLENORZOTT:
        return
    for nev in IGEHELY_ARGUMENTUMOK:
        ertek = getattr(args, nev, None) or []
        for hely in [ertek] if isinstance(ertek, str) else ertek:
            try:
                if args.parancs == "tsk":  # egy igehely, „Könyv fejezet:vers” alakban
                    resz = hely.strip().rsplit(" ", 1)
                    if len(resz) != 2 or not TSK_FEJEZET_VERS_RE.fullmatch(resz[1]):
                        raise ValueError(hely)
                    book = resz[0]
                else:
                    book = parse_range(hely)[1]
            except ValueError:
                _konyv_hiba(hely, "nem elemezhető igehely")
            if not _ismert_konyv(book):
                _konyv_hiba(hely, f"ismeretlen könyv-rövidítés: {book!r}")


def _konyv_hiba(hely, ok):
    print(f"hiba: {hely!r} — {ok}. A Károli-rövidítés kell, szóközzel (pl. '1Móz 3:16'); a STEPBible-alak "
          "('Gen.1.1') itt nem használható. Nem futott lekérdezés.", file=sys.stderr)
    sys.exit(1)


def scope_range(spec):
    """parse_range a parancssori tartományra, a könyv az adat alakjában."""
    rng = parse_range(spec)
    return (rng[0], _scope_adat_konyv(rng[1])) + tuple(rng[2:])


def scope_to_step(igehely):
    """Parancssori igehely -> STEPBible-kulcs; a „Sir” és a „JSir” egyaránt Lam."""
    book, ch, v = parse_igehely(igehely)
    _, hu2step = book_tables()
    step = hu2step.get(SCOPE_TABLA_KONYV.get(book, book))
    if step is None:
        raise ValueError(f"ismeretlen magyar könyv-rövidítés: {book}")
    return f"{step}.{ch}.{v}"


def parse_igehely(s):
    """'1Móz 3:16' vagy 'Gen.1.1' -> (magyar_konyv, fejezet, vers).

    A magyar alak (könyv-rövidítés + szóköz + fejezet:vers) könyvnevei
    számjeggyel is kezdődhetnek (1Móz, 2Krón stb.), ezért nem regex-szel,
    hanem az utolsó szóköz mentén választjuk szét — a fejezet:vers rész
    mindig a végén, számjegyekből áll.
    """
    s = s.strip()
    m = IGEHELY_STEP_RE.match(s)
    if m:
        step, ch, v = m.groups()
        step2hu, _ = book_tables()
        hu = step2hu.get(step)
        if hu is None:
            raise ValueError(f"ismeretlen STEPBible könyv-rövidítés: {step}")
        return (hu, int(ch), int(v))
    if " " in s and ":" in s:
        book, rest = s.rsplit(" ", 1)
        book = book.strip()
        if book and ":" in rest:
            ch_str, v_str = rest.split(":", 1)
            if ch_str.isdigit() and v_str.isdigit():
                return (book, int(ch_str), int(v_str))
    raise ValueError(f"nem elemezhető igehely: {s!r}")


def to_step(igehely_hu):
    """'1Móz 3:16' -> 'Gen.3.16' (a STEPBible-alakú datasetekhez)."""
    book, ch, v = parse_igehely(igehely_hu)
    _, hu2step = book_tables()
    step = hu2step.get(book)
    if step is None:
        raise ValueError(f"ismeretlen magyar könyv-rövidítés: {book}")
    return f"{step}.{ch}.{v}"


# ---------------------------------------------------------------------------
# Igehely-tartomány elemzés — a `gerinc` parancshoz
# ---------------------------------------------------------------------------

RANGE_CROSS_RE = re.compile(r"^(.+?)\s+(\d+):(\d+)-(\d+):(\d+)$")
RANGE_SPAN_RE = re.compile(r"^(.+?)\s+(\d+):(\d+)-(\d+)$")
RANGE_VERSE_RE = re.compile(r"^(.+?)\s+(\d+):(\d+)$")
RANGE_CHAPTER_RE = re.compile(r"^(.+?)\s+(\d+)$")


def parse_range(spec):
    spec = spec.strip()
    m = RANGE_CROSS_RE.match(spec)
    if m:
        book, c1, v1, c2, v2 = m.groups()
        return ("cross", book.strip(), int(c1), int(v1), int(c2), int(v2))
    m = RANGE_SPAN_RE.match(spec)
    if m:
        book, c, v1, v2 = m.groups()
        return ("span", book.strip(), int(c), int(v1), int(v2))
    m = RANGE_VERSE_RE.match(spec)
    if m:
        book, c, v = m.groups()
        return ("verse", book.strip(), int(c), int(v))
    m = RANGE_CHAPTER_RE.match(spec)
    if m:
        book, c = m.groups()
        return ("chapter", book.strip(), int(c))
    raise ValueError(f"nem elemezhető tartomány: {spec!r}")


def in_range(rng, book, ch, v):
    kind = rng[0]
    if kind == "chapter":
        return book == rng[1] and ch == rng[2]
    if kind == "verse":
        return book == rng[1] and ch == rng[2] and v == rng[3]
    if kind == "span":
        return book == rng[1] and ch == rng[2] and rng[3] <= v <= rng[4]
    if kind == "cross":
        _, b, c1, v1, c2, v2 = rng
        if book != b or ch < c1 or ch > c2:
            return False
        if ch == c1 and v < v1:
            return False
        if ch == c2 and v > v2:
            return False
        return True
    return False


# ---------------------------------------------------------------------------
# Dataset-betöltők (cache-elve, egy futáson belül egyszer olvasva)
# ---------------------------------------------------------------------------

_tahot_cache = None
_tagnt_cache = None
_gramm_cache = None
_tsk_cache = None
_karoli_kh_cache = None
_karoli_1908_cache = None


def load_tahot():
    global _tahot_cache
    if _tahot_cache is None:
        rows = read_tsv(KONK / "TAHOT_kivonat.tsv")
        for r in rows:
            r["_parsed"] = parse_igehely(r["Igehely"])
        _tahot_cache = rows
    return _tahot_cache


def load_tagnt():
    global _tagnt_cache
    if _tagnt_cache is None:
        rows = read_tsv(KONK / "TAGNT_kivonat.tsv")
        for r in rows:
            r["_parsed"] = parse_igehely(r["Igehely"])
        _tagnt_cache = rows
    return _tagnt_cache


def load_grammatikai_strongok():
    global _gramm_cache
    if _gramm_cache is None:
        rows = read_tsv_skip_comments(ADAT / "grammatikai_strongok.tsv")
        _gramm_cache = {r["strong"] for r in rows}
    return _gramm_cache


def load_tsk():
    global _tsk_cache
    if _tsk_cache is None:
        _tsk_cache = read_tsv(KONK / "TSK_kereszthivatkozasok.tsv")
    return _tsk_cache


def load_karoli_kh():
    global _karoli_kh_cache
    if _karoli_kh_cache is None:
        _karoli_kh_cache = read_tsv(KONK / "Karoli_kereszthivatkozasok.tsv")
    return _karoli_kh_cache


def load_karoli_1908():
    global _karoli_1908_cache
    if _karoli_1908_cache is None:
        rows = read_tsv(KONK / "Karoli_1908.tsv")
        _karoli_1908_cache = {r["Igehely"]: r["Károli-szöveg (teljes vers)"] for r in rows}
    return _karoli_1908_cache


_sdbh_domenek_cache = None
_sdgnt_domenek_cache = None


def load_sdbh_domenek():
    global _sdbh_domenek_cache
    if _sdbh_domenek_cache is None:
        _sdbh_domenek_cache = read_tsv_skip_comments(KONK / "SDBH_domenek.tsv")
    return _sdbh_domenek_cache


def load_sdgnt_domenek():
    global _sdgnt_domenek_cache
    if _sdgnt_domenek_cache is None:
        _sdgnt_domenek_cache = read_tsv_skip_comments(KONK / "SDGNT_domenek.tsv")
    return _sdgnt_domenek_cache


_sdbh_sdgnt_anomaliak_cache = None


def load_sdbh_sdgnt_anomaliak():
    global _sdbh_sdgnt_anomaliak_cache
    if _sdbh_sdgnt_anomaliak_cache is None:
        _sdbh_sdgnt_anomaliak_cache = read_tsv_skip_comments(KONK / "SDBH_SDGNT_anomaliak.tsv")
    return _sdbh_sdgnt_anomaliak_cache


def combined_rows():
    """(parsed_igehely, strong, forrasfajl) hármasok TAHOT + TAGNT-ből."""
    out = []
    for r in load_tahot():
        out.append((r["_parsed"], r["Strong-szám"], "TAHOT_kivonat.tsv"))
    for r in load_tagnt():
        out.append((r["_parsed"], r["Strong-szám"], "TAGNT_kivonat.tsv"))
    return out


# ---------------------------------------------------------------------------
# Parancsok
# ---------------------------------------------------------------------------

def cmd_gerinc(args):
    """1. lépés — gerinc-metszet: közös Strong-halmaz N szakasz között, grammatikai szűréssel."""
    if len(args.szakasz) < 2:
        print("Legalább két szakasz kell a metszethez.", file=sys.stderr)
        sys.exit(1)
    ranges = [scope_range(s) for s in args.szakasz]
    rows = combined_rows()
    per_range = []
    sources = set()
    for rng in ranges:
        s = set()
        for parsed, strong, src in rows:
            book, ch, v = parsed
            if in_range(rng, book, ch, v):
                s.add(strong)
                sources.add(src)
        per_range.append(s)

    intersection = set.intersection(*per_range) if per_range else set()
    gramm = load_grammatikai_strongok()
    kiszurve = sorted(s for s in intersection if s in gramm)
    marad = sorted(s for s in intersection if s not in gramm)

    print(f"# gerinc-metszet — {len(ranges)} szakasz")
    for spec, s in zip(args.szakasz, per_range):
        print(f"#   {spec}: {len(s)} egyedi Strong")
    print(f"# metszet (szűretlen): {len(intersection)}")
    print(f"# grammatikai szűrővel kiszűrve ({len(kiszurve)}): {','.join(kiszurve) if kiszurve else '(nincs)'}")
    print(f"# gerinc-jelölt (marad): {len(marad)}")
    for s in marad:
        print(s)

    prov = (f"scope=range:{'+'.join(args.szakasz)} | forras={'+'.join(sorted(sources))} "
            f"| n={len(marad)} | ts={ts()}")
    print(f"proveniencia: {prov}")


def cmd_scan(args):
    """3. lépés — teljes ÓSZ/ÚSZ scan egy Strong-számra."""
    strong = cli_strong(args.strong)
    if strong.startswith("H"):
        rows, src, scope = load_tahot(), "TAHOT_kivonat.tsv", "TAHOT-teljes"
    else:
        rows, src, scope = load_tagnt(), "TAGNT_kivonat.tsv", "TAGNT-teljes"

    if args.szakasz:
        rng = scope_range(args.szakasz)
        rows = [r for r in rows if in_range(rng, *r["_parsed"])]
        scope = f"range:{args.szakasz}"

    hits = [r for r in rows if r["Strong-szám"] == strong]
    igehelyek = sorted({r["Igehely"] for r in hits}, key=lambda s: parse_igehely(s))

    print(f"# scan {strong} — {len(igehelyek)} igehely, {len(hits)} szó-előfordulás")
    for ig in igehelyek:
        print(ig)

    prov = f"scope={scope} | forras={src} | strong={strong} | n={len(igehelyek)} | ts={ts()}"
    print(f"proveniencia: {prov}")


def cmd_eredet(args):
    """A szó eredete (F262, DT1042): forrásonként külön sor, rangsor nélkül; a kimenet
    saját proveniencia-sorral zárul (--naplo ID --lepes B4 az auditok.tsv-be viszi)."""
    strong = cli_strong(args.strong)
    try:
        e = szo_eredet.kiolvas(strong)
    except ValueError as exc:
        print(f"hiba: {exc}", file=sys.stderr)
        sys.exit(1)
    print(szo_eredet.szoveg(e))
    print(f"proveniencia: {szo_eredet.proveniencia(e)}")


def cmd_kollokacio(args):
    """4. lépés — kollokáció: két Strong-szám együttes előfordulása egy versben."""
    a, b = cli_strong(args.strong_a), cli_strong(args.strong_b)
    rows = combined_rows()
    byverse = defaultdict(set)
    sources = set()
    for parsed, strong, src in rows:
        byverse[parsed].add(strong)
        sources.add(src)

    talalatok = sorted(
        (parsed for parsed, strongs in byverse.items() if a in strongs and b in strongs)
    )
    print(f"# kollokáció {a} + {b} — {len(talalatok)} vers")
    for book, ch, v in talalatok:
        print(f"{book} {ch}:{v}")

    prov = (f"scope=TAHOT-teljes+TAGNT-teljes | forras={'+'.join(sorted(sources))} "
            f"| strong={a}+{b} | n={len(talalatok)} | ts={ts()}")
    print(f"proveniencia: {prov}")


def cmd_igealak(args):
    """5. lépés — igealak-szintű ellenőrzés: egy Strong minden ragozott alakja, emberi döntéshez."""
    strong = cli_strong(args.strong)
    if strong.startswith("H"):
        rows, src, scope = load_tahot(), "TAHOT_kivonat.tsv", "TAHOT-teljes"
    else:
        rows, src, scope = load_tagnt(), "TAGNT_kivonat.tsv", "TAGNT-teljes"

    hits = [r for r in rows if r["Strong-szám"] == strong]
    hits.sort(key=lambda r: r["_parsed"])

    print(f"# igealak-ellenőrzés {strong} — {len(hits)} szó-előfordulás")
    print("# igehely\tragozott_alak\tkiejtes\trovid_jelentes\tangol_tukorforditas")
    for r in hits:
        print(f"{r['Igehely']}\t{r['Ragozott alak']}\t{r['Kiejtés']}\t{r['Rövid jelentés']}\t{r['Angol tükörfordítás']}")
    print("# EMBERI DÖNTÉS: a fenti alakok binyan/igealak szerinti csoportosítása nem automatikus.")

    prov = f"scope={scope} | forras={src} | strong={strong} | n={len(hits)} | ts={ts()}"
    print(f"proveniencia: {prov}")


def cmd_lxx_hid(args):
    """6. lépés — LXX-híd: egy ÓSZ-igehely görög (LXX) megfelelője, és annak ÚSZ-előfordulásai.

    F42 / DT-F42f: a forrás a `konkordancia/LXX_OS/` (lxx-morph + GreekWordList, CC BY 4.0), a
    Károli-igehelyet az `igehely_karoli` oszlop adja; a szövegváltozatot a
    `lxx_os_import.ELSODLEGES_SLUG` választja. (A régi `LXX_kivonat_*.tsv` kivezetve.)
    A Strong G####-alakban áll (a TAGNT-hoz); üres, ha a GreekWordList nem ad Strongot."""
    import lxx_os_import as OS

    igehely = args.igehely.strip()
    adat_igehely = scope_adat_igehely(igehely)
    book, ch, v = parse_igehely(adat_igehely)
    slug = OS.elsodleges_slug(book)
    if slug is None:
        print(f"Nincs LXX_OS-fájl ehhez a könyvhöz: {book}", file=sys.stderr)
        sys.exit(1)
    path = KONK / "LXX_OS" / f"{slug}.tsv"
    if not path.exists():
        print(f"Hiányzó LXX-fájl: {path}", file=sys.stderr)
        sys.exit(1)

    rows = read_tsv(path, skip_comments=True)
    hits = [r for r in rows if r["igehely_karoli"] == adat_igehely]
    print(f"# LXX-híd {igehely} — {len(hits)} görög szó-előfordulás")
    if hits:
        print(f"# LXX-vers: {hits[0]['igehely_lxx']} (karoli_ok={hits[0]['karoli_ok'] or 'egyező'})")

    def strong_alak(s):
        # A GreekWordList néhány Strongja betűutótagos (pl. 3924a): a kimenet megtartja, a
        # TAGNT-keresés a betű nélküli G####-alakot használja. Üres/érvénytelen: "".
        try:
            return strong_normalizal(s or "", nyelv="G", utotag="megtart")
        except ValueError:
            return ""

    def strong_tagnt(s):
        return re.sub(r"[a-z]+$", "", strong_alak(s))

    for r in hits:
        print(f"{strong_alak(r['strong'])}\t{r['szoalak']}\t{r.get('morf', '')}")

    tagnt = load_tagnt()
    strongok = sorted({strong_tagnt(r["strong"]) for r in hits} - {""})
    print(f"# az LXX-Strongok ÚSZ-előfordulásai (híd-jelölt), max 10 versenként:")
    for s in strongok:
        nt_hits = sorted({r["Igehely"] for r in tagnt if r["Strong-szám"] == s},
                          key=lambda x: parse_igehely(x))
        print(f"  {s}: {len(nt_hits)} ÚSZ-vers — {', '.join(nt_hits[:10])}"
              + (" ..." if len(nt_hits) > 10 else ""))

    prov = (f"scope=range:{igehely} | forras=LXX_OS/{path.name}+TAGNT_kivonat.tsv "
            f"| n={len(hits)} | ts={ts()}")
    print(f"proveniencia: {prov}")


def cmd_tsk(args):
    """A5 — TSK-kereszthivatkozások lekérdezése egy (Károli-)igehelyre.

    A TSK KJV-kulcsú; a kulcsot (forrás és cél) a tsk_kulcs átváltó váltja
    Károli-versszámra (F114). ÚSZ: azonosság (kimondott korlát, N-F114a)."""
    igehely = args.igehely.strip()
    adat_igehely = scope_adat_igehely(igehely)
    nincs_par = []
    hits = list(tsk_kulcs.forras_sorok(load_tsk(), adat_igehely, nincs_par))
    hits.sort(key=lambda r: -int(r["Votes"]))

    print(f"# TSK {igehely} — {len(hits)} kapcsolódó igehely (Károli-kulcs)")
    if tsk_kulcs.karoli_to_kjv(adat_igehely) is None:
        print("# nincs KJV-pár: a vers (pl. zsoltárfelirat) nem kap TSK-t")
    for r in hits:
        print(f"{r['Kapcsolódó igehely magyar megjelenítése']}	Votes={r['Votes']}")
    if nincs_par:
        print(f"# {len(nincs_par)} sor kimarad: a célvers Károli-párja nincs (tsk_kulcs)")

    prov = (f"scope=range:{igehely} | forras=TSK_kereszthivatkozasok.tsv+Karoli_versmegfeleltetes.tsv "
            f"(tsk_kulcs, KJV->Károli) | n={len(hits)} | ts={ts()}")
    print(f"proveniencia: {prov}")


def cmd_karoli(args):
    """A5 — Károli-szöveg + Károli-KH lekérdezés egy igehelyre (4.7 — karoli_szo hozzárendeléshez)."""
    igehely = args.igehely.strip()
    karoli = load_karoli_1908()
    szoveg = karoli.get(scope_adat_igehely(igehely))
    if szoveg is None:
        print(f"Nincs Károli-szöveg ehhez: {igehely}", file=sys.stderr)
        sys.exit(1)
    print(f"# Károli 1908 — {igehely}")
    print(szoveg)

    try:
        step_key = scope_to_step(igehely)
    except ValueError as e:
        step_key = None

    kh_rows = load_karoli_kh()
    kh_nyers = [r for r in kh_rows if r["Igehely"] == step_key] if step_key else []
    # F181: a csak a MEK-ben álló, megerősített sorok is (karoli_kh_szuro.mek_sorok)
    if step_key:
        kh_nyers += karoli_kh_szuro.mek_sorok(step_key)
    # F177: csak a MEK-kel megerősített sor jut tovább (konkordancia/Karoli_KH_javitott.tsv, karoli_kh_szuro.elfogad);
    # a kiesik és a jelolt szintű sor nem (a jelöltlistán marad).
    kh_nyers = karoli_kh_szuro.egyedi(kh_nyers)  # F181.33 (DT-F181p): azonos kulcsú sor egyszer
    kh_hits = [r for r in kh_nyers if karoli_kh_szuro.elfogad(step_key, r["Kapcsolódó igehely"])]
    if len(kh_hits) < len(kh_nyers):
        print(f"# Károli-KH ({igehely}) — {len(kh_hits)} kapcsolódó igehely (megerősített); "
              f"{len(kh_nyers) - len(kh_hits)} sor nem megerősített (kiesik / jelölt), kihagyva "
              f"(konkordancia/Karoli_KH_javitott.tsv)")
    else:
        print(f"# Károli-KH ({igehely}) — {len(kh_hits)} kapcsolódó igehely")
    for r in kh_hits:
        print(karoli_kh_szuro.hu_megjelenites(r))  # F181 E6: a repó egységes könyvnevei (ApCsel), nem a HunKar `Csel`

    prov = (f"scope=range:{igehely} | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv "
            f"| n={len(kh_hits)} | ts={ts()}")
    print(f"proveniencia: {prov}")


_DOMEN_PLAIN_RE = re.compile(r'^[HG]\d{4}$')


def _domen_nyelv(strong):
    if strong[:1] in ("H", "A"):
        return "H"
    if strong[:1] == "G":
        return "G"
    return None


def _domen_match(rows, strong):
    if _DOMEN_PLAIN_RE.match(strong):
        return [r for r in rows if r["strong"] == strong]
    return [r for r in rows if r["strong_kod"] == strong]


_STRONG_PART_RE = re.compile(r'^([HAG])(\d{4})([a-f]?)$')


def _anomaly_valid_parts(nyers_ertek):
    """A nyers_ertek JSON-listájából kinyeri az érvényes Strong-részeket,
    ugyanazzal a szabállyal, mint az import (§2.2/1)."""
    try:
        raw_list = json.loads(nyers_ertek)
    except (ValueError, TypeError):
        return []
    parts = []
    for sc in raw_list:
        if sc == "":
            continue
        for part in sc.split("+"):
            if _STRONG_PART_RE.match(part):
                parts.append(part)
    return parts


def _anomaly_part_matches(part, strong):
    """Utótag nélküli H####/G#### bemenetnél normalizált illesztés, utótagos
    vagy A#### bemenetnél a részen, ahogy áll."""
    if _DOMEN_PLAIN_RE.match(strong):
        m = _STRONG_PART_RE.match(part)
        prefix, digits, _suffix = m.groups()
        normalized = ("H" if prefix in ("H", "A") else "G") + digits
        return normalized == strong
    return part == strong


def _matching_jelentes_nelkul(anom_rows, dataset_name, strong):
    matches = []
    for r in anom_rows:
        if r["szotar"] != dataset_name or r["tipus"] != "jelentes_nelkul":
            continue
        parts = _anomaly_valid_parts(r["nyers_ertek"])
        if any(_anomaly_part_matches(p, strong) for p in parts):
            matches.append(r)
    return matches


def _print_anomaly_warnings(dataset_name, matches):
    for r in matches:
        print(f"# figyelem: elemzetlen {dataset_name}-bejegyzés illeszkedik — "
              f"{r['entry_id']} {r['lemma']} {r['nyers_ertek']}")
    if matches:
        print("# (a forrásban szerepel, de jelentés-elemzés és domén nélkül: "
              "SDBH_SDGNT_anomaliak.tsv, jelentes_nelkul — nem negatív lelet)")


def cmd_domen(args):
    """3. használat (4.3) — szemantikai domén lekérdezés (SDBH/SDGNT): mező-tágítás 1 Stronggal, elhatárolás 2-vel."""
    # F62 / DT-F62a: az egyszerű H####/G#### argumentum a CLI szigorú ellenőrzésén megy át
    # (H779 -> hiba a helyes alakkal). KIVÉTEL: a `domen` saját kódtere — A#### és betűutótagos
    # (H0032a) `strong_kod` — nem SEMA 1.2 (nincs ilyen STRONG-típus), ezt a függvény nem
    # normalizálja; a `_anomaly_part_matches` A->H leképezése is e kódtér szabálya.
    strongok = [cli_strong(s) if re.match(r"^[HG]\d+$", s.strip().upper()) else s.strip()
                for s in args.strong]
    if len(strongok) > 2:
        print("A `domen` legfeljebb két Strong-kódot fogad el.", file=sys.stderr)
        sys.exit(1)

    nyelvek = {_domen_nyelv(s) for s in strongok}
    if None in nyelvek or len(nyelvek) > 1:
        print("Vegyes nyelvű vagy ismeretlen előtagú Strong-kód(ok) — a `domen` "
              "csak azonos nyelvű (H/A vagy G) argumentumot fogad el.", file=sys.stderr)
        sys.exit(1)
    nyelv = nyelvek.pop()

    dataset_name = "SDBH" if nyelv == "H" else "SDGNT"
    dataset_rows = read_tsv_skip_comments(ADAT / "datasetek.tsv")
    ds = [r for r in dataset_rows if r["dataset"] == dataset_name]
    allapot = ds[0]["allapot"] if ds else "ismeretlen"
    if allapot != "elerheto":
        print(
            f"A `domen` parancs előfeltétele ({dataset_name} import) nem teljesült.\n"
            f"adat/datasetek.tsv szerint a {dataset_name} állapota: {allapot!r}.\n"
            "A parancs nem ad ki eredményt, mert az üres/hiányzó eredmény a helyes "
            "viselkedés (nincs helyettesítő adat kitalálva).",
            file=sys.stderr,
        )
        sys.exit(2)

    if dataset_name == "SDBH":
        rows = load_sdbh_domenek()
        scope, forras = "SDBH-v0.9.2", "SDBH_domenek.tsv+SDBH_SDGNT_anomaliak.tsv"
    else:
        rows = load_sdgnt_domenek()
        scope, forras = "SDGNT-v1.1", "SDGNT_domenek.tsv+SDBH_SDGNT_anomaliak.tsv"

    anom_rows = load_sdbh_sdgnt_anomaliak()

    if len(strongok) == 1:
        strong = strongok[0]
        hits = _domen_match(rows, strong)
        matches = _matching_jelentes_nelkul(anom_rows, dataset_name, strong)
        domenkodok = sorted({r["domen_kod"] for r in hits if r["domen_kod"] != "—"})
        n = len(domenkodok)

        if not hits:
            if matches:
                print(f"# domen {strong} — nincs elemzett {dataset_name}-bejegyzés")
                _print_anomaly_warnings(dataset_name, matches)
            else:
                print(f"# domen {strong} — nincs {dataset_name}-bejegyzés "
                      "(a szótár nem teljes: hiányzó bejegyzés nem negatív lelet)")
            prov = f"scope={scope} | forras={forras} | strong={strong} | n=0 | ts={ts()}"
            print(f"proveniencia: {prov}")
            sys.exit(0)

        print(f"# domen {strong} — {len(hits)} jelentés-egység, {n} domén")
        _print_anomaly_warnings(dataset_name, matches)
        for r in sorted(hits, key=lambda r: (r["lexid"], r["domen_kod"])):
            domen_label = r["domen"] if r["domen_kod"] != "—" else "domén nélkül"
            print(f"{r['strong_kod']}\t{r['nyelv']}\t{r['lemma']}\t{r['lexid']}\t"
                  f"{r['glossza']}\t{r['domen_kod']}\t{domen_label}")

        queried_strongs = {r["strong"] for r in hits}
        for domen_kod in domenkodok:
            domain_rows = [r for r in rows if r["domen_kod"] == domen_kod]
            domen_label = domain_rows[0]["domen"] if domain_rows else ""
            all_strongs = sorted({r["strong"] for r in domain_rows})
            print(f"## {domen_kod} {domen_label} ({len(all_strongs)} Strong)")
            tarsak = sorted(s for s in all_strongs if s not in queried_strongs)
            for tars in tarsak:
                glosszak = sorted({r["glossza"] for r in domain_rows if r["strong"] == tars})
                print(f"{tars}\t{'; '.join(glosszak)}")

        prov = f"scope={scope} | forras={forras} | strong={strong} | n={n} | ts={ts()}"
        print(f"proveniencia: {prov}")
        sys.exit(0)

    # elhatárolás — két Strong
    strong_a, strong_b = strongok
    hits_a = _domen_match(rows, strong_a)
    hits_b = _domen_match(rows, strong_b)
    matches_a = _matching_jelentes_nelkul(anom_rows, dataset_name, strong_a)
    matches_b = _matching_jelentes_nelkul(anom_rows, dataset_name, strong_b)
    _print_anomaly_warnings(dataset_name, matches_a)
    _print_anomaly_warnings(dataset_name, matches_b)

    kodok_a = {r["domen_kod"] for r in hits_a if r["domen_kod"] != "—"}
    kodok_b = {r["domen_kod"] for r in hits_b if r["domen_kod"] != "—"}
    kozos = sorted(kodok_a & kodok_b)
    n = len(kozos)

    if not kozos:
        print("# nincs közös domén")
        prov = (f"scope={scope} | forras={forras} | strong={strong_a}+{strong_b} "
                f"| n=0 | ts={ts()}")
        print(f"proveniencia: {prov}")
        sys.exit(0)

    print(f"# domen {strong_a} {strong_b} — {n} közös domén")
    for domen_kod in kozos:
        domain_rows = [r for r in rows if r["domen_kod"] == domen_kod]
        domen_label = domain_rows[0]["domen"] if domain_rows else ""
        print(f"## {domen_kod} {domen_label}")
        for label, hits in ((strong_a, hits_a), (strong_b, hits_b)):
            for r in sorted(hits, key=lambda r: r["lexid"]):
                if r["domen_kod"] == domen_kod:
                    print(f"{label}\t{r['lexid']}\t{r['glossza']}")

    prov = (f"scope={scope} | forras={forras} | strong={strong_a}+{strong_b} "
            f"| n={n} | ts={ts()}")
    print(f"proveniencia: {prov}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_parser():
    szulo = argparse.ArgumentParser(add_help=False)
    p = argparse.ArgumentParser(
        prog="lekerdez.py",
        description="Determinisztikus lekérdező CLI — ATALAKITASI_TERV.md.md F2.",
    )
    # A kapcsoló az alparancs előtt és után is megadható (az alparancs-szintű
    # alapérték SUPPRESS, hogy ne írja felül a főparancs értékét).
    for cel in (p, szulo):
        cel.add_argument("--naplo", metavar="ID",
                         **({} if cel is p else {"default": argparse.SUPPRESS}),
                         help="a proveniencia-sor naplózása: létező motívum-ID → adat/auditok.tsv, "
                              "F<szám> feladatkód → naplok/<KÓD>_lekerdezesek.tsv")
        cel.add_argument("--lepes", choices=NAPLO_LEPESEK,
                         **({} if cel is p else {"default": argparse.SUPPRESS}),
                         help="a --naplo mellett kötelező kutatási lépés-kód")
    sub = p.add_subparsers(dest="parancs", required=True)

    sp = sub.add_parser("gerinc", parents=[szulo], help="1. lépés — gerinc-metszet N szakasz között")
    sp.add_argument("szakasz", nargs="+", help="pl. '1Móz 3' '1Móz 6:1-8'")
    sp.set_defaults(func=cmd_gerinc)

    sp = sub.add_parser("scan", parents=[szulo], help="3. lépés — teljes scan egy Strong-számra")
    sp.add_argument("strong")
    sp.add_argument("--szakasz", help="opcionális szűkítés egy tartományra")
    sp.set_defaults(func=cmd_scan)

    sp = sub.add_parser("eredet", parents=[szulo], help="a szó eredete — Strong, OSHL/Thayer/LSJ forrásonként, közös gyök család")
    sp.add_argument("strong")
    sp.set_defaults(func=cmd_eredet)

    sp = sub.add_parser("kollokacio", parents=[szulo], help="4. lépés — két Strong együttes előfordulása egy versben")
    sp.add_argument("strong_a")
    sp.add_argument("strong_b")
    sp.set_defaults(func=cmd_kollokacio)

    sp = sub.add_parser("igealak", parents=[szulo], help="5. lépés — egy Strong minden ragozott alakja")
    sp.add_argument("strong")
    sp.set_defaults(func=cmd_igealak)

    sp = sub.add_parser("lxx-hid", parents=[szulo], help="6. lépés — egy ÓSZ-igehely LXX-megfelelője + ÚSZ-hidak")
    sp.add_argument("igehely")
    sp.set_defaults(func=cmd_lxx_hid)

    sp = sub.add_parser("tsk", parents=[szulo], help="TSK-kereszthivatkozások egy igehelyre")
    sp.add_argument("igehely")
    sp.set_defaults(func=cmd_tsk)

    sp = sub.add_parser("karoli", parents=[szulo], help="Károli-szöveg + Károli-KH egy igehelyre")
    sp.add_argument("igehely")
    sp.set_defaults(func=cmd_karoli)

    sp = sub.add_parser("domen", parents=[szulo], help="szemantikai domén (SDBH/SDGNT) — mező-tágítás 1 Stronggal, elhatárolás 2-vel")
    sp.add_argument("strong", nargs="+")
    sp.set_defaults(func=cmd_domen)

    return p


# ---------------------------------------------------------------------------
# Önnaplózás (F61, DT-F61a): --naplo ID --lepes KÓD
# ---------------------------------------------------------------------------

NAPLO_LEPESEK = ("A5", "B2", "B3", "B4", "adhoc")
FELADATKOD_MINTA = re.compile(r"^F\d+$")
AUDITOK = ADAT / "auditok.tsv"
NAPLOK_MAPPA = ROOT / "naplok"
CSATORNA_JEL = " | csatorna=cli"
PROV_ELOTAG = "proveniencia: "


def _motivum_idk(motivumok_tsv):
    """A motivumok.tsv `id` oszlopa (split('\t'), csv nélkül)."""
    idk = set()
    fej = None
    with open(motivumok_tsv, encoding="utf-8", newline="") as f:
        for sor in f:
            sor = sor.rstrip("\r\n")
            if not sor or sor.startswith("#"):
                continue
            mezok = sor.split("\t")
            if fej is None:
                fej = mezok
                continue
            idk.add(mezok[0])
    return idk


def naplo_celfajl(naplo_id, auditok=None, naplok_mappa=None, motivumok_tsv=None):
    """A --naplo ID három ága: létező motívum -> auditok.tsv; F<szám> -> a feladat
    saját naplófájlja; minden más -> None (hiba)."""
    auditok = AUDITOK if auditok is None else auditok
    naplok_mappa = NAPLOK_MAPPA if naplok_mappa is None else naplok_mappa
    motivumok_tsv = ADAT / "motivumok.tsv" if motivumok_tsv is None else motivumok_tsv
    if naplo_id in _motivum_idk(motivumok_tsv):
        return Path(auditok)
    if FELADATKOD_MINTA.match(naplo_id):
        return Path(naplok_mappa) / f"{naplo_id}_lekerdezesek.tsv"
    return None


def naplosor_hozzafuz(celfajl, naplo_id, lepes, prov, datum):
    """Hozzáfűzés duplikáció nélkül. True, ha írt; False, ha a sor már megvolt.
    Az utolsó sort írás előtt ellenőrzi (sorvég, oszlopszám); eltérésnél ValueError."""
    sor_uj = "\t".join([naplo_id, lepes, prov, datum])
    celfajl = Path(celfajl)
    if not celfajl.exists():
        celfajl.parent.mkdir(parents=True, exist_ok=True)
        with open(celfajl, "w", encoding="utf-8", newline="\n") as f:
            f.write("# Lekerdezes-naplo (lekerdez.py --naplo). Kulcs nincs. Sema: adat/SEMA.md 2.9\n")
            f.write("id\tlepes\tproveniencia\tdatum\n")
    with open(celfajl, encoding="utf-8", newline="") as f:
        tartalom = f.read()
    if tartalom and not tartalom.endswith("\n"):
        raise ValueError(f"{celfajl}: az utolsó sor nem \n-re végződik")
    sorok = tartalom.split("\n")[:-1]
    for sor in reversed(sorok):
        if sor and not sor.startswith("#"):
            if len(sor.split("\t")) != 4:
                raise ValueError(f"{celfajl}: az utolsó sor nem 4 oszlopú")
            break
    if sor_uj in sorok:
        return False
    with open(celfajl, "a", encoding="utf-8", newline="\n") as f:
        f.write(sor_uj + "\n")
    return True


class _ProvFogo:
    """A stdout köré: a `proveniencia: ` sorokhoz hozzáfűzi a csatornát, és gyűjti őket."""

    def __init__(self, mogotte):
        self._m = mogotte
        self._puffer = ""
        self.provok = []

    def write(self, szoveg):
        self._puffer += szoveg
        while "\n" in self._puffer:
            sor, self._puffer = self._puffer.split("\n", 1)
            if sor.startswith(PROV_ELOTAG):
                sor += CSATORNA_JEL
                self.provok.append(sor[len(PROV_ELOTAG):])
            self._m.write(sor + "\n")
        return len(szoveg)

    def flush(self):
        self._m.flush()

    def __getattr__(self, nev):
        return getattr(self._m, nev)


def futtat_naplozva(args, auditok=None, naplok_mappa=None, motivumok_tsv=None):
    """Az alparancs futtatása; --naplo esetén a kiírt proveniencia-sor(ok) naplózása.
    Hiba (érvénytelen ID/lépés, sikertelen alparancs) esetén semmit nem ír."""
    sir_ellenorzes(args)
    konyv_ellenorzes(args)
    naplo_id = getattr(args, "naplo", None)
    lepes = getattr(args, "lepes", None)
    if naplo_id is None:
        if lepes is not None:
            print("hiba: a --lepes csak a --naplo mellett használható", file=sys.stderr)
            sys.exit(1)
        args.func(args)
        return
    if lepes not in NAPLO_LEPESEK:
        print(f"hiba: a --naplo mellett kötelező a --lepes ({' | '.join(NAPLO_LEPESEK)})",
              file=sys.stderr)
        sys.exit(1)
    cel = naplo_celfajl(naplo_id, auditok, naplok_mappa, motivumok_tsv)
    if cel is None:
        print(f"hiba: a --naplo ID ('{naplo_id}') nem létező motívum és nem feladatkód (F<szám>); "
              "semmi nem íródott", file=sys.stderr)
        sys.exit(1)
    fogo = _ProvFogo(sys.stdout)
    eredeti = sys.stdout
    sys.stdout = fogo
    kilepes = None
    try:
        args.func(args)
    except SystemExit as e:
        kilepes = e
    finally:
        sys.stdout = eredeti
    if kilepes is not None and kilepes.code not in (0, None):
        raise kilepes
    datum = datetime.datetime.now(datetime.timezone.utc).strftime("%Y.%m.%d")
    for prov in fogo.provok:
        try:
            ir = naplosor_hozzafuz(cel, naplo_id, lepes, prov, datum)
        except ValueError as e:
            print(f"hiba: {e}", file=sys.stderr)
            sys.exit(1)
        print(f"# napló: {'hozzáfűzve' if ir else 'már megvolt'} -> {cel.name}", file=sys.stderr)
    if kilepes is not None:
        raise kilepes


def main():
    parser = build_parser()
    args = parser.parse_args()
    futtat_naplozva(args)


if __name__ == "__main__":
    main()
