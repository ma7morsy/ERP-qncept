{
    "name": "Qncept Operations Dashboard",
    "summary": "Role-aware operational overview for Qncept ERP",
    "version": "20.0.1.0.0",
    "category": "Productivity",
    "author": "Qncept",
    "license": "LGPL-3",
    "depends": ["web", "qncept_erp_theme", "crm", "sale_management", "purchase", "project", "hr"],
    "data": ["views/dashboard_views.xml"],
    "assets": {
        "web.assets_backend": [
            "qncept_erp_dashboard/static/src/dashboard/dashboard.js",
            "qncept_erp_dashboard/static/src/dashboard/dashboard.xml",
            "qncept_erp_dashboard/static/src/dashboard/dashboard.scss"
        ]
    },
    "installable": True,
    "application": True,
    "auto_install": False
}
