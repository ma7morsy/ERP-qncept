{
    "name": "Qncept ERP Security Roles",
    "summary": "Business role groups mapped to Odoo standard access groups",
    "version": "20.0.1.0.0",
    "category": "Administration",
    "author": "Qncept",
    "license": "LGPL-3",
    "depends": ["sales_team", "account", "purchase", "stock", "hr", "hr_holidays", "project"],
    "data": ["security/qncept_groups.xml", "security/qncept_rules.xml"],
    "installable": True,
    "application": False,
    "auto_install": False
}
