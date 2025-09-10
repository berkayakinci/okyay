from django.contrib import admin
from .models import Urun

@admin.register(Urun)
class UrunAdmin(admin.ModelAdmin):
    list_display = ("ad", "parti_numarasi", "uretim_tarihi", "uretim_hatti")
    readonly_fields = ("qr_kodu",)
