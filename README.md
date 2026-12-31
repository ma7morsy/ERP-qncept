# Qncept ERP — Odoo 20

Qncept-branded Odoo 20 foundation. The official Odoo source is tracked as a Git submodule; Qncept-specific addons live in `custom-addons/`.

## Repository layout
- `odoo/`: official Odoo source submodule pinned to the selected upstream revision.
- `custom-addons/`: Qncept addons, including the backend theme.
- `config/odoo.conf`: non-secret Odoo settings.
- `docker-compose.yml`: local Odoo + PostgreSQL stack.
- `.env.example`: local secrets template.

## First-time local setup
1. Install Git and Docker Desktop (or Docker Engine with the Compose plugin).
2. Clone with submodules: `git clone --recurse-submodules https://github.com/ma7morsy/ERP-qncept.git`.
3. Enter `ERP-qncept` and copy `.env.example` to `.env`.
4. Replace the example database password with a strong, unique local password. Do not commit `.env`.
5. Start the stack: `docker compose up -d`.
6. Follow startup: `docker compose logs -f odoo`.
7. Open `http://localhost:8069`, create a development database, update the Apps List, and install **Qncept ERP Suite**. This installs the selected standard business applications and Qncept theme together.

If the repository was cloned without submodules, run `git submodule update --init --recursive`.

## Common commands
- Status: `docker compose ps`
- Odoo logs: `docker compose logs -f odoo`
- Stop: `docker compose down`
- Upgrade theme: `docker compose exec odoo odoo -d YOUR_DATABASE -u qncept_erp_theme --stop-after-init`
- Remove local database and filestore: `docker compose down -v` (destructive; deletes named volumes).

## Theme notes
The theme is presentation-only. It does not add business models, controllers, database schema, permissions, or workflows. Its logo and styling are loaded through the addon asset bundle. Odoo frontend selectors may change between builds; verify navigation, dialogs, lists, forms, kanban, and mobile layouts in a running Odoo 20 browser before release.

## Security and deployment
The Compose setup is for local development, not production. Keep secrets in an untracked `.env`; never commit passwords, API keys, database dumps, or customer data. Production requires HTTPS and a trusted reverse proxy, protected database access, backups for PostgreSQL and filestore, pinned container image versions, and managed secrets. Set `proxy_mode = True` only when Odoo is behind a trusted reverse proxy.

The Compose stack uses the official `odoo:20.0` container image. The Git submodule is provided for source inspection and development; Compose does not build the Odoo image from that submodule. Automated checks validate repository structure and configuration, but do not replace a live Odoo installation and browser test.

## Qncept ERP Suite

The curated first-release application bundle is `qncept_erp_suite`. It installs Odoo standard applications for Contacts, Invoicing, CRM, Sales, Purchasing, Inventory, HR and Projects, plus the Qncept backend theme. See [the suite addon README](custom-addons/qncept_erp_suite/README.md) for the included modules and implementation boundaries. Custom dashboards, approvals, reports, integrations and jurisdiction-specific localization remain separate work items.

## Functional scope

See [the Qncept ERP functional baseline](docs/functional-scope.md) for installed application coverage, cross-application flows, explicit exclusions and release acceptance gates. See the [roles and permissions baseline](docs/roles-permissions.md) for implemented Qncept role groups, their Odoo mappings and remaining security tests. This is not production security sign-off.
