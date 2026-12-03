# F0.81 átadó 6 (a hatodik utód → hetedik)

- **Kész (ág `claude/agitated-jennings-55fa33`):** N256 (8 tapadt szám), N258 (1) (szakasz-nézeti horgonyzás), N257 (2) (4 hamis „[…]”), a zárójel-besorolás (eszkoz + TSV + jelentés): `naplok/F0.81_D_jelentes.md`.
- **Nem kész / akadály:** N258 (2) a `bdb_jp_sefaria.tsv` két sora: a Sefaria-gyorsítótár (`D:\pardes_tanu`) nincs a VPS-en, ott kell futtatni a `bdb_sefaria_tanu.py tabla --ts 2026-11-16` parancsot. H0101: elvetve (nincs gépi tanú). N257 (1) (H4673 „biztos”): `bdb_vers_jelentes.py` logika, nyitva. A Batch nem indult (0 USD; a VPS-en nincs `PARDES_API`).
- **Csapda (a gép sora):** a hátul-jegy (`--hatul`) a gazda 15 egymás utáni teljes kapuja mögött 40–75 percet várt; az `--ir` futások egyenként ~9 perc tiszta futásidő. A `pkill -f "gepsor.py ..."` a saját shellt is megölheti (a minta a parancsban is áll): pid szerint ölj.
- **Előd-hiány:** az `F081_atado_5.md` és a `claude/f081-n258-javit` ág nincs a repóban és az origin-en sem; ha megvan a helyi gépen, az N258 (1) az ott levő változattal egybevetendő (az enyém a `forras_javit.py` `hivatkozas_sorok` fallbackje).
- **Következő, ha folytatódik:** a 46 fordítási hiba (BDB 29, Thayer 17; `naplok/F0.81_D_zarojel_besorolas.tsv`) kézi mintaolvasása; a nyersjel-mérőszám szakaszhatár-mentesítése (218c-sor, nem ez a szál).
