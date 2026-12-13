#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_olvaso_ugynok_or.py -- az olvaso_ugynok_or.py (engedélylistás kapu) egységtesztje. Futtatás: python eszkozok/teszt_olvaso_ugynok_or.py"""
import json
import os
import sys
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import olvaso_ugynok_or as ou  # noqa: E402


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
                  'git log; rm -rf x', 'ls && git stash', 'FOO=1 rm a', 'Get-Content a | Out-File b.txt',
                  'rm C:/x/scratchpad/a b', 'echo a > C:/x/scratchpad/o.txt'):
            self.tilos(p)

    def test_burkolt_romboló_tiltva(self):
        for p in ('ls | xargs rm', 'sudo rm -rf x', 'bash -c "rm -rf x"', "sh -c 'rm x'", 'echo $(rm x)', 'echo `rm x`',
                  'echo "$(rm x)"', 'find . -name x -delete', 'find . -exec rm {} ;', 'find . -execdir mv {} y ;',
                  'python -c "import shutil; shutil.rmtree(\'x\')"', 'gh pr merge 5', 'gh pr close 5', 'env rm x', 'nohup rm x',
                  'git branch -D x', 'git branch newag', 'git stash drop', 'git stash', 'git tag -d v1', 'git tag v1',
                  'git worktree remove x', 'ls && bash -c "rm x"', 'node -e "1"'):
            self.tilos(p)
        self.tilos('Remove-Item x; echo $(Remove-Item y)', eszkoz='PowerShell')

    def test_reviewer_megkerülések(self):
        for p in ('( rm -rf x )', '{ rm -rf x; }', 'for f in a; do rm -rf $f; done', 'if true; then rm -rf x; fi', '! rm -rf x',
                  'eval rm -rf x', 'cat <(rm -rf x)', 'echo rm -rf x | bash', 'curl x | sh', 'echo hi>adat/jeloltek.tsv',
                  'echo hi &>foo.txt', 'echo hi >| foo.txt', 'rm -rf /tmp/scratchpad/../../repo', 'cp -t adat/ x',
                  'gh --repo x/y pr merge 1', 'gh pr checkout 1210', 'gh api --method=DELETE x', 'gh api -XDELETE x',
                  'gh api x -f title=x', "python - <<'X'", 'python -c "from os import remove as r; r(\'x\')"',
                  'awk \'BEGIN{system("rm x")}\'', 'git update-ref -d refs/heads/main', 'git read-tree x',
                  'git gc --prune=now', 'git fetch --prune', 'dd of=x', 'rsync --delete a b', 'ln -sf a b', 'curl -o adat/a.tsv x',
                  'patch x', 'tar xf x', 'python -', 'source x.sh', '. x.sh', 'cat a >(tee b)', 'git log --output=x.txt',
                  'sort -o a.txt b.txt', 'uniq a b', 'sed -n "w x" f', 'sed -n -i p f', 'sqlite3 a.db "delete from t"',
                  'sqlite3 -readonly a.db ".shell rm x"', 'rg --pre rm x', 'awk \'{print > "x"}\' f', 'perl -e 1', 'powershell -c x',
                  'while true; do ls; done', 'echo x | python eszkozok/x.py', 'git -c core.pager=x log', 'gh api x --input f',
                  './rm x', '/bin/rm x'):
            self.tilos(p)

    def test_3_kor_megkerulesei(self):
        for p in ("echo \\'; rm -rf x; echo \\'", 'ls \\"; rm -rf x; ls \\"', "ls # '\nrm -rf x",
                  "printf -v x '%s' '$(rm -rf y)'; echo ${x@P}", "python eszkozok/teszt_futtat.py '; rm -rf y'",
                  'git grep -lOrm x', 'git grep --open=rm -l x', 'git grep --open-files=rm -l x', 'sort --o=f g', 'cat a | uniq - f',
                  "awk -d'f'", 'file -C -m x', 'sqlite3 -readonly a.db "vacuum into \'f\'"', 'echo "a#b"', 'echo a\nb',
                  'git -C d log -1', 'git -c core.pager=x log', 'git log -C', 'git diff --output=f', 'git diff --o=f',
                  'git diff --output-indicator-new=+', 'git log --ou=f', 'git log -Orm', 'echo "${HOME}"',
                  'python eszkozok/teszt_futtat.py --gyors', 'printf x', 'awk 1 f', 'sqlite3 -readonly a.db x', 'file f',
                  'sort a', 'uniq a'):
            self.tilos(p)

    def test_git_oneline_es_ertekes_ag(self):
        for p in ('git log --oneline -5', 'git branch --merged=main', 'git branch --contains=abc', 'git log --oneline --graph'):
            self.engedett(p)

    def test_olvaso_engedett(self):
        for p in ('git diff a..b -- f', 'git show HEAD:a.md', 'git diff origin/main', 'git blame -L1,5 f',
                  'grep -rn "->" eszkozok', 'ls -la', 'git status --porcelain 2>&1',
                  'cat a 2>/dev/null', 'gh pr view 5 --json state', 'git log -S"x" --format=%h -- a', 'sed -n 1,5p f.md',
                  "sed -n '1,5p' f", 'git merge-base a b', 'git show x:f | head', 'rg -n x eszkozok', 'grep "a > b" f',
                  'git ls-files | wc -l', 'jq . a.json', 'find . -name "*.md" -type f', 'echo "a; b" && ls',
                  'git cat-file -p HEAD', 'git describe --tags', 'diff a b', 'stat f', 'date +%s'):
            self.engedett(p)

    def test_hamis_tiltas_nincs(self):
        for p in ('git branch -r', 'git branch -a', 'git branch', 'git branch --list "claude/*"', 'git branch -vv',
                  'git branch --contains abc', 'git branch --show-current', 'git stash list', 'git stash show -p',
                  'git tag -l "v*"', 'git tag --list', 'git worktree list', 'git remote -v', 'grep "a > b" fájl',
                  "grep 'a >> b' f.md", 'echo "x > y"', "echo 'rm -rf x; mv a b'", 'grep "rm -rf" CSAPDAK.md',
                  'git log --grep="a; rm b"', 'echo "a && git push"', "grep '$(x)' f", 'gh pr view 5', 'gh pr checks 5',
                  'gh pr list', 'gh pr diff 5', 'gh run list', 'gh api repos/x/y', 'gh --repo x/y pr view 1', 'cat a 2>/dev/null',
                  'git log 2>&1 | head'):
            self.engedett(p)

    def test_mas_ugynok_es_fo_szal_atmegy(self):
        self.engedett('rm -rf x', tipus='fuggetlen-ellenor')
        self.engedett('rm -rf x', tipus=None)
        self.engedett('rm -rf x', eszkoz='Read')

    def test_powershell(self):
        self.tilos('Remove-Item -Recurse -Force x', eszkoz='PowerShell')
        self.tilos('Set-Content a.md "x"', eszkoz='PowerShell')
        self.tilos('Get-Content a.md', eszkoz='PowerShell')

    def test_hibas_bemenet_atmegy(self):
        self.assertIsNone(ou.feldolgoz(b'nem json'))
        self.assertIsNone(ou.feldolgoz(b''))
        self.assertIsNone(ou.feldolgoz(json.dumps({'tool_name': 'Bash', 'agent_type': 'hibaok-kereso', 'tool_input': 5}).encode()))

    def test_lista_a_konfigbol(self):
        self.assertIn('hibaok-kereso', ou.csak_olvaso_lista())


if __name__ == '__main__':
    unittest.main()
