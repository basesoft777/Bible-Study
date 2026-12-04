#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/teszt_szo_eredet.py — F262: a szó eredetének közös kiolvasója.

A számok a naplok/FABLE_VALASZ_NYELVI_HATTER_2026-12-04.md és a
naplok/GYOKKOTES_AR_MERES_2026-12-04.md méréseiből valók (saját vers: H2416 449,
H5315 683, G4151 351, G5590 96, H8415 35; OSHL-család tag / új vers: H2416 6 / +254,
H5315 2 / +3, H8415 1 / +0).

    python eszkozok/teszt_szo_eredet.py
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZK = Path(__file__).resolve().parent
sys.path.insert(0, str(ESZK))
import szo_eredet as se  # noqa: E402
import lekerdez  # noqa: E402


def _sor_ut(fajl, g):
    with open(se.KONK / fajl, encoding="utf-8") as f:
        for sor in f:
            if sor.startswith(g + "\t"):
                return sor.rstrip("\n").split("\t")[2]
    raise KeyError(g)


def _sor(e, forras, cimke_resz):
    return [s for s in e["sorok"] if s["forras"].startswith(forras) and cimke_resz in s["cimke"]]


class HeberMerek(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.e = {s: se.kiolvas(s) for s in ("H2416", "H5315", "H8415")}

    def _csalad(self, s):
        return _sor(self.e[s], "OSHL", "család")[0]

    def test_saját_vers_a_mérés_szerint(self):
        for s, n in (("H2416", 449), ("H5315", 683), ("H8415", 35)):
            maga = [t for t in self._csalad(s)["tagok"] if t["maga"]][0]
            self.assertEqual(maga["versek"], n, s)

    def test_oshl_csalad_tag_es_uj_vers(self):
        for s, tag, uj in (("H2416", 6, 254), ("H5315", 2, 3), ("H8415", 1, 0)):
            c = self._csalad(s)
            self.assertEqual((len(c["tagok"]), c["uj_versek"]), (tag, uj), s)
            self.assertEqual(self.e[s]["n"], tag)

    def test_versszam_egyezik_a_scannel(self):
        for s in ("H2416", "H8415"):
            ki = subprocess.run([sys.executable, str(ESZK / "lekerdez.py"), "scan", s],
                                capture_output=True, text=True, encoding="utf-8", check=True).stdout
            n = int(ki.split("—")[1].split("igehely")[0])
            maga = [t for t in self._csalad(s)["tagok"] if t["maga"]][0]
            self.assertEqual(maga["versek"], n, s)

    def test_strong_egy_lepes_es_gyok(self):
        self.assertIn("H2421", _sor(self.e["H2416"], "Strong", "from, egy lépés")[0]["szoveg"])
        self.assertIn("H1949", _sor(self.e["H8415"], "Strong", "from, egy lépés")[0]["szoveg"])
        # a tehóm: a Strong הום, az OSHL/BDB תהם — forrásonként külön sor, ítélet nélkül
        self.assertIn("תהם", _sor(self.e["H8415"], "OSHL", "gyök")[0]["szoveg"])
        self.assertIn("נפשׁ", _sor(self.e["H5315"], "OSHL", "gyök")[0]["szoveg"])

    def test_cimke_kozos_gyok_nem_egyezik(self):
        sz = se.szoveg(self.e["H5315"])
        self.assertIn("közös gyök", sz)
        self.assertNotIn("egyezik", sz)

    def test_proveniencia(self):
        p = se.proveniencia(self.e["H2416"])
        for resz in ("scope=", "forras=", "strong=H2416", "n=6", "ts="):
            self.assertIn(resz, p)


class GorogMerek(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.e = {s: se.kiolvas(s) for s in ("G4151", "G5590")}

    def _tagok(self, s):
        return {t["strong"]: t for t in _sor(self.e[s], "Strong (egyforrású)", "család")[0]["tagok"]}

    def test_saját_vers(self):
        self.assertEqual(self._tagok("G4151")["G4151"]["versek"], 351)
        self.assertEqual(self._tagok("G5590")["G5590"]["versek"], 96)

    def test_lemma_szerinti_csalad_a_szam_szerinti_felett(self):
        t = self._tagok("G4151")
        # a Strong-lánc 5 tagja (a Fable-mérés alsó korlátja) benne van …
        self.assertGreaterEqual(len(t), 5)
        self.assertEqual(t["G4152"]["versek"], 21)
        # … és az összetett szavak, amelyeknek az eredete nem önálló Strong-szám, is
        for g in ("G1606", "G2315"):
            self.assertIn(g, t)
            self.assertTrue(t[g]["onallo_strong_nelkuli_eredet"], g)
        t5 = self._tagok("G5590")
        for g in ("G5591", "G5592", "G5593", "G0404"):
            self.assertIn(g, t5)
        self.assertEqual((t5["G5591"]["versek"], t5["G5592"]["versek"], t5["G5593"]["versek"]), (5, 3, 3))

    def test_thayer_es_lsj_fej(self):
        self.assertEqual(_sor(self.e["G4151"], "Thayer", "fej")[0]["szoveg"], "πνέω")
        self.assertIn("ψύχω", _sor(self.e["G5590"], "Thayer", "fej")[0]["szoveg"])
        # az LSJ hallgatása ψυχή-nél kiírva
        lsj = _sor(self.e["G5590"], "LSJ", "fej")[0]["szoveg"]
        self.assertIn("nem negatív lelet", lsj)

    def test_egyforrasu_jelolve(self):
        self.assertIn("egyforrású", se.szoveg(self.e["G4151"]))
        self.assertIn("nincs OSHL-megfelelő", se.szoveg(self.e["G4151"]))


class Szetvalasztas(unittest.TestCase):
    def test_from_es_compare_kulon(self):
        r = se.strong_szarmaztatas_heber("a primitive root (compare H2421)")
        self.assertEqual(r, {"from": [], "vo": ["H2421"], "egyeb": []})
        r = se.strong_szarmaztatas_heber("or תְּהֹם; from H1949 (compare H430 and H0431)")
        self.assertEqual(r["from"], ["H1949"])
        self.assertEqual(r["vo"], ["H0430", "H0431"])
        r = se.strong_szarmaztatas_heber("from H12 and H345")
        self.assertEqual(r["from"], ["H0012", "H0345"])
        r = se.strong_szarmaztatas_heber("feminine of H7")
        self.assertEqual(r, {"from": [], "vo": [], "egyeb": ["H0007"]})
        # a „from the same as” NEM származtatás (a brief szerint egyéb viszony)
        r = se.strong_szarmaztatas_heber("from the same as H5")
        self.assertEqual(r, {"from": [], "vo": [], "egyeb": ["H0005"]})
        # a „from” módosítóval is származtatás (F262 ellenőri lelet: 145 szócikk)
        r = se.strong_szarmaztatas_heber("from the plural of H1121 and H3292")
        self.assertEqual(r["from"], ["H1121", "H3292"])
        # „corresponding to”, „the same root as”, „akin to”: egyéb viszony, nem származtatás
        for nyers, h in (("from a root corresponding to H142", "H0142"), ("from the same root as H2459", "H2459"),
                         ("from an unused root akin to H1897", "H1897"), ("from the same form as H7", "H0007")):
            r = se.strong_szarmaztatas_heber(nyers)
            self.assertEqual((r["from"], r["egyeb"]), ([], [h]), nyers)
        r = se.strong_szarmaztatas_heber("from the root of H1129")
        self.assertEqual(r["from"], ["H1129"])
        r = se.strong_szarmaztatas_heber("from active participle of H1984")
        self.assertEqual(r["from"], ["H1984"])

    def test_gorog_normalizalas(self):
        self.assertEqual(se.norm_gorog("πνεῦμα"), "πνευμα")
        self.assertEqual(se.norm_gorog("ψύχω"), "ψυχω")
        self.assertEqual(se.norm_gorog("λόγος"), se.norm_gorog("λογός"))
        self.assertEqual(se.norm_gorog("ΠΑΣ"), "πασ")

    def test_fej_zarojel(self):
        self.assertEqual(se.thayer_fej_zarojel("G4151 — πνεῦμα πνεύματος, τό (πνέω), Greek writings: 1. x"), "πνέω")
        self.assertIsNone(se.thayer_fej_zarojel("G1606 — ἐκπνέω : 1 aorist x (from (Soph))"))
        self.assertIsNone(se.lsj_fej_zarojel("ψῡχ-ή, ἡ, life, λύθη ψ. τε μένος τε"))

    def test_fej_zarojel_valos_szocikkeken(self):
        def sor(fajl, g):
            return _sor_ut(fajl, g)
        # hamis negatívok (ellenőri lelet): a zárójel belsejében vágott fej
        self.assertIn("akin", se.thayer_fej_zarojel(sor("Thayer_teljes.tsv", "G0018")))
        self.assertIn("from", se.thayer_fej_zarojel(sor("Thayer_teljes.tsv", "G0040")))
        self.assertIn("προφημι", se.thayer_fej_zarojel(sor("Thayer_teljes.tsv", "G4396")))
        # hamis pozitívok: nem eredet-jellegű zárójelek
        for g in ("G5207", "G0907", "G1100"):
            self.assertIsNone(se.thayer_fej_zarojel(sor("Thayer_teljes.tsv", g)), g)
        for g in ("G3056", "G1515", "G1100"):
            self.assertIsNone(se.lsj_fej_zarojel(sor("LSJ_teljes.tsv", g)), g)
        # a valódi eredet-zárójelet nem takarja el egy korábbi rövidítés
        self.assertIn("ἔρδω", se.lsj_fej_zarojel(sor("LSJ_teljes.tsv", "G2041")))


class TobbGyok(unittest.TestCase):
    def test_h6030_gyokonkent_kulon_csalad_es_egyedi_n(self):
        e = se.kiolvas("H6030")
        csaladok = _sor(e, "OSHL", "család")
        self.assertEqual(len(csaladok), 3)  # három OSHL-gyök, külön sor
        for c in csaladok:
            self.assertEqual(len([t for t in c["tagok"] if t["maga"]]), 1)  # a szó gyökönként egyszer
        # n = a különböző Strong-számok száma, nem a sorok összege
        self.assertEqual(e["n"], len({t["strong"] for c in csaladok for t in c["tagok"]}))
        self.assertEqual(e["n"], 10)

    def test_gorog_homonima_index_nem_csalad(self):
        e = se.kiolvas("G1510")
        csalad = _sor(e, "Strong (egyforrású)", "család (")[0]["tagok"]
        tagok = {t["strong"] for t in csalad}
        kerdes = {t["strong"] for t in _sor(e, "Strong (egyforrású)", "homonim-indexes")[0]["tagok"]}
        self.assertNotIn("G0549", tagok)  # ἄπειμι „menni” (ειμι.1)
        self.assertIn("G0549", kerdes)
        self.assertIn("G0548", tagok)  # ἄπειμι „távol lenni”, index nélküli „ειμι”


class Hallgatas(unittest.TestCase):
    """Mesterséges mini-táblák: a forrás hallgatása kiírva, nem néma."""

    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        d = Path(self.d.name)

        def ir(nev, sorok):
            (d / nev).write_text("\n".join("\t".join(s) for s in sorok) + "\n", encoding="utf-8")
        ir("Strong_szotar.tsv", [["Strong-szám", "Szótő", "Kiejtés", "Szófaj", "Gyök/Származtatás", "Jelentés"],
                                 ["H0001", "אָב", "x", "főnév", "a primitive word", "father"],
                                 ["G0001", "Α", "x", "", "of Hebrew origin", "alpha"]])
        ir("OSHL_lexikalis_index.tsv", [["strong", "strong_eredeti", "twot", "bdb_id", "nyelv", "oshl_id", "lemma",
                                         "atiras", "szofaj", "def_en", "etym_tipus", "etym_cel", "gyok"],
                                        ["H0001", "1", "4a", "a.ae.ab", "heber", "aac", "אָב", "ʾāb", "N", "father",
                                         "single", "—", "—"]])
        ir("TAHOT_kivonat.tsv", [["Igehely", "Strong-szám", "x"], ["1Móz 1:1", "H0001", "a"]])
        ir("TAGNT_kivonat.tsv", [["Igehely", "Strong-szám", "x"], ["Mt 1:1", "G0001", "a"]])
        ir("Thayer_teljes.tsv", [["Strong_padded", "Strong_eredeti", "Teljes_szocikk"], ["G0001", "G1", "G1 — Α : first letter"]])
        ir("LSJ_teljes.tsv", [["Strong_padded", "Strong_eredeti", "Teljes_szocikk"], ["G0001", "G1", "Α α, first letter"]])

    def tearDown(self):
        self.d.cleanup()

    def test_heber_hallgatas(self):
        sz = se.szoveg(se.kiolvas("H0001", konk=self.d.name))
        self.assertIn("nem ad „from H…” származtatást; nem negatív lelet", sz)
        self.assertIn("nincs gyökcsaládja", sz)
        self.assertIn("nem negatív lelet", sz)

    def test_gorog_hallgatas(self):
        sz = se.szoveg(se.kiolvas("G0001", konk=self.d.name))
        self.assertEqual(sz.count("nem negatív lelet"), 4)  # Strong, Thayer, LSJ, család

    def test_hibas_strong(self):
        for rossz in ("H9999", "X1", "H1"):
            with self.assertRaises(ValueError):
                se.kiolvas(rossz, konk=self.d.name)


class Naplozas(unittest.TestCase):
    def test_auditok_ba_irja_a_proveniencia_sort(self):
        with tempfile.TemporaryDirectory() as d:
            aud = Path(d) / "auditok.tsv"
            args = lekerdez.build_parser().parse_args(
                ["eredet", "H8415", "--naplo", "TEREMT-001", "--lepes", "B4"])
            lekerdez.futtat_naplozva(args, auditok=aud)
            sorok = aud.read_text(encoding="utf-8").splitlines()
            adat = [s for s in sorok if s.startswith("TEREMT-001\tB4\t")]
            self.assertEqual(len(adat), 1)
            self.assertIn("strong=H8415", adat[0])
            self.assertIn("csatorna=cli", adat[0])


if __name__ == "__main__":
    unittest.main()
