from django.contrib import auth, messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme

from carrinho.models import Carrinho
from carrinho.views import _carrinho_id

from .forms import RegistroForm
from .models import Conta


def _entrar(request, conta):
    """Faz o login e mantém o carrinho que o visitante montou antes de entrar."""
    # O login troca a chave da sessão. Como o carrinho é identificado pela
    # sessão, ele é passado para a chave nova para não se perder.
    carrinho_antigo = _carrinho_id(request)
    auth.login(request, conta)
    Carrinho.objects.filter(carrinho_id=carrinho_antigo).update(carrinho_id=_carrinho_id(request))

    # registra a data do último login
    conta.ultimo_login = timezone.now()
    conta.save()


def _proxima_pagina(request):
    """Redireciona para o 'next' (se for deste site) ou para a página inicial."""
    # volta para a página que pediu o login (ex.: finalizar compra)
    proxima = request.POST.get('next') or request.GET.get('next')
    # só aceita endereço do próprio site
    if proxima and url_has_allowed_host_and_scheme(proxima, allowed_hosts={request.get_host()}):
        return redirect(proxima)
    return redirect('home')


def registrar(request):
    """Caso de uso 1: cria a conta, já faz o login e volta para a página de origem."""
    # POST: valida o formulário e cria a conta
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']

            # nome de usuário gerado a partir do e-mail
            nome_usuario = email.split('@')[0][:40]
            base = nome_usuario
            numero = 1
            while Conta.objects.filter(nome_usuario=nome_usuario).exists():
                numero += 1
                nome_usuario = f'{base}{numero}'

            # cria a conta com a senha em hash
            conta = Conta.objects.create_user(
                nome=form.cleaned_data['nome'],
                sobrenome=form.cleaned_data['sobrenome'],
                nome_usuario=nome_usuario,
                email=email,
                password=form.cleaned_data['senha'],
            )
            # dados que o create_user não recebe
            conta.telefone = form.cleaned_data['telefone']
            conta.organizador = form.cleaned_data['organizador']
            conta.save()

            # entra, avisa e segue para a próxima página
            _entrar(request, conta)
            messages.success(request, 'Conta criada com sucesso. Bem-vindo(a) ao Arakaia!')
            return _proxima_pagina(request)
    else:
        # GET: formulário vazio
        form = RegistroForm()

    # dados enviados ao template
    contexto = {
        'form': form,
        'next': request.GET.get('next', ''),
    }
    return render(request, 'contas/registrar.html', contexto)


def login_usuario(request):
    """Caso de uso 1: login por e-mail e senha."""
    # POST: confere e-mail e senha
    if request.method == 'POST':
        email = request.POST['email']
        senha = request.POST['senha']

        conta = auth.authenticate(request, email=email, password=senha)
        # dados certos: entra e redireciona
        if conta is not None:
            _entrar(request, conta)
            messages.success(request, f'Olá, {conta.nome}! Você entrou no Arakaia.')
            return _proxima_pagina(request)

        # dados errados: mostra o erro
        messages.error(request, 'E-mail ou senha inválidos.')

    # repassa o next para o formulário
    contexto = {
        'next': request.POST.get('next') or request.GET.get('next', ''),
    }
    return render(request, 'contas/login.html', contexto)


@login_required
def logout_usuario(request):
    """Encerra a sessão."""
    # encerra a sessão e volta ao login
    auth.logout(request)
    messages.success(request, 'Você saiu da sua conta.')
    return redirect('login')


@login_required
def virar_organizador(request):
    """RF001: participante ativa a área de organizador na mesma conta."""
    # participante que já tem conta ativa a área de organizador na mesma conta
    if request.user.organizador:
        return redirect('meus_eventos')

    # POST: marca a conta como organizador
    if request.method == 'POST':
        request.user.organizador = True
        request.user.save()
        messages.success(request, 'Pronto! Sua conta agora também é de organizador. Crie seu primeiro evento.')
        return redirect('meus_eventos')

    # GET: tela de confirmação
    return render(request, 'contas/virar_organizador.html')
