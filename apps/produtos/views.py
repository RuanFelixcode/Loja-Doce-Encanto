from django.shortcuts import render,get_object_or_404
from .models import Produto

def home(request):
    produtos = Produto.objects.filter(
    disponivel=True
)[:6]

    return render(request, 'home.html', {
        'produtos': produtos
    })

def lista_produtos(request):
    produtos = Produto.objects.filter(disponivel=True)

    return render(request, 'produtos/lista_produtos.html', {
        'produtos': produtos
    })

def detalhe_produto(request, id_produto):
    produto = get_object_or_404(
        Produto,
        id=id_produto,
        disponivel=True
    )

    return render(
        request,
        'produtos/detalhes_produto.html',
        {'produto': produto}
    )
