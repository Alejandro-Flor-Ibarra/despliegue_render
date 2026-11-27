from django.urls import path
from . import views, api_views

urlpatterns = [
    path('', views.index, name='index'),
    path('guardar/', views.guardar, name='guardar'),
    path('api/resultados/', api_views.resultados_api, name='api_resultados'),
]