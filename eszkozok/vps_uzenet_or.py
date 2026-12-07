#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
vps_uzenet_or.py -- F277: helyi háttérőr a VPS-ről a helyi sessionöknek küldött, el nem kézbesített üzenetekhez.

Mért hiba (2026-12-07): a VPS-sessionök SendMessage-üzenete a helyi integrátorhoz nem ér át ("delivery: unconfirmed" /
"undelivered"). Az őr ssh-n át, a VPS-en futó kis Python-darabbal kiolvassa a naplókból ezeket, és új találatnál kilép.

Használat:
    python eszkozok/vps_uzenet_or.py --egyszer            # egy átnézés; kilépés: 0 nincs új, 3 van új
    python eszkozok/vps_uzenet_or.py --var [--perc 5]     # háttérben; az első új találatnál kiír és 3-mal lép ki
    python eszkozok/vps_uzenet_or.py --kezdo              # a mostani találatokat látottnak jelöli (első indítás)
    --kor-vege            a VPS-sessionök befejezett köreit is jelenti (a --var és a --kezdo alapból; --nincs-kor-vege kikapcsolja)
    --cimzett local_...   csak ennek a címzettnek (alap: minden local_)
    --host biblialex-vps  --allapot <fájl>
Kilépési kód: 0 nincs új · 3 új találat · 2 három egymás utáni ssh-hiba.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
import argparse
import json
import os
import subprocess
import time

HOSSZ = 1500
KOR_HOSSZ = 600
KOR_ORA = 24

# A VPS-en fut (python3 -): nyers napló nem jön át, csak a kivonat. A feldolgozó (`feldolgoz`) forrása itt él,
# a tesztek ugyanezt hívják.
VPS_SZKRIPT = r'''
import glob, json, os, sys, time
HOSSZ = %d
KOR_HOSSZ = %d
CIMZETT = %r
KOR = %r
HATAR_TS = %r
HATAR_MTIME = %r

def szoveg(c):
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        return "\n".join(x.get("text", "") if isinstance(x, dict) else str(x) for x in c)
    return str(c)

def talalat_e(to, eredmeny):
    if "delivery: unconfirmed" in eredmeny or "delivery: undelivered" in eredmeny or "undelivered" in eredmeny:
        return True
    return to.startswith("local_") and "delivery: delivered" not in eredmeny

def feldolgoz(sorok, naplo):
    hivasok = {}
    eredmenyek = {}
    eredmeny_ts = {}
    for s in sorok:
        s = s.strip()
        if not s or '"SendMessage"' not in s and '"tool_result"' not in s:
            continue
        try:
            o = json.loads(s)
        except Exception:
            continue
        m = o.get("message")
        c = m.get("content") if isinstance(m, dict) else None
        if not isinstance(c, list):
            continue
        for x in c:
            if not isinstance(x, dict):
                continue
            if x.get("type") == "tool_use" and x.get("name") == "SendMessage":
                hivasok[x.get("id")] = (o.get("timestamp", ""), x.get("input") or {})
            elif x.get("type") == "tool_result":
                eredmenyek[x.get("tool_use_id")] = szoveg(x.get("content"))
                eredmeny_ts[x.get("tool_use_id")] = o.get("timestamp", "")
    ki = []
    for tid, (ts, inp) in hivasok.items():
        if tid not in eredmenyek:
            continue
        to = str(inp.get("to", ""))
        if CIMZETT and to != CIMZETT:
            continue
        if not to.startswith("local_"):
            continue
        er = eredmenyek[tid]
        if not talalat_e(to, er):
            continue
        ki.append({"ts": ts or eredmeny_ts.get(tid) or "", "naplo": naplo, "to": to, "summary": str(inp.get("summary", "")),
                   "uzenet": szoveg(inp.get("message", ""))[:HOSSZ], "id": tid})
    return ki

def kor_vegek(sorok, naplo, hatar_ts):
    """Egy kör vége: a fő szál (nem sidechain) asszisztens-sora, `stop_reason: end_turn`, nem üres szöveggel."""
    ki = {}
    for s in sorok:
        if '"end_turn"' not in s:
            continue
        try:
            o = json.loads(s)
        except Exception:
            continue
        m = o.get("message")
        if o.get("type") != "assistant" or o.get("isSidechain") or not isinstance(m, dict):
            continue
        if m.get("stop_reason") != "end_turn" or not isinstance(m.get("content"), list):
            continue
        szov = "\n".join(x.get("text", "") for x in m["content"] if isinstance(x, dict) and x.get("type") == "text").strip()
        ts = o.get("timestamp") or ""
        if not szov or ts < hatar_ts:
            continue
        ki[o.get("uuid")] = {"fajta": "kor_vege", "ts": ts, "naplo": naplo, "to": "", "summary": "",
                             "cwd": str(o.get("cwd", "")), "uzenet": szov[:KOR_HOSSZ], "id": "kor:" + str(o.get("uuid"))}
    return list(ki.values())

if __name__ == "__main__":
    for f in glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl")):
        naplo = f.split("/.claude/projects/")[-1]
        try:
            with open(f, encoding="utf-8", errors="replace") as fh:
                sorok = [l for l in fh if '"SendMessage"' in l or '"tool_result"' in l or '"end_turn"' in l]
            friss = KOR and os.path.getmtime(f) >= HATAR_MTIME
        except OSError:
            continue
        if any('"SendMessage"' in l for l in sorok):
            for t in feldolgoz(sorok, naplo):
                t["fajta"] = "uzenet"
                print(json.dumps(t, ensure_ascii=False))
        if friss:
            for t in kor_vegek(sorok, naplo, HATAR_TS):
                print(json.dumps(t, ensure_ascii=False))
''' 


def vps_forras(cimzett, kor_vege=False, most=None):
    most = time.time() if most is None else most
    hatar = most - KOR_ORA * 3600
    hatar_ts = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(hatar))
    return VPS_SZKRIPT % (HOSSZ, KOR_HOSSZ, cimzett or "", bool(kor_vege), hatar_ts, hatar)


def _vps_ns(cimzett="", kor_vege=False, hatar_ts="0000"):
    ns = {"__name__": "vps_szkript"}
    forras = vps_forras(cimzett, kor_vege)
    exec(compile(forras, "<vps>", "exec"), ns)
    ns["HATAR_TS"] = hatar_ts
    return ns


def feldolgoz_helyi(sorok, naplo, cimzett=""):
    """Ugyanaz a feldolgozó helyben (teszt): a VPS-szkript `feldolgoz` függvényét tölti be."""
    return _vps_ns(cimzett)["feldolgoz"](sorok, naplo)


def kor_vegek_helyi(sorok, naplo, hatar_ts="0000"):
    """Ugyanaz a körvég-feldolgozó helyben (teszt)."""
    return _vps_ns(kor_vege=True)["kor_vegek"](sorok, naplo, hatar_ts)


def alap_allapot():
    la = os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), ".local", "share")
    return os.path.join(la, "Biblialex", "vps_uzenet_or_latott.txt")


def allapot_olvas(ut):
    try:
        with open(ut, encoding="utf-8") as f:
            return {l.strip() for l in f if l.strip()}
    except FileNotFoundError:
        return set()


def allapot_ir(ut, azonositok):
    if not azonositok:
        return
    os.makedirs(os.path.dirname(os.path.abspath(ut)), exist_ok=True)
    with open(ut, "a", encoding="utf-8", newline="\n") as f:
        for a in sorted(azonositok):
            f.write(a + "\n")


def ssh_lekerdez(host, cimzett, kor_vege=False):
    p = subprocess.run(["ssh", "-o", "ConnectTimeout=15", host, "python3", "-"],
                       input=vps_forras(cimzett, kor_vege), capture_output=True, text=True, encoding="utf-8", timeout=300)
    if p.returncode != 0:
        raise RuntimeError("ssh hiba (%d): %s" % (p.returncode, (p.stderr or "").strip()[:300]))
    return talalatok_feldolgoz(p.stdout)


def talalatok_feldolgoz(kimenet):
    """A VPS kimenetének sorai (csak LF-nél bontunk: az U+2028/U+0085 a JSON-szövegben maradhat); az érvénytelen sor a stderr-re megy, nem vész el némán."""
    talalatok = []
    for l in kimenet.split(chr(10)):
        l = l.strip()
        if not l.startswith("{"):
            continue
        try:
            talalatok.append(json.loads(l))
        except ValueError:
            print("figyelem: érvénytelen kivonat-sor eldobva: %s" % l[:120], file=sys.stderr)
    talalatok.sort(key=lambda t: t.get("ts") or "9999")
    return talalatok


def kiir(t):
    if t.get("fajta") == "kor_vege":
        print("--- VPS-session köre véget ért ---")
        print("idő:      %s" % t.get("ts", ""))
        print("worktree: %s" % (t.get("cwd") or t.get("naplo", "")))
        print("napló:    %s" % t.get("naplo", ""))
        print(t.get("uzenet", ""))
        print()
        return
    print("--- el nem kézbesített üzenet ---")
    print("idő:      %s" % (t.get("ts") or "ismeretlen"))
    print("küldő:    %s" % t.get("naplo", ""))
    print("címzett:  %s" % t.get("to", ""))
    print("tárgy:    %s" % t.get("summary", ""))
    print("azonosító: %s" % t.get("id", ""))
    print(t.get("uzenet", ""))
    print()


def egy_atnezes(args):
    talalatok = ssh_lekerdez(args.host, args.cimzett, args.kor_vege)
    latott = allapot_olvas(args.allapot)
    uj = [t for t in talalatok if t["id"] not in latott]
    return uj


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    m = ap.add_mutually_exclusive_group(required=True)
    m.add_argument("--egyszer", action="store_true")
    m.add_argument("--var", action="store_true")
    m.add_argument("--kezdo", action="store_true")
    ap.add_argument("--kor-vege", dest="kor_vege", action="store_true", help="a VPS-sessionök kör végét is jelenti (a --var és a --kezdo alapból)")
    ap.add_argument("--nincs-kor-vege", action="store_true")
    ap.add_argument("--perc", type=float, default=5)
    ap.add_argument("--cimzett", default="")
    ap.add_argument("--host", default="biblialex-vps")
    ap.add_argument("--allapot", default=alap_allapot())
    args = ap.parse_args()
    args.kor_vege = (args.kor_vege or args.var or args.kezdo) and not args.nincs_kor_vege

    if args.kezdo:
        try:
            mind = ssh_lekerdez(args.host, args.cimzett, args.kor_vege)
        except Exception as e:
            print("hiba: %s" % e, file=sys.stderr)
            return 2
        allapot_ir(args.allapot, {t["id"] for t in mind} - allapot_olvas(args.allapot))
        print("kezdő állapot: %d találat látottnak jelölve (%s)" % (len(mind), args.allapot))
        return 0

    hibak = 0
    while True:
        try:
            uj = egy_atnezes(args)
            hibak = 0
        except Exception as e:
            hibak += 1
            print("hiba (%d/3): %s" % (hibak, e), file=sys.stderr)
            if hibak >= 3 or args.egyszer:
                return 2
            uj = []
        if uj:
            print("%d új találat a VPS-ről:\n" % len(uj))
            for t in uj:
                kiir(t)
            allapot_ir(args.allapot, {t["id"] for t in uj})
            return 3
        if args.egyszer:
            print("nincs új találat.")
            return 0
        time.sleep(args.perc * 60)


if __name__ == "__main__":
    sys.exit(main())
