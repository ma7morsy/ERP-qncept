# Qncept ERP Suite

This addon is the curated installation entry point for the first Qncept ERP release. It installs the selected Odoo 20 standard applications and the Qncept backend theme as one coherent suite.

## Included applications

| Business area | Odoo technical module | Purpose |
|---|---|---|
| Contacts | `contacts` | Companies and contact records |
| Invoicing & Payments | `account` | Customer invoices, vendor bills and payment workflows available in the selected Odoo 20 edition |
| CRM | `crm` | Leads, opportunities and pipeline |
| Sales | `sale_management` | Quotations, sales orders and invoicing handoff |
| Purchasing | `purchase` | Vendor purchasing and purchase orders |
| Inventory | `stock` | Warehouses, receipts, deliveries and stock moves |
| Employees | `hr` | Employee directory and employee records |
| Attendance | `hr_attendance` | Employee check-in/check-out and attendance tracking |
| Time Off | `hr_holidays` | Leave allocation and leave requests |
| Expenses | `hr_expense` | Employee expense submission and validation workflow |
| Recruitment | `hr_recruitment` | Job positions and recruitment pipeline |
| Timesheets | `hr_timesheet` | Employee time entries on projects and tasks |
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
- The `account` dependency is Odoo's community Invoicing & Payments application. Do not interpret this bundle as a complete statutory accounting or finance implementation; validate the exact general-ledger, reporting and localization requirements against the chosen Odoo edition.
- The suite includes attendance, time off, expenses, recruitment and timesheets through their standard Odoo applications. Payroll is not included and requires a separately selected implementation/edition.
- Country-specific tax, e-invoicing and statutory localization must be configured against the actual legal entity and jurisdiction before production use.
- Custom Qncept dashboards, approval workflows, reports, integrations and extensions are separate implementation work and are not claimed as complete by this bundle.
