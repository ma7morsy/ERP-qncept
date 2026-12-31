# Qncept ERP Suite

This addon is the curated installation entry point for the first Qncept ERP release. It installs the selected Odoo 20 standard applications and the Qncept backend theme as one coherent suite.

## Included applications

- **Contacts** (`contacts`): companies and contact records.
- **Invoicing & Payments** (`account`): customer invoices, vendor bills and payment workflows available in the selected Odoo 20 edition.
- **CRM** (`crm`): leads, opportunities and pipeline.
- **Sales** (`sale_management`): quotations, sales orders and invoicing handoff.
- **Purchasing** (`purchase`): vendor purchasing and purchase orders.
- **Inventory** (`stock`): warehouses, receipts, deliveries and stock moves.
- **Employees** (`hr`): employee directory and employee records.
- **Attendance** (`hr_attendance`): employee check-in/check-out and attendance tracking.
- **Time Off** (`hr_holidays`): leave allocation and leave requests.
- **Expenses** (`hr_expense`): employee expense submission and validation workflow.
- **Recruitment** (`hr_recruitment`): job positions and recruitment pipeline.
- **Timesheets** (`hr_timesheet`): employee time entries on projects and tasks.
- **Projects** (`project`): projects, tasks and operational follow-up.
- **Qncept UI** (`qncept_erp_theme`): Qncept backend branding and visual theme.
- **Qncept Operations Dashboard** (`qncept_erp_dashboard`): user-scoped operational record counts.
- **Qncept Security Roles** (`qncept_erp_security`): business-role groups mapped to Odoo standard groups.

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
