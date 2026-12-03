import uuid
from io import BytesIO

import qrcode
from django.core.files import File
from django.db import models

from contas.models import Conta
from eventos.models import Lote


class Pedido(models.Model):
    """Compra finalizada pelo participante (pagamento simulado)."""
    # quem comprou, quando, quanto e se foi pago
    usuario = models.ForeignKey(Conta, on_delete=models.CASCADE)
    data = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    pago = models.BooleanField(default=False)

    # mais recentes primeiro
    class Meta:
        verbose_name = 'pedido'
        verbose_name_plural = 'pedidos'
        ordering = ['-data']

    def __str__(self):
        return f'Pedido {self.id} - {self.usuario}'


class Ingresso(models.Model):
    """Um ingresso por unidade comprada, com código único (uuid) e QR code (RF007)."""
    # pedido, lote, código único, imagem do QR code e data de emissão
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    lote = models.ForeignKey(Lote, on_delete=models.PROTECT)  # lote com ingresso vendido não pode ser apagado
    codigo = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    qrcode = models.ImageField(upload_to='qrcodes/', blank=True)
    data_emissao = models.DateTimeField(auto_now_add=True)

    # mais recentes primeiro
    class Meta:
        verbose_name = 'ingresso'
        verbose_name_plural = 'ingressos'
        ordering = ['-data_emissao']

    def gerar_qrcode(self):
        # gera a imagem do QR code com o código do ingresso e guarda na pasta media
        imagem = qrcode.make(str(self.codigo))
        buffer = BytesIO()
        imagem.save(buffer, format='PNG')
        self.qrcode.save(f'{self.codigo}.png', File(buffer), save=False)

    # o QR code é gerado automaticamente na primeira gravação
    def save(self, *args, **kwargs):
        if not self.qrcode:
            self.gerar_qrcode()
        super().save(*args, **kwargs)

    def __str__(self):
        return str(self.codigo)
