from django.contrib import admin
from django.urls import path, include  # include'u ekledik

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('newsletter.urls')),  # newsletter app'in urls.py dosyasını dahil ettik
]
