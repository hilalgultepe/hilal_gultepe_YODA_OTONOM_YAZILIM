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

MIN_CIZGI_PIKSELI = 15    # bundan az beyaz piksel varsa cizgi yok sayilir
YAKIN_BANT = 15           # en alttaki beyaz satirdan kac satir yukari bakilacagi

REFERANS_SATIR_ORANI = 0.6   # cizginin x konumu, goruntu yuksekliginin bu oraninda olculur
HEDEF_X = 59   # arac seritin ortasindayken cizginin x konumu (Reset'ten hemen sonra olculdu)

# Kontrol
KP = 0.006       # direksiyon = KP * sapma (piksel). Titriyorsa kucult, tepkisizse buyut
OTONOM_HIZ = 5.0    # km/h, otonom modda sabit hiz
MIN_HIZ = 5.0

OLCUM_UST_ORAN = 0.55
OLCUM_ALT_ORAN = 1.0
OLCUM_MIN_X_ORAN = 0.0
KD = 0
SUMLAMA = 0.5


KAYIP_SONUMU = 0.99
KAYIP_ACISI = 0.2

# Kusbakisi donusumu: kaynak yamuk (goruntu genislik/yukseklik orani)
# sira: alt-sol, alt-sag, ust-sol, ust-sag
KUSBAKISI_KAYNAK = [(0.019, 0.671), (0.981, 0.671), (0.3625, 0.549), (0.6375, 0.549)]
KUSBAKISI_GENISLIK = 300
KUSBAKISI_YUKSEKLIK = 250
OLCUM_NOKTASI = 1.0

MAX_CIZGI_PIKSELI = 3000

KAYIP_ESIK = 5

MAX_CX_ADIMI = 6      # cx bir karede en fazla bu kadar piksel degisebilir
TUT_KARE = 15         # cizgi kaybolunca son olcumu bu kadar kare tut (~1 sn)

MAX_DIREKSIYON_ADIMI = 0.03   # direksiyon bir karede en fazla bu kadar degisir

DUR_KARE = 250
KURTAR_KARE = 45

MAX_CIZGI_GENISLIGI = 13
MAX_ZIPLAMA = 40
KAC_TUT_KARE = 60

KEGIM = 0.4 # yon hatasi (cizgi egimi) kazanci

KACIS_BASLAT_MESAFESI = 12.0   # engele bu kadar kala kacisa basla (m)
GUVENLI_PAYI = 2.0            # arac boyu kadar ek yol (m)
HEDEF_X_SOL = 195             # komsu seritte cizginin gorunecegi x
KAYMA_ADIMI = 0.7             # hedef her karede en fazla bu kadar piksel kayar
ENGEL_DUR_MESAFESI = 4.0
OLCUM_MAX_X_ORAN = 0.55       
DONUS_ADIMI = 2.0
OLCUM_MAX_X_ORAN_KACIS = 0.78
ENGEL_UZUNLUK_KATSAYISI = 4.5
ENGEL_MIN_UZUNLUK = 1.0
ENGEL_MAX_UZUNLUK = 10.0
SERIT_YARI_GENISLIK = 1.2 # m. Araç yarı genişliği (~1.0) + pay. Bundan yanda kalan nesneler engel sayılmaz

MIN_ENGEL_ISINI = 3   # bir nesne engel sayilmak icin en az bu kadar yan yana isinla gorunmeli (direkleri eler)

VIRAJ_YAVASLAMA = 0.0

KAYMA_METRE_BASINA = 12.0

DONUS_METRE_BASINA = 22.0

KAYIP_MIN_ACI = 0.15

DIREKSIYON_KAYIP_SONUMU = 0.9   # cizgi kayipta/gecitte direksiyonun her karede azalma carpani
SAPMA_ESKI_AGIRLIK = 0.7        # son_sapma yumusatmasinda eski degerin agirligi
HIZ_ARTIS_ADIMI = 0.05          # otonomda her karede hiz artisi (km/h)

# YOLO veri toplama
VERI_KLASORU = "../../veri/ham"   # Webots kontrolcu klasorunden Proje/veri/ham
VERI_ARALIGI = 20                 # kac karede bir goruntu kaydedilsin

# --- Tabela algilama (YOLO) ---
MODEL_YOLU = "../../model/best.pt"   # controller klasorune gore yol
YOLO_GUVEN_ESIGI = 0.5               # bunun altindaki tahminler cizilmez
YOLO_GORUNTU_BOYUTU = 640            # egitimdeki imgsz ile ayni
YOLO_KARE_ATLAMA = 2                 # her 2 karede bir calistir (hiz icin)