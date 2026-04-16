from django.urls import path
from . import views

urlpatterns = [
    path('apply/', views.apply_credit),
    path('applications/', views.get_applications),
]