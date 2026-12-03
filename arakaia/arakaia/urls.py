from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

# rotas principais: cada aplicação tem seu urls.py; /media serve as imagens enviadas
urlpatterns = [
    path('admin/', admin.site.urls),
    path('contas/', include('contas.urls')),
    path('carrinho/', include('carrinho.urls')),
    path('pedidos/', include('pedidos.urls')),
    path('', include('eventos.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
