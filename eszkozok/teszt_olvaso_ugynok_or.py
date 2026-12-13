#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_olvaso_ugynok_or.py -- az olvaso_ugynok_or.py egységtesztje. Futtatás: python eszkozok/teszt_olvaso_ugynok_or.py"""
import json
import os
import sys
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import olvaso_ugynok_or as ou  # noqa: E402

SP = 'C:/Users/x/AppData/Local/Temp/claude/s/1/scratchpad'


def be(parancs, tipus='hibaok-kereso', eszkoz='Bash'):
    d = {'tool_name': eszkoz, 'tool_input': {'command': parancs}}
    if tipus is not None:
        d['agent_type'] = tipus
    return json.dumps(d).encode('utf-8')


class OlvasoUgynok(unittest.TestCase):
    def tilos(self, p, **kw):
        self.assertIsNotNone(ou.feldolgoz(be(p, **kw), ('hibaok-kereso',)), p)

    def engedett(self, p, **kw):
        self.assertIsNone(ou.feldolgoz(be(p, **kw), ('hibaok-kereso',)), p)

    def test_romboló_tiltva(self):
        for p in ('rm -rf /mnt', 'rm x.txt', 'rmdir a', 'mv a b', 'del a.txt', 'Remove-Item -Recurse a', 'cp a b',
                  'git checkout main', 'git reset --hard', 'git clean -fd', 'git commit -m x', 'git push', 'git -C d rebase x',
                  'echo x > adat/a.tsv', 'echo x >> a.md', 'cat a | tee b.txt', 'sed -i s/a/b/ f.md',
                  'git log; rm -rf x', 'ls && git stash', "FOO=1 rm a", 'Get-Content a | Out-File b.txt',
                  'rm %s/a b' % SP):
            self.tilos(p)

    def test_olvaso_engedett(self):
        for p in ('git log --oneline -5', 'git show HEAD:a.md', 'git diff origin/main', 'git blame -L1,5 f', 'grep -rn "->" eszkozok',
                  'ls -la', 'python eszkozok/teszt_futtat.py --gyors', 'git status --porcelain 2>&1', 'cat a 2>/dev/null',
                  'gh pr view 5 --json state', 'git log -S"x" --format=%h -- a', 'echo a > %s/o.txt' % SP,
                  'rm %s/a.txt' % SP, 'cp a %s/b' % SP, 'python x.py > NUL', 'sed -n 1,5p f.md', 'git merge-base a b'):
            self.engedett(p)

    def test_burkolt_romboló_tiltva(self):
        for p in ('ls | xargs rm', 'find . -name x | xargs rm -f', 'sudo rm -rf x', 'bash -c "rm -rf x"', "sh -c 'rm x'",
                  'bash -lc "rm x"', 'echo $(rm x)', 'echo `rm x`', 'echo "$(rm x)"', 'find . -name x -delete',
                  'find . -exec rm {} ;', 'find . -execdir mv {} y ;', 'python -c "import shutil; shutil.rmtree(\'x\')"',
                  'python3 -c "import os; os.remove(\'x\')"', 'gh pr merge 5', 'gh pr merge 5 --squash', 'gh pr close 5',
                  'env rm x', 'nohup rm x', 'git branch -D x', 'git branch newag', 'git stash drop', 'git stash', 'git tag -d v1',
                  'git worktree remove x', 'ls && bash -c "rm x"', 'node -e "require(\'fs\').rmSync(\'x\')"'):
            self.tilos(p)
        self.tilos('Remove-Item x; echo $(Remove-Item y)', eszkoz='PowerShell')

    def test_hamis_tiltas_nincs(self):
        for p in ('git branch -r', 'git branch -a', 'git branch', 'git branch --list "claude/*"', 'git branch -vv',
                  'git branch --contains abc', 'git stash list', 'git stash show -p', 'git tag', 'git tag -l "v*"',
                  'git worktree list', 'git remote -v', 'git config --get user.name',
                  'grep "a > b" fájl', "grep 'a >> b' f.md", 'echo "x > y"', "echo 'rm -rf x; mv a b'", 'grep "rm -rf" CSAPDAK.md',
                  'git log --grep="a; rm b"', 'echo "a && git push"', "grep '$(x)' f", 'find . -name "*.md" -exec grep -l x {} ;',
                  'find . -name x', 'python -c "print(1+1)"', 'gh pr view 5', 'gh pr checks 5', 'gh pr list', 'gh api repos/x/y',
                  'ls | xargs grep x', 'ls | xargs wc -l', 'sort a | uniq', 'env', 'time ls'):
            self.engedett(p)

    def test_mas_ugynok_es_fo_szal_atmegy(self):
        self.engedett('rm -rf x', tipus='fuggetlen-ellenor')
        self.engedett('rm -rf x', tipus=None)
        self.engedett('rm -rf x', eszkoz='Read')

    def test_powershell(self):
        self.tilos('Remove-Item -Recurse -Force x', eszkoz='PowerShell')
        self.tilos('Set-Content a.md "x"', eszkoz='PowerShell')

    def test_hibas_bemenet_atmegy(self):
        self.assertIsNone(ou.feldolgoz(b'nem json'))
        self.assertIsNone(ou.feldolgoz(b''))
        self.assertIsNone(ou.feldolgoz(json.dumps({'tool_name': 'Bash', 'agent_type': 'hibaok-kereso', 'tool_input': 5}).encode()))

    def test_lista_a_konfigbol(self):
        self.assertIn('hibaok-kereso', ou.csak_olvaso_lista())


if __name__ == '__main__':
    unittest.main()
