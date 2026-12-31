# Qncept ERP Security Roles

This addon defines Qncept business-role groups that imply selected Odoo 20 standard groups. It does not replace Odoo ACLs or record rules and does not grant technical administration.

## Included role groups

- Sales User / Sales Manager
- Finance User / Finance Manager
- Purchase User / Purchase Manager
- Inventory User / Inventory Manager
- HR Officer

Assign these groups to users in addition to the appropriate company access configuration. Managers inherit their standard Odoo manager group; confirm the exact menus and record visibility in the target database before rollout.

## Important boundaries

- These are role bundles, not a complete segregation-of-duties policy.
- No custom record rules are added. Odoo standard company and ownership rules remain authoritative.
- Do not assign multiple conflicting roles without reviewing the combined permissions.
- Employee self-service, portal access, recruitment, attendance, expenses and project roles are not bundled in this first release.
- Multi-company isolation, negative access tests, and approval separation still require dedicated acceptance testing.
- Technical administration is deliberately not implied by any business role.
