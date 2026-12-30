# Qncept ERP Theme for Odoo 20

A standalone addon applying the Qncept visual system to the Odoo backend.

## Visual direction
- Desktop: dark-navy left navigation rail with Qncept branding and purple active states.
- Workspace: light canvas with refined control panel, list, form, kanban, search, dialog, button and input styling.
- Mobile: retains Odoo's compact navigation behavior.
- Palette: purple `#5C5CE7`, strong purple `#4938D4`, lavender `#A99BFF`, navy `#0B1220`, canvas `#F6F7FB`.

## Install
1. Add this repository's `custom-addons` directory to Odoo's `addons_path`.
2. Restart Odoo and update the Apps list.
3. Install **Qncept ERP Theme**.
4. Hard-refresh the browser (`Ctrl+Shift+R`).

Upgrade: `./odoo-bin -d YOUR_DATABASE -u qncept_erp_theme --stop-after-init`

## Notes
This is a presentation-layer addon; it does not change models, controllers, database schema, permissions, or workflows. CSS targets Odoo 20 web-client classes and must be validated against the exact Odoo build and installed third-party modules before production rollout. Detailed module dashboards may need follow-up refinement after live browser review.