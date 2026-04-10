from django.urls import path
from . import views

urlpatterns = [
    path('', views.clock_in_out, name='dashboard'), # 'dashboard/' ko '' kar dein
    path('apply-leave/', views.apply_leave, name='apply_leave'),
]
