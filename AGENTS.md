# AGENTS.md — Memória do Projeto (LEIA SEMPRE)

## REGRA DE OURO
Sempre que iniciar uma nova sessão:
1) Leia este arquivo por completo.
2) Use ele como verdade do projeto.
3) Se algo estiver faltando, atualize aqui.

Sempre que terminar qualquer tarefa:
- Atualize este arquivo com o que foi feito.
- Atualize também "Próximos Passos".
- Se mudou algo importante, registre em "Decisões".

---

## Objetivo do Projeto
Sistema interno SECON para controle de Notas Fiscais e Tickets, com cadastros, movimentações, auditoria e relatórios.

## Stack / Tecnologias
- Django 5
- PostgreSQL 16
- Bootstrap 5
- HTMX
- Docker + Docker Compose
- Gunicorn (servidor WSGI de produção, 3 workers)
- WhiteNoise (serve arquivos estáticos em produção)
- Pandas + engines de planilha (`openpyxl`, `xlrd`, `odfpy`) para importação de empenhos

## Estrutura de Pastas
- `app/`: projeto Django
- `templates/`: templates HTML
- `static/`: CSS/JS/imagens estáticas
- `assets/`: referências e imagens fornecidas
- `docs/`: documentação e memórias
- `scripts/`: utilitários

## Como rodar o projeto
1) Copiar `.env.example` para `.env` e preencher credenciais (SECRET_KEY obrigatória, sem fallback).
2) Docker:
   - `docker compose up -d --build`
   - `docker compose exec web python manage.py migrate`
   - `docker compose exec web python manage.py collectstatic --noinput`
   - `docker compose exec web python manage.py createsuperuser` (ou `seed_dev`)
3) Acesso:
   - Local: `http://localhost:8000`
   - LAN: `http://192.168.13.73:8000`
4) Em produção o CMD do container usa **gunicorn** (não runserver).

## Funcionalidades prontas
- [x] CRUD de usuários com permissão ADMIN (criar, editar, excluir)
- [x] Layout padronizado dos formulários (Bootstrap grid + classes)
- [x] Logs de app e erro em `logs/`
- [x] Rodapé fixo no login e dentro do app
- [x] Tela de backup corrigida (texto não estoura)
- [x] Logout redireciona para login
- [x] Importação de empenhos por planilha (`.xls`, `.xlsx`, `.ods`, `.csv`, `.tsv`) com criação/atualização em lote
- [x] Importação por planilha também em Secretarias, Servidores, Fornecedores, Despesas e Tickets
- [x] Hardening de segurança para produção (SECRET_KEY, DEBUG, ALLOWED_HOSTS, cookies, headers)
- [x] Backup/export protegido por `@require_roles("ADMIN")`
- [x] Gunicorn como servidor WSGI de produção (substituiu runserver)
- [x] Porta do PostgreSQL não exposta externamente (só rede interna Docker)
- [x] `.gitignore` criado para proteger `.env`, `db.sqlite3`, `__pycache__/`, `logs/`, `staticfiles/`
- [x] `restart: unless-stopped` nos containers
- [x] `.env.example` com placeholders seguros

## Funcionalidades pendentes
- [ ] Revisar telas para ajustes finos de layout após padronização dos forms
- [ ] Validar importação de empenhos com arquivos reais da operação (mapeamento de colunas e qualidade dos dados)
- [ ] Trocar senha do PostgreSQL por uma forte (requer `docker compose down -v` para recriar volume)

## Decisões importantes (NUNCA esquecer)
- Usar `UserCreateForm` e `UserUpdateForm` separados para evitar erro de usuário duplicado e validação de senha na edição.
- Padronização de forms via `BootstrapFormMixin` + partial `templates/partials/form_fields.html`.
- Rodapé fixo deve ficar colado ao fundo da página.
- Importação de empenhos deve fazer `update_or_create` por (`numero_empenho`, `secretaria`) e aceitar variações de cabeçalho.
- Padrão de importação em lote foi estendido para as demais abas com layout fixo de colunas e `update_or_create` por chave funcional de cada cadastro.
- **SECRET_KEY**: sem fallback — se a variável `DJANGO_SECRET_KEY` não existir, o Django levanta `RuntimeError` (fail-fast).
- **DEBUG default é `false`**: produção segura por padrão. Para desenvolvimento, setar `DJANGO_DEBUG=true` no `.env`.
- **ALLOWED_HOSTS default**: `localhost,127.0.0.1,192.168.13.73` (LAN da prefeitura).
- **Sem HTTPS**: o sistema roda em LAN sem TLS, portanto `SECURE_SSL_REDIRECT` e cookies `Secure` estão **desativados** intencionalmente.
- **Backup/export**: protegido por `@require_roles("ADMIN")` — apenas administradores podem acessar `/backup/` e `/backup/export/`.
- **PostgreSQL**: porta 5432 não é exposta no host (acesso apenas via rede interna Docker). Senha atual ainda é `secon` (volume legado); trocar quando possível.
- **Gunicorn**: 3 workers, bind em `0.0.0.0:8000`. Dockerfile não usa mais `runserver`.

## Problemas conhecidos / bugs
- Se logout ainda redirecionar para `/admin/`, remover rota `admin/` de `app/secon/urls.py`.
- Senha do PostgreSQL no volume Docker ainda é `secon` (legado). Para trocar, é necessário destruir o volume (`docker compose down -v`) e recriar com senha forte no `.env`.

## Próximos passos
1) Rodar smoke test autenticado completo (rotas de negócio + permissões) no ambiente recém-subido.
2) Testar importações na UI (Secretarias, Servidores, Fornecedores, Empenhos, Despesas, Tickets) com arquivos reais.
3) Documentar modelos de planilha (templates) para cada aba e treinar operação.
4) Refinar layout onde houver quebra após padronização.
5) Quando possível, trocar senha do PostgreSQL por uma forte (requer recriar volume Docker).
6) Considerar IP whitelist para `/admin/` em produção (comentário já no `urls.py`).
7) Criar rotina automática de backup diário do PostgreSQL com retenção e cópia externa.

## 2026-02-11
- Criamos o arquivo de memória do projeto (`AGENTS.md`) com regras, stack, estrutura e status.
- Registramos a regra obrigatória de atualizar este arquivo ao final de cada tarefa.
- Próximo: seguir atualizando este arquivo a cada entrega.
- Implementado fluxo de importação de empenhos em `/cadastros/empenhos/importar/` com upload de planilha.
- Botão `Importar` da listagem de empenhos foi ligado à nova tela.
- Leitura de planilhas configurada para `.xls`, `.xlsx`, `.ods`, `.csv` e `.tsv`, com feedback de erros por linha.
- Dependências de planilha foram adicionadas ao `requirements.txt`; é necessário rebuild/restart do container `web` para instalar no ambiente em execução.
- Importador de empenhos ajustado para detectar automaticamente a linha de cabeçalho e aceitar mais aliases de colunas (ex.: `num_empenho`, `credor`, `cnpj`, `elemento_desp`, `fonte_recursos`), reduzindo falhas em arquivos reais.
- Definido novo padrão operacional: planilha de empenhos deve ser adaptada manualmente para layout fixo antes da importação (colunas exatas, com `secretaria_id` e `fornecedor_id`).
- Implementadas novas rotas/telas de importação para Secretarias, Servidores, Fornecedores, Despesas e Tickets.
- Todos os botões `Importar` das listas pendentes foram conectados para rotas reais de upload.
- Criados modelos de planilha em `docs/modelos_importacao/` para operação (Secretarias, Servidores, Fornecedores, Empenhos, Despesas, Tickets) com cabeçalhos padronizados.

## 2026-02-12 — Hardening de Segurança
Arquivos modificados:
- **`app/secon/settings.py`**: SECRET_KEY sem fallback (fail-fast), DEBUG default `false`, ALLOWED_HOSTS restrito à LAN, bloco de segurança em produção (cookies HttpOnly/SameSite, SESSION_COOKIE_AGE=8h, X_FRAME_OPTIONS=DENY, Content-Type nosniff, XSS filter, Referrer-Policy same-origin).
- **`.env`**: SECRET_KEY criptográfica gerada, DEBUG=false, ALLOWED_HOSTS restrito. Senha do PG mantida como `secon` por conta do volume existente.
- **`.env.example`**: template seguro com placeholders.
- **`app/core/views.py`**: `backup_page` e `backup_export` protegidos com `@require_roles("ADMIN")`.
- **`app/secon/urls.py`**: comentário sobre IP whitelist no `/admin/`.
- **`Dockerfile`**: CMD trocado de `runserver` para `gunicorn secon.wsgi:application --bind 0.0.0.0:8000 --workers 3`.
- **`requirements.txt`**: adicionado `gunicorn>=22.0`.
- **`docker-compose.yml`**: removida exposição da porta 5432 do PostgreSQL, adicionado `restart: unless-stopped`, removido atributo `version` obsoleto, credenciais do DB lidas do `.env`.
- **`.gitignore`**: criado para proteger `.env`, `db.sqlite3`, `__pycache__/`, `*.pyc`, `logs/`, `staticfiles/`.
- **`CLAUDE.md`**: criado com guia de arquitetura e comandos para Claude Code.

## 2026-02-12 — Smoke Test Completo (16/16 PASSED)
Smoke test automatizado via curl + Django shell. Todos os 16 testes passaram.

| Teste | Resultado |
|-------|-----------|
| Gunicorn rodando (3 workers) | OK |
| Login page carrega (200) | OK |
| Static files via WhiteNoise (200) | OK |
| DEBUG=false — 404 genérico sem stack trace | OK |
| Header X-Frame-Options: DENY | OK |
| Header X-Content-Type-Options: nosniff | OK |
| Header Referrer-Policy: same-origin | OK |
| CSRF cookie com HttpOnly + SameSite=Lax | OK |
| Rotas protegidas redirecionam para login (302) | OK |
| Usuário USUARIO acessa dashboard (200) | OK |
| Usuário USUARIO bloqueado no backup (403) | OK |
| Usuário ADMIN acessa backup (200) | OK |
| 19 rotas principais — todas 200 | OK |
| Banco de dados conectado, dados intactos | OK |
| Backup/export retorna JSON válido (11 tabelas) | OK |
| Logs do gunicorn sem erros | OK |

Rotas testadas (todas 200 com sessão ADMIN):
`/`, `/consulta/`, `/backup/`, `/backup/export/`, `/cadastros/secretarias/`, `/cadastros/servidores/`, `/cadastros/fornecedores/`, `/cadastros/despesas/`, `/cadastros/empenhos/`, `/documentos/notas/`, `/documentos/tickets/`, `/documentos/movimentacoes/`, `/controle/`, `/auditoria/`, `/relatorios/`, `/relatorios/tickets/`, `/relatorios/movimentacoes/`, `/accounts/usuarios/`, `/admin/`.

Dados no banco no momento do teste: 4 users, 15 secretarias, 6 servidores, 1 fornecedor, 1 nota fiscal.

## 2026-02-23 — Subida de Ambiente e Checagem Inicial
- Ambiente subido com `docker compose up -d --build` no diretório do projeto.
- Containers confirmados em execução: `secon-db-1` e `secon-web-1` (`docker compose ps`).
- Aplicação validada em `http://localhost:8000` com resposta HTTP `302` para `/accounts/login/?next=/` (comportamento esperado para rota protegida sem sessão).
- Logs do `web` conferidos sem erro de boot: Gunicorn iniciado com 3 workers.
- Backup manual do PostgreSQL gerado via `pg_dump` em `backups/secon_db_20260223_143905.sql` (61 KB).
- Checksum SHA-256 do backup: `5caa4babbc8b6f3799309955c5e98896fe812462a836759d72669de6ceacb9c4`.
- Repositório remoto configurado: `origin -> https://github.com/diogothrasher/CTRLETER.git`.
- `.gitignore` atualizado para ignorar `backups/` (evitar versionar dumps de banco).
- Commit local criado: `6ff5482 chore: register runtime checks and ignore local backups`.
- Versionamento publicado no GitHub com sucesso: branch `master` enviada para `origin/master` no repositório `diogothrasher/CTRLETER`.
