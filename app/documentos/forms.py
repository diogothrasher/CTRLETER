from django import forms
from .models import NotaFiscal, Ticket, Movimentacao
from core.forms import BootstrapFormMixin, SpreadsheetImportForm


class NotaFiscalForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = NotaFiscal
        fields = [
            "numero",
            "serie",
            "tipo",
            "data_emissao",
            "data_recebimento",
            "fornecedor",
            "secretaria_atual",
            "secretaria_origem",
            "despesa",
            "empenho",
            "valor_empenho",
            "valor",
            "valor_empenhado",
            "status",
            "data_liquidacao",
            "data_pagamento",
            "observacoes",
        ]


class TicketForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Ticket
        fields = [
            "numero_ticket",
            "placa_veiculo",
            "data",
            "horario",
            "peso_kg",
            "secretaria",
        ]


class MovimentacaoForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Movimentacao
        fields = [
            "nota_fiscal",
            "ticket",
            "secretaria_origem",
            "secretaria_destino",
            "servidor",
            "data_movimentacao",
            "tipo_movimentacao",
            "status_anterior",
            "status_novo",
            "observacao",
        ]


class TicketImportForm(SpreadsheetImportForm):
    pass
