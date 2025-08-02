from rest_framework import generics
from .models import Kitap
from .serializers import KitapSerializer

class KitapListCreateAPIView(generics.ListCreateAPIView):
    queryset = Kitap.objects.all()
    serializer_class = KitapSerializer

class KitapDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Kitap.objects.all()
    serializer_class = KitapSerializer


from django.shortcuts import render

def kitap_listesi(request):
    kitaplar = Kitap.objects.all()
    return render(request, 'kitaplar/kitap_listesi.html', {'kitaplar': kitaplar})
