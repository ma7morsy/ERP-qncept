# Qncept ERP — Roles and Access Baseline

The Qncept ERP Security Roles addon provides real Odoo groups for Sales User/Manager, Finance User/Manager, Purchase User/Manager, Inventory User/Manager, HR Officer and Project Manager. Each Qncept group implies its corresponding Odoo standard group. The groups are installed through the Qncept ERP Suite.

These role bundles do not replace Odoo ACLs or record rules. They do not create custom company rules, approval separation, or a complete employee self-service model. Assign roles only after confirming the user's permitted companies and testing the combined permissions in a staging database. Technical administration is not included in any business role.

## Role matrix

| Business role | Implemented group bundle | Remaining configuration |
|---|---|---|
| ERP Administrator | Standard Odoo System Administrator only | Separate named admin accounts; no operational role should imply technical administration |
| Sales Representative | Qncept / Sales User | Confirm sales team and own-document visibility; customer invoice visibility is not bundled |
| Sales Manager | Qncept / Sales Manager | Confirm team scope and discount approvals |
| Finance User | Qncept / Finance User (Odoo Invoicing) | Odoo Invoicing grants invoice, refund and payment operations; define payment and reconciliation separation |
| Finance Manager | Qncept / Finance Manager | Validate posting, payment and accounting configuration boundaries |
| Purchase Officer | Qncept / Purchase User | Configure request/approval separation and company scope |
| Purchase Manager | Qncept / Purchase Manager | Confirm PO approval authority and thresholds |
| Inventory Operator | Qncept / Inventory User | Configure warehouse/location scope and operation types |
| Inventory Manager | Qncept / Inventory Manager | Confirm stock configuration and valuation privileges |
| HR Officer | Qncept / HR Officer | Confirm employee privacy, attendance, leave, expenses and recruitment scope |
| Project Manager | Qncept / Project Manager | Review project-wide visibility, task administration, stages and reporting access before assignment |
| Employee / Portal User | No Qncept bundle yet | Configure standard employee self-service and portal ownership separately |

## Implemented group mapping

- Sales User → sales_team.group_sale_salesman
- Sales Manager → sales_team.group_sale_manager
- Finance User → account.group_account_invoice
- Finance Manager → account.group_account_manager
- Purchase User → purchase.group_purchase_user
- Purchase Manager → purchase.group_purchase_manager
- Inventory User → stock.group_stock_user
- Inventory Manager → stock.group_stock_manager
- HR Officer → hr.group_hr_user and hr_holidays.group_hr_holidays_user
- Project Manager → project.group_project_manager (which also implies Project User and Odoo's mail canned-response administrator group)

## Security rules and release gates

1. **Least privilege:** grant only the minimum Qncept role group required. Avoid assigning multiple business roles without reviewing their combined implied permissions.
2. **Company isolation:** Odoo standard multi-company rules remain in force. An automated negative test confirms a Project Manager limited to Company A cannot create a project in Company B. Cross-company read/write behavior and other roles still require dedicated negative tests.
3. **Ownership/team scope:** test salesperson and team visibility on leads, opportunities, quotations and orders.
4. **Finance segregation:** separate invoice/bill entry, payment registration, reconciliation and configuration privileges according to the approved control model.
5. **Purchasing segregation:** separate purchase request initiation, approval and PO confirmation where required.
6. **Inventory segregation:** separate warehouse operation from product, warehouse and stock configuration.
7. **HR privacy:** test private employee fields and HR documents with non-HR users.
8. **Expenses, attendance and recruitment:** these are installed standard apps, but the Qncept HR bundle does not yet assign their specialist groups or define custom policies.
9. **Administrator accounts:** keep technical administration separate from day-to-day business accounts.

The Project Manager bundle uses Odoo's standard Project Administrator group. This is broader than task assignment: it includes project configuration/reporting capabilities and the implied mail canned-response administrator group. Validate this scope against the approved job description before assigning it.

## Automated role-boundary tests

The CI suite verifies that Purchase User receives the standard Purchase User group but not Purchase Administrator, and that HR Officer receives employee and time-off officer access without attendance officer, expense approver or recruitment interviewer/officer roles. These checks validate group boundaries; they do not replace model-level record-rule and workflow tests.

## Required negative tests

- Sales user cannot create or post vendor bills.
- Inventory operator cannot change accounting configuration.
- Purchase officer cannot approve their own purchase when an approval separation is required.
- Non-HR user cannot read private employee fields.
- User cannot access records belonging to a company outside their permitted company set (the Project Manager project-creation case is covered; read/write cases remain outstanding).
- Portal user cannot access backend menus or records outside their portal ownership.

## Acceptance

The Finance User role maps to Odoo's Invoicing group rather than its broader Full Accounting Features group. The Finance Manager role maps to Odoo's Accounting Administrator group and therefore carries configuration privileges.

The group bundle is an initial implementation, not production security sign-off. Confirm job titles, approval limits, company structure, data visibility and segregation-of-duties requirements with Qncept. Run positive and negative access tests for every role before assigning these groups in production.
