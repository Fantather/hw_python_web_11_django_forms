from django.urls import path
from core import views

urlpatterns = [
    path('', views.index, name='index'),
    path('manage/', views.manage_film, name='manage_film'),
    path('details/<int:film_id>/', views.film_details, name='film_details'),
]
