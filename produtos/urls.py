from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_produtos, name='lista_produtos'),
    path('<int:produto_id>/', views.detalhe_produto, name='detalhe_produto'),
    path('<int:produto_id>/adicionar/', views.adicionar_carrinho, name='adicionar_carrinho'),
    path('<int:produto_id>/remover/', views.remover_carrinho, name='remover_carrinho'),
    path('<int:produto_id>/atualizar/', views.atualizar_carrinho, name='atualizar_carrinho'),
    path('carrinho/', views.carrinho, name='carrinho'),
]
