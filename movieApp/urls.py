from django.urls import path
from movieApp import views

urlpatterns = [
    path('', views.index),
    path('listMovies/', views.listMovies),
    path('addMovie/', views.addMovie)
]
