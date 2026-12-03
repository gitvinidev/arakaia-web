from django.urls import path

from . import views

# endereços de /pedidos/
urlpatterns = [
    path('finalizar/', views.finalizar_compra, name='finalizar_compra'),
    path('confirmar/', views.confirmar_pagamento, name='confirmar_pagamento'),
    path('confirmacao/<int:pedido_id>/', views.confirmacao, name='confirmacao'),
    path('meus-ingressos/', views.meus_ingressos, name='meus_ingressos'),
]
