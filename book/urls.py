from django.urls import path
from . import views

urlpatterns = [
    path('pushkin/', views.pushkin, name='pushkin'),
    path('dostoevsky/', views.dostoevsky, name='dostoevsky'),
    path('tolstoy/', views.tolstoy, name='tolstoy'),
]
