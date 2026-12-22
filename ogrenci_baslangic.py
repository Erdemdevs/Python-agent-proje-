sepet = []
sepet_fiyat = 0

ana_yemekler = {
    "1": ["Cağ Kebab", 140],
    "2": ["Lahmacun", 100],
    "3": ["Adana Kebab", 180],
    "4": ["Kuşbaşı Pide", 150],
    "5": ["Döner", 160],
    "6": ["İskender", 200]
}

icecekler = {
    "1": ["Kola", 45],
    "2": ["Fanta", 40],
    "3": ["Ayran", 40],
    "4": ["Şalgam", 40]
}

tatlilar = {
    "1": ["Künefe", 120],
    "2": ["Baklava", 100],
    "3": ["Katmer", 110],
    "4": ["Sütlaç", 70]
}

while True:
    print("\n" + "=" * 35)
    print("     RESTORAN SİPARİŞ SİSTEMİ")
    print("=" * 35)
    print("1 - Menüyü Gör")
    print("2 - Siparişe Ürün Ekle")
    print("3 - Sepeti ve Hesabı Gör")
    print("4 - Sepetten Ürün Çıkar")
    print("5 - Siparişi Tamamla ve Çık")
    print("-" * 35)

    müsteri_secimi = input("Yapmak istediğiniz işlemi seçiniz (1-5): ")

    if müsteri_secimi == "1":
        print("\n--- KATEGORİ SEÇİMİ ---")
        print("1 - Ana Yemekler")
        print("2 - Tatlılar")
        print("3 - İçecekler")
        yemek_bakma = input("Görmek istediğiniz kategoriyi seçiniz: ")

        if yemek_bakma == "1":
            print("\n*** ANA YEMEKLER ***")
            for ana in ana_yemekler:
                print(ana, "-", ana_yemekler[ana][0], "=", ana_yemekler[ana][1], "TL")

        elif yemek_bakma == "2":
            print("\n*** TATLILAR ***")
            for tat in tatlilar:
                print(tat, "-", tatlilar[tat][0], "=", tatlilar[tat][1], "TL")

        elif yemek_bakma == "3":
            print("\n*** İÇECEKLER ***")
            for ic in icecekler:
                print(ic, "-", icecekler[ic][0], "=", icecekler[ic][1], "TL")
        else:
            print("\n Geçersiz kategori seçimi yaptınız.")

    elif müsteri_secimi == "2":
        print("\n--- SİPARİŞ EKLEME ---")
        print("1 - Ana Yemekler")
        print("2 - Tatlılar")
        print("3 - İçecekler")
        yemek_secimi = input("Kategori seçimi yapınız: ")

        if yemek_secimi == "1":
            print("\n*** ANA YEMEKLER ***")
            for ana in ana_yemekler:
                print(ana, "-", ana_yemekler[ana][0], "=", ana_yemekler[ana][1], "TL")
            yemek_secimi = input("Yemek kodunu giriniz: ")
            if yemek_secimi in ana_yemekler:
                sepet.append(ana_yemekler[yemek_secimi])
                sepet_fiyat += ana_yemekler[yemek_secimi][1]
                print("->", ana_yemekler[yemek_secimi][0], "sepete eklendi!")
            else:
                print("\n Geçersiz yemek kodu girdiniz!")

        elif yemek_secimi == "2":
            print("\n*** TATLILAR ***")
            for tat in tatlilar:
                print(tat, "-", tatlilar[tat][0], "=", tatlilar[tat][1], "TL")
            yemek_secimi = input("Tatlı kodunu giriniz: ")
            if yemek_secimi in tatlilar:
                sepet.append(tatlilar[yemek_secimi])
                sepet_fiyat += tatlilar[yemek_secimi][1]
                print("->", tatlilar[yemek_secimi][0], "sepete eklendi!")
            else:
                print("\n Geçersiz tatlı kodu girdiniz!")

        elif yemek_secimi == "3":
            print("\n*** İÇECEKLER ***")
            for ic in icecekler:
                print(ic, "-", icecekler[ic][0], "=", icecekler[ic][1], "TL")
            yemek_secimi = input("İçecek kodunu giriniz: ")
            if yemek_secimi in icecekler:
                sepet.append(icecekler[yemek_secimi])
                sepet_fiyat += icecekler[yemek_secimi][1]
                print("->", icecekler[yemek_secimi][0], "sepete eklendi!")
            else:
                print("\n Geçersiz içecek kodu girdiniz!")

        else:
            print("\nGeçersiz kategori seçimi yaptınız.")

    elif müsteri_secimi == "3":
        print("\n--- SEPETİNİZ VE HESAP ---")
        if len(sepet) == 0:
            print("Sepetiniz şu an boş.")
        else:
            for i in sepet:
                print("•", i[0], "-", i[1], "TL")
            print("-" * 25)
            print("Toplam Tutar:", sepet_fiyat, "TL")

    elif müsteri_secimi == "4":
        print("\n--- ÜRÜN ÇIKARMA ---")
        if len(sepet) == 0:
            print("Sepetinizde çıkarılacak ürün yok.")
        else:
            sira = 1
            for urun in sepet:
                print(sira, "-", urun[0], "=", urun[1], "TL")
                sira = sira + 1

            secim = int(input("Çıkarmak istediğiniz ürünün numarasını giriniz: "))
            if secim >= 1 and secim <= len(sepet):
                cikarilan = sepet.pop(secim - 1)
                sepet_fiyat -= cikarilan[1]
                print("->", cikarilan[0], "sepetten çıkarıldı.")
            else:
                print("\n Geçersiz ürün numarası girdiniz.")

    elif müsteri_secimi == "5":
        print("\n" + "=" * 35)
        print("          SİPARİŞ ÖZETİ")
        print("=" * 35)
        for i in sepet:
            print("-", i[0], "-", i[1], "TL")
        print("Ödenecek Toplam Tutar:", sepet_fiyat, "TL")
        print("-" * 35)
        print("Siparişiniz mutfağa gönderilmiştir.")
        print("Bizi tercih ettiğiniz için teşekkürler, iyi günler dileriz!")
        break

    else:
        print("\nLütfen 1 ile 5 arasında geçerli bir seçim yapınız.")