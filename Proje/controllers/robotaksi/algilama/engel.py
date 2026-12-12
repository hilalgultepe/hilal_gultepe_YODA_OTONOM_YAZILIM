"""Lidar ile on engel tespiti."""

import ayarlar
import math


def on_mesafe(lidar):
    """Serit koridorundaki, en az MIN_ENGEL_ISINI yan yana isinla gorulen en yakin nesne (m)."""
    olcumler = lidar.getRangeImage()
    n = len(olcumler)
    fov = lidar.getFov()
    orta = n // 2
    sonsuz = float("inf")

    # 1) Her isin icin: serit icindeyse mesafesi, degilse sonsuz
    liste = []
    for i in range(orta - ayarlar.LIDAR_ON_ORNEK, orta + ayarlar.LIDAR_ON_ORNEK):
        r = olcumler[i]
        if r != r or r == sonsuz:
            liste.append(sonsuz)
            continue
        aci = (i - (n - 1) / 2) * fov / (n - 1)
        yanal = abs(r * math.sin(aci))
        liste.append(r if yanal < ayarlar.SERIT_YARI_GENISLIK else sonsuz)

    # 2) k yan yana isinin EN UZAK olani en kucuk olan pencere = gercek engel
    k = ayarlar.MIN_ENGEL_ISINI
    en_yakin = sonsuz
    for i in range(len(liste) - k + 1):
        en_yakin = min(en_yakin, max(liste[i:i + k]))
    return en_yakin

def on_ornekler(lidar):
    olcumler = lidar.getRangeImage()
    orta = len(olcumler) // 2
    return olcumler[orta - ayarlar.LIDAR_ON_ORNEK : orta + ayarlar.LIDAR_ON_ORNEK]