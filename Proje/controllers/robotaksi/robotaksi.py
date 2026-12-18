from vehicle import Driver
from controller import Keyboard
import numpy as np
import cv2
from kontrol import direksiyon as dir_modulu
import ayarlar
from algilama import serit, engel
from kontrol.kacinma import Kacinma
import os
from algilama.tabela import TabelaAlgilayici


def kamera_goruntusu_al(kamera):
    """Webots kamerasindan BGR (OpenCV) goruntusu dondurur."""
    ham = kamera.getImage()
    goruntu = np.frombuffer(ham, np.uint8).reshape(
        (kamera.getHeight(), kamera.getWidth(), 4)
    )
    return goruntu[:, :, :3].copy()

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
    kacinma = Kacinma()
    hedef_x = ayarlar.HEDEF_X
    onceki_durum = "SERIT"
    kayit = False
    tabela = TabelaAlgilayici()
    tabela_sonuclari = []
    os.makedirs(ayarlar.VERI_KLASORU, exist_ok=True)
    kayitli = len(os.listdir(ayarlar.VERI_KLASORU))
    while surucu.step() != -1:
        goruntu = kamera_goruntusu_al(kamera)
        ham = goruntu.copy()
        if sayac % ayarlar.YOLO_KARE_ATLAMA == 0:
            tabela_sonuclari = tabela.algila(ham)
        tabela_goruntu = tabela.ciz(ham.copy(), tabela_sonuclari)
        cv2.imshow("Tabela Algilama", tabela_goruntu)
        mesafe = engel.on_mesafe(lidar)
        hiz_kmh = surucu.getCurrentSpeed()
        if hiz_kmh != hiz_kmh:        # nan kontrolu
            hiz_kmh = 0.0
        yol_adimi = abs(hiz_kmh) / 3.6 * adim / 1000
        if otonom:
            genislik = engel.engel_genisligi(lidar, mesafe) if mesafe < ayarlar.KACIS_BASLAT_MESAFESI else 0.0
            hedef_x, dur = kacinma.guncelle(mesafe, yol_adimi, genislik)
            if kacinma.durum != onceki_durum:
                print("DURUM:", onceki_durum, "->", kacinma.durum,
                      "| mesafe:", round(mesafe, 1),
                      "| genislik:", round(genislik, 1),
                      "| kalan:", round(kacinma.kalan, 1),
                      "| hedef_x:", hedef_x)
            onceki_durum = kacinma.durum
        else:
            hedef_x, dur = ayarlar.HEDEF_X, False
        kus = serit.kusbakisi(goruntu)
        maske = serit.beyaz_cizgi_maskesi(kus, roi_ust=0.0)
        maske = serit.ince_cizgiler(maske)

        max_oran = (ayarlar.OLCUM_MAX_X_ORAN if kacinma.durum == "SERIT"
                    else ayarlar.OLCUM_MAX_X_ORAN_KACIS)
        ham_cx = serit.cizgi_merkezi(maske, max_oran)
        gecit = (ham_cx == -1)

        # Kayip sirasinda yumusatmayi ne kadar tutacagiz
        tut_kare = (ayarlar.TUT_KARE if kacinma.durum == "SERIT"
                    else ayarlar.KAC_TUT_KARE)

        # Sicrama filtresi: sadece kacinma (KAC/DON) sirasinda calisir
        if (ham_cx is not None and not gecit and yumusak_cx is not None
                and kacinma.durum != "SERIT"
                and abs(ham_cx - yumusak_cx) > ayarlar.MAX_ZIPLAMA
                and kayip_kare <= tut_kare):
            ham_cx = None   # kacinma sirasinda ani sicrama: bu kareyi gecersiz say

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
            if gecit or kayip_kare > tut_kare:
                yumusak_cx = None
            cx = None

        sapma = None if (cx is None or gecit) else cx - hedef_x
        # Kusbakisi uzerine olcum noktalarini ciz
        kus_yuk, kus_gen = kus.shape[:2]
        orta_y = kus_yuk // 2
        cv2.circle(kus, (hedef_x, orta_y), 6, (0, 255, 0), -1)
        if cx is not None and cx != -1:
            cv2.circle(kus, (cx, orta_y), 6, (0, 255, 255), -1)

        # Kamera uzerine kusbakisi yamugunu ciz (ayar icin)
        yukseklik, genislik = goruntu.shape[:2]
        yamuk = np.array([[genislik * x, yukseklik * y]
                          for x, y in ayarlar.KUSBAKISI_KAYNAK], np.int32)
        yamuk = yamuk[[0, 1, 3, 2]]
        cv2.polylines(goruntu, [yamuk], True, (255, 255, 0), 1)
        cv2.putText(goruntu, kacinma.durum, (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        sayac += 1
        if sayac % 5 == 0:
            print("cx:", cx, "sapma:", sapma, "mesafe:", round(mesafe, 1), "dir:", round(direksiyon, 2))

        cv2.imshow("Kamera", goruntu)
        cv2.imshow("Kusbakisi", kus)
        cv2.imshow("Maske", maske)
        cv2.waitKey(1)

        tus = klavye.getKey()

        # A tusuna basildigi anda otonomu ac/kapat
        if tus == ord('A') and onceki_tus != ord('A'):
            otonom = not otonom
            print("OTONOM:", otonom)
        if tus == ord('V') and onceki_tus != ord('V'):
            kayit = not kayit
            print("KAYIT:", kayit)
        if kayit and sayac % ayarlar.VERI_ARALIGI == 0:
            cv2.imwrite(f"{ayarlar.VERI_KLASORU}/goruntu_{kayitli:04d}.png", ham)
            kayitli += 1
        onceki_tus = tus

        if otonom:
            direksiyon = dir_modulu.direksiyon_acisi(
                sapma, direksiyon, gecit, kayip_kare, serit.son_egim)
            hiz = min(ayarlar.OTONOM_HIZ, hiz + ayarlar.HIZ_ARTIS_ADIMI)
            if kayip_kare > ayarlar.DUR_KARE:
                hiz = 0.0
            if dur:
                hiz = 0.0
                surucu.setBrakeIntensity(1.0)
            else:
                surucu.setBrakeIntensity(0.0)
        else:
            hiz, direksiyon = klavye_ile_surus(tus, hiz, direksiyon)
            surucu.setBrakeIntensity(0.0)
        surucu.setCruisingSpeed(hiz)
        surucu.setSteeringAngle(direksiyon)

main()