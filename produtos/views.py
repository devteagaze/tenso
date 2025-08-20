from django.shortcuts import render, get_object_or_404, redirect
from .models import Produto

def lista_produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'produtos/lista_produtos.html', {'produtos': produtos})

def detalhe_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    return render(request, 'produtos/detalhe_produto.html', {'produto': produto})

def carrinho(request):
    carrinho = request.session.get('carrinho', {})
    produtos_carrinho = []
    total = 0

    for produto_id, quantidade in carrinho.items():
        produto = get_object_or_404(Produto, id=produto_id)
        subtotal = produto.preco * quantidade
        produtos_carrinho.append({
            'produto': produto,
            'quantidade': quantidade,
            'subtotal': subtotal
        })
        total += subtotal

    return render(request, 'produtos/carrinho.html', {
        'carrinho': {
            'produtos': produtos_carrinho,
            'total': total
        }
    })

def adicionar_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    quantidade = int(request.POST.get('quantidade', 1))
    carrinho = request.session.get('carrinho', {})

    if str(produto_id) in carrinho:
        carrinho[str(produto_id)] += quantidade
    else:
        carrinho[str(produto_id)] = quantidade

    request.session['carrinho'] = carrinho
    return redirect('carrinho')

def remover_carrinho(request, produto_id):
    carrinho = request.session.get('carrinho', {})
    carrinho.pop(str(produto_id), None)
    request.session['carrinho'] = carrinho
    return redirect('carrinho')

def atualizar_carrinho(request, produto_id):
    carrinho = request.session.get('carrinho', {})
    quantidade = int(request.POST.get('quantidade', 1))
    if quantidade > 0:
        carrinho[str(produto_id)] = quantidade
    else:
        carrinho.pop(str(produto_id), None)
    request.session['carrinho'] = carrinho
    return redirect('carrinho')
