from django.contrib import admin

from .models import Ingresso, Pedido


# ingressos aparecem dentro do pedido no admin, só para leitura
class IngressoInline(admin.TabularInline):
    model = Ingresso
    readonly_fields = ('lote', 'codigo', 'qrcode', 'data_emissao')
    extra = 0
    can_delete = False


class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'usuario', 'data', 'total', 'pago')
    list_filter = ('pago',)
    inlines = [IngressoInline]


class IngressoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'lote', 'pedido', 'data_emissao')
    readonly_fields = ('codigo', 'qrcode', 'data_emissao')


admin.site.register(Pedido, PedidoAdmin)
admin.site.register(Ingresso, IngressoAdmin)
