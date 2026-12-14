# F241-K54: a pontcím újramérése a #1243 után, az S9-USZ-EGYELEMU első mérése és az elfogadott pontosság (2026-12-14)

**Első lelet:** a pontcím pontossága 5/18 = 0,28 (n=20 a 321-ből: 90 hiba + 231 név szerint nyitott; a hiba-réteg 5/5, a nyitott réteg 0/13). Az orkesztrátor döntése szerint ez elfogadott pontosság, nem HIBA. A 29 okból bukó módban ma 4-en lenne HIBA. Mérés: `python eszkozok/szamlalo_pontossag.py --allapot` | scope=a munkafa 29 oka, a main 91a486bc1-en | forras=adat/hibaokok.tsv × adat/szamlalo_meresek.tsv × naplok/K54_meres/*.tsv | ts=2026-12-14.

*Gazda: Opus 5.5; mérés: `szamlalo-ellenor` (Sonnet 5.5); kód: Sonnet-alágens; lapgen nem futott. Ág `claude/f241-k54-pontcim`. A `hibaokok.tsv`-hez és a számlálókhoz nem nyúltam.*

- **pontcim:** a számláló 90 hibát (ebből fordított 4) és 231 név szerint nyitottat ad. Minta: 20 véletlen (seed 241), ebből 6 hiba és 14 nyitott.
  - VALÓDI 5 (mind generátor: a glossza ott áll a HU-szakaszban, a pontcím mégis üres), ÁLPOZITÍV 13 (mind a nyitott rétegben), NEM ELDÖNTHETŐ 2.
  - Álpozitív-osztályok: (a) véges igés vagy névmásos versfordítás, önálló glossza nélkül; (b) vitatott olvasat, szövegkritika; (c) igehely-példatár, használati megjegyzés.
  - Szűkítési javaslat (egy sor, nem munka): a név szerint nyitott (`kontextusfuggo`/`nem_eldontheto`) sorok a minta szerint nem hibák; a pontosság a hiba-rétegen 5/5.
- **Elfogadott pontosság (a kapu új mezője):** a `szamlalo_meresek.tsv` `elfogadva` oszlopa. Alakja `elfogadott pontosság <X.XX> (…)`, döntéshivatkozással (`DT<nnn>` vagy `DT-F…`); az X.XX-nek egyeznie kell a mérésből újraszámolt pontossággal. Ha a mező ilyen, a küszöb alatti pontosság (n ≥ 10) nem HIBA, hanem jelzés; rossz alak, hiányzó döntés vagy eltérő érték HIBA. A diffben megváltozott elfogadás friss mérést kér; a DT-szám cseréje (számkiosztás) nem változás. A többi szabályt (nyitott + 0, a kész ok ÁLNEGATÍV-ja, elavult mérés, teljesség) nem oldja fel. Döntés: DT-F241kelf (`dontesek/uj/f241-k54-pontcim.md`): az orkesztrátor, 2026-12-14 („egy újramérés; 0,8 alatt „elfogadott pontosság” sor”); a szerkesztő, 2026-12-14: „ne legyen belőle végtelen történet. valószinű ez nem lesz null hibás”. Ma csak a pontcím sorában áll.
- **S9-USZ-EGYELEMU (kész, 0):** első mérés. 0 találat; a számláló forrást számol (a `lapgen_sablonok.tsv` egyelemű sablonsorai, a `hatastortenet.py` hívása). A 6 ismert hely javított. A lapon álló hely (ISTENTISZT-001 9. blokk) friss, javítás utáni lapkimenet híján nem mérhető.

**Bukó módban ma HIBA lenne (4):**
- SECE-HEBER-BETUCSERE (0,36): a C5 utáni záró kör.
- gondolatjel_nem_jelentes (kész, ÁLNEGATÍV 4/4): a pontcím-gazda PR-ja után.
- HU-ILLESZT-SZEMELYJEL és HEBER-SORREND-MAGYAR-ATRENDEZ: új okok, mérés-sor nélkül; a gazdájuk vagy egy következő kör méri.

**Független ellenőrzés (Opus 5.5):** 1. kör ELTÉRÉS 4: az elfogadás nem volt a mért értékhez kötve, hiányzott a döntés-helyőrző, hamis SEMA-példa, páratlan zárójel; javítva. 2. kör ELTÉRÉS 2: a helyőrző merge utáni cseréje változásnak számított, a DT-minta szóhatár nélkül illeszkedett; javítva. Több újraellenőrzés nem fut (a /elteres K korlátja).
