# F241 KI22.18 — a K-INDOK próbái (ELVETVE, 2026-12-23)

**Lelet:** két 20 soros próba futott, a 631 elutasított sor olvasása nem indult el; a szerkesztő a hatókört a Károli-szó háló
összesítő soraira szűkítette (`KAROLI_HALO.md`). A próbák ítéletei és a gépi előszűrő eredménye **nem használhatók**.

- Ok: az Opus-ellenőr a második mintán 2 hibás ítéletet talált (396, 805), a gépi előszűrő `igaz` sorai közt pedig
  szövegbeli ellenőrzés nélküli állításokat (a „szót fordítja” mondatokat a gép csak a szó meglétével nézte).
- A `csomag.py` és a tesztje törölve (a git-előzményben a `711682155` commitig megvan), hogy gépi ítélete ne látsszon
  használhatónak; a próbák részletes táblája ugyanott.
