from django import forms
from .models import Secretaria, Servidor, Fornecedor, Despesa, Empenho, Versao
from core.forms import BootstrapFormMixin, SpreadsheetImportForm


class SecretariaForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Secretaria
        fields = ["nome", "sigla", "responsavel", "telefone", "email", "ativa"]


class ServidorForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Servidor
        fields = ["nome", "matricula", "cargo", "secretaria", "email", "telefone", "ativo"]


class FornecedorForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Fornecedor
        fields = [
            "razao_social",
            "nome_fantasia",
            "cnpj_cpf",
            "inscricao_estadual",
            "endereco",
            "cidade",
            "uf",
            "cep",
            "telefone",
            "email",
            "banco",
            "agencia",
            "conta",
            "ativo",
        ]


class DespesaForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Despesa
        fields = ["numero_despesa", "secretaria", "valor_despesa"]


class EmpenhoForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Empenho
        fields = [
            "numero_empenho",
            "numero_despesa",
            "valor_empenho",
            "dotacao",
            "elemento_despesa",
            "fonte_recurso",
            "secretaria",
            "fornecedor",
            "status",
        ]


class VersaoForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Versao
        fields = ["numero_versao", "data_lancamento", "descricao", "ativa"]


class EmpenhoImportForm(SpreadsheetImportForm):
    pass
