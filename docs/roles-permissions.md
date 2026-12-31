# Qncept ERP — Roles and Access Baseline

This is a proposed role map for configuration and acceptance testing. It is documentation only: the roles below have not been implemented as custom security groups. Map them to Odoo standard groups, then validate record rules and company boundaries in a test database before granting access.

## Role matrix

| Business role | Contacts | CRM | Sales | Invoicing | Purchase | Inventory | Employees | Projects |
|---|---|---|---|---|---|---|---|---|
| ERP Administrator | Configure | Configure | Configure | Configure | Configure | Configure | Configure | Configure |
| Sales Representative | Read/Create assigned | Own leads/opportunities | Own quotations/orders | Read own customer invoices as required | No access | Read delivery status | No access | Read assigned delivery tasks |
| Sales Manager | Team scope | Team pipeline | Team quotations/orders | Read customer invoice status | No access | Read delivery status | No access | Read relevant projects |
| Finance User | Read | Read | Read orders | Create/manage invoices, bills and payments per assigned finance group | Read purchase bills | Read stock valuation inputs as required | No access | Read analytic/project data as required |
| Purchase Officer | Read vendors | No access | Read sales demand as approved | Read vendor bill status | Create/manage RFQs and POs | Process/track receipts as assigned | No access | No access |
| Inventory Operator | Read relevant contacts | No access | Read delivery orders | No access | Read incoming POs | Process receipts, transfers and deliveries | No access | No access |
| HR Officer | Read | No access | No access | No access | No access | No access | Manage employee records | No access |
| Project Manager | Read | Read relevant opportunities | Read relevant orders | Read project cost data only if authorized | No access | Read delivery status | Read assigned employee directory | Manage assigned projects/tasks |
| Employee / Portal User | Own profile / permitted contacts | No access | No access | Own portal documents only if enabled | No access | No access | Own profile only | Assigned tasks / portal scope only |

## Security rules to configure

1. **Least privilege:** grant only the minimum standard Odoo groups needed for the job.
2. **Company isolation:** test users belonging to one company cannot read or modify another company's restricted records.
3. **Ownership/team scope:** test salesperson and team visibility on leads, opportunities, quotations and orders.
4. **Finance segregation:** separate invoice/bill entry, payment registration, reconciliation and configuration privileges according to the approved finance control model.
5. **Purchasing segregation:** separate purchase request initiation, approval and PO confirmation where the business requires it.
6. **Inventory segregation:** separate warehouse operation from product, warehouse and stock configuration.
7. **HR privacy:** restrict employee private fields and HR documents to authorized HR roles.
8. **Administrator accounts:** keep technical administration separate from day-to-day business accounts.

## Required negative tests

- Sales user cannot create or post vendor bills.
- Inventory operator cannot change accounting configuration.
- Purchase officer cannot approve their own purchase when an approval separation is required.
- Employee cannot browse another employee's private HR data.
- User cannot access records belonging to a company outside their permitted company set.
- Portal user cannot access backend menus or records outside their portal ownership.

## Acceptance

Do not treat the matrix as production security until Qncept confirms the job titles, approval limits, company structure, data visibility and segregation-of-duties requirements. Run both positive and negative access tests for every role.
