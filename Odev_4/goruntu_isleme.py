
import cv2
import numpy as np

image1 = cv2.imread("image.jpeg") #görüntü okuma
cv2.imwrite("yeni_resim.jpg", image1) # görüntüyü kaydetme

image1.size # 1218816 # piksel sayısı
image1.dtype # uint8 #, 0 ile 255 arasında değer tutabilen 8 bitlik tam sayı veri türüdür # veri tipi
image1.shape  # (552, 736, 3) # yükseklik, genişlik, kanal bilgisi(görüntünün her pikselinde kaç farklı renk bileşeni bulunduğunu gösterir.)


image1[230, 80]  # (B, G, R) değerleri # y =230 x = 80 deki renk

b, g, r = image1[230, 80]
print(f"Blue: {b}, Green: {g}, Red: {r}") # üsttekinin aynısı yazarken b g r diye de belirtmiş

image1[130, 81] = [255, 255, 255] # pikseli beyaz yap


for i in range(200):
    image1[130, i] = [255, 255, 255] #döngü boyunca piksel piksel beyaz yatay([130, i] dediği için yatay/ [i, 130] deseydi dikey olacaktı) çizgi çekmiş


   
image1[130, 0:200] = [255, 255, 255] # 130.satır, 0-199 arası pikselleri beyaza boyar


image1[100:150, 50:150] = [0, 255, 0]  #100-149 satır, 50-149 sütun, dikdörtgeni yeşile[0, 255,0]



cv2.imshow("Image-1", image1) # görüntüyü pencerede gösterir
cv2.waitKey(0) # kullanıcının tuş basmasını bekler
cv2.destroyAllWindows() # tüm açılan opencv pencerelerini kapatır




crop = image1[20:100, 60:120]  # 20-99 satır 60-99 sütun diktörtgen alan seçer



image1[40:120, 80:140] = crop # kesilen parçayı belli bir yere kopyalar(20-119 satır 80-139 sütun)


image1 = cv2.imread("resim1.png", 0)
cv2.imshow("Grayscale Image-1", image1) # başlangıçta direkt gri



image1_gray = cv2.cvtColor(image1, cv2.COLOR_BGR2GRAY) #cvtColor renk uzayını değiştirir COLOR_BGR2GRAY BGR renk formatından gri tonlamaya dönüştürür
cv2.imshow("Grayscale Image-1", image1_gray)
cv2.imshow("Original Image-1", image1)


height, width, channel_count = image1.shape # yükseklik genişlik renk kanalı


height, width = image1_gray.shape #gri görüntüde renk kanalı yok




image1[:, :, 0] = 255  # bütün satır sütünlardaki maviyi 255 yapar

"""

0 renkten hiç yok
255 max
150 orta 

bgr

"""



image1[:, :, 1] = 150  # bütün görüntünün yeşil kanalını 150 yapar
image1[:, :, 2] = 50   # bütün görüntünün kırmızı kanalını 50 yapar


image1[100:125, 75:150, 2] = 255 # 100-124 satırlar 75-149 sütunlar kırmızı 255 yapae

resized = cv2.resize(image1, (300, 200)) # 300 genişlik 200 yükseklik olacka şekilde yeniden boyutlandırı


crop = image1[50:250, 100:300] # 50-249 satır 100-299 sütun diktdörtgen parça alıyor orjinali bozmuypr

cv2.flip() # görüntüyü çevirme

flip = cv2.flip(image1, 1) # yatay çevirir
flip = cv2.flip(image1, 0) #dikey çevirir
flip = cv2.flip(image1, -1) #hem yatay hem dikey

cv2.rectangle(image1, (50, 100), (150, 30), [0, 0, 255], 3) #dikdörtgen çizer #50,100 ilk köşe,,, 150,30 karşı köşe,,, 0,0,225 renk kırmızı 3 çizgi kalınlığı

cv2.line(image1, (0, 0), (100, 100), (150, 125, 89), 3) # çizgi çizer # 0,0 başlangıç,,, 100,100 bitiş,,, 150,125,89 renk,,, 3 çizgi kalınlığı

cv2.circle(image3, (100, 260), 25, (0, 255, 0), 3) # daire çizer #100, 260 merkez noktası,,, 25 yarıçap,,, 0,255,0 yeşil,,, 3çizgi kalınlığı 

cv2.putText(image1, "HILAL", (200, 200), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 0, 0), 5) # yazı yazar # 200,200 başlangıç,,,, Font.... font,,, 1 yazı boyutu,,,, 255, 0, 0 mavi renk,,, 5 yazı kalınlığı



#video başlatma

# cv2.VideoCapture(x): Kameradan veya video kaynağından görüntü alır
# 0 = Built-in (laptop) camera
# 1 = External USB camera
# 2 = Video file

camera = cv2.VideoCapture(0)  


#kameradan sürekli kare okuma
while True:
    ret, frame = camera.read() #ret kare başarıyla okundu mu TF frame okunan görüntünün kendisi


    if not ret:
        break 


    frame[:, :, 0] = 160  # okunan görüntünün mavi kanalındaki tüm pikselleri 160 yapar

    cv2.rectangle(frame, (225, 225), (400, 400), (0, 0, 255), 2) #dörtgen


    cv2.imshow("Camera Frame", frame)


    if cv2.waitKey(30) & 0xFF == ord("q"): #30 milisn bekler Q tuşunun sayısal karşılığını veiri
        break


camera.release() #kaynağı serbest bırakır
cv2.destroyAllWindows()




#Haar Cascade, görüntülerde belirli nesneleri (örneğin insan yüzü, göz, gülümseme) tespit etmek için kullanılan önceden eğitilmiş bişi ama NE
#CascadeClassifier: Haar Cascade sınıflandırıcısını yükler.
#detectMultiScale sınıflandırıcıyı kullanarak görüntüde yüz aramamızı sağlar bulduğu her yüz için dör değer döndürür x8(sol üst köşe yatayı), y(sol üst köşe dikey), w(dikdörtgen genişliği), h(dikdörget yüksekliği)
