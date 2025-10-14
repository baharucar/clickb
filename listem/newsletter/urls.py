from django.urls import path
from . import views

urlpatterns = [
    path('', views.subscribe, name='signup'), 
    path('signup/', views.subscribe, name='signup'),
    path('thank-you/', views.thank_you, name='thank_you'),  # teşekkür sayfası için
]
