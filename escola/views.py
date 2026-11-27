from django.contrib import messages
from django.shortcuts import redirect, render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .forms import ProdutoForm
from .models import Aluno, Curso

def home(request):
  return render(request, "escola/home.html")

def listar_alunos(request):
  alunos = Aluno.objects.all().order_by("nome", "sobrenome")

  return render(
      request,
      "escola/alunos.html",
      {"alunos": alunos}
  )


def listar_cursos(request):
  cursos = Curso.objects.prefetch_related("alunos").all().order_by("titulo")

  return render(
      request,
      "escola/cursos.html",
      {"cursos": cursos}
  )


def produto_new(request):
  if request.method == "POST":
    form = ProdutoForm(request.POST)

    if form.is_valid():
      produto = form.save()
      messages.success(request, f"Produto \"{produto.nome}\" cadastrado com sucesso.")
      return redirect("produto_new")
  else:
    form = ProdutoForm()

  return render(
      request,
      "escola/produto_new.html",
      {"form": form}
  )


USUARIOS = [
  {"nome": "Carlos", "email": "carlos@email.com"},
  {"nome": "João", "email": "joao@email.com"},
]


@api_view(["GET"])
def listar_usuarios(request):
  return Response({"usuarios": USUARIOS})
