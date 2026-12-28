"""KK4: a Károli-versmegfeleltetés táblájának összeállítása a KK1b tervezetből, az F91- és az F117/F146-javítással,
a zárolt javítósorokkal és a versszám-napló visszajátszásával (KI23.3).

A konkordancia/Karoli_versmegfeleltetes.tsv kanonikus adat (KI23.3, 2026-12-23): ez a generátor többé nem írhatja, a
javítás csak csere-naplóval történik. Más célfájl a KK4_KIMENET környezeti változóval adható meg; ott a
versmegf_javitas őre dönt. A javítótábla kiürülése után a zárolt sorokat (naplok/BEOLVASZTAS/tobbi/versmegf_zar.tsv) a
kanonikus táblából veszi (csak olvasva, soronkénti SHA-1-gyel ellenőrizve); a héber versszámokat a
naplok/BEOLVASZTAS/versszam/naplo.tsv visszajátszása adja. Enélkül a lánc a régi versszámokat állítaná elő.
"""
import sys
import hashlib
import os

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

KANONIKUS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "konkordancia", "Karoli_versmegfeleltetes.tsv")
out_path = os.environ.get("KK4_KIMENET", "konkordancia/Karoli_versmegfeleltetes.tsv")


def kanonikus_cel(ut):
    """Igaz, ha a feloldott, abszolút út a kanonikus tábla (ebben vagy másik munkapéldányban)."""
    cel = os.path.realpath(ut)
    if os.path.exists(cel) and os.path.exists(KANONIKUS) and os.path.samefile(cel, KANONIKUS):
        return True
    vege = os.path.join(os.path.basename(os.path.dirname(cel)), os.path.basename(cel))
    return os.path.normcase(vege) == os.path.normcase(os.path.join("konkordancia", "Karoli_versmegfeleltetes.tsv"))


if kanonikus_cel(out_path):
    sys.exit("KK4: MEGÁLLT, semmi nem íródott. A cél (%s) a kanonikus versmegfeleltetési tábla; ez kanonikus adat, "
             "javítani csak csere-naplóval szabad (minta: naplok/BEOLVASZTAS/versszam/versszam_naplo.py). Próbafuttatás "
             "más célfájlra: KK4_KIMENET=<út>." % os.path.realpath(out_path))

LXX_MORPH_COMMIT = "c91f6b1e8fb3ba37df701e6ae31f675ace71a2b2"
VERSE_PAIRS_SHA256 = "3a91c571f1f32545f78397a256fdfa5124bcbcbc42902411a8a93209dcb2e985"

rows_by_karoli = {}
with open("naplok/KAROLI_KK1b_kulcstabla_tervezet.tsv", encoding="utf-8") as f:
    f.readline()
    f.readline()
    for line in f:
        parts = line.rstrip("\n").split("\t")
        if len(parts) < 6:
            continue
        igehely_karoli, igehely_kjv, igehely_mt, osztaly, forras, megjegyzes = parts[:6]
        rows_by_karoli.setdefault(igehely_karoli, []).append(
            (igehely_kjv, igehely_mt, osztaly, forras, megjegyzes))

final_rows = []
osszevont = []
for igehely_karoli, sorok in sorted(rows_by_karoli.items()):
    if len(sorok) == 1:
        final_rows.append((igehely_karoli,) + sorok[0])
        continue
    # tobb sor - preferaljuk az explicit "kezi"-t a "kezi_identitas_javitas" felett
    kezi_sorok = [s for s in sorok if s[3] == "kezi"]
    if len(kezi_sorok) == 1:
        final_rows.append((igehely_karoli,) + kezi_sorok[0])
        osszevont.append((igehely_karoli, "kezi_elsobbseget_elvez_identitas_felett", len(sorok)))
    elif len(kezi_sorok) > 1:
        # tobb explicit kezi forras is ugyanoda mutat (pl. Pred 2:25+2:26 -> 2:26 osszevonas)
        raw_forrasok = ";".join(s[4] for s in kezi_sorok)
        igehely_kjv, igehely_mt, osztaly, forras, _ = kezi_sorok[0]
        final_rows.append((igehely_karoli, igehely_kjv, igehely_mt, osztaly,
                            "kezi_tobbforrasu_osszevonas", raw_forrasok))
        osszevont.append((igehely_karoli, "tobb_kezi_forras_osszevonva", len(sorok)))
    else:
        # nem vart eset - az elsot tartjuk meg, jelezve
        final_rows.append((igehely_karoli,) + sorok[0])
        osszevont.append((igehely_karoli, "VARATLAN_TOBBSOR_NEM_KEZI", len(sorok)))

fejlec = [
    "# GENERÁLT: naplok/KAROLI_KK4_tabla_veglegesit.py — kézzel nem szerkesztendő.",
    f"# forras: lxx-morph@{LXX_MORPH_COMMIT} (verse_pairs.jsonl, TVTMS-alapu MT-KJV kulcs, CC BY 4.0) "
    f"+ Karoli_1908.tsv + TAHOT_kivonat.tsv + eszkozok/lxx_kivonat_fetch_v2.py KEZI_ELTOLASOK",
    f"# sha256(verse_pairs.jsonl)={VERSE_PAIRS_SHA256}",
    "# proveniencia: forras=KAROLI_KULCS_BRIEF.md KK4 (2. menet) | ts=2026-09-25",
    "igehely_karoli\tigehely_kjv\tigehely_mt\tosztaly\tforras\tmegjegyzes",
]
sorok = fejlec + ["\t".join(r) for r in final_rows]

# F91 (DT-F91a A1, DT-F91c): a feliratos zsoltarok igehely_kjv oszlopa az LXX_OS-etalonbol.
# A szabaly egy helyen el: eszkozok/f91_versmegf_javit.py (ezt importaljuk, nem duplikaljuk).
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "eszkozok"))
import f91_versmegf_javit
# A javito rogzitett ts=2026-10-14 erteke a SZABALY datuma (az F91 A1-javitas idobelyege), nem a futase.
sorok = f91_versmegf_javit.javit(sorok)

# F117 (DT-F117a–e): az A–D′ osztályú táblahibák javítása a verziózott kézi bemenetből
# (konkordancia/Karoli_versmegfeleltetes_javitas.tsv). A szabály egy helyen él: eszkozok/versmegf_javitas.py
# (felülír + pótol, halmaz-őrrel: a bemeneten kívüli sor nem változhat). Az F91 UTÁN fut.
import versmegf_javitas
# KI23.3: a napló-őr (`naplo_or`) a napló visszajátszása UTÁN fut, ezért a `javit()` kapja meg a javítótáblát (így maga
# nem hívja az őrt; a halmaz-őr fut).
javitas = versmegf_javitas.betolt()
sorok = versmegf_javitas.javit(sorok, javitas=javitas)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "BEOLVASZTAS", "versszam"))
import versszam_naplo

_alap, naplosorok = versszam_naplo.naplo_bont(versszam_naplo.olvas(versszam_naplo.NAPLO))


def zarolt_potlas(sorok):
    """A javítótáblából már kikerült zárolt sorok a kanonikus táblából, a napló visszajátszása ELŐTTI alakjukban
    (a naplóval írt cellák visszaállítva); a zár SHA-1-ével nem egyező sornál a lánc megáll, nem ír."""
    zar = versmegf_javitas.zar_betolt()
    hiany = {k for k in zar if k not in javitas}
    if not hiany:
        return sorok
    with open(KANONIKUS, encoding="utf-8", newline="") as f:
        kanon = [s for s in f.read().split("\n") if s]
    adat = {s.split("\t")[0]: s.split("\t") for s in kanon if not s.startswith("#")}
    for n in reversed(naplosorok):
        k = versszam_naplo.vers(n)
        if k in hiany and k in adat:
            adat[k][versmegf_javitas.FEJ.index(n["mezo"])] = n["regi"]
    hibas = sorted(k for k in hiany
                   if k not in adat or versmegf_javitas.sor_hash("\t".join(adat[k])) != zar[k][1])
    if hibas:
        sys.exit("KK4: MEGÁLLT, semmi nem íródott. %d zárolt sor hiányzik vagy eltér a zártól (%s …)."
                 % (len(hibas), ", ".join(hibas[:5])))
    jegyzetek = versmegf_javitas.JEGYZETEK
    fej = [s for s in sorok if s.startswith("#") and not s.startswith(jegyzetek)]
    fej += [s for s in kanon if s.startswith(jegyzetek)]
    uj = {s.split("\t")[0]: s for s in sorok if not s.startswith("#")}
    oszlopfej = uj.pop("igehely_karoli")
    uj.update((k, "\t".join(adat[k])) for k in hiany)
    return fej + [oszlopfej] + [uj[k] for k in sorted(uj)]


sorok = zarolt_potlas(sorok)
sorok = versszam_naplo.visszajatszas("\n".join(sorok) + "\n", naplosorok)[:-1].split("\n")
versmegf_javitas.naplo_or(sorok, javitas=javitas)

# LF sorvég minden platformon (a .gitattributes is *.tsv eol=lf)
with open(out_path, "w", encoding="utf-8", newline="\n") as out:
    out.write("\n".join(sorok) + "\n")

print(f"Tervezetbol valasztott: {len(final_rows)} adatsor; a vegleges tablaban: "
      f"{sum(1 for s in sorok if s and not s.startswith('#')) - 1} adatsor -> {out_path}")
print(f"Osszevont/duplikalt-feloldott sorok: {len(osszevont)}")
for o in osszevont:
    print(" ", o)

with open(out_path, "rb") as f:
    print("sha256:", hashlib.sha256(f.read()).hexdigest())
