from django.contrib import admin

from .models import Categoria


class CategoriaAdmin(admin.ModelAdmin):
    # o slug é preenchido a partir do nome
    prepopulated_fields = {'slug': ('nome',)}
    list_display = ('nome', 'slug')


admin.site.register(Categoria, CategoriaAdmin)
