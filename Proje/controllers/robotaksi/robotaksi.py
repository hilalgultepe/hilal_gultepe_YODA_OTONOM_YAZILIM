from vehicle import Driver
from controller import Keyboard
import numpy as np
import cv2
from kontrol import direksiyon as dir_modulu
import ayarlar
from algilama import serit


def kamera_goruntusu_al(kamera):
    """Webots kamerasindan BGR (OpenCV) goruntusu dondurur."""
    ham = kamera.getImage()
    goruntu = np.frombuffer(ham, np.uint8).reshape(
        (kamera.getHeight(), kamera.getWidth(), 4)
    )
    return goruntu[:, :, :3].copy()


def on_mesafe(lidar):
    """Aracin onundeki en yakin engelin mesafesini (metre) dondurur."""
    olcumler = lidar.getRangeImage()
    orta = len(olcumler) // 2
    on = olcumler[orta - ayarlar.LIDAR_ON_ORNEK : orta + ayarlar.LIDAR_ON_ORNEK]
    return min(on)


def klavye_ile_surus(tus, hiz, direksiyon):
    """Basilan tusa gore yeni hizi ve direksiyon acisini hesaplar."""
    if tus == Keyboard.UP:
        hiz += ayarlar.HIZ_ADIMI
    elif tus == Keyboard.DOWN:
        hiz -= ayarlar.HIZ_ADIMI
    elif tus == Keyboard.RIGHT:
        direksiyon += ayarlar.DIREKSIYON_ADIMI
    elif tus == Keyboard.LEFT:
        direksiyon -= ayarlar.DIREKSIYON_ADIMI
    else:
        direksiyon *= ayarlar.DIREKSIYON_SONUMU

    hiz = max(0.0, min(ayarlar.MAX_HIZ, hiz))
    direksiyon = max(-ayarlar.MAX_DIREKSIYON, min(ayarlar.MAX_DIREKSIYON, direksiyon))
    return hiz, direksiyon


def main():
    print("robotaksi basladi")
    surucu = Driver()
    adim = int(surucu.getBasicTimeStep())

    klavye = surucu.getKeyboard()
    klavye.enable(adim)

    kamera = surucu.getDevice(ayarlar.KAMERA_ADI)
    kamera.enable(adim)

    lidar = surucu.getDevice(ayarlar.LIDAR_ADI)
    lidar.enable(adim)

    hiz = 0.0
    direksiyon = 0.0
    otonom = False
    onceki_tus = -1
    sayac = 0
    yumusak_cx = None
    kayip_kare = 0
    while surucu.step() != -1:
        goruntu = kamera_goruntusu_al(kamera)
        kus = serit.kusbakisi(goruntu)
        maske = serit.beyaz_cizgi_maskesi(kus, roi_ust=0.0)
        maske = serit.ince_cizgiler(maske)
        
        ham_cx = serit.cizgi_merkezi(maske)
        gecit = (ham_cx == -1)

        if (ham_cx is not None and not gecit and yumusak_cx is not None
                and abs(ham_cx - yumusak_cx) > ayarlar.MAX_ZIPLAMA
                and kayip_kare <= ayarlar.TUT_KARE):
            ham_cx = None   # ani sicrama: bu kareyi gecersiz say

        if ham_cx is not None and not gecit:
            kayip_kare = 0
            ...

        if ham_cx is not None and not gecit:
            kayip_kare = 0
            if yumusak_cx is None:
                yumusak_cx = ham_cx
            else:
                fark = ham_cx - yumusak_cx
                fark = max(-ayarlar.MAX_CX_ADIMI, min(ayarlar.MAX_CX_ADIMI, fark))
                yumusak_cx += fark
            cx = int(yumusak_cx)
        else:
            kayip_kare += 1
            if gecit or kayip_kare > ayarlar.TUT_KARE:
                yumusak_cx = None
            cx = None

        sapma = None if (cx is None or gecit) else cx - ayarlar.HEDEF_X
        # Kusbakisi uzerine olcum noktalarini ciz
        kus_yuk, kus_gen = kus.shape[:2]
        orta_y = kus_yuk // 2
        cv2.circle(kus, (ayarlar.HEDEF_X, orta_y), 6, (0, 255, 0), -1)
        if cx is not None and cx != -1:
            cv2.circle(kus, (cx, orta_y), 6, (0, 255, 255), -1)

        # Kamera uzerine kusbakisi yamugunu ciz (ayar icin)
        yukseklik, genislik = goruntu.shape[:2]
        yamuk = np.array([[genislik * x, yukseklik * y]
                          for x, y in ayarlar.KUSBAKISI_KAYNAK], np.int32)
        yamuk = yamuk[[0, 1, 3, 2]]
        cv2.polylines(goruntu, [yamuk], True, (255, 255, 0), 1)

        sayac += 1
        if sayac % 5 == 0:
            print("cx:", cx, "sapma:", sapma, "dir:", round(direksiyon, 2))

        cv2.imshow("Kamera", goruntu)
        cv2.imshow("Kusbakisi", kus)
        cv2.imshow("Maske", maske)
        cv2.waitKey(1)

        tus = klavye.getKey()

        # A tusuna basildigi anda otonomu ac/kapat
        if tus == ord('A') and onceki_tus != ord('A'):
            otonom = not otonom
            print("OTONOM:", otonom)
        onceki_tus = tus

        if otonom:
            direksiyon = dir_modulu.direksiyon_acisi(sapma, direksiyon, gecit, kayip_kare, serit.son_egim)
            hiz = min(ayarlar.OTONOM_HIZ, hiz + 0.05)
            if kayip_kare > ayarlar.DUR_KARE:
                hiz = 0.0
        else:
            hiz, direksiyon = klavye_ile_surus(tus, hiz, direksiyon)

        surucu.setCruisingSpeed(hiz)
        surucu.setSteeringAngle(direksiyon)

main()