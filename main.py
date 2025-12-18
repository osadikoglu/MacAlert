import time
from datetime import datetime
from plyer import notification

print("--- MacAlert: Stoacı Mod Başlatıldı ---")
print("Program arka planda çalışıyor. Durdurmak için Stop (Kırmızı Kare) butonuna basabilirsin.")


def bildirim_gonder(saat_bilgisi):
    try:
        notification.notify(
            title=f"Saat {saat_bilgisi} Oldu",
            message="Ömründen bir saat daha geçti. Hakkını verdin mi?",
            app_name="MacAlert",
            timeout=10  # Bildirim 10 saniye ekranda kalsın
        )
    except Exception as e:
        print(f"Hata oluştu: {e}")


# --- Sonsuz Döngü ---
while True:
    simdi = datetime.now()

    # Matematik: Bir sonraki saate kaç saniye kaldı?
    dakika = simdi.minute
    saniye = simdi.second
    beklenecek_saniye = (60 - dakika) * 60 - saniye

    # Eğer kod tam saniyesinde çalıştırılırsa hata vermesin diye güvenlik:
    if beklenecek_saniye <= 0:
        beklenecek_saniye = 1

    dakika_cinsinden = int(beklenecek_saniye / 60)
    print(f">> Bir sonraki saat başı için {dakika_cinsinden} dakika bekleniyor...")

    # --- TEST ETMEK İÇİN İPUCU ---
    # Eğer 50 dakika beklemek istemiyorsan, aşağıdaki satırın başındaki
    # diyez (#) işaretini kaldırıp kodu çalıştır.
    #time.sleep(5) # Test için: Sadece 5 saniye bekle

    # Gerçek Mod:
    time.sleep(beklenecek_saniye)

    # --- Saat Geldi ---
    guncel_saat = datetime.now().strftime("%H:%M")
    bildirim_gonder(guncel_saat)
    print(f"Bildirim gönderildi: {guncel_saat}")

    # Döngü hemen tekrar tetiklenmesin diye ufak mola
    time.sleep(2)