from django import forms


class BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            widget = field.widget
            base_class = widget.attrs.get("class", "")
            if getattr(widget, "input_type", "") == "checkbox":
                widget.attrs["class"] = f"{base_class} form-check-input".strip()
            elif isinstance(widget, (forms.Select, forms.SelectMultiple)):
                widget.attrs["class"] = f"{base_class} form-select".strip()
            else:
                widget.attrs["class"] = f"{base_class} form-control".strip()
                if isinstance(widget, forms.Textarea):
                    widget.attrs.setdefault("rows", 3)


class SpreadsheetImportForm(BootstrapFormMixin, forms.Form):
    arquivo = forms.FileField(
        label="Arquivo da planilha",
        help_text="Formatos suportados: .xls, .xlsx, .ods, .csv, .tsv",
    )
    aba = forms.CharField(
        label="Aba (opcional)",
        required=False,
        help_text="Para arquivos com múltiplas abas, informe o nome exato da aba.",
    )

    def clean_arquivo(self):
        arquivo = self.cleaned_data["arquivo"]
        nome = (arquivo.name or "").lower()
        extensoes = (".xls", ".xlsx", ".ods", ".csv", ".tsv")
        if not nome.endswith(extensoes):
            raise forms.ValidationError(
                "Formato inválido. Envie um arquivo .xls, .xlsx, .ods, .csv ou .tsv."
            )
        return arquivo
