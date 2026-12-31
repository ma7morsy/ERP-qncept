# Qncept Operations Dashboard

A lightweight Odoo Community backend client action that presents operational record counts for CRM opportunities, sales orders, purchase orders, unarchived project tasks and active employees.

## Access and data behavior

- The menu is available to internal users.
- Each metric uses the current user's Odoo access rights and record rules.
- A metric displays an unavailable state when the current user cannot read its model.
- Counts are not company-wide totals unless the user's record rules grant that scope.
- Use the Refresh action to reload the snapshot; metrics are not refreshed automatically.
- The task metric counts non-archived tasks, including tasks in completed stages; it is not an open-work or backlog count.
- This first version is an operational snapshot, not a financial KPI or accounting report.

## Installation

The addon is included through the Qncept ERP Suite dependency. For a database where the suite is already installed, update the addon list and install/upgrade the dashboard module:

```bash
docker compose exec odoo odoo -d YOUR_DATABASE -i qncept_erp_dashboard --stop-after-init
```

## Not included

No revenue or margin calculations, trend charts, target comparisons, drill-down actions, approval queues or scheduled refreshes are included. KPI definitions and role-specific layouts require business acceptance before adding them.
