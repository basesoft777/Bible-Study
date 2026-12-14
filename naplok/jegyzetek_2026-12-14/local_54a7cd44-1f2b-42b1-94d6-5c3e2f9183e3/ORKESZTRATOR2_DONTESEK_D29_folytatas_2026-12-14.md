# D29-jelöltek, folytatás (2026-12-14 éjjel) — az ORKESZTRATOR2_DONTESEK_D29_2026-12-13.md kiegészítése

- **Talált hiba (nyitott tételnek, N-helyőrzővel a következő doku-PR-ban):** `eszkozok/bdb_jelolt/teszt_bont.py` 3 teszt a main-en is bukik (`test_allapotok`; `test_hivatkozas_sorok` — az F240.L8-sor indokára F34/F46-ot vár; `test_nezet_csak_jovahagyott_elteres` — `egyeb` eltérés). A #1228 nem okozza. Kérdés: a CI miért nem futtatja.
- **Bent:** #1210 (90441e4f; a hibaok-kereso Bash nélkül, a szűrő kivéve), #1221 (bd5a38c6), #1222 (2e24e7db; Codex: fail-closed kapu + kifelé-olvasás napló; élő próba: a fejléc-utasítást a Codex betartja), #1226 (2e5adc89). Mért: nyers `codex exec --sandbox read-only` a mappán kívül is olvas.
- **A Codex-kapu mellékhatása (mért, 2026-12-14):** a `codex_or.py` minden „codex” szót tartalmazó Bash-parancsot tilt, a heredoc-os jegyzetírást is — jegyzetet a Write eszközzel kell írni. Elfogadott ár (fail-closed); ha zavaró, a következő eszköz-PR-ban a `cat >> <jegyzetmappa>` heredoc kivétel.
- **Codex-folytatás:** a szerkesztő döntésére vár (naplózva / leáll).
- **Bent még:** #1225 (d4b8e7c8, SECE), #1227 (19f06330, BDB-ZAROJEL), #1228 (cce7af64, BDB-KONYVFELOLDAS; a bdb_vers_jelentes újragenerálva, DT-F241kf), #1223 (acbdc77a, D23; a PR-leírás „6 ok 0” → 5 ok 0, az orkesztrátor javította).
- **T4/T5-re (THAYER):** a G3796 sz3 „עבר עת” futamban valószínű forráshiba (1Móz 24:11 לְעֵת עֶרֶב, a Thayerben עֶבֶר); az `ismeretlen` mérés nem látja. A G1188 futam ítélete is a T5-é.
- **Merge-sor (régi):** #1225 (SECE, javítókör) → #1227 (BDB-ZAROJEL, javítókör + VPS teljes kapu) → #1228 (BDB-KONYVFELOLDAS, Opus-ellenőr fut) → #1224 (pontcím, utódra vár: task_e0c7cd48) → #1223 (D23, rebase).
