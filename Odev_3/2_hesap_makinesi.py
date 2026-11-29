

def top(a, b):
    return a + b
    
def cik(a, b):
    return a - b
    
def car(a, b):
    return a * b

def bol(a, b):
    if b == 0:
        try:
            b = int(input("0'dan başka bir sayı giriniz:"))
        except ZeroDivisionError:
            print("0'la bölme işlemi yapılmaz.")
    return a / b


gecmis = [] #geçmiş listesi

def gecmisi_goster():
    if not gecmis:
        print("Henüz geçmiş yok.")
        return

    print("---Geçmiş---")
    for i, kayit in enumerate(gecmis, start=1): #enumerate hem index hem value verir
        print(f"{i}. {kayit['a']:.2f} {kayit['op']} {kayit['b']:.2f} = {kayit['sonuc']:.2f}")



while True:

    print("HESAP MAKİNESİ")
    print("1 - işlem")
    print("2 - geçmiş")
    print("3 - çıkış")

    secim = input("Seçim yapın: ")

    if secim == "1":
            try: #girilen değer sayı mı diye bakar.
                a = float(input("İlk sayı: "))
                b = float(input("İkinci sayı: "))
            except ValueError:
                    float(input("Sayı giriniz:"))
                    continue
            
            z = input("İşlem giriniz (toplama/çıkarma/çarpma/bölme): ")

            try:
                if z == "toplama":
                    op = "+"
                    sonuc = top(a, b)
                    gecmis.append({"a": a, "op": op, "b": b, "sonuc": sonuc}) #sonucu geçmiş listesine kaydeder.
                    print(sonuc)
                elif z == "çıkarma":
                    op = "-"
                    sonuc = cik(a, b)
                    gecmis.append({"a": a, "op": op, "b": b, "sonuc": sonuc})
                    print(sonuc)
                elif z == "çarpma":
                    op = "*"
                    sonuc = car(a, b)
                    gecmis.append({"a": a, "op": op, "b": b, "sonuc": sonuc})
                    print(sonuc)
                elif z == "bölme":
                    op = "/"
                    sonuc = bol(a, b)
                    gecmis.append({"a": a, "op": op, "b": b, "sonuc": sonuc})
                    print(sonuc)
                else:
                    print("Geçersiz işlem.")
                    continue
            except ZeroDivisionError:
                print("Sıfıra bölme yapılamaz.")
                continue
                
    elif secim == "3":
        print("Çıkış.")
        break
    elif secim == "2":
         gecmisi_goster()
    else:
         print("Geçerli seçim yapın.")
