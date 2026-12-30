# Qncept ERP Theme for Odoo 20

A standalone backend theme addon applying the Qncept visual system to Odoo's web client.

## Visual direction
- Dark navy navigation rail with a Qncept wordmark.
- Qncept purple active states and primary actions.
- Light workspace with consistent surfaces, borders, spacing, and rounded controls.
- Responsive rules intended to preserve compact navigation on smaller screens.

## Install
1. Place this directory in an Odoo custom addons path.
2. Restart Odoo and update the Apps list.
3. Install **Qncept ERP Theme**.
4. Hard-refresh the browser.

Upgrade an installed module with `docker compose exec odoo odoo -d YOUR_DATABASE -u qncept_erp_theme --stop-after-init`.

## Implementation boundaries
- Presentation layer only: no models, controllers, database schema, permissions, or business workflow overrides.
- Styles target Odoo 20 web-client selectors. Odoo frontend markup can change between builds; verify navigation, dialogs, lists, forms, kanban, and mobile layouts on the exact deployed build.
- The sidebar/app-shell overrides are broad and require live browser validation.
- The sidebar wordmark is an SVG tracked in `static/src/img/` and referenced by SCSS.
- The theme has not been certified against every Odoo addon combination. Treat live browser validation as a release gate.
