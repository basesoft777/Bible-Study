#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
szo_eredet.py — a szó eredetének közös kiolvasója (F262, DT1042; Fable-válasz
1., 4., 5., 6. javaslat: naplok/FABLE_VALASZ_NYELVI_HATTER_2026-12-04.md).

Egy Strong-számhoz determinisztikusan, a `konkordancia/` tábláiból kiolvassa, mit mond
a szó eredetéről minden forrás — forrásonként KÜLÖN sorban, rangsor és alapértelmezett
forrás nélkül, ítélet nélkül:

  héber:  Strong-származtatás (egy lépés: a „from H…” származtatás, a „compare H…”
          külön „vö.” sor, az egyéb viszony külön), OSHL-gyök (BDB-azonosítóval) és
          -család;
  görög:  Strong-származtatás, Thayer-fej, LSJ-fej, és a család szótári alak (lemma,
          ékezet nélkül normalizálva) szerint kötve, egyforrásúként jelölve.

A rokonság címkéje „közös gyök”, nem „egyezik”. A forrás hallgatása kiírva („… nem
negatív lelet”). A családtag versszámmal áll (versek nélkül), a tulajdonnév jelölve,
nem kiszűrve. A gyökcsalád NEM jelölt: nem megy az adat/jeloltek.tsv-be (DT1041).

A modul nem importálja a lekerdez.py-t (a lekerdez.py importálja őt). TSV-olvasás
split('\\t')-tel, csv modul nélkül (CLAUDE.md „TSV-olvasás”).
"""

import datetime
import re
import sys
import unicodedata
from pathlib import Path

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = Path(__file__).resolve().parent.parent
KONK = ROOT / "konkordancia"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from strong_util import strong_normalizal  # noqa: E402

CIMKE_KOZOS_GYOK = "közös gyök"
HALLGAT_JEL = "nem negatív lelet"

# ---------------------------------------------------------------------------
# Táblaolvasás (csv modul nélkül)
# ---------------------------------------------------------------------------


def ts():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M") + "Z"


def _tsv_sorok(ut):
    """Az adatsorok mezőlistái; a '#'-sorokat és az üres sort kihagyja; az első adatsor
    a fejléc, a többit dict-ként adja."""
    ki = []
    fej = None
    with open(ut, encoding="utf-8", newline="") as f:
        for sor in f:
            sor = sor.rstrip("\r\n")
            if not sor or sor.startswith("#"):
                continue
            mezok = sor.split("\t")
            if fej is None:
                fej = mezok
                continue
            if len(mezok) != len(fej):
                raise ValueError(f"{ut}: {len(mezok)} mező a fejléc {len(fej)} mezője helyett")
            ki.append(dict(zip(fej, mezok)))
    return ki


def _sor_kulcs_szerint(ut, kulcs):
    """Az első sor, amelynek első mezője a kulcs (a nagy Thayer/LSJ táblához: nem tölti be
    az egészet). Nincs találat: None."""
    elo = kulcs + "\t"
    with open(ut, encoding="utf-8", newline="") as f:
        for sor in f:
            if sor.startswith(elo):
                return sor.rstrip("\r\n").split("\t")
    return None


def _versek(ut, strongok):
    """{strong: {igehely, …}} a megadott Strong-számokra (a scan egyezése: a TAHOT/TAGNT
    kivonat „Strong-szám” oszlopának pontos egyezése, különböző „Igehely”-ek)."""
    kell = set(strongok)
    ki = {s: set() for s in kell}
    elso = True
    with open(ut, encoding="utf-8", newline="") as f:
        for sor in f:
            if elso:
                elso = False
                continue
            mezok = sor.split("\t", 2)
            if len(mezok) > 1 and mezok[1] in kell:
                ki[mezok[1]].add(mezok[0])
    return ki


def _norm_strong(s):
    try:
        return strong_normalizal(s)
    except ValueError:
        return s


# ---------------------------------------------------------------------------
# Héber: Strong-származtatás — „from” és „compare” szétválasztva
# ---------------------------------------------------------------------------

_SZAMLISTA = r"H\d+(?:(?:\s*,\s*|\s+and\s+|\s+or\s+)H\d+)*"
_COMPARE = re.compile(r"compare\s+(" + _SZAMLISTA + r")")
# „from [a plural of / the root of / active participle of …] H…”; a „from the same as H…” NEM
# származtatás (a szó ugyanabból ered, mint a megnevezett), az egyéb viszonyok közé megy.
_FROM = re.compile(r"\bfrom\s+(?!the same as\b)(?:[A-Za-z' ]{0,40}?\s)?(" + _SZAMLISTA + r")")


_NEM_SZARMAZTATAS = re.compile(r"corresponding|\bsame\b|akin|identical|equivalent|similar|\blike\b")


def strong_szarmaztatas_heber(nyers):
    """A Strong „Gyök/Származtatás” szövegének szétválasztása egy lépésre:
    {from: [H…], vo: [H…], egyeb: [H…]}. A „from H…” az egyetlen származtatás; a
    „compare H…” vö. (nem származtatás); minden más H-hivatkozás (feminine of, the same
    as, corresponding to, for …) egyéb viszony, a nyers szöveg szó szerint is megvan."""
    vo, hatra = [], nyers
    for m in _COMPARE.finditer(nyers):
        vo += re.findall(r"H\d+", m.group(1))
    hatra = _COMPARE.sub(" ", nyers)
    from_, maradek, utolso = [], "", 0
    for m in _FROM.finditer(hatra):
        if _NEM_SZARMAZTATAS.search(m.group(0)):
            continue  # „from a root corresponding to / the same root as / akin to H…”: egyéb viszony
        from_ += re.findall(r"H\d+", m.group(1))
        maradek += hatra[utolso:m.start()]
        utolso = m.end()
    maradek += hatra[utolso:]
    egyeb = re.findall(r"H\d+", maradek)

    def ki(lista):
        out = []
        for h in lista:
            n = _norm_strong(h)
            if n not in out:
                out.append(n)
        return out
    return {"from": ki(from_), "vo": ki(vo), "egyeb": ki(egyeb)}


# ---------------------------------------------------------------------------
# Görög: lemma-normalizálás, Thayer-/LSJ-fej
# ---------------------------------------------------------------------------


def norm_gorog(s):
    """Ékezet, lehelet, iota-aláírás nélkül, kisbetűsen; a végső sigma σ."""
    d = unicodedata.normalize("NFD", s)
    d = "".join(c for c in d if not unicodedata.combining(c))
    return d.lower().replace("ς", "σ")


def _gorog_szavak(s):
    return re.findall(r"[α-ω]+", norm_gorog(s))


def _gorog_szavak_indexszel(s):
    """(szó, index): a Strong homonima-indexe („ειμι.1”) megmarad; index nélkül None."""
    return [(m.group(1), m.group(2)) for m in re.finditer(r"([α-ω]+)(?:\.(\d+))?", norm_gorog(s))]


_BETU = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF\u0590-\u05FF]{2,}")
_NEM_EREDET = re.compile(r"^(?:but\b|imperfect\b|Winer|from Homer|male\b|\d|v\. infr|Note\b)")
_KULCSSZO = re.compile(r"^(?:akin|from|perhaps|apparently|probably|cf\.?|compare|prob\.)\b")


def _zarojelek(szoveg, hatar):
    """A szöveg első `hatar` jelén belüli kerek zárójeles csoportok (kiegyensúlyozva,
    egymásba ágyazva is); a lezáratlan csoport a vizsgált szakasz végéig tart."""
    ki, mely, kezd = [], 0, None
    for j, c in enumerate(szoveg[:hatar]):
        if c == "(":
            if mely == 0:
                kezd = j
            mely += 1
        elif c == ")" and mely > 0:
            mely -= 1
            if mely == 0:
                ki.append(szoveg[kezd + 1:j].strip())
    if mely > 0 and kezd is not None:  # a forrás kiegyensúlyozatlan zárójele (pl. Thayer G0018): a fej végéig
        ki.append(szoveg[kezd + 1:hatar].strip())
    return ki


def _eredetszeru(csoport):
    """Eredet-jellegű-e a zárójel: görög/héber szót vagy kulcsszót (akin, from, …) tartalmaz,
    és nem ismert nem-eredet minta (but …, imperfect …, Winer …, szám). Heurisztika: a
    kimenet a zárójel szövegét szó szerint adja, kézi olvasásra."""
    c = csoport.strip()
    if not c or _NEM_EREDET.match(c):
        return False
    return bool(_BETU.search(c) or _KULCSSZO.match(c))


def _fej_zarojel(szoveg, hatar, szigoru=False):
    """Az első eredet-jellegű zárójel. `szigoru` (LSJ): görög szóval kezdődik, és nem tartalmaz
    számot (forráshely-hivatkozás: „from AB 363”, „Alc.Com. 32”)."""
    for c in _zarojelek(szoveg, hatar):
        if not _eredetszeru(c):
            continue
        if szigoru and (not _BETU.match(c) or re.search(r"\d", c)):
            continue
        return c[:200]
    return None


def _thayer_fej(szocikk):
    """A fej a „G… — ” előtag után a szinten (0. zárójelmélység) első kettősponttal,
    pontosvesszővel vagy „n. ” sorszámmal végződő rész, legfeljebb 300 jel."""
    t = re.sub(r"^G\d+\s+—\s+", "", szocikk)
    mely = 0
    for j, c in enumerate(t[:300]):
        if c == "(":
            mely += 1
        elif c == ")":
            mely = max(0, mely - 1)
        elif mely == 0 and (c in ":;" or (c.isdigit() and t[j + 1:j + 3] == ". ")):
            return t[:j]
    return t[:300]


def thayer_fej_zarojel(szocikk):
    """A Thayer-fej első eredet-jellegű zárójele (heurisztika), különben None."""
    return _fej_zarojel(_thayer_fej(szocikk), 300)


def lsj_fej_zarojel(szocikk):
    """Az LSJ-szócikk első ~150 jelén belüli első eredet-jellegű zárójel (heurisztika)."""
    return _fej_zarojel(szocikk, 150, szigoru=True)


# ---------------------------------------------------------------------------
# A kiolvasó
# ---------------------------------------------------------------------------


def _tagok_sora(tagok):
    return tagok


def _heber(strong, tabla, versek_ut, csalad=True):
    szotar = tabla["szotar"]
    row = szotar.get(strong)
    sorok = []
    # --- Strong ---------------------------------------------------------
    nyers = row["Gyök/Származtatás"]
    sz = strong_szarmaztatas_heber(nyers)

    def jel(lista):
        return ", ".join(f"{h} {szotar[h]['Szótő']}" if h in szotar else h for h in lista)
    sorok.append({"forras": "Strong", "cimke": "származtatás (nyers)", "szoveg": nyers or "(üres)"})
    if sz["from"]:
        sorok.append({"forras": "Strong", "cimke": "származtatás (from, egy lépés)",
                      "szoveg": jel(sz["from"]),
                      "adat": {"hivatkozasok": [(h, szotar[h]["Szótő"] if h in szotar else "") for h in sz["from"]]}})
    else:
        sorok.append({"forras": "Strong", "cimke": "származtatás (from, egy lépés)",
                      "szoveg": f"a Strong-szótár nem ad „from H…” származtatást; {HALLGAT_JEL}"})
    if sz["vo"]:
        sorok.append({"forras": "Strong", "cimke": "vö. (compare; nem származtatás)",
                      "szoveg": jel(sz["vo"])})
    if sz["egyeb"]:
        sorok.append({"forras": "Strong", "cimke": "egyéb hivatkozás (nem „from”)",
                      "szoveg": jel(sz["egyeb"])})
    # --- OSHL ------------------------------------------------------------
    oshl = tabla["oshl"]
    sajat = [r for r in oshl if r["strong"] == strong]
    tagok = []
    gyokok = []
    if not sajat:
        sorok.append({"forras": "OSHL", "cimke": "gyök és család",
                      "szoveg": f"az OSHL-index nem tartalmazza a szót; {HALLGAT_JEL}"})
    else:
        oshl_id = {r["oshl_id"]: r for r in oshl}
        gyoksorok = {}
        for r in sajat:
            if r["etym_tipus"] == "sub":
                g = oshl_id.get(r["etym_cel"])
                if g is not None:
                    gyoksorok[g["oshl_id"]] = g
            elif r["etym_tipus"] == "main":
                gyoksorok[r["oshl_id"]] = r
        if not gyoksorok:
            sorok.append({"forras": "OSHL", "cimke": "gyök és család",
                          "szoveg": f"az OSHL-nek nincs gyökcsaládja a szóhoz (single / —); {HALLGAT_JEL}"})
        gyok_adat = []
        for g in gyoksorok.values():
            gyok = g["gyok"] if g["gyok"] != "—" else g["lemma"]
            tagid = [g["oshl_id"]] + [x for x in g["etym_cel"].split(",") if x and x != "—"]
            # a gyökcsalád Strong-számos tagjai (a szó maga is, külön jelölve)
            ertek = {}
            for tid in tagid:
                t = oshl_id.get(tid)
                if t is None or not t["strong"].startswith("H"):
                    continue
                e = ertek.setdefault(t["strong"], {"lemma": t["lemma"], "szofaj": set(), "bdb": t["bdb_id"]})
                e["szofaj"].add(t["szofaj"])
            gyok_adat.append((g, gyok, ertek))
        mind = sorted({s for _, _, e in gyok_adat for s in e})
        v = _versek(versek_ut, mind) if mind and csalad else {m: set() for m in mind}
        sajat_v = v.get(strong, set())
        lattott = {}
        for g, gyok, ertek in gyok_adat:
            gyokok.append(gyok)
            sorok.append({"forras": "OSHL", "cimke": "gyök",
                          "szoveg": f"{gyok} (oshl_id={g['oshl_id']}, bdb_id={g['bdb_id']}"
                                    f"{', Strong-szám nélküli gyökszócikk' if not g['strong'].startswith('H') else ''})",
                          "adat": {"gyok": gyok}})
            tg, ujak = [], set()
            for s in sorted(ertek):
                t = {"strong": s, "szo": szotar[s]["Szótő"] if s in szotar else ertek[s]["lemma"],
                     "szofaj": "/".join(sorted(ertek[s]["szofaj"])),
                     # tulajdonnév: ha az OSHL minden szófaja Np; vegyes szófajnál nem jelöljük egésznek
                     "tulajdonnev": all(z.startswith("Np") for z in ertek[s]["szofaj"]),
                     "maga": s == strong, "gyok": gyok, "versek": len(v[s])}
                tg.append(t)
                if not t["maga"]:
                    ujak |= v[s]
                lattott.setdefault(s, t)
            ujak -= sajat_v
            if not csalad:
                continue
            if tg:
                sorok.append({"forras": "OSHL", "cimke": f"család ({CIMKE_KOZOS_GYOK}; a szó maga is tag; gyök: {gyok}, {g['oshl_id']})",
                              "szoveg": f"{len(tg)} tag, a szón kívül {len(ujak)} új vers; versszám a TAHOT-ban",
                              "tagok": tg, "uj_versek": len(ujak)})
            else:
                sorok.append({"forras": "OSHL", "cimke": f"család (gyök: {gyok}, {g['oshl_id']})",
                              "szoveg": f"nincs Strong-számos tag az OSHL-gyök alatt; {HALLGAT_JEL}"})
        tagok = [lattott[s] for s in sorted(lattott)]
    return {"szo": row["Szótő"], "sorok": sorok, "tagok": tagok,
            "forrasfajlok": ["Strong_szotar.tsv", "OSHL_lexikalis_index.tsv"] + (["TAHOT_kivonat.tsv"] if csalad else []),
            "scope": "Strong+OSHL+TAHOT-teljes" if csalad else "Strong+OSHL"}


def _gorog(strong, tabla, versek_ut, csalad=True):
    szotar = tabla["szotar"]
    row = szotar[strong]
    nyers = row["Gyök/Származtatás"]
    sorok = []
    # --- Strong ---------------------------------------------------------
    refs = []
    for m in re.finditer(r"\(G(\d+)\)", nyers):
        g = _norm_strong("G" + m.group(1))
        if g not in refs:
            refs.append(g)
    sorok.append({"forras": "Strong", "cimke": "származtatás (nyers)", "szoveg": nyers or "(üres)"})
    if refs:
        sorok.append({"forras": "Strong", "cimke": "származtatás (G-számos hivatkozás)",
                      "szoveg": ", ".join(f"{g} {szotar[g]['Szótő']}" if g in szotar else g for g in refs),
                      "adat": {"hivatkozasok": [(g, szotar[g]["Szótő"] if g in szotar else "") for g in refs]}})
    else:
        sorok.append({"forras": "Strong", "cimke": "származtatás (G-számos hivatkozás)",
                      "szoveg": f"a Strong-szócikk nem nevez meg Strong-számos eredetet; {HALLGAT_JEL}"})
    # --- Thayer, LSJ -----------------------------------------------------
    for forras, ut, fn in (("Thayer", KONK / "Thayer_teljes.tsv", thayer_fej_zarojel),
                           ("LSJ", KONK / "LSJ_teljes.tsv", lsj_fej_zarojel)):
        ut = tabla["utak"].get(forras, ut)
        r = _sor_kulcs_szerint(ut, strong)
        if r is None:
            sorok.append({"forras": forras, "cimke": "fej zárójele",
                          "szoveg": f"nincs szócikk a táblában; {HALLGAT_JEL}"})
            continue
        z = fn(r[2])
        if z:
            sorok.append({"forras": forras, "cimke": "fej zárójele", "szoveg": z, "adat": {"zarojel": z}})
        else:
            sorok.append({"forras": forras, "cimke": "fej zárójele",
                          "szoveg": f"a szócikk feje nem ad zárójeles eredetet; {HALLGAT_JEL}"})
    if not csalad:   # a lap (F263) csak a forrásonkénti eredetet kéri: a család és a TAGNT-versszámok kimaradnak
        return {"szo": row["Szótő"], "sorok": sorok, "tagok": [],
                "forrasfajlok": ["Strong_szotar.tsv", "Thayer_teljes.tsv", "LSJ_teljes.tsv"],
                "scope": "Strong+Thayer+LSJ"}
    # --- család: szótári alak (lemma) szerint, ékezet nélkül ---------------
    kulcsok = {norm_gorog(row["Szótő"])}
    gyokok = []
    for g in refs:
        if g in szotar:
            kulcsok.add(norm_gorog(szotar[g]["Szótő"]))
            gyokok.append(szotar[g]["Szótő"])

    def tulaj(r):
        return "tulajdonnév" in r["Szófaj"] or r["Szótő"][:1].isupper()

    def tag(s, r, maga=False):
        return {"strong": s, "szo": r["Szótő"], "szofaj": r["Szófaj"], "tulajdonnev": tulaj(r),
                "maga": maga, "onallo_strong_nelkuli_eredet": "nem önálló Strong-számos" in r["Gyök/Származtatás"]}
    tagok, kerdes = [], []
    for s, r in szotar.items():
        if s == strong or not s.startswith("G"):
            continue
        biztos = norm_gorog(r["Szótő"]) in kulcsok
        kerdes_van = False
        for szo, index in _gorog_szavak_indexszel(r["Gyök/Származtatás"]):
            if szo in kulcsok:
                if index is None:
                    biztos = True
                else:
                    kerdes_van = True  # a Strong homonima-indexe: nem eldönthető, melyik azonos szóra utal
        if biztos:
            tagok.append(tag(s, r))
        elif kerdes_van:
            kerdes.append(tag(s, r))
    tagok.append(tag(strong, row, maga=True))
    tagok.sort(key=lambda t: t["strong"])
    kerdes.sort(key=lambda t: t["strong"])
    v = _versek(versek_ut, [t["strong"] for t in tagok + kerdes])
    ujak = set()
    for t in tagok + kerdes:
        t["versek"] = len(v[t["strong"]])
    for t in tagok:
        if not t["maga"]:
            ujak |= v[t["strong"]]
    ujak -= v[strong]
    kulcs_szoveg = ", ".join(sorted(kulcsok))
    if len(tagok) > 1:
        sorok.append({"forras": "Strong (egyforrású)",
                      "cimke": f"család ({CIMKE_KOZOS_GYOK}; szótári alak szerint kötve: {kulcs_szoveg}; a szó maga is tag)",
                      "szoveg": f"{len(tagok)} tag, a szón kívül {len(ujak)} új vers; versszám a TAGNT-ben; "
                                "görögül nincs OSHL-megfelelő, a család egyforrású; a lemma-kötés a "
                                "homonim szavakat egybeteheti",
                      "tagok": tagok, "uj_versek": len(ujak)})
    else:
        sorok.append({"forras": "Strong (egyforrású)", "cimke": "család",
                      "szoveg": f"nincs más szó, amelynek szótári származtatása a lemmára ({kulcs_szoveg}) "
                                f"hivatkozna; {HALLGAT_JEL}"})
    if kerdes:
        sorok.append({"forras": "Strong (egyforrású)",
                      "cimke": "homonim-indexes származtatás (nem eldönthető, nincs a családtagok közt)",
                      "szoveg": f"{len(kerdes)} szó, amelynek Strong-származtatása a lemmára indexszel utal "
                                "(pl. „ειμι.1”): a tábla nem mondja meg, melyik azonos alakú szóra; a tagszámba "
                                "és az új versekbe nem számít",
                      "tagok": kerdes})
    return {"szo": row["Szótő"], "sorok": sorok, "tagok": tagok,
            "forrasfajlok": ["Strong_szotar.tsv", "Thayer_teljes.tsv", "LSJ_teljes.tsv", "TAGNT_kivonat.tsv"],
            "scope": "Strong+Thayer+LSJ+TAGNT-teljes"}


def kiolvas(strong, konk=None, csalad=True):
    """Egy normalizált Strong-szám (H0430, G4151) eredet-kiolvasása.

    `konk`: a táblák mappája (alap: konkordancia/); a tesztek felülírhatják. `csalad=False`: a család és
    a versszámok (TAHOT/TAGNT) nélkül, csak a forrásonkénti eredet (a lapgenerátor, F263). Hibás vagy
    nem létező Strong-számra ValueError."""
    konk = Path(konk) if konk is not None else KONK
    if not re.match(r"^[HG]\d{4,5}$", strong):
        raise ValueError(f"érvénytelen Strong-szám: {strong!r}")
    szotar = {r["Strong-szám"]: r for r in _tsv_sorok(konk / "Strong_szotar.tsv")}
    if strong not in szotar:
        raise ValueError(f"{strong}: nincs ilyen szócikk a Strong_szotar.tsv-ben")
    tabla = {"szotar": szotar,
             "utak": {"Thayer": konk / "Thayer_teljes.tsv", "LSJ": konk / "LSJ_teljes.tsv"}}
    if strong.startswith("H"):
        tabla["oshl"] = _tsv_sorok(konk / "OSHL_lexikalis_index.tsv")
        eredmeny = _heber(strong, tabla, konk / "TAHOT_kivonat.tsv", csalad)
        eredmeny["nyelv"] = "héber"
    else:
        eredmeny = _gorog(strong, tabla, konk / "TAGNT_kivonat.tsv", csalad)
        eredmeny["nyelv"] = "görög"
    eredmeny["strong"] = strong
    eredmeny["n"] = len(eredmeny["tagok"])
    return eredmeny


def szoveg(e):
    """Az eredmény kiírható alakja (a proveniencia-sor nélkül)."""
    ki = [f"# eredet {e['strong']} {e['szo']} — {e['nyelv']}; forrásonként külön sor, rangsor nélkül"]
    for s in e["sorok"]:
        ki.append(f"[{s['forras']}] {s['cimke']}: {s['szoveg']}")
        for t in s.get("tagok", []):
            jel = []
            if t["maga"]:
                jel.append("a szó maga")
            if t["tulajdonnev"]:
                jel.append("tulajdonnév")
            if t.get("onallo_strong_nelkuli_eredet"):
                jel.append("összetett: az eredete nem önálló Strong-szám")
            ki.append(f"    {t['strong']} {t['szo']} {t['szofaj']} — {t['versek']} vers"
                      + (f" ({'; '.join(jel)})" if jel else ""))
    return "\n".join(ki)


def proveniencia(e):
    """A `proveniencia: ` sor tartalma (a lekerdez.py más parancsainak alakja)."""
    return (f"scope={e['scope']} | forras={'+'.join(e['forrasfajlok'])} | strong={e['strong']} "
            f"| n={e['n']} | ts={ts()}")
