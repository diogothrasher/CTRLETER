from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Sum
from django.db.utils import OperationalError
from django.http import JsonResponse
from django.apps import apps
from core.permissions import require_roles


@login_required
def dashboard(request):
    context = {
        "total_nfs": 0,
        "pendentes": 0,
        "liquidadas": 0,
        "pagas": 0,
        "valor_total": 0,
        "secretarias": 0,
        "fornecedores": 0,
        "recentes": [],
    }
    try:
        from documentos.models import NotaFiscal
        from cadastros.models import Secretaria, Fornecedor

        context["total_nfs"] = NotaFiscal.objects.count()
        context["pendentes"] = NotaFiscal.objects.filter(status=NotaFiscal.STATUS_EM_ANALISE).count()
        context["liquidadas"] = NotaFiscal.objects.filter(status=NotaFiscal.STATUS_LIQUIDADA).count()
        context["pagas"] = NotaFiscal.objects.filter(status=NotaFiscal.STATUS_PAGA).count()
        context["valor_total"] = (
            NotaFiscal.objects.aggregate(total=Sum("valor"))
            .get("total")
            or 0
        )
        context["secretarias"] = Secretaria.objects.count()
        context["fornecedores"] = Fornecedor.objects.count()
        context["recentes"] = NotaFiscal.objects.order_by("-created_at")[:5]
    except (OperationalError, Exception):
        pass

    return render(request, "dashboard.html", context)


@login_required
def consulta_documentos(request):
    termo = request.GET.get("q", "").strip()
    nfs = []
    tickets = []
    if termo:
        from documentos.models import NotaFiscal, Ticket
        nfs = NotaFiscal.objects.filter(numero__icontains=termo)[:20]
        tickets = Ticket.objects.filter(placa_veiculo__icontains=termo)[:20]
    return render(request, "consulta_documentos.html", {"termo": termo, "nfs": nfs, "tickets": tickets})


@login_required
@require_roles("ADMIN")
def backup_page(request):
    labels = [
        "cadastros.Secretaria",
        "cadastros.Servidor",
        "cadastros.Fornecedor",
        "cadastros.Despesa",
        "cadastros.Empenho",
        "cadastros.Versao",
        "documentos.NotaFiscal",
        "documentos.Ticket",
        "documentos.Movimentacao",
        "controle.ControleInterno",
    ]
    cards = []
    for label in labels:
        model = apps.get_model(label)
        cards.append({"label": label, "count": model.objects.count()})
    return render(request, "backup/backup_page.html", {"cards": cards})


@login_required
@require_roles("ADMIN")
def backup_export(request):
    labels = request.GET.getlist("labels")
    if not labels:
        labels = [
            "cadastros.Secretaria",
            "cadastros.Servidor",
            "cadastros.Fornecedor",
            "cadastros.Despesa",
            "cadastros.Empenho",
            "cadastros.Versao",
            "documentos.NotaFiscal",
            "documentos.Ticket",
            "documentos.Movimentacao",
            "controle.ControleInterno",
            "auditoria.HistoricoAlteracao",
        ]
    data = {}
    for label in labels:
        model = apps.get_model(label)
        data[label] = list(model.objects.all().values())
    return JsonResponse(data, safe=False)
