# Qncept ERP — Odoo 20

Qncept-branded Odoo 20 foundation. The official Odoo source is tracked as a Git submodule; Qncept-specific addons live in `custom-addons/`.

## Layout
- `odoo/`: official Odoo source submodule.
- `custom-addons/`: Qncept addons.
- `config/odoo.conf`: non-secret Odoo settings.
- `docker-compose.yml`: local Odoo + PostgreSQL stack.
- `.env.example`: local secrets template.

## First-time setup
1. Clone with submodules: `git clone --recurse-submodules https://github.com/ma7morsy/ERP-qncept.git`.
2. Enter `ERP-qncept`, copy `.env.example` to `.env`, and set strong unique passwords.
3. Start: `docker compose up -d`.
4. Follow startup: `docker compose logs -f odoo`.
5. Open http://localhost:8069, create a development database, update the Apps List, and install **Qncept ERP Theme**.

If already cloned without submodules: `git submodule update --init --recursive`.

## Upgrade theme
Restart Odoo after asset changes, then update the module from Apps or run `docker compose exec odoo odoo -d YOUR_DATABASE -u qncept_erp_theme --stop-after-init`.

## Useful commands
- `docker compose ps`
- `docker compose logs -f odoo`
- `docker compose down`
- `docker compose down -v` (destructive: deletes database and filestore volumes)

## Security and deployment
`.env` is ignored by Git. Never commit passwords, API keys, database dumps, or customer data. Compose is for local development, not production. Production requires HTTPS/reverse proxy, protected database access, PostgreSQL and filestore backups, pinned images, and managed secrets. Set `proxy_mode = True` only behind a trusted reverse proxy.

Compose runs the official `odoo:20.0` container image. The Git submodule is available for source inspection and development; this setup does not build Odoo from the submodule. Validate the theme against the exact Odoo build and installed modules before production.

The theme is presentation-only and does not change models, controllers, schema, permissions, or workflows. Static checks do not replace live browser validation.
