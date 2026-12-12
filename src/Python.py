durum = 0  # başlangıçta tüm özellikler kapalıdır


cihazlar = ["Guc", "Wi-Fi", "Bluetooth", "Kamera", "Mikrofon", "GPS", "Ekran", "Hoparlor"] # cihazların ismi liste halindedir


def menu_goster(): # menüyü gösterir
    print("\n1- Durumlari Gor")
    print("2- Bir Ozelligi Ac")
    print("3- Bir Ozelligi Kapat")
    print("4- Bir Ozelligi Tersine Cevir")
    print("5- Cikis")


def durum_goster(durum): # cihazların durumunu gösterir
    print("\nCihazlarin durumu:")

    for i in range(8):  # 8 cihazı kontrol eder
        if durum & (1 << i):  # Bit 1 ise cihaz açıktır
            print(cihazlar[i], ": Acik")
        else:
            print(cihazlar[i], ": Kapali")

    print("8 Bit Durum:", format(durum, "08b"))


def ozellik_ac(durum):# seçilen özelliği açar
    ozellik = int(input("Acilacak ozellik (0-7): "))

    if ozellik >= 0 and ozellik <= 7:
        maske = 1 << ozellik  # Seçilen biti belirler
        durum = durum | maske  # Biti 1 yapar
        print("Ozellik acildi.")
        print("8 Bit Durum:", format(durum, "08b"))
    else:
        print("Hatali secim!")

    return durum


def ozellik_kapat(durum):# seçilen özelliği kapatır
    ozellik = int(input("Kapatilacak ozellik (0-7): "))

    if ozellik >= 0 and ozellik <= 7:
        maske = 1 << ozellik  # Seçilen biti belirler
        durum = durum & ~maske  # Biti 0 yapar
        print("Ozellik kapatildi.")
        print("8 Bit Durum:", format(durum, "08b"))
    else:
        print("Hatali secim!")

    return durum


def ozellik_degistir(durum): # Seçilen özelliğin durumunu değiştirir
    ozellik = int(input("Tersine cevrilecek ozellik (0-7): "))

    if ozellik >= 0 and ozellik <= 7:
        maske = 1 << ozellik  # Seçilen biti belirler
        durum = durum ^ maske  # Bitin durumunu değiştirir
        print("Ozellik tersine cevrildi.")
        print("8 Bit Durum:", format(durum, "08b"))
    else:
        print("Hatali secim!")

    return durum


# Ana program
while True:
    menu_goster()  # Menüyü ekrana getirir

    secim = int(input("Seciminizi girin: "))

    if secim == 1:
        durum_goster(durum)

    elif secim == 2:
        durum = ozellik_ac(durum)

    elif secim == 3:
        durum = ozellik_kapat(durum)

    elif secim == 4:
        durum = ozellik_degistir(durum)

    elif secim == 5:
        print("Programdan cikiliyor")
        break

    else:
        print("Hatali secim yaptiniz!")
