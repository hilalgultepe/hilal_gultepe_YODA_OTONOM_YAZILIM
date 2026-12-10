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

def cizgi_dogrusu(maske):
    """Beyaz piksellere uydurulan dogruyu (vx, vy, x0, y0) dondurur.

    Yeterli beyaz piksel yoksa ya da dogru yataya yakinsa None doner.
    """
    ys, xs = np.nonzero(maske)
    if len(xs) < ayarlar.MIN_CIZGI_PIKSELI:
        return None

    noktalar = np.column_stack((xs, ys)).astype(np.float32)
    vx, vy, x0, y0 = cv2.fitLine(noktalar, cv2.DIST_L2, 0, 0.01, 0.01).flatten()
    if abs(vy) < 1e-3:
        return None
    return vx, vy, x0, y0


def dogrunun_x_konumu(dogru, y):
    """Dogrunun verilen satirdaki (y) x konumunu dondurur."""
    vx, vy, x0, y0 = dogru
    t = (y - y0) / vy
    return int(x0 + t * vx)


def cizgi_konumu(maske):
    """Cizginin referans satirdaki x konumunu dondurur, yoksa None."""
    dogru = cizgi_dogrusu(maske)
    if dogru is None:
        return None
    referans_y = int(maske.shape[0] * ayarlar.REFERANS_SATIR_ORANI)
    return dogrunun_x_konumu(dogru, referans_y)

