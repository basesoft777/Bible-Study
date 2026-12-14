import importlib.util, sys
sys.path.insert(0, 'eszkozok')
sys.stdout.reconfigure(encoding='utf-8')
from lapgen import bemenet
from lapgen.bemenet import jovahagyas as uj
from lapgen.szoveg import MotivumId
spec = importlib.util.spec_from_file_location('jovahagyas_regi', sys.argv[1])
regi = importlib.util.module_from_spec(spec); spec.loader.exec_module(regi)
b = bemenet.Bemenet('.')
for kod in ('ALVIL-001', 'ANTROP-001', 'HAMART-001', 'ISTENTISZT-001'):
    m = MotivumId(kod)
    git = uj.Git('.')
    c = git.utolso_commit(uj.lap_utvonal(m))
    r_ma = regi.lenyomat(b, m, regi._munkafa_olvaso(b)); u_ma = uj.lenyomat(b, m, uj._munkafa_olvaso(b))
    rg = regi.Git('.')
    r_ak = regi.lenyomat(b, m, lambda u: rg.tartalom(c, u)); u_ak = uj.lenyomat(b, m, lambda u: git.tartalom(c, u))
    print(kod, 'ma egyezik' if r_ma == u_ma else 'MA ELTÉR', 'commitban egyezik' if r_ak == u_ak else 'COMMITBAN ELTÉR', uj.frissesseg(b, m).allapot)
