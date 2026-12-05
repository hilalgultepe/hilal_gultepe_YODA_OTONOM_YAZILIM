import cv2
import time
from collections import deque


# Sınıflandırıcıyı getirme

def yuz_siniflandiricisini_yukle(): 

    model_yolu = cv2.data.haarcascades + "haarcascade_frontalface_default.xml" # Hazır modeli yükler
    yuz_siniflandiricisi = cv2.CascadeClassifier(model_yolu)

    if yuz_siniflandiricisi.empty():
        print("Hata: Yuz tespit modeli yuklenemedi.")
        return None

    return yuz_siniflandiricisi

# Kaynak açma

def kaynak_ac():

    kaynak = input("Görüntü kaynağı girin (Kamera = 0, video = 1): ")

    if kaynak == "0":
        goruntu_kaynagi = cv2.VideoCapture(0)
    elif kaynak == "1":
        video_yolu = input("Video dosyasının yolunu girin: ")
        goruntu_kaynagi = cv2.VideoCapture(video_yolu)
    else:
        print("Geçersiz seçim.")
        return None

    if not goruntu_kaynagi.isOpened():
        print("Görüntü kaynağı açılamadı.")
        return None

    return goruntu_kaynagi


# Yüz tespit etme

def yuz_tespit_edici(gri_goruntu, yuz_siniflandiricisi):
   
    yuzler = yuz_siniflandiricisi.detectMultiScale( 
        gri_goruntu,
        scaleFactor=1.1, 
        minNeighbors=5, 
        minSize=(60, 60) 
    )

    return yuzler

# En büyük yüzü seçme

def buyuk_yuzu_sec(yuzler):
   
        if len(yuzler) == 0: 
            return None
        
        en_buyuk_yuz = max(yuzler, key=lambda yuz: yuz[2] * yuz[3])
        return en_buyuk_yuz

# Kare içine alma

def dik_ciz(frame, yuz):

    x, y, w, h = yuz 

    merkez_x = x + w // 2
    merkez_y = y + h // 2
    merkez = (merkez_x, merkez_y)

    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv2.putText(
        frame, 
        f"Merkez: ({merkez_x}, {merkez_y})", 
        (10, 30), 
        cv2.FONT_HERSHEY_SIMPLEX, 
        0.7, #
        (0, 255, 0), 
        2 
    )
    return merkez

# Merkez takibi

merkez = deque(maxlen=60)

def merkez_takibi(frame, merkez):

    for i in range(1, len(merkez)):

        cv2.line(
            frame,
            merkez[i - 1],
            merkez[i],
            (0, 0, 255),
            2
        )
    

# Ekrana süre yazma

def sure_yaz(frame, baslangic_zamani):
     
    gecen_sure = time.time() - baslangic_zamani

    cv2.putText(
            frame,
            f"Sure: {gecen_sure:.1f} saniye",
            (frame.shape[1] - 220, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (225, 255, 255),
            2
         )

# 

def yuz_takibini_baslat():

    yuz_siniflandiricisi = yuz_siniflandiricisini_yukle()

    if yuz_siniflandiricisi is None:
        return

    goruntu_kaynagi = kaynak_ac()

    if goruntu_kaynagi is None:
        return

    baslangic_zamani = None

    try:

        while True:

            basarili, frame = goruntu_kaynagi.read()

            if not basarili:
                print("Hata: Kaynaktan goruntu alinamadi.")
                break
        
            gri_goruntu = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
            yuzler = yuz_tespit_edici(gri_goruntu, yuz_siniflandiricisi)
            yuz = buyuk_yuzu_sec(yuzler)

            if yuz is not None:

                if baslangic_zamani is None:
                    baslangic_zamani = time.time() 
            
                yeni_merkez = dik_ciz(frame, yuz)
                merkez.append(yeni_merkez)
                sure_yaz(frame, baslangic_zamani)
                merkez_takibi(frame, merkez)

            else:
                baslangic_zamani = None
                merkez.clear()
        
            cv2.imshow("Yuz Takibi", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
        
    finally:
        goruntu_kaynagi.release() 
        cv2.destroyAllWindows() 
                
yuz_takibini_baslat()
