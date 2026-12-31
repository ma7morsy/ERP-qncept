# Qncept ERP — Functional Scope and Delivery Baseline

## Purpose

This document defines what the first installable suite contains and separates installed Odoo standard capabilities from Qncept-specific work that is not implemented yet. It is a delivery baseline, not a claim that the complete ERP is production-ready.

## Installed application baseline

| Domain | Installed module | Baseline workflow | Explicit boundary |
|---|---|---|---|
| Contacts | contacts | Create and maintain customer, vendor and other contact records | No custom approval or data-governance workflow |
| Invoicing & payments | account | Customer invoices, vendor bills and payment registration | Not a confirmed full statutory accounting implementation; edition and localization must be validated |
| CRM | crm | Capture leads, qualify, convert to opportunities and manage pipeline stages | No custom lead scoring, territory rules or integrations |
| Sales | sale_management | Prepare quotations, confirm sales orders and hand off invoicing/delivery | No Qncept-specific pricing or approval matrix |
| Purchasing | purchase | Create RFQs, confirm purchase orders and receive vendor bills | No custom multi-level purchase approval |
| Inventory | stock | Configure warehouses/locations and process receipts, internal moves and deliveries | No custom barcode devices, WMS rules or costing policy |
| Employees | hr | Maintain employee and department records | No payroll implementation |
| Attendance | hr_attendance | Record employee check-in/check-out and attendance | Device integration and attendance policy configuration are not included |
| Time Off | hr_holidays | Manage leave allocations and employee leave requests | Country-specific leave policy and approval rules need configuration |
| Expenses | hr_expense | Submit and validate employee expenses | Custom approval limits, reimbursement integrations and policy controls are not included |
| Recruitment | hr_recruitment | Manage job positions, applicants and recruitment stages | Custom hiring workflows and external job-board integrations are not included |
| Timesheets | hr_timesheet | Record employee time against projects and tasks | Custom utilization/costing dashboards are not included |
| Projects | project | Create projects, tasks, assign owners and track task progress | No custom timesheet, costing or portfolio dashboard |
| Qncept Overview | qncept_erp_dashboard | Operational counts for accessible opportunities, orders, unarchived tasks and employees | Not financial KPIs; counts follow current user's access; task count includes completed but unarchived tasks |
| Business role groups | qncept_erp_security | Qncept groups for Sales, Finance, Purchase, Inventory, HR and Project Manager mapped to Odoo standard groups | No custom record rules or approval separation; only Project Manager company-scoped project creation has a dedicated cross-company negative test |

## Cross-application flow

1. A contact is created and classified as a customer or vendor.
2. Sales creates a lead/opportunity and converts qualified demand into a quotation.
3. A confirmed sales order can drive delivery operations through Inventory and invoicing through the installed Invoicing application.
4. Purchasing manages vendor quotations and purchase orders; receipts are processed through Inventory and vendor bills through Invoicing.
5. Projects track delivery work where the business process requires project/task management.
6. Employees are maintained in the HR directory; attendance and leave are recorded through the standard HR apps.
7. Employees submit expenses for validation and record project/task time through Timesheets.

This is a standard-module baseline. Actual routes, required fields, taxes, accounting treatment and approval controls must be configured and tested with Qncept business owners.

## Platform and governance principles

- Use Odoo standard models and workflows unless a documented business gap requires a custom addon.
- Keep custom modules under custom-addons/; do not modify the Odoo submodule.
- Apply least-privilege access through Qncept role groups, Odoo ACLs and record rules.
- Keep company-specific records separated using Odoo's multi-company mechanisms and test cross-company access explicitly.
- Store credentials only in environment secrets; never commit customer or production data.
- Every custom workflow needs acceptance criteria, access-control tests and a clean-database installation test.

## Not yet implemented

- Custom approval workflows for sales discounts, purchase orders, expenses and journal entries.
- Custom reports, management dashboards and exports beyond the operational count dashboard.
- Custom record rules and role-specific company/team restrictions.
- Complete positive and negative role access test suite, including cross-company read/write tests for all relevant business roles.
- Employee/Portal Qncept role bundles.
- Integrations (banking, payment gateways, e-invoicing, email/SMS, external CRM/ERP).
- Egypt/Saudi tax and e-invoicing configuration and certification.
- Payroll and country-specific HR/payroll compliance.
- Custom attendance device integrations and leave/expense approval policies.
- Data migration, master-data cleansing, opening balances and production cutover.
- Backup/restore drills, monitoring, production secrets, HTTPS/reverse proxy and performance testing.

## Release acceptance gates

A release is not production-ready until all of the following are complete:

- Full suite installs on a clean supported Odoo 20 database.
- Critical workflows are tested end-to-end with realistic test data.
- Roles and record rules pass positive and negative access tests, including cross-company tests.
- Required localizations and e-invoicing are verified for each target country.
- Reports reconcile to agreed business definitions and accounting balances.
- Integrations pass retry, failure and reconciliation tests.
- Backup restore and operational runbooks are tested.
- Qncept business owners sign off on workflow acceptance criteria.

## Decisions required before country-specific finance and HR work

- Legal entities and operating countries.
- Required accounting edition/features and statutory reporting.
- Tax registrations, fiscal positions, invoice numbering and e-invoicing provider.
- Payroll provider and labor-law requirements, if payroll is in scope.
- Approval matrix, user roles and segregation-of-duties requirements.
