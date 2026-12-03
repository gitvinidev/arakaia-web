# Arakaia

Site de divulgação de eventos culturais e venda de ingressos com QR code, feito em **Django** para a disciplina de **Programação Web** (IFMT).

O organizador cadastra o evento e os lotes de ingresso e publica quando estiver pronto. O participante escolhe os ingressos, paga (pagamento simulado) e recebe cada ingresso com um código único e um QR code.

## Funcionalidades

| Requisito | O que faz |
|---|---|
| RF001 – Cadastro e login | Conta com login por e-mail. Um participante pode ativar a área de organizador na mesma conta. |
| RF002 – Categorias | O administrador mantém as categorias (Shows, Sarau, Teatro…) e escolhe o evento em destaque. |
| RF003 – Eventos | O organizador cria, edita, exclui e publica seus eventos (com imagem). |
| RF004 – Lotes de ingresso | Nome, preço e quantidade. Opção de virada automática: o lote só é liberado quando o anterior esgota. |
| RF005 – Visualizar eventos | Página inicial com destaque, filtro por categoria e página de detalhes. Eventos que já passaram saem das listas. |
| RF006 – Comprar ingresso | Carrinho (funciona sem login), resumo do pedido e pagamento simulado, com conferência de estoque. |
| RF007 – Ingresso com QR code | Um ingresso por unidade comprada, com código único (UUID) e imagem de QR code. |
| RF008 – Meus ingressos | Ingressos separados em próximos e já realizados. |
| RF009 – Participantes | O organizador vê quem comprou (nome, e-mail, lote e código), com busca. |

## Tecnologias

- Python 3 e Django 6.1 (padrão MVT, views baseadas em funções)
- SQLite
- Bootstrap 5.3 e Bootstrap Icons
- Pillow e qrcode (imagens e QR codes)

## Estrutura

```
arakaia/            código do site
├── arakaia/        configurações (settings, urls) e CSS
├── contas/         Conta (login por e-mail), cadastro, login e área de organizador
├── categorias/     Categoria e o menu de categorias
├── eventos/        Evento e Lote, página inicial, detalhes e área do organizador
├── carrinho/       Carrinho (pela sessão) e ItemCarrinho
├── pedidos/        Pedido e Ingresso (UUID + QR code), pagamento e meus ingressos
└── templates/      páginas HTML
docs/               documentação (PDF e imagens dos diagramas)
├── requisitos/     documento de visão, cenário e casos de uso
└── modelagem/      diagrama de classes e modelagem conceitual
```

## Como rodar

```bash
cd arakaia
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

1. No admin, cadastre algumas **categorias** (ex.: Shows, Sarau, Teatro).
2. No site, crie uma conta marcando **"Também quero organizar eventos"**.
3. Em **Meus eventos → Novo evento**, cadastre um evento, adicione um **lote** e clique em **Publicar**.
4. Saia da conta e, como visitante, abra o evento e coloque ingressos no **carrinho**.
5. Clique em **Finalizar compra**: o site pede login ou cadastro e volta para o resumo do pedido.
6. Clique em **Confirmar pagamento** (simulado): os ingressos aparecem em **Meus ingressos** com o QR code.
7. Como organizador, abra o evento e clique em **Participantes** para ver quem comprou.

## Regras que vale conhecer

- **Virada de lote:** no lote, marque **"Liberar só quando o lote anterior esgotar"**. Ele aparece como
  "Em breve" até o lote cadastrado antes dele esgotar.
- **Virar organizador:** quem já tem conta de participante clica em **"Quero vender ingressos"** e ativa a
  área de organizador na mesma conta (mesmo e-mail).
- **Destaque:** no admin, em Eventos, marque **"em destaque"** para o evento aparecer no topo da página
  inicial. Se nenhum estiver marcado, o destaque é o próximo evento.
- **Eventos passados:** depois da data, o evento some das listas e deixa de vender ingressos.
- **Exclusão protegida:** evento ou lote com ingresso vendido não pode ser excluído; o organizador pode
  despublicar o evento.

## Observações

- O pagamento é **simulado**: não há cobrança nem dados de cartão.
- O banco de dados (`db.sqlite3`) e as imagens enviadas (`media/`) não fazem parte do repositório; cada instalação cria os seus.
- As configurações estão em modo de desenvolvimento (`DEBUG = True`).
- O projeto ainda não tem testes automatizados.

## Autor

Marcus Vinícius Santos de Almeida
