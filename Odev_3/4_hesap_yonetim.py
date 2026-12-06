import json

dosya = "hesaplar.json"


class Hesap: #hesap sınıfı
    def __init__(self, sahip, hesap_no, bakiye=0): #başlangıç bilgileri
        self.sahip = sahip
        self.hesap_no = hesap_no
        self.bakiye = bakiye
        self.gecmis = []

    def para_yatir(self, tutar):
        if tutar <= 0:
            print("Tutar pozitif olmalıdır.")
            return
        else:
            self.bakiye += tutar
            self.gecmis.append({
                "islem": "Yatırma",
                 "tutar": tutar,
                 "bakiye": self.bakiye
            })
            print(f"{tutar:.2f} TL yatırıldı. Yeni bakiye: {self.bakiye:.2f} TL")

    def para_cek(self, tutar):
        if tutar <= 0:
            print("Tutar pozitif olmalıdır.")
            return
        if tutar > self.bakiye:
            print("Yetersiz bakiye.")
            return
        self.bakiye -= tutar
        self.gecmis.append({
            "islem": "Çekme",
            "tutar": tutar,
            "bakiye": self.bakiye
        })
        print(f"{tutar:.2f} TL çekildi. Yeni bakiye: {self.bakiye:.2f} TL")

    def bakiye_goster(self):
         print("Hesap sahibi:", self.sahip)
         print("Hesap numarası:", self.hesap_no)
         print("Güncel bakiye:", self.bakiye, "TL")

    def gecmisi_goster(self):
        print("\n--- İŞLEM GEÇMİŞİ ---")
        if len(self.gecmis) == 0:
            print("Henüz işlem yok.")
            return
        for islem in self.gecmis:
            print("İşlem:", islem["islem"])
            print("Tutar:", islem["tutar"], "TL")
            print("İşlem sonrası bakiye:", islem["bakiye"], "TL")



hesaplar = []

def kaydet():
    veriler = []

    for hesap in hesaplar:
        veriler.append({
            "ad": hesap.sahip,
            "hesap_no": hesap.hesap_no,
            "bakiye": hesap.bakiye,
            "gecmis": hesap.gecmis
        })

    with open("hesaplar.json", "w", encoding="utf-8") as dosya:
        json.dump(veriler, dosya, ensure_ascii=False, indent=4)


def yukle():
    try:
        with open("hesaplar.json", "r", encoding="utf-8") as dosya:
            veriler = json.load(dosya)

            for veri in veriler:
                hesap = Hesap(
                    veri["ad"],
                    veri["hesap_no"],
                    veri["bakiye"]
                )
                hesap.gecmis = veri["gecmis"]
                hesaplar.append(hesap)

    except FileNotFoundError:
        print("Kayıt dosyası bulunamadı. Yeni sistem başlatıldı.")


def hesap_bul(hesap_no):
    for hesap in hesaplar:
        if hesap.hesap_no == hesap_no:
            return hesap

    return None


def hesap_ac():
    ad = input("Hesap sahibinin adı: ")
    hesap_no = input("Hesap numarası: ")

    if hesap_bul(hesap_no) is not None:
        print("Bu hesap numarası zaten kullanılıyor.")
        return

    yeni_hesap = Hesap(ad, hesap_no)
    hesaplar.append(yeni_hesap)

    kaydet()

    print("Yeni hesap başarıyla oluşturuldu.")


def para_yatir():
    hesap_no = input("Hesap numarası: ")
    hesap = hesap_bul(hesap_no)

    if hesap is None:
        print("Hesap bulunamadı.")
        return

    try:
        tutar = float(input("Yatırılacak tutar: "))
        hesap.para_yatir(tutar)
        kaydet()

    except ValueError:
        print("Hata: Lütfen sayısal bir tutar giriniz.")



def para_cek():
    hesap_no = input("Hesap numarası: ")
    hesap = hesap_bul(hesap_no)

    if hesap is None:
        print("Hesap bulunamadı.")
        return

    try:
        tutar = float(input("Çekilecek tutar: "))
        hesap.para_cek(tutar)
        kaydet()

    except ValueError:
        print("Hata: Lütfen sayısal bir tutar giriniz.")



def bakiye_goster():
    hesap_no = input("Hesap numarası: ")
    hesap = hesap_bul(hesap_no)

    if hesap is None:
        print("Hesap bulunamadı.")
    else:
        hesap.bakiye_goster()


def gecmis_goster():
    hesap_no = input("Hesap numarası: ")
    hesap = hesap_bul(hesap_no)

    if hesap is None:
        print("Hesap bulunamadı.")
    else:
        hesap.gecmisi_goster()



def para_transferi():
    gonderen_no = input("Gönderen hesap numarası: ")
    alici_no = input("Alıcı hesap numarası: ")

    gonderen = hesap_bul(gonderen_no)
    alici = hesap_bul(alici_no)

    if gonderen is None or alici is None:
        print("Hesaplardan biri bulunamadı.")
        return

    if gonderen_no == alici_no:
        print("Kendi hesabınıza transfer yapamazsınız.")
        return

    try:
        tutar = float(input("Transfer tutarı: "))

        if tutar <= 0:
            print("Tutar pozitif olmalıdır.")
        elif tutar > gonderen.bakiye:
            print("Yetersiz bakiye.")
        else:
            gonderen.bakiye -= tutar
            alici.bakiye += tutar

            gonderen.gecmis.append({
                "islem": "Para transferi gönderildi",
                "tutar": tutar,
                "bakiye": gonderen.bakiye
            })

            alici.gecmis.append({
                "islem": "Para transferi alındı",
                "tutar": tutar,
                "bakiye": alici.bakiye
            })

            print("Transfer başarılı.")
            kaydet()

    except ValueError:
        print("Hata: Sayısal bir tutar giriniz.")


yukle()

while True:

    print("\n===== BANKA HESAP SİSTEMİ =====")
    print("1 - Yeni hesap aç")
    print("2 - Para yatır")
    print("3 - Para çek")
    print("4 - Bakiye görüntüle")
    print("5 - İşlem geçmişi")
    print("6 - Para transferi")
    print("7 - Çıkış")

    secim = input("Yapmak istediğiniz işlemi seçiniz: ")

    if secim == "1":
        hesap_ac()

    elif secim == "2":
        para_yatir()

    elif secim == "3":
        para_cek()

    elif secim == "4":
        bakiye_goster()

    elif secim == "5":
        gecmis_goster()

    elif secim == "6":
        para_transferi()

    elif secim == "7":
        kaydet()
        print("Banka sisteminden çıkış yapıldı.")
        break

    else:
        print("Geçersiz seçim. Tekrar deneyiniz.")

