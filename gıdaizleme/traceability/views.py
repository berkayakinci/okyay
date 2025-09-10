from django.shortcuts import render, get_object_or_404
from .models import Urun

def anasayfa(request):
    urunler = Urun.objects.all()
    return render(request, 'anasayfa.html', {'urunler': urunler})

def urun_detayi(request, urun_id):
    urun = get_object_or_404(Urun, id=urun_id)
    return render(request, 'urun_detayi.html', {'urun': urun})

def hakkimizda(request):
    return render(request, 'hakkimizda.html')

def iletisim(request):
    return render(request, 'iletisim.html')
