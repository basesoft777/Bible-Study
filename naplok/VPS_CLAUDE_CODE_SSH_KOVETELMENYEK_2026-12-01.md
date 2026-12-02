# Claude Code SSH-sessionön: követelmények (a VPS-felméréshez)

*Az integrátor (local_bd6a2240) gyűjtése, 2026-12-01; forrás: https://code.claude.com/docs/en/desktop.md (SSH-szakasz). A VPS-felmérés (vps-felmeres) 6. pontjába; ezt nem kell újrakutatni.*

- **Telepítés:** automatikus. Az asztali app az első csatlakozáskor felteszi a Claude Code-ot a `~/.claude/remote/` alá; ha a távoli gép nem tud letölteni, helyben tölti le és feltölti. A terminál `claude` parancsa külön telepítendő. Egy későbbi csatlakozáskor a segédprogram frissülhet, és ez futó feladatot megszakíthat.
- **Bejelentkezés:** nincs leírva, hogyan jut át a claude.ai-bejelentkezés. A feladat bejelentkezését az app csak addig újítja, amíg fut, csatlakozik és be van jelentkezve; lecsatlakozás után a feladat hitelesítési hibával megállhat. Ezért a „mindig fut” előny korlátos.
- **Követelmények:** Linux x86_64 vagy arm64, glibc 2.17 vagy újabb (vagy musl); SFTP-alrendszer az sshd-ben; `MaxSessions` alapértéken (10), jelszó nélküli kulcs; a home nem `noexec`, kb. 1 GB felhasználónként; POSIX-shell; `git`, `gh` (saját `gh auth`); `python3` és a szkriptek függőségei. A Node.js-igény nincs dokumentálva.
- **Hookok, skillek:** a helyi `~/.claude/settings.json` hookjai (pl. `kontextus_figyelo.py`) és a `~/.claude/skills/` nem másolódnak át; a távoli `~/.claude/`-ban külön kell beállítani őket. A plugin-hookok kimaradhatnak.
- **Egyéb:** a böngésző-panel SSH-n korlátozott; a proxy- és CA-beállítás a távoli `settings.json` `env` mezőjébe kerül.
