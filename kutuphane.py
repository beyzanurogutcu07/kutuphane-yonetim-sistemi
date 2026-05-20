from abc import ABC, abstractmethod


class Kaynak(ABC):
    def __init__(self, baslik, kayitNo):
        self._baslik = baslik
        self._kayitNo = kayitNo

    @property
    def baslik(self):
        return self._baslik

    @baslik.setter
    def baslik(self, yeni_baslik):
        self._baslik = yeni_baslik

    @property
    def kayitNo(self):
        return self._kayitNo

    @kayitNo.setter
    def kayitNo(self, yeni_kayitNo):
        self._kayitNo = yeni_kayitNo


class Kitap(Kaynak):
    def __init__(self, baslik, kayitNo, yazar, sayfa_sayisi):
        super().__init__(baslik, kayitNo)
        self._yazar = yazar
        self._sayfa_sayisi = sayfa_sayisi

    @property
    def yazar(self):
        return self._yazar

    @yazar.setter
    def yazar(self, yeni_yazar):
        self._yazar = yeni_yazar

    @property
    def sayfa_sayisi(self):
        return self._sayfa_sayisi

    @sayfa_sayisi.setter
    def sayfa_sayisi(self, yeni_sayfa):
        self._sayfa_sayisi = yeni_sayfa

    def __str__(self):
        return f"Kitap | Başlık: {self.baslik} | Kayıt No: {self.kayitNo} | Yazar: {self.yazar} | Sayfa: {self.sayfa_sayisi}"


class Dergi(Kaynak):
    def __init__(self, baslik, kayitNo, yayin_donemi, sayi_no):
        super().__init__(baslik, kayitNo)
        self._yayin_donemi = yayin_donemi
        self._sayi_no = sayi_no

    @property
    def yayin_donemi(self):
        return self._yayin_donemi

    @yayin_donemi.setter
    def yayin_donemi(self, yeni_donem):
        self._yayin_donemi = yeni_donem

    @property
    def sayi_no(self):
        return self._sayi_no

    @sayi_no.setter
    def sayi_no(self, yeni_sayi):
        self._sayi_no = yeni_sayi

    def __str__(self):
        return f"Dergi | Başlık: {self.baslik} | Kayıt No: {self.kayitNo} | Yayın Dönemi: {self.yayin_donemi} | Sayı No: {self.sayi_no}"
    



class Islem(ABC):

    @abstractmethod
    def ekle(self):
        pass

    @abstractmethod
    def sil(self):
        pass

    @abstractmethod
    def guncelle(self):
        pass

    @abstractmethod
    def listele(self):
        pass


class KitapIslem(Islem):
    def __init__(self):
        self.kitaplar = []

    def ekle(self):
        baslik = input("Kitap başlığı: ")
        kayitNo = input("Kayıt numarası: ")

        for kitap in self.kitaplar:
            if kitap.kayitNo == kayitNo:
                print("Bu kayıt numarası zaten mevcut!")
                return

        yazar = input("Yazar: ")
        sayfa = int(input("Sayfa sayısı: "))

        yeni_kitap = Kitap(baslik, kayitNo, yazar, sayfa)
        self.kitaplar.append(yeni_kitap)

        print("Kitap başarıyla eklendi.")
        print("Toplam Kitap Sayısı:", len(self.kitaplar))

    def sil(self):
        kayitNo = input("Silinecek kitap kayıt numarası: ")

        for kitap in self.kitaplar:
            if kitap.kayitNo == kayitNo:
                self.kitaplar.remove(kitap)
                print("Kitap silindi.")
                return

        print("Kitap bulunamadı.")

    def guncelle(self):
        kayitNo = input("Güncellenecek kitap kayıt numarası: ")

        for kitap in self.kitaplar:
            if kitap.kayitNo == kayitNo:
                kitap.baslik = input("Yeni başlık: ")
                kitap.yazar = input("Yeni yazar: ")
                kitap.sayfa_sayisi = int(input("Yeni sayfa sayısı: "))
                print("Kitap güncellendi.")
                return

        print("Kitap bulunamadı.")

    def listele(self):
        if not self.kitaplar:
            print("Kayıt bulunamadı.")
            return

        print("\n--- KİTAPLAR ---")
        for kitap in self.kitaplar:
            print(kitap)







class DergiIslem(Islem):
    def __init__(self):
        self.dergiler = []

    def ekle(self):
        baslik = input("Dergi başlığı: ")
        kayitNo = input("Kayıt numarası: ")

        for dergi in self.dergiler:
            if dergi.kayitNo == kayitNo:
                print("Bu kayıt numarası zaten mevcut!")
                return

        yayin_donemi = input("Yayın dönemi: ")
        sayi_no = input("Sayı no: ")

        yeni_dergi = Dergi(baslik, kayitNo, yayin_donemi, sayi_no)
        self.dergiler.append(yeni_dergi)

        print("Dergi başarıyla eklendi.")
        print("Toplam Dergi Sayısı:", len(self.dergiler))

    def sil(self):
        kayitNo = input("Silinecek dergi kayıt numarası: ")

        for dergi in self.dergiler:
            if dergi.kayitNo == kayitNo:
                self.dergiler.remove(dergi)
                print("Dergi silindi.")
                return

        print("Dergi bulunamadı.")

    def guncelle(self):
        kayitNo = input("Güncellenecek dergi kayıt numarası: ")

        for dergi in self.dergiler:
            if dergi.kayitNo == kayitNo:
                dergi.baslik = input("Yeni başlık: ")
                dergi.yayin_donemi = input("Yeni yayın dönemi: ")
                dergi.sayi_no = input("Yeni sayı no: ")
                print("Dergi güncellendi.")
                return

        print("Dergi bulunamadı.")


    def listele(self):
        if not self.dergiler:
            print("Kayıt bulunamadı.")
            return

        print("\n--- DERGİLER ---")
        for dergi in self.dergiler:
            print(dergi)


class Menu:
    @staticmethod
    def goster():
        print("\n===== KÜTÜPHANE YÖNETİM SİSTEMİ =====")
        print("1. Kitap Ekle")
        print("2. Kitap Sil")
        print("3. Kitap Güncelle")
        print("4. Kitapları Listele")
        print("5. Dergi Ekle")
        print("6. Dergi Sil")
        print("7. Dergi Güncelle")
        print("8. Dergileri Listele")
        print("9. Çıkış")


kitap_islem = KitapIslem()
dergi_islem = DergiIslem()

while True:
    Menu.goster()
    secim = input("Seçiminiz (1-9): ")

    if secim == "1":
        kitap_islem.ekle()

    elif secim == "2":
        kitap_islem.sil()

    elif secim == "3":
        kitap_islem.guncelle()

    elif secim == "4":
        kitap_islem.listele()

    elif secim == "5":
        dergi_islem.ekle()

    elif secim == "6":
        dergi_islem.sil()

    elif secim == "7":
        dergi_islem.guncelle()

    elif secim == "8":
        dergi_islem.listele()

    elif secim == "9":
        print("Program kapatılıyor...")
        break

    else:
        print("Geçersiz seçim!")