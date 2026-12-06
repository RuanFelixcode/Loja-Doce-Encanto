from django.urls import path
from . import views

urlpatterns = [
    path('adicionar/<int:id_produto>/', views.adicionar_carrinho, name='adicionar_carrinho'),

    path('eliminar/<int:produto_id>/', views.eliminar_produto, name='eliminar_produto'),

    path('diminuir/<int:id_produto>/', views.diminuir_quantidade, name='diminuir_quantidade'),

    path('limpar/', views.limpar_carro, name='limpar_carro'),

    path('carrinho/', views.ver_carrinho, name='ver_carrinho'),

    path('aumentar/<int:id_produto>/', views.aumentar_quantidade, name='aumentar_quantidade'),

    path('encomendas/', views.encomendas, name='encomendas'),

    path('finalizar/', views.finalizar_pedido, name='finalizar_pedido'),
]