from django.db import models
from django.urls import reverse


class Categoria(models.Model):
    """Categoria do evento (Shows, Sarau...). Mantida pelo admin; o ícone sai do slug."""
    # dados da categoria (o slug vira o endereço e define o ícone)
    nome = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    descricao = models.TextField(blank=True)

    # nome no admin e ordem alfabética
    class Meta:
        verbose_name = 'categoria'
        verbose_name_plural = 'categorias'
        ordering = ['nome']

    def get_url(self):
        """Endereço da página com os eventos da categoria."""
        return reverse('eventos_por_categoria', args=[self.slug])

    # nome mostrado no admin e nos selects
    def __str__(self):
        return self.nome
