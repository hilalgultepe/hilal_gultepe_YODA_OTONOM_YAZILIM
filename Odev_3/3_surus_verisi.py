


def veri_oku(): #dosya okuma
    zamanlar = []
    hizlar = []
    eksik_sayi = 0

    try:
        with open("surus_verisi.csv", "r", encoding="utf-8") as dosya: #okuma modu

            satirlar = dosya.readlines()[1:] #satırları listeleme

            for satir in satirlar: #her satırı işleme alır
                satir = satir.strip()
                veriler = satir.split(",") #virgüllerde böler

                zaman = int(veriler[0])
                hiz = veriler[1]

                if hiz == "":
                    eksik_sayi += 1
                    continue

                hiz = float(hiz)

                zamanlar.append(zaman)
                hizlar.append(hiz)

        return zamanlar, hizlar, eksik_sayi

    except FileNotFoundError:
        print("surus_verisi.csv dosyası bulunamadı.")
        return None, None, None

def toplam_olcum(hizlar):
    return len(hizlar)

def ortalama_hiz(hizlar):
    if len(hizlar) == 0:
        return 0

    toplam = sum(hizlar)
    ortalama = toplam / len(hizlar)

    return ortalama

def maksimum_hiz(zamanlar, hizlar):
    if len(hizlar) == 0:
        return 0, None

    en_yuksek = max(hizlar)
    indeks = hizlar.index(en_yuksek)
    zaman = zamanlar[indeks]

    return en_yuksek, zaman

def durma_suresi(hizlar):
    sayac = 0

    for hiz in hizlar:
        if hiz == 0:
            sayac += 1

    return sayac

def hiz_limiti(hizlar):
    sayac = 0

    for hiz in hizlar:
        if hiz > 30:
            sayac += 1

    return sayac

def mesafe_hesapla(hizlar):
    mesafe = 0

    for hiz in hizlar:
        mesafe += hiz / 3.6

    return mesafe

def sonuc_kaydet(sonuclar):
    with open("sonuc.txt", "w", encoding="utf-8") as dosya:
        dosya.write(sonuclar)

def main():

    zamanlar, hizlar, eksik_sayi = veri_oku()

    if hizlar is None: #dosya bulunmadıysa programı bitirir
        return

    toplam = toplam_olcum(hizlar)
    ortalama = ortalama_hiz(hizlar)
    en_yuksek, zaman = maksimum_hiz(zamanlar, hizlar)
    durma = durma_suresi(hizlar)
    limit_asim = hiz_limiti(hizlar)
    mesafe = mesafe_hesapla(hizlar)

    sonuclar = (
        f"Toplam ölçüm sayısı: {toplam}\n"
        f"Eksik ölçüm sayısı: {eksik_sayi}\n"
        f"Ortalama hız: {ortalama:.2f} km/h\n"
        f"Maksimum hız: {en_yuksek} km/h\n"
        f"Maksimum hıza ulaşılan saniye: {zaman}\n"
        f"Aracın durduğu süre: {durma} saniye\n"
        f"Hız limitini aşan ölçüm sayısı: {limit_asim}\n"
        f"Yaklaşık kat edilen mesafe: {mesafe:.2f} metre\n"
    )

    print("\n--- SÜRÜŞ VERİSİ ANALİZ SONUÇLARI ---")
    print(sonuclar)

    sonuc_kaydet(sonuclar)

    print("Sonuçlar sonuc.txt dosyasına kaydedildi.")


main()
