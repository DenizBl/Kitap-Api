from django.contrib import admin
from django.urls import path
from kitaplar import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Web sayfası için
    path('kitaplar/', views.kitap_listesi, name='kitap_listesi'),

    # API için
    path('api/kitaplar/', views.KitapListCreateAPIView.as_view(), name='api_kitap_list_create'),
    path('api/kitaplar/<int:pk>/', views.KitapDetailAPIView.as_view(), name='api_kitap_detail'),
]
