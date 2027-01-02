{
    "name": "Qncept ERP Theme",
    "summary": "Qncept-branded backend theme and login experience for Odoo 20",
    "version": "20.0.1.0.0",
    "category": "Themes/Backend",
    "license": "LGPL-3",
    "depends": ["web"],
    "data": [
        "views/login_templates.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "qncept_erp_theme/static/src/scss/qncept_backend.scss",
        ],
        "web.assets_frontend": [
            "qncept_erp_theme/static/src/scss/qncept_login.scss",
        ],
    },
    "installable": True,
    "application": False,
}
