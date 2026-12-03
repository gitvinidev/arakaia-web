from django.contrib import admin

from .models import Conta


# Contas no admin: lista, filtros e campos só de leitura
class ContaAdmin(admin.ModelAdmin):
    list_display = ('email', 'nome', 'sobrenome', 'nome_usuario', 'organizador', 'ultimo_login', 'data_criacao', 'is_active')
    list_display_links = ('email', 'nome', 'sobrenome')
    list_filter = ('organizador', 'is_active')
    readonly_fields = ('password', 'last_login', 'ultimo_login', 'data_criacao')
    ordering = ('-data_criacao',)


admin.site.register(Conta, ContaAdmin)
