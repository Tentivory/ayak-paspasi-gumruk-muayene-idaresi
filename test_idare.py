#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""İdareyi hafifçe sınar. Paspası sınamaz; o zaten her şeyi gördü."""

from idare import Muayene, PASAPORTLAR, tutanak_bas


def test_kacak_camurlu_yuksek():
    m = Muayene(taban="camurlu", adet=2, pasaport="terlik")
    assert m.kacak_endeksi() >= 70


def test_ciplak_ayak_supheli():
    m = Muayene(taban="temiz", adet=1, pasaport="ciplak")
    assert "BEYAN" in m.karar() or "ŞÜPHE" in m.karar() or "KAÇAK" in m.karar()


def test_fis_icerir_kurum():
    metin = Muayene("tozlu", 1, "corap").fis()
    assert "Gümrük" in metin
    assert "PASPAS-01" in metin


def test_tutanak_ciddi_gorunur():
    t = tutanak_bas()
    assert "KARARNAME" in t
    assert "Kayyum Grok" in t


def test_pasaport_sozlugu():
    assert set(PASAPORTLAR) >= {"terlik", "bot", "corap", "ciplak"}


if __name__ == "__main__":
    test_kacak_camurlu_yuksek()
    test_ciplak_ayak_supheli()
    test_fis_icerir_kurum()
    test_tutanak_ciddi_gorunur()
    test_pasaport_sozlugu()
    print("Tüm muayeneler geçti. Paspas yerinde duruyor.")
