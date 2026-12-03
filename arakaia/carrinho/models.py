from django.db import models

from eventos.models import Lote


class Carrinho(models.Model):
    """Carrinho do visitante, ligado à sessão do navegador (funciona sem login)."""
    carrinho_id = models.CharField(max_length=250, blank=True)  # chave da sessão
    data_criacao = models.DateField(auto_now_add=True)

    # nomes mostrados no admin
    class Meta:
        verbose_name = 'carrinho'
        verbose_name_plural = 'carrinhos'

    def __str__(self):
        return self.carrinho_id


class ItemCarrinho(models.Model):
    """Um lote dentro do carrinho e quantos ingressos dele."""
    # qual lote, em qual carrinho e quantos ingressos
    lote = models.ForeignKey(Lote, on_delete=models.CASCADE)
    carrinho = models.ForeignKey(Carrinho, on_delete=models.CASCADE)
    quantidade = models.IntegerField()
    ativo = models.BooleanField(default=True)

    # nomes mostrados no admin
    class Meta:
        verbose_name = 'item do carrinho'
        verbose_name_plural = 'itens do carrinho'

    def subtotal(self):
        """Preço do lote x quantidade."""
        return self.lote.preco * self.quantidade

    def __str__(self):
        return str(self.lote)
