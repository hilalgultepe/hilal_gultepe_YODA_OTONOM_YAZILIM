"""Kamera goruntusunden serit cizgilerini bulan fonksiyonlar."""
import cv2
import numpy as np

import ayarlar

son_egim = 0.0

def beyaz_cizgi_maskesi(goruntu, roi_ust=None):
    """BGR goruntuden beyaz cizgileri gosteren siyah-beyaz maske dondurur."""
    if roi_ust is None:
        roi_ust = ayarlar.ROI_UST_ORAN
    hsv = cv2.cvtColor(goruntu, cv2.COLOR_BGR2HSV)
    alt = np.array([0, 0, ayarlar.BEYAZ_ESIK])
    ust = np.array([179, ayarlar.BEYAZ_MAX_DOYGUNLUK, 255])
    maske = cv2.inRange(hsv, alt, ust)

    # Gokyuzu ve daglari saymamak icin goruntunun ustunu sifirla
    ust_sinir = int(goruntu.shape[0] * roi_ust)
    maske[:ust_sinir, :] = 0
    return maske
    

def cizgi_merkezi(maske, max_x_oran=None):
    global son_egim
    if max_x_oran is None:
        max_x_oran = ayarlar.OLCUM_MAX_X_ORAN
    yukseklik, genislik = maske.shape
    sol = int(genislik * ayarlar.OLCUM_MIN_X_ORAN)
    sag = int(genislik * max_x_oran)
    ys, xs = np.nonzero(maske[:, sol:sag])
    xs = xs + sol    # tam goruntudeki x konumuna cevir   

    if len(xs) < ayarlar.MIN_CIZGI_PIKSELI:
        return None
    if len(xs) > ayarlar.MAX_CIZGI_PIKSELI:
        return -1   # yaya gecidi

    if (ys.max() - ys.min()) < yukseklik * 0.25:
        return None   # kisa parca guvenilmez

    katsayi = np.polyfit(ys, xs, 1)          # duz dogru (2. derece degil)
    son_egim = max(-0.6, min(0.6, float(katsayi[0])))
    cx = int(np.polyval(katsayi, yukseklik * ayarlar.OLCUM_NOKTASI))

    if cx < 0 or cx > sag:                   # imkansiz deger: reddet
        return None
    return cx

def kusbakisi(goruntu):
    """Kamera goruntusunu yukaridan bakis (kusbakisi) goruntusune cevirir."""
    yukseklik, genislik = goruntu.shape[:2]
    kaynak = np.float32([[genislik * x, yukseklik * y]
                         for x, y in ayarlar.KUSBAKISI_KAYNAK])
    g = ayarlar.KUSBAKISI_GENISLIK
    y = ayarlar.KUSBAKISI_YUKSEKLIK
    hedef = np.float32([[0, y], [g, y], [0, 0], [g, 0]])
    matris = cv2.getPerspectiveTransform(kaynak, hedef)
    return cv2.warpPerspective(goruntu, matris, (g, y))

def ince_cizgiler(maske):
    """Kalin beyaz alanlari (yaya gecidi) eler, sadece ince serit cizgilerini birakir."""
    kernel = np.ones((1, ayarlar.MAX_CIZGI_GENISLIGI), np.uint8)
    return cv2.morphologyEx(maske, cv2.MORPH_TOPHAT, kernel)