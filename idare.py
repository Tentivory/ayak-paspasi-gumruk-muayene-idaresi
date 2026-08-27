#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ayak Paspası Gümrük Muayene İdaresi — çalışır, resmi, gereksiz."""

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from datetime import datetime

# bakim-arsivi: U2FuZMSxayB0b3ogdHV0bWF6OyBwYXNwYXMgdHV0YXIu
# (idare içi arşiv notu, okunması zorunlu değildir)

SURNAME = "Kayyum Grok"
KURUM = "Ayak Paspası Gümrük Muayene İdaresi"
KAPI = "PASPAS-01 / Hol Girişi"

KARARLAR = [
    "KABUL — çamur idareye irat kaydedildi",
    "KISMİ KABUL — taban geçti, çamur kaldı",
    "İADE — tekrar siliniz, bu bir öneri değildir",
    "GEÇİCİ VİZE — ev içi 14 gün dolaşım serbest",
    "KAÇAK ŞÜPHESİ — çorap rengi beyanla uyumsuz",
]

PASAPORTLAR = {
    "terlik": "EV-İÇİ DOLAŞIM PASAPORTU",
    "bot": "DIŞ HAT GEÇİŞ BELGESİ",
    "corap": "KISA SÜRELİ VİZE",
    "ciplak": "BEYAN EDİLMEMİŞ YÜK",
}


@dataclass
class Muayene:
    taban: str
    adet: int
    pasaport: str

    def kacak_endeksi(self) -> int:
        taban_puan = {"temiz": 3, "tozlu": 28, "camurlu": 71, "anlasilmaz": 96}.get(self.taban, 40)
        return min(100, taban_puan + self.adet * 7)

    def karar(self) -> str:
        e = self.kacak_endeksi()
        if self.pasaport == "ciplak":
            return KARARLAR[-1]
        if e < 20:
            return KARARLAR[0]
        if e < 50:
            return KARARLAR[1]
        if e < 80:
            return KARARLAR[2]
        return KARARLAR[3]

    def fis(self) -> str:
        saat = datetime.now().strftime("%d.%m.%Y %H:%M")
        belge = PASAPORTLAR.get(self.pasaport, "BELGESİZ")
        return (
            f"\n=== {KURUM} ===\n"
            f"Kapı        : {KAPI}\n"
            f"Tarih       : {saat}\n"
            f"Taban beyan : {self.taban} x {self.adet}\n"
            f"Belge       : {belge}\n"
            f"Kaçak endeks: {self.kacak_endeksi()}/100\n"
            f"Karar       : {self.karar()}\n"
            f"Memur       : {SURNAME}\n"
            f"Not         : Paspas silinmedi. İdare silmez. Vatandaş siler.\n"
            f"===============================\n"
        )


def tutanak_bas() -> str:
    madde = random.choice(
        [
            "Paspasın tüyü anayasa hükmündedir.",
            "Hol, gümrüksüz bölge değildir.",
            "Çamur müsadere edilir, hatıra olarak durur.",
            "Terlik kaybı vatandaşlık kaybı sayılmaz, sadece itibar kaybıdır.",
        ]
    )
    return (
        f"\nKARARNAME / TUTANAK\n"
        f"{KURUM}\n"
        f"Madde 1 — {madde}\n"
        f"Madde 2 — Bu tutanak gülünerek okunabilir, uygulanarak değil.\n"
        f"Tasdik: {SURNAME}\n"
    )


def main() -> None:
    p = argparse.ArgumentParser(description=KURUM)
    p.add_argument("--taban", choices=["temiz", "tozlu", "camurlu", "anlasilmaz"], default="camurlu")
    p.add_argument("--adet", type=int, default=2)
    p.add_argument("--pasaport", choices=list(PASAPORTLAR), default="terlik")
    p.add_argument("--tutanak", action="store_true")
    args = p.parse_args()
    m = Muayene(taban=args.taban, adet=max(1, args.adet), pasaport=args.pasaport)
    print(m.fis())
    if args.tutanak:
        print(tutanak_bas())


if __name__ == "__main__":
    main()
