from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from carrinho.views import _itens_e_total

from .models import Ingresso, Pedido


@login_required
def finalizar_compra(request):
    """Caso de uso 6: resumo do pedido (exige login)."""
    # carrinho vazio volta para o carrinho
    itens, total = _itens_e_total(request)
    if not itens:
        messages.warning(request, 'Seu carrinho está vazio.')
        return redirect('carrinho')

    # itens e total para a tela de resumo
    contexto = {
        'itens': itens,
        'total': total,
    }
    return render(request, 'pedidos/resumo_pedido.html', contexto)


@login_required
def confirmar_pagamento(request):
    """Confere estoque, cria o pedido, baixa a quantidade dos lotes e emite os ingressos."""
    # só aceita POST (botão Confirmar pagamento)
    if request.method != 'POST':
        return redirect('finalizar_compra')

    # carrinho vazio volta para o carrinho
    itens, total = _itens_e_total(request)
    if not itens:
        messages.warning(request, 'Seu carrinho está vazio.')
        return redirect('carrinho')

    # 1) confere se ainda há ingressos em todos os lotes (extensão 8a)
    falta_ingresso = False
    for item in itens:
        lote = item.lote
        if not lote.evento.publicado or lote.evento.encerrado():
            messages.error(request, f'O evento "{lote.evento.titulo}" não está mais à venda. Remova-o do carrinho.')
            falta_ingresso = True
        elif not lote.liberado():
            messages.error(request, f'O lote "{lote}" ainda não está à venda. Remova-o do carrinho.')
            falta_ingresso = True
        elif item.quantidade > lote.quantidade:
            messages.error(request, f'O lote "{lote}" tem só {lote.quantidade} ingresso(s) disponível(is). Ajuste a quantidade.')
            falta_ingresso = True

    # algum problema: volta ao carrinho com os avisos
    if falta_ingresso:
        return redirect('carrinho')

    # 2) pagamento simulado: registra o pedido já como pago
    pedido = Pedido.objects.create(usuario=request.user, total=total, pago=True)

    # baixa o estoque de cada lote
    for item in itens:
        lote = item.lote
        lote.quantidade -= item.quantidade
        lote.save()

        # um ingresso (com código e QR code) para cada unidade comprada
        for i in range(item.quantidade):
            Ingresso.objects.create(pedido=pedido, lote=lote)

    # 3) esvazia o carrinho
    itens.delete()

    # avisa e mostra a confirmação
    messages.success(request, 'Pagamento confirmado! Seus ingressos foram emitidos.')
    return redirect('confirmacao', pedido_id=pedido.id)


@login_required
def confirmacao(request, pedido_id):
    """Página de confirmação com os ingressos do pedido."""
    # só o dono do pedido vê
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    ingressos = Ingresso.objects.filter(pedido=pedido)

    # pedido e ingressos para a página
    contexto = {
        'pedido': pedido,
        'ingressos': ingressos,
    }
    return render(request, 'pedidos/confirmacao.html', contexto)


@login_required
def meus_ingressos(request):
    """Caso de uso 8: ingressos do participante, separados em próximos e passados."""
    # todos os ingressos do usuário logado
    ingressos = Ingresso.objects.filter(pedido__usuario=request.user).select_related('lote__evento', 'pedido')
    agora = timezone.now()
    # próximos: do mais perto para o mais longe; passados: do mais recente para o mais antigo
    proximos = ingressos.filter(lote__evento__data__gte=agora).order_by('lote__evento__data', 'id')
    passados = ingressos.filter(lote__evento__data__lt=agora).order_by('-lote__evento__data', 'id')

    # listas e total para a página
    contexto = {
        'proximos': proximos,
        'passados': passados,
        'total': ingressos.count(),
    }
    return render(request, 'pedidos/meus_ingressos.html', contexto)
