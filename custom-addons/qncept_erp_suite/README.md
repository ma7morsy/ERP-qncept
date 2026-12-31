# Qncept ERP Suite

This addon is the curated installation entry point for the first Qncept ERP release. It installs the selected Odoo 20 standard applications and the Qncept backend theme as one coherent suite.

## Included applications

| Business area | Odoo technical module | Purpose |
|---|---|---|
| Contacts | `contacts` | Companies and contact records |
| Accounting | `account` | Chart of accounts, journals, invoices, bills and accounting entries |
| CRM | `crm` | Leads, opportunities and pipeline |
| Sales | `sale_management` | Quotations, sales orders and invoicing handoff |
| Purchasing | `purchase` | Vendor purchasing and purchase orders |
| Inventory | `stock` | Warehouses, receipts, deliveries and stock moves |
| Human Resources | `hr` | Employee directory and HR foundation |
| Projects | `project` | Projects, tasks and operational follow-up |
| Qncept UI | `qncept_erp_theme` | Qncept backend branding and visual theme |

## Installation

Install **Qncept ERP Suite** from the Apps screen, or run:

```bash
docker compose exec odoo odoo -d YOUR_DATABASE -i qncept_erp_suite --stop-after-init
```

For an existing database, use `-u qncept_erp_suite` when upgrading the suite manifest. Odoo resolves and installs the declared dependencies.

## Design decisions and boundaries

- Standard Odoo modules remain the source of truth for core business logic, access rules, accounting behavior and workflows.
- This addon is an installation bundle; it does not fork or duplicate standard Odoo models.
- Country-specific tax, e-invoicing, payroll, statutory accounting and localization must be configured against the actual legal entity and jurisdiction before production use.
- Custom Qncept dashboards, approval workflows, reports, integrations and extensions are separate implementation work and are not claimed as complete by this bundle.
