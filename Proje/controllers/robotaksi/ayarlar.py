"""Tum parametreler burada toplanir."""

# Cihaz adlari (world dosyasindaki name alanlariyla ayni olmali)
KAMERA_ADI = "camera"
LIDAR_ADI = "lidar"

# Klavye ile surus
MAX_HIZ = 30.0            # km/h
HIZ_ADIMI = 1.0           # her adimda hiz degisimi
MAX_DIREKSIYON = 0.5      # radyan
DIREKSIYON_ADIMI = 0.02   # her adimda direksiyon degisimi
DIREKSIYON_SONUMU = 0.9   # tusa basilmazken direksiyonun ortaya donme orani

# Lidar
LIDAR_ON_ORNEK = 20       # orta olcumun solundan ve sagindan alinacak olcum sayisi

# Serit tespiti
BEYAZ_ESIK = 180          # bu parlaklik ustu beyaz cizgi sayilir (0-255)
BEYAZ_MAX_DOYGUNLUK = 40  # beyaz renksizdir, daha renkli pikseller elenir (0-255)
ROI_UST_ORAN = 0.55       # goruntunun ust yuzde 55'i yok sayilir

MIN_CIZGI_PIKSELI = 30    # bundan az beyaz piksel varsa cizgi yok sayilir
YAKIN_BANT = 15           # en alttaki beyaz satirdan kac satir yukari bakilacagi

REFERANS_SATIR_ORANI = 0.6   # cizginin x konumu, goruntu yuksekliginin bu oraninda olculur
HEDEF_X = 191   # arac seritin ortasindayken cizginin x konumu (Reset'ten hemen sonra olculdu)

# Kontrol
KP = 0.003          # direksiyon = KP * sapma (piksel). Titriyorsa kucult, tepkisizse buyut
OTONOM_HIZ = 5.0    # km/h, otonom modda sabit hiz

