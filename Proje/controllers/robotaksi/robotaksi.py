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

    while surucu.step() != -1:
        goruntu = kamera_goruntusu_al(kamera)
        maske = serit.beyaz_cizgi_maskesi(goruntu)

        yukseklik = goruntu.shape[0]
        referans_y = int(yukseklik * ayarlar.REFERANS_SATIR_ORANI)

        # Yesil nokta: hedef konum
        cv2.circle(goruntu, (ayarlar.HEDEF_X, referans_y), 6, (0, 255, 0), -1)

        dogru = serit.cizgi_dogrusu(maske)
        if dogru is not None:
            ust_y = int(yukseklik * ayarlar.ROI_UST_ORAN)
            alt_y = yukseklik - 1
            baslangic = (serit.dogrunun_x_konumu(dogru, ust_y), ust_y)
            bitis = (serit.dogrunun_x_konumu(dogru, alt_y), alt_y)
            # Kirmizi: bulunan cizgi. Sari nokta: olcum noktasi.
            cv2.line(goruntu, baslangic, bitis, (0, 0, 255), 2)
            cizgi_x = serit.dogrunun_x_konumu(dogru, referans_y)
            cv2.circle(goruntu, (cizgi_x, referans_y), 6, (0, 255, 255), -1)
            sapma = cizgi_x - ayarlar.HEDEF_X
        else:
            sapma = None

        # A tusu otonom modu acip kapatir (tus basili kalinca tekrar etmesin)
        tus = klavye.getKey()
        if tus == ord("A") and onceki_tus != ord("A"):
            otonom = not otonom
        onceki_tus = tus

        if otonom:
            direksiyon = dir_modulu.direksiyon_acisi(sapma, direksiyon)
            hiz = ayarlar.OTONOM_HIZ
        else:
            hiz, direksiyon = klavye_ile_surus(tus, hiz, direksiyon)

        surucu.setCruisingSpeed(hiz)
        surucu.setSteeringAngle(direksiyon)

        # Durum yazisi (Turkce karakter kullanma, putText desteklemez)
        durum = "OTONOM" if otonom else "MANUEL"
        yazi = f"{durum}  sapma:{sapma}  direksiyon:{direksiyon:.2f}"
        cv2.putText(goruntu, yazi, (10, 25), cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (255, 255, 255), 2)

        cv2.imshow("Kamera", goruntu)
        cv2.imshow("Maske", maske)
        cv2.waitKey(1)


main()