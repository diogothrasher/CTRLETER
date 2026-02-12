# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

SECON is an internal fiscal control system (Controle Interno - Notas Fiscais / Tickets) for the Prefeitura de Varginha. Built with Django 5, PostgreSQL, Bootstrap 5, and HTMX. Runs on a LAN at 192.168.13.73 without HTTPS.

## Build & Run Commands

```bash
# Docker (production)
docker compose up -d --build
docker compose exec web python manage.py migrate
docker compose exec web python manage.py collectstatic --noinput

# Local development (SQLite)
DB_ENGINE=sqlite DJANGO_SECRET_KEY=dev-key DJANGO_DEBUG=true python app/manage.py runserver

# Migrations
docker compose exec web python manage.py makemigrations
docker compose exec web python manage.py migrate

# Seed dev data (creates admin user + sample data)
docker compose exec web python manage.py seed_dev

# Management commands
docker compose exec web python manage.py import_csv --model cadastros.Fornecedor --file caminho.csv
docker compose exec web python manage.py backup_db --output backup.json

# PostgreSQL audit triggers (recommended for production)
psql -h localhost -U secon -d secon -f scripts/enable_audit.sql
```

There is no test suite or linter configured.

## Architecture

### Directory Layout

- `app/` — Django project root (WORKDIR in Docker). Contains `manage.py` and all Django apps.
- `app/secon/` — Django settings, root URLconf, WSGI/ASGI entry points.
- `templates/` — All HTML templates (at repo root, NOT inside `app/`). Uses `base.html` with Bootstrap 5.
- `static/` — Static assets (at repo root).
- `scripts/` — SQL scripts (audit triggers).
- `docs/` — Documentation and import model references.

**Important path note**: `BASE_DIR` = `app/`, `ROOT_DIR` = repo root. Templates and static files are in `ROOT_DIR`, not `BASE_DIR`.

### Django Apps & Data Flow

**cadastros** — Master data (Secretaria, Servidor, Fornecedor, Despesa, Empenho, Versao). Almost all other models have ForeignKeys here. Uses `on_delete=PROTECT` throughout.

**documentos** — Core documents: NotaFiscal (invoices), Ticket (weighing tickets), Movimentacao (document movement tracking between secretarias). NotaFiscal has a 7-stage status workflow: recebida → em_analise → liquidada → aguardando_pagamento → paga (also devolvida, cancelada).

**controle** — ControleInterno: internal audit/analysis records linked to either NotaFiscal or Ticket via polymorphic pattern (tipo_documento + documento_id + nullable FKs).

**auditoria** — HistoricoAlteracao: field-level change log. AuditMiddleware sets `app.usuario_id` in PostgreSQL session for trigger-based auditing. In SQLite mode, auditing uses Django signals instead.

**accounts** — Custom User model (extends AbstractUser). Three roles: ADMIN, USUARIO, SECON. Users belong to a Secretaria.

**relatorios** — Report generation views (notas, tickets, movimentacoes). Uses reportlab for PDF and pandas/openpyxl for Excel export.

**core** — Dashboard, document search, backup/export, management commands (seed_dev, import_csv, backup_db), permissions, and sidebar context processor.

### Authorization Pattern

Role-based access via `core.permissions.require_roles(*roles)` decorator. Always applied AFTER `@login_required`. Three roles: `"ADMIN"`, `"USUARIO"`, `"SECON"`. Superusers bypass role checks.

```python
@login_required
@require_roles("ADMIN")
def some_view(request):
```

### Polymorphic Document Pattern

Both `Movimentacao` and `ControleInterno` reference either a NotaFiscal or Ticket using:
- `tipo_documento`: "NF" or "TICKET"
- `documento_id`: integer FK
- `nota_fiscal`: nullable FK to NotaFiscal
- `ticket`: nullable FK to Ticket

The `save()` method auto-sets `tipo_documento` and `documento_id` from whichever FK is populated.

### Uniqueness Constraints

- **NotaFiscal**: fornecedor + numero + serie + tipo + data_emissao
- **Ticket**: placa_veiculo + data + horario
- **Empenho**: numero_empenho + secretaria

### Environment Configuration

All config via environment variables (`.env` loaded by docker-compose). Key variables:
- `DJANGO_SECRET_KEY` — Required, no fallback (fails fast)
- `DJANGO_DEBUG` — Defaults to `false`
- `DB_ENGINE` — `postgres` or `sqlite` (default: sqlite)
- `DJANGO_ALLOWED_HOSTS` — Comma-separated (default: localhost,127.0.0.1,192.168.13.73)

### Production Setup

- Gunicorn (3 workers) behind WhiteNoise for static files
- PostgreSQL 16 in Docker (port not exposed externally)
- Security hardening active when DEBUG=false (CSRF/session cookies, X-Frame-Options, etc.)
- No HTTPS — system runs on LAN only, so SECURE_SSL_REDIRECT is intentionally disabled
