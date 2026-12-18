#!/usr/bin/env python3
"""Seslendirme süresi hesaplayıcı: SÜRE = (KELİME / HIZ) × 60.

Kullanım:
  python3 scripts/sure_hesapla.py metin.txt [--hiz 140]
  echo "metin" | python3 scripts/sure_hesapla.py - [--hiz 140]
"""
import argparse
import re
import sys

MIN_SN, MAX_SN = 50, 90


def main() -> int:
    p = argparse.ArgumentParser(description="Tahmini seslendirme süresi")
    p.add_argument("dosya", help="metin dosyası veya stdin için '-'")
    p.add_argument("--hiz", type=float, default=140.0, help="kelime/dakika (varsayılan 140)")
    a = p.parse_args()

    metin = sys.stdin.read() if a.dosya == "-" else open(a.dosya, encoding="utf-8").read()
    kelime = len(re.findall(r"\S+", metin))
    sure = kelime / a.hiz * 60
    alt, ust = round(MIN_SN * a.hiz / 60), round(MAX_SN * a.hiz / 60)
    durum = "PASS" if MIN_SN <= sure <= MAX_SN else "FAIL"

    print(f"Kelime sayısı : {kelime}")
    print(f"Konuşma hızı  : {a.hiz:g} kelime/dk")
    print(f"Tahmini süre  : {sure:.1f} sn")
    print(f"Hedef aralık  : {MIN_SN}-{MAX_SN} sn ({alt}-{ust} kelime)")
    print(f"Durum         : {durum}")
    return 0 if durum == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
