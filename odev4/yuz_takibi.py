
import cv2
import time
from collections import deque #bunu kullanıp son 60 merkez notkasını birleştircek çizgiyle vuhuuu

def yuz_takibini_baslat():
    

 yuz_takibini_baslat()

merkez_noktalari = deque(maxlen=60)

def yuz_siniflandiricisini_yukle(): #yüz tepit modelini yükler

    model_yolu = cv2.data.haarcascades + "haarcascade_frontalface_default.xml" #hazır mdoeli yükler,,, önden görünen yüzlerin tespiti için
    yuz_siniflandiricisi = cv2.CascadeClassifier(model_yolu) # model yolu hazır yüz tespit modelinin bilgisayarındaki dosya konumunu tutar

    if yuz_siniflandiricisi.empty(): #empty model boş mu dolu mu diye bakar
        print("Hata: Yuz tespit modeli yuklenemedi.")
        return None

    return yuz_siniflandiricisi #yüklenen modeli fonkun dışına gönderiri diğerlerinde de kullanılması için 


def kaynak_ac():

    kaynak = input("Görüntü kaynağı girin (Kamera = 0, video = 2): ")

    if kaynak == "0":
        goruntu_kaynagi = cv2.VideoCapture(0)
    else:
        goruntu_kaynagi = cv2.VideoCapture(2)

    if not kaynak.isOppened:
        print("Görüntü kaynağı açılamadı.")
        return None

    return goruntu_kaynagi


def yuz_tespit_et(gri_goruntu, yuz_siniflandiricisi):
    """Goruntudeki en buyuk yuzu bulur."""

    yuzler = yuz_siniflandiricisi.detectMultiScale( # detect... görüntüdeki yüzleri farklı boyut vre ölçeklerde arar
        gri_goruntu, #yüz bulmak için taranacak görüntü
        scaleFactor=1.1, #görüntünün farklı ölçeklerde taranmasını sağlar her taradama ölçek değişir
        minNeighbors=5, #bir bölgenin yüz kabuli için gerekli komşu tespit sayısı yüksek değer yanlış tespiti azaltır
        minSize=(30, 30) #yüz bölgesinin min genişlik yükdekliği
    )

    if len(yuzler) == 0: #bulunan yüzlerin sayısı
        return None


    en_buyuk_yuz = max(yuzler, key=lambda yuz: yuz[2] * yuz[3]) #bulunan yüzlerin içinden en büyüğü seçer
    #yuzler bakılan liste??, key=lambda yuz: yuz[2]*yuz[3] yuzlerden bir yuz alır genişlik ve yüksekliğini çarpar, alanı bulur
    #lambda kısa isimsiz fonk yapmayı sağlar
    # en sonunda max alanlardan en büyüğü seçer

    return en_buyuk_yuz


def yuz_ciz(frame, yuz): #frame okunna görüntü karesi
    """Yuzun etrafina dikdortgen cizer ve merkez koordinatini hesaplar."""

    x, y, w, h = yuz #yuzun koordinatları

    merkez_x = x + w // 2
    merkez_y = y + h // 2
    #merkezin koordinatları hesaplar

    """
    x: Yüz dikdörtgeninin sol üst köşesinin yatay koordinatı.
    y: Sol üst köşenin dikey koordinatı.
    w: Dikdörtgenin genişliği.
    h: Dikdörtgenin yüksekliği.
    """


    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2) #görüntünün üzerine dikdörtgen çizer,, görüntü, başalngıç nokta, bitiş nokta, renk, kalınlık

    cv2.putText( #yazı yazdırır
        frame, #görüntü
        f"Merkez: ({merkez_x}, {merkez_y})", #yazı
        (10, 30), #konum
        cv2.FONT_HERSHEY_SIMPLEX, #font
        0.7, #boyut
        (0, 255, 0), #renk
        2 #kalınlık
    )

def merkez_hesapla():

    x, y, w, h = yuz

    merkez_x = x + w // 2
    merkez_y = y + h // 2

    merkez = merkez_x, merkez_y
        
    return merkez

"""
        x: Yüz dikdörtgeninin sol üst köşesinin yatay koordinatı.
        y: Sol üst köşenin dikey koordinatı.
        w: Dikdörtgenin genişliği.
        h: Dikdörtgenin yüksekliği.
        """

def merkez_takip(merkez):



def sure_yaz(frame, baslangic_zamani):
    """Yuzun gorunme suresini ekrana yazar."""

    gecen_sure = time.time() - baslangic_zamani #bilgisayarın o anki saati sn cinsi - başlangıç zamanı geçen süreiy verir

    cv2.putText( #geçe süreyi ekrana yazdırı
        frame,
        f"Sure: {gecen_sure:.1f} saniye",
        (frame.shape[1] - 220, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (225, 0, 0),
        2
    )



def yuz_takibini_baslat():
    """Yuz takip programinin ana dongusunu calistirir."""

    yuz_siniflandiricisi = yuz_siniflandiricisini_yukle() #hazır model

    if yuz_siniflandiricisi is None: #hazır model var mı
        return

    kaynak = kaynak_ac()

    if kaynak is None: #kaynak açıldı mı
        return

   

    try:
        while True:

            basarili, frame = kaynak.read() #yeni bir kare okur

            if not basarili:
                print("Hata: Kaynaktan goruntu alinamadi.")
                break

            gri_goruntu = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) #görüntüyü gri tona çevirme çünlü haar cascade gri tonlu çalışıyor

            yuz = yuz_tespit_et(gri_goruntu, yuz_siniflandiricisi)

            if yuz is not None: #yüz varsa

                
                if baslangic_zamani is None:
                    baslangic_zamani = time.time() #zamanı başlat

                yuz_ciz(frame, yuz) #diködrtgen çizer

                sure_yaz(frame, baslangic_zamani) #süreyi yazar

            else:
                # Yuz kayboldugunda sayaci sifirla.
                baslangic_zamani = None

            cv2.imshow("Yuz Takibi", frame) #görüntüyü ayrı pencerede açar

            # q tusuna basildiginda programi kapat.
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        kaynak.release() #kaynağı serbest bırakır
        cv2.destroyAllWindows() #tüm opencv pencerelerini kapatır
        

yuz_takibini_baslat()