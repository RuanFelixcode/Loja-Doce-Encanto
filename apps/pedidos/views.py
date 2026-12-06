from django.shortcuts import render,redirect,get_object_or_404
from produtos.models import Produto, Categoria
from django.views.decorators.http import require_POST
from decimal import Decimal
from django.views.decorators.http import require_GET
from .forms import EncomendaForm
from django.views.decorators.http import require_http_methods
from django.http import HttpResponseRedirect
from urllib.parse import quote
from pathlib import Path
from django.core.files.storage import default_storage
import uuid


@require_POST
def adicionar_carrinho(request, id_produto):
    produto = get_object_or_404(
        Produto,
        id=id_produto,
        disponivel=True
    )

    sessao = request.session
    carro = sessao.get('carro')

    if not carro:
        carro = sessao['carro'] = {}

    produto_id = str(produto.id)

    if produto_id not in carro:
        imagem = produto.imagem.url if produto.imagem else ''

        carro[produto_id] = {
            'produto_id': produto.id,
            'nome': produto.nome_produto,
            'preco': str(produto.preco),
            'quantidade': 1,
            'imagem': imagem,
        }
    else:
        carro[produto_id]['quantidade'] += 1

    # Salva e avisa o Django que a sessão mudou
    sessao['carro'] = carro
    sessao.modified = True

    
    return redirect('ver_carrinho')


@require_POST
def aumentar_quantidade(request, id_produto):
    sessao = request.session
    carro = sessao.get('carro', {})

    produto_id = str(id_produto)

    if produto_id in carro:
        carro[produto_id]['quantidade'] += 1

        sessao['carro'] = carro
        sessao.modified = True

    return redirect('ver_carrinho')

@require_POST
def eliminar_produto(request, produto_id):
    sessao = request.session
    carro = sessao.get('carro', {})

    id_produto = str(produto_id)

    if id_produto in carro:
        del carro[id_produto]

        sessao['carro'] = carro
        sessao.modified = True

    return redirect('ver_carrinho')

@require_POST
def diminuir_quantidade(request, id_produto):
    sessao = request.session
    carro = sessao.get('carro', {})

    produto_id = str(id_produto)

    if produto_id in carro:
        carro[produto_id]['quantidade'] -= 1

        if carro[produto_id]['quantidade'] < 1:
            del carro[produto_id]

        sessao['carro'] = carro
        sessao.modified = True

    return redirect('ver_carrinho')

@require_POST
def limpar_carro(request):
    sessao = request.session
    sessao['carro'] = {}
    sessao.modified = True

    return redirect('ver_carrinho')



@require_GET
def ver_carrinho(request):
    carro = request.session.get('carro', {})

    total = Decimal('0.00')

    for item in carro.values():
        subtotal = Decimal(item['preco']) * item['quantidade']
        item['subtotal'] = subtotal
        total += subtotal

    return render(request, 'pedidos/carrinho.html', {
        'carro': carro,
        'total': total,
    })

@require_GET
def finalizar_pedido(request):
    carro = request.session.get('carro', {})

    if not carro:
        return redirect('ver_carrinho')

    total = Decimal('0.00')

    mensagem = "Olá! Gostaria de fazer um pedido:\n\n"

    for item in carro.values():
        preco = Decimal(item['preco'])
        quantidade = item['quantidade']
        subtotal = preco * quantidade

        total += subtotal

        mensagem += (
            f"Produto: {item['nome']}\n"
            f"Quantidade: {quantidade}\n"
            f"Preço unitário: R$ {preco:.2f}\n"
            f"Subtotal: R$ {subtotal:.2f}\n\n"
        )

    mensagem += (
        f"Total do pedido: R$ {total:.2f}\n\n"
        "Gostaria de combinar a entrega e a forma de pagamento."
    )

    numero = ""

    mensagem_codificada = quote(mensagem)

    url_whatsapp = (
        f"https://wa.me/{numero}?text={mensagem_codificada}"
    )

    return HttpResponseRedirect(url_whatsapp)    

@require_http_methods(["GET", "POST"])
def encomendas(request):

    if request.method == 'POST':
        form = EncomendaForm(request.POST, request.FILES)

        if form.is_valid():
            dados = form.cleaned_data
            imagem = dados['imagem_referencia']
            link_imagem = ''

            if imagem:
                extensao = Path(imagem.name).suffix.lower()

                nome_arquivo = f'{uuid.uuid4().hex}{extensao}'

                caminho = f'referencias_encomendas/{nome_arquivo}'

                nome_salvo = default_storage.save(caminho, imagem)

                link_imagem = request.build_absolute_uri(
                    default_storage.url(nome_salvo)
                )
            mensagem = (
                f"Olá! Gostaria de fazer uma encomenda personalizada.\n\n"
                f"Nome: {dados['nome']}\n"
                f"WhatsApp: {dados['telefone']}\n"
                f"Tipo de doce: {dados['categoria']}\n"
                f"Descrição: {dados['descricao']}\n"
                f"Quantidade ou tamanho: {dados['quantidade']}\n"
                f"Data desejada: {dados['data_desejada'].strftime('%d/%m/%Y')}"
            )
            if link_imagem:
                mensagem += f"\n\nFoto de referência: {link_imagem}"

            numero = ""
            mensagem_codificada = quote(mensagem)

            url_whatsapp = (
                f"https://wa.me/{numero}?text={mensagem_codificada}"
            )

            return HttpResponseRedirect(url_whatsapp)

    else:
        form = EncomendaForm()

    return render(request, 'pedidos/encomendas.html', {
        'form': form,
    })