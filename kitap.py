"""
Kitap Takip Uygulamasi

Amaç:
Okunan veya okunacak kitaplari eklemek, listelemek,
durumlarini guncellemek ve silmek.

Kitap bilgileri kitaplar.json dosyasinda saklanir.
Program kapatildiginda veriler kaybolmaz.

Calistirma:
python kitap.py

Ozellikler:
1. Kitaplari Listele
2. Yeni Kitap Ekle
3. Okundu/Okunmadi Isaretle
4. Kitap Sil
5. Cikis
"""

import json

DOSYA_ADI = "kitaplar.json"


def kitaplari_yukle():
    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            kitaplar = json.load(dosya)
            return kitaplar
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def kitaplari_kaydet(kitaplar):
    with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
        json.dump(kitaplar, dosya, ensure_ascii=False, indent=4)


def kitaplari_listele(kitaplar):
    if len(kitaplar) == 0:
        print("Henüz kayıtlı kitap yok.")
    else:
        print("\n--- KİTAP LİSTESİ ---")
        for sira, kitap in enumerate(kitaplar, start=1):
            print(f"{sira}. {kitap['baslik']} - {kitap['yazar']} [{kitap['durum']}]")


def kitap_ekle(kitaplar):
    baslik = input("Kitap başlığı: ").strip()
    yazar = input("Yazar: ").strip()

    if baslik == "" or yazar == "":
        print("Başlık veya yazar boş olamaz!")
        return

    kitap = {
        "baslik": baslik,
        "yazar": yazar,
        "durum": "okunmadı"
    }

    kitaplar.append(kitap)
    kitaplari_kaydet(kitaplar)

    print(f"'{baslik}' eklendi.")


def durum_degistir(kitaplar):
    if len(kitaplar) == 0:
        print("Durumu değiştirilecek kitap yok.")
        return

    kitaplari_listele(kitaplar)

    try:
        no = int(input("Durumunu değiştirmek istediğiniz kitabın numarası: "))

        if no < 1 or no > len(kitaplar):
            print("Geçersiz kitap numarası!")
            return

        secilen_kitap = kitaplar[no - 1]

        if secilen_kitap["durum"] == "okundu":
            secilen_kitap["durum"] = "okunmadı"
        else:
            secilen_kitap["durum"] = "okundu"

        kitaplari_kaydet(kitaplar)

        print(f"'{secilen_kitap['baslik']}' durumu değiştirildi.")

    except ValueError:
        print("Lütfen sayı girin!")


def kitap_sil(kitaplar):
    if len(kitaplar) == 0:
        print("Silinecek kitap yok.")
        return

    kitaplari_listele(kitaplar)

    try:
        no = int(input("Silmek istediğiniz kitabın numarası: "))

        if no < 1 or no > len(kitaplar):
            print("Geçersiz kitap numarası!")
            return

        silinen_kitap = kitaplar.pop(no - 1)
        kitaplari_kaydet(kitaplar)

        print(f"'{silinen_kitap['baslik']}' silindi.")

    except ValueError:
        print("Lütfen sayı girin!")


def menu_goster():
    print("\n--- KİTAP TAKİP UYGULAMASI ---")
    print("1. Kitapları Listele")
    print("2. Yeni Kitap Ekle")
    print("3. Okundu/Okunmadı İşaretle")
    print("4. Kitap Sil")
    print("5. Çıkış")


def main():
    kitaplar = kitaplari_yukle()

    print("Kitap Takip Uygulamasına Hoş Geldiniz!")

    while True:
        menu_goster()

        secim = input("Seçiminiz (1-5): ")

        if secim == "1":
            kitaplari_listele(kitaplar)
        elif secim == "2":
            kitap_ekle(kitaplar)
        elif secim == "3":
            durum_degistir(kitaplar)
        elif secim == "4":
            kitap_sil(kitaplar)
        elif secim == "5":
            print("Programdan çıkılıyor...")
            break
        else:
            print("Geçersiz seçim! Lütfen 1-5 arası bir değer girin.")


if __name__ == "__main__":
    main()