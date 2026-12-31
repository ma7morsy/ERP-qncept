# Qncept ERP Theme for Odoo 20

Shared Qncept frontend design system for the Odoo 20 backend and standard business views.

## Visual direction
- Navy application navigation with violet active states and primary actions.
- Soft lavender-gray workspace canvas, white content surfaces, subtle borders and restrained shadows.
- Consistent typography, field styling, table headers, list rows, kanban cards, dialogs, chatter and status badges.
- Form sections use clear violet hierarchy while retaining the original Odoo fields and business behavior.
- Responsive spacing and accessible focus indicators; reduced-motion preferences are respected.

## Install
1. Place this directory in an Odoo custom addons path.
2. Restart Odoo and update the Apps list.
3. Install **Qncept ERP Theme**.
4. Hard-refresh the browser.

Upgrade an installed module with:
`docker compose exec odoo odoo -d YOUR_DATABASE -u qncept_erp_theme --stop-after-init`

## Design reference
The 2026 Qncept dashboard prototype supplied for this release is the visual reference: navy navigation, violet actions, #F8F7FD canvas, white cards, Roboto typography and compact business-oriented surfaces. Shared styles are loaded from `static/src/scss/qncept_frontend.scss`; the legacy base stylesheet remains loaded first.

## Implementation boundaries
- Presentation layer only: no models, controllers, database schema, permissions or business workflow overrides.
- Standard Odoo view structure and behavior are retained; styling is applied across navigation, control panels, search, forms, lists, kanban, dialogs and chatter.
- The Qncept Operations Dashboard has its own matching component styles.
- Odoo frontend markup can change between builds. Verify navigation, menus, dialogs, lists, forms, kanban, chatter and mobile layouts against the exact deployed Odoo 20 build before release.
- This change has not been browser-certified against every addon combination. Live visual and interaction validation remains a release gate.
