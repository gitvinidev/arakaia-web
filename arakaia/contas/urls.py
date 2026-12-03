from django.urls import path

from . import views

# endereços de /contas/
urlpatterns = [
    path('registrar/', views.registrar, name='registrar'),
    path('login/', views.login_usuario, name='login'),
    path('logout/', views.logout_usuario, name='logout'),
    path('organizador/', views.virar_organizador, name='virar_organizador'),
]
