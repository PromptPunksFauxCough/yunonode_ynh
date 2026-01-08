from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('configuration/', views.configuration, name='configuration'),
    path('start/', views.start_node, name='start_node'),
    path('stop/', views.stop_node, name='stop_node'),
    path('restart/', views.restart_node, name='restart_node'),
]
