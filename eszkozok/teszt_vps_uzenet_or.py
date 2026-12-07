#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_vps_uzenet_or.py -- F277: a `eszkozok/vps_uzenet_or.py` tesztje (ssh nélkül).

Fut: python eszkozok/teszt_vps_uzenet_or.py. Kilépési kód: 0 = zöld.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
import json
import os
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vps_uzenet_or as V

HIBAK = []


def ellenoriz(feltetel, uzenet):
    if not feltetel:
        HIBAK.append(uzenet)
        print('HIBA: ' + uzenet)


def hivas(tid, to, uzenet='szia', summary='tárgy', ts='2026-12-07T10:00:00Z'):
    return json.dumps({'type': 'assistant', 'timestamp': ts, 'message': {'content': [
        {'type': 'tool_use', 'id': tid, 'name': 'SendMessage',
         'input': {'to': to, 'summary': summary, 'message': uzenet}}]}}, ensure_ascii=False)


def eredmeny(tid, szoveg, ts='2026-12-07T10:00:30Z'):
    return json.dumps({'type': 'user', 'timestamp': ts, 'message': {'content': [
        {'type': 'tool_result', 'tool_use_id': tid, 'content': [{'type': 'text', 'text': szoveg}]}]}},
        ensure_ascii=False)


L = 'local_aaaa'
sorok = [
    hivas('t1', L), eredmeny('t1', 'ok (delivery: delivered; message_id: x)'),
    hivas('t2', L, summary='nem jött'), eredmeny('t2', 'Delivery is not confirmed (delivery: unconfirmed; message_id: y)'),
    hivas('t3', L), eredmeny('t3', 'x (delivery: undelivered)'),
    hivas('t4', L),  # tool_result nélkül
    hivas('t5', L, uzenet='első sor\nmásodik sor\nharmadik: árvíztűrő'), eredmeny('t5', 'valami más, nem delivered'),
    hivas('t6', 'vps-session', uzenet='x'), eredmeny('t6', '(delivery: undelivered)'),  # nem local_
    'nem json sor "SendMessage"',
]
talalat = V.feldolgoz_helyi(sorok, 'proj/naplo.jsonl')
azon = [t['id'] for t in talalat]
ellenoriz('t1' not in azon, 'a kézbesített üzenet nem találat')
ellenoriz('t2' in azon and 't3' in azon, 'unconfirmed és undelivered találat')
ellenoriz('t4' not in azon, 'tool_result nélküli hívás nem találat')
ellenoriz('t5' in azon, 'local_ címzett, nem delivered eredmény találat')
ellenoriz('t6' not in azon, 'nem local_ címzett kimarad')
t5 = [t for t in talalat if t['id'] == 't5'][0]
ellenoriz(t5['uzenet'].count('\n') == 2 and 'árvíztűrő' in t5['uzenet'], 'több soros üzenet épen marad')
ellenoriz(t5['naplo'] == 'proj/naplo.jsonl' and t5['ts'] == '2026-12-07T10:00:00Z', 'napló és időbélyeg')
hosszu = V.feldolgoz_helyi([hivas('h', L, uzenet='a' * 5000), eredmeny('h', '(delivery: unconfirmed)')], 'n')
ellenoriz(len(hosszu[0]['uzenet']) == V.HOSSZ, 'az üzenet 1500 karakterre vágva')
szurt = V.feldolgoz_helyi(sorok, 'n', cimzett='local_bbbb')
ellenoriz(szurt == [], 'a --cimzett szűrő másik címzettre nem ad találatot')

# időbélyeg a tool_use-ról hiányozhat: az eredményé jön
ts0 = json.dumps({'type': 'assistant', 'message': {'content': [
    {'type': 'tool_use', 'id': 'q', 'name': 'SendMessage', 'input': {'to': L, 'message': 'm'}}]}})
q = V.feldolgoz_helyi([ts0, eredmeny('q', '(delivery: unconfirmed)', ts='2026-12-07T11:00:00Z')], 'n')
ellenoriz(q and q[0]['ts'] == '2026-12-07T11:00:00Z', 'időbélyeg tartaléka az eredményből')

# kör vége
def asszisztens(uuid, tartalom, ts='2026-12-07T12:00:00Z', stop='end_turn', oldal=False):
    return json.dumps({'type': 'assistant', 'uuid': uuid, 'timestamp': ts, 'cwd': '/home/biblialex/wt', 'isSidechain': oldal,
                       'message': {'stop_reason': stop, 'content': tartalom}}, ensure_ascii=False)


kor = [
    asszisztens('u1', [{'type': 'thinking', 'thinking': 'x'}]),  # csak gondolat: nem kör vége
    asszisztens('u2', [{'type': 'text', 'text': 'Kész: ' + 'á' * 900}]),
    asszisztens('u3', [{'type': 'text', 'text': 'köztes'}], stop='tool_use'),
    asszisztens('u4', [{'type': 'text', 'text': 'alügynök'}], oldal=True),
    asszisztens('u5', [{'type': 'text', 'text': 'régi'}], ts='2026-12-01T00:00:00Z'),
    asszisztens('u2', [{'type': 'text', 'text': 'Kész: ' + 'á' * 900}]),  # ismétlés: egy találat
]
kv = V.kor_vegek_helyi(kor, 'proj/n.jsonl', hatar_ts='2026-12-06T00:00:00')
ellenoriz([t['id'] for t in kv] == ['kor:u2'], 'kör vége: csak a fő szál záró szöveges sora, egyszer, a határon belül: %r' % [t['id'] for t in kv])
ellenoriz(kv and len(kv[0]['uzenet']) == V.KOR_HOSSZ and kv[0]['cwd'] == '/home/biblialex/wt' and kv[0]['fajta'] == 'kor_vege',
          'kör vége: 600 karakter, worktree, fajta')

# a VPS kimenetének bontása: U+2028 a szövegben nem tör, a rossz sor nem vész el némán, az ismeretlen idő a végére kerül
sor1 = json.dumps({'id': 'a', 'ts': '2026-12-07T10:00:00Z', 'uzenet': 'x' + chr(0x2028) + 'y'}, ensure_ascii=False)
sor2 = json.dumps({'id': 'b', 'ts': ''}, ensure_ascii=False)
sor3 = json.dumps({'id': 'c', 'ts': '2026-12-06T10:00:00Z'}, ensure_ascii=False)
import io
import contextlib
hiba_ki = io.StringIO()
with contextlib.redirect_stderr(hiba_ki):
    tl = V.talalatok_feldolgoz(chr(10).join([sor1, '{rossz json', 'zaj', sor2, sor3, '']))
ellenoriz([t['id'] for t in tl] == ['c', 'a', 'b'], 'bontás és rendezés: %r' % [t['id'] for t in tl])
ellenoriz(tl[1]['uzenet'] == 'x' + chr(0x2028) + 'y', 'az U+2028 a szövegben marad')
ellenoriz('érvénytelen' in hiba_ki.getvalue(), 'az érvénytelen sor jelzést kap')

# ssh-hiba: kivétel, nem néma üres lista
class _P:
    returncode = 255
    stdout = ''
    stderr = 'nincs kapcsolat'
_eredeti = V.subprocess.run
V.subprocess.run = lambda *a, **k: _P()
try:
    V.ssh_lekerdez('x', '')
    ellenoriz(False, 'ssh-hiba után kivétel kell')
except RuntimeError:
    pass
finally:
    V.subprocess.run = _eredeti

# állapotfájl
with tempfile.TemporaryDirectory() as d:
    ut = os.path.join(d, 'al', 'latott.txt')
    ellenoriz(V.allapot_olvas(ut) == set(), 'hiányzó állapotfájl: üres halmaz')
    V.allapot_ir(ut, {'b', 'a'})
    V.allapot_ir(ut, {'c'})
    V.allapot_ir(ut, set())
    ellenoriz(V.allapot_olvas(ut) == {'a', 'b', 'c'}, 'az állapotfájl hozzáfűz és visszaolvas')
    with open(ut, 'rb') as f:
        ellenoriz(b'\r' not in f.read(), 'az állapotfájl LF sorvégű')

if HIBAK:
    print('%d hiba' % len(HIBAK))
    sys.exit(1)
print('teszt_vps_uzenet_or: zöld')
