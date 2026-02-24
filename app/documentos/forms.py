from django import forms
from .models import NotaFiscal, Ticket, Movimentacao
from core.forms import BootstrapFormMixin, SpreadsheetImportForm


class NotaFiscalForm(BootstrapFormMixin, forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["status"].choices = NotaFiscal.STATUS_CHOICES_ACTIVE

    class Meta:
        model = NotaFiscal
        fields = [
            "numero",
            "serie",
            "tipo",
            "status",
            "data_emissao",
            "data_recebimento",
            "data_liquidacao",
            "data_pagamento",
            "fornecedor",
            "secretaria_atual",
            "secretaria_origem",
            "despesa",
            "empenho",
            "valor_empenho",
            "valor_empenhado",
            "valor",
            "numero_processo_betha",
            "numero_solicitacao_fornecimento_sf",
            "observacoes",
        ]
        labels = {
            "data_recebimento": "Data de recebimento da nota fiscal na SECON",
            "numero_processo_betha": "Número do processo no Betha",
            "numero_solicitacao_fornecimento_sf": "Número da Solicitação de Fornecimento - SF",
            "valor": "Valor Total da Nota Fiscal",
            "valor_empenho": "Valor empenho",
            "valor_empenhado": "Valor Empenhado",
            "data_liquidacao": "Data de Liquidação",
            "data_pagamento": "Data de Pagamento",
        }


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
