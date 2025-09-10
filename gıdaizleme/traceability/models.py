import qrcode
from io import BytesIO
from django.core.files import File
from django.db import models
from django.conf import settings
import os

class Urun(models.Model):
    ad = models.CharField("Ürün Adı", max_length=100)
    parti_numarasi = models.CharField("Parti Numarası", max_length=50)
    uretim_tarihi = models.DateField("Üretim Tarihi")
    uretim_hatti = models.CharField("Üretim Hattı", max_length=50)
    icerikler = models.TextField("İçindekiler")
    mensei = models.CharField("Menşei", max_length=100)
    sertifika = models.FileField("Sertifika Dosyası", upload_to='sertifikalar/', blank=True, null=True)
    
    uretim_asamalari = models.TextField("Üretim Aşamaları", blank=True, null=True)
    tanitim_videosu_url = models.URLField("Tanıtım Videosu URL", blank=True, null=True)

    qr_kodu = models.ImageField("QR Kodu", upload_to='qr_kodlari/', blank=True)

    def __str__(self):
        return f"{self.ad} - {self.parti_numarasi}"

    def save(self, *args, **kwargs):
        # Önce kaydet (ID alabilmek için)
        super().save(*args, **kwargs)

        # Eğer QR kodu yoksa oluştur
        if not self.qr_kodu:
            qr_url = f"http://127.0.0.1:8000/urun/{self.id}/"  # Yayın alırken domain ile değiştir
            qr = qrcode.make(qr_url)
            stream = BytesIO()
            qr.save(stream, 'PNG')
            self.qr_kodu.save(f"qr_{self.id}.png", File(stream), save=False)
            super().save(*args, **kwargs)
