# Qncept ERP — Roles and Access Baseline

The Qncept ERP Security Roles addon provides real Odoo groups for Sales User/Manager, Finance User/Manager, Purchase User/Manager, Inventory User/Manager, HR Officer and Project Manager. Each Qncept group implies its corresponding Odoo standard group. The groups are installed through the Qncept ERP Suite.

These role bundles use Odoo ACLs and standard record rules, including Odoo's standard HR employee multi-company restriction. They do not implement approval separation or a complete employee self-service model. Assign roles only after confirming the user's permitted companies and testing the combined permissions in a staging database. Technical administration is not included in any business role.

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
| HR Officer | Qncept / HR Officer | Confirm employee privacy, attendance, expenses and recruitment scope |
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
2. **Company isolation:** Odoo standard multi-company rules remain in force for Project, Sales, Purchase, Finance and Inventory. Odoo's standard HR employee access domain includes records in allowed companies and company-neutral employees. Automated negative tests cover these company boundaries for users limited to Company A.
3. **Ownership/team scope:** test salesperson and team visibility on leads, opportunities, quotations and orders.
4. **Finance segregation:** separate invoice/bill entry, payment registration, reconciliation and configuration privileges according to the approved control model.
5. **Purchasing segregation:** separate purchase request initiation, approval and PO confirmation where required.
6. **Inventory segregation:** separate warehouse operation from product, warehouse and stock configuration.
7. **HR privacy:** test private employee fields and HR documents with non-HR users.
8. **Expenses, attendance and recruitment:** these are installed standard apps, but the Qncept HR bundle does not yet assign their specialist groups or define custom policies.
9. **Administrator accounts:** keep technical administration separate from day-to-day business accounts.

The Project Manager bundle uses Odoo's standard Project Administrator group. This is broader than task assignment: it includes project configuration/reporting capabilities and the implied mail canned-response administrator group. Validate this scope against the approved job description before assigning it.

## Automated role-boundary tests

The CI suite checks both group membership and model-level access:

- Purchase User receives the standard Purchase User group, not Purchase Administrator, and has model-level create access on accounting moves for the standard vendor-bill workflow. This does not validate bill approval, posting, or company/record-rule scope.
- HR Officer receives employee and time-off officer access without attendance officer, expense approver, or recruitment interviewer/officer groups. The HR Officer cannot create recruitment applicants at model level. Odoo's standard HR employee access domain restricts company-specific employee records to allowed companies, and CI verifies cross-company employee read/write denial.
- Sales User cannot create accounting moves at model level.
- Sales User CRM visibility is owner-scoped for assigned leads and opportunities; unassigned CRM records remain visible under Odoo's standard rule. Sales Manager can see records assigned to another salesperson.
- Sales User cannot modify another salesperson's assigned CRM record or sales order; Sales Manager can see another salesperson's sales order.
- Sales order visibility is owner-scoped for assigned orders. A separate test confirms that membership in the same Sales Team does not, by itself, expose another salesperson's assigned CRM lead or sales order under Odoo's standard rules. Team-wide sharing would need an explicit policy and dedicated implementation.
- Inventory User cannot create chart-of-account records at model level.
- Finance User has model-level create access for the standard invoicing workflow.
- Project Manager cannot create a project in a company outside the user's allowed-company set.
- Finance User and Finance Manager cannot read or modify accounting moves belonging to a company outside their allowed-company set.
- Inventory User and Inventory Manager cannot read or modify stock pickings belonging to a company outside their allowed-company set.
- HR Officer cannot read or modify employee records belonging to a company outside their allowed-company set.

Model-level ACL checks do not prove record-rule isolation or end-to-end workflow approval behavior.

## Remaining security validation

- Cross-company Sales Manager visibility is tested for CRM leads and sales orders, and cross-company sales-order writes are denied. Other business roles and additional CRM/Sales models still need coverage.
- Test purchase approval separation and whether a requester can approve their own purchase, if the approved policy requires separation. Cross-company Purchase Order read/write denial is covered for Purchase User and Purchase Manager.
- Test non-HR access to private employee fields and HR documents. Validate the standard HR employee company domain against shared/company-neutral employee records and multi-company HR operating scenarios.
- Extend cross-company read/write tests to Sales User, Finance, Purchase, Inventory and HR roles, and to additional models beyond CRM leads and sales orders.
- Test portal/backend isolation and portal record ownership.
- Validate Finance User/Manager posting, payment, reconciliation and configuration boundaries against the approved finance control model. Cross-company account.move read/write denial is covered for both finance roles.
- Cross-company stock-picking read/write denial is covered for Inventory User and Inventory Manager. Validate warehouse/location scope and sensitive stock configuration actions.

## Acceptance

The Finance User role maps to Odoo's Invoicing group rather than its broader Full Accounting Features group. The Finance Manager role maps to Odoo's Accounting Administrator group and therefore carries configuration privileges.

The group bundle is an initial implementation, not production security sign-off. Confirm job titles, approval limits, company structure, data visibility and segregation-of-duties requirements with Qncept. Run positive and negative access tests for every role before assigning these groups in production.
