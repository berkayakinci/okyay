import os
import django
import datetime

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "izleme.settings")
django.setup()

from traceability.models import Urun

URUN_LISTESI = [
    {"ad": "Antep Fıstıklı Cezerye 500 Gr",    "parti_numarasi": "CEZ20250730", "uretim_tarihi": "2025-07-30", "uretim_hatti": "Hat 3", "icerikler": "Havuç, şeker, fıstık", "mensei": "Tarsus", "sertifika": "Helal"},
    {"ad": "200 Gr Fıstıklı Paket Helva",     "parti_numarasi": "HLV20250731", "uretim_tarihi": "2025-07-30", "uretim_hatti": "Hat 3", "icerikler": "Tahin, şeker, fıstık", "mensei": "Tarsus", "sertifika": "Helal"},
    {"ad": "200 Gr Kakaolu Paket Helva",      "parti_numarasi": "HLV20250732", "uretim_tarihi": "2025-07-30", "uretim_hatti": "Hat 2", "icerikler": "Tahin, şeker, kakao", "mensei": "Tarsus", "sertifika": "Helal"},
    {"ad": "200 Gr Vanilyalı Paket Helva",    "parti_numarasi": "HLV20250733", "uretim_tarihi": "2025-07-30", "uretim_hatti": "Hat 2", "icerikler": "Tahin, şeker, vanilya", "mensei": "Tarsus", "sertifika": "Helal"},
    {"ad": "Kavanoz Bal 2000 Gr",             "parti_numarasi": "BAL20250730A", "uretim_tarihi": "2025-07-30", "uretim_hatti": "Hat 4", "icerikler": "Doğal çiçek balı", "mensei": "Tarsus", "sertifika": "Organik"},
    {"ad": "Kavanoz Bal 750 Gr",              "parti_numarasi": "BAL20250730B", "uretim_tarihi": "2025-07-30", "uretim_hatti": "Hat 4", "icerikler": "Doğal çiçek balı", "mensei": "Tarsus", "sertifika": "Organik"},
    # ... isteğe göre daha çok ürün ekleyebilirsin ...
]

def run():
    print("Önce mevcut ürünleri siliyoruz...")
    Urun.objects.all().delete()

    for data in URUN_LISTESI:
        urun = Urun(
            ad = data["ad"],
            parti_numarasi = data["parti_numarasi"],
            uretim_tarihi = datetime.datetime.strptime(data["uretim_tarihi"], "%Y-%m-%d").date(),
            uretim_hatti = data["uretim_hatti"],
            icerikler = data["icerikler"],
            mensei = data["mensei"],
            sertifika = data["sertifika"]
        )
        urun.save()
        print(f"   ✔ Ekledi: {urun.ad}")

if __name__ == "__main__":
    run()
