from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.formats import number_format

from categorias.models import Categoria
from contas.models import Conta


class Evento(models.Model):
    """Evento cadastrado pelo organizador. Só aparece no site quando 'publicado' é True."""
    # dados do evento
    titulo = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    descricao = models.TextField()
    imagem = models.ImageField(upload_to='eventos/', blank=True)
    data = models.DateTimeField()
    local = models.CharField(max_length=200)
    cidade = models.CharField(max_length=100)
    publicado = models.BooleanField(default=False)  # rascunho (False) ou visível no site (True)
    # marcado pelo admin para o topo da página inicial
    destaque = models.BooleanField('em destaque', default=False, help_text='Mostrado no topo da página inicial. Escolhido pelo administrador.')
    # categoria e organizador (dono) do evento
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    organizador = models.ForeignKey(Conta, on_delete=models.CASCADE)

    # nomes no admin e ordem por data
    class Meta:
        verbose_name = 'evento'
        verbose_name_plural = 'eventos'
        ordering = ['data']

    def get_url(self):
        """Endereço da página pública do evento."""
        return reverse('detalhe_evento', args=[self.slug])

    def encerrado(self):
        # evento cuja data já passou: some das listas e para de vender
        return self.data < timezone.now()

    def texto_preco(self):
        # resumo do preço mostrado nos cartões e no destaque da página inicial
        # sem lotes: nenhum texto
        lotes = self.lote_set.all()
        if not lotes:
            return ''
        # preços dos lotes que estão à venda agora
        precos = [lote.preco for lote in lotes if lote.liberado() and not lote.esgotado()]
        # monta o texto conforme os preços
        if not precos:
            return 'Esgotado'
        if max(precos) == 0:
            return 'Gratuito'
        if min(precos) == 0:
            return 'Tem ingresso gratuito'
        texto = f'R$ {number_format(min(precos), 2)}'
        return f'A partir de {texto}' if len(set(precos)) > 1 else texto

    # título no admin e nos selects
    def __str__(self):
        return self.titulo


class Lote(models.Model):
    """Grupo de ingressos com o mesmo nome, preço e quantidade (ex.: 1º lote, Meia-entrada)."""
    # dados do lote
    nome = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade = models.PositiveIntegerField()  # ingressos ainda disponíveis
    apos_anterior = models.BooleanField('liberar só quando o lote anterior esgotar', default=False)  # virada automática de lote (RF004)
    # evento ao qual o lote pertence
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE)

    # nomes no admin e ordem por preço
    class Meta:
        verbose_name = 'lote'
        verbose_name_plural = 'lotes'
        ordering = ['preco']

    def esgotado(self):
        """Sem ingressos disponíveis."""
        return self.quantidade == 0

    def lote_anterior(self):
        # o lote cadastrado imediatamente antes deste, no mesmo evento
        return Lote.objects.filter(evento=self.evento, id__lt=self.id).order_by('-id').first()

    def liberado(self):
        # lote com virada automática só abre quando o anterior esgota
        # lote sem virada está sempre liberado
        if not self.apos_anterior:
            return True
        anterior = self.lote_anterior()
        return anterior is None or anterior.esgotado()

    # evento e lote no admin
    def __str__(self):
        return f'{self.evento.titulo} - {self.nome}'
