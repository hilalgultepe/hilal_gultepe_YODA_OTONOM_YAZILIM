import random

print("10 tahmin hakkınız var.")

while True:

    rastgele_sayi = random.randint(1, 100) # 1 ile 100 arasından (ikisi de dahil) rastgele sayı seçer.
    deneme = 0

    while deneme < 10: # deneme sayısı 10 olana kadar çalışır.
                try: # girilen tahminin type'na bakar.
                    tahmin = int(input("Tahmin giriniz: "))
                except ValueError:
                    print("Tam sayı giriniz.")
                    continue
                
                deneme += 1

                if tahmin == rastgele_sayi:
                    print(f"{int(deneme)}. denemede bildiniz.")
                    break
                elif tahmin < rastgele_sayi:
                    print("Daha büyük bir tahmin yapın.")
                else:
                    print("Daha küçük bir tahmin yapın.")
    else:
        print(f"Doğru sayı: {rastgele_sayi}.")

    
    secim = input("Tekrar oynamak ister misiniz? (E/H): ")
    if secim == "H":
         break
                   