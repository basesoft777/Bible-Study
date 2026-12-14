# -*- coding: utf-8 -*-
import sys
gy = sys.argv[1]
def csere(ut, regi, uj):
    p = gy + '/' + ut
    s = open(p, encoding='utf-8').read()
    assert s.count(regi) == 1, (ut, regi[:60])
    open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(regi, uj))

# (d) pr-kor: az ítélet PR-kommentként, minden körben
csere('.claude/commands/pr-kor.md',
      "4. **Eredmény.** `RENDBEN` / `TISZTA` és zöld CI → 7. lépés.",
      "4. **Eredmény és PR-komment.** Az ellenőr ítéletét **minden körben** (az első ellenőrzés és minden újraellenőrzés után) PR-kommentként a PR-ra teszed, mielőtt bármi mást csinálnál vele: `gh pr comment <n> --body-file <UTF-8 fájl a worktree-n kívül>`. A komment első sora: `Független ellenőrzés — <k>. kör: <RENDBEN | TISZTA | ELTÉRÉS: <n> tétel>`; második sora: `Tartomány: <base rövid hash>..<head rövid hash> · ellenőr: fuggetlen-ellenor (Opus) · szint: <szint>`; utána `ELTÉRÉS`-nél a tételek listája (tételenként egy sor, a jelentés szövegével), `RENDBEN`-nél „Tétel nincs.”. A komment az ítéletet rögzíti, a jelentés teljes szövege a 6. lépés szerint a naplóba kerül. Ok: a csak üzenetben élő újraellenőrzés a PR-ról nem látszik (F241-K56, #1230). Ha a komment nem megy fel, megállsz, és jelzed. `RENDBEN` / `TISZTA` és zöld CI → 7. lépés.")
csere('.claude/commands/pr-kor.md',
      "A javítás pusholása és a CI zöldje után az **újraellenőrzés csak a különbségre** fut (a javítókör első commitjának szülője..új head; ugyanúgy Opus).",
      "A javítás pusholása és a CI zöldje után az **újraellenőrzés csak a különbségre** fut (a javítókör első commitjának szülője..új head; ugyanúgy Opus); ítélete a 4. lépés szerint PR-kommentként a PR-ra kerül, a kommentben ezzel a tartománnyal.")
csere('.claude/commands/pr-kor.md',
      "2. az ellenőr eredménye és köre (`RENDBEN` / `ELTÉRÉS: <n>`; `<k>/<K>` újraellenőrzés), a CI;",
      "2. az ellenőr eredménye és köre (`RENDBEN` / `ELTÉRÉS: <n>`; `<k>/<K>` újraellenőrzés), a PR-komment(ek) felkerült-e, a CI;")

# (e) csere: helyi kapu push előtt
csere('.claude/commands/csere.md',
      "`git -c i18n.commitEncoding=UTF-8 commit -F <fájl>`, soha nem `-m`. Majd `git push -u origin <saját ág>`.",
      "`git -c i18n.commitEncoding=UTF-8 commit -F <fájl>`, soha nem `-m`. **Push előtt a helyi kapu:** `python eszkozok/push_elott.py --lepes E2-E39` — ez az `eszkozok/ellenorzes/futtat.py`-t a CI argumentumaival futtatja az ág minden változott fájljára (az alap a `git merge-base origin/main HEAD`), a repóba bemásolt jegyzetekre és átadókra is; a CI-hívás egy helyen áll (`eszkozok/push_elott.py`, `.github/workflows/ellenorzes.yml`), ide nem másolod. Ha a kimenetben `HIBA` van (pl. E26: végleges vagy ütköző döntés-/nyitott-szám, a régi helyőrző; E27: halott hivatkozás), **nem pusholsz**: javítod a hibát a saját fájljaidban, újra commitolsz, és a kaput újra futtatod; ha a hiba nem a te fájlodban van, megállsz, és a jelentésben jelzed. Ok: a #1232 a régi helyőrzők miatt a CI-n bukott. Csak a kapu `HIBA` nélküli eredménye után: `git push -u origin <saját ág>`.")
csere('.claude/commands/csere.md',
      "1. `<tétel>: átadó kész — <fájl>, ág <ág>, push <igen/nem>`; 2. a tényleges modell;",
      "1. `<tétel>: átadó kész — <fájl>, ág <ág>, push <igen/nem>`, a push előtti helyi kapu (`--lepes E2-E39`) eredménye; 2. a tényleges modell;")
