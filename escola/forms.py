from django import forms
from .models import Produto


class DinheiroField(forms.DecimalField):
  """Aceita valores no formato brasileiro, como "R$ 1.234,56"."""

  def to_python(self, value):
    if isinstance(value, str):
      value = value.replace("R$", "").replace(" ", "").replace("\xa0", "").strip()

      # Com vírgula, o ponto é separador de milhar ("1.234,56").
      # Sem vírgula, o ponto é o separador decimal ("1234.56").
      if "," in value:
        value = value.replace(".", "").replace(",", ".")

    return super().to_python(value)


class ProdutoForm(forms.ModelForm):
  preco = DinheiroField(
    label="Preço",
    max_digits=10,
    decimal_places=2,
    min_value=0,
    widget=forms.TextInput(attrs={
      "inputmode": "numeric",
      "placeholder": "R$ 0,00",
      "data-mascara": "dinheiro",
    }),
  )

  class Meta:
    model = Produto
    fields = ("nome", "descricao", "preco", "validade")
    widgets = {
      "descricao": forms.Textarea(attrs={"rows": 4}),
      "validade": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
    }
