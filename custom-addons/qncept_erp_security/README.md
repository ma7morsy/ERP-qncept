# Qncept ERP Security Roles

This addon defines Qncept business-role groups that imply selected Odoo 20 standard groups. It does not replace Odoo ACLs or record rules and does not grant technical administration.

## Included role groups

- Sales User / Sales Manager
- Finance User / Finance Manager
- Purchase User / Purchase Manager
- Inventory User / Inventory Manager
- HR Officer
- Project Manager

Assign these groups to users in addition to the appropriate company access configuration. Managers inherit their standard Odoo manager group; confirm the exact menus and record visibility in the target database before rollout.

## Important boundaries

- These are role bundles, not a complete segregation-of-duties policy.
- No custom record rules are added. Odoo standard company and ownership rules remain authoritative.
- Do not assign multiple conflicting roles without reviewing the combined permissions.
- Employee self-service and portal access are not bundled. HR Officer currently implies the standard HR User and Time Off User groups; it does not add specialist attendance, expenses or recruitment groups.
- Project Manager implies Odoo's standard Project Administrator group, including project configuration and reporting capabilities; validate this broader scope before assignment.
- CI includes negative tests for Sales User accounting-entry creation, Inventory User chart-of-accounts creation, and Project Manager project creation outside the user's allowed companies. Read/write isolation and approval separation still require dedicated acceptance testing.
- Technical administration is deliberately not implied by any business role.
