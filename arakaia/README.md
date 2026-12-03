# Arakaia

Site de eventos e venda de ingressos com QR code, feito em Django para a disciplina de Programação Web.

## Como rodar

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser  # pede e-mail, nome de usuário, nome, sobrenome e senha
python manage.py runserver
```

- Site: http://127.0.0.1:8000/
- Área administrativa: http://127.0.0.1:8000/admin/

## Roteiro para testar

1. No admin, cadastre algumas **categorias** (ex.: Shows, Palestras, Oficinas).
2. No site, crie uma conta marcando **"Sou organizador de eventos"**.
3. Em **Meus eventos → Novo evento**, cadastre um evento, adicione um **lote** e clique em **Publicar**.
4. Saia da conta e, como visitante, abra o evento e coloque ingressos no **carrinho**.
5. Clique em **Finalizar compra**: o site pede login ou cadastro e depois volta para o resumo do pedido.
6. Clique em **Confirmar pagamento** (simulado): os ingressos são emitidos com código e QR code e
   aparecem em **Meus ingressos**.

## Regras que vale conhecer

- **Virada de lote:** no lote, marque **"Liberar só quando o lote anterior esgotar"**. Ele aparece como
  "Em breve" até o lote cadastrado antes dele esgotar.
- **Virar organizador:** quem já tem conta de participante clica em **"Quero vender ingressos"** e ativa a
  área de organizador na mesma conta (mesmo e-mail).
- **Destaque:** no admin, em Eventos, marque **"em destaque"** para o evento aparecer no topo da página
  inicial. Se nenhum estiver marcado, o destaque é o próximo evento.
- **Eventos passados:** depois da data, o evento some das listas e deixa de vender ingressos.

## Aplicações

| Aplicação    | Conteúdo                                                                 |
|--------------|--------------------------------------------------------------------------|
| `contas`     | `Conta` (usuário com login por e-mail), cadastro, login, logout e virar organizador |
| `categorias` | `Categoria` (mantida pelo admin) e o menu de categorias                   |
| `eventos`    | `Evento` e `Lote`; página inicial, detalhes e área do organizador         |
| `carrinho`   | `Carrinho` (pela sessão) e `ItemCarrinho`; contador do carrinho no menu   |
| `pedidos`    | `Pedido` e `Ingresso` (uuid + QR code); finalizar compra e meus ingressos |
