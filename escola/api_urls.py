from django.urls import path
from . import views

# Rotas da API. Todas ficam sob o prefixo /api/ (ver sistema_educacional/urls.py).
urlpatterns = [
  path("usuario", views.listar_usuarios, name="listar_usuarios"),
]
