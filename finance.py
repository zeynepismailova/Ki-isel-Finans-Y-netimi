import json

class FinansYonetici:
    def __init__(self):
        self.dosya_adi = "veriler.json"
        self.veriler = self.verileri_yukle()

    def verileri_yukle(self):
        try:
            with open(self.dosya_adi, "r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"gelirler": [], "giderler": [], "butce": 0}

    def verileri_kaydet(self):
        with open(self.dosya_adi, "w", encoding="utf-8") as f:
            json.dump(self.veriler, f, indent=4)

    def gelir_ekle(self, miktar, aciklama):
        self.veriler["gelirler"].append({"miktar": miktar, "aciklama": aciklama})
        self.veriler["butce"] += miktar
        self.verileri_kaydet()
        print(f"✅ {miktar} TL gelir eklendi.")

    def gider_ekle(self, miktar, aciklama):
        if miktar > self.veriler["butce"]:
            print("⚠️ Uyarı: Yetersiz bakiye! Yine de eklendi.")
        self.veriler["giderler"].append({"miktar": miktar, "aciklama": aciklama})
        self.veriler["butce"] -= miktar
        self.verileri_kaydet()
        print(f"❌ {miktar} TL gider kaydedildi.")

    def rapor_goster(self):
        print("\n--- FİNANSAL RAPOR ---")
        print(f"Mevcut Bakiye: {self.veriler['butce']} TL")
        print(f"Toplam Kayıt Sayısı: {len(self.veriler['gelirler']) + len(self.veriler['giderler'])}")
        print("----------------------\n")

def menu():
    app = FinansYonetici()
    
    while True:
        print("1. Gelir Ekle")
        print("2. Gider Ekle")
        print("3. Durum Raporu")
        print("4. Çıkış")
        
        secim = input("Seçiminiz: ")
        
        if secim == "1":
            mikt = float(input("Miktar: "))
            acik = input("Açıklama: ")
            app.gelir_ekle(mikt, acik)
        elif secim == "2":
            mikt = float(input("Miktar: "))
            acik = input("Açıklama: ")
            app.gider_ekle(mikt, acik)
        elif secim == "3":
            app.rapor_goster()
        elif secim == "4":
            print("Veriler kaydedildi. Görüşürüz!")
            break
        else:
            print("Geçersiz seçim!")

if __name__ == "__main__":
    menu()
