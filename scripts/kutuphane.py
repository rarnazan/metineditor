#!/usr/bin/env python3
"""Prompt kütüphanesi aracı (CLAUDE.md §29–§40).

Komutlar:
  indeks               prompt-library/index.json dosyasını mekanizma dosyalarından üretir
  dogrula [--yaz]      yapısal denetim (LIB_RULE_012). --yaz: geçenleri DRAFT → VALIDATED yapar
  getir ID [ID...]     seçilen mekanizmaların dosyalarını yazdırır
  ara KELIME...        indeksteki anahtar kelime / ad / kategoriye göre aday listeler
  kaydet --konu K --mimari M --mekanizmalar ID,ID --kelime N [--sure S] [--durum D] [--not N]
                       memory/evolution-history.json dosyasına kullanım kaydı ekler
                       (performans alanı YAZILMAZ: LIB_RULE_011)

Yapısal doğrulama gerçek performans doğrulaması DEĞİLDİR (§38).
"""
import argparse
import glob
import json
import os
import re
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(ROOT, "prompt-library")
IDX = os.path.join(LIB, "index.json")
MEM = os.path.join(ROOT, "memory")

REQUIRED = ["ID", "NAME", "CATEGORY", "PURPOSE", "INPUT", "ACTIVATION_CONDITION", "MECHANISM",
            "EXPECTED_OUTPUT", "COMPATIBLE_MECHANISMS", "CONFLICTING_MECHANISMS",
            "FAILURE_CONDITION", "VALIDATION", "NATURALNESS_CONSTRAINT", "VERSION"]
STATES = {"DRAFT", "EXPERIMENTAL", "VALIDATED", "PERFORMANCE_TESTED", "ACTIVE", "DEPRECATED", "REJECTED"}
FORBIDDEN_KEYS = {"SCORE", "PERFORMANCE", "RETENTION", "WATCH_TIME", "PUAN", "PERFORMANS"}  # LIB_RULE_011
TARGETS = {"SIN": 35, "CUR": 30, "CMP": 25, "NAT": 30, "ARC": 20, "CAU": 20, "HOOK": 30,
           "TRN": 20, "RHY": 15, "EVO": 15}


def dosyalar():
    return sorted(p for p in glob.glob(os.path.join(LIB, "**", "*.json"), recursive=True)
                  if os.path.basename(p) != "index.json")


def yukle(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def denetle(tum):
    """tum: {yol: veri}. Hata listesi döner."""
    hatalar = []
    ids = {}
    for yol, d in tum.items():
        rel = os.path.relpath(yol, LIB)
        for k in REQUIRED:
            if k not in d or d[k] in ("", [], None):
                if k in ("COMPATIBLE_MECHANISMS", "CONFLICTING_MECHANISMS") and d.get(k) == []:
                    continue  # boş liste geçerli
                hatalar.append(f"{rel}: eksik alan {k}")
        mid = d.get("ID", "")
        if not re.fullmatch(r"[A-Z]+_\d{3}", mid):
            hatalar.append(f"{rel}: ID biçimi geçersiz ({mid})")
        if mid in ids:
            hatalar.append(f"{rel}: yinelenen ID {mid} ({ids[mid]})")
        ids[mid] = rel
        if os.path.basename(yol) != mid + ".json":
            hatalar.append(f"{rel}: dosya adı ID ile uyuşmuyor")
        ust = rel.split(os.sep)[0].upper().replace("-", "_")
        if d.get("CATEGORY") != ust:
            hatalar.append(f"{rel}: CATEGORY klasörle uyuşmuyor ({d.get('CATEGORY')} != {ust})")
        if not isinstance(d.get("MECHANISM"), list) or not d.get("MECHANISM"):
            hatalar.append(f"{rel}: MECHANISM boş veya liste değil")
        if d.get("STATUS", "DRAFT") not in STATES:
            hatalar.append(f"{rel}: geçersiz STATUS")
        for k in d:
            if k.upper() in FORBIDDEN_KEYS:
                hatalar.append(f"{rel}: yasak alan {k} (LIB_RULE_011: veri olmadan performans alanı yok)")
    for yol, d in tum.items():
        rel = os.path.relpath(yol, LIB)
        a = set(d.get("COMPATIBLE_MECHANISMS", []))
        b = set(d.get("CONFLICTING_MECHANISMS", []))
        for r in a | b:
            if r not in ids:
                hatalar.append(f"{rel}: bilinmeyen referans {r}")
            if r == d.get("ID"):
                hatalar.append(f"{rel}: kendine referans")
        if a & b:
            hatalar.append(f"{rel}: aynı mekanizma hem uyumlu hem çakışan {sorted(a & b)}")
    return hatalar


def indeks_uret(tum, gecenler):
    kayit = []
    for yol, d in sorted(tum.items(), key=lambda x: x[1]["ID"]):
        kayit.append({
            "id": d["ID"], "path": os.path.relpath(yol, LIB).replace(os.sep, "/"),
            "category": d["CATEGORY"], "name": d["NAME"], "keywords": d.get("KEYWORDS", []),
            "activation": d["ACTIVATION_CONDITION"], "depends_on": d["COMPATIBLE_MECHANISMS"],
            "conflicts_with": d["CONFLICTING_MECHANISMS"], "version": d["VERSION"],
            "status": d.get("STATUS", "DRAFT"),
            "validation": "STRUCTURAL_PASS" if yol in gecenler else "STRUCTURAL_FAIL",
            "performance_tested": False,
        })
    return {"note": "Yapısal doğrulama gerçek performans doğrulaması değildir. performance_tested=false: gerçek izleyici verisiyle sınanmadı.",
            "count": len(kayit), "mechanisms": kayit}


def hata_bul(tum):
    """Her dosyanın kendi hatasını bul: hatası olmayanlar 'geçen'."""
    hatalar = denetle(tum)
    bozuk = set()
    for h in hatalar:
        yol = h.split(":")[0]
        bozuk.add(yol)
    gecen = {y for y in tum if os.path.relpath(y, LIB) not in bozuk}
    return hatalar, gecen


def cmd_indeks(_):
    tum = {p: yukle(p) for p in dosyalar()}
    _, gecen = hata_bul(tum)
    with open(IDX, "w", encoding="utf-8") as f:
        json.dump(indeks_uret(tum, gecen), f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"index.json yazıldı: {len(tum)} mekanizma, yapısal geçen {len(gecen)}")


def cmd_dogrula(a):
    tum = {p: yukle(p) for p in dosyalar()}
    hatalar, gecen = hata_bul(tum)
    for h in hatalar:
        print("HATA:", h)
    if a.yaz:
        for yol in gecen:
            d = tum[yol]
            if d.get("STATUS", "DRAFT") == "DRAFT":
                d["STATUS"] = "VALIDATED"
                with open(yol, "w", encoding="utf-8") as f:
                    json.dump(d, f, ensure_ascii=False, indent=2)
                    f.write("\n")
        cmd_indeks(a)
    # indeks senkron mu?
    if os.path.exists(IDX):
        idx = yukle(IDX)
        if idx.get("count") != len(tum):
            print(f"UYARI: index.json ({idx.get('count')}) ile dosya sayısı ({len(tum)}) uyuşmuyor; 'indeks' çalıştırın")
    sayac = {}
    for d in tum.values():
        k = d["ID"].split("_")[0]
        sayac[k] = sayac.get(k, 0) + 1
    print("Kategori sayıları (hedef sayı başarı ölçütü DEĞİLDİR, LIB_RULE_014):")
    for k, hedef in TARGETS.items():
        print(f"  {k:5s} {sayac.get(k, 0):3d} / başlangıç hedefi {hedef}")
    print(f"Yapısal geçen: {len(gecen)}/{len(tum)}  hata: {len(hatalar)}")
    return 1 if hatalar else 0


def cmd_getir(a):
    tum = {yukle(p)["ID"]: p for p in dosyalar()}
    for i in a.ids:
        if i not in tum:
            print(f"BULUNAMADI: {i}", file=sys.stderr)
            return 1
        print(open(tum[i], encoding="utf-8").read())
    return 0


def cmd_ara(a):
    idx = yukle(IDX)
    kelimeler = [k.lower() for k in a.kelimeler]
    for m in idx["mechanisms"]:
        hay = " ".join([m["name"], m["category"], m["activation"]] + m["keywords"]).lower()
        if any(k in hay for k in kelimeler):
            print(f'{m["id"]:9s} {m["name"]:42s} {m["status"]:10s} {m["path"]}')
    return 0


def cmd_kaydet(a):
    os.makedirs(MEM, exist_ok=True)
    yol = os.path.join(MEM, "evolution-history.json")
    veri = yukle(yol) if os.path.exists(yol) else {"note": "", "records": []}
    kayit = {"date": date.today().isoformat(), "topic": a.konu, "architecture": a.mimari,
             "mechanisms": [m for m in a.mekanizmalar.split(",") if m], "words": a.kelime,
             "estimated_seconds": a.sure, "outcome": a.durum, "notes": a.notlar}
    veri["records"].append(kayit)  # performans alanı yok (LIB_RULE_011)
    with open(yol, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("kaydedildi:", yol)
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("indeks").set_defaults(f=cmd_indeks)
    d = s.add_parser("dogrula"); d.add_argument("--yaz", action="store_true"); d.set_defaults(f=cmd_dogrula)
    g = s.add_parser("getir"); g.add_argument("ids", nargs="+"); g.set_defaults(f=cmd_getir)
    r = s.add_parser("ara"); r.add_argument("kelimeler", nargs="+"); r.set_defaults(f=cmd_ara)
    k = s.add_parser("kaydet")
    k.add_argument("--konu", required=True); k.add_argument("--mimari", required=True)
    k.add_argument("--mekanizmalar", required=True); k.add_argument("--kelime", type=int, required=True)
    k.add_argument("--sure", type=float); k.add_argument("--durum", default="onaysız")
    k.add_argument("--not", dest="notlar", default=""); k.set_defaults(f=cmd_kaydet)
    a = p.parse_args()
    return a.f(a) or 0


if __name__ == "__main__":
    sys.exit(main())
