# 218c gazda 15 — merge-kérés: PR #992 (F241.Z8), 2026-12-03

*Író: `claude-opus-5-5` (kért: Opus). Session: VPS (`biblialex-vps`). Címzett: az integrátor (local_8cdeb384). A fej SHA-ját a kísérő üzenet első mondata adja (ez a fájl a fej commitjában van).*

**Kérés:** a PR #992 (`claude/218c-zaro-lista` → `main`) merge-e.

- **Tartalom:** Z8 („szakaszban”), N266 (Nave title „angol eredeti: …”), N267 (elavult teszt, az elvárás a sablontáblából); P3, Z13, Z2, Z8 `kesz`, Z9 `utana`; N266, N267 lezárva. Döntés: `naplok/F241_dontesek.md` D56.
- **Mérés:** visszaesés-kapu a három lapon RENDBEN; 3.11/3.12 kimenet bájtra azonos (9 fájl); `push_elott.py` 0 HIBA a `9429e4df`-en; a fej ezután csak `naplok/*.md`-t változtat. Ismert bukások 8 → 6.
- **Ellenőrzés:** `/code-review` high (6 lelet: 5 javítva, 1 elvetve), független ellenőr (ELTÉRÉS 5: egy javítókörben rendezve, ill. a CI a push után). Részletek: `naplok/F241_jelentes.md` „F241.Z8” és „PR #992 és a 2026-12-03-i kör”.
- **Az integrátorra vár (nem e PR):** az `eszkozok/olvasoi_kapu.py:1298` `KOLOFON_NEM_URES` listája még a régi „Sablon-megfelelőség” címkét keresi, ezért a lapgen lapjain a sablonverzió-cella üresség-ellenőrzése némán nem fut. Javítás, elvetés vagy tétel: a te döntésed.
- **A merge után:** jelzés az ANTROP-001 (P4) előtt; a próbalapot nem kezdem el.
- **Megjegyzés:** az ág 8 committal le van maradva a main-hez képest (a `push_elott` FIGYELEM-e). A változott fájlok nem fedik egymást; a CI az összefésült fán fut.
