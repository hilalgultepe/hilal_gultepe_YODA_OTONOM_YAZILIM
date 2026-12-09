"""Kamera goruntusunden serit cizgilerini bulan fonksiyonlar."""
import cv2
import numpy as np

import ayarlar


def beyaz_cizgi_maskesi(goruntu):
    """BGR goruntuden beyaz cizgileri gosteren siyah-beyaz maske dondurur."""
    hsv = cv2.cvtColor(goruntu, cv2.COLOR_BGR2HSV)
    alt = np.array([0, 0, ayarlar.BEYAZ_ESIK])
    ust = np.array([179, ayarlar.BEYAZ_MAX_DOYGUNLUK, 255])
    maske = cv2.inRange(hsv, alt, ust)

    # Gokyuzu ve daglari saymamak icin goruntunun ustunu sifirla
    ust_sinir = int(goruntu.shape[0] * ayarlar.ROI_UST_ORAN)
    maske[:ust_sinir, :] = 0
    return maske

