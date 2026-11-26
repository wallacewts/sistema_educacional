from django.contrib import messages
from django.shortcuts import redirect, render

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
